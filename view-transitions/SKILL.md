---
name: view-transitions
description: Animate SPA state changes (tab switches, list-to-detail, filter reorders) with the native View Transitions API — startViewTransition wrapping, unique view-transition-name pairing, pseudo-element styling, focus routing, reduced-motion and unsupported-browser fallbacks — without an animation library.
---

# View Transitions（原生畫面轉場，摘要整理版）

> 技能版本：2026-12-16（初版）｜版本指紋：`5656ad0b`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 初版：把 Chrome Modern Web Guidance 的 same-document transitions 指南與支援矩陣整理成空間可用的轉場判準，起因是 TWICELAND 分頁切換與相簿清單→詳情之間是瞬間跳變、使用者跟丟元素位置。

來源（2026-12-16 查證）：
- Chrome for Developers, Modern Web Guidance「Same Document Transitions」（2026-11-02 更新）https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/same-document-transitions
- 支援矩陣彙整（same-document：Chrome/Edge 111+、Safari 18+、Firefox 144+，2025-10-14 起 Baseline Newly Available；`types` 參數需 Chrome 125+/Safari 18.2+，Firefox 未支援 object 形式）https://webperfclinic.com/article/view-transitions-api-spa-2026
- shuding/next-view-transitions（2,380 stars，2026-12-08 更新；Next.js App Router 封裝，僅作框架整合參考，空間不引入）https://github.com/shuding/next-view-transitions
只學方法與判準，未安裝任何上游程式、未跑安裝器；API 為瀏覽器原生功能，無供應鏈風險。

## When to Use

- 分頁（tabs）切換、清單→詳情、篩選後重排、主題切換等「同一文件內狀態改變」時，想讓畫面連續變化而不是瞬間跳變。
- 使用者反映切換畫面時「不知道剛剛點的東西跑去哪」——共享元素 morph 正是解這個。
- 已有 GSAP/CSS 動畫但只是做淡入淡出：先評估原生 API 能不能取代，少一層 JS 動畫邏輯。

## Prerequisites

- 先確認切換本身已符合載入模式硬門檻（同幀切換、keep-alive 快取、固定比例框零位移）：轉場是錦上添花，不能拿來掩蓋載入慢或版面跳動。
- 轉場期間渲染被暫停、元素是快照：進行中的 CSS 動畫會凍結，canvas/影片元素不要當共享元素 morph。
- 與 impeccable 搭配：本技能給轉場做法，impeccable 巡檢負責量測（轉場中截圖、按下狀態、手機實機手感）。

## Procedure

### 基本型：包住狀態改變
1. 把更新 DOM 的函式包進 `document.startViewTransition(() => updateDOM())`；瀏覽器依序拍舊狀態快照→執行更新→拍新狀態→用 CSS 動畫兩張快照。
2. 不支援時直接更新（漸進增強，更新函式照樣執行，永遠保留無動畫路徑）：

```js
function changeTab(next) {
  if (!document.startViewTransition) { setTab(next); return; }
  document.startViewTransition(() => setTab(next));
}
```

3. 預設全畫面交叉淡入淡出（`root` 一對快照，約 250ms）；不需要共享元素時到此為止，不要為了炫而加 morph。

### 共享元素 morph
4. 給新舊兩邊的對應元素同一個 `view-transition-name`（任意字串，`none` 除外）；瀏覽器自動算位置/大小/樣式差並動畫。
5. **唯一性硬規則**：任一快照時刻同名元素至多 1 個；出現 2 個以上時瀏覽器直接跳過動畫、瞬間更新（不會報錯，只會「沒動畫」，最難查）。
6. 清單→詳情：清單每項給唯一名（或只在點選時給被點那項加上名字，如 `.selected` 類別），詳情主圖套同名；返回清單後在 `transition.finished` 解決後清掉暫時名字，避免下一次轉場撞名。
7. 只 morph 使用者正在追蹤的主要內容（主圖、標題、卡片）；每個元素都加名字會拖慢快照與動畫，也讓畫面變吵。
8. 變形拉伸修正：文字元素兩邊都設 `width: fit-content` 保持比例；寬高比改變的元素把 `::view-transition-old(name)` 與 `::view-transition-new(name)` 高度設 100%，並可用 `object-fit`/`object-position` 控制快照呈現。

### 樣式與節奏
9. 用 `::view-transition-group(name)`、`::view-transition-old/new(name)` 調時間與緩動；分頁切換類用方向感（forward/back 不同動畫）可用 `types` 參數分型（注意 Firefox 未支援 object 形式，型別動畫要能退化成預設淡入淡出）。
10. 轉場時間保持短（預設 250ms 等級）；超過約 400ms 的切換動畫在手機上會感覺遲鈍，且會推高 INP 體感。

### 無障礙（必做，不是選配）
11. **焦點路由**：轉場不管理程式焦點；DOM 更新後（或 `finished` 解決後）把焦點移到新畫面的標題/容器（`tabindex="-1"`），否則鍵盤與輔助科技使用者會失去位置。
12. **減少動態**：`prefers-reduced-motion: reduce` 時把 `::view-transition-group(*)`、`::view-transition-old(*)`、`::view-transition-new(*)` 的 animation 設為 none。

## Pitfalls

- 同名元素出現兩個（清單每項都掛同一個 `view-transition-name`）：動畫靜默消失，先查唯一性再查其他。
- 把轉場當載入遮羞布：資料還沒到就先轉場，新畫面是空的只會更明顯；先用骨架/快取解決載入，再加轉場。
- 轉場中使用者連點：連續觸發會中斷前一個轉場（`ready`/`finished` 可能 reject）；呼叫端要能承受中斷，不要在 `finished` 後才更新關鍵狀態。
- 共享元素含正在播放的動畫/canvas/影片：快照會凍結一幀，畫面像卡住；這類元素只做淡入淡出或不參與轉場。
- 忘記清理暫時名字：下一次導航撞名直接沒動畫；清理綁在 `finished.finally`。
- 用轉場取代焦點管理：視覺連續但焦點遺失，鍵盤使用者等於被丟在原地。

## Verification

- 支援路徑：手機/桌面各錄一次分頁切換與清單→詳情，確認共享元素連續移動、無拉伸變形、無閃爍。
- 不支援路徑：停用 API（或舊瀏覽器）重跑同流程，畫面瞬間切換但功能完整、焦點正確。
- 撞名檢查：故意讓清單兩項同名，確認已知行為（無動畫）並在程式加防護或註解標明唯一性來源。
- 減少動態：開啟系統減少動態後切換，確認無 morph/淡入淡出動畫。
- 焦點檢查：鍵盤操作切換分頁與進出詳情，焦點落在新標題/容器，Tab 順序合理。
- 效能：量測轉場前後 INP 與主執行緒長任務，轉場不得讓切換從同幀變成可感知延遲。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
