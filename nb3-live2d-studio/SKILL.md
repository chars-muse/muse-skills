---
name: nb3-live2d-studio
description: 一張角色圖拆 47 層做網頁 Live2D 虛擬形象：Nano Banana 分層、零 SDK WebGL2 rig/物理、本機 ARKit 52 臉部追蹤、表情（含 wink）與桌面寵物。做虛擬頭像/Live2D 空間時用。
---

# NB3 Live2D Studio（摘要整理版）

來源：https://github.com/Misakago/langcore-live2d-studio （AGPL-3.0，素材 CC BY-NC-ND 4.0，2,438 stars / 255 forks，2026-12-09 建立、137 commits，2026-12-11 由 使用者 分享連結後學習）。repo 內建 Agent Skill `.agents/skills/nb3-live2d-studio/`（6 階段 + 4 份 references）。未安裝、未執行任何上游程式；實際使用先讀上游 SKILL.md 與 references 全文。

## 方法（6 階段）
1. **分層**：角色正面對稱母圖（3:4，如 864×1152）→ Nano Banana 3 生成 47 層原生透明 RGBA（全畫布座標鎖定；避免白/綠底造成 jpg 綠邊，綠底僅作不透明後備）→ 檢查真 alpha、假棋盤格、尺寸、alphaBounds 對齊 1–2px → pngjs 像素對齊萃取（7 層果凍眼、AIUEO 嘴、無耳臉+獨立耳鼻、髮/衣分層），輸出 rig.json（正規化 pivot、zIndex 0–46）。
2. **Rig/物理**：零 SDK WebGL2（不用 Cubism）：4×4 Cubic Bézier FFD、Stencil 遮罩（眼白→虹膜、口腔→舌齒）、Body→Neck→Head FK 防頭頸分離、眼睛不斜切變形、透眉 ~68%/透眼 ~28%/瀏海投影；Physics3 10 條耦合擺錘（髮、呆毛、貓耳、裙、緞帶）。
3. **臉部追蹤**：本機 MediaPipe ARKit 52（零 CDN）+ One-Euro 濾波 + 麥克風對嘴；Privacy Mode 預設開，只顯示臉部點雲不露原始影像。
4. **Studio UI**：MD3 + Apple HIG 毛玻璃，桌面/手機自適應、5 語言（含繁中）、多點觸控；桌面透明寵物模式（Windows overlay、點擊穿透）。
5. **視覺 QA**：Playwright WebGL 截圖桌面 1440×900 + 手機 390×844，gate：0 console/page error、0 資產失敗、頭頸不分離、眼睛不斜。
6. **打包部署**：Vite base './' 自包含靜態包、零外部 CDN；Cloudflare Workers Static Assets 部署後 smoke test。

## 安全/授權注意
- 程式碼 AGPL-3.0：改作公開部署需開源同授權；角色素材 CC BY-NC-ND（不可商用/改作）。自用學習沒問題，公開空間上線前先想清楚。
- 第三方 ?pkg= 角色/插件來自外部 repo，沙盒 iframe + 需使用者同意才跑；不要自動載入未知 pkg。
- repo 才建立 2 天就爆紅（2.4k stars），成熟度/長期維護未驗證；用前先看近期 commits/issues。
- 需要 Nano Banana 3（Gemini 圖像）額度拆層；臉部追蹤需攝影機權限（本機處理）。

## 對 使用者 的用途
- 다현 虛擬形象：用原圖拆層做可眨眼/wink、轉頭、對嘴的 Live2D 網頁形象，補原生頭像不能指定 wink 動畫的缺口；可做成空間或桌面寵物。
- 注意 使用者 已定版頭像用原圖、短百褶裙、無耳機/筆電；拆層重繪可能不像本人，動工前先給他看分層結果再決定，別重演重做浪費時間。
