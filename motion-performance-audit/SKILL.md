---
name: motion-performance-audit
description: Audit and fix animation jank in spaces and games — layout thrashing, paint-heavy effects, scroll-driven motion, blur abuse, will-change misuse — by classifying every animation by rendering step (composite/paint/layout), applying never-pattern rules, FLIP rewrites, and before/after frame measurements. Use when animations stutter, transitions feel choppy, scrolling lags, a photo wall or game drops frames, or when reviewing CSS/JS animation code before delivery; 當使用者說動畫卡、滑動不順、掉幀、轉場頓時用。
---

# 動畫效能稽核（摘要整理版）

> 技能版本：2026-12-19（初版）｜版本指紋：`95003776`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-19）
- 初版：把「動畫卡頓」拆成依渲染步驟分級的稽核規則（composite／paint／layout）、禁止模式、FLIP 改寫與幀量測驗收，補 performance-optimization 通用流程未逐項列出的動畫專屬判準。

來源（2026-12-19 查證，先查 awesome-hub-gh 索引 `design.motion-principles`／ibelick-skills，再以 GitHub 現況驗證）：
- ibelick/skills 之 fixing-motion-performance（MIT，3,502 stars，最近 commit 2026-12-11 `9cbc21ec`）https://github.com/ibelick/skills/tree/main/skills/fixing-motion-performance
安全檢查：該技能目錄只有單一 SKILL.md（5,565 bytes，純 Markdown，無程式碼、無安裝腳本、無憑證存取）；未執行上游 `npx skills add` 安裝，未安裝任何上游程式。此為摘要版，實際使用時先讀上游 SKILL.md 全文。與既有技能分工：performance-optimization 管「先量測找瓶頸」的通用流程；game-feel 管打擊感手感；本技能只管「動畫為什麼掉幀」的逐項稽核與改寫。

## When to Use

- 動畫卡頓、轉場頓、捲動不順、照片牆/清單滑動掉幀、遊戲畫面幀率不穩，但還不知道是哪個效果造成的。
- 新增或修改 UI 動畫（CSS transition/animation、WAAPI、Motion、GSAP、rAF）前後做效能審查。
- 程式碼裡出現 will-change、blur/filter 動畫、scroll 事件驅動、CSS 變數動畫、View Transition，需要逐項判定能不能留。
- 交付前驗證動畫：量測幀時間分佈與長任務，證明改寫真的變順（接 verify_production_delivery 的證據要求）。

不適用：載入慢、請求瀑布、bundle 太大（用 performance-optimization／vercel-react-best-practices）；動畫「不好看」的手感調校（用 game-feel／motion-design-skill）；Canvas/WebGL 遊戲主迴圈的渲染瓶頸先量 draw call 與邏輯耗時，本技能的 DOM 規則只適用於 DOM/CSS 動畫層。

## Prerequisites

- 先分清卡頓發生在哪一層：DOM/CSS 動畫、Canvas 2D、WebGL/Three.js、還是主執行緒被資料處理佔住。層不同，查法不同，不要拿 DOM 規則去修 WebGL。
- 量測工具就位：瀏覽器 Performance 面板或等價量測（幀時間、長任務 >50ms、FPS），手機寬度與真機條件優先；沒有量測就只能做靜態稽核，結論要標「未量測」。
- 審查預設唯讀：逐項列違規（引用確切行/片段）→為什麼重要（一句）→具體改法；使用者要求修才動手，且不擅自換動畫函式庫。

## Procedure

### 先分類：每個動畫走哪個渲染步驟
1. **三級分類**：composite（transform、opacity，便宜）→ paint（color、border、gradient、mask、filter、陰影，中等）→ layout（width/height/top/left、grid/flex 尺寸，最貴）。稽核第一步是把每個動畫標上等級與影響面積（小元件 vs 大容器），後續規則依等級套用。
2. **幀預算**：60fps 目標下每幀約 16.7ms（含瀏覽器自身工作，留給自己的約 10ms）；量測時看 p95 幀時間與長任務次數，不看平均 FPS（平均會藏掉卡頓尖峰）。

### 禁止模式（critical，先抓這五個）
3. **同幀讀寫交錯（layout thrashing）**：寫入樣式後立刻讀 getBoundingClientRect/offsetWidth 等版面值，強迫瀏覽器同步重排。改法：先批次讀完所有量測、再批次寫入；或用 FLIP（First 量測→Last 套用終態量測→Invert 用 transform 拉回→Play 播放 transform）。
4. **連續動畫 layout 屬性在大表面上**：transition width/height/top/left 在大容器或清單上等於每幀重排。改法：位移用 transform、縮放用 scale；真的要變尺寸時只允許在小而隔離的元件，或用 FLIP 讓視覺是 transform。
5. **scroll 事件驅動動畫**：scroll handler 裡讀 scrollY 寫樣式會在主執行緒跟捲動搶幀。改法：scroll-linked 用 Scroll/View Timeline（animation-timeline: view()／scroll()）；可見性與暫停用 IntersectionObserver；禁止輪詢 scroll 位置。
6. **沒有停止條件的 rAF 迴圈**：常駐 rAF 在離屏、背景分頁、動畫結束後還在跑就是純耗電耗幀。改法：每個 rAF 迴圈寫明停止條件（動畫完成、元素離屏、分頁隱藏時 pause），離屏動畫一律暫停。
7. **多套動畫系統同時量測/改版面**：CSS transition、JS 函式庫、rAF 各自讀寫同一元素的版面會互相打架。改法：同一元件只留一套動畫系統；在既有系統內修規則，不擅自遷移函式庫、不部分遷移 API。

### 選對機制與量測紀律
8. **預設 transform＋opacity**：移動、縮放、淡入淡出都用這兩個；JS 驅動只在互動需要（拖曳跟指、物理、手勢）時用；paint/layout 動畫只允許小面積、短時間、一次性效果；能降級技術就不要直接砍掉動畫。
9. **量一次、動 transform**：動畫期間不要反覆讀版面；需要版面資訊時在動畫開始前量完並快取，動畫中只改 transform/opacity；版面型效果（展開、重排）一律 FLIP 化。
10. **捲動紀律**：scroll-linked 動畫不得在大表面觸發連續 layout/paint；reveal-on-scroll 用 IntersectionObserver 觸發一次性動畫，不要每幀算位置；長清單捲動卡頓先查 list-virtualization（是否一次載太多）再查動畫。

### Paint、圖層與模糊預算
11. **Paint 預算**：paint 型動畫（陰影、漸層、邊框色、mask）只准小而隔離的元素；不要在大容器上動畫 box-shadow/gradient；CSS 變數動畫只准局部 scope、不要動畫繼承型變數（會連帶子樹重繪）、不要用 CSS 變數驅動 transform/opacity/position。
12. **圖層紀律（will-change）**：compositor 動畫需要圖層提升但不要假設有；will-change 只在動畫前短暫、手術式使用（動畫結束移除）；避免大量或大面積提升圖層（記憶體與合成成本）；效能關鍵處用工具驗證圖層行為，不靠猜。
13. **模糊預算**：blur 動畫半徑 ≤8px、只准短的一次性效果、禁止連續動畫 blur、禁止在大表面動畫 blur；先試 opacity＋translate 能不能達到同樣視覺。

### View Transition 與改寫驗收
14. **View Transition 邊界**：只用在導航層級的畫面切換；互動密集的 UI（頻繁點擊、拖曳）不要用；需要中斷/取消的動畫不要用；尺寸變化可能觸發 layout，套用前量測。
15. **改寫驗收（量測閉環）**：改前量基準（p95 幀時間、長任務數、卡頓可重現步驟）；一次改一項；改後同條件重測，p95 與長任務改善超過噪音才保留，否則 revert 並記錄失敗嘗試。報告格式：違規位置→規則編號→改法→前後數字。沒有前後數字不得宣稱「變順了」。

## Pitfalls

- 用平均 FPS 宣稱順暢：平均 55fps 可能藏著每秒一次 100ms 卡頓；一律看 p95 幀時間與長任務。
- will-change 全域常駐：給每個卡片加 will-change 會爆圖層記憶體，手機上反而更卡；只在動畫期間、只給正在動的那個。
- 把 scroll handler 加 throttle 當解法：throttle 只是少跑幾次，仍在主執行緒搶幀；正解是 Scroll/View Timeline 或 IntersectionObserver。
- FLIP 只做一半：量了 First 卻在 Play 階段又讀版面，thrash 照樣發生；FLIP 的 Play 只能改 transform/opacity。
- 為了效能砍掉所有動畫：規則是降級技術（layout→transform、blur→opacity）不是移除回饋；按壓回饋等靜態線索要保留（接 interface-polish-details）。
- 拿 DOM 規則修 Canvas 遊戲：遊戲掉幀先量邏輯更新、draw call、精靈批次；DOM 規則只管遊戲外圍的 UI 層（選單、HUD 轉場）。
- 審查順手換函式庫：未經要求不遷移 GSAP/Motion/CSS 動畫系統；在既有系統內套規則。

## Verification

- 靜態稽核驗證：給定一段含已知違規的合成 CSS/JS（transition width、scroll handler 寫 opacity、連續 blur 20px、常駐 will-change、讀寫交錯），稽核必須逐項抓出並對應規則編號 3–13，漏抓或誤報都算未通過。
- 改寫驗證：把違規片段改寫後重跑同一稽核，違規數歸零；FLIP 改寫的數學（First/Last 差值→invert transform）在合成數值上驗算正確。
- 量測驗證：真實頁面改前/改後各量一次 p95 幀時間與長任務數（同裝置、同操作路徑），改善寫進報告；量不到的環境要明說「僅靜態稽核，未量測」。
- 本機邏輯實測（2026-12-19，stdlib 合成測試）：違規偵測、幀預算 p95 計算、FLIP 差值三項通過，腳本見每日自學紀錄。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
