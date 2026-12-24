#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
validate_card.py: 檢查文獻閱讀卡片是否符合七維標準 Schema
使用方式: python validate_card.py <卡片路徑>
"""

import sys
import re
from pathlib import Path

REQUIRED_DIMENSIONS = [
    ("## 1. 文獻元數據與引用標識", "第一維度：元數據與引用標識"),
    ("## 2. 核心研究問題與理論框架", "第二維度：核心研究問題與理論框架"),
    ("## 3. 研究設計與實證方法論", "第三維度：研究設計與實證方法論"),
    ("## 4. 關鍵實證數據與核心發現", "第四維度：關鍵實證數據與核心發現"),
    ("## 5. 批判性審視與方法學盲點", "第五維度：批判性審視與方法學盲點"),
    ("## 6. 對本研究 PROJECT.md 的直接啟發", "第六維度：對本研究的直接啟發"),
    ("## 7. 核心原文引述與出處錨點", "第七維度：核心原文引述與出處錨點")
]

REQUIRED_FRONTMATTER_FIELDS = [
    "type", "card_version", "bibtex_key", "title",
    "first_author", "year", "journal", "doi", "source_md", "tags"
]

def find_project_file():
    for parent in Path(__file__).resolve().parents:
        if (parent / "PROJECT.md").exists():
            return parent / "PROJECT.md"
    return Path("PROJECT.md")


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


def validate_card_file(filepath: Path) -> bool:
    if not filepath.exists():
        print(f"[錯誤] 檔案不存在: {filepath}")
        return False

    text = filepath.read_text(encoding="utf-8")
    errors = []
    rq_ids = [rid for rid, _ in load_project_rqs(find_project_file())]
    if not rq_ids:
        errors.append("無法自根目錄 PROJECT.md 讀取現行研究問題，未能檢查 RQ 映射")

    # 1. 檢查 YAML Frontmatter
    if not text.startswith("---"):
        errors.append("缺少 YAML Frontmatter 起始符號 '---'")
    else:
        parts = text.split("---", 2)
        if len(parts) < 3:
            errors.append("YAML Frontmatter 未正確閉合")
        else:
            fm_content = parts[1]
            for field in REQUIRED_FRONTMATTER_FIELDS:
                if not re.search(rf"^{field}\s*:", fm_content, re.MULTILINE):
                    errors.append(f"YAML Frontmatter 缺少必填欄位: '{field}'")

    # 2. 檢查七大標準維度標題
    for header, name in REQUIRED_DIMENSIONS:
        if header not in text:
            errors.append(f"缺少標題: {header} ({name})")

    # 3. 檢查第六維度對 RQ 的映射結構
    if "## 6. 對本研究 PROJECT.md 的直接啟發" in text:
        for rid in rq_ids:
            if not re.search(rf"對\s*{rid}(?!\d)", text):
                errors.append(f"第六維度缺少 '對 {rid}' 的映射分析或關聯標註（依 PROJECT.md 現行研究問題）")
        if "本研究可推進的空間" not in text and "Research Gap" not in text:
            errors.append("第六維度缺少 '本研究可推進的空間 (Research Gap)'")

    # 4. 檢查第七維度是否有引言
    if "## 7. 核心原文引述與出處錨點" in text:
        sec7 = text.split("## 7. 核心原文引述與出處錨點")[-1]
        quotes = re.findall(r'(\*".*?"\*|“.*?”|".*?")', sec7, re.DOTALL)
        if len(quotes) < 1:
            errors.append("第七維度未檢測到有效之引號原文引用")

    if errors:
        print(f"❌ 卡片合規驗證失敗 [{filepath.name}]:")
        for err in errors:
            print(f"  - {err}")
        return False
    else:
        print(f"✅ 卡片合規驗證全數通過 [{filepath.name}]！")
        print("  - YAML Frontmatter: 合規")
        print("  - 七大標準維度: 完整存在")
        print(f"  - {'、'.join(rq_ids)} 與 Research Gap: 已映射")
        print("  - 核心原文引述與出處錨點: 已標註")
        return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python validate_card.py <path_to_card.md>")
        sys.exit(1)
    target = Path(sys.argv[1])
    success = validate_card_file(target)
    sys.exit(0 if success else 1)
