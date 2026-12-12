---
name: accessibility-wcag
description: WCAG 2.2 accessibility audit/fix for 使用者's spaces (粉絲空間, 角色房間空間, 韓文 app, games) — contrast, touch target size, focus visibility, alt/accessible names, keyboard flow. Use when building or reviewing any UI, especially member colors on light backgrounds. Not a substitute for manual testing with real assistive tech.
---

# Accessibility / WCAG 2.2（摘要整理版）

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
