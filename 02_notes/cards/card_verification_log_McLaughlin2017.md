# 第二張閱讀卡片（McLaughlin, 2017）回讀核對與校準檢核紀錄表

- **文獻檔名**：`01_papers/extracted_text/2017_McLaughlin_WHERE_HAS_MY_RECRUITER_GONE_THE_EF.md`
- **卡片檔名**：`02_notes/cards/card_2017_McLaughlin_Recruiter_Trustworthiness_Stages.md`
- **核對日期**：2026-11-26
- **核對人**：研究生與 AI 研究助理

---

### 一、 核心引文與出處頁碼逐字核對結果

| 序號 | 卡片引文摘要 | 原文 Markdown 行號 | 原文 PDF 頁碼與章節錨點 | 逐字吻合度檢驗 | 校準說明 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | *"Recruiter trustworthiness mediated the relationship between timeliness, helpfulness and job pursuit intentions in stage 1..."* | L23 - L31 | **PDF 第 4 頁**<br>(Section: Abstract, p. iii) | **100% 逐字吻合**（摘要核心發現，完整包含三階段中介路徑總結） | 確認出處為論文摘要頁面，文字逐字精確無誤。 |
| **02** | *"Hypothesis 1.A & 1.B: Perceptions of recruiter timeliness, helping behaviors, and trustworthiness will all be significant predictors of job pursuit intentions in (1.A) stage 1 and (1.B) stage 2 of the recruitment process (Figure 1)."* | L587 | **PDF 第 20 頁**<br>(Section: Hypotheses, p. 12) | **100% 逐字吻合**（正式假設陳述文字，標點符號完全一致） | 確認出處為文獻第 20 頁，作為模型 1 之理論核心假設。 |
| **03** | *"Another limitation to recognize is the use of participants’ memory to recall their recruitment experience, instead of studying their perceptions in real-time, as they were experiencing the recruitment process..."* | L2435 - L2443 | **PDF 第 64 頁**<br>(Section: Limitations, p. 56) | **100% 逐字吻合**（作者承認之核心方法學限制，指出三階段回溯記憶可能重疊） | 確認出處為文獻第 64 頁（章節標記 p. 56），分毫不差。 |

---

### 二、 實證數據與核心發現精確核對

- **樣本量 (N)**：
  - 初始階段 1：$N = 220$（全數具備專業招募員接觸經驗，通過資格題篩選）。
  - 階段 2（面試）：$N = 177$（自然歷程流失，43 人未進入面試）。
  - 階段 3（錄取決定）：$N = 172$（5 人未進入錄取通知階段）。
- **關鍵回歸與中介檢定指標（逐一核對 Markdown 第 1380～1870 行）**：
  - **階段 1**：$F(3, 186) = 23.11, p < .001, R_{adj}^2 = .26$。中介檢定中，可信賴性 $\beta = 0.42, p < .001$，及時性與協助性直接效果降為不顯著，確認完全中介。
  - **階段 2**：$F(3, 152) = 15.73, p < .001, R_{adj}^2 = .22$。及時性直接效果顯著（$\beta = 0.23, p = .011$），可信賴性呈部分中介。
  - **階段 3**：$F(3, 143) = 24.59, p < .001, R_{adj}^2 = .33$。協助性（$\beta = 0.33, p = .001$）最為關鍵。
- **量表信度 ($\alpha$)**：
  - Timeliness: .68 (S1), .73 (S2), .81 (S3)
  - Helpfulness: .75 (S1), .85 (S2), .88 (S3)
  - Trustworthiness: .88 (S1), .82 (S2), .81 (S3)
  - Job Pursuit Intentions: .77 (S1), .88 (S2), .83 (S3)

---

### 三、 與目前研究問題（RQ1-RQ3）之對應核實

1. **對 RQ1（角色位置、角色期待與實務困難）**：
   - 該文實證了招募存在顯著的「階段性任務差異」。這有力啟發我們分析新訓中心在營招募時，專職招募員與幹部招募員各自承擔的「階段性角色責任」——專職招募員聚焦於入伍初期的破冰與宣導（類似 Stage 1），幹部招募員則在日常管教中貫穿面試、體檢與下部隊轉服輔導（跨越 Stage 2 與 Stage 3）。
2. **對 RQ2（可信賴性與互動調整）**：
   - 實證數據證明在進入求職決策前，「可信賴性（Trustworthiness）」是及時性與協助性能否發揮效果的關鍵橋樑。這提醒我們在質性訪談中追問招募員：*在面對新兵時，光是積極宣導（Helpfulness）是否不夠？如何透過真誠坦白（Integrity）先取得信任？*
3. **對 RQ3（新兵反應與關係建立）**：
   - 新兵入伍時的防衛與質疑，若未被招募人員及時化解並轉化為信任感，後續各項福利說明都難以引起共鳴。McLaughlin 的數據為 RQ3 提供了強有力的心理機制支持。
4. **Research Gap 推進空間**：
   - McLaughlin 的研究完全依賴求職者單向填寫問卷，缺乏招募人員的主體視角，且未能記錄即時互動中的微觀協商。本論文以雙主體半結構訪談切入，正好打開此互動實踐的黑盒子。

---

### 四、 腳本合規驗證結果
- 執行指令：`python skills/academic_reading_card/scripts/validate_card.py 02_notes/cards/card_2017_McLaughlin_Recruiter_Trustworthiness_Stages.md`
- 驗證狀態：**全數通過（Exit code 0）**
  - YAML Frontmatter：合規且完整
  - 七大標準構面：無遺漏
  - RQ1-RQ3 與 Research Gap：精準映射
  - 原文引述與出處錨點：皆具備且經雙向核對
