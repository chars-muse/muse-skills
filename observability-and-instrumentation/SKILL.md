---
name: observability-and-instrumentation
description: Make 使用者's automated patrols and production spaces diagnosable — structured logs, counters, and alerts for TWICE updates/Stories/sync jobs and 粉絲空間 data flow, so silent failures (missed stories, stale sync, empty patrol) are visible with evidence instead of discovered by 使用者. Use when adding/changing any scheduled job or when "it ran but nothing happened" is unexplained.
---

# Observability and Instrumentation（摘要整理版）

來源：Addy Osmani https://github.com/addyosmani/agent-skills （MIT，skills/observability-and-instrumentation/SKILL.md），2026-12-12 每日自主學習查證：repo 124,231 stars、最近 push 2026-12-03。安全檢查：純 Markdown 方法，無安裝腳本、無憑證存取。此為摘要版，實際使用時先讀上游全文。

## 核心方法
- **上線的功能要有證據它在工作**：每個自動化跑完留下結構化紀錄——開始/結束時間、輸入量、輸出量（新增/跳過/失敗各幾筆）、錯誤原因、耗時。沒有紀錄的「成功」等於沒發生。
- **三件套分工**：logs 回答「發生什麼事」（單次事件）、metrics/counters 回答「趨勢正不正常」（每輪抓到幾筆、失敗率）、alerts 只在需要人介入時響（連續失敗、產出歸零、資料過舊），不要每輪都吵。
- **為失敗模式埋點，不是為快樂路徑**：外部 API 延遲/空回應、去重誤殺、翻譯迴圈不終止、同步寫入失敗——每種已知失敗都要有一個可查的訊號和最後成功時間（watermark）。
- **先能回答問題再加工具**：埋點前先寫下「出事時我要問哪三個問題」，只加能回答它們的欄位；避免 log 洪水與存敏感資料（不記 token/密碼/私人內容）。

## 對 使用者 的應用
- TWICE 海巡曾出現：Stories API 延遲未抓到、巡邏多輪零產出、翻譯 spinner 不停——都是「跑了但看不見為什麼」。每輪巡邏應記錄：查了哪些來源、各回幾筆、去重後新增幾筆、失敗原因、最後成功時間。
- 粉絲空間 ZONE 同步：記錄 data.json 筆數（photos/updates/stories）與寫入結果，筆數異常下降立即警示，不要等 使用者 發現照片變少。
- 報告 使用者 時附數字證據；連續異常才主動警示，正常輪次保持安靜（符合既有 silent-on-success 約定）。
