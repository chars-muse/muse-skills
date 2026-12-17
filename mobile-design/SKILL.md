---
name: mobile-design
description: "Use when 設計或改版手機 app 與行動網頁的畫面流程、審查 critique 既有行動介面、補齊狀態與邊界情況，或跨平台適配 iPhone/Android/平板：資深行動產品設計師工作流。"
---

# Mobile Design（資深行動產品設計師工作流）

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`295b95ed`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：github.com/RubenGlez/mobile-design（13 stars，2026-12-12 查證；星數低但內容完整，學方法不跑安裝指令）。

## When to Use

- 設計或改版手機 app / 行動網頁的畫面與流程時。
- 要審查（critique）既有行動介面、打磨細節、補齊狀態與邊界情況時。
- 把設計跨平台適配（iPhone→Android、手機→平板）時。

## Procedure

- 六種模式各有 playbook：Shape（定形需求）、Design（設計）、Critique（審查）、Refine（polish/bolder/quieter/distill）、Harden（補狀態與邊界）、Adapt（跨平台適配）。先選模式再動手。
- Craft floor 三層：Floor（不可妥協：無障礙、平台完整性、狀態安全、誠實）、Reflexes（生成式 UI 的常見破綻，每個配一個更好的起點）、Finish（工藝檢查）。
- Specificity over templates：先寫 design read（這個產品是什麼感覺）、material inventory、signature object、mirror test，避免設計變成可互換的模板。
- 熟悉感放在對的地方：導航與控制用平台慣例；個性放在色彩、字體、影像、語氣、動態與一個 signature 元素。
- 結構化審查：第一印象、specificity 判定、五個有序鏡頭、trunk test、Nielsen 評分、認知負荷、personas、goodwill meter、P0–P3 嚴重度、穩定 rule ID、結論。
- 狀態與邊界：四種資料狀態、最壞內容、載入時機、樂觀更新、離線、高風險能力的 preflight。
- Motion as design：頻率門檻、可中斷性、用 damping/response 描述彈簧、手勢階段、觸覺規則、動態規格寫法。
- 輸出平台中立的設計決策（結構、規格、tokens、文案、動態、審查），適用任何實作技術。

## Pitfalls

- 星數低（13），當方法參考，不要當權威規範；與平台官方 HIG/Material 衝突時以官方為準。
- 不要跑 npx skills add 安裝；直接讀方法套用。

## Verification

- 審查輸出含嚴重度分級與具體修正方向，不是泛泛的「不好看」。
- 設計交付含空/載入/錯誤狀態，不只 happy path。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
