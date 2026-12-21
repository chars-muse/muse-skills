---
name: hyperframes-html-video
description: HTML→MP4 影片框架（HeyGen HyperFrames 摘要版）：用 HTML/CSS/GSAP 寫可 seek 的確定性動畫，逐幀渲染成 MP4，agent 友善。
---

# HyperFrames HTML Video（摘要整理版）

上游：heygen-com/hyperframes（Apache-2.0，108,811★，2026-12 更新活躍，9,268 commits）。與 Remotion 的差別：不需 React，純 HTML 即 composition，渲染確定性（同輸入同輸出）。

## When to Use
做卡片影片、技能介紹、產品/活動宣傳、動態字幕影片、圖表動畫時；或需要「改一幀不用重做整支」的影片專案。

## Prerequisites
Node.js 22.19+、FFmpeg。CLI：`npx hyperframes init <dir>`、`preview`、`render`、`check --json`。安裝套件前依家規先問使用者（名稱/版本/用途）。雲端 Studio 需 HeyGen 帳號（免費額度），本機 CLI 免費。

## Procedure
1. `index.html` 是根 composition：宣告變數、掛載 `compositions/` 的場景；媒體放 `assets/`。
2. **渲染合約（12 條核心）**：每個 timed 元素加 `class="clip"`＋`data-start`＋`data-duration`（秒）；影片長度＝根 `data-duration`；每場景一條 paused timeline 註冊到 `window.__timelines["<id>"]`；禁用 `Date.now()`、未種子亂數、網路抓取、timer、`repeat:-1`——畫面必須是 timeline 時間的純函數；不 tween clip 的 display/visibility；GSAP 變形的元素不加 CSS transform；媒體不 play/pause/seek（聲音用 `data-has-audio` 或獨立 `<audio>` 且必有 id）；字體只用內建或 `@font-face` 本地檔；資產路徑 `assets/...` 無前導斜線；場景檔用 `<template>` 包、根樣式 `#root`。
3. **工作迴圈**：先 `doctor --json` 檢查環境→設計前讀對應 type 參考（launch/explainer 等）→寫 HTML→`check --json` 修到零 error→`snapshot` 截圖自檢→使用者核准預覽後才 render。
4. **可編輯性**：一場景一 sub-composition；timed 元素寫死在 HTML 不用 script 生成；文案/顏色/媒體用變數（`data-var-text` 等）；內容留 90% action-safe、字幕與關鍵字 80% title-safe。
5. 先查 registry/catalog 有無現成區塊（圖表、地圖、字幕樣式），不要手寫已有效果。

## Pitfalls
- 技能會送使用統計（usage beacon），首次需告知使用者可拒絕。
- `skills add` 註冊表可能落後 main 數小時；用 `npx hyperframes skills update` 對齊 CLI 版本。
- CSS filter 做調色/模糊被合約禁止，素材處理走 `media-treatment`。
- 雲端模型（HeyGen Video 等）耗 credits，本機渲染免費——先分清。

## Verification
實測：讀上游 skills/hyperframes/SKILL.md 渲染合約 12 條與工作迴圈，CLI 指令與專案結構（index.html＋compositions＋assets）與 README 一致；未實際安裝渲染（安裝需使用者核准，依家規）。
