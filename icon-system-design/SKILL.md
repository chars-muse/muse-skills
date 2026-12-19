---
name: icon-system-design
description: Design a coherent icon set for a space or app — scan the existing design system for evidence (tokens, radius, fonts, current icons), write an icon style sheet where every decision cites its source, prove it with a small calibration sample inside the real UI in light and dark, then draw original SVG icons on one grid, validate them mechanically, and optically review at use size. Use when a UI needs new icons, emoji or placeholder icons must be replaced, existing icons look inconsistent or misaligned, or a custom icon must match an established set; 當使用者說圖示不一致、要換掉 emoji 圖示、需要一套符合風格的 icon 時用。
---

# Icon 系統設計（摘要整理版）

> 技能版本：2026-12-19（初版）｜版本指紋：`8940824d`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-19）
- 初版：把「做一套 icon」拆成證據掃描→風格表（每項決定附來源）→校準樣本→原創繪製→機械驗證→光學審查的流程，補既有 UI 技能未涵蓋的 icon 生產方法。

來源（2026-12-19 查證，先查 awesome-hub-gh 索引 `design.icons`，再以 GitHub 現況驗證）：
- sergiobanhos/generate-icons（MIT，336 stars，最近 commit 2026-11-26 `e407e6d2`）：依 design system 證據生成整套原創 icon 圖庫（風格表、樣本先行、SVG/sprite/元件輸出、驗證）。https://github.com/sergiobanhos/generate-icons
- Jaksenc/icon-design（MIT，1,000 stars，v0.2.0，最近 commit 2026-12-09 `da41f91f`）：配合既有 icon 系統補畫/修正、校準樣本、光學審查與 SVG 稽核。https://github.com/Jaksenc/icon-design
安全檢查：只讀 SKILL.md/README/目錄與程式碼搜尋，未執行上游任何腳本、未安裝任何上游程式。generate-icons 的 scripts/ 為 Python 3.8+ 標準函式庫（其 SKILL.md 自述；程式碼搜尋 subprocess／urllib／os.environ／eval／requests 皆 0 筆）；icon-design 附 icon_tool.py 稽核工具，本技能只取方法、不執行上游工具，驗證改用自己的檢查腳本。此為摘要版，實際使用時先讀上游 SKILL.md 與 references/。與既有技能分工：impeccable／ui-ux-pro-max 管整體設計品質；interface-polish-details 管元件微細節（含圖示光學對齊的量測）；本技能只管「icon 集合本身的生產與一致性」。

## When to Use

- 新空間/新功能需要一組 icon，而現有的是 emoji、隨手 SVG、或不同套件混搭、粗細圓角不一致。
- 要補畫單一 icon 配合既有系統（如配合 Lucide 風格補一個缺的圖示），或修正看起來歪、偏、糊的既有 icon。
- 審查既有 SVG 資產：viewBox 不一、stroke 粗細混雜、尺寸下不可讀、深色模式下消失。
- 產出可交付的 icon 包：SVG 檔案、sprite、CSS 狀態、manifest 與檢視目錄，讓之後的空間直接沿用。

不適用：品牌 logo/商標重繪（永遠不徒手重繪第三方商標，需要品牌標誌時用官方資產）；像素風遊戲精靈（用 pixel-art-studio／sprite-gen）；插畫與海報（用 canvas-design）。Icon 是功能符號，不是裝飾插畫。

## Prerequisites

- 先盤點宿主系統：專案的 token（顏色、圓角、邊框）、字體、既有 icon 用法（哪個套件、尺寸、stroke 覆寫）、Icon wrapper 元件與深色模式策略。沒有盤點就畫，等於再製造一套不一致。
- 決定範圍與出口：這套 icon 用在哪（選單、按鈕、狀態、空狀態、落地頁）、使用尺寸（16/20/24px）、單色或雙色、輸出格式（inline SVG／sprite／元件）。範圍未定先問，不要整包先畫。
- 原創原則：每條 path 自己在網格上畫；不複製 Lucide/Heroicons/Phosphor/Material/SF Symbols/Font Awesome/Tabler 等任何套件的 path，不徒手重繪品牌標誌。

## Procedure

### 1. 證據掃描：先讀系統，再決定風格
1. 掃描證據並逐項記錄來源（file:line）：品牌色與中性色 token、圓角與邊框 token、深色模式策略、字體類別、元件圓角程度、陰影/漸層使用、既有 icon 套件與最常用圖示、客製 SVG 的特徵；同時列出「缺口」（找不到的證據）。
2. 掃描只是找證據、不做決定：打開主要 token 檔與一兩個真實元件（導覽、按鈕）確認掃描結果；使用者提供的截圖也算證據（stroke/fill、粗細、圓角、色調、體積感逐項判讀）。
3. 證據足夠的判準：知道品牌色、中性色、UI 圓角程度，且（既有 icon 風格或明確視覺語言）二者有一。證據弱或矛盾（無 token、兩個風格不同的 icon 套件並存、淺色 token 但畫面有深色模式）時不要猜：用一小批附選項的問題補齊（風格、品牌色、圓角、淺/深、參考截圖），答案填進同一張風格表。

### 2. 風格表：每項決定都要有理由與來源
4. 寫 icon-style 定義（JSON 或文件皆可）：網格（如 24）、live area（如 2–22）、stroke 或 fill、stroke 寬度或色調數、圓角半徑、線帽（round/square）、狀態（default/hover/active/disabled）、尺寸階、淺/深色 palette、深色模式選擇器。
5. 每項決定附 rationale：`{"decision":"radius 2.5","because":"--radius 0.75rem（12px），24 網格上約 0.2 倍","source":"app/globals.css:14"}`。沒有來源的決定就是猜測，標記待確認不要默默定案。
6. 配合既有系統時（補畫情境）：先量既有圖示的幾何（網格、stroke 寬、圓角、keyline 形狀：圓/方/直立矩形/水平矩形的安全框），新圖示套同一組參數；標準概念優先沿用宿主套件既有圖示，真的缺才補畫。

### 3. 校準樣本：小樣本放進真 UI 先驗證
7. 先畫 6–8 個代表性 icon（涵蓋圓形、方形、對角、填滿、細節多的各一），放進真實 UI 的 mock（側欄、按鈕、空狀態）以實際使用尺寸呈現，淺色與深色各一份，與現有圖示並排比較。
8. 校準判準：在使用尺寸下（不是放大圖）逐一檢查——輪廓可辨識、粗細與鄰居一致、光學重量平衡（同尺寸下不顯得特別大/小/重）、深色底上不消失。樣本不過就改風格表，不要硬畫完整套再回頭。
9. 樣本通過後才展開全套；全套清單由介面盤點產生（選單、路由、狀態列舉、現有 emoji 位置），不要憑空想圖示。

### 4. 繪製：原創 path、網格紀律
10. 每個 icon 在風格表網格上自己畫 path：關鍵點落在整數或半整數座標、stroke 寬全套一致、圓角用同一半徑、線帽一致；複雜圖示先用 keyline 形狀定外框再畫內部。
11. 保持可讀性：16px 下細節會糊掉的線條（間距 <1.5px 的平行線、小於 2px 的洞）要簡化或加大間距；同概念的變體（outline/solid）外框必須一致。
12. 單色圖示用 currentColor 讓顏色跟隨文字；雙色圖示的次要色調用 token 變數，不要寫死 hex 在每個檔案裡。

### 5. 機械驗證（不過不交付）
13. 逐檔檢查：viewBox 統一、無外部參照（無 http 連結、無 <image>、無外連字體）、stroke-width 與風格表一致、座標在 live area 內、檔案大小合理（單一 icon SVG 通常 <2KB，過大代表 path 沒簡化）。
14. 無障礙：裝飾性 icon 加 aria-hidden="true"；有意義的 icon（獨立按鈕）給 <title> 或 aria-label，且觸控目標 ≥44px（圖示本身可小、點擊區不可小）。
15. 產出清單：standalone SVG、sprite（symbol 彙總）、manifest（名稱/概念/關鍵字）、檢視目錄頁（淺/深色、使用尺寸、放大圖並列）。manifest 與實際檔案逐一對帳，缺檔或多檔都算未通過。

### 6. 光學審查（最後一關，看使用尺寸）
16. Squint 測試：把全套以使用尺寸排成一列，瞇眼或縮小看——有沒有哪個特別重、特別輕、偏一邊、或跟鄰居撞概念。光學對齊量測沿用 interface-polish-details（兩側空白比對、播放三角偏移 1–2px）。
17. 修正迴圈：改前/改後並排截圖（使用尺寸＋放大圖、淺色＋深色）驗證修正真的解決問題；同一 glyph 到處都偏時先查 viewBox，不要每處加偏移。
18. 交付報告：風格表與其來源證據、樣本校準結果、驗證數字（檔案數、檢查通過數）、檢視目錄位置。沒有校準樣本證據不得宣稱「風格一致」。

## Pitfalls

- 跳過掃描直接畫：畫出一套「好看但不屬於這個產品」的 icon，是最常見的浪費；風格表每項決定都要能指回證據。
- 在放大圖上審查：放大 200% 完美的 icon 在 16px 可能是一團糊；所有判準以使用尺寸為準，放大圖只用來修 path。
- 複製套件 path 換色：複製 Lucide 等套件的 path 再改名不算原創，也可能踩授權；要沿用就整套沿用並註明授權，要原創就自己畫。
- stroke 寬隨手寫：2、1.8、2.25 混雜是「不一致感」的主因；風格表定死一個寬度（或明確的兩階），驗證逐檔檢查。
- 深色模式只驗淺色：寫死深色 hex 的 icon 在深色底上直接消失；currentColor＋淺/深雙份校準是硬步驟。
- 觸控目標跟著圖示縮小：16px 圖示的按鈕點擊區仍要 ≥44px，圖示置中、padding 補足。
- 品牌標誌徒手重繪：需要品牌 icon 時用官方資產或文字標籤，不要自己描 logo。

## Verification

- 風格表驗證：每項決定都有 rationale 與 source；抽查兩項能回到原始 token 檔對應行。
- 機械驗證（自己的檢查腳本）：viewBox 統一、stroke 一致、座標在 live area、無外部參照、aria 規則、manifest 對帳——全過才算通過，數字寫進報告。
- 校準驗證：樣本在真 UI mock 中以使用尺寸、淺/深色各截圖一張，squint 測試無異常重量/偏移。
- 本機邏輯實測（2026-12-19，stdlib 合成測試）：4 個合成 icon 的網格/stroke/座標/無障礙檢查與 manifest 對帳通過，腳本見每日自學紀錄。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
