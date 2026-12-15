---
name: list-virtualization
description: Paginated/lazy loading and list/grid virtualization (windowing) for the user's spaces — any list, album, or wall over ~60 items must paginate (never load all at once); virtualize only after measuring DOM node count as the bottleneck. Covers backend limit/offset or cursor queries, IntersectionObserver paging, lazy images, and before/after measurement.
---

# 長清單虛擬化 / Windowing（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`78e17885`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：TanStack https://github.com/TanStack/virtual （MIT，@tanstack/react-virtual，headless）。2026-12-11 每日自主學習時查證：7,233 stars、最近 push 2026-12-11。此為方法摘要，未安裝上游套件、未執行其 install/test 腳本；真要導入空間時先確認 bundler 能否引入、bundle 增量多少，並量測前後 DOM 節點數。

## 核心概念
- 只 mount 視窗內 + 上下 overscan 緩衝的項目，DOM 節點數與資料總量脫鉤；捲軸高度用 totalSize 撐出全長，項目以 absolute 定位 + translateY 放到正確 offset。
- 三件套：外層 scroll container、內層 relative 且高度 = getTotalSize()、項目 absolute 定位。
- `estimateSize` 給初始高度估計（寧可高估）；高度不固定時用 `measureElement` + `data-index` 實測修正，estimate 仍影響未捲到區域的捲軸位置計算。
- `overscan` 約 3–5：快速捲動時預先渲染緩衝，避免白閃；太大小失虛擬化意義。
- `getItemKey` 用穩定 id，不要用 index 當 key（資料增刪/篩選時會錯位、圖片閃爍重載）。

## 清單分頁硬規則（2026-12-15，相簿一次全載卡骨架屏後新增）

- **門檻**：清單/相簿/牆面超過約 60 項，一律分頁或虛擬捲動，禁止一次全載。60 項以下可一次載入，但圖片仍要 lazy。
- **後端分頁**：查詢支援 limit/offset 或 cursor（cursor 適合持續新增的動態流，offset 適合相簿這種穩定排序）；篩選（成員/類型）與搜尋在後端帶參數查詢，前端不得撈全部再過濾。總數與各分類計數用聚合查詢（COUNT/GROUP BY），不撈全部列來數。
- **前端載入**：首屏只載第一頁（約 40–60 項）；捲動以 IntersectionObserver 監看尾端哨兵觸發下一頁（哨兵要有 rootMargin 提前量，避免捲到底才開始等）；載入中顯示骨架/載入指示，載完顯示結束狀態；篩選切換時重置分頁（offset 歸零、清單清空重載第一頁）。
- **媒體**：圖片 loading="lazy"＋decoding="async"，首屏可見範圍外的不預載；縮圖用縮圖檔，不要拿原圖當縮圖。影片維持目錄索引（分類→清單）、點開才載播放器與串流，不預載。
- **清單 API 回應大小預算**：單頁回應應遠小於 100KB 量級；每筆只回清單需要的欄位（id/標題/縮圖/尺寸/分類），詳情欄位點開再查。
- **驗證**：交付時量首屏請求數、首屏傳輸量、清單 API 回應大小、首屏可見時間，附修前/修後數字（遵 performance-optimization：先量、只修瓶頸、同條件重測）。只宣稱「已分頁」不算通過，要有量測證據；巡檢硬門檻見 impeccable「清單分頁硬門檻」。
- **反例**：相簿清單 API 一次回傳近 5,000 筆、約 3MB JSON，前端渲染上千節點，4G 下開啟卡在骨架屏、標題顯示「0 張・載入中」。資料量只會長大（巡邏持續入庫），一次全載遲早爆，建清單時就分頁，不要等卡了再改。

## 何時虛擬化 / 何時分頁就夠
- 虛擬化：量測證明 DOM 節點/重渲染是瓶頸（數百以上項目同時 mount、捲動卡頓、記憶體高）。先量再上，遵 performance-optimization 流程。
- 分頁就夠：60 到數百項 — 分頁/分批載入更簡單，且保留瀏覽器 find-in-page、無障礙樹完整、捲動位置還原容易。虛擬化會犧牲這些，照片牆 2D grid 虛擬化又比 1D 清單複雜（列高、欄數隨寬度變）。
- 虛擬化不解決圖片本身太重：縮圖尺寸、懶載入、影片點開才下載仍要做。

## 應用
- 相簿（照片近 5,000 張）：後端分頁＋捲動載入，篩選/搜尋後端做；影片維持目錄索引點開才載。
- TWICELAND 照片牆、動態/最愛清單、技能庫清單同理：超過約 60 項就分頁/分批，量到 DOM 瓶頸才虛擬化，不要預先過度工程。
- 導入時驗收：首屏請求數、首屏傳輸量、清單 API 回應大小、首屏可見時間、mount 節點數、捲動幀率、篩選成員後位置不跳、點開大圖/影片仍正常，並報前後數字。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
