---
name: fsrs-spaced-repetition
description: FSRS spaced-repetition scheduling method for 使用者's Korean learning (韓文學習 app vocab/grammar review, sentence cards) — DSR memory model, desired retention, honest 4-button rating. Use when designing review queues or explaining why a card is due. Not for one-off tutoring dialogue (that is socratic-tutor).
---

# FSRS 間隔複習（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`11f053cf`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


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

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
