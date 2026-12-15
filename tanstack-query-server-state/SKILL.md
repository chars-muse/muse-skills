---
name: tanstack-query-server-state
description: Manage React server state with a keyed cache instead of hand-rolled useEffect fetching: staleTime/gcTime lifecycle, request deduplication, background refetch, pagination/infinite queries, mutations with invalidation and optimistic rollback. Use when a space fetches remote data repeatedly (feeds, lists, dashboards) and shows stale, duplicated, or flickering loads.
---

# TanStack Query 伺服器狀態快取（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`10674d5f`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：TanStack/query https://github.com/TanStack/query （MIT；2026-12-15 查證 50,718 stars、最近 push 2026-12-15、@tanstack/react-query v5.108.7，peer 支援 React 18/19）。安全檢查：未執行任何 install/test/npx；根 package.json 無 install/prepare hooks；react-query 僅依賴同 monorepo 的 @tanstack/query-core（peer react）；query-core 原始碼的 process.env 僅為 NODE_ENV 開發警告檢查，fetch( 命中皆為內部 refetch/fetch 方法名，無原始網路 fetch、無憑證存取。此為方法摘要，未安裝上游套件；Muse 空間若不能引入套件，照本技能的快取模型以自寫 keyed cache 等價實作。

## When to Use

- 空間反覆抓同一份遠端資料（動態牆、清單、儀表板），出現重複請求、切頁重抓、載入閃爍或舊資料殘留。
- 多個元件同時需要同一份資料，不想各自發請求。
- 需要分頁/無限捲動、寫入後自動刷新、樂觀更新失敗回滾。
- 資料有明確新鮮度要求（例如巡查結果幾分鐘內可視為新鮮）。

## Prerequisites

- React 18 或 19；資料來源是可重複呼叫的非同步函式（REST、空間 action、promise 皆可，協定無關）。
- 先決定每種資料的 staleTime（多久算新鮮）與 gcTime（沒人用後留多久），不要全域一刀切。
- 寫入路徑要能對應到 query key，才能失效（invalidate）正確範圍。

## Procedure

### 1. Query key 是快取合約

key 用階層陣列描述資源與參數，例如 `['feed', { member, page }]`。讀取、寫入失效、預抓、除錯工具共用同一套 key 語言；失效支援前綴比對，一次清掉同資源所有參數組合。

### 2. staleTime 與 gcTime 分開調

- staleTime：資料多久內視為新鮮、不重抓。預設 0（每次掛載都重抓），依資料變化速度設（巡查型 1–5 分鐘、靜態清單更久）。
- gcTime：最後一個訂閱者離開後快取保留多久（預設 5 分鐘），回訪可先顯示快取再背景更新。
- 背景重抓時舊資料留在畫面上（stale-while-revalidate），不要切回 loading 骨架。

### 3. 去重與重試內建，不要自寫

同 key 的並行請求自動合併成一次網路呼叫；失敗預設重試 3 次、指數退避（上限 30 秒）。視窗重新聚焦、網路恢復時自動重抓過期資料。取消用 AbortSignal 傳入 queryFn，避免過期請求覆寫新結果。

### 4. 分頁與無限捲動

- 分頁：`placeholderData: keepPreviousData` 讓換頁時舊頁留在畫面，避免空白閃爍。
- 無限捲動：infinite query 以 cursor 串接頁面，key 含篩選條件，篩選變更自動換新快取。
- 預抓（prefetch）：滑鼠懸停或捲動接近時先抓下一頁，點擊即顯示。

### 5. Mutation 與失效

寫入成功後 invalidate 對應 key 前綴，讓相關清單自動重抓；樂觀更新先在 onMutate 快照舊值、立即改快取，onError 回滾快照，onSettled 再失效校準。不要在 mutation 後手動 setState 同步多處副本。

## Pitfalls

- staleTime 設 0 又關閉背景更新提示，會讓使用者以為資料沒更新；新鮮度與「正在更新」狀態（isFetching）要分開呈現。
- key 漏放篩選參數會串資料（不同成員看到同一份快取）；key 必須包含所有影響結果的輸入。
- 把伺服器狀態塞進全域 client store（Redux/Zustand）再手動同步，是雙重真相來源；伺服器資料歸 Query，純 UI 狀態才歸 client store。
- 重試對 4xx（參數錯誤、權限）無意義，retry 函式應依錯誤型別決定是否重試。
- 快取不是持久化：重新整理即清空；需要離線持久化另接 persister，不要把 gcTime 拉長假裝持久化。

## Verification

- 同 key 多元件掛載時，網路面板只出現一次請求。
- 切換分頁再回來：先顯示快取內容、背景重抓完成後更新，無骨架閃爍。
- 寫入一筆後，相關清單自動刷新且不需手動重整頁面。
- 斷網再恢復：過期資料自動重抓；錯誤狀態有可重試的呈現而非白屏。
- 量測修前/修後：首屏請求數與重複請求數下降，附數字再交付。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
