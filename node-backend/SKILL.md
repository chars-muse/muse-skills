---
name: node-backend
description: Node.js 後端最佳實務（Matteo Collina node 技能摘要版）。寫/修 粉絲空間 後端更新、海巡、翻譯、影片下載等 Node/TypeScript 背景腳本時用：串流 backpressure、並行去重、錯誤處理、優雅關閉、快取、profiling。Fastify/OAuth/nodejs-core 等同庫技能未學，需要時再取。
---

# Node Backend（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`b9cab466`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：Matteo Collina（Node.js 核心貢獻者、Fastify 作者）https://github.com/mcollina/skills （MIT，skills/node/SKILL.md + rules/），2026-12-11 使用者 截圖要求學習。驗證時 repo 約 1,986 stars，最近 push 2026-12-09。純 Markdown 規則（範例含 npx flame/autocannon 指令，未執行；logging/environment 規則含遮蔽憑證範例，無真實憑證），安全檢查通過。整庫只挑 node；typescript-magician 與 typescript-rules 重疊未學，fastify/oauth/nodejs-core 與 Muse 空間平台不對題未學。此為摘要版，實際使用時先讀上游 SKILL.md 與對應 rule 全文。

## 重點
- **Type stripping**：Node 22.6+ 直接跑 .ts（import type、const 物件代 enum、.ts 副檔名 import、erasableSyntaxOnly），免 ts-node/tsx 建置步驟。
- **串流與 backpressure**：大檔/大量資料用 `await pipeline(...)`（node:stream/promises）＋ async generator transform，不要整包載入記憶體；下載影片/照片要限流循序或小批並行。
- **並行去重與快取**：重複查詢合併（dedupe concurrent calls）、有界 LRU 快取、已處理項目重用結果不重做。
- **錯誤處理**：區分 operational vs programmer error、async 邊界 handler、錯誤帶 context 往上拋；背景任務失敗要留下可讀狀態，不要靜默死掉。
- **優雅關閉/卡住診斷**：SIGTERM/SIGINT 停收新工作→排空 in-flight→關連線；process 不退出用 why-is-node-running 找 open handles。
- **Profiling**：先重現、--cpu-prof 找熱函數、查 backpressure 與不必要序列化、benchmark 驗證改善（與 performance-optimization 量測流程一致）。
- **Logging**：結構化 log、遮蔽 password/token/authorization，永不 log 憑證。

## 對 使用者 / 粉絲空間 的應用
- 海巡/更新背景任務：小批循序、去重、已翻譯/已下載不重做、失敗留狀態——正是 2026-12-11 影片回補拖垮頁面的解法方向。
- 之後後端腳本變慢或卡住：先 profile/量測，再改並行度與批次大小，不猜。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
