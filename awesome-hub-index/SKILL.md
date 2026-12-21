---
name: awesome-hub-index
description: 用 awesome-hub-gh 的機器可讀索引 api/tools.json 依任務找開源工具（320 個、7 份清單、繁中），再逐一驗證星數/授權/更新後才學。
---

# Awesome Hub Index（工具索引查法）

來源：romanticamaj/awesome-hub-gh（CC0-1.0，Gary Hsieh 人工審核、每週更新星數/授權/封存狀態）。

## When to Use
每日自學找候選工具、或某任務需要開源工具時，先查索引再深挖，不要只靠搜尋引擎。

## Procedure
1. 抓索引：`curl -sL https://raw.githubusercontent.com/romanticamaj/awesome-hub-gh/main/api/tools.json`
2. 依 task 篩選（tasks 欄位，如 `captions.asr`、`captions.word-timing`、`infra.memory`），或查 `api/by-task.json`。
3. 候選逐一驗證：GitHub 星數、近期更新、授權 class（permissive 優先，copyleft 注意）、README 對題、安全檢查；不執行上游 install 腳本。
4. 學成 summary skill 時註明索引來源與上游 repo。

## 已篩短名單（2026-12-17）
- 字幕/ASR：WhisperX（逐字時間戳，相簿字幕對齊）、faster-whisper（快）、VideoLingo（字幕翻譯）、Breeze ASR 25（MediaTek，中文 ASR）、VideoCaptioner（燒字幕，copyleft 注意）。
- Agent 記憶：claude-mem、mem0、agentmemory（記憶架構參考，我們已有 dream-memory-consolidation＋hindsight，學方法不裝本體）。

## Pitfalls
- 索引星數每週更新，引用前以 GitHub 現況為準。
- 索引 repo 本身星數低（1★），價值在清單內容與 schema，不以索引星數判斷工具品質。
- 作者自家小工具（asr-crosscheck、haoji，0★）未驗證前不學。

## Verification
查法實測：tools.json 320 筆，task 篩選可命中 captions.* 與 infra.memory 類別。
