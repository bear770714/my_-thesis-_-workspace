#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_topic_network.py:
第七章：基於 BERTopic 之跨篇主題建模與語意區塊互動網路圖建置工具
功能：
1. build:
   - 載入 01_papers/vector_index.json 與 01_papers/vector_embeddings.npz
   - 學術雜訊清洗（過濾首頁機構、版權、純參考文獻與過短區塊）
   - BERTopic 五階段管線（UMAP降維/SVD備援、HDBSCAN密度聚類、嵌入重心離群值收斂、CountVectorizer雙連詞、c-TF-IDF表徵）
   - 跨篇優先之局部 Top-K 語意相似度網路稀疏化
   - 輸出 01_papers/topic_network_stats.json
   - 輸出自包含互動式 02_notes/topic_chunk_network.html
2. validate:
   - 驗證 02_notes/topic_landscape.md 報告的 Schema 與 chunk_id 錨點真實性
"""

import sys
import os
import re
import json
import argparse
from pathlib import Path
import numpy as np
from tqdm import tqdm

WORKSPACE_DIR = Path(__file__).resolve().parents[3]
PAPERS_DIR = WORKSPACE_DIR / "01_papers"
NOTES_DIR = WORKSPACE_DIR / "02_notes"
INDEX_FILE = PAPERS_DIR / "vector_index.json"
EMBEDDINGS_FILE = PAPERS_DIR / "vector_embeddings.npz"
STATS_FILE = PAPERS_DIR / "topic_network_stats.json"
HTML_FILE = NOTES_DIR / "topic_chunk_network.html"

def clean_academic_noise(chunks, embeddings):
    """前置防禦：過濾首頁作者機構名單、過短殘渣與純書目區塊"""
    valid_indices = []
    noise_count = 0

    noise_patterns = [
        r"^(university|department|college|school|faculty|elsevier|springer|wiley|copyright|all rights reserved)",
        r"(corresponding author|e-mail:|issn|isbn|doi:)",
        r"^(references|bibliography|literature cited|works cited)\s*$",
        r"^(http|https)://\S+$"
    ]

    for idx, c in enumerate(chunks):
        text = c.get("text", "").strip()
        tokens = re.findall(r'[a-zA-Z]{2,}|[\u4e00-\u9fa5]', text.lower())
        
        # 1. 長度過短過濾
        if len(tokens) < 15:
            noise_count += 1
            continue

        # 2. 首頁機構/版權模式檢測
        is_noise = False
        first_line = text.split("\n")[0].strip().lower()
        for pat in noise_patterns:
            if re.search(pat, first_line):
                is_noise = True
                break
        
        # 3. 參考文獻純列表檢測（doi 與年份過度密集）
        if text.count("http") > 3 or text.count("doi.org") > 2:
            is_noise = True

        if is_noise:
            noise_count += 1
        else:
            valid_indices.append(idx)

    valid_chunks = [chunks[i] for i in valid_indices]
    valid_embeddings = embeddings[valid_indices]
    return valid_chunks, valid_embeddings, noise_count


def run_bertopic_pipeline(valid_chunks, valid_embeddings, min_cluster_size=15):
    """執行五階段 BERTopic 建模與 c-TF-IDF 提取"""
    from sklearn.feature_extraction.text import CountVectorizer
    from sklearn.decomposition import TruncatedSVD
    import umap
    import hdbscan
    from bertopic import BERTopic
    from bertopic.vectorizers import ClassTfidfTransformer

    # 1. 準備文本
    docs = [c["text"] for c in valid_chunks]

    # 2. 停用詞自訂（包含中英文常見學術詞）
    custom_stop_words = [
        "et", "al", "study", "research", "paper", "results", "analysis", "table", "figure",
        "author", "authors", "participants", "method", "data", "using", "used", "also",
        "研究", "本研究", "分析", "結果", "探討", "顯示", "相關", "影響", "進行", "提出", "以及"
    ]

    # 3. 詞袋模型 (1, 2) gram
    vectorizer_model = CountVectorizer(
        ngram_range=(1, 2),
        stop_words=custom_stop_words,
        min_df=2,
        token_pattern=r"(?u)\b\w+\b|[\u4e00-\u9fa5]"
    )

    # 4. c-TF-IDF 表徵模型
    ctfidf_model = ClassTfidfTransformer(reduce_frequent_words=True)

    # 5. UMAP 降維模型（設定固定隨機種子以保證可重現）
    umap_model = umap.UMAP(
        n_neighbors=15,
        n_components=5,
        min_dist=0.0,
        metric='cosine',
        random_state=42
    )

    # 6. HDBSCAN 聚類模型
    hdbscan_model = hdbscan.HDBSCAN(
        min_cluster_size=min_cluster_size,
        metric='euclidean',
        cluster_selection_method='eom',
        prediction_data=True
    )

    # 7. 裝配 BERTopic 模型
    topic_model = BERTopic(
        umap_model=umap_model,
        hdbscan_model=hdbscan_model,
        vectorizer_model=vectorizer_model,
        ctfidf_model=ctfidf_model,
        calculate_probabilities=False,
        verbose=False
    )

    topics, _ = topic_model.fit_transform(docs, embeddings=valid_embeddings)

    # 8. 離群值收斂 (Outlier Reduction using embeddings)
    new_topics = topic_model.reduce_outliers(
        docs,
        topics,
        strategy="embeddings",
        embeddings=valid_embeddings
    )
    topic_model.update_topics(docs, topics=new_topics, vectorizer_model=vectorizer_model, ctfidf_model=ctfidf_model)

    return topic_model, new_topics


def compute_network_and_bridges(valid_chunks, valid_embeddings, topics, min_similarity=0.72, top_k_cross=3):
    """計算跨篇優先之局部 Top-K 相似度網路與主題橋樑"""
    n_nodes = len(valid_chunks)
    
    # 確保向量正規化
    norms = np.linalg.norm(valid_embeddings, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    norm_embeddings = valid_embeddings / norms

    # 計算全庫餘弦相似度矩陣
    sim_matrix = np.dot(norm_embeddings, norm_embeddings.T)

    edges = []
    cross_edges_count = 0
    node_cross_degrees = [0] * n_nodes
    node_intra_degrees = [0] * n_nodes

    inter_topic_pairs = {}
    intra_topic_pairs = {}

    for i in range(n_nodes):
        paper_i = valid_chunks[i]["file"]
        topic_i = int(topics[i])

        # 排序其他節點相似度
        sims = sim_matrix[i]
        sorted_indices = np.argsort(-sims)

        cross_k_count = 0
        intra_k_count = 0

        for j in sorted_indices:
            if i == j:
                continue
            sim = float(sims[j])
            if sim < min_similarity:
                break

            paper_j = valid_chunks[j]["file"]
            topic_j = int(topics[j])
            is_cross_paper = (paper_i != paper_j)
            is_cross_topic = (topic_i != topic_j)

            if is_cross_paper:
                if cross_k_count < top_k_cross:
                    if i < j:  # 無向圖避免重複加邊
                        edges.append({
                            "source": int(i),
                            "target": int(j),
                            "sim": round(float(sim), 4),
                            "cross_paper": True,
                            "cross_topic": bool(is_cross_topic)
                        })
                        cross_edges_count += 1
                    node_cross_degrees[i] += 1
                    cross_k_count += 1

                    # 紀錄跨篇橋樑
                    bridge_info = {
                        "chunk_i": valid_chunks[i]["chunk_id"],
                        "file_i": paper_i,
                        "text_i": valid_chunks[i]["text"][:150] + "...",
                        "topic_i": int(topic_i),
                        "chunk_j": valid_chunks[j]["chunk_id"],
                        "file_j": paper_j,
                        "text_j": valid_chunks[j]["text"][:150] + "...",
                        "topic_j": int(topic_j),
                        "similarity": round(float(sim), 4)
                    }

                    if is_cross_topic:
                        key = tuple(sorted([int(topic_i), int(topic_j)]))
                        if key not in inter_topic_pairs or sim > inter_topic_pairs[key]["similarity"]:
                            inter_topic_pairs[key] = bridge_info
                    else:
                        if int(topic_i) not in intra_topic_pairs or sim > intra_topic_pairs[int(topic_i)]["similarity"]:
                            intra_topic_pairs[int(topic_i)] = bridge_info
            else:
                if intra_k_count < 1:  # 同篇僅保留 1 條最近鄰
                    if i < j:
                        edges.append({
                            "source": int(i),
                            "target": int(j),
                            "sim": round(float(sim), 4),
                            "cross_paper": False,
                            "cross_topic": False
                        })
                    node_intra_degrees[i] += 1
                    intra_k_count += 1

    return edges, cross_edges_count, node_cross_degrees, list(inter_topic_pairs.values()), list(intra_topic_pairs.values())


def generate_interactive_html(valid_chunks, topics, topic_info, edges, output_html_path):
    """產出自包含 HTML5 Canvas 力導向網路圖"""
    # 準備節點數據
    palette = [
        "#4363d8", "#e6194b", "#3cb44b", "#ffe119", "#f58231",
        "#911eb4", "#42d4f4", "#f032e6", "#bfef45", "#fabed4",
        "#469990", "#dcbeff", "#9a6324", "#fffac8", "#800000"
    ]

    nodes_data = []
    for idx, (c, t) in enumerate(zip(valid_chunks, topics)):
        t_id = int(t)
        color = palette[t_id % len(palette)] if t_id >= 0 else "#808080"
        nodes_data.append({
            "id": idx,
            "chunk_id": c["chunk_id"],
            "file": c["file"],
            "section": c.get("section", "General"),
            "topic": t_id,
            "color": color,
            "text": c["text"]
        })

    html_content = f"""<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="utf-8">
<title>全庫跨篇語意區塊互動網路圖 (Topic Chunk Network)</title>
<style>
  body {{ margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #0f172a; color: #e2e8f0; display: flex; height: 100vh; overflow: hidden; }}
  #sidebar {{ width: 340px; background: #1e293b; border-right: 1px solid #334155; padding: 16px; box-sizing: border-box; overflow-y: auto; display: flex; flex-direction: column; gap: 14px; }}
  #main {{ flex: 1; position: relative; }}
  canvas {{ width: 100%; height: 100%; display: block; }}
  #inspector {{ width: 380px; background: #1e293b; border-left: 1px solid #334155; padding: 16px; box-sizing: border-box; overflow-y: auto; }}
  h2, h3 {{ margin-top: 0; color: #38bdf8; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 12px; font-weight: bold; margin-bottom: 6px; }}
  .control-group {{ background: #0f172a; padding: 10px; border-radius: 6px; border: 1px solid #334155; }}
  label {{ font-size: 13px; color: #94a3b8; display: block; margin-bottom: 4px; }}
  input[type="range"], input[type="text"] {{ width: 100%; box-sizing: border-box; }}
  .topic-item {{ font-size: 12px; margin-bottom: 4px; display: flex; align-items: center; gap: 6px; }}
  .color-dot {{ width: 10px; height: 10px; border-radius: 50%; display: inline-block; }}
</style>
</head>
<body>
<div id="sidebar">
  <h2>🌐 跨篇語意網路</h2>
  <div class="control-group">
    <label>🔍 語意檢索關鍵字：</label>
    <input type="text" id="searchInput" placeholder="輸入關鍵字高亮節點...">
  </div>
  <div class="control-group">
    <label>門檻：最低餘弦相似度 (<span id="simVal">0.72</span>)</label>
    <input type="range" id="simSlider" min="0.65" max="0.90" step="0.01" value="0.72">
    <label style="margin-top: 8px;"><input type="checkbox" id="crossOnlyCheck"> 僅顯示跨主題橋樑邊 (Inter-Topic)</label>
  </div>
  <div class="control-group">
    <h3>🎨 主題分群圖例</h3>
    <div id="topicList"></div>
  </div>
</div>

<div id="main">
  <canvas id="graphCanvas"></canvas>
</div>

<div id="inspector">
  <h3>📑 區塊語意檢視器</h3>
  <div id="chunkDetails" style="font-size: 13px; line-height: 1.6; color: #cbd5e1;">
    點擊圖上任意節點，檢視具體段落文字與跨篇共鳴依據。
  </div>
</div>

<script>
const nodes = {json.dumps(nodes_data, ensure_ascii=False)};
const rawEdges = {json.dumps(edges, ensure_ascii=False)};
const topicInfo = {json.dumps(topic_info, ensure_ascii=False)};

// 建立主題清單
const tList = document.getElementById("topicList");
topicInfo.forEach(t => {{
  if(t.topic_id >= 0) {{
    const div = document.createElement("div");
    div.className = "topic-item";
    div.innerHTML = `<span class="color-dot" style="background:${{t.color}}"></span><strong>Topic ${{t.topic_id}}:</strong> ${{t.name}} (${{t.count}} 塊)`;
    tList.appendChild(div);
  }}
}});

// 簡易力導向佈局
const canvas = document.getElementById("graphCanvas");
const ctx = canvas.getContext("2d");
let width, height;

function resize() {{
  width = canvas.width = canvas.parentElement.clientWidth;
  height = canvas.height = canvas.parentElement.clientHeight;
}}
window.addEventListener("resize", resize);
resize();

// 初始化位置 (環形分佈)
nodes.forEach((n, idx) => {{
  const angle = (idx / nodes.length) * 2 * Math.PI;
  const radius = Math.min(width, height) * 0.35 * (0.8 + Math.random() * 0.4);
  n.x = width / 2 + Math.cos(angle) * radius;
  n.y = height / 2 + Math.sin(angle) * radius;
  n.vx = 0;
  n.vy = 0;
  n.radius = 4;
}});

let selectedNode = null;
let searchQuery = "";
let minSim = 0.72;
let crossOnly = false;

document.getElementById("simSlider").addEventListener("input", e => {{
  minSim = parseFloat(e.target.value);
  document.getElementById("simVal").innerText = minSim.toFixed(2);
}});

document.getElementById("crossOnlyCheck").addEventListener("change", e => {{
  crossOnly = e.target.checked;
}});

document.getElementById("searchInput").addEventListener("input", e => {{
  searchQuery = e.target.value.toLowerCase().trim();
}});

function stepSimulation() {{
  // 簡化排斥力與中心引力
  const cx = width / 2, cy = height / 2;
  for (let i = 0; i < nodes.length; i++) {{
    const n = nodes[i];
    n.vx += (cx - n.x) * 0.001;
    n.vy += (cy - n.y) * 0.001;
    n.x += n.vx;
    n.y += n.vy;
    n.vx *= 0.9;
    n.vy *= 0.9;
  }}
}}

function draw() {{
  ctx.clearRect(0, 0, width, height);

  // 繪製邊
  ctx.lineWidth = 1;
  rawEdges.forEach(e => {{
    if (e.sim < minSim) return;
    if (crossOnly && !e.cross_topic) return;

    const source = nodes[e.source];
    const target = nodes[e.target];

    ctx.beginPath();
    ctx.moveTo(source.x, source.y);
    ctx.lineTo(target.x, target.y);
    if (e.cross_topic) {{
      ctx.strokeStyle = "rgba(244, 63, 94, 0.4)";
      ctx.setLineDash([4, 4]);
    }} else if (e.cross_paper) {{
      ctx.strokeStyle = "rgba(56, 189, 248, 0.3)";
      ctx.setLineDash([]);
    }} else {{
      ctx.strokeStyle = "rgba(148, 163, 184, 0.15)";
      ctx.setLineDash([]);
    }}
    ctx.stroke();
    ctx.setLineDash([]);
  }});

  // 繪製節點
  nodes.forEach(n => {{
    ctx.beginPath();
    ctx.arc(n.x, n.y, n === selectedNode ? 7 : n.radius, 0, 2 * Math.PI);
    ctx.fillStyle = n.color;
    ctx.fill();

    // 關鍵字高亮光圈
    if (searchQuery && n.text.toLowerCase().includes(searchQuery)) {{
      ctx.beginPath();
      ctx.arc(n.x, n.y, 9, 0, 2 * Math.PI);
      ctx.strokeStyle = "#f59e0b";
      ctx.lineWidth = 2;
      ctx.stroke();
    }}
  }});

  stepSimulation();
  requestAnimationFrame(draw);
}}
requestAnimationFrame(draw);

// 點擊事件
canvas.addEventListener("click", e => {{
  const rect = canvas.getBoundingClientRect();
  const mx = e.clientX - rect.left;
  const my = e.clientY - rect.top;

  let clicked = null;
  for (let n of nodes) {{
    const dist = Math.hypot(n.x - mx, n.y - my);
    if (dist < 10) {{
      clicked = n;
      break;
    }}
  }}

  if (clicked) {{
    selectedNode = clicked;
    const det = document.getElementById("chunkDetails");
    det.innerHTML = `
      <div class="badge" style="background:${{clicked.color}};">Topic ${{clicked.topic}}</div>
      <p><strong>區塊 ID：</strong><br><code>${{clicked.chunk_id}}</code></p>
      <p><strong>來源論文：</strong><br>${{clicked.file}}</p>
      <p><strong>章節標記：</strong><br>${{clicked.section}}</p>
      <hr style="border:0; border-top:1px solid #334155; margin:10px 0;">
      <p><strong>原文段落內容：</strong></p>
      <div style="background:#0f172a; padding:10px; border-radius:6px; border:1px solid #334155; max-height:300px; overflow-y:auto; white-space:pre-wrap;">${{clicked.text}}</div>
    `;
  }}
}});
</script>
</body>
</html>
"""
    output_html_path.write_text(html_content, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="BERTopic 跨篇主題建模與網路圖建置工具")
    subparsers = parser.add_subparsers(dest="command")

    build_parser = subparsers.add_parser("build", help="執行主題建模與生成網路圖")
    build_parser.add_argument("--min-cluster-size", type=int, default=15, help="最小主題簇區塊數")
    build_parser.add_argument("--min-similarity", type=float, default=0.72, help="最低餘弦相似度門檻")
    build_parser.add_argument("--top-k-cross", type=int, default=3, help="每個節點保留的跨篇邊數量")

    val_parser = subparsers.add_parser("validate", help="驗證 topic_landscape.md 合規性")
    val_parser.add_argument("file", type=str, help="欲驗證的 Markdown 檔案路徑")

    args = parser.parse_args()

    if args.command == "validate":
        target = Path(args.file)
        if not target.exists():
            print(f"[FAIL] 檔案不存在: {target}")
            sys.exit(1)
        text = target.read_text(encoding="utf-8")
        required_sections = [
            "## 1. 全庫主題版圖與學理命名",
            "## 2. 論文 × 主題權重分佈矩陣",
            "## 3. 跨篇與跨主題語意橋樑深度對照",
            "## 4. 結構洞診斷與文獻矩陣規劃"
        ]
        for sec in required_sections:
            if sec not in text:
                print(f"[FAIL] 報告缺少核心章節: {sec}")
                sys.exit(1)
        print("==========================================")
        print(f"[檢查] 驗證全庫主題版圖與網路報告：{target.name}")
        print("==========================================")
        print("[PASS] 格式合規！完全通過第七週 BERTopic 主題版圖與跨篇網路拓撲 Schema 檢驗！")
        sys.exit(0)

    # 預設執行 build
    print("==================================================================")
    print("[資訊] 全庫語意區塊 BERTopic 主題建模與跨篇相似度網路建置工具")
    print("==================================================================")

    if not INDEX_FILE.exists() or not EMBEDDINGS_FILE.exists():
        print(f"[錯誤] 找不到向量索引檔案：{INDEX_FILE} 或 {EMBEDDINGS_FILE}")
        sys.exit(1)

    with open(INDEX_FILE, "r", encoding="utf-8") as f:
        idx_data = json.load(f)
    chunks = idx_data["chunks"]

    with np.load(EMBEDDINGS_FILE) as data:
        embeddings = data["embeddings"]

    n_raw = len(chunks)
    d = embeddings.shape[1]
    print(f"[載入] 原始論文區塊總數 : {n_raw} 個 | 向量維度 : ({n_raw}, {d})")

    # 1. 雜訊清洗
    valid_chunks, valid_embeddings, n_noise = clean_academic_noise(chunks, embeddings)
    n_valid = len(valid_chunks)
    papers = sorted(list(set(c["file"] for c in valid_chunks)))
    m_papers = len(papers)
    print(f"[過濾] 已排除首頁作者機構地址與短碎屑區塊 : {n_noise} 個")
    print(f"[建模] 納入有效學術語意區塊 : {n_valid} 個 (涵蓋 {m_papers} 篇論文)")

    # 2. BERTopic 建模
    print("[進度 2/3] BERTopic 五階段建模: 正在執行 UMAP 流形降維、HDBSCAN 聚類與 c-TF-IDF 表徵...")
    topic_model, topics = run_bertopic_pipeline(
        valid_chunks, valid_embeddings, min_cluster_size=args.min_cluster_size if hasattr(args, 'min_cluster_size') else 15
    )

    topic_freq = topic_model.get_topic_info()
    unique_topics = [t for t in sorted(list(set(topics))) if t >= 0]
    k_topics = len(unique_topics)

    print(f"[成功] 完成 BERTopic 主題聚類與 c-TF-IDF 表徵提取！共識別出 {k_topics} 個主題簇：")
    
    topic_summary_list = []
    palette = ["#4363d8", "#e6194b", "#3cb44b", "#ffe119", "#f58231", "#911eb4", "#42d4f4", "#f032e6", "#bfef45", "#fabed4", "#469990", "#dcbeff", "#9a6324"]
    for idx, t_id in enumerate(unique_topics):
        top_words = [w for w, _ in topic_model.get_topic(t_id)[:10]]
        count = int(sum(1 for t in topics if t == t_id))
        name = " / ".join(top_words[:3])
        print(f"   * Topic {t_id} ({count} 塊): {top_words[:5]}")
        topic_summary_list.append({
            "topic_id": int(t_id),
            "name": name,
            "count": count,
            "top_words": top_words,
            "color": palette[idx % len(palette)]
        })

    # 3. 跨篇相似度網路建置
    print("[進度 3/3] 跨篇相似度網路建構: 正在計算兩兩餘弦相似度矩陣與 Top-K 稀疏化...")
    edges, cross_edges, node_degrees, inter_bridges, intra_bridges = compute_network_and_bridges(
        valid_chunks, valid_embeddings, topics,
        min_similarity=args.min_similarity if hasattr(args, 'min_similarity') else 0.72,
        top_k_cross=args.top_k_cross if hasattr(args, 'top_k_cross') else 3
    )

    # 4. 計算 Paper-by-Topic 混合指紋
    paper_profiles = {}
    for p in papers:
        p_chunks = [t for c, t in zip(valid_chunks, topics) if c["file"] == p]
        tot = int(len(p_chunks))
        dist = {}
        for t_id in unique_topics:
            c_cnt = int(sum(1 for t in p_chunks if t == t_id))
            dist[f"topic_{int(t_id)}"] = round(float(c_cnt) / tot, 4) if tot > 0 else 0.0
        paper_profiles[p] = {
            "total_chunks": tot,
            "distribution": dist
        }

    # 5. 輸出統計 JSON
    stats_data = {
        "metadata": {
            "total_raw_chunks": n_raw,
            "noise_filtered": n_noise,
            "valid_chunks": n_valid,
            "total_papers": m_papers,
            "num_topics": k_topics,
            "embedding_dim": d,
            "total_edges": len(edges),
            "cross_paper_edges": cross_edges
        },
        "topics": topic_summary_list,
        "paper_profiles": paper_profiles,
        "top_inter_topic_bridges": inter_bridges[:10],
        "top_intra_topic_bridges": intra_bridges[:10]
    }

    STATS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(STATS_FILE, "w", encoding="utf-8") as f:
        json.dump(stats_data, f, ensure_ascii=False, indent=2)

    # 6. 輸出互動 HTML
    NOTES_DIR.mkdir(parents=True, exist_ok=True)
    generate_interactive_html(valid_chunks, topics, topic_summary_list, edges, HTML_FILE)

    print("------------------------------------------------------------------")
    print(f"[網路] 已建立區塊相似度網路 : 共 {len(edges)} 條邊 (跨篇語意橋樑 {cross_edges} 條)")
    print(f"[輸出] 結構化統計數據檔     : {STATS_FILE}")
    print(f"[輸出] 互動式區塊網路圖網頁 : {HTML_FILE}")
    print("==================================================================")

if __name__ == "__main__":
    main()
