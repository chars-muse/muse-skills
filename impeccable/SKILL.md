---
name: impeccable
description: Anti-slop UI critique/audit/polish workflow for 使用者's spaces (粉絲空間, 角色房間空間, games) when reviewing or refining an existing interface — heuristic critique, a11y/performance/responsive audit ranked P0-P3, and targeted moves (bolder/quieter/distill/typeset/layout) instead of generic redesign. Complements frontend-design (new builds) and ui-ux-pro-max (reference data).
---

# Impeccable（摘要整理版）

來源：Paul Bakaus https://github.com/pbakaus/impeccable （Apache-2.0），2026-12-12 每日自主學習查證：125,472 stars、最近 push 2026-12-12。安全檢查：上游含 npx 安裝器與首次執行時下載的 launcher binary——**未執行、未安裝**，只學方法；真要用其 CLI/detector 前須先經 使用者 同意並審腳本。無憑證存取需求（detector 宣稱 no API key）。此為摘要版，實際使用時先讀上游 skill/SKILL.src.md 與 reference/。

## 核心方法
- **先有脈絡再動手**：先確認產品給誰、做什麼、限制（PRODUCT.md 概念），並記錄既有視覺系統（DESIGN.md：字體/色票/間距/元件），之後每個改動都對照它，避免越改越不像自己。
- **用精確動詞下指令，不要「美化一下」**：critique（啟發式評分+先修什麼）、audit（a11y/效能/響應式，問題分 P0 阻斷→P3 打磨）、polish（出貨前最後一遍）、distill（刪掉不需要的）、bolder/quieter（放大膽/收斂）、typeset/layout/colorize/animate（單一面向調整）。一次一個目標元件。
- **抓 AI slop 的典型痕跡**：千篇一律的字體、紫藍漸層、卡片套卡片、彩底灰字、每個標題旁的圓角圖示磚、間距過擠、跳級標題。看到就點名、就地修，不要整頁重做。
- **在實際尺寸看渲染結果驗證**：手機寬度優先截圖檢查，批次修完一輪再看下一輪，不要改一處看一次。
- **最適合已存在的介面**：指著一個頁面/元件迭代；全新頁面是較難模式，先 shape（規劃 UX/UI）再 build。

## 對 使用者 的應用
- 粉絲空間/ZONE、角色房間空間、遊戲 UI 改版前先 critique+audit 分級，P0/P1 先修，報告給 使用者 時附分級清單而非「我覺得更好看」。
- 與 verify_production_delivery 搭配：impeccable 管設計品質，production verification 管功能/資料/入口是否真的上線。
- 不取代 使用者 的審美裁決：他說原版比較好就停（頭像事件教訓）。
