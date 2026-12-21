---
name: dtcg-design-tokens-gates
description: 用 DTCG 三層設計 token（primitive→semantic→component）管空間 UI 的顏色/字級/間距/陰影/動畫，深色模式只換 semantic 層，並用可量測的 gate（280px 無水平溢出、全狀態對比、觸控目標尺寸、reduced-motion）驗收而不是聽宣稱。當使用者要做新空間介面、統一多個空間的視覺、修深色模式或對比問題、或問設計 token 怎麼組織時使用。
---

# DTCG 設計 Token 與量測 Gate（摘要整理版）

來源：plugin87/ux-ui-agent-skills（MIT，3,336★，v3.1.1，2026-11-18 更新；awesome-hub-gh 索引 `ui.tokens`/`ui.design-system`，2026-12-20 以 GitHub 現況驗證）。上游是「指令＋知識層」：26 個可跑技能、14 份 DTCG token 檔、52 道客觀 gate（34 道開真瀏覽器量測）。本技能只學方法：token 三層架構＋gate 驗收子集，不跑其 npx 安裝（要裝先問使用者）。

## When to Use
- 新空間或既有空間改版時，先定 token 再寫元件，避免每頁一套色票。
- 深色模式、對比不足、按鈕狀態（hover/pressed/disabled/loading）不一致時。
- 交付前驗收：把「看起來沒問題」換成量測數字（與 impeccable 視覺巡檢、藍圖完成度面板同一哲學）。

## Prerequisites
- Token 用 DTCG 格式（`$type`/`$value`），可直接對映 CSS custom properties；無建置工具也能用（上游明示 no build tools/dependencies/runtime）。
- 量測需要真瀏覽器或截圖工具量 computed style 與版面；只讀原始碼不算通過（沿用本工作區既有硬規則）。

## Procedure
1. 三層 token：
   - Primitive：原始值（`blue.600 → #2563EB`），元件**永不直接引用**。
   - Semantic：用途別名（`action.primary → {primitive.blue.600}`），設計與一般樣式用這層。
   - Component：元件作用域（`button-bg-primary → {semantic.action.primary}`），元件實作引用這層。
   - 命名：`{category}.{property}.{variant}-{state}`，如 `semantic.text.primary`、`component.button.primary-bg-hover`、`semantic.feedback.error-text`。
2. Token 檔分工（依需要取用，不必全套）：colors（6 色相×11 階＋semantic＋component＋dark）、typography（Major Third 1.25 模組階＋複合文字樣式）、spacing（4px 基準）、shadows（5 級 elevation＋focus ring）、borders（圓角階）、breakpoints（mobile-first）、motion（時長階＋緩動＋reduced-motion 策略）、states（8 種元件狀態的 semantic token）、data-viz（色盲友善圖表色票）。
3. 深色模式：primitive 不動，**只在 semantic 層換值**（`[data-theme="dark"]` 或 `prefers-color-scheme` 換 CSS 變數）；每個元件狀態兩種模式都要測。破壞性動作兩模式都用 danger variant；loading 保持全強度＋spinner，不借用 disabled 的變暗。
4. Gate 驗收子集（交付前逐項量測，附數字）：
   - 無水平溢出：280px、320px、360px 三寬度量 `scrollWidth ≤ clientWidth`。
   - 對比：每個狀態（預設/hover/pressed/disabled/loading/selected）文字與底色對比達 WCAG 2.2 AA（一般文字 4.5:1、大字 3:1），深淺兩模式各量一次。
   - 觸控目標：可點元素 ≥44px 高（資訊列與按鈕同標準）；未選狀態邊框在手機上可見（明確深色邊框 ≥2px＋實心底，不只靠淺邊框變數）。
   - 動畫：`prefers-reduced-motion` 有降級路徑；按下（:active）狀態無灰色方塊（tap-highlight 透明全域規則照舊）。
   - 字級：最小字級 ≥12px，長字串用 clamp() 縮字不裁切；數字卡先量寬再定字級。
   - Token 意圖：元件只引用 semantic/component token，grep 不到 primitive 直引與散落的 hex 值。
5. 驗收不過就修到過再交付；gate 結果（寬度、對比率、目標尺寸）寫進交付回報，缺數字視為未驗收。

## Pitfalls
- 上游含 2,144 套設計系統規格與 npm 套件：只取 token 方法與 gate 概念，不要整包塞進空間（體積與授權逐項確認；npx 指令上游有釘版號，但安裝仍先問使用者）。
- Token 分層過細會變維護負擔：小空間先做 colors/typography/spacing/states 四檔，真的多主題才加 theming/data-viz。
- 對比只量預設狀態是假通過：disabled/未選/深色模式最常出事（本工作區已有選項框消失的實例），每狀態都要量。
- DTCG `$value` 引用鏈寫錯會靜默失效：交付前用一支小檢查掃所有 `{...}` 引用是否都解析得到。

## Verification
- Token 檔存在且引用鏈全解析（檢查腳本輸出 unresolved=0）。
- Gate 量測表：三寬度溢出 0、全狀態對比率數字、最小觸控目標 px、reduced-motion 路徑截圖或量測。
- 實測紀錄（2026-12-20）：以三層 token 做示範卡並跑 gate 子集——見 ~/workspace/goals/daily-skill-learning-and-skill-library/hidden_files/2026-12-20/token-gate-test/（tokens.json、demo.html、gate-report.txt）。
