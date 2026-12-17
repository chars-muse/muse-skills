---
name: mobile-design-system
description: "Use when 做手機優先的 web app、空間或 H5 介面（尤其底部固定欄、輸入框、底部抽屜），或審查安全區、鍵盤、觸控熱區等行動硬傷：行動端硬門檻規範，iOS HIG 與 Material 3 工程規則。"
---

# Mobile Design System（行動端硬門檻規範）

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`920a5230`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：github.com/Ludi-Herry/mobile-design-system-skill（69 stars，MIT，2026-12-12 查證）。把 iOS HIG、Material 3 與行動工程踩坑法則轉成 AI 可執行的硬規則。

## When to Use

- 做手機優先的 web app / 空間 / H5 介面時，特別是底部固定欄、輸入框、底部抽屜。
- 審查行動介面有沒有踩到安全區、鍵盤、觸控熱區等硬傷時。

## Procedure（硬門檻）

- 安全區：env(safe-area-inset-*) 全面避讓；底部固定按鈕不得被 Home Indicator 遮擋；頂部狀態欄 44–62pt、底部 34pt。
- 觸控熱區：iOS ≥44×44pt、Android ≥48×48dp；小圖示用容器或 ::after 擴大觸控面；核心操作沉底至拇指舒適區。
- 軟鍵盤防遮擋：輸入框聚焦 scrollIntoView({block:'center'})；容器底部預留 ≥300px 緩衝；inputmode 精準映射（tel/numeric/email/search）、one-time-code 自動填充。
- 底部抽屜：30%/60%/80% 三檔高度；36×4pt 拖拽指示條；浮層開啟時 position:fixed 鎖死底層捲動防穿透；表單類浮層禁止點遮罩靜默關閉。
- 跨平台：iOS 左緣右滑返回與橫向輪播手勢衝突要處理；iOS 導航列居中/大標題 vs Android 靠左/溢出選單。
- i18n：底部操作欄百分比切割（輔助區五檔寬度＋按鈕 flex:1），防歐系語言膨脹撐爆；長詞降級為動詞或圖示；泰/越/阿語行高 ≥1.5 防音標削頂，禁 overflow:hidden 削字。
- 細節：0.5px 精細邊框、pt/dp 與渲染倍率換算、手機禁止照搬桌面多列表格（改卡片/單列）。

## Pitfalls

- 這些是硬門檻不是建議；違反任何一條在真機上就是 bug。
- 桌面表格直接搬到手機會造成橫向晃動災難，必須改單列卡片。

## Verification

- 真機或模擬檢查：底部按鈕不被 Home 條遮、鍵盤彈起看得見輸入框、抽屜滑動底層不晃、最小觸控面 ≥44pt。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
