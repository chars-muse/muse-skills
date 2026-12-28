---
name: animated-architecture-diagram
description: "Use when 使用者要流程跑起來講：動態架構圖、dashmotion、流程圖要會跑、光點沿箭線流動、把管線/排程/雷達流程做成會流動的圖或 GIF，或說「畫流程圖給我檢查」「流動連線」。靜態一頁圖解用 archify，網頁一般動畫用 gsap-skills。"
---

# 動態架構圖（dashmotion 為主，摘要整理版）

> 技能版本：2026-12-27（改版：先學透一支 dashmotion）｜版本指紋：`3483022a`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼）

主技能是 **csthink/dashmotion v2.2.4（MIT）**：深色底、語意色方塊、連接線虛線流動＋光點沿線旅行，單檔 HTML+SVG、零依賴、循環播放。2026-12-27 深讀其 SKILL.md 與全部 references（architecture-mode、flow-mode、layout-script、mermaid-input、how-it-works）後改版；先前六專案拼湊版（自製 STEP 分步導覽）已被 使用者 否決——「你隨便用 csthink/dashmotion 都比你自己弄的強」「你先學會一個再說」。不要再自創導覽層，先照 dashmotion 做對。

## 硬規則：先查真正跑動流程，不憑記憶想像（2026-12-27 使用者 定版）

> 「瞭解真正跑動流程才能做出來，不要自己憑上文或是記憶想像出流程。」

畫流程圖前先查實際跑動流程：讀腳本、排程/hook 設定、實測日誌，逐格確認誰讀到誰、條件在哪判斷、路徑往哪走；查不到的格子先查證再畫，不憑上文或記憶想像拓撲。2026-12-27 範例專案 圖犯的錯全是沒查實況想像出來的：

- **429 掛錯邊**：429 是雷達讀到的回應，標籤先放平台左邊、又放圖最下面，跟雷達沒關係；正確掛雷達旁/回程線，光點停在 429 方塊。
- **蓄水池位置與觸發邏輯**：先掛雷達左邊當「雷達爆量」，實際是 Seed 比對有更新但爆量才進蓄水池，蓄水池在 Seed 比對左邊，達條件連到「叫醒 AI 處理」再往下寫入，不是直接寫入。
- **內容指紋歸屬**：先標在雷達格，實際指紋是 Seed 比對時算的，歸 Seed 比對格。
- **公開同步多餘**：已暫停的公開同步還畫進圖，使用者 說不用就拿掉；流程圖只畫現在真的在跑的。

## When to Use

- 新建或改動資料流程/排程管線前，畫流程方塊圖給 使用者 檢查（來源→處理→目的地、每步排程與算力）。
- 講一支管線、雷達、派工流程怎麼運作，要圖會跑、連線會流動。
- 使用者說「流程圖要會跑」「dashmotion 那種」「流動連線」。
- Mermaid 流程圖要變成會動的圖（flowchart/graph、stateDiagram-v2 支援；其他類型明說不支援）。

## Prerequisites

- 節點、邊逐一對得回實查來源（hook 清單、排程、action、程式碼），不發明拓撲。
- helper：`scripts/render_dashmotion.py`（自有實作，方法學自 dashmotion 並引用出處；不執行上游程式碼、不跑 `npx skills add`）。spec JSON → HTML → GIF/MP4 一條龍。
- 交付預設：HTML 原稿＋GIF（聊天直接看）＋MP4。改圖改 spec 重產，不改成品。

## Procedure

### 1. 選模式（dashmotion Step 1）

| 要講什麼 | 模式 |
|---|---|
| 步驟、順序、分支、狀態轉換（什麼先發生） | Flow：單色綠電路風、中央主幹、START/END 藥丸、決策菱形虛線框 |
| 元件、服務、邊界、拓撲（系統由什麼組成） | Architecture：語意色票、邊界虛線框、光點＝請求在途 |

混合需求用 Architecture，動畫請求路徑本身就是流程。我們的管線/雷達圖多半是 Architecture。

### 2. 先簡化方塊（使用者 實測，2026-12-27）

- **方塊太多就看不清**：來源併成一格（IG／X／Threads／ONCE JAPAN 一格寫清）、寫入與通知併成一格，總格數壓到約 11 格以內。
- 雷達方塊也可以簡化：同組併成一格逐行列名字（來源偵測 4 支併「雷達每 5 分鐘比對」、相簿整理 3 支併一格），總格數壓到 5 格左右，字放大。
- 字放大優先於資訊塞滿；手機上看不清等於沒畫。

### 3. 寫語意圖 spec，不手算座標

照 dashmotion layout-script 合約寫 JSON（範例 `examples/flow-dashmotion-spec.json`）：nodes（id/label/sublabel/type/tier/group）、edges（from/to/kind）、groups（region/subnet）、gates。座標、走線、邊界框由 helper 算。

- Architecture type 語意色票固定：frontend 青、backend 綠、database 紫、cloud 琥珀、security 玫紅、bus 橘、external 灰。顏色代表角色，整圖不換義。
- tier 分列（0 在上）；同一 top-level group 的 tier 連續，邊界才乾淨；巢狀最多 2 層。
- edge kind：sync 實線流動、async 點線（`2 4`，自己的 keyframes）、main 加粗強調、static 不動（慎用，見下）。
- Flow 模式 shape 只寫 pill/decision，step 不寫 shape。

### 4. 兩條動畫合約（dashmotion 核心）

1. **虛線流動**：`stroke-dasharray:5 5`，`stroke-dashoffset` 位移量必須等於一個完整週期（5+5=10），否則循環跳格。連接線一律由來源畫向目標，負位移才是順向。async 的 `2 4` 週期是 6，要自己的 keyframes。
2. **光點旅行**：`<animateMotion>` 的 path 直接複用連接線的 `d`，光點精確騎在線上；圓不寫 cx/cy；begin 錯開相位（用負 begin，光點一開始就在途中，不要停在左上角）。

使用者 修正（覆蓋 dashmotion 預設，實測定版）：

- **全部連接線都要流動**，不只上半部：每條邊虛線流動＋光點，下半部寫入→整理也要動。dashmotion 原則「光點 3–6 顆、不要每條邊都放」在 使用者 這邊不適用——他看的是整圖都在跑。
- **速度放慢約 3 倍**：dashmotion 預設虛線週期 0.75s 對 使用者 太快，定版 2.25s、光點約 80px/s。先試除以 10，使用者 定版改 3 倍（10 倍定格不動）。
- **方塊邊緣不用特效**：光點已經在連接線跑，邊框流光拿掉（2026-12-27 使用者 定版，推翻先前流光邊框）。
- **不要底部摘要卡、不要頁腳字、不要圖例列**：dashmotion 預設的 3 張 summary cards＋footer＋legend 全拿掉，圖面只留標題與流程本身；標題下小字、右上暫停鈕也移除（2026-12-27 使用者）。
- **Gate 標籤掛在讀到它的一方**，不要全擠一格放底部，也不要掛在發出訊號的一方：429 是雷達讀到的，標籤放平台→雷達的回程線上或雷達方塊旁，寫「平台回 429，雷達立刻停」（放平台左邊跟雷達沒關係，使用者 2026-12-27 糾正）；蓄水池在 Seed 比對左邊（比對有更新但爆量才進，達條件連叫醒 AI）；已暫停的公開同步不畫。
- **手機直式 STEP 導覽版不要做**：在 使用者 手機上不會動（2026-12-27 實測）。交付就是 dashmotion 版 HTML/GIF/MP4。

### 5. 版面紀律（dashmotion）

- 深色底 `#020617`＋40px 網格；標籤 15px、副標 11.5px（手機放大版，dashmotion 原 13/10 偏小）。
- 每個元件先畫不透明底 rect 再畫半透明色 rect（masking rule），連線不會透出來；繪製順序：邊界→連線→光點→方塊→標籤，光點消失進方塊而不是滑過去。
- 連接線 `fill="none"`（漏了會變黑色大三角）；箭頭停在邊界前 4px 不刺穿；跨層連線走側邊 lane，不穿方塊。
- 邊界框（region 琥珀 `8 4`／subnet 玫紅 `4 4`）靜態永不動畫，只有請求路徑流動。
- 無障礙：CSS 動畫包 `@media (prefers-reduced-motion: no-preference)`，reduced-motion 時移除光點；SVG 加 role/title/desc。

### 6. 產出與錄製

```bash
python3 scripts/render_dashmotion.py build spec.json out.html
python3 scripts/render_dashmotion.py record out.html out.gif --mp4 out.mp4 --seconds 8 --width 840
```

- HTML 支援 `?t=秒` 凍結動畫（SMIL setCurrentTime＋虛線 offset 同步），逐幀截圖確定性渲染，不用牆鐘錄影（幀會漂、SMIL 光點在虛擬時鐘下會停在原點）。
- **GIF 至少 25fps、MP4 30fps**：幀太少光點是跳格不是流動（24 幀被 使用者 抓過「不是流動，是跳動」）。
- 慢速版週期長，錄 8 秒左右看得出流動即可，不必錄完整週期。

## Pitfalls

- 不要自創 STEP 分步導覽層硬套：dashmotion 沒有這層，使用者 已否決自製版。先把一支學透。
- 方塊貪多、字縮小硬塞＝看不清。先併格簡化。
- 只有上半部在流動、下半部靜止＝不合格，逐條邊檢查。
- Gate 全擠底部一格、或掛在發出訊號的一方＝放錯位子；標籤掛在讀到它、要停下來的那一方。
- 流動太快（0.75s 週期）看不清、太慢（除以 10）定格不動；定版放慢 3 倍。
- GIF 幀率不足會跳格；延遲 begin 的光點會停在左上角，用負 begin。
- 跨層連線直線穿框；走側邊 lane。
- 不執行上游安裝程式、不跑 `npx skills add`；學方法、用自有 helper、引用 MIT 出處。

## Verification

- 抽幀看圖：方塊數、每支 hook 中文名都在（英文名字移除）、字無裁切、Gate 標籤位置對、底部無摘要卡無頁腳字。
- 連續幀比對：下半部連線光點有位移（像素差異 > 0），全部連線都在流動。
- 幀率與檔案大小回報（GIF ≥25fps）；HTML 原稿保留可重產。
- 改版驗證（2026-12-27）：以 `examples/flow-dashmotion-spec.json` 重產 範例流程 v5，5 格、全部連線流動、Gate 標籤各歸位、速度放慢 3 倍。

## 來源

- csthink/dashmotion v2.2.4（MIT，Copyright (c) 2026 Mars (csthink)）：兩模式選型、兩條動畫合約、語意色票、masking rule、確定性版面＋結構檢查、Mermaid 轉換保真、reduced-motion 與暫停鈕。本技能 helper 為自有實作，方法與規格學自該專案。
- 使用者 實測修正（2026-12-27 範例專案 流程圖五輪）：簡化方塊、拿掉底部說明與頁腳、全部連線流動、Gate 掛在讀到它的一方（429 在雷達旁）、速度放慢 3 倍定版、雷達併格逐行列、方塊邊框無特效、GIF 高幀率、手機導覽版不做。
- 先前六專案學習（flow-diagram-skill、diagram-animation、AI_Animation、animated-diagrams-skill、pr-lens）只留一句：STEP 分步導覽層不是 dashmotion 內建，使用者 不要自製版，該方向封存。
