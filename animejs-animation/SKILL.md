---
name: animejs-animation
description: Anime.js 動畫。當使用者要做「空間卡片、按鈕、數字滾動、列表進出等 UI 動畫」或提到 anime.js、流暢動畫、UI 動效時使用。
---

# Anime.js 動畫

版本指紋：`808873ca`

來源：https://github.com/juliangarnier/anime（MIT）。用途：空間卡片、按鈕、數字滾動、列表進出等 UI 動畫；聊天卡片動效；技能庫慶祝動畫。

## When to Use

- 空間卡片、按鈕、數字滾動、列表進出等 UI 動畫；聊天卡片動效；技能庫慶祝動畫。
- 需要流暢、可控、可驗證的前端動畫時。

## Prerequisites

- 專案可安裝 npm 套件（安裝前先問使用者：名稱/版本/用途，同意才裝）。
- 目標瀏覽器支援 transform/opacity 動畫與 requestAnimationFrame。

## Procedure

1. 安裝：npm `animejs`（v4）或 CDN；空間內以模組引入，先問使用者同意安裝（名稱/版本/用途）。
2. 基本：`animate(targets, { translateX: 250, duration: 800, ease: 'outExpo' })`；v4 用 `animate`、`createTimeline`、`stagger`。
3. 時間軸：`createTimeline()` 串接多段（進場→停留→退場），用 label 對齊音效/數字。
4. 交錯：`stagger(60)` 讓列表逐項進場；數字滾動用物件屬性補間＋onUpdate 寫文字。
5. 路徑/形變：SVG path 動畫與 morph 用 `svg.createMotionPath` 等 v4 API。
6. 效能：只動 transform/opacity；大量元素用 stagger 分批；動畫結束回靜止（fill 還原）。
7. 無障礙：尊重 prefers-reduced-motion，關閉或縮短動畫。

## Pitfalls

- 動畫跑完元素停在終點不回靜止、只動 transform/opacity 以外的屬性造成卡頓、忘記 reduced-motion。
- 動畫只加回饋層、不改邏輯本身；結束回靜止，避免版面漂移。

## Verification

- 錄影或逐幀截圖：進場/退場完整、無跳幀、動畫結束版面穩定；reduced-motion 開啟時動畫停用。
