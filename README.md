# 婦產科次專科每週文獻 OB/GYN Weekly Literature

每週一清晨（台北時間）自動從 PubMed 擷取婦產科 14 個次專科的最新文獻，並發布到 GitHub Pages：
https://cxrfile39-cell.github.io/OBGYN/

製作者：**JH CHIU MD · Claude 5.5**

## 功能
- 搜尋區間可選 7 天（每週，可回看各週）／30 天／1 年／2 年
- 14 個次專科分類，附「全選／全不選」按鈕
- 四類文章分區顯示：原著研究、綜論、統合分析／系統性回顧、共識／指引；各區顯示篇數，點擊展開
- 期刊 IF 徽章、可依 IF 排序；「只看重點期刊」、關鍵字搜尋（含摘要）、依次專科或依日期排列
- 每篇提供摘要（點開才載入）、PubMed、DOI 全文、PMC 免費全文連結
- 長區間每區塊顯示 PubMed 實際總數，並可一鍵在 PubMed 查看全部
- 頁尾搜尋邏輯說明（各次專科 PubMed 語法，可直接在 PubMed 執行）
- 瀏覽人次（GoatCounter）
- ⭐ 收藏文章（存在瀏覽器，跨週保留）
- 📥 匯出引用：目前列表或收藏匯出為 RIS（EndNote／Zotero），自動向 PubMed 補齊作者、卷期頁碼
- 🔗 分享此畫面：網址記住目前區間、週次、次專科、文章類型、關鍵字與排序
- 📱 加到主畫面（PWA：manifest 與 App 圖示）
- 🆕 標示新指引、🔥 標示高 IF（門檻 5／8／10 可選），並可一鍵只看這些文章
- 手機、電腦都可看，支援深色模式；網站小圖示與 LINE／Facebook 分享預覽

## 自動更新流程
`.github/workflows/update.yml`：
1. 每週一 05:37（台北時間）自動執行；修改程式推送到 `main` 時也會執行。
2. `scripts/fetch_pubmed.py` 抓取本週資料、補建最近 4 週存檔、更新 30 天／1 年／2 年區間（同一週內不重複抓長區間）。
3. 把資料 commit 回 repo（若期間有人修改 repo，會自動合併後重試）。
4. 獨立的 deploy job 發布網頁到 GitHub Pages。

## 選用設定
在 **Settings → Secrets and variables → Actions** 新增：
- `NCBI_API_KEY`：NCBI API key（免費申請，抓取較快較穩）
- `NCBI_EMAIL`：你的 email（NCBI 建議提供）
- `OPENALEX_API_KEY`：OpenAlex API key（免費，到 openalex.org 註冊後在 openalex.org/settings/api 複製）。用來取得期刊 IF 近似值；沒設定也能跑，但每日額度很小，可能偶爾抓不到。

瀏覽人次：GoatCounter（cxrfile2.goatcounter.com）。要在頁尾顯示累計人次，需在 GoatCounter 的 Settings 勾選 *Allow adding visitor counts on your website*。

## 期刊 IF
- **IF≈**：OpenAlex 期刊 2 年平均被引次數，每週自動更新；計算概念同 IF，但與官方數值有落差。
- **JIF**：官方 Clarivate JCR 數值，需手動填在 `scripts/jif_override.json`，例如：
  ```json
  { "_jcr_year": "2025", "Obstet Gynecol": 7.2, "BJOG": 4.8 }
  ```
  鍵為網頁卡片上的期刊縮寫。有填的期刊優先顯示官方 JIF。

## 調整
- 搜尋字串（MeSH／關鍵字）：`scripts/fetch_pubmed.py` 中的 `CATEGORIES`
- 重點期刊清單：`CORE_JOURNALS_DISPLAY`
- 更新時間：`.github/workflows/update.yml` 中的 `cron`（UTC 時間；請避開整點，GitHub 整點排程常延遲數小時）
- 環境變數：
  - `RETMAX`：每個次專科每週篇數上限（預設 300）
  - `BACKFILL_WEEKS`：每次檢查並補建最近幾週（預設 4）
  - `KEEP_WEEKS`：每週存檔保留幾週（預設 104，約 2 年）
  - `ABS_KEEP_WEEKS`：摘要檔保留幾週（預設 26；更早的週次由網頁向 PubMed 即時讀取摘要）
  - `RANGE_N`：長區間每區塊顯示篇數（預設 40）
- 每週範圍固定為上週一～上週日（台北時間），各週不重疊

## 檔案結構
```
.github/workflows/update.yml   每週排程、資料更新與網頁發布
scripts/fetch_pubmed.py        PubMed 擷取（僅用 Python 標準函式庫）
scripts/jif_override.json      手動填寫的官方 JIF（選填）
docs/index.html                網頁
docs/favicon.svg 等            網站小圖示、App 圖示、分享預覽圖、manifest.webmanifest
docs/data.json                 最新一週資料（不含摘要）
docs/archive/                  每週存檔與 index.json
docs/abs/                      每週摘要（網頁點開摘要或搜尋時才載入）
docs/range/                    30 天／1 年／2 年區間資料
docs/journals.json             期刊 IF 快取
```

分類依 MeSH 與關鍵字自動判定，同一篇可能出現在多個次專科；內容僅供參考，臨床決策請以原文為準。
