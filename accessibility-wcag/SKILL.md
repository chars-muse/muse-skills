---
name: accessibility-wcag
description: WCAG 2.2 accessibility audit/fix for 使用者's spaces (粉絲空間, 角色房間空間, 韓文 app, games) — contrast, touch target size, focus visibility, alt/accessible names, keyboard flow. Use when building or reviewing any UI, especially member colors on light backgrounds. Not a substitute for manual testing with real assistive tech.
---

# Accessibility / WCAG 2.2（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`249e791b`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：Addy Osmani https://github.com/addyosmani/web-quality-skills 的 skills/accessibility/SKILL.md（MIT）。2026-12-11 每日自主學習時查證：repo 約 3.2k stars（2026-12-09 目錄同步值）、最近更新 2026-08-24、純 Markdown 指示（內含 npx 安裝指令，未執行）、無憑證存取，安全檢查通過。此為摘要版，實際使用時先讀上游 SKILL.md 全文。

## 流程
1. 有 rendered page 時先跑 Lighthouse accessibility audit，用失敗節點定位元件，不要全 repo 亂 grep。
2. 看 accessibility tree：names / roles / states / landmarks / heading 結構是否正確。
3. 手動走鍵盤流程（Tab / Enter / Space / Esc），修 source 後重跑同一 audit + 手動檢查。
4. 自動化工具只抓到一部分障礙：Lighthouse 100 分 ≠ WCAG 符合，低分也不能取代逐項證據。

## 硬指標（AA）
- 對比：一般文字 ≥4.5:1、大字（≥18px 或 ≥14px 粗體）≥3:1、UI 元件與圖形 ≥3:1。不要只靠顏色傳達資訊（加圖示/文字/圖案）。
- 觸控目標 ≥24×24 CSS px（2.5.8，WCAG 2.2 新增）；手機主要按鈕實務上做更大。
- 焦點可見：永不 `outline:none` 裸奔；用 `:focus-visible` 給 ≥3:1 對比的外框。焦點不可被 sticky header/footer/浮動面板完全遮住（2.4.11）— 固定底欄的空間要給 scroll-margin。
- 鍵盤：所有功能可鍵盤操作、無 keyboard trap；優先用原生 `<button>`/`<a href>`/表單元件，少用 div onClick；dialog 用原生 `<dialog>` 或 focus trap。
- 文字替代：有意義的圖給 alt、裝飾圖 alt=""、icon-only 按鈕給 accessible name；影片給字幕/逐字稿（能給時）。
- POUR 四原則自查：Perceivable / Operable / Understandable / Robust。

## 對 使用者 的應用
- TWICE 成員應援色就是活教材：多賢白色在淺底不可用、改淡灰 #b6bcc7 — 之後任何成員色/品牌色上淺底，先算對比再上，不要等 使用者 截圖糾正。
- 粉絲空間 底部 liquid-glass 分頁、浮動按鈕：檢查焦點遮擋與觸控目標；照片牆每張圖給成員/活動 alt，不要空 alt 混過去。
- 韓文 app 的選擇題按鈕：目標夠大、選中狀態不只靠顏色（加粗/勾選標記）。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
