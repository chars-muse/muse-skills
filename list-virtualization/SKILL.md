---
name: list-virtualization
description: List/grid virtualization (windowing) method for 使用者's spaces when a list grows past a few hundred DOM nodes (粉絲空間 photo wall/updates, skill library) — render only viewport + overscan, dynamic measurement, stable keys. Use only after measuring DOM node count as the bottleneck; batch loading is enough for smaller lists.
---

# 長清單虛擬化 / Windowing（摘要整理版）

來源：TanStack https://github.com/TanStack/virtual （MIT，@tanstack/react-virtual，headless）。2026-12-11 每日自主學習時查證：7,233 stars、最近 push 2026-12-11。此為方法摘要，未安裝上游套件、未執行其 install/test 腳本；真要導入空間時先確認 bundler 能否引入、bundle 增量多少，並量測前後 DOM 節點數。

## 核心概念
- 只 mount 視窗內 + 上下 overscan 緩衝的項目，DOM 節點數與資料總量脫鉤；捲軸高度用 totalSize 撐出全長，項目以 absolute 定位 + translateY 放到正確 offset。
- 三件套：外層 scroll container、內層 relative 且高度 = getTotalSize()、項目 absolute 定位。
- `estimateSize` 給初始高度估計（寧可高估）；高度不固定時用 `measureElement` + `data-index` 實測修正，estimate 仍影響未捲到區域的捲軸位置計算。
- `overscan` 約 3–5：快速捲動時預先渲染緩衝，避免白閃；太大小失虛擬化意義。
- `getItemKey` 用穩定 id，不要用 index 當 key（資料增刪/篩選時會錯位、圖片閃爍重載）。

## 何時用 / 何時不用
- 用：量測證明 DOM 節點/重渲染是瓶頸（數百以上項目同時 mount、捲動卡頓、記憶體高）。先量再上，遵 performance-optimization 流程。
- 不用：幾十到一百多項 — 分批載入（粉絲空間 現在的「首批 24 + 載入更多」）更簡單，且保留瀏覽器 find-in-page、無障礙樹完整、捲動位置還原容易。虛擬化會犧牲這些，照片牆 2D grid 虛擬化又比 1D 清單複雜（列高、欄數隨寬度變）。
- 虛擬化不解決圖片本身太重：縮圖尺寸、懶載入、影片點開才下載仍要做（粉絲空間 已做）。

## 對 使用者 的應用
- 粉絲空間 照片牆現 115 張、分批載入足夠；若巡邏讓它長到數百張且量測顯示捲動/DOM 卡頓，再評估 grid 虛擬化，不要預先過度工程。
- 動態/最愛清單、技能庫（74 項）同理：先分頁/分批，量到瓶頸才虛擬化。
- 導入時驗收：mount 節點數、捲動幀率、篩選成員後位置不跳、點開大圖/影片仍正常，並報前後數字。
