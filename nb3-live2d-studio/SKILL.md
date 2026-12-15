---
name: nb3-live2d-studio
description: 一張角色圖拆 47 層做網頁 Live2D 虛擬形象：Nano Banana 分層、零 SDK WebGL2 rig/物理、本機 ARKit 52 臉部追蹤、表情（含 wink）與桌面寵物。做虛擬頭像/Live2D 空間時用。
---

# NB3 Live2D Studio（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`104472a4`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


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

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
