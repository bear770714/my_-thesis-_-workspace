---
type: research_team_blueprint
blueprint_version: "1.0"
project_title: "同為招募者，何以互動有別？新訓中心專職與幹部招募員的組織溝通與說服實踐"
topology_pattern: "Orchestrator-Worker + Sequential Pipeline + Adversarial Audit"
agent_count: 4
hitl_gates: 2
created_date: "2026-12-10"
---

# 學術研究多代理團隊設計藍圖：新訓中心專職與幹部招募員角色互動研究團隊

## 1. 團隊總覽與協作拓撲選型 (Team Overview & Topology Selection)

- **設計目標與克服之單代理極限：** 本研究從組織溝通與人際說服的角度，探討中部地區陸軍新訓單位中，專職招募員與幹部招募員於義務役新兵志願役轉服招募過程中的組織溝通與說服實踐，並需橫向綜整角色理論（Role Theory，主架構）、建議反應理論（Advice Response Theory, ART）、招募者可信賴性（Trustworthiness）與真實工作預覽（Realistic Job Preview, RJP）等跨領域文獻，嚴格對接 `PROJECT.md` 之五大研究問題（RQ1–RQ5）。若由單一對話視窗同時進行檢索、撰稿與自我審查，極易因長文本上下文稀釋而遺漏出處錨點，或產生「自寫自審」的確認偏誤。透過四代理角色專責化與強制上下文隔離，確保所有文獻主張皆可回溯至本機原文。
- **採行協作拓撲組合：** 採「**PI 主導之協調者派工（Orchestrator-Worker）為骨幹，單節寫作採順序流水線（Sequential Pipeline），事實核對採隔離對抗審查（Adversarial Audit）**」之混合拓撲；遇跨理論構面（如同時檢索 Role Theory 與 RJP）時，可由協調總監平行分派檢索子代理分別查詢證據。
- **前置依據檔案：**
  - 研究規格書：`PROJECT.md`
  - 文獻比較矩陣：`02_notes/literature_matrix.md`
  - 學術空白報告：`02_notes/research_gap_statement.md`（註：目前尚未產出，後續將補齊並納入對齊）
  - 本機向量索引：`01_papers/vector_index.json`

---

## 2. 角色名冊與最小權限邊界表 (Role Roster & Least-Privilege Boundaries)

> 注意：人類研究者（Human Principal Investigator，PI）為研究團隊總主持人，掌握選題方向、理論詮釋、訪談場域倫理去識別化與最終修訂裁決權，不計入 AI 代理數量。

| 角色名稱 | 核心職責與任務邊界 | 授權工具與可讀目錄 | 允許寫入路徑 | 明確禁止事項（防越權紅線） |
| :--- | :--- | :--- | :--- | :--- |
| **協調與大綱總監**<br>(Orchestrator / Planner) | 解析 `PROJECT.md`（RQ1–RQ5）與 `02_notes/literature_matrix.md`，拆解第二章各小節寫作目標並追蹤交接狀態 | 唯讀 `PROJECT.md`、`02_notes/` | `03_drafts/_outline_plan.md` | 禁止直接撰寫正式章節段落；禁止跳過 HITL 閘門派工；禁止未經檢索編造引文 |
| **實證檢索員**<br>(Evidence Retriever) | 依 `PROJECT.md` 雙語關鍵字（如 Role Conflict、RJP、Recruiter Trustworthiness）檢索本機文獻庫，整合閱讀卡片與 RAG 段落為實證證據清單 | `search_paper_chunks`、唯讀 `02_notes/cards/`、`01_papers/` | `03_drafts/_evidence_list.md` | 禁止更動 `01_papers/`；禁止改寫正式草稿；禁止撰寫未附原文出處之推論 |
| **學術撰稿員**<br>(Academic Drafter) | 嚴格依大綱與實證證據清單起草「概念中心」段落，遵循 APA 第七版格式與雙語術語標註 | 唯讀 `03_drafts/_outline_plan.md`、`03_drafts/_evidence_list.md` | `03_drafts/02_literature_review_draft.md` | 禁止憑預訓練常識補寫實證證據清單外之統計數據、年份或文獻；禁止修改 `_evidence_list.md` |
| **事實稽核與方法審稿人**<br>(Fact Auditor & Critic) | 於完全隔離的新脈絡中逐句核對草稿與原文，揪出無錨點主張、概念混淆與推論過度處 | `search_paper_chunks`、唯讀 `03_drafts/` 與 `02_notes/` | `03_drafts/_audit_report.md` | 禁止直接修改草稿正文；禁止讀取撰稿過程的對話辯護；禁止修改 `01_papers/` |

---

## 3. 結構化交接契約與人類審查閘門 (Handoff Artifacts & HITL Gates)

### 3.1 交接工件規範（Shared Workspace Artifacts）
1. **大綱計畫書（`03_drafts/_outline_plan.md`）：** 針對每個小節明列「概念主題句」、「對應 RQ 編號（RQ1–RQ5）」、「核心理論構面（Role Theory / ART / Trustworthiness / RJP）」與「待檢索中英文查詢清單」。
2. **實證證據清單（`03_drafts/_evidence_list.md`，Evidence List）：** 採編號條目 `[EV-01]`、`[EV-02]` 紀錄，每筆必須包含 `作者 (年份)`、`對應檔案與頁碼/Chunk 標籤`、`原文關鍵句摘錄` 及 `繁體中文事實摘要`。
3. **章節草稿（`03_drafts/02_literature_review_draft.md`）：** 每個主張句尾必須標註引用來源與對應證據編號（如 `...[EV-03]`），以概念為中心整合論述，嚴禁以作者人名報流水帳。
4. **事實稽核報告（`03_drafts/_audit_report.md`）：** 逐段產出四態判定表——`[通過]`（原文完全支持）、`[證據不足]`（需補充檢索）、`[疑似錯引]`（數據、年份或作者與原文不符）、`[推論過度]`（將限制情境過度外推）。

### 3.2 強制人類暫停點（Human-in-the-Loop Gates）
- **HITL Gate 1（大綱與實證證據清單核定閘門）：** 當 `03_drafts/_outline_plan.md` 與 `03_drafts/_evidence_list.md` 產出後，主協調代理必須暫停並呈報人類 PI；確認理論構面與納入文獻覆蓋度無誤後，方可啟動學術撰稿員。
- **HITL Gate 2（稽核報告衝突裁決閘門）：** 當 `03_drafts/_audit_report.md` 完成後，主協調代理必須暫停並呈現所有 `[疑似錯引]`、`[證據不足]` 與 `[推論過度]` 條目；由人類 PI 裁定修正方向或補充檢索後再行定稿。

---

## 4. Antigravity 2.0 派工與隔離驗證試跑計畫 (Orchestration & Pilot Protocol)

- **派工模式設定：** 採用 Antigravity 2.0 主對話視窗擔任「協調與大綱總監（Coordinator）」，透過 `define_subagent` / `invoke_subagent` 分別呼叫完全隔離上下文的 Subagent 扮演「實證檢索員」、「學術撰稿員」與「事實稽核員」，並搭配根目錄 `AGENTS.md` 與 `.agents/rules/` 固化「唯讀 `01_papers/`」與「強制標註頁碼錨點」紀律。
- **最小可行試跑範圍（Pilot Scope）：** 選取第二章第一節「新訓轉服招募與招募角色」（招募員角色位置、可信賴性與 RJP，對應 RQ1、RQ3、RQ5），先由實證檢索員 Subagent 透過 `search_paper_chunks`（本環境無此工具時，改以唯讀 Grep/Read 直接比對 `01_papers/extracted_text/`）產出 3 筆跨篇證據條目至 `03_drafts/_evidence_list.md`，經 **HITL Gate 1** 人類 PI 確認後，再由隔離上下文的事實稽核員 Subagent 獨立反查其出處與原文是否精確無誤，並輸出至 `03_drafts/_audit_report.md`。稽核結果經 **HITL Gate 2** 由 PI 裁決後，修正寫回證據清單並記錄版本。
- **試跑執行紀錄（2026-12-10）：** 已依上述範圍完成一輪試跑。稽核員判定 3 筆皆為 `[推論過度]`，PI 於 Gate 2 全數接受，證據清單修正為 v1.1；觀察與反思見 `04_research_data/diaries/2026-12-10_week10_multi_agent_pilot.md`。
- **驗收與防禦指標：**
  1. 實證證據清單中每一條 `[EV-XX]` 條目均能在 `01_papers/` 或 `02_notes/cards/` 中找到確切對應檔案與段落錨點。
  2. 稽核員 Subagent 在未接觸檢索與撰稿對話紀錄的隔離狀態下，能獨立產出具備四態判定標籤與原文對照的 `03_drafts/_audit_report.md`。
