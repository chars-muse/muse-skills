---
name: faster-whisper-transcription
description: "Use when 大批影片/錄音要本機轉逐字稿做字幕、原版 Whisper 太慢或吃太多記憶體，或使用者說字幕批次跑不完：先小批比速度與正確率，再決定模型、量化與批次大小。"
---

# 快速批次轉錄 faster-whisper（摘要整理版）

> 技能版本：2026-12-31（首版）｜版本指紋：`257092f6`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼）

來源：SYSTRAN/faster-whisper（MIT，約 27,969★，2026-12-31 以 GitHub 現況驗證；awesome-hub-gh 索引 `captions.asr`）。用 CTranslate2 重寫 Whisper 推論：上游宣稱同正確率最高約 4 倍速、記憶體更少，CPU/GPU 都能 8-bit 量化，另有批次推論（BatchedInferencePipeline）、逐字時間戳與內建 Silero VAD 過濾。限制：它只是推論引擎，不做說話者分離、不做翻譯校對；GPU 需 CUDA 12 與 cuDNN 9 相容版本，版本對不上會直接跑不起來。安全檢查：本機 Python 套件、模型自 Hugging Face 下載；只學方法，未安裝，真要用先問使用者並列套件與模型大小。此為摘要版，實際使用時先讀上游 README。

與既有技能的分工：whisperx-word-timestamps 管逐字對齊與說話者分離；silero-vad-speech-chunking 管切段；videolingo-subtitle-translation 管翻譯；deepfilternet-speech-denoise 管降噪。本技能只管「同一顆 Whisper 模型跑得更快、更省」這一步。

## When to Use
- 字幕佇列積壓、要整批影片轉逐字稿，速度與記憶體是瓶頸時。
- CPU 機器沒有 GPU、想用 int8 量化把大模型跑起來時。
- 已有逐字稿管線，只想換推論引擎不改後段對齊/翻譯時。

## Prerequisites
- 先確認硬體：有無 NVIDIA GPU、CUDA/cuDNN 版本；CPU 就走 int8，不要硬上 fp16。
- 先確認語言與模型大小：韓文直播用太小的模型正確率會掉，速度再快也沒用。
- 原音檔保留，逐字稿輸出與原檔分開，批次紀錄模型與參數。

## Procedure
1. **先跑一支代表影片對照**：同一支、同一模型，比原版與 faster-whisper 的時間、記憶體與逐字稿差異，數字寫下來再決定。
2. **量化先試 int8**：CPU 用 int8、GPU 用 int8_float16 起步；正確率明顯掉才往上調精度，不要一開始就全精度。
3. **批次推論調 batch_size**：記憶體夠才加大；批次變大速度升但記憶體也升，爆記憶體就退一階。
4. **開 VAD 過濾長靜音**：直播/舞台有長空檔時用 vad_filter 跳過無語音段；但歌唱、歡呼段可能被誤刪，先小段驗證。
5. **segments 是產生器**：要迭代完或轉成 list 才真的跑完，沒迭代就說轉完是假完成；批次要逐支記錄成功/失敗，不漏支。

## Pitfalls
- 只比速度不比正確率：量化與小模型省的時間，可能用錯字換回來。
- GPU 函式庫版本對不上就亂裝：先查 CUDA/cuDNN 版本對應表，降 ctranslate2 版本是上游明載的解法。
- 把它當完整字幕方案：說話者分離、翻譯、斷句校對都不在內，後段還是要接既有管線。
- 批次中途失敗整批重跑：逐支落盤與紀錄，續跑只跑沒完成的。

## Verification
- 對照數字齊全：同一支影片的時間、記憶體、逐字稿差異有記錄。
- 模型、精度（int8/fp16）、batch_size、VAD 設定有記錄，同批一致。
- 每支輸出逐字稿存在且段數大於零，失敗清單明確。
- 只學方法未安裝上游時要明說；真執行時才報實測結果。
