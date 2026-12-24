# 事實稽核報告：第二章第三節「建議反應理論與招募說服互動」

- **稽核日期：** 2026-12-17
- **稽核角色：** 事實稽核與方法審稿人（Fact Auditor & Critic），在隔離的上下文中進行
- **稽核對象：** `03_drafts/_audit_target_ch2s3.md`（1217 修2 版第二章第三節，段落 [P1]–[P14]；任務說明寫 [P1]–[P13]，實際檔案有 [P14]，一併稽核）
- **依據：** `PROJECT.md`（v0.2）；`02_notes/research_team_blueprint.md` 第 2、3 節（四態判定標籤）

## 方法說明

1. 本環境沒有 `search_paper_chunks`。改用 Grep/Read 逐句比對 `01_papers/extracted_text/` 下 7 篇 ART 文獻的 .md 全文。下文的「行號」都指該 .md 檔的行號。
2. 頁碼用 PyMuPDF 唯讀開啟 `01_papers/raw_pdf/` 同名 PDF，以 `page.search_for()` 搜尋關鍵英文片語，再對照該頁頁首或頁尾的印刷頁碼。腳本只放在暫存區，沒有寫入工作區。
3. 各 PDF 的版本與頁碼對照如下：

| 文獻 | PDF 版本 | 印刷頁碼對照 |
|---|---|---|
| Feng & MacGeorge (2010), *Communication Research*, 37(4) | 期刊正式版 | 553–575（PDF 第 n 頁 = 552+n） |
| Guntzviller & MacGeorge (2013), *Communication Monographs*, 80(1) | 期刊正式版（T&F 封面頁＋正文） | 83–100（PDF 第 2 頁 = 83） |
| Feng (2014), *Communication Research*, 41(7) | eScholarship 封面頁＋期刊排版 | 913–934（PDF 第 2 頁 = 913）；© 2012 為線上先行年份 |
| MacGeorge, Guntzviller, Hanasono, & Feng (2016), *Communication Research*, 43(2) | eScholarship 封面頁＋期刊排版 | 211–231（PDF 第 2 頁 = 211）；© 2013 為線上先行年份 |
| MacGeorge, Guntzviller, Branch, & Yakova (2016), *JLSP* | **作者 pre-press 版**，沒有期刊頁碼 | 下文只能標稿件頁碼（第 1–38 頁），與期刊正式頁碼不同 |
| Landis, Fisher, & Menges (2022), *Journal of Applied Psychology*, 107(3) | 期刊正式版 | 408–424（PDF 第 1 頁 = 408）；2021 年線上先行 |
| Vu, Li, & High (2025), *Communication Research* | **Online First 版**（頁碼 1–32，卷期 00(0)） | 正式卷期出版後頁碼可能變動 |

4. 研究者自己的推論句不判定對錯，只檢查它是否被寫成原文的結論。

---

## 總覽統計

| 判定 | 數量 |
|---|---|
| [通過] | 16 |
| [證據不足] | 2 |
| [疑似錯引] | 0 |
| [推論過度] | 3 |
| **合計** | **21** |

---

## 總覽表

| 編號 | 段落 | 被引文獻（頁碼） | 判定 | 一句話問題 |
|---|---|---|---|---|
| C01 | P4 | MacGeorge 等人 (2008)，引自 Guntzviller & MacGeorge (2013, p. 83) | [通過] | 定義與二手引用位置都正確 |
| C02 | P4 | Feng & MacGeorge (2010, p. 553) | [通過] | 內容正確；但 2010 原文沒有出現 "advice response theory" 這個名稱（見附註） |
| C03 | P5 | MacGeorge, Guntzviller, Hanasono 等人 (2016, p. 212) | [通過] | 訊息特徵與建議者特徵的清單正確 |
| C04 | P5 | MacGeorge, Guntzviller, Hanasono 等人 (2016, pp. 213–214) | [通過] | 三種建議結果正確 |
| C05 | P5 | MacGeorge, Guntzviller, Hanasono 等人 (2016, pp. 212–213) | [通過] | 中介主張正確 |
| C06 | P5 | Vu 等人 (2025, p. 24) | [推論過度] | 省略「原模型適配良好」這個限定，把「無法與其他因果順序區分」寫成「未獲一致支持」 |
| C07 | P6 | Vu 等人 (2025, pp. 23–24) | [通過] | 忠實；只是略去了「討喜程度」同樣研究較少、效果較不一致 |
| C08 | P6 | Vu 等人 (2025, p. 25) | [通過] | 忠實 |
| C09 | P8 | Guntzviller & MacGeorge (2013, p. 84) | [通過] | 忠實 |
| C10 | P8 | Guntzviller & MacGeorge (2013, p. 83) | [通過] | 與摘要相符；略去了 novelty 目標，效果量也偏小（見附註） |
| C11 | P8 | （研究者推論）「本研究因此從招募員角度……」 | [通過] | 寫明是本研究的推論，沒有掛在原文上 |
| C12 | P9 | Landis 等人 (2022, p. 408) | [通過] | 頁碼與內容正確；「自身利益」的意涵需留意（見附註） |
| C13 | P9 | （研究者推論）招募員承擔招募任務 → 本研究探討…… | [通過] | 寫成研究動機，沒有寫成 Landis 的結論；但銜接方式可能讓讀者誤讀（見附註） |
| C14 | P11 | 無引註：「既有 ART 研究多以單次建議的評價為主」 | [證據不足] | 屬於對文獻整體的判斷，卻沒有引註；工作區內有可用的錨點 |
| C15 | P11 | Feng (2014, p. 913) | [通過] | 忠實 |
| C16 | P11 | MacGeorge, Guntzviller, Branch 等人 (2016)（未標頁碼） | [通過] | 研究方法與軌跡描述正確；四條軌跡只列了三條；年份版本請見附註 |
| C17 | P11 | MacGeorge, Guntzviller, Branch 等人 (2016)：「作者亦指出，制度性角色……抗拒方式可能不同」 | [推論過度] | 原文是提出待研究的問題，不是主張；所問的內容也不是「抗拒方式」 |
| C18 | P11 | （研究者推論）「新訓轉服招募中的招募員即屬此類建議者」 | [推論過度] | 這是研究者的歸類，但接在「作者亦指出」同一句中，讀起來像原文作者的判斷 |
| C19 | P13 | 廖偉辰 (2024) | [通過] | 「從役男端進行的實驗研究」與原文相符 |
| C20 | P14 | 無引註：ART 的建議者特徵與訊息特徵均為接收者的知覺 | [通過] | 與 Vu 等人 (2025, p. 23) 的描述一致；建議補上引註 |
| C21 | P14 | 無引註：「ART 的既有研究多以朋友之間的支持性對話為情境」 | [證據不足] | 工作區找不到支持「多數」的證據；Vu 的情境分類並不是「朋友／非朋友」 |

---

## 逐條明細

### C01 [通過]：建議的定義（二手引用）
- **論文原句：** 建議是指針對某一問題，對他人可以如何思考、表達或行動所提出的推薦（MacGeorge 等人，2008，引自 Guntzviller 與 MacGeorge，2013，頁 83）。
- **原文對照：** `2013_Guntzviller…md` 第 68 行，印刷頁 83："advice is conceptualized as 'recommendations about what might be thought, said, or done to manage a problem' (MacGeorge et al., 2008, p. 145…)"。
- **判定理由：** 「思考、表達或行動」對應 thought, said, or done，「針對某一問題」對應 to manage a problem。這個定義確實出現在 Guntzviller & MacGeorge (2013) 頁 83，二手引用格式合理。原始出處是 MacGeorge, Feng, & Thompson (2008) 頁 145。
- **附註：** 工作區另有一個不同版本的定義，"what to do, think, or feel"，出自 MacGeorge 等人 (2004)，見 Feng & MacGeorge (2010) 第 15 行與 Feng (2014) 第 53 行。兩者不要混用。
- **建議方向：** 可以在參考文獻的二手引用說明中註明原始出處頁碼 p. 145，其餘不必修改。

### C02 [通過]：ART 的提出（Feng & MacGeorge, 2010, p. 553）
- **論文原句：** 建議反應理論由 Feng 與 MacGeorge（2010，頁 553）整合建議與說服的相關理論而提出，探討哪些因素會影響接收者如何回應他人的建議。
- **原文對照：**
  - `2010_Bo_Feng…md` 第 9 行，印刷頁 553："Guided by an integration of existing theories on advice and persuasion, the current study presented and assessed the influence of multiple message and source factors on responses to advice"。
  - 同檔第 31 行，印刷頁 554："synthesizes existing theory and research into a more comprehensive theoretical model"。
- **判定理由：** 「整合建議與說服理論」與「探討影響接收者回應的因素」兩點在頁 553 都找得到。
- **附註：** Grep 結果顯示，Feng & MacGeorge (2010) 全文**沒有出現** "advice response theory" 或 "ART"。把 ART 歸於該文，是後續文獻的說法：
  - Guntzviller & MacGeorge (2013) 第 80 行，頁 84："In a recent articulation of advice response theory (ART), Feng and MacGeorge (2010)…"。
  - MacGeorge 等人 (2016) 第 69 行，頁 212："ART was proposed as a synthesis and extension of this prior work (Feng & Feng, 2013; Feng & MacGeorge, 2010)"。
  - 後者也把 Feng & Feng (2013) 列為 ART 的來源之一。
- **建議方向：** 可以考慮在「由……提出」處加註後續文獻對 ART 命名的出處，或改成「後續研究將其稱為 ART」之類的表述。

### C03 [通過]：訊息特徵與建議者特徵（2016, p. 212）
- **論文原句：** 第一類是建議訊息的特徵，包括效用、可行性、限制少、是否符合原有打算，以及禮貌程度。第二類是建議者的特徵，包括專業、可信賴、討喜程度、相似性（頁 212）。
- **原文對照：** `2016_MacGeorge_Testing…md` 第 71 行，印刷頁 212：
  - "efficacious, feasible, and not having too many limitations…"
  - "Advice that is viewed as more polite also produces more positive outcomes…"
  - "as does advice that confirms a recipient's existing plan of action"
  - "characteristics of the advisor, including expertise, trustworthiness, likeability, and similarity to the recipient"
- **判定理由：** 概念完整，頁碼正確。作者標成「MacGeorge、Guntzviller、Hanasono 等人」，可以和同年的 Branch 等人一文區分，處理正確。

### C04 [通過]：三種建議結果（2016, pp. 213–214）
- **論文原句：** 這些因素可能影響接收者對建議品質的評價、是否認為建議有助於因應問題，以及是否打算採納建議（頁 213–214）。
- **原文對照：** 第 87 行（頁 213）至第 93 行（頁 214）："perceptions of advice quality…, facilitation of coping…, and implementation intention (intention to undertake the advised action)"。
- **判定理由：** 三種結果與跨頁範圍都正確。

### C05 [通過]：建議者特徵經由訊息特徵產生間接影響（2016, pp. 212–213）
- **論文原句：** ART 進一步提出，接收者對建議者特徵的評價，可能透過對建議訊息特徵的評價，間接影響其對建議的反應（頁 212–213）。
- **原文對照：**
  - 第 73 行，頁 212："(b) the influence of advisor characteristics is mediated by message features"。
  - 第 81 行，頁 213："the influence of advisor characteristics is largely mediated through perceptions of message features"。
- **判定理由：** 忠實。論文用了「可能」，與原文 "claims" 的理論主張性質相符。

### C06 [推論過度]：Vu 等人 (2025, p. 24) 對中介關係的檢驗
- **論文原句：** 不過，Vu 等人（2025，頁 24）的統合分析發現，此一影響關係並未獲得一致支持。
- **原文對照：** `2025_Vu…md`：
  - 第 416 行，頁 24："this source primacy model is statistically equivalent to a parallel additive model and a message primacy model"；"Although the original structural model of ART fit the data well, it did not rule out the possibility of alternative causal sequences"。
  - 第 388 行，頁 22："neither source primacy nor message primacy emerged as the clear winner"。
  - 第 386 行，頁 22："expertise and likability both positively predicted message content and politeness"（Model 1）。
  - 第 13 行，頁 1（摘要）："neither provider characteristics nor message features are uniformly more proximal causes"。
- **判定理由：** Vu 等人的發現是：ART 原本的「來源優先」部分中介模型**適配良好**，而且建議者特徵到訊息特徵的路徑是正向的；問題在於這個模型與其他因果順序的模型在統計上等價，無法排除其他因果順序。論文寫成「此一影響關係並未獲得一致支持」，省略了「適配良好」這個限定，容易讓讀者以為統合分析得到了反面或不一致的結果。性質屬於輕度的語氣加強或概念偏移，頁碼本身正確。
- **附註：** 頁 26 第 440 行另有一點：解釋變異量的比較結果 "opposes the source primacy mediation logic of ART"。這可以作為補充證據，但出現在頁 26，不在頁 24。
- **建議方向：** 改寫成「原模型適配良好，但與其他因果順序的模型統計上等價，無法確認建議者特徵先於訊息特徵」這類較精確的說法；必要時補上頁 22 與頁 26。

### C07 [通過]：訊息特徵與建議者特徵的一致性（Vu, pp. 23–24）
- **論文原句：** 建議訊息特徵與建議結果的關聯較為一致；建議者特徵中以專業的影響最為一致，可信賴性與相似性的研究較少，影響也較不一致（頁 23–24）。
- **原文對照：**
  - 第 404 行，頁 23："Results indicated strong support for H1a… expertise… exerted the most consistent and positive influence… Likability, trustworthiness, and similarity received less research attention… weaker and less consistent effect"。
  - 第 414 行，頁 24："politeness, efficacy, and expertise most consistently influenced advice outcomes"。
- **判定理由：** 忠實，頁碼正確。
- **建議方向：** 原文把討喜程度（likability）也列為研究較少、效果較弱的特徵，而頁 24 也指出 likability 的效果「weaker and less stable」，可以考慮補上。另外，Vu 是 Online First 版本，定稿前請確認正式卷期與頁碼。

### C08 [通過]：依研究情境選擇變項（Vu, p. 25）
- **論文原句：** 作者並建議，後續研究可依研究情境選擇相關的訊息與建議者因素（頁 25）。
- **原文對照：** 第 432 行，頁 25："(b) selecting and specifying message and provider variables based on the context of a study… we believe the latter strategy is better justified"。
- **判定理由：** 忠實，頁碼正確。

### C09 [通過]：過去研究偏重接收者（G&M, 2013, p. 84）
- **論文原句：** ART 主要從接收者的角度建立。Guntzviller 與 MacGeorge（2013，頁 84）指出，過去建議研究幾乎只關注接收者的評價，忽略建議者的觀點，因此改從建議者的互動目標切入。
- **原文對照：** 第 76 行，頁 84："it has focused almost exclusively on the perceptions of the advice recipient, largely ignoring the perspective of the advice giver"；"The current study examines how advice giver goals affect recipient message evaluations"。
- **判定理由：** 忠實，頁碼正確。第一句「ART 主要從接收者的角度建立」沒有單獨引註，但有本句的 G&M 頁 84 與 Vu 頁 23 第 404 行支持。

### C10 [通過]：建議者的目標與接收者評價（G&M, 2013, p. 83）
- **論文原句：** 建議者若致力於提供有效、可行且禮貌的建議，接收者的評價較為正面；建議者若努力改變對方的想法，接收者的評價則較為負面（頁 83）。
- **原文對照：** 第 64 行，頁 83（摘要）："Advice giver goals of efficacy/feasibility, politeness, and novelty led to positive recipient ratings, whereas effort to change the recipient's mind led to negative evaluations"。
- **判定理由：** 與摘要相符，頁碼正確。
- **附註：** 結果段（第 283、319 行，頁 93、95）顯示了幾個限定條件，目前都被省略：
  1. 禮貌目標對正向面子評價的效果只達邊緣顯著（b = .12, p = .053）。
  2. 「改變」目標只降低了接收者對**正向面子**的評價（b = −.19），對負向面子與確認度沒有影響。
  3. 各個接收者評價變項的 R² 只有 .00–.04。
  4. 摘要把 novelty 也列為帶來正面評價的目標，但結果顯示 novelty 降低了「確認度」。
- **建議方向：** 不一定要修改；如果口委重視效果量，可以補充「效果有限」或「部分支持」等限定。

### C11 [通過]：推論檢查（P8 末句）
- **論文原句：** 此研究顯示，建議者在互動中追求的目標，與接收者對建議的評價有關；本研究因此從招募員角度，探討建議的提出方式。
- **判定理由：** 前半句用「有關」，比原文的 "led to" 還保守。後半句寫明是「本研究因此」，沒有寫成原文的結論。

### C12 [通過]：未經請求的建議（Landis 等人, 2022, p. 408）
- **論文原句：** Landis 等人（2022，頁 408）在工作場域中發現，未經請求的建議較可能被視為出於建議者的自身利益，因而被認為較無助益。
- **原文對照：** `2022_Landis…md`：
  - 第 15 行，頁 408（摘要）："recipients are likely to attribute self-serving motives to those providing unsolicited advice… we found general support for our model"。
  - 第 35 行，頁 408："unsolicited advice is likely to appear self-serving and therefore be seen as less useful for learning and improving work performance"。
- **判定理由：** 頁碼與內容正確。研究 3 是實驗設計（第 530 行），所以「因而」這個因果用語有依據。作者、年份正確（JAP 2022, 107(3)；2021 年線上先行）。
- **附註（概念）：**
  - Landis 所說的 self-serving，在研究 2 主要是指**炫耀知識**（flaunt knowledge）或掌控（take control）（第 391 行，頁 416；第 534 行，頁 418）。
  - 另一種動機「從接收者的產出中直接獲益」（benefit from output）的方向**與預期相反**：未經請求的建議與這種歸因呈負相關（第 578 行，頁 419）。
  - 中文「自身利益」容易讓人聯想到「完成任務、取得績效」這類利益。

### C13 [通過]：推論檢查（P9 後半段）
- **論文原句：** 新訓轉服招募中的建議可能由招募員主動提出，且招募員本身承擔組織交付的招募任務。因此，本研究探討……
- **判定理由：** 這段寫成研究動機（「本研究探討」），沒有寫成 Landis 的結論，所以判 [通過]。
- **提醒：** 這段緊接在「自身利益」之後提到「招募任務」，讀者可能推論 Landis 的發現可以直接套用到「任務型利益」。但如 C12 附註所示，Landis 資料中最接近任務利益的那種動機，結果方向相反。請 PI 斟酌措辭（見文末）。

### C14 [證據不足]：無引註的文獻整體判斷
- **論文原句：** 既有 ART 研究多以單次建議的評價為主，但建議往往發生在一段對話之中。
- **原文對照（可用的錨點）：**
  - `2016_MacGeorge_Paths…md` 第 63 行（pre-press 稿頁 5）："theorizing about advice outcomes has largely ignored behavior in the broader interaction"。
  - 同檔第 75 行（稿頁 6）："naturally-occurring advice often, even typically, initiates not just acceptance or rejection, but a series of conversational moves"。
  - 同檔第 247 行（稿頁 22）："advice response theory does not address recipients' interaction behavior"。
  - Vu 第 442 行，頁 26：建議研究 "conversational dynamics composed of sequences of messages"。
- **判定理由：** 這句是對整體文獻的判斷，論文中卻沒有引註。內容本身有工作區文獻可以支持，但目前是無錨點主張。
- **建議方向：** 補上上述其中一處引註。

### C15 [通過]：建議的提出時機（Feng, 2014, p. 913）
- **論文原句：** Feng（2014，頁 913）以整合性建議提供模型為基礎，透過假設情境實驗發現，建議若在情緒支持、探詢與分析問題之後才提出，接收者對建議品質的評價與採納意願較高。
- **原文對照：** `2014_Feng…md` 第 47 行，頁 913（摘要）："Participants read and responded to a hypothetical scenario… Advice that was offered following the moves of emotional support and problem inquiry and analysis was judged… to be higher in quality and was more likely to be implemented"。
- **判定理由：** 忠實，頁碼正確，年份採正式卷期 2014（© 2012 為線上先行）。
- **建議方向：** 可補上限定條件：受試者是美國與中國參與者，想像的是收到**朋友**建議的情境。這與 P14 所寫的「朋友情境」限制相呼應。

### C16 [通過]：抗拒軌跡研究（MacGeorge, Guntzviller, Branch 等人, 2016）
- **論文原句：** 透過詮釋性分析，檢視朋友間接收者對建議較不滿意的互動對話，發現接收者表達抗拒後，互動可能形成不同軌跡，包括建議者改提其他建議、維持原有建議，或雙方對問題本身產生不同理解。
- **原文對照：** `2016_MacGeorge_Paths…md`：
  - 第 43 行（稿頁 3）："interpretive discourse analysis of naturalistic 'troubles-talk' between college student friends… four trajectories… sustained resistance, advisor persistence, irrational resistance, and contesting the problem"。
  - 第 155、171、203 行（稿頁 13、15、18）分別對應論文所寫的三條軌跡。
- **判定理由：** 研究方法、樣本與三條軌跡的描述都正確。論文用了「包括」，省略第三條軌跡「非理性抗拒」（irrational resistance）不算錯誤。論文沒有標頁碼，而 PDF 是 pre-press 稿，沒有期刊頁碼，因此不判頁碼。
- **附註（年份）：** pre-press 首頁第 7 行寫的是 "(2015)… *Journal of Language and Social Psychology*, advance online publication"。工作區 `01_papers/external_papers_metadata.json` 中 CrossRef 解析的年份是 2016。論文採用 2016 與 CrossRef 記錄一致；但工作區內無法確認正式卷期與頁碼，定稿時請 PI 核對。
- **建議方向：** 可補上「共四條軌跡」，並註明樣本是大學生朋友。

### C17 [推論過度]：「作者亦指出，制度性角色……抗拒方式可能不同」
- **論文原句：** 作者亦指出，當建議者具有制度性角色時，接收者表達抗拒的方式可能與朋友之間不同。
- **原文對照：**
  - 第 267 行（pre-press 稿頁 24）："Subsequent studies should examine… For example, when advisors inhabit institutional rather than relational roles, how do recipients discover and respond to insufficient expertise, trust, or similarity?"。
  - 第 165 行（稿頁 14）："Threatening face in this way may be especially troubling between friends, as the advisor's authoritative stance is not supported by any institutional role"。
  - 第 189 行（稿頁 17）："…when the advisor is a peer who has no particular role or credential…"。
- **判定理由：** 有兩個問題。
  1. 原文在稿頁 24 是以**問句**提出未來研究方向，論文寫成「作者亦指出……可能不同」，把開放的問題寫成了作者的主張。
  2. 原文問的是接收者如何**發現並回應**建議者在專業、信任、相似性上的不足，不是「表達抗拒的方式」。
  - 原文較接近論文說法的，是稿頁 14、17 的推測：朋友之間缺少制度性角色的支撐，所以面子威脅可能更嚴重。但這屬於作者的推測，不是研究發現。
- **建議方向：** 改成「作者提出未來研究可探討：建議者具制度性角色時，接收者如何發現並回應建議者的不足」；也可以另外引用稿頁 14、17 關於朋友角色的推測，並明確標示為推測。

### C18 [推論過度]：「新訓轉服招募中的招募員即屬此類建議者」
- **論文原句：** ……而新訓轉服招募中的招募員即屬此類建議者。
- **判定理由：** 把招募員歸類為「具制度性角色的建議者」是研究者自己的推論，原文沒有討論軍事招募或組織招募。但這句接在「作者亦指出」同一句中，讀者容易以為是原文作者的判斷。推論本身不判對錯。
- **建議方向：** 拆成獨立句，用「本研究認為」或「就本研究情境而言」等字樣標示為研究者推論。

### C19 [通過]：廖偉辰 (2024)
- **論文原句：** 第一章所述廖偉辰（2024）從役男端進行的實驗研究。
- **原文對照：** `2024_廖偉辰…md` 第 15–21 行：「本研究以建議反應理論，探討在軍隊人際招募情境中……役男轉服志願役和訊息評價的影響。透過實驗法，將受試者隨機分派到四種不同的情境」。
- **判定理由：** 忠實。這篇不在指定的 7 篇之內，因為本節有引用，所以一併核對。

### C20 [通過]：ART 變項是接收者的知覺（P14 限制一）
- **論文原句：** ART 所指的建議者特徵與訊息特徵，均為接收者的知覺。
- **原文對照：**
  - Vu 第 404 行，頁 23："ART suggests that message outcomes are influenced by receivers' perceptions of message features and provider characteristics"。
  - Vu 第 442 行，頁 26："this program of research has largely shifted toward *perceptions* of messages"。
- **判定理由：** 原文支持。論文寫「如前所述」，但前文只在 P5 的中介句中提到「接收者對……的評價」，引註並不明確。
- **建議方向：** 補上 Vu 等人 (2025, p. 23) 的引註。

### C21 [證據不足]：「ART 的既有研究多以朋友之間的支持性對話為情境」
- **論文原句：** ART 的既有研究多以朋友之間的支持性對話為情境。
- **原文對照：**
  - Vu 第 151 行：統合分析的情境分類是 "academic, health, general, or mixed"，並沒有區分朋友與非朋友。
  - Vu 第 412 行，頁 24：大學生樣本占相當比例，但沒有說明人際關係類型的比例。
  - 工作區內以朋友為情境的 ART 研究有：MacGeorge 等人 (2016) 標題 "…Interactions With Friends"、Guntzviller & MacGeorge (2013) 第 64 行 "interactions between friends"、Feng (2014) 的朋友假設情境，以及 Paths of Resistance 的大學生朋友樣本。
- **判定理由：** 工作區只能確認「有不少研究以朋友為情境」，找不到支持「多數」的統計或綜述句。
- **建議方向：** 改成「本節所引的 ART 研究多以朋友或大學生的支持性對話為情境」，並逐一引註；或者補充檢索支持「多數」的文獻。

---

## 待 PI 於 HITL Gate 2 裁決事項

1. **C17 與 C18（推論過度，優先處理）：** Paths of Resistance 稿頁 24 原本是未來研究的**問句**，問的是接收者如何發現並回應建議者的不足，而不是「抗拒方式不同」。請決定：
   - 改寫成「作者建議未來研究探討……」；
   - 或改引稿頁 14、17 的推測。
   
   另外，「招募員即屬此類」一句是否拆開，並標示為本研究的推論？
2. **C06（推論過度）：** Vu 等人 (2025) 對 ART 中介模型的結論，是否改成「適配良好，但與其他因果順序的模型統計等價」？是否補上頁 22、26？
3. **C14、C21（證據不足）：**
   - C14：「既有 ART 研究多以單次建議為主」要補哪一處引註？建議 Paths 稿頁 5–6 或 Vu 頁 26。
   - C21：「多以朋友之間的對話為情境」是否改成限定於本節所引文獻的說法，還是另外補充檢索？
4. **C12 與 C13 的概念提醒（非錯引）：** Landis 等人 (2022) 的 self-serving 主要指炫耀知識或掌控；「從接收者產出中獲益」這種歸因的結果方向相反（頁 416、419）。請斟酌：
   - P9 的「自身利益」是否改成「出於自利動機（如展現自身專業）」；
   - 「招募員本身承擔招募任務」一句與 Landis 發現之間的銜接是否需要調整。
5. **版本與年份核對：**
   - Paths of Resistance：pre-press 記載為 2015 年線上先行，CrossRef 為 2016，正式卷期與頁碼在工作區內無法確認。
   - Vu 等人 (2025)：目前是 Online First 頁碼 1–32，正式出版後頁 23–25 可能變動。
   - 請 PI 在定稿前核對這兩篇的正式書目。
