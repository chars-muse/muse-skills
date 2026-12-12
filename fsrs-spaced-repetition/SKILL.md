---
name: fsrs-spaced-repetition
description: FSRS spaced-repetition scheduling method for 使用者's Korean learning (韓文學習 app vocab/grammar review, sentence cards) — DSR memory model, desired retention, honest 4-button rating. Use when designing review queues or explaining why a card is due. Not for one-off tutoring dialogue (that is socratic-tutor).
---

# FSRS 間隔複習（摘要整理版）

來源：open-spaced-repetition https://github.com/open-spaced-repetition/ts-fsrs （MIT，TypeScript 實作）。2026-12-11 每日自主學習時查證：916 stars、最近 push 2026-12-10。此為方法摘要，未安裝上游套件、未執行其 install/test 腳本；真要導入「韓文學習 app」時，先確認 Muse 空間 bundler 能否引入該套件、Node 版本需求（新版要求 Node ≥20），再決定用套件或自寫排程。

## DSR 模型（每張卡三個數）
- **Retrievability R**：現在還記得的機率，複習後 100%，隨時間依遺忘曲線下降；唯一會自己變的數。
- **Stability S**：R 從 100% 掉到 90% 需要的天數。S=10 表示 10 天後約 90% 記得。複習的目標就是把 S 養大。
- **Difficulty D**：1–10，越高 S 成長越慢。Again/Hard 使 D 上升，Easy 使 D 下降。

## 排程邏輯
- 先選 **desired retention**（目標回憶率，預設 90%）：卡片排在 R 預測掉到該值的那天。90% 時下次間隔 ≈ S。
- 調高代價陡增：S=10 的卡，80%→約 33 天、90%→10 天、95%→約 4 天。95% 以上複習量翻倍多、收益小；使用者 的韓文複習先用 90%，量太大再降到 85% 左右，不要一味調高。
- 快忘記時（R 低）成功回想，S 成長最多（spacing effect）；已很穩的卡成長趨緩；難卡成長慢。這是 FSRS 勝過固定倍率 SM-2 的核心。

## 四級評分（誠實評分是模型準確的前提）
- **Again**：想不起來/答錯 — S 大幅掉到 lapse 值，D 上升。不要怕按。
- **Hard**：答對但很掙扎/不確定 — S 小幅成長。
- **Good**：正常努力想起 — 應該是最常按的。
- **Easy**：秒答 — S 大幅成長，D 下降。
- 配合 使用者 偏好：選擇題點選作答後，依答對速度/是否猶豫對應 Hard/Good，不要讓他打字評分。

## 對 使用者 的應用
- 「韓文學習 app」每日短文的生詞/文法卡：每張存 D/S/上次複習日/到期日，複習佇列只出到期卡，避免舊文越堆越多。
- Socratic 韓文陪練（1B）錯過的文法點（如 -아서/어서 原因 vs -려고 目的）建成卡進 FSRS 佇列，不預告地回考，與 socratic-tutor 的間隔複習互補。
- 參數個人化（用 使用者 自己的複習紀錄訓練權重）要累積夠多紀錄才有意義，初期用預設參數即可，不要假裝已個人化。
