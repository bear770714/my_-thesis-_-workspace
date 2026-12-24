# 事實稽核報告 D：第二章第五節（招募互動與溝通實踐）＋第三章研究方法（1217修 版）

- 稽核日期：2026-12-17
- 稽核範圍：`target_D_ch2s5_ch3.md` [L176]–[L320]；對照 `target_refs_tables.md`（參考文獻 [L321]–[L375]、表格 [L616]–[L658]）
- 方法：
  1. 逐段找出附引註的句子、緊接著轉述文獻的句子，以及「既有研究尚未……」這類對文獻的整體判斷。
  2. 以 `01_papers/extracted_text/*.md` 為主要比對來源。.md 文字層不完整，或需要確認印刷頁碼時，用 pymupdf 唯讀搜尋 `01_papers/raw_pdf/` 的同名 PDF（腳本放在 scratchpad，沒有寫進工作區）。
  3. 第三章研究者自己的程序設計（取樣、訪談、去識別化等）不判對錯，只核對有引註的句子。內部一致性只列出，不判對錯。
- 版本說明：
  - Braun & Clarke（2006）入庫的是作者手稿版，頁碼是手稿頁（如 11、16、35），不是期刊頁 77–101，所以期刊頁碼無法用本機檔核對。
  - Kallio 等人（2016）入庫的是 Accepted Article 版。
  - 黃金儀（2025）的 .md 有缺頁（受訪招募員表只剩 H–J 三列），人數改以 PDF 第 ii 頁摘要核對。

---

## 一、總覽統計

| 標籤 | 數量 |
|---|---|
| [通過] | 23 |
| [證據不足] | 5 |
| 　└ 原文未入庫或無文字層 | 4（皆為 Roberts 2020 與 Magsamen-Conrad 2023） |
| 　└ 寫作本身缺引註或找不到 | 1（L199「既有研究尚未探討」） |
| [疑似錯引] | 0 |
| [推論過度] | 1（L203「會影響」，輕微） |
| 合計 | 29 |

另外附帶 2 項頁碼精確度建議（Saunders 1897→1897–1898；Braun & Clarke 期刊頁待核），都判 [通過]，沒有另計為錯引。

---

## 二、總覽表

| 編號 | 行號 | 被引文獻（頁碼） | 判定 | 一句話問題 |
|---|---|---|---|---|
| D01 | L177 | Giannantonio 等人 2019 | [通過] | 「可能影響」措辭適當 |
| D02 | L180 | Giannantonio 等人 2019 | [通過] | 498 名、模擬影片、非語言行為、可驗證／不可驗證屬性都正確 |
| D03 | L181 | Giannantonio 等人 2019 | [通過] | 大學生、模擬面談影片正確 |
| D04 | L183 | McLaughlin 2017 | [通過] | 220 名、曾與專業招募員接觸、單次回溯問卷都正確 |
| D05 | L184 | McLaughlin 2017 | [通過] | 第 2 階段以 timeliness、第 3 階段以 helpfulness 解釋最多變異，用「關聯」措辭適當 |
| D06 | L188 | 林政冀 2017 | [通過] | 五大構面與類別正確（個人因素為節選） |
| D07 | L189 | 林政冀 2017 | [通過] | 研究者的解讀，有「售後服務」原文支持 |
| D08 | L191 | 謝沛宸 2025 | [通過] | 焦點團體正確；原研究另含內容分析，未提及（輕微） |
| D09 | L192 | 謝沛宸 2025 | [通過] | 線上／線下情境、專業形象有原文支持 |
| D10 | L193 | 謝沛宸 2025 | [通過] | 以「可能」限定，可接受；建議點明是研究者的引申 |
| D11 | L195 | 黃金儀 2025 | [通過] | 10 位招募員＋10 位已簽志願役士兵、績效前列、四項策略都正確 |
| D12 | L199 | （無引註） | [證據不足] | 「既有研究尚未探討」屬於整體判斷，沒有檢索範圍的限定 |
| D13 | L203 | Giannantonio 2019；McLaughlin 2017 | [推論過度] | McLaughlin 是橫斷面回溯問卷，「會影響」比原文的設計強 |
| D14 | L203 | 林政冀 2017 | [通過] | 「部分受訪者認為」兼職派代會壓縮時間，正確 |
| D15 | L224 | Feng 2014；MacGeorge 等 2016a/b；Mayer 1995；Breaugh & Billings 1988 | [通過] | 表 3-1 的概念出處和各文獻主題相符（概念層級） |
| D16 | L246 | Guest 等人 2006（頁 59） | [通過] | 60 次訪談、前 12 次、前 6 次後設主題雛形、頁 59 都正確 |
| D17 | L246 | Kuzel 1992 引自 Guest 等人 2006（頁 61） | [通過] | 二手引用確實出現在 Guest 頁 61；原句後半「12–20」沒有轉述（見 Gate 2） |
| D18 | L246 | Saunders 等人 2018（頁 1893） | [通過] | 摘要原句相符 |
| D19 | L246 | Saunders 等人 2018（頁 1897） | [通過] | 定義在頁 1897 表 1；「理論引導／演繹」的說法在頁 1898，建議改為頁 1897–1898 |
| D20 | L250 | Tracy 2010 | [通過] | self-reflexivity（sincerity）相符，可補頁 841–842 |
| D21 | L252 | Roberts 2020（頁 3190–3192） | [證據不足] | 原文未入庫 |
| D22 | L252 | Magsamen-Conrad 2023 | [證據不足] | 原文未入庫 |
| D23 | L266 | Roberts 2020（頁 3191–3192） | [證據不足] | 原文未入庫 |
| D24 | L268 | Kallio 等人 2016 | [通過] | pilot testing 下的 expert assessment／field-testing 相符 |
| D25 | L269 | Roberts 2020（頁 3197） | [證據不足] | 原文未入庫 |
| D26 | L282 | Braun & Clarke 2006（頁 83–84） | [通過] | 歸納式／理論式的區分內容相符；期刊頁碼無法以本機手稿版核對 |
| D27 | L282–L293 | Braun & Clarke 2006 | [通過] | 六階段名稱與「反覆往返」（recursive）相符 |
| D28 | L288 | Braun & Clarke 2006 | [通過] | 「不以訪談問題充當主題」相符；「理論名詞」是研究者的延伸 |
| D29 | L303 | Lincoln & Guba 1985 | [通過] | 四項準則對應傳統四項標準，相符，可補頁 300–301 |

---

## 三、逐條明細

### 第二章第五節

**D01 [L177] [通過]** 原句：招募者的互動態度與行為，可能影響應徵者評價（Giannantonio 等人，2019）。原文摘要 L23：「Applicant reactions were more favorable with a friendly recruiter.」這是實驗設計，用「可能影響」適當。

**D02 [L180] [通過]**
- 原句：498 名參與者觀看模擬面談影片；以微笑、眼神接觸、點頭、身體前傾呈現友善；區分可驗證（薪資、休假）與不可驗證（同事友善程度）屬性；資訊內容與招募員態度分別與反應有關。
- 原文對照：
  - L20「498 participants watched a videoed simulation」（頁 1491）；L427「A total of 498 students」（頁 1497）
  - L472–473「smiling, direct eye contact, head nodding, and forward trunk lean」（頁 1498）
  - L480–481 可驗證屬性包含 salary、vacation；L487 不可驗證屬性包含「the friendliness of the coworkers」（頁 1498）
  - L640–664：friendliness 的 H1b–H1e 獲支持；可驗證 JAI 的 H2b–c 獲支持；不可驗證 JAI 的 H3c–e 獲支持，但 H3b 不支持。
- 理由：數字、操弄與結果都忠實。「分別……有關」避開了交互作用。原文只在 positive inferences 一項有顯著交互作用（L641），未提及不影響本句。
- 建議：可補頁碼（樣本頁 1497；操弄頁 1498）。

**D03 [L181] [通過]** L426「Undergraduates at a large state university」；L434–435「place themselves in the role of the applicant while watching a video simulation of a campus recruitment interview」（頁 1497）。

**D04 [L183] [通過]**
- 原文對照：
  - L751–753「totaled 220 individuals」（PDF 第 24 頁）
  - L713–715「individuals who have worked with professional recruiters in the past」
  - L793–801 問卷詢問「past experience with recruiters」
  - L2523–2527「based on a cross-sectional assessment」
- 理由：220 名、曾與專業招募員接觸、單次回溯問卷都正確。
- 補充（可不改）：樣本來自 Amazon Mechanical Turk（L709–711）；第 2、3 階段分析人數降為 177、172（L775–777）。如果要說明樣本限制，可以補充。

**D05 [L184] [通過]**
- 原文 L19–23：「Recruiter timeliness accounted for the most variance … in stage 2, and recruiter helpfulness accounted for the most variance in stage 3」。stage 2 是 interviews，stage 3 是「the time following the final interview」（L17–19）。
- 理由：用「關聯較為明顯」轉述「解釋最多變異」，忠實。
- 補充：原文的核心還包括「招募員可信賴性在三階段都能預測，且具中介作用」（L15–29），本段沒有提及。因為這和本研究的可信賴性概念直接相關，可以考慮補一句，但不補也不算錯誤。

**D06 [L188] [通過]**
- 原文 L9–19：半結構深度訪談；5 大構面；個人因素包含「人格特質、形象與禮儀、專業素養能力及溝通表達能力等 4 個類別」；顧客服務包含「考前輔導、售後服務」。
- 理由：論文只列出個人因素中的 2 類，屬於節選，用「包含」不算錯。若要更精確，可寫成「包含……等」。

**D07 [L189] [通過]** 研究者的解讀。原文 L1479–1481 顧客服務構面的「售後服務若與考生保持良好的互動，持續的聯絡關心」支持「持續接觸及提供協助」。

**D08 [L191] [通過]**
- 原文 L48：「採用焦點團體研究法，透過三場焦點團體訪談」。L66–68 英文摘要與 L1395 第三章另提到「內容分析法」。
- 建議：可寫成「以焦點團體訪談為主」，避免讀者以為是唯一方法（輕微）。

**D09 [L192] [通過]**
- 原文對照：
  - L44「在社群媒體上及實體招募活動」
  - L2540–2546「透過真實、可信與專業形象的傳遞……唯有結合招募員的專業素養、互動設計與敘事真誠」
  - L2707–2709「關鍵，仍是招募員的專業素養與人際互動能力」
- 理由：「依互動情境呈現不同自我形象」是對「線上線下性別角色展演」的概括，可以接受。

**D10 [L193] [通過]**
- 原句：「其研究顯示，招募員……也可能在實際互動中調整自身的表達方式」。
- 原文：L1774「招募員在操作貼文時亦會主動依性別形象進行設計與展演」（研究架構段）；L2538–2540 受訪者「對性別策略的反思與轉向」。
- 理由：有「可能」限定，方向有原文支持。但原文的焦點是性別展演，不是一般互動中的表達調整。
- 建議：「其研究顯示」改為「其研究所呈現的展演與反思，提示招募員……」，標明是研究者的引申。

**D11 [L195] [通過]**
- 原文對照：
  - PDF 第 ii 頁摘要（.md 文字層缺漏，以 PDF 核對）：「半結構式訪談蒐集10 位招募員與10 位已簽志願役士兵……歸納出……清晰傳遞資訊、強化制度吸引力、誠信與資訊透明、因人制宜的角色導向」
  - .md L866–877（印刷頁 32–33）：以「賦予數」篩選，優先選擇「實際達標」且績效「排名前列」者
  - .md L905「10 位士兵」
- 理由：人數、選取方式、策略名稱都正確。「已轉服志願役人員」與原文「已簽志願役士兵」同義。

**D12 [L199] [證據不足]（寫作本身缺限定）**
- 原句：「在新訓轉服情境中，專職招募員如何接觸新兵、展開轉服對話及回應疑問，既有研究尚未探討。」
- 問題：這是對文獻的全稱判斷，沒有引註，也沒有限定檢索範圍。工作區內有相近研究：
  - 廖偉辰（2024）.md L17–19、L343、L557：在步兵旅（新訓旅）情境，以實驗法比較「單位連長」與「外單位招募員」作為建議者，對役男轉服的影響。
  - 黃金儀（2025）：招募員溝通方式與義務役士兵的轉服評估。
  - 這兩篇都不是從招募員端、以質性方式探討，所以缺口方向大致成立，但「尚未探討」說得太滿。
- 建議：改為「就研究者檢索所及，既有研究多從役男端探討（如廖偉辰，2024），較少從專職招募員本身的敘述，了解其如何……」。另外，參考文獻清單有廖偉辰（2024）（[L335]），PROJECT.md 也把它列為主要對照，但本節完全沒有引用。建議在 L199 或 L203 引入。

**D13 [L203] [推論過度]（輕微）**
- 原句：「招募員的友善態度、回應及協助行為，會影響求職者對招募的反應（Giannantonio 等人，2019；McLaughlin，2017）。」
- 原文對照：Giannantonio 是實驗設計，因果語氣大致可以。McLaughlin 摘要 L29 雖然寫「impact」，但限制段 L2525 明言「based on a cross-sectional assessment」，而且 L184 本文自己也用「關聯」。
- 理由：兩篇並列寫「會影響」，對 McLaughlin 的部分比原文設計所能支持的更強，也和 L184 的措辭前後不一致。
- 建議：改為「與求職者對招募的反應有關／可能影響」。

**D14 [L203] [通過]** 林政冀 L2283–2287：「受訪者 C06、C08、C09、C11、C13、C14、C17、C18 認為兼職招募員，因本身在單位有個人業務……就會壓縮到時間」。「部分受訪者認為」忠實。

### 第三章

**D15 [L224] [通過]（概念層級）** 表 3-1 資料來源註中，各文獻和表內概念的主題相符：
- Feng 2014 對應建議提出順序（參考文獻 [L349] 題名「sequential placement of advice」）
- MacGeorge, Guntzviller, Branch 等 2016 對應抗拒後的互動軌跡（[L360]「trajectories in less satisfying advice interactions」）
- Mayer 1995 對應可信賴性
- Breaugh & Billings 1988 對應 RJP

這幾篇的細節屬於第二章稽核範圍，這裡只核對出處和概念是否對應。

**D16 [L246] [通過]**
- 原句：Guest 等人（2006，頁 59）分析 60 次訪談，多數主題約於前 12 次出現，後設主題在前 6 次已具雛形。
- 原文：.md L29（PDF 印刷頁 59 摘要）「sixty in-depth interviews……saturation occurred within the first twelve interviews, although basic elements for metathemes were present as early as six interviews」。另見 L153（迦納資料前 12 次訪談的編碼占 92%）。
- 理由：頁碼和數字都正確。
- 補充：原文明說這個結論建立在「relatively homogeneous population and … fairly narrow objectives」（印刷頁 75）。

**D17 [L246] [通過]**
- 原句：Kuzel（1992）建議同質性較高的樣本約需 6 至 8 次訪談（引自 Guest 等人，2006，頁 61）。
- 原文：.md L61，PDF 確認在印刷頁 61：「Kuzel (1992:41) … recommending six to eight interviews for a homogeneous sample and twelve to twenty data sources "when looking for disconfirming evidence or trying to achieve maximum variation."」
- 理由：二手引用確實出現在 Guest 頁 61，前半句轉述正確，參考文獻也正確地沒有列 Kuzel。但原句後半「追求最大變異時需 12–20」沒有轉述（見 Gate 2 第 2 項）。

**D18 [L246] [通過]** Saunders 等人 2018，PDF 印刷頁 1893 摘要：「saturation should be operationalized in a way that is consistent with the research question(s), and the theoretical position and analytic framework adopted」。

**D19 [L246] [通過]（頁碼建議微調）**
- 原句：以理論引導的研究，可檢視理論預設的類別是否已在資料中獲得充分例證（頁 1897）。
- 原文對照：
  - 印刷頁 1897 表 1：「A priori thematic saturation — Relates to the degree to which identified codes or themes are exemplified in the data」
  - 印刷頁 1898：「In a largely deductive approach (i.e. one that relies wholly or predominantly on applying pre-identified codes…) saturation may refer to the extent to which pre-determined codes or themes are adequately represented in the data」
- 理由：內容忠實，但「理論引導／演繹取向」這個限定在頁 1898。原文指的是「完全或主要演繹」的研究，本研究自稱「理論先導，同時保留歸納空間」，屬於混合。同頁原文也指出，較歸納的取向，飽和指的是不再出現新編碼。本文同時採兩種飽和判斷，大致合理。
- 建議：頁碼改為「頁 1897–1898」。

**D20 [L250] [通過]** Tracy 2010 .md L92、L136，PDF 印刷頁 841：「Sincerity … can be achieved through self-reflexivity…」，原文也提到研究者的偏誤「played a role in the methods」。建議補頁 841–842。

**D21 [L252] [證據不足]（原文未入庫）** Roberts（2020，頁 3190–3192），訪談題目應對應研究問題、以開放不預設的方式措辭。工作區 extracted_text／raw_pdf 都沒有 Roberts 2020。參考文獻 [L370] 卷期頁 25(9), 3185–3203，引用頁落在範圍內。

**D22 [L252] [證據不足]（原文未入庫）** Magsamen-Conrad（2023），半結構式訪談的特性。未入庫，而且是線上教科書（Pressbooks），文內沒有章節或頁碼。建議補上章節名稱。

**D23 [L266] [證據不足]（原文未入庫）** Roberts（2020，頁 3191–3192），開放式主問句搭配追問、不要求固定順序。

**D24 [L268] [通過]** Kallio 等人 2016 .md L623–641：pilot testing 可用「internal testing, expert assessment and field-testing」；L663–673 expert assessment 是由研究團隊外的專家評估措辭與題目安排；L675–697 field-testing 是以潛在受訪者試測。論文寫「試測階段中的專家評估與實地試測」，忠實。

**D25 [L269] [證據不足]（原文未入庫）** Roberts（2020，頁 3197），前測可檢視提問效果並取得回饋。附帶一提，同一功能在已入庫的 Kallio 等人 2016 L693–697 有支持（「the effectiveness of the questions could be assessed and follow-up questions could be refined」），可以加引 Kallio，降低對未入庫文獻的依賴。

**D26 [L282] [通過]（內容）；頁碼待核**
- 原句：Braun 與 Clarke（2006，頁 83–84）區分歸納式分析與理論式分析。
- 原文：.md L553–593（手稿頁 11–12）「inductive or 'bottom up' way … theoretical or deductive or 'top down' way」；「a 'theoretical' thematic analysis would tend to be driven by the researcher's theoretical or analytic interest」。
- 理由：內容忠實，「由研究者的理論或分析關注引導」幾乎是直譯。本機檔是作者手稿版，無法核對期刊頁 83–84。依版本說明，不判錯。
- 建議：送審前用期刊正式版確認頁碼。

**D27 [L282–L293] [通過]**
- 原文：手稿頁 35 Table 1「Phases of Thematic Analysis」；.md 相應段落（手稿頁 16）「analysis is not a linear process … more recursive process, where you move back and forth as needed」。
- 理由：六階段（熟悉資料、初始編碼、搜尋／形成主題、檢視主題、定義命名、撰寫報告）與「反覆往返」都相符。「形成初步主題」對應 searching for themes，譯法可以接受。期刊版 Table 1 的頁碼同樣待核。

**D28 [L288] [通過]**
- 原文 L737–739：「Some of the worst examples … have simply used the questions put to participants as the 'themes'」；L1357–1359 主題需要充分的資料例證。
- 理由：「不以訪談面向取代分析結果」有支持。「或理論名詞」原文沒有直接寫，屬研究者的延伸，但和 D26 理論式分析的脈絡不衝突，不判推論過度。

**D29 [L303] [通過]** Lincoln & Guba 1985 .md L242–251（質疑傳統準則是否適用）；L530–535（印刷頁 300–301）：「The four terms "credibility," "transferability," "dependability," and "confirmability" are, then, the naturalist's equivalents for … "internal validity," "external validity," "reliability," and "objectivity"」。忠實。建議補頁 300–301。

---

## 四、內部一致性與表號核對（只列出，不判對錯）

1. **受訪人數**：L245 兩類各 6 至 8 人，合計約 12 至 16 人，和 PROJECT.md 一致。L237「受訪人數僅計算一次」與 L280「同一位受訪者……以一人計」一致。
2. **實務檢視人數**：L268「3 位幹部招募員及 2 位專職招募員」（共 5 人）。L250、L253 都說「已經實務人員檢視」，沒有另寫人數，沒有矛盾。PROJECT.md 寫法相同。
3. **前測次數**：L269「1 位幹部招募員的前測訪談」，和 PROJECT.md「完成 1 次前測」一致。前測只有幹部招募員，沒有專職招募員，文中沒有說明理由（供 PI 參考）。
4. **章節交互參照**：L250「本節三」對應 L267；L272「第五節二」對應 L308；L297「第一節二」對應 L214–216；L314「第四節一」對應 L278；L318「第四節三」對應 L295；L320「本節二、四」對應 L308、L313。全部對得上。
5. **表號**：
   - `target_refs_tables.md` 的表格只有 [TABLE 1]–[TABLE 4] 編號，沒有表名，只能依欄位內容比對。
   - 表 3-1（L219、L222、L282、L286）對應 [TABLE 3]（[L633]–[L650]），欄位「研究問題｜分析概念｜本研究關注面向｜對應訪談題｜判斷依據」和 L222 表名、L282「分析概念及判斷依據」相符。
   - 表 3-2（L237、L238）對應 [TABLE 4]（[L651]–[L658]），欄位和 L238 表名相符。
   - 表 2-2（L224 資料來源註）推測對應 [TABLE 2]（角色理論概念表），但檔內沒有表號可以確認。
   - 圖 3-1（L218、L220）是圖，不在表格檔中，無法核對內容。
6. **表 3-1 的註**（L223）說「（六）2 至 4 作為補充資料」。[TABLE 3] 確實只用到（六）1，一致。各題號無法和附錄訪談大綱核對，附錄不在稽核範圍。
7. **表 3-2 與正文**：[TABLE 4]「共同排除條件：僅辦理行政、資料彙整或轉送，未實際進行招募互動」，L242 正文的五項納入條件沒有對應的排除條件文字；正文的「五年內」與「同意錄音」也沒有寫進表內。表名是「主要納入條件」，所以未必是矛盾。
8. **文內引用與參考文獻**：
   - 本稽核範圍的文內引註都能在清單中找到；Kuzel（1992）是二手引用，沒有列入清單，正確。
   - 反過來，清單中的廖偉辰（2024）[L335]、Berger & Calabrese（1975）[L342]、Deeks 等人（2024）[L347] 在本範圍內都沒有被引用。它們可能在其他章節被引用，需要由其他稽核報告或全文確認。
9. **與 PROJECT.md 的差異**（PROJECT.md 可能沒有更新）：
   - PROJECT.md 寫「以表 3-2 對應研究問題—理論概念……」，論文中是表 3-1。
   - PROJECT.md 寫訪綱設計參考 Tracy（2020）第 7 章，口委意見第 11 項也要求補上，但本章與參考文獻清單都只有 Tracy（2010），沒有 Tracy（2020）。

---

## 五、待 PI 於 HITL Gate 2 裁決事項（依重要性排序）

1. **D12（L199）缺口陳述太滿**：「既有研究尚未探討」沒有限定檢索範圍，而且本節沒有引用工作區內最接近的廖偉辰（2024，新訓旅、連長 vs. 外單位招募員、實驗法）。建議改成「就檢索所及」，並引入廖偉辰（2024）作對照，讓缺口變成「既有研究多從役男端、以量化方式」。這也呼應 PROJECT.md 的學術目標。
2. **L245–L246 樣本數論證（方法審稿意見，不計入標籤）**：引文本身都正確（D16、D17），但用來支持「兩類各 6–8 人」的比較設計時，省略了兩個限定：
   - Kuzel 原句後半說，尋找反證或最大變異時需 12–20（Guest 頁 61）。
   - Guest 等人自己的建議：要比較兩組以上的差異時，「might purposively select twelve participants per group of interest」（印刷頁 76）；12 次已足夠的結論以相對同質的樣本為前提（頁 75–76）。

   本文已經寫了「兩類分別檢視飽和、必要時增加人數」作為補救。請 PI 決定：是否在文中明示 6–8 人是「起始規劃」，並補上 Guest 頁 76 的這個限定，以免口委質疑。
3. **D21–D23、D25 Roberts（2020）未入庫**：第三章訪綱設計有 3 處、共 4 段頁碼依賴 Roberts。建議把原文入庫後再核對頁碼。其中 L269 可以加引已入庫的 Kallio 等人（2016）。D22 Magsamen-Conrad（2023）也未入庫，而且沒有章節或頁碼；PROJECT.md 提到的 Tracy（2020）第 7 章也還沒有出現在本章。
4. **D13（L203）「會影響」**：McLaughlin 是橫斷面回溯問卷，建議改為「有關／可能影響」，和 L184 一致。
5. **頁碼微調**：D19 Saunders 改為頁 1897–1898；D26、D27 Braun & Clarke 送審前以期刊正式版確認頁 83–84 及 Table 1 頁碼；可選擇補上 D20 Tracy 頁 841–842、D29 Lincoln & Guba 頁 300–301。
6. **輕微措辭**（可選）：D10 謝沛宸把「其研究顯示」改為標明是研究者的引申；D08 補「以焦點團體為主」；D05 可考慮補充 McLaughlin 的可信賴性中介結果，因為它和本研究的可信賴性概念直接相關。
7. **一致性**：[TABLE 4] 的排除條件沒有出現在 L242 正文；PROJECT.md 的表號（3-2 / 3-1）與 Tracy 2020 待同步。
