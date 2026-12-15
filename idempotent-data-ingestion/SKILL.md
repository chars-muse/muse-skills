---
name: idempotent-data-ingestion
description: Make patrol/ingestion jobs safe to re-run without duplicates or silent loss: validate external payloads against a schema at the boundary, derive stable dedupe keys, upsert instead of insert, quarantine bad records, and reconcile per-run counts. Use for TWICE updates/Stories patrols, sync jobs, and any recurring fetch-and-store automation.
---

# Idempotent Data Ingestion（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`4d6fd634`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：colinhacks/zod https://github.com/colinhacks/zod （MIT，TypeScript-first schema validation；2026-12-13 查證 44,604 stars、最近 commit 2026-12-12）。安全檢查：純 TypeScript 驗證函式庫、無憑證存取；未執行任何 install/test。本技能是「以 Zod 做邊界驗證」為核心的海巡寫入方法摘要，未安裝上游套件；導入時確認空間/腳本的 TypeScript 環境可引入，或用等價的 schema 驗證實作同樣流程。

## When to Use

- 新增或修改任何「定期抓外部資料 → 寫入空間/檔案」的海巡、同步、排程任務時。
- 出現重複貼文、漏抓、同一筆被通知兩次、或「跑了但不知道寫進去沒」時。
- 外部來源格式會變（API 欄位增減、貼文缺圖、時間格式不一）而任務不能因此整批掛掉時。

## Prerequisites

- 每個來源先定義一份邊界 schema（必填欄位、型別、允許的 enum），與 observability-and-instrumentation 的每輪計數一起設計。
- 儲存層支援以 dedupe key 查詢/更新（upsert），或至少能先查 key 再決定 insert/update。
- 有一個 quarantine（隔離）去處：不合格的記錄連同失敗原因存下來待查，不靜默丟棄。

## Procedure

1. **邊界驗證（schema-first）**：外部 payload 一進來先 `safeParse`（不要 throw 整批）。通過的轉成內部型別；不通過的進 quarantine 並記錄哪個欄位、什麼原因。未知欄位預設忽略但計數，欄位漂移要看得見。
2. **正規化**：trim 文字、URL 正規化（去追蹤參數、統一 scheme/host 大小寫）、時間統一轉 UTC 並保留來源原始字串、媒體型別歸一（photo/video/text）。去重與比對只用正規化後的值。
3. **穩定 dedupe key**：優先 `來源 + 外部 id`（貼文 id、story id、公告 id）；沒有外部 id 時用正規化關鍵欄位（作者+時間+標題/內文前段+媒體 URL）的內容雜湊。不要只用標題去重（同標題不同貼文會誤殺）。
4. **Upsert 而非 insert**：key 已存在 → 更新可變欄位（翻譯、媒體補齊、狀態）並標記 updated；不存在 → insert。同樣的輸入跑兩次，第二次新增應為 0——這是冪等的定義，寫進驗收。
5. **Watermark 只在成功後推進**：整批寫入確認完成才更新「最後成功時間/最後處理 id」；中途失敗不推進，下一輪從舊 watermark 重抓，靠 dedupe key 吸收重複。
6. **每輪計數對帳**：記錄 fetched / valid / added / updated / skipped-duplicate / quarantined / failed，且 fetched = 其餘各項之和；對不起來就是有靜默遺失，立即警示（接 observability 的 counters/alerts）。
7. **回填走同一條路**：補抓歷史資料用同一管線 + 明確日期範圍守衛，不寫一次性特例腳本繞過去重。

## Pitfalls

- 不要用「抓到 0 筆」當成功：來源出錯回空陣列與真的沒新資料要分開記錄（來源狀態欄位）。
- 不要在寫入 commit 前推進 watermark；也不要無上限重試同一筆失敗記錄（重試上限 + quarantine）。
- 時間戳不可全信：來源時間可能延遲或缺失，去重不要單靠時間窗。
- Schema 太嚴會把「缺一張圖」的正常貼文整筆丟掉：必填只放身份欄位，媒體/翻譯等可後補的欄位設 optional 並標記待補。
- 翻譯/下載等後處理與主寫入分開：主記錄先冪等入庫，後處理失敗只影響該欄位狀態，不回滾整筆。

## Verification

- 同一批資料連跑兩次：第二次 added=0、總筆數不變。
- 故意餵一筆欄位損壞的記錄：進 quarantine 且整批完成、計數對帳成立。
- 每輪報告附六個計數與 watermark；抽查一筆新記錄能在目標儲存（空間/data.json）以 id 查到（接 verify_production_delivery）。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
