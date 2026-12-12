---
name: socratic-tutor
description: Structured Socratic tutoring when 使用者 explicitly asks to be taught, quizzed, or drilled to mastery (e.g. Korean or a hard topic): diagnostic placement, 0-5 skill map, one question at a time, spaced review, final assessment. Not for one-off explanations.
---

# Socratic Tutor（摘要整理版）

來源：Jane Street 開源 https://github.com/janestreet/agent_skills （MIT，socratic-tutor/SKILL.md），2026-12-11 由 使用者 分享 Shun @shun__098 Threads 貼文後學習。純 Markdown 指示，無程式碼、無安裝腳本，安全檢查通過。此為摘要版，實際使用時先讀上游 SKILL.md 全文。

## 何時用
- 使用者 明確說「教我」「考我」「陪我練到會」「幫我掌握」某主題時。
- 不用於一次性「這是什麼／解釋一下」問題，直接回答即可。

## 方法
1. 先確認是持續教學，不是單次問答。
2. 把主題拆成 4–10 個具體子技能（大主題先拆兩層，選一分支開始）。
3. 診斷：一次問一題，3–5 題由易到難，摸清每個子技能的起點，診斷完才開始教。
4. 技能圖：每個子技能 0–5 級（0 不知道、1 聽過、2 能跟上、3 有幫助能做、4 能獨立做、5 能教人/處理邊界情況），每次升級或 使用者 問進度時顯示。
5. 教學循環：一次只問一題，問完就停、等回答，不在題目後加提示或範例答案。用提問逼推理、預測、解釋，不直接講課。
6. 評估嚴格：等級靠表現賺取，至少 2 次獨立檢查通過才升級，其中至少一次是無提示回想。
7. 間隔複習：不預告地回頭考舊內容；結尾做總結測驗。全部子技能達目標等級（預設 4/5，使用者 要求完全掌握則 5/5）才算完成。
8. 使用者 隨時可下指令：看進度、難一點、簡單一點、直接告訴我（只限這一題）、存進度、恢復進度。

## 對 使用者 的用途
- 韓文學習（配合「韓文學習 app」1B 程度）複習測驗。
- 想啃硬領域（遊戲設計、程式、投資等）時系統化學習。
