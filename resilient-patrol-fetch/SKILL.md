---
name: resilient-patrol-fetch
description: Resilient fetching for patrol/sync automation (追蹤團體 updates, Stories, X/TikTok fan patrols): retry only transient faults with exponential backoff and jitter, honor 429/Retry-After, open a circuit breaker on persistent blocks, cap concurrency, and fall back to stale data or an alternate source. Use when a source times out, rate-limits, or returns 403/429/5xx.
---

# Resilient Patrol Fetch（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`4a2d5b44`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：connor4312/cockatiel https://github.com/connor4312/cockatiel （MIT，TypeScript 韌性策略函式庫，.NET Polly 的 JS 對應；2026-12-14 查證 1,844 stars、最近 commit 2026-12-07、v4.0.0）。安全檢查：未執行任何 install/test；package.json 無 runtime dependencies、無 preinstall/postinstall 腳本（僅 compile/test/fmt）；原始碼搜尋 process.env 與 fetch( 皆 0 筆，不存取憑證、不自行發網路請求。此為方法摘要，未安裝上游套件；v4 要求 Node >=22，導入前先確認海巡腳本的 Node 版本，不合就照本技能的方法自行實作等價策略（策略本身與函式庫無關）。

## When to Use

- 新增或修改任何「定期抓外部來源」的海巡/同步任務時，先替每個來源定好失敗策略，不要裸 fetch。
- 來源出現 timeout、429、403、5xx、連線重置，或「跑了很久沒結果」時。
- 同一來源連續多輪失敗，需要決定「繼續試、降頻試、還是先停」時（例：X 搜尋連續 403）。

## Prerequisites

- 先分清錯誤種類：暫時性（timeout、連線重置、5xx、429）才重試；永久性（404、401/403 權限、schema 不符）重試只會浪費配額並加重封鎖，交給 observability-and-instrumentation 記錄與警示。
- 寫入端必須先冪等（見 idempotent-data-ingestion）：重試抓取安全的前提是重跑不會產生重複資料。
- 每個來源有自己的策略參數（不同來源的限流與容忍度不同），不要全域共用一組數字。

## Procedure

1. **Timeout 先行**：每次抓取設逾時（依來源正常回應時間訂，例如平常 2 秒的來源設 10 秒）；沒有 timeout 的重試會把整輪海巡拖死。逾時視為暫時性錯誤。
2. **只重試暫時性錯誤**：用錯誤分類決定（handleWhen 式述詞）：timeout/連線錯誤/5xx/429 可重試；4xx（429 除外）、解析失敗、schema 驗證失敗不重試，直接計入失敗並隔離該筆。
3. **指數退避 + jitter**：重試間隔指數成長（例：1s → 2s → 4s，上限 30s）並加隨機抖動，避免多個任務同時重試撞在一起（thundering herd）。上限次數訂死（例：3 次），用完就放棄本輪、等下一輪，不要無限重試。
4. **尊重 429 與 Retry-After**：來源回 429 或 Retry-After 標頭時，等待時間以來源要求為準（取 max（退避計算值， Retry-After)）；把「被限流」記成獨立計數，不要混進一般失敗。
5. **Circuit breaker 擋持續性封鎖**：連續失敗達門檻（例：連續 5 次）就開路一段時間（例：10 分鐘起，持續失敗就拉長到 1 小時等級），開路期間直接跳過該來源（記 skipped-circuit-open，不算失敗）；時間到後放行一次探測（half-open），成功才關路恢復。403 連續出現通常是 IP/帳號層級封鎖，屬於開路情境——降頻探測（例如每 6 輪試一次），不要每輪硬撞。
6. **Bulkhead 限併發**：每個來源同時進行的請求數設上限（例：2–4），一個來源卡住不能拖垮其他來源的配額與時間；多來源海巡逐來源隔離。
7. **Fallback 要有順序**：主來源失敗時的備援順序先寫死（例：connector → Camoufox 公開頁 → 搜尋索引），並記錄這輪實際用了哪條路；備援也失敗就用上一輪的舊資料撐著顯示（stale-while-error），不要讓畫面變空。
8. **策略組合順序**：wrap 的順序有意義——建議 timeout（最內，單次嘗試）→ retry（重試含退避）→ circuit breaker（最外，統計最終結果）。Breaker 要看的是「一輪努力後的結果」，不是每次嘗試。
9. **每輪計數**：記錄 attempts / retries / timeouts / rate-limited / circuit-open-skips / fallback-used / final-failures，接到 observability 的每輪報告；連續 final-failures 才警示，單次重試成功保持安靜。

## Pitfalls

- 對 403 無腦重試會加重封鎖：403 先分類（權限/地區/IP 封鎖），持續性封鎖走 circuit breaker 降頻探測，不要用 retry 硬打。
- 重試寫入型操作（POST、送出申請）前先確認冪等或帶 idempotency key，否則重試會造成重複送出。
- 退避不加 jitter 會讓多個排程在同一秒一起重試；jitter 是必需品不是裝飾。
- Breaker 門檻用「連續次數」對低頻海巡（每小時一輪）反應太慢：低頻任務改用「連續輪次」計數並拉長開路時間。
- Fallback 到舊資料時要標記資料時間（stale since），不要讓舊資料看起來像剛抓的。
- 不要把來源的錯誤訊息原文（含可能夾帶的 token/URL 參數）寫進 log 或報告；只記錯誤類別與狀態碼。

## Verification

- 故意讓測試來源回 500 兩次後成功：斷言總嘗試 3 次、間隔遞增且帶 jitter、最終資料正確入庫且無重複。
- 測試來源回 429 + Retry-After: 5：斷言實際等待 ≥5 秒且計數 rate-limited +1。
- 連續失敗達門檻後：斷言下一輪該來源被跳過（circuit-open）、其他來源照常、探測成功後恢復。
- 每輪報告能對帳：fetched 嘗試數 = 成功 + final-failures + circuit-open-skips，數字對不起來就是有靜默遺失。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
