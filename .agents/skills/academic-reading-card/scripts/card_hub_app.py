#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
card_hub_app.py: Card Hub Web 維護與統計工作台 (Streamlit)
使用方式: streamlit run skills/academic_reading_card/scripts/card_hub_app.py
"""

import streamlit as st
from pathlib import Path
import re

st.set_page_config(page_title="Card Hub 學術卡片工作台", layout="wide", page_icon="📚")

WORKSPACE_DIR = Path(__file__).resolve().parents[3]
CARDS_DIR = WORKSPACE_DIR / "02_notes" / "cards"
EXTRACTED_DIR = WORKSPACE_DIR / "01_papers" / "extracted_text"

CARDS_DIR.mkdir(parents=True, exist_ok=True)

st.title("📚 Card Hub 學術閱讀卡片工作台")
st.caption("第六章：單篇批判精讀與標準閱讀卡片化・知識晶體化管理儀表板")

# 1. 側邊欄：統計與進度
all_papers = sorted(list(EXTRACTED_DIR.glob("*.md")))
all_cards = sorted(list(CARDS_DIR.glob("card_*.md")))

st.sidebar.header("📊 文獻進度統計")
total_p = len(all_papers)
total_c = len(all_cards)
rate = (total_c / total_p * 100) if total_p > 0 else 0

st.sidebar.metric("文獻庫總數 (Papers)", total_p)
st.sidebar.metric("已完成卡片 (Cards)", total_c)
st.sidebar.progress(min(1.0, rate / 100.0))
st.sidebar.caption(f"卡片化完成率：{rate:.1f}%")

# 2. 主畫面頁籤
tab1, tab2 = st.tabs(["📑 已整理卡片庫", "⏳ 待整理文獻清單"])

with tab1:
    if not all_cards:
        st.info("目前尚未建立任何閱讀卡片。請依 SOP 驅動 Agent 產出第一張卡片！")
    else:
        card_names = [c.name for c in all_cards]
        selected_card = st.selectbox("請選擇欲檢閱之卡片：", card_names)
        c_path = CARDS_DIR / selected_card
        content = c_path.read_text(encoding="utf-8")
        
        st.subheader(f"卡片檢閱與編輯：{selected_card}")
        edited = st.text_area("Markdown 原始內容：", content, height=500)
        if st.button("💾 儲存並更新卡片檔案"):
            c_path.write_text(edited, encoding="utf-8")
            st.success(f"已成功更新存檔至 {c_path.name}！")

with tab2:
    st.subheader("待整理文獻清單")
    card_stems = [c.stem.replace("card_", "") for c in all_cards]
    pending = []
    for p in all_papers:
        # 簡易比對是否已有卡片
        is_done = any(p.stem.startswith(s[:10]) for s in card_stems)
        if not is_done:
            pending.append(p)
            
    if not pending:
        st.success("🎉 太棒了！在庫所有 Markdown 論文皆已完成標準卡片化！")
    else:
        st.write(f"目前尚有 **{len(pending)}** 篇論文待提煉為閱讀卡片：")
        for idx, p in enumerate(pending, 1):
            col1, col2 = st.columns([3, 2])
            with col1:
                st.write(f"**{idx}. {p.name}**")
            with col2:
                cmd = f"請使用 academic-reading-card Skill，幫我為 01_papers/extracted_text/{p.name} 產出標準閱讀卡片並存入 02_notes/cards/。"
                st.code(cmd, language="text")
