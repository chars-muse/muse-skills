---
name: grok-x-search
description: 用 Grok Build CLI 的 x_search 搜 X 即時熱點/討論串（唯讀）。需 SuperGrok/X Premium 訂閱或 XAI_API_KEY，未安裝未登入前不可用。
---

# Grok X Search（摘要整理版）

來源：https://github.com/kgmkm/muse-grok-x-search （MIT，654 stars，2026-12-01 更新），2026-12-11 由 使用者 分享 humanquantrade.ch Threads 貼文後學習。純 SKILL.md+skill.yaml；未安裝 Grok Build CLI、未登入、未執行任何腳本。

## 前提（啟用前需 使用者 同意）
- 安裝 xAI Grok Build CLI（官方 installer），並以 SuperGrok/X Premium 帳號 device-code 登入，或提供 XAI_API_KEY。
- 搜尋消耗訂閱額度，低頻、範圍明確使用。

## 方法
1. Muse 社群搜尋只涵蓋 IG/FB/Threads，不含 X；此技能呼叫 Grok Build CLI 內建 x_search 補 X。
2. 唯讀設計：提示詞明文禁止發文/回覆/按讚/轉推/追蹤，只做研究。
3. 結果含日期、帳號、URL；Grok 產出為摘要，重要判斷回原帖核對。
4. 實測約 26 秒/次搜尋（作者 2026-11-01 環境）。

## 對 使用者 的用途
- TWICE 在 X 的即時反應、飯拍/熱點補齊（先前 X 海巡無成效的替代路徑），啟用需先訂閱/登入。
