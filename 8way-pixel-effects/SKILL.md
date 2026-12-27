---
name: 8way-pixel-effects
description: "Use when 做黯境獵手或其他等角/俯視像素遊戲的技能特效、斬擊、命中、投射物、爆炸、法術 sprite sheet，或使用者說 8 方向特效、像素特效、BOSS 攻擊特效：Three.js 3D 特效烘焙成 8 方向像素 sprite sheet（PNG+JSON），不手畫像素。"
---

# 8 方向像素特效烘焙（摘要整理版）

> 技能版本：2026-12-26（首版）｜版本指紋：`4c054047`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼）

來源：zaffre001/8way-pixel-effects（技能與烘焙工具 MIT，內含 Three.js MIT；256 個現成特效範例 CC0；repo 2026-12-16 建、3★、作者註明未在遊戲引擎實測，2026-12-26 查證並實跑）。安全檢查：bake.mjs 為本機 Node 靜態伺服器＋headless Chrome CDP，無憑證存取、無對外傳輸；未執行 install.sh。用途：黯境獵手等角像素特效（BOSS 攻擊動畫暫緩中，之後用）。此為摘要版，實際使用時先讀上游 skills/8way-pixel-effects/SKILL.md 與 references/authoring.md 全文。

核心觀念：不要手畫像素。先用 Three.js 做方向性 3D 粒子特效，烘焙器從 8 方向（S/SE/E/NE/N/NW/W/SW）渲染成像素 sprite sheet，透視與運動八方向自動一致；精力花在形狀與節奏，格線、清理、sheet 尺寸交給烘焙器。

## When to Use
- 黯境獵手或等角/3-4 視角像素遊戲的斬擊、命中、投射物、爆炸、法術、地面衝擊特效。
- 需要 8 方向一致的特效 sprite sheet＋JSON（格子大小、幀數、fps、每方向 pivot）。
- 環繞角色的特效（旋風斬、護盾）需要 front/back 兩張分層 sheet。
- 不適用：靜態像素圖（角色、圖示用 agent-sprite-forge/Flow 管線）、即時 3D 特效本身就是交付物。

## Prerequisites
- Node.js 22+（本機 v24.22.1 已驗）與 Chrome/Edge（本機用 Playwright 快取 Chromium，CHROME_PATH 指定路徑，CHROME_ARGS="--no-sandbox --disable-gpu"）。
- 無 npm 安裝；上游 repo clone 到工作目錄即可（約 39MB，含 256 範例）。
- 先決定：格子 64（小命中）/128（角色大小）/256（大招），全遊戲 dot 大小必須一致、不可逐特效改；角色約 57 dots 高（1.9 units）為基準，角色小一半就全部 `--detail 0.5`。幀數 8（短命中）/16（多階段），14–24 fps。

## Procedure
1. **先定節奏**：斬擊 sweep .14s＋fade .3s；命中第一幀近全尺寸、總 .3–.6s；投射物 .5–.8s 無縫循環（移動交給遊戲、命中另做）；爆炸/地面衝擊 flash 1–2 幀、expand .2s、debris .4s；上升物依序升 .2s、hold .3s、break .3s。一個主形狀＋一兩個輔助。
2. **寫 3D 特效** `effects/name.js`：先讀 authoring.md，再查 examples/INDEX.md（256 個一行一個）找最接近的形狀/運動，只讀一兩個範例檔。範例正好是需求就複製改顏色/大小/節奏；否則只取結構，形狀顏色節奏重新做（換色範例不算新特效）。範例 CC0 可免標示使用。
   - 介面：`info`（title/place: caster|target|projectile/cell/frames/fps/loop/center/time，環繞特效加 split）＋`create(root, forward)` 回傳 `t =>` 更新函式。座標 +X 前、+Y 上、+Z 右，原點在角色腳下，root 已旋轉不要自己算方向。相機正交俯角 40°，1 unit = 30 dots。
   - 隨機只用 `rng(seed)` 在 create 內產生，外觀只能依賴 t，禁止逐幀抽新隨機。
3. **烘焙**：`node <skill>/scripts/bake.mjs --dir <work> name`。輸出 sheets/name.png＋.json、review/name.png、source/name.webp（3D 原稿）、preview.html。烘焙器檢查尺寸、雜點、碎屑、裁切、空格，失敗 exit 1 並給原因。選項：`--detail`、`--frames`、`--tone`（合併相近色）、`--cut`（dot 覆蓋門檻）、`--outline`（1-dot 外框）。
4. **親眼看 review 圖**（四方向、深淺底、底部 3D 原稿）：通過檢查只代表乾淨不代表好看。逐項問：單格看得出是什麼嗎、會不會碎成三四團、實際大小主形狀夠粗嗎；四方向都讀得懂嗎（S 行單獨看，前後排列在 S 被壓扁重疊、最弱）；最大時刻在早幀嗎（dot 數快升慢降，循環持平）；淺底輪廓還在嗎；消失時是碎開變薄還是整片淡出；有沒有重複形狀或碎屑噪點。先修最差的一項再烘，通常 2–4 輪；改壞就還原。
5. **進遊戲**：sheet 列由上而下 S/SE/E/NE/N/NW/W/SW；JSON pivot（逐方向不同）對齊角色腳下（附著目標用目標腳下、投射物用彈體位置）；Nearest filter、無壓縮。向前伸的特效在 N/NE/NW 畫在角色後、其餘在前；split 特效 `_back` 在後、`_front` 在前。

## Pitfalls
- 主形狀太細：1 dot = 0.033 units，飛行碎片厚度 s ≥ 0.04，主形狀與分支 ≥ 3 dots（0.1 units）；1–2 dot 線在實際大小會消失。十個粗碎片勝三十個細的。
- 半透明重疊、淡光暈、軟煙會變糊塊：用 discard 切邊、內部塗不透明；覆蓋不到一半的 dot 不畫。
- 顏色四階：A 深而濃（淺底時變輪廓）、B 主色佔最大面積、D 核心窄；A→D 色相微移。噪點特徵要大於 4 dots。
- 火/魔法/毒等團塊：多球重疊用 MaxEquation＋depthTest false，熱的贏、併成一團。岩/冰等實體：一面一色調、背後加一 dot 厚的深色 BackSide 分開重疊件，光源固定視角左上不隨方向轉。
- 平面片從某些方向變一條線：放地面、給厚度、或多片交叉；面向相機的 quad 不顯示方向、不可當主形狀。
- 前後排列在 S/N 壓成 0.64×：往前改變高度、大件偏離中線讓中間路徑可見；鋸齒少彎、段長。
- 消失不要降透明度：噪點門檻開洞、變薄、碎成片；細於一 dot 就停畫（否則變虛線）。
- 循環相位 `(i/N + t) % 1`，t 只乘整數。碰格邊就移 center、放慢、或加大格子；空格就縮短 time 步距；圖層消失查 frustumCulled=false 與 renderOrder。
- 上游未在引擎實測、星數低（3★）：進黯境獵手前先在遊戲內實測 pivot、繪製順序與效能，不要直接全量採用。

## Verification
- 2026-12-26 實跑：Node v24.22.1＋Playwright Chromium（CHROME_PATH 指定、--no-sandbox），烘焙 slash（1024×1024、cell 128、8 幀×8 方向、10 色、check passed，含 front/back split 兩張）與 arcane_explosion（2048×1024、16 幀、7 色、check passed），exit 0；review 圖親眼確認四方向斬擊弧形可讀、S 行不塌陷；slash.json 含 directions/pivot/fps/filter 欄位齊全。
- 證據：~/workspace/skill-learning-8way/work/（sheets/、review/、preview.html）；上游 clone 在 ~/workspace/skill-learning-8way/repo。
- 每次使用驗證：烘焙 exit 0＋check passed、review 圖親眼看過、JSON pivot 對齊、遊戲內 Nearest filter 實測。
