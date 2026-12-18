---
name: interface-polish-details
description: Fix the small interface details that make a space feel off — buttons that shift when their label changes to Saving, nested corners that pinch, play icons that look off-center, timers that jitter, menus that open from nowhere, spinners that flash — with measurable rules (stable label width, concentric radius, optical alignment, tabular numbers, anchored popups); use for a quick or full polish review of an existing component after impeccable's audit ranks the problems, when the user says a control jumps, wobbles, or feels awkward.
---

# 介面細節打磨（摘要整理版）

> 技能版本：2026-12-18（初版）｜版本指紋：`61943c95`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-18）
- 初版：把「介面感覺不對」拆成可量測的細節規則（標籤寬度穩定、同心圓角、光學對齊、等寬數字、錨點彈出、回饋時序），補 impeccable 巡檢協議未逐項列出的微細節判準。

來源（2026-12-18 查證，先查 awesome-hub-gh 索引 `design.anti-slop`，再以 GitHub 現況驗證）：
- jakubkrehel/make-interfaces-feel-better（MIT，4,641 stars，最近 push 2026-12-18 `2a1d3aff`）https://github.com/jakubkrehel/make-interfaces-feel-better
安全檢查：純 Markdown 技能（SKILL.md＋分類參考檔），無程式碼、無安裝腳本；未執行上游 npx 安裝，未安裝任何上游程式。此為摘要版，實際使用時先讀上游 skills/make-interfaces-feel-better/ 各分類檔。

## When to Use

- 介面「感覺不對」但說不出哪裡錯：按鈕在儲存時位移、選單從空中冒出、圖示看起來偏一邊、計時器數字抖動、spinner 閃一下就消失。
- impeccable 巡檢已分級列出問題後，逐項修微細節時用本技能的量測規則驗收。
- 快速打磨審查（跟主路徑、最多報 5 個高/中嚴重度）或完整審查（最多 15 個發現）時，用分類表逐類檢查。

不適用：全新介面的風格定調（用 frontend-design／ui-ux-pro-max）；整體設計品質分級（用 impeccable）；本技能只管「既有元件的細節手感」，不改既有設計系統的刻意約定。

## Prerequisites

- 先找到「感覺不對的那一刻」：在螢幕邊緣打開選單、連按兩次儲存、盯著會變的數字旁邊的標籤。能指出使用者看到/感覺到什麼的細節才值得改。
- 與旁邊一個運作良好的元件對照，沿用專案既有 token 與樣式系統；「我偏好別的樣式」不是改一致介面的理由。
- 審查預設唯讀；使用者要求修才動手，且改最小範圍、改完驗證。

## Procedure

### 讓目標保持靜止（回饋類）
1. **標籤換字不移位**：儲存按鈕「儲存」變「儲存中…」時，兩個標籤疊在同一 grid cell（`display:inline-grid`＋`grid-area:1/1`），寬度由最寬的翻譯決定、隱藏的也佔寬；只顯示目前標籤且只暴露給輔助技術。驗證：儲存時旁邊的取消按鈕位置不動；測最長翻譯；窄寬允許換行。
2. **防重複送出與 spinner 閃爍**：送出立即鎖定防連點；快速回應會讓 spinner 閃現時，只延遲裝飾（spinner）出現並在完成時取消，絕不為了播完動畫而扣住已完成的操作；失敗時還原操作、保留輸入、允許重試。
3. **複製回饋**：只在剪貼簿寫入成功後才換圖示（固定槽位內換 glyph）；控制項名稱保持「複製」、用既有狀態區宣布「已複製」；連續複製時取消上一個重置計時、忽略舊嘗試的過期結果、卸載時清計時器；被拒絕存取時成功圖示永不出現，值保持可選取手動複製。
4. **骨架屏換真內容**：在最窄寬度比對佔位與真內容（媒體長寬比、行高、內距一致）；已知尺寸先保留空間，不為可變內容編造固定高度；重新整理時保留仍適用的舊結果並標示新鮮/過期。

### 表面與對齊（表面類）
5. **同心圓角**：兩層圓角表面共用均勻內距時，外層半徑＝內層半徑＋內距＋外層邊框寬（例：內 12px＋內距 8px＋邊框 1px＝外 21px）。內距不對稱或大於約 24px 時視為獨立表面、各自選半徑，不要硬套同心公式。驗證：量實際 token 值算公式，不用眼睛猜。
6. **光學對齊**：先把盒子置中；glyph 仍看起來偏時，在實際渲染尺寸比對兩側空白——尾端圖示多餘空白多就少 2px 內距（用 logical padding 跟隨方向）、播放三角往尖端移 1–2px（圓形按鈕與點擊區保持置中）；同一 glyph 到處都偏時先查 SVG viewBox，不要每處加偏移。
7. **陰影與邊框分工**：結構性邊框留在分隔線與輸入框，焦點/選取指示必須保留；高程卡片用專案陰影 token 對照配方，移除邊框時檢查盒子尺寸變化。

### 文字與數字（排版類）
8. **換行選對工具**：短標題孤字用 `text-wrap: balance`；短描述末行尷尬用 `text-wrap: pretty`；長 URL 撐寬卡片用 `overflow-wrap:anywhere`（保持可選取）；密集列把操作擠出畫面時讓文字欄縮小、操作保持可見。長文維持正常換行；禁止只在某寬度成立的手動斷行。
9. **截斷正確的元素**：flex 項目本身拒絕縮小時，給彈性項目 `min-width:0` 再截斷文字本身（`flex:1; min-width:0`＋標籤 truncate＋操作 `flex-shrink:0`）。用兩個只差結尾的檔名測試；使用者需要後綴才能選擇時保留後綴或允許換行；完整值不得只能靠 hover 取得。
10. **會變的數字**：計時器、變動價格、對齊的數字欄用 `font-variant-numeric: tabular-nums`；先驗證字型支援（比對 `11:11` 與 `00:00` 寬度）。位數變化（9:59→10:00）等寬數字也救不了——用同 grid cell 的隱藏最寬樣本保留寬度，且只暴露單一可讀值。

### 動效與互動（動畫/互動類）
11. **動效時長表**：鍵盤輸入/列 hover/重複導航即時或 ≤150ms（顏色/透明度）；tooltip 150ms ease-out；錨定選單進 250ms／出 150ms ease-out；置中對話框 scale 0.98→1；抽屜從所屬邊滑入、往同邊消失。連做三次同一互動：若要等介面跟上，就拿掉延遲或動畫；每個變化保留靜態線索。
12. **從觸發點彈出**：把定位元件算出的 transform-origin 套到縮放的元素（Radix/Base UI 的 CSS 變數），定位 transform 放 wrapper 避免被動畫覆寫；彈出視窗在視口角落翻面時，離觸發點最近的那點保持錨定。無計算 origin 時用最終位置推導（左對齊選單在觸發點下方就從 top left 縮放）。可逆的變化用 CSS transition 或可重定向彈簧；keyframes 只給播一次的序列；transition 放在基礎選擇器讓雙向都有效。
13. **按壓回饋**：偶爾按的按鈕 scale 到 0.96、150ms，transition 放靜止狀態讓提早放開能反向；重複工具列動作、大列、已有按壓處理的控制項跳過；保留靜態按壓線索（底色變化）給 reduced motion。連結永遠不符合 `:enabled`；ARIA-disabled 的控制項也要在程式碼擋啟動。
14. **Hover 不卡住**：靜止狀態在觸控上必須可用；hover 樣式只限有 hover 的主輸入裝置（`@media (hover:hover) and (pointer:fine)`）。次要操作預設顯示，精細指標上 hover/focus-within 才顯現時要保留空間讓標題不跳；焦點必須立即顯現且有可見焦點環；關閉的選單要把控制項完全移出互動。瀏覽器在自訂按壓底色上閃高亮時只在該控制項抑制 tap highlight；scale 是唯一回饋時保留原生高亮（reduced motion 可能移除 scale）。

## Pitfalls

- 只修「看起來」不修「感覺」：每個改動要能指出使用者看到/感覺到的差別（位移 px、抖動、閃爍），指不出來的偏好改動不要做。
- 同心圓角硬套：內距 >24px 或不對稱時強套公式反而怪；先量 token 再決定是否同心。
- 標籤寬度只測中文：最寬的往往是英文翻譯；用最長翻譯驗證，窄寬允許換行。
- 動畫扣住完成的操作：為了播完 spinner/轉場延遲呈現結果是反模式；延遲只能用在裝飾出現上。
- reduced motion 把回饋一起拿掉：每個動效都要有靜態線索（底色、文字、圖示變化），reduced motion 時保留線索。
- 審查變成重設計：本技能修細節不換風格；發現整體設計問題時回報並交給 impeccable 分級，不要順手大改。

## Verification

- 靜止驗證：儲存/複製/數字變化前後，鄰近控制項位置位移量測為 0px（截圖或版面幾何量測）；計時器 9:59→10:00 寬度不變。
- 圓角驗證：嵌套表面量外半徑、內半徑、內距、邊框寬，公式成立或已記錄獨立表面的理由。
- 互動驗證：同一控制項以指標、鍵盤、觸控各操作一次；在控制項外放開、操作中禁用、移到下一個控制項三種情境都檢查。
- 動效驗證：連做三次同一互動無等待感；中途反向時動畫從目前位置繼續；reduced motion 下靜態線索仍在。
- 本機邏輯實測（2026-12-18，stdlib 模擬）：同心圓角公式、穩定標籤寬度（最寬翻譯決定）、等寬數字寬度保留三項計算驗證通過，腳本見每日自學紀錄。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
