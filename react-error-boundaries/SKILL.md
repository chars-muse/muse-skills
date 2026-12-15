---
name: react-error-boundaries
description: Contain React rendering failures so one broken card or tab never white-screens the whole space: place error boundaries at tab/card granularity, show a retryable fallback, reset on context change, and log errors without sensitive data. Use when building or hardening 粉絲空間 and other React/TypeScript spaces.
---

# React Error Boundaries（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`7fb7eee5`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：bvaughn/react-error-boundary https://github.com/bvaughn/react-error-boundary （MIT，React 官方團隊成員 Brian Vaughn 維護的可重用 error boundary 元件；2026-12-14 查證 7,993 stars、最近 commit 2026-12-07、v6.1.7，peer 支援 React 18/19）。安全檢查：未執行任何 install/test；package.json 無 runtime dependencies（僅 peer react）、無 install hooks（scripts 僅 dev/build/test）；原始碼搜尋 fetch( 為 0 筆、process.env 僅出現在文件建置設定（vite.config 與文件腳本），函式庫本體不存取憑證、不發網路請求。此為方法摘要，未安裝上游套件；Muse 空間若不能引入套件，照本技能以 class component 自行實作等價邊界（React 官方機制）。

## When to Use

- 新建或改版 React 空間時，替每個分頁/區塊規劃失敗隔離，不要只在根節點放一個邊界。
- 出現「整頁白屏」「某張卡壞了整頁不能用」「篩選切換後畫面卡死」時。
- 引入新資料來源或新卡片型別前，先想好它壞掉時使用者看到什麼。

## Prerequisites

- 先知道邊界抓不到什麼（見 Pitfalls）：事件處理與非同步錯誤要另外用 showBoundary 轉交，不要以為包了邊界就全包。
- Fallback UI 本身不能依賴可能壞掉的資料（用靜態文案 + 重試按鈕），且不能再 throw。
- 錯誤記錄去處先定好（接 observability-and-instrumentation）：記錯誤類別、邊界位置、時間；不記 token、個資、完整 payload。

## Procedure

1. **分層放置邊界**：根邊界只作最後防線（整頁 fallback）；主要隔離放在分頁層（每個 tab 一個邊界，某 tab 壞掉其他 tab 照常）與卡片層（單張卡壞掉只顯示該卡的錯誤佔位）。粒度原則：邊界包住「壞掉時可以獨立降級」的最小區塊。
2. **Fallback 要可行動**：fallbackRender 給「這區載入失敗 + 重試按鈕」（role="alert"），重試呼叫 resetErrorBoundary 重新渲染子樹；文案用使用者語言，不要把 stack trace 顯示給使用者。
3. **Reset 時機**：resetKeys 綁定上下文（例：成員篩選 id、分頁 key、資料版本）；上下文改變時自動重置邊界，避免「切了篩選還停在舊錯誤」。onReset 同步清掉可能肇因的暫存狀態（例：壞掉的篩選值、半完成的本地狀態）。
4. **onError 記錄**：在 onError 記錄錯誤訊息摘要、component stack 的邊界路徑、時間與資料版本，送進既有 log/counter；同一錯誤短時間重複觸發要去重計數，不要洗版。記錄內容不含敏感資料。
5. **非同步與事件錯誤轉交**：fetch 失敗、事件 handler throw 不會被邊界自動抓到——用 useErrorBoundary 的 showBoundary(error) 把錯誤交給最近邊界，或在該處就地處理（顯示 inline 錯誤 + 重試）。資料抓取層的失敗優先就地降級（舊資料 + 提示），不要動不動整區 fallback。
6. **壞資料先擋在邊界外**：渲染前以 schema 驗證外部資料（見 idempotent-data-ingestion 的邊界驗證），不合格的單筆跳過並計數；邊界是最後防線，不是資料清洗工具。
7. **開發期驗證**：暫時在子元件 throw 測試錯誤，逐層確認：卡片邊界只影響該卡、分頁邊界只影響該 tab、重試能恢復、resetKeys 改變能自動恢復；驗完移除測試 throw。

## Pitfalls

- 邊界抓不到：SSR 錯誤、事件 handler 錯誤、setTimeout/Promise 等非同步錯誤、邊界自身錯誤——這些要靠 showBoundary 轉交或就地 try/catch，不要宣稱「包了邊界就不會白屏」。
- 只放根邊界等於沒隔離：一張卡的壞資料就能讓整頁只剩錯誤畫面。
- Fallback 裡再讀同一份壞資料或呼叫同一個壞掉的 hook，會讓 fallback 自己 throw 變成真白屏。
- reset 後若肇因狀態沒清（onReset 沒做事），重試會立刻再 throw 看起來像按鈕壞掉。
- 把錯誤詳情（stack、payload、URL 參數）顯示給使用者或寫進公開 log：只顯示友善文案，詳情進內部記錄且去敏。
- 邊界不能取代效能與資料正確性工作：無限重渲染、壞資料入庫仍要走 performance-optimization 與 idempotent-data-ingestion 的流程根治。

## Verification

- 逐層 throw 測試：卡片層、tab 層各觸發一次，確認影響範圍只到該層、其他區塊可正常操作。
- 重試驗證：修好肇因（或切換 resetKeys）後按重試，畫面恢復且不需重新整理整頁。
- 記錄驗證：onError 有寫入一筆含邊界位置與時間的記錄，且內容無 token/個資/stack 全文外洩到使用者畫面。
- 手機實看：fallback 在窄寬不溢出、重試按鈕可點（觸控區 ≥44px）、錯誤佔位不把版面撐壞。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
