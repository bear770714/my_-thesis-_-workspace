# 事實稽核報告：實證證據清單（新訓轉服招募與招募角色）

- **稽核日期：** 2026-12-10
- **稽核角色：** 事實稽核與方法審稿人（Fact Auditor & Critic），於隔離脈絡中執行
- **稽核對象：** `03_drafts/_evidence_list.md`（[EV-01]、[EV-02]、[EV-03]，共 3 筆）
- **參照規格：** `PROJECT.md`（RQ1–RQ5、納排標準）、`02_notes/research_team_blueprint.md` 第 2、3 節

## 方法說明

1. 本環境**沒有 `search_paper_chunks` 工具**，因此改以 Grep 搜尋引文關鍵片語、再以 Read 讀取前後文的方式，直接比對 `01_papers/extracted_text/` 下的原文 Markdown。
2. 頁碼以 extracted_text 中保留的期刊頁首/頁尾數字（running head / folio）或 `## PDF 第 N 頁` 標記推定。曾嘗試以 Read 讀取 `01_papers/raw_pdf/` 的 PDF 交叉確認，但本機缺少 pdftoppm，**PDF 無法渲染，故頁碼未能以 PDF 原件確認**，僅以文字檔內的頁碼標記為據。
3. McLaughlin (2017) 的書目資訊（作者全名、學位論文性質）因修復後的 extracted_text 缺少封面頁，另以 `01_papers/extracted_text_before_repair/` 同名檔唯讀補查。
4. 本稽核未修改任何既有檔案；`01_papers/`、`02_notes/`、`_evidence_list.md` 均僅讀取。

## 總覽表

| 編號 | 作者(年份) | 主判定 | 問題摘要 |
| :--- | :--- | :--- | :--- |
| EV-01 | Breaugh & Billings (1988) | [推論過度]（輕度） | 書目、頁碼、行號、引文全部正確；但中文摘要去掉了原文「a strong argument can be made / likely」的論證性保留語氣，也沒提到作者自己說這仍待實證檢驗。這篇是概念性論文，不是實證研究。 |
| EV-02 | McLaughlin (2017) | [推論過度] | 引文逐字正確。第 1 階段「完全中介」、第 2 階段「部分中介」，結果章節都支持，但標註的 Abstract（L23–31）並沒有寫中介程度，錨點不足。第 3 階段的中介程度沒寫，而原文自己前後矛盾（結果章寫部分中介，討論章寫完全中介）。「證實」也比原文的 "indicating" 語氣強。另外漏掉樣本限定：MTurk 民間求職者、回溯式自陳、碩士論文。 |
| EV-03 | Kouri (2023) | [推論過度] | 引文逐字正確，頁碼與行號相符。但摘要把少數受訪軍官（18/108 份文本）的論述，概括成「軍職人員會發展出」；把原文的「微政治抗拒／認同工作」改寫成原文沒有的「角色調適」；還漏掉了原文指出該受訪者「同時支持與抗拒」主導論述的雙重性。年份 2023 無法從本機原文確認（檔內唯一年份標記為 2022）。 |

---

## 逐筆明細

### [EV-01] Breaugh & Billings (1988) — 主判定：[推論過度]（輕度）

**核對項目**

| 項目 | 結果 | 依據 |
| :--- | :--- | :--- |
| a. 作者與年份 | 正確 | 原文 L1「Volume 2, No. 4, Summer 1988」；L5「James A. Breaugh」、L7「Robert S. Billings」，兩位作者都有列 |
| b. 檔案路徑 | 存在 | `01_papers/extracted_text/1988_Breaugh_The_realistic_job_preview_Five_key.md`；raw_pdf 同名 PDF 也在 |
| c. 頁碼／Section／行號 | 正確 | Section 標題在 L89「EVALUATING THE IMPACT OF RJPS: NEEDED FUTURE RESEARCH」。L107–L109 是 p.299 頁首（作者名＋299），L123 是 p.300，所以 L113 在 p.299（PDF 無法渲染，未能以原件確認） |
| d. 引文逐字 | 一致（僅句首大小寫差異） | 原文 L113 為「In sum, based upon the writing of numerous researchers (e.g., Louis, 1980; Popovich & Wanous, 1982), a strong argument can be made...」。清單從 "A strong argument" 開始引用，句首字母改成大寫，前導子句省略但沒有標刪節號，其餘逐字相同 |
| e. 中文摘要忠實度 | 有語氣加強與限定遺漏 | 見下方說明 |
| f. 與 PROJECT.md 相關性 | 高 | 直接對應 RJP 理論視角與 RQ3（資訊提供與承諾界線） |

**原文對照**
- L113："a strong argument can be made that RJPs are likely to have maximum effect upon employee attitudes and behavior when provided to an applicant in private by job incumbents."
- L113（同段末句）："Clearly, future research needs to focus upon the use of job incumbents as an RJP source (e.g., are job incumbents actually perceived as most credible?)."
- L101：「corporate recruiter」與現職人員的比較出自 Rynes et al. (1980) 等人的說法，不是本文的實證結果。
- L103：與「one-way, somewhat public manner」的對比，摘要中「單向公開宣導」有原文依據。

**判定理由**
1. 原文是作者整合文獻後提出的**論證命題**（"a strong argument can be made"、"likely"），而且同段就明說「現職人員是否真的被視為最可信」仍待未來研究檢驗。中文摘要寫成「最能發揮……最大影響力」，拿掉了「可主張／可能」的保留語氣，讀起來像已被證實的結論。
2. 清單標題稱這幾筆是「實證文獻證據」，但本文是概念性／理論性論文（L9 Abstract 自述 "This paper suggests..."），沒有自己蒐集的實證資料。
3. 「相較於企業招募員或單向公開宣導」在原文 L101、L103 有依據，但不在清單標註的 L113，錨點建議補上。
4. 原文 L129 另提醒，作者實際建議用多元管道傳遞 RJP，並非只靠現職人員。摘要沒提，如果撰稿時拿來支持「幹部優於專職」，有斷章取義的風險。

**建議 PI 處理方式**
- 摘要改成「Breaugh 與 Billings (1988) 綜合既有文獻**主張**……**可能**最能發揮影響……並呼籲未來研究檢驗此命題」。
- 錨點補上 L101、L103（p.298）。
- 備註：把「現職人員（job incumbents）」類比為本研究的「幹部招募員」、「企業招募員（corporate recruiter）」類比為「專職招募員」是研究者的詮釋，草稿中應明示為類比，不能寫成原文結論。

---

### [EV-02] McLaughlin (2017) — 主判定：[推論過度]

**核對項目**

| 項目 | 結果 | 依據 |
| :--- | :--- | :--- |
| a. 作者與年份 | 正確（單一作者） | 修復後的 extracted_text 沒有封面頁。另查 `extracted_text_before_repair/` 同名檔 L9「Caleb D. McLaughlin」、L11–L17「A Thesis Submitted…Master of Arts in Industrial/Organizational Psychology, Middle Tennessee State University」、L19「August 2017」。這是**碩士學位論文**，未經期刊同儕審查 |
| b. 檔案路徑 | 存在 | `01_papers/extracted_text/2017_McLaughlin_WHERE_HAS_MY_RECRUITER_GONE_THE_EF.md`；raw_pdf 同名 PDF 也在 |
| c. 頁碼／Section／行號 | 正確 | L3「## PDF 第 4 頁」、L5「### ABSTRACT」、L33 頁碼「iii」；引文位於 L23–L31 |
| d. 引文逐字 | 一致 | L23–L31 與清單引文逐字相符 |
| e. 中文摘要忠實度 | 中介程度在標註錨點中找不到、第 3 階段程度沒寫且原文矛盾、語氣加強、樣本限定遺漏 | 見下方說明 |
| f. 與 PROJECT.md 相關性 | 中高 | 對應「招募者可信賴性」理論視角與 RQ5（互動歷程）。但情境是民間專業招募員，不是軍事招募 |

**原文對照**
- 第 1 階段，L1511："Trustworthiness full mediated the relationship of timeliness and helpfulness to job pursuit intentions in stage 1"（p.32），**完全中介，摘要正確**。
- 第 2 階段，L1665–L1667："recruiter trustworthiness partially mediates the relationship between timeliness and job pursuit intentions in stage 2"，**部分中介，摘要正確**。
- 第 3 階段，結果章 L1861："trustworthiness partially mediates the relationship between helpfulness and job pursuit intentions in stage 3"。
- 第 3 階段，討論章 L2269："Not only was full mediation found between helpfulness and job pursuit intentions"，**與 L1861 自相矛盾**。
- 討論章 L2125–L2127 的綜述是 "partially or fully mediated these relationships at various points"。
- 樣本，L709–L715：Amazon Mechanical Turk，受試者是曾與專業招募員接觸的求職者；L2435–L2439 的限制說明提到依賴受試者回憶。

**判定理由**
1. **錨點不足**：清單只標 Abstract（L23–L31），但 Abstract 只寫 "mediated"，沒有「完全／部分」之分。摘要中的「完全中介」「部分中介」其實出自結果章（L1511、L1665），內容雖正確，引用位置不能支持這些細節。
2. **第 3 階段程度未交代、原文自相矛盾**：摘要只寫「中介」。原文結果章說部分中介（L1861），討論章卻說完全中介（L2269），撰稿時應以結果章的統計判定為準，並註明不一致。
3. **語氣加強**：原文用 "indicating recruiter behaviors impact applicant intentions by building an open and honest relationship"，摘要寫成「**證實**」。本研究是橫斷面、回溯式自陳問卷，用 Baron & Kenny 程序檢驗中介（L1457），不足以「證實」因果機制。
4. **遺漏限定條件**：MTurk 民間求職者、民間專業招募員、碩士論文、依賴回憶。外推到國軍新訓轉服情境前，必須先講清楚這些條件。

**建議 PI 處理方式**
- 錨點改成「Abstract L23–L31；Results L1511（p.32）、L1665–L1667、L1861」。
- 第 3 階段寫成「部分中介（結果章 L1861；惟討論章 L2269 稱完全中介，原文前後不一）」。
- 「證實」改成「研究者據此詮釋為／結果顯示」。
- 補上限定句：「以 Amazon MTurk 民間求職者回溯其與專業招募員互動之問卷資料（碩士論文）」。

---

### [EV-03] Kouri (2023) — 主判定：[推論過度]

**核對項目**

| 項目 | 結果 | 依據 |
| :--- | :--- | :--- |
| a. 作者與年份 | 作者正確（單一作者），**年份無法從本機原文確認** | L7「Suvi Kouri」，單一作者。頁首標示「Armed Forces & Society 49(1)」（L79 等），但全文找不到「2023」。檔內唯一年份是 L1 的元資料「research-article 2022」，而該行同時夾雜與本文不符的 DOI（10.1177/0095327X20917183）與姓名「Levy」，疑似是轉檔殘留的他篇資訊，可信度低 |
| b. 檔案路徑 | 存在 | `01_papers/extracted_text/2023_Kouri_Finnish_Military_Officer_Identities.md`；raw_pdf 同名 PDF 也在 |
| c. 頁碼／Section／行號 | 正確 | 摘要在 L9–L18（L13–L15 含引文①），位於 L32 頁首「Kouri 161」之前，所以是 p.160。引文②在 L472–L473，Section「Discourses of Micro-Political Resistance」（L457）／小節「A job like any other」（L459），位於 L444「170」頁首與 L489「Kouri 171」之間，所以是 p.170（PDF 無法渲染，未能以原件確認） |
| d. 引文逐字 | 一致 | 引文① 與 L13–L14 相符（僅撇號 ’/' 字形差異）；引文② 與 L472–L473 逐字相符 |
| e. 中文摘要忠實度 | 主體過度概括、概念置換、雙重性遺漏 | 見下方說明 |
| f. 與 PROJECT.md 相關性 | 中低 | 對象是芬蘭國防軍**軍官**的認同論述，與招募互動沒有直接關係；只能間接支持角色衝突／個人與組織期待衝突的概念。本研究對象是士官招募員 |

**原文對照**
- L13–L14 摘要："Micro-political resistance derives from feelings of otherness as well as conflict between the dominant organizational identities and individuals' personal interests."
- L459–L464："a few of the respondents criticized certain values … Codewords related to this discourse were found in 18 of the texts."
- L472–L473（單一受訪者原話，標示「Male officer, W」）："It should be dealt with more as a job like any other, not as 'a sacred calling.'"
- L475–L477："the respondent both supported and resisted the dominant discourse … he reinforced the idea of the special nature of the profession"
- L15–L16、L86–L87：資料是 108 份軍官書寫文本與 12 場訪談，分析方法是主題論述分析。

**判定理由**
1. **主體過度概括**：摘要寫「軍職人員會發展出微政治抗拒論述」，但原文說的是「少數受訪者」（L460 "a few of the respondents"），這個論述只出現在 108 份文本中的 18 份（L464）。研究對象是**軍官**，不是泛稱的軍職人員，更不含士官。
2. **概念置換**：原文的分析框架是「微政治抗拒」與「認同工作（identity work）」，全文並沒有把它定位為「在制度規範下進行**角色調適**」。「角色調適」是撰寫者為了接上 Role Theory 加進去的詮釋。
3. **遺漏雙重性**：原文明確指出該受訪者「同時支持與抗拒」主導論述，甚至強化了軍職的特殊性（L475–L477）。摘要只呈現抗拒的一面。
4. **引文性質混用**：引文② 是單一受訪者的原話，不是作者的研究結論。摘要寫成「例如主張……」還算可以，但草稿中不應當作作者的論斷引用。
5. **年份**：清單寫 2023，本機原文找不到可佐證的出版年（只有 49(1) 卷期與可疑的 2022 元資料）。

**建議 PI 處理方式**
- 摘要改成「部分芬蘭國防軍**軍官**（18/108 份文本）出現將軍職視為『像其他工作一樣』的微政治抗拒論述，且同時兼具支持與抗拒主導論述的雙重性」。
- 「角色調適」改成「認同工作／微政治抗拒」，或在草稿中明示「本研究將其類比為角色調整」。
- 年份請 PI 查期刊官網或 PDF 版權頁，確認是 2022（線上優先刊登）還是 2023（49(1) 卷期年），再統一 APA 引註。
- 考慮這篇在「招募互動」小節的適切性，或許較適合放在「角色衝突／軍事組織認同」背景段落。

---

## 待 PI 於 HITL Gate 2 裁決事項

1. **[EV-01]** 是否接受將摘要語氣改為「主張／可能」，並把本篇定位為概念性（非實證）文獻；草稿中「現職人員 ≈ 幹部招募員」的類比要不要明示為研究者詮釋。
2. **[EV-02]** 錨點是否擴充到結果章（L1511、L1665–L1667、L1861）；第 3 階段原文自相矛盾（L1861 部分中介 vs. L2269 完全中介），採用哪一說並加註；「證實」改為「顯示」；補上 MTurk 民間樣本、碩士論文、回溯自陳的限定條件。
3. **[EV-03]** 年份 2022 或 2023 需以 PDF 版權頁或期刊官網確認（本機 PDF 無法渲染、文字檔沒有可靠年份）；是否接受把主體改成「部分軍官」並刪除「角色調適」的概念置換；本篇是否保留在本小節。
4. **流程面**：證據清單標題寫「實證文獻證據」，但 EV-01 是概念性論文、EV-02 是未經同儕審查的碩士論文。是否在清單中加註每筆的證據類型（概念／實證；期刊／學位論文）。
5. **工具面**：本機缺少 pdftoppm，PDF 頁碼無法以原件交叉確認。是否需要安裝 poppler 後補做頁碼驗證。
