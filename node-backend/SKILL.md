---
name: node-backend
description: Node.js 後端最佳實務（Matteo Collina node 技能摘要版）。寫/修 粉絲空間 後端更新、海巡、翻譯、影片下載等 Node/TypeScript 背景腳本時用：串流 backpressure、並行去重、錯誤處理、優雅關閉、快取、profiling。Fastify/OAuth/nodejs-core 等同庫技能未學，需要時再取。
---

# Node Backend（摘要整理版）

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
