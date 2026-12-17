---
name: konva-canvas-2d
description: Konva 2D Canvas。當使用者要做「互動 2D 畫布：像素編輯器、棋盤標記、地圖標註、拖曳排版工具」或提到 Konva（konvajs/konva）、流暢動畫、UI 動效時使用。
---

# Konva 2D Canvas

版本指紋：`8ea78716`

來源：https://github.com/konvajs/konva（MIT）。用途：互動 2D 畫布：像素編輯器、棋盤標記、地圖標註、拖曳排版工具。

## When to Use

- 互動 2D 畫布：像素編輯器、棋盤標記、地圖標註、拖曳排版工具。
- 需要流暢、可控、可驗證的前端動畫時。

## Prerequisites

- 專案可安裝 npm 套件（安裝前先問使用者：名稱/版本/用途，同意才裝）。
- 目標瀏覽器支援 transform/opacity 動畫與 requestAnimationFrame。

## Procedure

1. 安裝：`konva`（React 用 `react-konva`）；先問同意。
2. 結構：Stage → Layer → Shape（Rect/Circle/Image/Text/Line）；事件綁在 shape 上（click/drag）。
3. 拖曳：`draggable: true`＋dragBoundFunc 限範圍；Transformer 做縮放旋轉。
4. 效能：靜態層與動態層分 Layer；大量節點用 `listening(false)`、快取 `cache()`；只重繪需要的 Layer（batchDraw）。
5. 匯出：`stage.toDataURL()` 出圖；像素編輯器用 ImageData 或小 Rect 陣列＋快取。
6. 觸控：pinch 縮放需自己處理雙指距離；tap 目標 ≥44px。

## Pitfalls

- 所有 shape 擠同一 Layer 全重繪、拖曳時沒 batchDraw 卡頓、像素陣列逐格 Rect 過多沒快取。
- 動畫只加回饋層、不改邏輯本身；結束回靜止，避免版面漂移。

## Verification

- 拖曳/縮放流暢、匯出圖正確、手機觸控可用；大量節點時 FPS 可接受。
