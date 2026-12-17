---
name: mobile-ux-conventions
description: "Use when 設計或審查手機畫面、導覽、tab bar、空狀態、權限請求與登入流程，或判斷某個設計慣例是標準、研究還是習慣：行動 UX 慣例 15 條，Jakob 定律與拇指操作便利性。"
---

# Mobile UX Conventions（行動 UX 慣例 15 條）

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`4d596d30`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：github.com/bogaja/mobile-ux-conventions（0 stars，MIT，2026-11-12 建立，2026-12-12 查證；星數低但內容對 Apple HIG/Android/WCAG/NN/g 逐條查證過，只學方法）。核心是 Jakob 定律：使用者大部分時間在別的 app，他們期待你的 app 用他們已經習慣的方式運作。

與既有技能的定位差異：mobile-design-system 是「硬門檻工程規則」（安全區/鍵盤/抽屜穿透），本技能是「慣例層」——哪些做法是平台標準、哪些是研究支持、哪些只是社群習慣。兩者互補：先用本技能判斷「該不該這樣設計」，再用 hard rules 落地。

## When to Use

- 設計或審查手機畫面、導覽、tab bar、空狀態、權限請求、登入流程時。
- 技能庫 MMORPG 模式的操作便利性：一鍵領取任務獎勵、一鍵強化、常用操作放拇指好按處、減少操作步驟。
- 判斷某個「大家都這樣做」的設計到底是標準、研究還是習慣，避免把習慣當鐵律。

## Prerequisites

- 每條規則先標等級：STANDARD（HIG/Android/WCAG/商店政策明文）、RESEARCH（可用性研究支持）、CONVENTION（無規範要求，使用者從 IG/TikTok/YouTube 學來的習慣）。等級說的是來源，嚴重度另依對使用者的影響判斷。

## Procedure（15 條慣例）

- 下拉刷新要有，但永遠再給一個替代方式（STANDARD＋CONVENTION）。
- 永遠不要破壞系統返回手勢（STANDARD； iOS 是 leading edge、Android 雙邊）。
- 中間「建立」tab 是社群 app 習慣不是規則；tab bar 是導覽不是動作，Android 用 FAB（CONVENTION）。
- 首頁放第一個 tab、個人頁放最後（CONVENTION）。
- Tab bar 短而穩定，設定很少值得一個 tab（STANDARD＋CONVENTION）。
- X 是關閉整個流程，箭頭是回上一頁（iOS STANDARD、Android CONVENTION）。
- 永遠不要出現空白畫面：載入、空狀態、錯誤都要有畫面（STANDARD＋RESEARCH）。
- 常用操作放容易按到的地方；拇指熱區圖被誇大了，後續研究顯示使用者會換握法、中央最好按（RESEARCH）。
- 觸控目標：iOS 44pt（Apple 預設值，最小 28pt）、Android 48dp、Web WCAG AA 24px（STANDARD）。
- 點目前的 tab 回到該頁頂部（CONVENTION）。
- 用大家認識的圖示並加文字標籤（STANDARD＋CONVENTION）。
- 每個操作立刻有回應（0.1s 內有反應感，RESEARCH）。
- 紅色代表破壞性操作；刪除要能復原（STANDARD）。
- 權限在情境中請求，並用一句話說明為什麼（STANDARD＋RESEARCH）。
- 登入放最後、放輕（STANDARD；iOS 用 Google 主登入時注意 App Store 4.8 需等效隱私選項）。

## Pitfalls

- 把 CONVENTION 當 STANDARD 會做出錯誤建議（例：硬加中間 + 按鈕、把拇指熱區圖當聖經）。
- 15 條是地板不是完整審查；只看清單會縮小注意力，要主動看清單外的問題。
- 遊戲/相機類 app 可以違反慣例，但要寫明理由；這套不是法律或商店審查建議。

## Verification

- 審查輸出成一張表（嚴重度排序）：Severity / Rule / Grade / Location / Finding / Fix，並註明哪些沒檢查到（程式碼審查看不到 runtime 行為）。
- 每條引用能回溯到 HIG/Android/WCAG/NN/g 來源；平台規範會變，過時就修正。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
