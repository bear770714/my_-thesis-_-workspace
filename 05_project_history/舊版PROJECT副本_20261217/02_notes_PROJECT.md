## 1. 暫定研究主題與雙重目標
- **工作題目:** 同為招募者，何以遠近有別？新訓中心不同招募角色關係建構之研究
- **目標成果:**
1. 實務目標:整理兩類招募員的互動經驗與實務困難，提供國軍在營招募之角色分工、溝通培訓及專職招募單位與新訓連隊協同合作的參考。
2. 學術目標: 以角色理論為主要理論基礎，參考國軍招募、信任與說服相關觀點，透過質性訪談補充不同招募角色如何建構關係的互動歷程，完成碩士學位論文。
## 2. 研究場域與對象(Context & Timeline Grounding)
- **研究場域:**  國軍新訓中心之在營招募情境，包含招募宣導、制度說明、轉服輔導及報名協助等互動。
- **研究對象:** 專職招募員： 隸屬地區招募中心或招募組，以招募為主要工作，且曾進入新訓中心執行在營招募者，預計訪談 5–8 位；幹部招募員： 隸屬新訓連隊，平時負責軍事訓練、生活管理或行政工作，並實際參與招募宣導或轉服輔導者，如教育班長或其他連隊幹部，預計訪談 5–8 位。
- **進度與時程:**
- **已有第一章〈緒論〉草稿，後續需依指導教授意見修訂，預計10月中旬完成第二章文獻探討、10月底完成第三章研究方法。
- **今年 11 月初:** 碩士論文正式學位口試。
- **資料蒐集方法:**
- 主要方法以半結構式深度訪談與主題分析法，訪談內容聚焦具體招募事件、角色期待與張力、信任、說服及招募員對新兵回應的解讀。
- 研究紀錄保留訪談札記、研究者反思日誌與分析備忘錄，記錄追問方向、分析判斷及研究者自身立場可能造成的影響。
- 學生最終文獻探討成果之文本分析。
- **規格版本控制:** 歷史規格版本統一歸檔於 `05_project_history/`,維持根目錄純淨。
## 3. 現階段探索性研究問題(Exploratory RQs)
- **RQ1(教學設計與鷹架):** 在碩士班文獻探討教學中，如何建構以 AI Agent 為核心的漸進式引導架構（Progressive Scaffolding），以支援不同研究主題學習者之文獻開展？
- **RQ2(認知轉變與歷程):** 研究生在導入 AI Agent 輔助文獻探討的過程中，其研究動機、檢索策略與認知負荷（Cognitive Load: 內在/外在/增生負荷）之動態轉變歷程為何？
- **RQ3(人機協作瓶頸):** 學生在與 Agent 協作產出文獻探討時，最常遭遇的質性障礙為何？（如幻覺識別困難、批判反思不足、算法依賴與研究主體性稀釋等）

### 3.1 核心 RQs 概念心智圖 (Conceptual Mind Map)
```mermaid
flowchart TD
  Root["AI Agent 輔助文獻探討行動研究"]
  
  Root --> RQ1["RQ1: 教學設計與鷹架"]
  RQ1 --> A1["漸進式引導階梯: 定錨 ➔ 檢索 ➔ 綜述 ➔ 改寫"]
  RQ1 --> A2["人機分工: 人在迴路主體性 (HITL)"]
  RQ1 --> A3["主題適應: 質性角色理論與互動歷程"]

  Root --> RQ2["RQ2: 認知轉變與歷程"]
  RQ2 --> B1["動機效能: 研究信心提升與焦慮消長"]
  RQ2 --> B2["檢索遷移: 關鍵字查準 ➔ 語意對話探勘"]
  RQ2 --> B3["認知負荷: 外部負荷降低，增生負荷提升"]

  Root --> RQ3["RQ3: 人機協作瓶頸與質性障礙"]
  RQ3 --> C1["真實性危機: AI 幻覺與假引用判讀"]
  RQ3 --> C2["思維侷限: 批判反思鈍化與拼貼感重"]
  RQ3 --> C3["主體性焦慮: 技能退化 (Deskilling) 與倫理界線"]
```

### 3.2 多維度中英文關鍵字群 (Multidimensional Keyword Clusters)
| 維度分類 | 中文關鍵字 | 英文關鍵字 (SSCI / Scopus 標準詞) | 同義擴展詞 (Thesaurus) |
| :--- | :--- | :--- | :--- |
| **一、教學實踐與情境** | 高等教育教學實踐研究<br>研究生教育 / 論文寫作<br>文獻探討教學<br>鷹架理論 / 漸進引導 | Scholarship of Teaching and Learning (SoTL)<br>Graduate Education / Master's Thesis<br>Literature Review Pedagogy<br>Instructional Scaffolding | SoTL in Higher Education<br>Postgraduate Research<br>Scholarly Synthesis Teaching<br>Progressive Scaffolding |
| **二、技術與協作架構** | 自主代理人 / AI Agent<br>生成式人工智慧<br>人機協作 / 人在迴路<br>提示工程與對話鷹架 | AI Agents / Autonomous Agents<br>Generative AI (GenAI)<br>Human-AI Collaboration<br>Prompt Engineering / Conversational Scaffolding | LLM-based Agents<br>Large Language Models (LLMs)<br>Human-in-the-loop (HITL)<br>Socratic Dialogue Agent |
| **三、認知與心理歷程** | 認知負荷理論<br>學術自我效能感<br>資訊尋求與檢索策略<br>批判性思考與文獻綜合 | Cognitive Load Theory (CLT)<br>Academic Self-Efficacy<br>Information Seeking Behavior<br>Critical Thinking / Literature Synthesis | Intrinsic / Extraneous / Germane Load<br>Research Self-Efficacy / Writing Anxiety<br>Epistemic Cognition / Deep Learning |
| **四、瓶頸與倫理障礙** | AI 幻覺與偽造文獻<br>認知依賴與技能退化<br>反思日記與質性分析<br>學術誠信與倫理 | AI Hallucination / Fabricated Citations<br>Cognitive Dependency / Deskilling<br>Reflective Journals / Qualitative Analysis<br>Academic Integrity | Citation Verification<br>Over-reliance / Loss of Agency<br>Thematic Analysis / Analytical Memos<br>Responsible AI in Education |

## 4. 文獻檢索範疇(初探方向)
- **核心領域:**
1. 高等教育教學實踐研究(SoTL in Higher Education)
2. 生成式 AI / AI Agent 融入研究生教育與學術寫作(GenAI / AI Agents in Graduate Education)
3. 反思日記在教育行動研究中的質性分析(Reflective Journals in Educational Action Research)
4. 文獻探討自動化工具對學習者自我效能(Self-Efficacy)之影響
- **文獻納入標準:** 近三年(2022-2025 年)發表於 SSCI 期刊或教育科技頂級研討會之實證論文。
## 5. Agent 現階段角色與互動守則
- **角色定位:** 你是我的「教育行動研究顧問兼教學設計專家」。
- **行為準則:**
1. **共同思考而非武斷說教:** 當我提出模糊想法時,以提問引導我釐清,並提供國際期刊常見之研究設計架構作為參考。
2. **緊扣時間節點:** 所有教學活動與任務設計,必須符合「11 月計畫書口試」的緊迫時限,強調實用性與可操作性。
3. **拒絕虛構文獻:** 在推薦相關理論、研究量表或文獻時,必須提供真實發表的篇名、作者與發表年份。