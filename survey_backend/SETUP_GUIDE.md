# 餐廳滿意度調查 — 線上問卷部署與資料分析手冊（SETUP_GUIDE.md）

本手冊說明如何將本問卷網頁部署到 **GitHub Pages**，並透過 **Google Apps Script** 將受試者作答結果免費、即時寫入你自己的 **Google 試算表**。

## 產出檔案一覽

| 檔案 / 目錄 | 說明 |
| :--- | :--- |
| `docs/index.html` | 響應式單檔線上問卷網頁（支援手機與電腦填答、草稿自動暫存） |
| `survey_backend/Code.gs` | Google Apps Script 後端接收器（貼入 Google 試算表使用，共 `16` 欄） |
| `survey_backend/SETUP_GUIDE.md` | 本部署指南與資料分析起始腳本 |

---

## 步驟一：建立 Google 試算表並部署 Apps Script（約 3 分鐘）

1. 前往 [Google 試算表](https://sheets.google.com/) 建立一份新試算表（例如命名為 `restaurant_satisfaction_v1_原始資料`）。
2. 點選上方選單：**擴充功能 → Apps Script**。
3. 刪除編輯器預設程式碼，將 `survey_backend/Code.gs` **完整複製貼上**，按 `Ctrl + S` 儲存。
4. **建立表頭與欄位對照表：**
   - 上方函式選單選擇 **`setupSheets`**，點選 **執行**。
   - 首次執行會出現 Google 權限確認：點選 **審查權限 → 選擇你的帳號 → 左下角「進階」→「前往……（不安全）」→「允許」**（因屬個人自建腳本未上架商店，此為正常提示）。
   - 回到 Google 試算表即可看到自動建立好的 **`問卷原始資料`** 與 **`欄位對照表`** 兩個分頁。
5. **部署為網頁應用程式（Web App）：**
   - 點選右上角 **部署 → 新增部署作業** → 類型選 **網頁應用程式**。
   - **執行身分**：`我`（你的 Google 帳號）
   - **誰可以存取**：`所有人`（讓受試者無需登入 Google 即可送出問卷）
   - 點選 **部署**，複製產生的 **網頁應用程式網址**（結尾為 `/exec`）。
6. **健康檢查：** 直接用瀏覽器打開剛複製的 `/exec` 網址，看到 `{"status":"ok", ...}` 即代表後端就緒！

> **日後修改 `Code.gs` 注意事項：** 修改程式碼後，請到「部署 → 管理部署作業 → 編輯（鉛筆圖示）→ 版本選『**建立新版本**』→ 部署」才會生效；若曾更動欄位數量，請先清空空白或測試中的 `問卷原始資料` 分頁再重新執行一次 `setupSheets`。

---

## 步驟二：將 Apps Script 網址填入 `docs/index.html`

1. 開啟 `docs/index.html`，搜尋 `GAS_WEB_APP_URL`。
2. 將佔位字串替換為步驟一複製的 `/exec` 網址：
   ```javascript
   const CONFIG = {
     GAS_WEB_APP_URL: "https://script.google.com/macros/s/你的部署ID/exec",
     REQUIRE_PASSCODE: false
   };
   ```
3. （選配）若需防外部人員誤填，可在 `Code.gs` 設定 `EXPECTED_PASSCODE`（重發新版本）並將 `REQUIRE_PASSCODE` 設為 `true`。

---

## 步驟三：Push 上 GitHub Pages

1. **推送至 GitHub：**
   ```bash
   git add docs/index.html
   git commit -m "Deploy restaurant satisfaction survey webpage"
   git push origin main
   ```
2. **開啟 GitHub Pages：**
   - 進入你的 GitHub 儲存庫網頁 → **Settings → Pages**。
   - **Source** 選擇 **Deploy from a branch** → Branch 選 `main`，資料夾選 **`/docs`** → 點擊 **Save**。
   - 等待約 1–2 分鐘，頁面會顯示正式問卷網址（`https://<你的帳號>.github.io/<儲存庫名稱>/`）。

---

## 步驟四：正式收件前試填與資料分析範本

1. **雙裝置試填測試：** 正式發放前，請務必用**電腦與手機**各開啟網址檢查版面與送出功能，確認 Google 試算表有收到測試列後再將測試列刪除。
2. **Python (`pandas`) 匯入與資料清理起始範例：**
   - 從 Google 試算表選擇「檔案 → 下載 → 逗號分隔值 (.csv)」，存為 `survey_raw.csv`：

```python
import pandas as pd

df = pd.read_csv("survey_raw.csv")

# 1. 篩選同意參與研究，並可依填答耗時檢視填答品質
valid_df = df[df["research_consent"] == "agree"].copy()
if "duration_seconds" in valid_df.columns:
    print("填答耗時分布（秒）：\n", valid_df["duration_seconds"].describe())

# 2. 計算李克特五等第滿意度平均分數
likert_cols = [
    "sat_food_quality",
    "sat_service_attitude",
    "sat_environment",
    "sat_price",
    "sat_overall",
]
valid_df["satisfaction_mean"] = valid_df[likert_cols].mean(axis=1)

print("有效樣本數：", len(valid_df))
print("各題平均數：\n", valid_df[likert_cols].mean())
```

---

## 附錄：問卷構面與欄位摘要

| 欄位代碼 (Column Key) | 題目與選項說明 | 所屬構面 / 類別 | 資料型別 |
| :--- | :--- | :--- | :--- |
| `server_received_at` | 伺服器收件時間 (Asia/Taipei) | Meta | Text |
| `submission_id` | 收執編號 | Meta | Text |
| `survey_code` | 問卷代碼 | Meta | Text |
| `client_submitted_at` | 前端送出時間 (ISO) | Meta | Text |
| `duration_seconds` | 填答耗時（秒） | Meta | Number |
| `research_consent` | 研究參與知情同意 (agree / decline) | Ethics | Text |
| `sat_food_quality` | 1. 我對餐廳的餐點品質感到滿意。(1-5) | Likert_Satisfaction | Number |
| `sat_service_attitude` | 2. 我對餐廳服務人員的服務態度感到滿意。(1-5) | Likert_Satisfaction | Number |
| `sat_environment` | 3. 我對餐廳的用餐環境感到滿意。(1-5) | Likert_Satisfaction | Number |
| `sat_price` | 4. 我對餐廳的餐點價格感到滿意。(1-5) | Likert_Satisfaction | Number |
| `sat_overall` | 5. 整體而言，我對此次用餐體驗感到滿意。(1-5) | Likert_Satisfaction | Number |
| `open_overall_experience` | 1. 您對此次用餐體驗的整體感受為何？ | Open_Ended | Text |
| `open_food_quality` | 2. 您對餐廳的餐點品質有什麼看法？ | Open_Ended | Text |
| `open_service_impression` | 3. 您對餐廳服務人員的服務有什麼印象？ | Open_Ended | Text |
| `open_improvements` | 4. 您認為餐廳有哪些值得改善的地方？ | Open_Ended | Text |
| `open_revisit_factors` | 5. 哪些因素會影響您再次光顧這間餐廳的意願？ | Open_Ended | Text |
