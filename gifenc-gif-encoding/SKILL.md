---
name: gifenc-gif-encoding
description: gifenc GIF 編碼。當使用者要做「瀏覽器端把 canvas 幀編成 GIF：表情動圖、頭像小動畫、遊戲錄影轉 GIF」或提到 gifenc（mattdesl/gifenc）、流暢動畫、UI 動效時使用。
---

# gifenc GIF 編碼

版本指紋：`858fcd71`

來源：https://github.com/mattdesl/gifenc（MIT）。用途：瀏覽器端把 canvas 幀編成 GIF：表情動圖、頭像小動畫、遊戲錄影轉 GIF。

## When to Use

- 瀏覽器端把 canvas 幀編成 GIF：表情動圖、頭像小動畫、遊戲錄影轉 GIF。
- 需要流暢、可控、可驗證的前端動畫時。

## Prerequisites

- 專案可安裝 npm 套件（安裝前先問使用者：名稱/版本/用途，同意才裝）。
- 目標瀏覽器支援 transform/opacity 動畫與 requestAnimationFrame。

## Procedure

1. 安裝：`gifenc`（純 JS、無 wasm 依賴）；先問同意。
2. 流程：`GIFEncoder()` → 每幀 `quantize(rgba, 256)` 取色板 → `applyPalette` → `gif.writeFrame(index, w, h, { palette, delay })` → `gif.finish()` → `gif.bytes()` 取得 Uint8Array。
3. 幀來源：canvas 逐幀 drawImage＋getImageData；延遲 delay 單位 ms（GIF 最小約 20ms）。
4. 檔案大小：色數降到 128/64、尺寸縮小、幀率 12–15fps 通常夠；透明用 transparent 選項。
5. 匯出：Blob 下載或上傳；長動畫分批處理避免卡主執行緒（可放 worker）。

## Pitfalls

- 每幀重算色板慢、delay 太小被瀏覽器夾到 100ms、RGBA 順序弄錯顏色跑掉。
- 動畫只加回饋層、不改邏輯本身；結束回靜止，避免版面漂移。

## Verification

- 產出 GIF 可播放、幀率正確、檔案大小合理；與原動畫逐幀對照無缺幀。
