---
name: academic-reading-card
description: >
  當使用者需要對單篇已採納之學術論文（位於 01_papers/extracted_text/ 的 Markdown 檔案）進行深度批判精讀、
  解剖理論架構與方法學效度威脅、提取精準實證統計數據，並結構化提煉產出符合七維標準的
  原子學術閱讀卡片（儲存於 02_notes/cards/）時，請使用本 Skill。
  本 Skill 具備對抗性審稿人思維、嚴格事實錨定紀律，並能主動讀取 PROJECT.md 
  將論文發現精準映射至 PROJECT.md 現行的全部研究問題。
version: "1.0"
author: "AI Agent 課程"
tags:
  - 學術精讀
  - 閱讀卡片
  - 批判性思考
  - 效度威脅
  - Zettelkasten
---

# 學術論文批判精讀與標準閱讀卡片化 Skill (academic-reading-card)

## 任務目標
針對工作區 `01_papers/extracted_text/` 目錄下的單篇 Markdown 論文，執行解剖級的批判精讀，防禦 AI 生成幻覺，並結構化產出符合「七維標準 Schema」的獨立原子閱讀卡片，儲存至 `02_notes/cards/` 目錄。

## 核心紀律規範 (Core Disciplines)
1. **嚴格事實錨定（Strict Grounding）：** 所有研究發現、數據與方法學細節，必須完全基於本機 Markdown 文本。嚴禁使用預訓練常識捏造樣本數、統計值或量表名稱。
2. **對抗性審稿人視角（Adversarial Reviewer）：** 拒絕公關式讚美。從「理論依據與因果邏輯」、「方法學嚴謹度與效度威脅」、「生態效度與外推邊界」三大構面切入批判。
3. **情境適配與防硬填原則（Anti-Forced Filling）：**
   - 綜述/立場文無單一理論框架時，誠實標註「無特定單一理論框架」。
   - 無人類受試者或無量化數據時，如實標註「不適用」或「無量化統計檢定」。
   - 與特定 RQ 無直接關聯時，果斷標明「與本 RQ 無直接關聯」，絕不生搬硬套。

## 六步執行流程 (SOP)
1. **定位目標論文與研讀全文：** 讀取指定的 `01_papers/extracted_text/*.md` 全文，必要時調用向量檢索驗證細節。
2. **主動讀取專案規格（PROJECT.md Alignment）：** 讀取根目錄 `PROJECT.md`，獲取研究題目、生效論文版本與現行的全部研究問題（編號、標題與數量皆以該檔為準），奠定第六維度映射基礎。
3. **啟動對抗性審查：** 參照 `resources/review_criteria.md`，挑剔理論漏洞、效度威脅（內部/工具/生態）與邊界條件。
4. **事實錨定與情境適配：** 提取真實統計值（F, t, p, r, ηp²）或質性主題；錨定 2-3 句具代表性之核心引述與頁碼。
5. **七維 Schema 結構化輸出：** 依照 `resources/card_template.md` 規範與 `examples/sample_reading_card.md` 範例產出卡片。
6. **持久化落盤與驗證：** 命名為 `card_{發表年份}_{第一作者英文姓氏}_{核心概念縮寫}.md`，存入 `02_notes/cards/`，並執行 `scripts/validate_card.py` 驗證合規性。
