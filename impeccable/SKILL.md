---
name: impeccable
description: Anti-slop UI critique/audit/polish workflow for the user's spaces (TWICELAND, Lovely 的房間, games) when reviewing or refining an existing interface — heuristic critique, a11y/performance/responsive audit ranked P0-P3, and targeted moves (bolder/quieter/distill/typeset/layout) instead of generic redesign. Complements frontend-design (new builds) and ui-ux-pro-max (reference data).
---

# Impeccable（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`6becd333`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：Paul Bakaus https://github.com/pbakaus/impeccable （Apache-2.0），2026-12-12 每日自主學習查證：125,472 stars、最近 push 2026-12-12。安全檢查：上游含 npx 安裝器與首次執行時下載的 launcher binary——**未執行、未安裝**，只學方法；真要用其 CLI/detector 前須先經 使用者 同意並審腳本。無憑證存取需求（detector 宣稱 no API key）。此為摘要版，實際使用時先讀上游 skill/SKILL.src.md 與 reference/。

## 核心方法
- **先有脈絡再動手**：先確認產品給誰、做什麼、限制（PRODUCT.md 概念），並記錄既有視覺系統（DESIGN.md：字體/色票/間距/元件），之後每個改動都對照它，避免越改越不像自己。
- **用精確動詞下指令，不要「美化一下」**：critique（啟發式評分+先修什麼）、audit（a11y/效能/響應式，問題分 P0 阻斷→P3 打磨）、polish（出貨前最後一遍）、distill（刪掉不需要的）、bolder/quieter（放大膽/收斂）、typeset/layout/colorize/animate（單一面向調整）。一次一個目標元件。
- **抓 AI slop 的典型痕跡**：千篇一律的字體、紫藍漸層、卡片套卡片、彩底灰字、每個標題旁的圓角圖示磚、間距過擠、跳級標題。看到就點名、就地修，不要整頁重做。
- **在實際尺寸看渲染結果驗證**：手機寬度優先截圖檢查，批次修完一輪再看下一輪，不要改一處看一次。
- **最適合已存在的介面**：指著一個頁面/元件迭代；全新頁面是較難模式，先 shape（規劃 UX/UI）再 build。

## 視覺巡檢量測協議（·改，2026-12-14 滿 10 次進化新增）

巡檢不只看截圖印象，每項都要給量測值；跌破硬門檻的列 P1/P2 修到達標，風格與參考值的差異不列問題。

- **三寬度逐元件量測**：320/360/390px 各寬度逐項給 px 值（水平溢出、截字量、間隙），不要只測 390px 就宣稱窄寬通過。固定寬/nowrap/shrink-0 元件在 320px 必須有降級排版（縮字、換行、隱藏前綴、改上下排），逐元件驗：商店分頁、頁首膠囊、屬性標籤、BOSS 名列、怪獸標籤。
- **渲染環境無法切換視口時誠實替代**：視口切不了就以版面幾何計算替代（容器寬−固定元素寬＝可用寬，逐項算到 px，如「商店格 67.5px 放得下 4 字」「怪獸列 286≤288px」），並在回報標明「幾何驗證、非實拍」，不得宣稱截圖通過。
- **裝飾算投影間隙，不只看裁切**：帽子絨球、翅膀、光環等裝飾伸出頭像盒外時，量裝飾邊緣與版本戳記/面板邊緣的間隙 px（絨球-戳記 ≥8px、翼尖-面板邊緣 ≥4px）；只確認「沒被裁掉」不夠，重疊壓字一樣算遮擋。裝備頭飾時面板上留白要同步加大。
- **原始碼殘留稽核**：驗收時搜尋 <12px 任意值字級（如 text-[9px]/[10px]/[11px]）殘留必須 0 處、單行 truncate 殘留必須 0（sr-only 輔助文字除外）。小元件字級拉到 12px 後同步放大容器（如技能卡 100→112px），不要讓字變大卻被擠壓截斷。
- **技能名斷詞檢查**：技能卡名稱禁用 overflow-wrap:anywhere＋固定窄卡（英文名會詞中斷字、line-clamp 截尾字、8 字中文名末字孤行）。卡寬 ≥112px（內寬 ≥104px）、break-word＋word-break:keep-all（英文只在空格/連字號斷）、允許 3 行完整顯示；驗收量最長英文名（如 sprite-stacking）單行餘裕 ≥10px。
- **純文字段落詞界分段**：伺服器回傳字串、join 直出的清單、Toggle 說明、說明彈窗等未分段段落，CJK 預設斷行會拆詞（如「請/求」「硬門檻規/範」）。用詞界分段（Intl.Segmenter 中文詞界切分、每詞 nowrap、標點黏前詞）或語意 phrase-chunk，數字與單位 keep-together；驗收截圖逐段確認無詞中斷行。
- **漸層底對比量尾端**：漸層尾端最亮處白字常只有 3.2–3.7:1，只量中段會漏。尾端加深一階到 ≥4.5:1；彩色數值字（如淺黃）在漸層不同位置逐位置算，邊界值（如 4.48:1）改白字或加深底色。
- **數字分隔檢查**：數字與單位/百分比要有分隔（「102/141 · 72%」），數字與前後字之間也要空格（「剩 21/30」「失效連結 ×2」），黏連成「剩21/30」一樣算數字黏連。
- **邊界狀態必拍**：徽章列滑到最右、技能橫列捲到底、設定頁捲到底、人物卡預覽開啟、商店分類滑開、戰場展開——問題幾乎都藏在這些狀態，只看首屏不算巡檢完成。拍不到的狀態要誠實列出，不要用首屏截圖充數。
- **點按灰色方塊根治（2026-12-15，相簿重複發生後新增）**：手機 WebView 按下元素會閃灰色方塊（tap highlight＋預設按鈕底色），宣稱「已寫 -webkit-tap-highlight-color: transparent」不算修好——必須全域套用且驗證按下狀態。硬規格：`* { -webkit-tap-highlight-color: transparent !important; }`；button/a/[role=button]/img 全部 background:transparent、outline:none、border:none（要邊框用 box-shadow 或明確 class）；:active/:focus 不得出現灰底（focus-visible 用主題色光暈）；img 加 -webkit-user-drag:none、user-select:none。驗證：模擬 touchstart/:active 狀態截圖確認無灰方塊，或在真機 WebView 實測；只查原始碼有該行 CSS 不算通過。所有新空間與改版預設套用，巡檢時逐一檢查頂部按鈕列、底部導航、卡片格子。
- **清單分頁硬門檻（2026-12-15，相簿一次全載卡骨架屏後新增）**：清單/相簿/照片牆超過約 60 項，一律分頁或虛擬捲動，禁止一次全載。首屏只載第一頁（約 40–60 項），捲動以 IntersectionObserver 觸發下一頁；後端查詢支援 limit/offset 或 cursor，篩選與搜尋在後端做，前端不得撈全部再過濾；總數用聚合查詢，不撈全部列來數。圖片 loading="lazy"＋decoding="async"，首屏外不預載；影片維持目錄索引、點開才載，不預載。實作細節見 list-virtualization。驗證：量首屏請求數、首屏傳輸量、清單 API 回應大小、首屏可見時間，附修前/修後數字；只宣稱「已分頁」不算通過，要有量測證據。反例：清單 API 一次回傳近 5,000 筆、約 3MB，前端渲染上千節點，4G 下開啟卡在骨架屏。

## 應用
- TWICELAND/ZONE、Lovely 的房間、遊戲 UI 改版前先 critique+audit 分級，P0/P1 先修，報告給 使用者 時附分級清單而非「我覺得更好看」。
- 與 verify_production_delivery 搭配：impeccable 管設計品質，production verification 管功能/資料/入口是否真的上線。
- 不取代 使用者 的審美裁決：他說原版比較好就停（頭像事件教訓）。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
