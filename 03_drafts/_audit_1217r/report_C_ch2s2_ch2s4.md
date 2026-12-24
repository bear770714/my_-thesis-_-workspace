# 事實稽核報告 C：第二章第二節（角色理論）＋第四節（可信賴性與 RJP）（1217修 版）

- 稽核日期：2026-12-17
- 稽核對象：`03_drafts/_audit_1217r/target_C_ch2s2_ch2s4.md`（[L67]–[L113]、[L128]–[L175]）
- 參考文獻對照：`03_drafts/_audit_1217r/target_refs_tables.md`
- 方法：逐段抽出「引用文獻的主張」與數字，對照 `01_papers/extracted_text/*.md`（附 .md 行號）；印刷頁碼依 .md 內頁首／頁尾標記換算，必要時以 `pymupdf` 唯讀讀取 `01_papers/raw_pdf/` 的 PDF 文字層（腳本放在 scratchpad，未寫入工作區）。研究者自己的推論句不判對錯，除非寫成好像是原文的結論。

## 重要前提更正：Miller 與 Jablin（1991）其實可以核對

任務說明把 Miller 與 Jablin（1991）列為「原文無文字層」。實際檢查結果：
- `01_papers/extracted_text/1991_Miller_Information_Seeking_during_Organiza.md` 確實只有 JSTOR 封面與頁尾（L1–L96），**問題出在抽取**；
- 但 `01_papers/raw_pdf/1991_Miller_Information_Seeking_during_O….pdf` **有完整文字層**（30 頁，約 91,000 字元；PDF 第 2 頁＝印刷頁 92）。

本報告因此直接讀 PDF 文字層核對 Miller 與 Jablin（1991）的 3 處引用（C10–C12），並註明「依 PDF 文字層」。這是讀原文，不是猜。若 PI 仍要保守處理，可以把這 3 條改列為「待重新抽取 .md 後覆核」。建議日後重新抽取這篇的 .md（本稽核員依紅線不動 `01_papers/`）。

Katz 與 Kahn（1966，515 頁，文字 0 字元）與 Miller 等人（1999，24 頁，文字 0 字元）已確認沒有文字層，依指示判 `[證據不足]（原文無文字層）`。

## 一、總覽統計（共 45 條）

| 標籤 | 數量 |
|---|---|
| [通過] | 34 |
| [證據不足] | 10 |
| 　├ 原文未入庫或無文字層 | 9（Katz & Kahn 4 條、Miller 等人 1999 及其轉引 5 條） |
| 　└ 寫作本身缺引註或找不到 | 1（L154 第二句） |
| [疑似錯引] | 0 |
| [推論過度] | 1（L82 Miller & Jablin 頁 114–115，輕度） |

另外有 5 條 [通過] 附措辭建議（C16、C22、C23、C35、C28），以及 1 條研究者自己的推論需要 PI 注意（L149，不另外判標籤）。

## 二、總覽表

| 編號 | 行號 | 被引文獻（頁碼） | 判定 | 一句話問題 |
|---|---|---|---|---|
| C01 | L70 | Biddle 1986 | [通過] | role／social position／expectation 三個基本概念，原文 p.69 |
| C02 | L71 | Biddle 1986 | [通過] | 定義與取向分歧；結構規範取向與互動取向，原文 pp.68, 70–71, 86 |
| C03 | L73 | Katz & Kahn 1966（頁 187–190）角色事件模型 | [證據不足] | 原文無文字層 |
| C04 | L73 | Katz & Kahn 1966（頁 177）傳送角色與接收角色 | [證據不足] | 原文無文字層 |
| C05 | L73 | Katz & Kahn 1966（頁 187–190）組織、個人、人際因素 | [證據不足] | 原文無文字層 |
| C06 | L74 | Jablin 1987，引自 Miller 等人 1999（頁 25） | [證據不足] | 被轉引的 Miller 1999 無文字層 |
| C07 | L76 | Biddle 1986 | [通過] | social position，原文 p.69 |
| C08 | L80 | Biddle 1986 | [通過] | norms、beliefs、preferences 三種期待，原文 p.69 |
| C09 | L81 | Rizzo 等人 1970 | [通過] | 期待可來自職務擔任者或其他人；是評估行為的標準，原文 p.155 |
| C10 | L82 | Miller & Jablin 1991（頁 93） | [通過] | 依 PDF 文字層，原文 p.93 |
| C11 | L82 | Miller & Jablin 1991（頁 103–111） | [通過] | 直接詢問、第三者、觀察都在七種策略中 |
| C12 | L82 | Miller & Jablin 1991（頁 114–115） | [推論過度] | 原文是推測（may／probably），講的是「選用哪種策略」，不是「是否詢問、向誰詢問」 |
| C13 | L85 | Goode 1960 | [通過] | role strain 的定義與資源分配，原文 pp.483, 485 |
| C14 | L85 | Biddle 1986 | [通過] | 三種狀況不同，但常被混用，原文 p.83 |
| C15 | L88 | Biddle 1986 | [通過] | 角色衝突的定義，原文 p.82 |
| C16 | L88 | Rizzo 等人 1970 | [通過]（附註） | 衝突類型相符；但 Rizzo 把「角色間衝突」標為 role overload（p.155） |
| C17 | L88 | Katz & Kahn 1966（頁 184–185） | [證據不足] | 原文無文字層 |
| C18 | L92 | Biddle 1986 | [通過] | 角色模糊的定義，原文 p.83 |
| C19 | L92 | Rizzo 等人 1970 | [通過] | 角色模糊包含職責、權限、時間分配、評估，原文 pp.155–156 |
| C20 | L96 | Biddle 1986 | [通過] | 角色過載的定義，原文 p.83 |
| C21 | L96 | Goode 1960 | [通過] | 時間、地點、資源有限；整體義務過多，原文 p.485 |
| C22 | L101 | Goode 1960 | [通過]（附註） | 「限制他人提出角色要求」宜改為「角色關係」 |
| C23 | L102 | Biddle 1986 | [通過]（附註） | Biddle 轉述 van de Vliert 與 Hall 的分類，原文 p.83 |
| C24 | L103 | Miller 等人 1999（頁 24）角色協商是傳播議題 | [證據不足] | 原文無文字層 |
| C25 | L103 | Miller 等人 1996，引自 Miller 等人 1999（頁 24） | [證據不足] | 原文無文字層 |
| C26 | L103 | Miller 等人 1999（頁 24）研究發現 | [證據不足] | 原文無文字層；含一個「未降低」的發現，最需要確認 |
| C27 | L103 | Goffman 1961，引自 Miller 等人 1999（頁 25） | [證據不足] | 原文無文字層 |
| C28 | L133 | Mayer 等人 1995 | [通過]（附註） | 信任的定義與可信賴性的區分相符；最後一句是作者自己的延伸 |
| C29 | L134 | Klotz 等人 2013 | [通過] | 進入組織前的資訊交換；多個信任對象，原文 S104–S105 |
| C30 | L137 | Mayer 等人 1995 | [通過] | ABI 三個因素可以分開，原文 pp.717, 720 |
| C31 | L139 | Mayer 等人 1995 | [通過] | 能力有領域特定性，原文 p.717 |
| C32 | L142 | Mayer 等人 1995 | [通過] | 善意「aside from an egocentric profit motive」，原文 p.718 |
| C33 | L144 | Mayer 等人 1995 | [通過] | 誠信是可接受的原則；行為一致、公正感、言行相符，原文 p.719 |
| C34 | L148 | Klotz 等人 2013 | [通過] | 未來研究：不同信任對象如何形成並相互影響，原文 S113–S114 |
| C35 | L152 | Baur 等人 2014 | [通過]（附註） | Weitz 與 Wanous 的史實相符；兩處用詞可以更精確 |
| C36 | L154 | Earnest 等人 2011 | [通過] | RJP 的定義，原文 pp.866–867 |
| C37 | L154 | （無引註） | [證據不足] | 「書面或口頭；待遇、發展機會…」沒有引註，Earnest 原文找不到 |
| C38 | L155 | Breaugh & Billings 1988 | [通過] | 五項要素，原文 p.293 |
| C39 | L156 | Breaugh & Billings 1988 | [通過] | 正確性、具體性、廣度，原文 p.294 |
| C40 | L157 | Breaugh & Billings 1988 | [通過] | 可信度（sent／received message）與重要性，原文 pp.294, 296 |
| C41 | L161 | Earnest 等人 2011 | [通過] | 中介機制，原文 pp.867–868 |
| C42 | L162 | Phillips 1998 | [通過] | 40 項研究；結果變項與調節因素都相符，原文 p.673 |
| C43 | L163 | Earnest 等人 2011 | [通過] | k＝52、約 17,000 人、誠實知覺，原文 pp.865, 875 |
| C44 | L165 | Wilhelmy 等人 2022 | [通過] | N＝396、競爭調節、限制段都相符 |
| C45 | L166 | Schmitz-Wilhelmy & Truxillo 2025 | [通過] | 43 次訪談；好處與風險的權衡；求職者的回應都相符 |

## 三、逐條明細

### 第二節 角色理論

**C01 [L70] Biddle（1986）三個基本概念：[通過]**
原文 Biddle .md L59（p.69）：「…the familiar terms of role, social position, and expectation」。

**C02 [L71] Biddle（1986）取向分歧：[通過]**
原文 L39（p.68）提到「Authors continue to differ over definitions for the role concept…」；L81（p.70）是 functional 取向；L97（p.71）是 symbolic interactionist 取向，重視「negotiation, and the evolving definition of the situation」；L409–415（p.86）是「individual vs. social position」。「因此，職務安排只是角色行為的條件」是研究者推論，放在「因此」之後，寫法沒有問題。

**C03–C05 [L73] Katz 與 Kahn（1966，頁 177、184–185、187–190）：[證據不足]（原文無文字層）**
`1966_Katz….md` 是 0 行，PDF 有 515 頁但沒有文字。工作區的替代線索有兩條：Biddle（1986，L127，p.73）只提到組織角色理論始於「Kahn et al (1964)」；Rizzo（1970，L189，p.155）轉述的是 Kahn 等人（1964）的 person-role、intersender、intrasender conflict。兩者都是 **1964 年的另一本書**，不能代替 Katz 與 Kahn（1966）。見第四節 OCR 清單。

**C06 [L74] 角色承接與角色塑造（Jablin，1987，引自 Miller 等人，1999，頁 25）：[證據不足]（原文無文字層）**
Miller 1999 的 .md 只有 2 行，PDF 24 頁也是 0 字元。工作區沒有其他文獻轉引這組定義。

**C07 [L76] Biddle social position：[通過]**（同 C01，p.69）

**C08 [L80] Biddle 三種期待：[通過]**
原文 L61（p.69）提到「many role theorists assume that expectations are norms (i.e. prescriptive in nature), others… beliefs…, and still others… preferences」。

**C09 [L81] Rizzo 等人（1970）：[通過]**
原文 L165（p.155）提到「ascribed to the role by the focal person filling that position, or by others…」，以及「They serve as standards for evaluating the worth or appropriateness of behavior」。

**C10 [L82] Miller 與 Jablin（1991，頁 93）：[通過]（依 PDF 文字層）**
PDF 第 3 頁（印刷頁 93）提到「newcomers depend upon information from others for developing role clarity… uncertainty is reflected in the levels of role ambiguity」，以及「seek[ing] out the help and information they need」。論文寫「組織成員」，下一句已補上「以組織新進人員為對象」，寫法可以接受。

**C11 [L82] 資訊尋求策略（頁 103–111）：[通過]（依 PDF 文字層）**
原文共七種策略（PDF p.23／印刷頁 113：「seven tactics」）。Overt Questions 在 p.103，Third Parties 在 p.105–106，Observing 在 p.110–111。論文列出三種，屬於舉例，沒有問題。

**C12 [L82] 「資深成員是否詢問、向誰詢問，較受既有人際關係與組織規範影響」（頁 114–115）：[推論過度]（輕度）**
- 原文（PDF 第 24–25 頁，印刷頁 114–115）：「the information-seeking tactics of incumbents reflect organizational information-sharing norms」；「for oldtimers, knowledge of the social milieu (relationships with sources; explicit and implicit "costs"…) **may be more important** in determining **choice of tactic**」，並說各項命題「may prove valid for newcomers but not for more tenured employees」。
- 問題有兩個：(1) 原文是推測，用的是 may／probably，論文寫成「作者也指出…較受…影響」，語氣變強；(2) 原文講的是「選用哪種尋求策略」，論文寫成「是否詢問、向誰詢問」，範圍改變了。
- 建議改法：「作者並推測，相較於新進人員，資深成員選擇資訊尋求方式時，可能較受其對人際關係與組織資訊分享規範之認識的影響（Miller 與 Jablin，1991，頁 114–115）」。

**C13 [L85] Goode（1960）角色緊張：[通過]**
原文 L15（p.483）：「"role strain," the felt difficulty in fulfilling role obligations」；L109（p.485）：「how to allocate his energies and skills so as to reduce role strain」。

**C14 [L85] Biddle「三者容易混淆，但所指困難不同」：[通過]**
原文 L313–315（p.83）把 role ambiguity、role overload 列為與 role conflict 不同的結構狀況，並說「most have been confused with role conflict by one or more authors」。「分析時宜分別釐清」是合理的延伸。

**C15 [L88] Biddle 角色衝突定義：[通過]**
原文 L303（p.82）：「the concurrent appearance of two or more incompatible expectations for the behavior of a person」。

**C16 [L88] Rizzo 等人（1970）衝突類型：[通過]（附註）**
原文 L177–183（p.155）列出四類衝突：個人標準與角色行為、時間資源能力與角色行為、多重角色、不相容的政策／要求／評估標準。論文的轉述相符。
附註：Rizzo 第 3 類明文寫「Conflict between several roles for the same person… **i.e. role overload**」，第 2 類「time, resources, or capabilities」也和論文 L96 的角色過載定義重疊。論文在 L90、L97 刻意區分「衝突」與「過載」，這個方向沒有問題，但如果表 2-2 或表 3-1 的判斷依據同時引用 Rizzo，最好加一句註腳，說明 Rizzo 的分類把部分過載情形歸在衝突之下，避免口委質疑概念混用。

**C17 [L88] Katz 與 Kahn（1966，頁 184–185）：[證據不足]（原文無文字層）**
Rizzo（p.155）轉述的 intersender／intrasender 出自 Kahn 等人（1964），可以支持「同一傳送者的要求也可能不相容」這個概念的存在，但不能代替 1966 年的頁碼。

**C18 [L92] Biddle 角色模糊：[通過]**
原文 L313（p.83）：「a condition in which expectations are incomplete or insufficient to guide behavior」。

**C19 [L92] Rizzo 角色模糊：[通過]**
原文 L193、L235–237（pp.155–156）提到「predictability of the outcome…」、「certainty about duties, authority, allocation of time…; the ability to predict sanctions」，並有題項 16「how I will be evaluated」。

**C20 [L96] Biddle 角色過載：[通過]**
原文 L313（p.83）：「when the person is faced with too many expectations」。

**C21 [L96] Goode：[通過]**
原文 L91（p.485）：「conflicts of time, place, or resources」；L99：「the individual's total role obligations are over-demanding」。

**C22 [L101] Goode 的因應機制：[通過]（附註）**
原文 L135–177（pp.486–487）提到 compartmentalization（含「setting aside for the moment the role demands」）、delegation、elimination、extension、barriers against intrusion。
附註：barriers 原文是「preventing others from initiating, or even continuing, **role relationships**」，建議把「限制他人提出或延續角色要求」改成「角色關係」。「仍受組織規範…限制」一句可以補 Goode 的出處 L309（p.491）：「both sets of ego's techniques are limited and determined by a larger structural context」。

**C23 [L102] Biddle 整理的因應方式：[通過]（附註）**
原文 L317–319（p.83）：選擇、妥協、退出是 van de Vliert 的分類；協商、重構看法、調整行為是 Hall（1972）的分類。論文說 Biddle「整理」，寫法正確。如果想更精確，可以寫「Biddle（1986）整理 van de Vliert 與 Hall 的研究指出…」。

**C24–C27 [L103] Miller 等人（1999，頁 24、25）及兩則轉引：[證據不足]（原文無文字層）**
參考文獻列的頁碼範圍是 24–48，所以「頁 24」是**文章第一頁**，內容很可能來自摘要。C26 包含一個「角色模糊並未因此降低」的無顯著結果，必須拿原文確認，並確認那是相關研究結果，不是因果結論。工作區沒有其他文獻轉引這些內容。
「可視為前述角色塑造的一種形式」看起來像研究者自己的連結；如果不是 Miller 等人的說法，建議改成「本研究將其視為…」。

### 第四節 可信賴性與真實工作預覽

**C28 [L133] Mayer 等人（1995）：[通過]（附註）**
- 信任的定義見 L69（p.712）：「willingness of a party to be vulnerable… irrespective of the ability to monitor or control」。
- ABI 決定可信賴性見 L173（p.717）：「three characteristics of the trustee that determine trustworthiness… not trust per se」。
- 附註：「對資訊內容的認同或接受建議，並不必然等同於信任」是研究者自己的延伸。Mayer 只區分信任與合作（L79），以及信任與冒險行為（L417，p.729）。建議寫成「本研究據此認為…」，不要接在「因此」之後，以免讀者以為是 Mayer 的結論。

**C29 [L134] Klotz 等人（2013）：[通過]**
L19–23（S104）講進入組織前的資訊交換；L45（S105）講「recruiters, interviewers, potential managers and coworkers, and the hiring organization as a whole」。

**C30–C33 [L137–L144] Mayer ABI：[通過]**
- L255（p.720）：「each may vary independently… they are separable」。
- L181（p.717）：ability「within some specific domain」。
- L223（p.718）：benevolence「aside from an egocentric profit motive」。
- L237–239（p.719）：integrity「a set of principles that the trustor finds acceptable」，以及「consistency of the party's past actions… sense of justice… actions are congruent with his or her words」。

**C34 [L148] Klotz 未來研究：[通過]**
L201（S113）提到「future research should examine how changes in the referents of trust… influence applicants' perceptions」；L221（S114）提到「conditions under which perceptions… transfer to organizational agents」。建議補頁碼 S113–S114。

**C35 [L152] Baur 等人（2014）歷史回顧：[通過]（附註）**
- 原文 L79（p.203）：Weitz 與 Nuckols（1955）調查 2,710 名保險業務員，發現誤導性的工作描述與不滿及離職有關。
- 原文 L85（p.203）：Weitz（1956）「a booklet… (i.e. sketches of agents performing various duties… and the expected hours of work)」，郵寄給**應徵者**（applicants），實驗組 6 個月內的自願離職率是 19%，對照組是 27%。
- 原文 L89–95（pp.203–204）：「In 1973, Wanous published…」，比較的是「traditional film was **mostly positive**」與正負面資訊並陳的影片。
- 論文寫「1950 年代，Weitz」、「1970 年代，Wanous」，都沒有錯。任務提示中提到的「Weitz 與 Nuckols 於 1955 年」「Wanous 於 1973 年」也都在 Baur 原文中，只是 1217修 版已改成年代寫法。
- 建議兩處措辭：(1)「向保險業務員說明」改為「向保險業務員的應徵者說明」；(2)「只呈現正面資訊」改為「以正面資訊為主」。另外建議補頁碼 203–204。

**C36 [L154] Earnest 等人（2011）定義：[通過]**
L65–67（p.866）：「realistic and balanced (positive and negative) information about a job」；L125（p.867）：「balanced and accurate view」。

**C37 [L154] 「相關資訊可透過書面資料或口頭說明等方式提供，內容包括待遇、發展機會、工作要求及可能面臨的困難」：[證據不足]（寫作本身缺引註）**
這句沒有引註，在 Earnest 原文裡也找不到 pay、advancement、promotion 等內容（全文檢索無結果）。工作區可以補的出處有三個：
- 提供方式：Breaugh 與 Billings（1988）p.299 提到「booklet, conversation, film」；Phillips（1998）p.673 提到「medium」；Earnest 等人（2011）p.865 提到「oral or written RJP」。
- 內容：Breaugh 與 Billings（1988）p.294 提到「job duties, coworkers, supervision, reward practices…」，p.304 轉述 Locke 的「pay, promotion opportunity」。
建議補上這些出處，或改寫成研究者自己的說明。

**C38–C40 [L155–L157] Breaugh 與 Billings（1988）：[通過]**
- L47（p.293）：「accuracy, specificity, breadth, credibility, and importance」。
- L55（p.294）：「sufficiently detailed to allow such a decision」、「job duties, coworkers, supervision, reward practices, company politics, work unit climate」、「not only… the "sent message" but also… the "received message"」、「information that the applicant is lacking… aspects… of concern to the applicant」。
- L77（p.296）：已知資訊不重要。
建議在 L155–L157 補上頁碼 293–294。

**C41 [L161] Earnest 等人（2011）中介機制：[通過]**
L95–96（p.867）列出 met expectations、role clarity、perceptions of honesty、self-selection、attraction，出處是 Breaugh & Starke（2000）。論文寫「整理既有文獻」，寫法正確。

**C42 [L162] Phillips（1998）：[通過]**
原文摘要（p.673）：「meta-analysis of 40 studies… RJPs were related to higher performance and to lower attrition from the recruitment process, initial expectations, voluntary turnover, and all turnover. Moderating effects of the timing and medium… laboratory or the field」。最後一句「並不保證…」是研究者自己的推論，用「因此」帶出，可以接受。

**C43 [L163] Earnest 等人（2011）：[通過]**
L18–19（p.865）：「k = 52 studies and sample size of roughly 17,000… perceptions of organizational honesty is the primary mechanism」。L445（p.875）的誠實知覺定義與論文相符。

**C44 [L165] Wilhelmy 等人（2022）：[通過]**
- 原文 L52–56：「2 × 2 experimental study (N = 396)… decreased willingness… to self-disclose… stronger when applicants perceived high competition」，研究設計是 vignette-based online experiment（L735）。
- 限制段 L2101–2105：「hypothetical nature… willingness… instead of actual behavior」；L2067–2083：負面資訊經前測，刻意選得特別負面，強弱可能影響結果。論文的轉述忠實。

**C45 [L166] Schmitz-Wilhelmy 與 Truxillo（2025）：[通過]**
- L34：「43 qualitative interviews with applicants and interviewers」。
- L1739–1741（p.15）：「analysis of specific risks and benefits」。
- L1751–1752：Role-modeling Transparency。
- L1780–1794（p.16）：Competitive Advantage 與 risk of Being caught lying。
- L35–37：Receding、Reciprocating Reality、Exploiting the RJP。
- 參考文獻寫 2025 年第 33 卷第 1 期 e12495，與原文 L55 一致（版權年 2024 是線上首刊年，不構成錯誤）。

### 參考文獻一致性
本段文內引用的 Biddle、Rizzo、Goode、Katz & Kahn、Miller & Jablin、Miller 等人（1999）、Mayer、Klotz、Baur、Breaugh & Billings、Earnest、Phillips、Wilhelmy、Schmitz-Wilhelmy & Truxillo 都在參考文獻清單中（refs L341–L375），沒有發現文內有、清單沒有的情形。Jablin（1987）、Miller 等人（1996）、Goffman（1961）是二手引用，依 APA 不必列入。

## 四、待 OCR 後再核對清單（Katz & Kahn 1966、Miller 等人 1999）

| 行號 | 引註 | 頁碼 | 需確認的內容 |
|---|---|---|---|
| L73 | Katz 與 Kahn，1966 | 187–190 | 角色事件模型：傳送者 → 期待 → 傳送 → 接收角色 → 角色行為 → 回饋 |
| L73 | Katz 與 Kahn，1966 | 177 | 「傳送的角色由角色組成員具影響力且具溝通性的行動構成」；傳送與接收落差的四個來源 |
| L73 | Katz 與 Kahn，1966 | 187–190 | 組織因素、個人屬性、人際關係影響期待的形成與理解 |
| L88 | Katz 與 Kahn，1966 | 184–185 | 依期待來源區分的衝突類型；同一傳送者的要求不相容（intra-sender） |
| L74 | Jablin，1987，引自 Miller 等人，1999 | 25 | role-taking 與 role-making 的定義，以及「指示、回饋、社會化」等字句 |
| L103 | Miller 等人，1999 | 24 | 角色協商是傳播研究關注的議題 |
| L103 | Miller 等人，1996，引自 Miller 等人，1999 | 24 | 角色協商的定義：兩人以上有意識地互動，改變對角色執行與評價的期待 |
| L103 | Miller 等人，1999 | 24 | 研究發現：溝通開放、主管協助 → 協商能力知覺；協商能力 → 角色衝突較低、**角色模糊未降低**（最優先確認；頁 24 是文章首頁） |
| L103 | Goffman，1961，引自 Miller 等人，1999 | 25 | 次級調整：未經同意，自行調整工作重心 |
| L112 | 表 2-2 資料來源 | — | 表中凡只依據上述兩篇的格子，OCR 後一併覆核 |

Miller 與 Jablin（1991）不需要 OCR：PDF 有文字層，已在本報告 C10–C12 核對完畢。只需要重新抽取 .md。

## 五、待 PI 於 HITL Gate 2 裁決事項（依重要性排序）

1. **Miller 等人（1999）的研究發現（C26）無法驗證，而且引在文章首頁（頁 24）。** 這是第二節唯一的實證發現，其中「角色模糊並未因此降低」是無顯著結果，寫錯的代價最高。請決定：先 OCR 再定稿，或者暫時改成較保守的寫法並註明待確認。
2. **角色理論主架構高度依賴兩篇無文字層的文獻**（Katz & Kahn 4 處、Miller 1999 5 處，是 RQ1–RQ2 的核心）。請決定 OCR 的優先順序。若口試前來不及，至少要確認 Katz & Kahn 的 4 個頁碼。
3. **Miller 與 Jablin（1991）頁 114–115 的轉述語氣過強（C12）**：把作者的推測寫成指出，並把「選擇策略」改成「是否詢問、向誰詢問」。改法見明細。
4. **L154 第二句沒有引註（C37）**：建議補 Breaugh 與 Billings（1988，頁 294、299）等出處，或改寫成研究者自己的說明。
5. **L149 研究者推論與資料界線的張力（不判標籤）**：Klotz 提出的問題是「求職者」如何評估不同組織代表；本研究只訪談招募員，L175 也明說新兵是否信任招募員不在資料範圍內。「本研究…即與此一問題相關」建議收斂成「本研究可從招募員端提供相關的實務描述」，避免口委認為研究宣稱能回答接收者端的問題。
6. **Rizzo 把「多重角色衝突」標為 role overload（C16）**，和本論文把衝突與過載分開的做法不同。建議在表 2-2 或表 3-1 的判斷依據加註，說明採用的是 Biddle 的區分。
7. 小幅措辭（C22、C28、C35）與補頁碼（Klotz S113–S114、Baur 203–204、Breaugh 293–294）：可以一次處理，不影響結論。
8. **工作區維護**：`1991_Miller_….md` 的抽取失敗，但 PDF 其實有文字層，建議重新抽取。任務說明中「無文字層」的清單也應更新為只有 Katz & Kahn（1966）與 Miller 等人（1999）。
