---
name: topic-network-explorer
description: >
  當使用者需要對工作區全庫文獻（01_papers/vector_index.json 與 vector_embeddings.npz）
  執行區塊級 BERTopic 跨篇主題建模、建構跨篇語意區塊相似度網路與互動式網路圖
  （02_notes/topic_chunk_network.html）、為主題簇進行學理命名、剖析論文 × 主題混合指紋、
  找出主題內與跨主題語意橋樑、診斷結構洞（Structural Holes, Burt 1992），
  並產出或驗證 02_notes/topic_landscape.md 全庫主題版圖報告時，請使用本 Skill。
  本 Skill 也為第八週文獻矩陣（literature-matrix-synthesizer）規劃概念列軸。
version: "1.0-rebuilt"
author: "AI Agent 課程（第七週）；SKILL.md 依講義重建"
tags:
  - BERTopic
  - 主題建模
  - 語意網路
  - 結構洞
  - 文獻計量
---

# 全庫主題建模與語意區塊網路探索 Skill (topic-network-explorer)

> **重建說明（2026-12-17）：** 原始 SKILL.md 遺失，課程資料夾與備份中均無原檔。
> 本檔依《07_基於BERTopic之跨篇主題建模與語意區塊互動網路圖.pdf》第 2 頁（模組結構）、
> 第 12–16 頁（六步 SOP、命令列操作、四大分析維度、標準提示詞）重建，
> 並對齊 `scripts/build_topic_network.py` 的實際參數與驗證規則。
> 講義所列 `resources/topic_landscape_template.md`、`resources/bertopic_network_criteria.md`、
> `examples/sample_topic_landscape.md` 同樣遺失；其必要規範已併入下方「報告 Schema」與「品質規準」。

## 任務目標
將第五週建立的本地向量索引，從「被動問答檢索器」升級為「全局知識拓撲探測儀」：
以區塊為單位執行 BERTopic 主題聚類，建立跨篇優先的語意相似度網路，
產出可互動的網路圖與一份結構化的全庫主題版圖報告 `02_notes/topic_landscape.md`，
作為第八週概念矩陣分軸與第九週研究空白鎖定的依據。

## 核心紀律規範 (Core Disciplines)
1. **嚴格事實錨定：** 主題命名、橋樑解讀與結構洞判斷，只能依據 `01_papers/topic_network_stats.json` 的統計數據與對應區塊原文（`01_papers/extracted_text/*.md`）。報告中引用的每一個 `chunk_id` 都必須真實存在於 `topic_network_stats.json` 或 `01_papers/vector_index.json`。嚴禁捏造區塊、關鍵字或統計值。
2. **學理命名，禁止照抄碎詞：** 主題名稱必須具備「核心對象 + 機制／方法 + 學術脈絡」三要素，不可直接把 c-TF-IDF 關鍵字串接成名稱。
3. **雜訊主題誠實標註：** 由數值表格、機構地址、版權聲明或書目殘渣形成的主題簇，應標明為雜訊或背景簇，不得硬套學理意義。
4. **先確認再覆寫：** `build` 會覆寫 `01_papers/topic_network_stats.json` 與 `02_notes/topic_chunk_network.html`。執行前須向研究者說明將覆寫的檔案並取得同意（HITL）。
5. **研究範圍對齊：** 結構洞與矩陣分軸建議必須對齊根目錄 `PROJECT.md` 的現行研究問題（編號與數量以該檔為準），不得以演算法分群取代研究者的概念判斷。

## 六步執行流程 (SOP)
1. **前置檢查：** 確認 `01_papers/vector_index.json`、`01_papers/vector_embeddings.npz` 與 `PROJECT.md` 存在且對齊；讀取 `PROJECT.md` 的研究題目、生效論文版本與現行全部研究問題。若索引早於最新入庫文獻，先提醒研究者重建索引（`build_paper_index`）。
2. **執行計算與渲染：** 取得研究者同意後，於工作區根目錄執行：
   ```
   python skills/topic_network_explorer/scripts/build_topic_network.py build
   ```
   依文獻庫規模可調整參數（預設值如下）：
   ```
   python skills/topic_network_explorer/scripts/build_topic_network.py build --min-cluster-size 15 --min-similarity 0.72 --top-k-cross 3
   ```
   腳本會完成首頁機構與文末書目雜訊過濾、BERTopic 五階段建模（UMAP／HDBSCAN／離群值收斂／雙連詞詞袋／c-TF-IDF）與跨篇優先 Top-K 稀疏化，並輸出 `01_papers/topic_network_stats.json` 與 `02_notes/topic_chunk_network.html`。
3. **主題表徵學理命名：** 讀取每個 Topic 的 Top 10 c-TF-IDF 關鍵字與中心代表性區塊原文，依「核心對象 + 機制／方法 + 學術脈絡」命名。
4. **論文 × 主題混合指紋剖析：** 依 `paper_profiles` 數據，區分「單一主題深耕型標竿論文」（適合作為第八週單一構面的基準）與「跨主題複合型橋樑論文」（應優先納入精讀卡片庫）。
5. **跨篇橋樑與結構洞診斷：** 解讀 `top_intra_topic_bridges` 與 `top_inter_topic_bridges`。講義所稱的 `topic_connectivity_and_holes` 欄位，現行腳本並未輸出（實際欄位為 `metadata`、`topics`、`paper_profiles`、`top_inter_topic_bridges`、`top_intra_topic_bridges`）；結構洞須依各主題簇規模（`topics`）與兩簇之間跨主題橋樑的有無與多寡自行統計判斷，並在報告中寫明計算方式：
   - 主題內跨篇橋樑：不同作者對同一問題的共識匯流或實證對立。
   - 跨主題語意橋樑：兩個主題簇在特定段落上的跨界結合點；至少挑出 3 座並對照原文段落。
   - 結構洞：兩簇各自內部密集、彼此跨篇橋樑邊卻異常稀疏者，標記為潛在研究空白，並據以規劃第八週 `02_notes/literature_matrix.md` 的概念列軸。
6. **持久化寫入與自動化驗證：** 將完整報告寫入 `02_notes/topic_landscape.md`，再執行：
   ```
   python skills/topic_network_explorer/scripts/build_topic_network.py validate 02_notes/topic_landscape.md
   ```
   須出現 `[PASS]`。另須人工抽查報告中的 `chunk_id` 是否真實存在（validate 只檢查章節結構）。

## 報告 Schema（`02_notes/topic_landscape.md`）
報告開頭列出建置時間、分析工具、資料來源（有效區塊數與論文篇數）與網路規模（總邊數、跨篇橋樑邊數）。正文必須包含以下四個章節標題（validate 逐字比對）：
- `## 1. 全庫主題版圖與學理命名`：主題編號、區塊數、代表性 c-TF-IDF 關鍵詞、學理命名與研究範疇定位。
- `## 2. 論文 × 主題權重分佈矩陣`：各篇論文的主題配比，標出標竿論文與橋樑論文。
- `## 3. 跨篇與跨主題語意橋樑深度對照`：橋樑區塊配對（chunk_a ↔ chunk_b）、相似度、原文摘錄與學術意義。
- `## 4. 結構洞診斷與文獻矩陣規劃`：結構洞清單、判斷依據，以及對齊 PROJECT.md 研究問題的矩陣列軸建議。

## 品質規準
- **網路退化陷阱：** 避免「毛球效應」（保留過多中低相似度邊）與「同篇自戀效應」（同篇相鄰段落互連）；若跨篇邊比例偏低，調高 `--min-similarity` 或調整 `--top-k-cross`。
- **主題數量：** 主題簇過多或過碎時調高 `--min-cluster-size`；過少時調低。
- **方法學引用：** 寫入論文方法章時，BERTopic 引用 Grootendorst (2022)，結構洞引用 Burt (1992)；須以實際讀過的文獻為準。

## 標準提示詞（講義第 16 頁）
> 請啟動 topic-network-explorer 技能，讀取我工作區的 01_papers/topic_network_stats.json 與 PROJECT.md，為我完整解析目前文獻庫的 BERTopic 主題簇、各篇論文的主題混合指紋與跨篇語意橋樑。請特別幫我挑出連接不同主題簇之間最重要的 3 座「跨主題語意橋樑（Inter-Topic Bridges）」對照原文段落，診斷目前文獻網路中的「結構洞（Structural Holes）」，並確認產出的 02_notes/topic_landscape.md 已通過 build_topic_network.py validate 驗證！
