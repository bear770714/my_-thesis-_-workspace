"""
matrix_synthesizer.py - 跨篇文獻矩陣批次掃描、RQ 映射統計與合規檢驗工具
支援功能：
1. scan: 批次掃描 02_notes/cards/card_*.md，統計 PROJECT.md 現行各 RQ 覆蓋率
2. validate: 嚴格檢核 02_notes/literature_matrix.md 是否符合第八講講義之雙層次矩陣與三態綜整 Schema
"""

import sys
import re
import yaml
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parents[3]
CARDS_DIR = WORKSPACE_ROOT / "02_notes" / "cards"
PROJECT_FILE = WORKSPACE_ROOT / "PROJECT.md"


def load_project_rqs(project_file):
    """自 PROJECT.md 的「研究問題」章節讀取現行研究問題，回傳 [(編號, 標題), ...]。"""
    if not project_file.exists():
        return []
    text = project_file.read_text(encoding="utf-8-sig", errors="ignore")
    sec = re.search(r"^##[^#\n]*研究問題[^\n]*\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    if not sec:
        return []
    items = re.findall(r"^\s*-\s*\*\*(RQ\d+)\s*([^*\n]*)\*\*", sec.group(1), re.MULTILINE)
    return [(rid, title.strip(" ：:")) for rid, title in items]


def scan_cards():
    print("==================================================================")
    print("[掃描] 卡片庫跨篇掃描與 RQ 映射覆蓋率統計")
    print("==================================================================")
    if not CARDS_DIR.exists():
        print(f"[錯誤] 找不到卡片目錄: {CARDS_DIR}")
        sys.exit(1)

    cards = sorted([c for c in CARDS_DIR.glob("card_*.md") if not c.name.startswith("card_verification_log_")])
    if not cards:
        print(f"[警告] 於 {CARDS_DIR} 未找到任何 card_*.md 檔案！")
        sys.exit(0)

    print(f"[載入] 於 {CARDS_DIR.name} 找到 {len(cards)} 張閱讀卡片：")

    rqs = load_project_rqs(PROJECT_FILE)
    if not rqs:
        print(f"[錯誤] 無法自 {PROJECT_FILE} 讀取現行研究問題！")
        sys.exit(1)
    rq_counts = {rid: 0 for rid, _ in rqs}
    card_details = []

    for c in cards:
        content = c.read_text(encoding="utf-8")
        # 解析 Frontmatter
        fm_match = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
        meta = {}
        if fm_match:
            try:
                meta = yaml.safe_load(fm_match.group(1))
            except Exception:
                pass

        title = meta.get("title", c.stem)
        author = meta.get("first_author", "Unknown")
        year = meta.get("year", "Unknown")

        # 檢測 RQ 映射
        mapped = [rid for rid, _ in rqs if re.search(rf"對\s*{rid}(?!\d).*啟發", content)]
        for rid in mapped:
            rq_counts[rid] += 1

        card_details.append({
            "file": c.name,
            "author_year": f"{author} ({year})",
            "mapped": mapped
        })
        print(f"  * {c.name}: {author} ({year}) -> 映射: {', '.join(mapped) if mapped else '無'}")

    print("------------------------------------------------------------------")
    print("[統計] 核心研究問題 (RQs) 卡片支撐覆蓋度：")
    for rid, title in rqs:
        print(f"  * {rid}（{title}） : {rq_counts[rid]} 篇文獻實質支撐")
    print("==================================================================")


def validate_matrix(matrix_path_str):
    target = Path(matrix_path_str)
    if not target.is_absolute():
        target = WORKSPACE_ROOT / matrix_path_str

    print("==========================================")
    print(f"[檢查] 驗證跨篇文獻矩陣報告：{target.name}")
    print("==========================================")

    if not target.exists():
        print(f"[FAIL] 檔案不存在: {target}")
        sys.exit(1)

    text = target.read_text(encoding="utf-8")

    # 1. Frontmatter 完整性檢驗
    fm_match = re.search(r"^---\n(.*?)\n---", text, re.DOTALL)
    if not fm_match:
        print("[FAIL] 缺少 YAML Frontmatter 元數據區塊！")
        sys.exit(1)

    try:
        fm = yaml.safe_load(fm_match.group(1))
    except Exception as e:
        print(f"[FAIL] YAML 解析錯誤: {e}")
        sys.exit(1)

    required_fields = [
        "type", "matrix_version", "project_title",
        "card_count", "included_cards", "rq_coverage", "created_date"
    ]
    for rf in required_fields:
        if rf not in fm:
            print(f"[FAIL] Frontmatter 缺少必備欄位: {rf}")
            sys.exit(1)

    if fm.get("type") != "literature_matrix":
        print(f"[FAIL] type 欄位必須為 literature_matrix (當前: {fm.get('type')})")
        sys.exit(1)

    # 2. 四大主章節標題檢驗
    required_sections = [
        r"## 1\.\s*卡片庫盤點與\s*RQ\s*映射分佈表",
        r"## 2\.\s*第[一|壹]層矩陣[：|:]\s*跨篇方法學與實證特徵全覽矩陣",
        r"## 3\.\s*第[二|貳]層矩陣[：|:]\s*概念中心與研究問題對映矩陣",
        r"## 4\.\s*跨篇對話三態綜整分析"
    ]
    for sec_pat in required_sections:
        if not re.search(sec_pat, text):
            print(f"[FAIL] 缺少四大主章節之一: {sec_pat}")
            sys.exit(1)

    # 3. 雙矩陣 Markdown 表格語法檢驗 (至少包含兩張表格)
    tables = re.findall(r"\|.*\|.*\n\|[-:\|\s]+\|\n(?:\|.*\|.*\n)+", text)
    if len(tables) < 2:
        print(f"[FAIL] 報告中有效 Markdown 表格數量不足 (找到 {len(tables)} 張，要求至少 2 張雙層次矩陣)")
        sys.exit(1)

    # 4. 三態綜整檢驗 (4.1 共識, 4.2 爭端, 4.3 微差)
    subsections = [
        r"### 4\.1\s*學術共識底座",
        r"### 4\.2\s*學術爭端與理論張力",
        r"### 4\.3\s*情境脈絡與方法微差"
    ]
    for sub_pat in subsections:
        if not re.search(sub_pat, text):
            print(f"[FAIL] 第 4 節缺少必備三態綜整子節: {sub_pat}")
            sys.exit(1)

    # 5. PROJECT.md 現行研究問題覆蓋標記檢驗
    rq_ids = [rid for rid, _ in load_project_rqs(PROJECT_FILE)]
    if not rq_ids:
        print(f"[FAIL] 無法自 {PROJECT_FILE} 讀取現行研究問題！")
        sys.exit(1)
    for rq in rq_ids:
        if not re.search(rf"{rq}(?!\d)", text):
            print(f"[FAIL] 文檔內文缺少對 {rq} 的覆蓋對齊標記（依 PROJECT.md 現行研究問題）！")
            sys.exit(1)

    print("[PASS] 格式合規！完全通過第八週雙層次文獻矩陣與三態綜整分析 Schema 檢驗！")
    print(f"  * 納入卡片數: {fm.get('card_count')} 張")
    print(f"  * 包含表格數: {len(tables)} 張")
    print(f"  * 三態分析完整度: 4.1 共識 / 4.2 爭端 / 4.3 微差 全部齊全")
    sys.exit(0)


def main():
    if len(sys.argv) < 2:
        print("用法:")
        print("  python matrix_synthesizer.py scan")
        print("  python matrix_synthesizer.py validate <path_to_literature_matrix.md>")
        sys.exit(1)

    cmd = sys.argv[1].lower()
    if cmd == "scan":
        scan_cards()
    elif cmd == "validate":
        if len(sys.argv) < 3:
            print("請指定欲驗證的 markdown 檔案路徑！")
            sys.exit(1)
        validate_matrix(sys.argv[2])
    else:
        print(f"[錯誤] 未知指令: {cmd}")
        sys.exit(1)


if __name__ == "__main__":
    main()
