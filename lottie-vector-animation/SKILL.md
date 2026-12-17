---
name: lottie-vector-animation
description: Lottie 向量動畫。當使用者要做「輕量向量小動畫：慶祝效果、Lovely 角色小動作、載入動畫、按鈕回饋」或提到 lottie-web（airbnb/lottie-web）、流暢動畫、UI 動效時使用。
---

# Lottie 向量動畫

版本指紋：`01e6332f`

來源：https://github.com/airbnb/lottie-web（MIT）。用途：輕量向量小動畫：慶祝效果、Lovely 角色小動作、載入動畫、按鈕回饋。

## When to Use

- 輕量向量小動畫：慶祝效果、Lovely 角色小動作、載入動畫、按鈕回饋。
- 需要流暢、可控、可驗證的前端動畫時。

## Prerequisites

- 專案可安裝 npm 套件（安裝前先問使用者：名稱/版本/用途，同意才裝）。
- 目標瀏覽器支援 transform/opacity 動畫與 requestAnimationFrame。

## Procedure

1. 安裝：`lottie-web`；動畫檔用 After Effects 匯出 JSON 或 dotLottie；先問同意。
2. 播放：`lottie.loadAnimation({ container, renderer: 'svg', loop: true, autoplay: true, animationData })`。
3. 控制：`play/pause/goToAndStop(frame)`；互動觸發（點擊播一段）用 segments。
4. 效能：小動畫用 svg renderer；複雜用 canvas；不在畫面時 pause 省電。
5. 資產：JSON 體積控管（<200KB 佳）；圖片資產內嵌或外部路徑二選一並驗證載入。
6. 無障礙：reduced-motion 時停在第一幀。

## Pitfalls

- JSON 路徑錯播不出、svg renderer 節點爆炸卡頓、離開畫面還在播耗電。
- 動畫只加回饋層、不改邏輯本身；結束回靜止，避免版面漂移。

## Verification

- 動畫正確播放/循環、互動觸發段落正確、離屏暫停；手機實測順暢。
