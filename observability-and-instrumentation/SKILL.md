---
name: observability-and-instrumentation
description: Make 使用者's automated patrols and production spaces diagnosable — structured logs, counters, and alerts for TWICE updates/Stories/sync jobs and 粉絲空間 data flow, so silent failures (missed stories, stale sync, empty patrol) are visible with evidence instead of discovered by 使用者. Use when adding/changing any scheduled job or when "it ran but nothing happened" is unexplained.
---

# Observability and Instrumentation（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`35c29c24`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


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

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
