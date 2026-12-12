---
name: performance-optimization
description: Evidence-led performance work for 使用者's spaces/apps when something is slow, spinning, or regressed (e.g. 粉絲空間 photo/video loading): measure baseline, find the actual bottleneck, fix only that, re-measure, guard against regression. Not for speculative optimization without a reported/measured problem.
---

# Performance Optimization（摘要整理版）

來源：Addy Osmani https://github.com/addyosmani/agent-skills （MIT，skills/performance-optimization/SKILL.md，另有 references/），2026-12-11 使用者 截圖要求學習。驗證時 repo 約 124,126 stars，最近 push 2026-12-03。純 Markdown 指示（內含 bundlesize/Lighthouse CI 範例指令，未執行），無安裝腳本、無憑證存取，安全檢查通過。此為摘要版，實際使用時先讀上游 SKILL.md 全文。

## 核心流程（不可跳步）
1. **Measure 先量測**：改之前先拿基準數字（載入時間、請求數/大小、LCP/INP/CLS、後端回應時間、資料筆數）。沒數字不准宣稱變快。
2. **Identify 找真瓶頸**：依症狀對照可能原因（首載慢=大 bundle/大圖/瀑布請求；卡頓=重渲染/主執行緒；端點慢=N+1/缺分頁/缺索引），用證據確認，不要猜。
3. **Fix 只修瓶頸**：一次修一個。常見修法：圖片給尺寸+現代格式+懶載入、清單分頁/虛擬化、消除 N+1、快取 key 含全部輸入、code splitting、避免不必要重渲染。
4. **Verify 同條件重測**：改善超過噪音且功能沒壞才保留，否則 revert；成功和失敗的嘗試都記錄，避免重試死路。
5. **Guard 防退化**：設預算（例：JS gzip <200KB、LCP ≤2.5s、INP ≤200ms、CLS ≤0.1 為參考值，依裝置/網路調整）並在交付前檢查。

## 對 使用者 / 粉絲空間 的應用
- 照片牆轉圈事件的教訓正是此流程：瓶頸是 3D 牆一次載 30 張全尺寸圖+平面牆一次排 95 張+伺服器逐張檢查檔案，而非程式語言本身。
- 之後 粉絲空間 或其他空間變慢：先量（首屏幾張圖、幾 MB、幾個請求、getFeed 大小/時間），再修（分批載入、縮圖、影片點開才下載、不預載），修完報前後數字。
- 照片/影片越多越要守預算：首屏媒體數量與大小設上限，新增功能不得突破。
