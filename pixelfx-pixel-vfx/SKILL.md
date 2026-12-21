---
name: pixelfx-pixel-vfx
description: "Use when 像素遊戲需要特效、命中火花、爆炸、拾取閃光、法術或 sprite sheet，或現有像素特效看起來像貼紙沒打擊感：以程式生成像素 VFX（color+light 雙緩衝、act 前搖/凍幀/收招時序、contact sheet 迭代），先查現成效果再新作。像素特效、sprite sheet、遊戲 juice 特效。"
---

# PixelFX 像素特效（摘要整理版）

> 技能版本：2026-12-21（首版）｜版本指紋：`35068523`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼）

來源：patch-gg/pixelfx（MIT，13,466★，2026-11-13 更新；awesome-hub-gh 索引 `design.motion-principles`，2026-12-21 以 GitHub 現況驗證）。244 個以程式寫成的像素特效（火、爆炸、水、冰、閃電、近戰、投射物、奧術、狀態、UI、拾取、轉場等）＋自製新特效的迭代法（源自 Hugo Duprez 的 pixel VFX 方法：code is clay、trust your eyes、feed your references）。本技能只學方法與目錄用法，不執行上游 install/test 腳本；實際使用時以 git clone 取得唯讀副本，工具僅需 Node 18+（ffmpeg 選用）。

與既有技能的分工：game-feel 管「回饋分級與時序原則」（trauma 震屏、hit-stop 分級）；本技能管「特效本體怎麼生出來」——現成效果目錄、雙緩衝繪製、act 時序與 contact-sheet 迭代。pixel-game-shaders 管 WebGL 後處理鏈，與本技能的逐像素繪製互補不重複。

## When to Use
- 黯境獵手、騎士大冒險等像素遊戲要加命中、施法、爆炸、拾取、升級、死亡等特效時。
- 特效單獨看像貼紙、跟角色脫節（沒有前搖與命中凍幀）時。
- 需要把特效匯出 sprite sheet 給其他引擎或 canvas 遊戲用時。
- 現有特效在 1x 尺寸糊成一團、需要重作時。

## Prerequisites
- 有 pixelfx 的本機唯讀副本（`git clone https://github.com/patch-gg/pixelfx`，無 install 步驟）與 Node 18+。
- 知道目標遊戲的像素解析度與渲染方式（canvas putImageData、WebGL texture 或 sprite sheet 播放）。
- 先有美術方向一句話：是什麼、怎麼動、色盤、時序——沒有方向不要開寫。

## Procedure
1. **先查現成效果，不要直接新作**：`node tools/list.mjs <關鍵字>` 搜 id/名稱/標籤（如 `frost`、`slash loop`），或讀 `docs/CATALOG.md` 分類表。候選一律先 `node tools/render.mjs <id>` 產 contact sheet 並實際看圖再選——大多數需求是現成效果換參數。
2. **換參數而非改碼**：`palette`（暗→亮色階，`src/core/color.js` 的 PAL 色階如 fire/ice/electric/holy，或自訂 hex 陣列；藍火就是 `{"palette": PAL.ice}`）、`seed`（同款不同變化）、`flip`、`angle`、`light`（0..1+ 輝光強度）＋各效果 `meta.options` 的專屬旋鈕。試參數用 `node tools/render.mjs <id> --opts '{...}'`，不動原始碼。
3. **接入遊戲（二選一）**：
   - JS/TS canvas/WebGL 直接用碼：複製 `src/core` 與所需效果檔（零相依）。每 tick：`fx.update(dt)` → 清 frame → `fx.draw(frame,"back")`（角色後層）→ 畫角色 → `fx.draw(frame,"front")` → `composite(frame, img.data, background)` → `putImageData` 後以 `image-rendering: pixelated` 放大。WebGL 則每幀上傳合成 RGBA 為 texture，或預先烤 sheet。
   - 匯出 sprite sheet：`node tools/render.mjs <id> --sheet` 產透明格 PNG＋Aseprite 格式 JSON（`meta.pixelfx` 含 fps、loop、格尺寸、欄數、pivot）。匯入時 pivot 對齊 `meta.pixelfx.pivot`、nearest-neighbour、無壓縮、照 fps 播。輝光在 sheet 裡是帶 alpha 的顏色，暗場景讀作 additive；亮場景要重著色或放暗層。
4. **命中要有身體（act 時序）**：特效單獨存在像貼紙。用內建角色走 `createAct`（自動前搖、接觸凍幀、收招、震屏量 `act.shake`）；用自家角色則讀 `act`/`meta.pixelfx.act` 的 `windup`、`recovery`、`hits[].t/freeze`——角色攻擊動畫提前 windup 秒播，命中瞬間全場（特效＋角色）停更 freeze 秒。整套招式先看 `src/fx/moves/`（前搖→收招的鏈式攻擊），不要從單一特效拼招。
5. **新作特效走迭代迴圈（至少三輪）**：先讀 `docs/AUTHORING.md` 契約（meta、`draw(p,t,o)` 純繪製或 `create(o)` 模擬、局部座標、無縫循環、結束時畫面清空）。一句話定方向 → 找 2–3 個最接近的現成效果讀其技法（`Particles`/`Bits` 粒子、`p.disc` 半透明體、`cycle` 無縫粒子、`tileFbm` 火焰/水流）→ `node tools/new.mjs <類別>/<名稱>` 起稿；方向未定時寫 3–5 個真正不同的草稿全渲染、看完所有 contact sheet 再選 → 渲染、看圖、挑最差一點修、再渲染（`--all` 看每幀、`--mp4` 看全速動態）。有角色就補 `act`（t=0 前的前搖、釋放幀姿勢變化、接觸凍幀、收招），用 `node tools/act.mjs` 的 12fps 連續步與 mp4 判動態，不用 contact sheet 的抽樣幀判。
6. **交付前跑檢查**：`node tools/check.mjs <id>` 抓畫出畫布、一次性特效未以空畫面結束、循環接縫、未播種隨機、慢幀，act 另查 key 順序與手部瞬移；修到乾淨才算完成，刪掉未採用的草稿。

## Pitfalls
- 一次性 prompt 生特效品質平庸：上游明言 one-shot mediocre，必須 draft→render→look→refine，本技能的價值在迴圈不在單次生成。
- 1x 糊成一團的修法是減色、明確剪影、單一焦點、放大形狀，不是加細節；形狀內孤立噪點像素要提高 threshold、用 `at()` 量化、小形狀不加噪。
- 只看 contact sheet 抽樣幀判 act 動態會誤判：act 要看連續步與全速 mp4。
- 匯出 sheet 忘記對 pivot 或開壓縮/雙線性過濾，特效會飄移或糊邊；匯入設定是交付的一部分。
- 亮場景直接用烤好的輝光 sheet 會發灰：重著色或改走即時雙緩衝合成。

## Verification
- 查法實測（2026-12-21）：GitHub API 驗證 13,466★、MIT、2026-11-13 push、未封存；repo 樹確認 `skills/pixelfx/SKILL.md`、`src/core/`、`src/fx/` 分類與 `tools/render.mjs` 流程存在，SKILL.md 全文已讀。
- 使用時驗證：`node tools/render.mjs fire/torch` 能產出 `records/fire/torch/contact.png` 且實際看過圖；新特效 `check.mjs` 乾淨通過；接入遊戲後在真機尺寸截圖確認剪影可讀、act 凍幀有感。
