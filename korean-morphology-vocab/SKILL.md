---
name: korean-morphology-vocab
description: Turn Korean text into level-appropriate learning material with morphological analysis: segment morphemes with POS tags, extract dictionary-form lemmas and grammar endings, filter by learner level, and build FSRS review cards from the article's own sentences. Use for 韓文學習空間 daily articles and vocab/grammar note generation.
---

# Korean Morphology Vocab（摘要整理版）

來源：bab2min/Kiwi https://github.com/bab2min/Kiwi （韓文形態素分析器，C++ 核心、世宗詞性標籤體系；2026-12-13 查證 824 stars、最近 commit 2026-11-23；LICENSE 為 Apache-2.0，模型檔案與 NOTICE 條款導入前須另行確認）。README 自述準確率：網頁文本約 87%、書面文本約 94%，0.13.0 起支援簡單錯字自動校正。安全檢查：未執行任何 install/build；原生 C++ 函式庫（含 WASM 綁定），不存取憑證。此為方法摘要，未安裝上游套件；導入前先確認執行位置（背景任務端跑分析、空間只讀結果）與模型檔大小是否合適。

## When to Use

- 「韓文學習空間」每日短文生成後，要從文章抽生詞與文法點做句子卡/複習卡時。
- 使用者 貼上韓文文章要做詞彙/文法註解時，先拆解再依程度（目前 2A）篩選。
- 檢查一篇文章的難度分佈（超綱詞比例）是否符合目標等級時。

## Prerequisites

- 一份自己維護的等級詞表對照（SNU 1A–6B 分級）：Kiwi 只給詞性與詞形，不給難度；等級判斷是我們的對照表負責。
- 抽出的詞彙在進卡片前要經過複核（見 Pitfalls 的準確率限制）。
- 卡片欄位與 fsrs-spaced-repetition 對齊（D/S/到期日），例句一律取自原文句子。

## Procedure

1. **逐句形態素分析**：把文章切句後逐句分析，得到形態素序列與世宗詞性標籤（名詞/動詞/形容詞/助詞/語尾等）。
2. **抽詞彙（lemma 化）**：取實詞（名詞、動詞、形容詞、副詞）的詞典形（還原活用：먹었어요→먹다），記錄詞性與出現句；專有名詞與外來語另外標記，不混進一般生詞。
3. **抽文法點**：從助詞與語尾組合辨認文法型態（如 -아서/어서 原因、-려고 目的、-고 있다 進行），記錄型態、功能與原文例句；只報文章真的出現的型態，不湊數。
4. **等級篩選**：每個 lemma 對照等級詞表：目標等級（2A）內且 使用者 尚未掌握的進生詞卡；超綱詞標記為「超綱」只在註解出現、不進複習佇列（或經 使用者 同意才進）；已掌握的跳過。
5. **組卡**：每張卡 = 詞典形 + 詞性 + 中文釋義 + 原文例句（逐字取自文章）+ 出處句位置；文法卡 = 型態 + 說明 + 原文例句。卡片進 FSRS 佇列排程。
6. **複核**：抽查至少 20 個 lemma 的詞典形與詞性是否正確、例句是否與原文逐字一致；錯的修正或移除後才算完成。
7. **難度報告**：回報本篇詞彙分佈（各等級詞數、超綱比例），讓每日短文的等級校準有數據。

## Pitfalls

- 準確率 87–94% 代表約每 10 個 token 可能有 1 個拆錯：未複核的抽取結果不要直接變成卡片或註解。
- 來源文字的空格錯誤、口語縮略（뭐해요 等）會降低拆解品質；先做基本正規化並在複核時特別看這些句子。
- 專有名詞（人名、地名、品牌）常被拆碎：用專名標記跳過，不要硬拆成生詞。
- Kiwi 是原生函式庫：不要假設能塞進空間前端；預設在背景任務端分析、結果存入空間，導入前驗證 WASM 綁定與模型檔大小。
- 等級詞表是我們的責任：沒有對照到的詞標「未分級」待人工判定，不要猜等級。

## Verification

- 抽查 20 個 lemma：詞典形、詞性、例句逐字對照原文，錯誤率記錄下來。
- 每張卡的例句能在原文中找到完整句子；文法卡型態在例句中真的出現。
- 難度報告數字（總詞數、各等級分佈、超綱數）與抽取結果對帳一致。
