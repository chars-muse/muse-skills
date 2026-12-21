---
name: ace-step-music
description: Use when 需要生成完整歌曲或主題曲（文字＋歌詞→音樂，含人聲）做技能庫 BGM/主題曲：ACE-Step 1.5 摘要版，MIT 授權可商業使用，含 VRAM 分級與 Python/REST 入口。
---

# ACE-Step 1.5（摘要整理版）

上游：ACE-Step/ACE-Step-1.5（GitHub 現顯示 ACE-Music/ACE-Step-1.5，16,131★，2026-12 仍活躍更新；ACE Studio＋StepFun）。**程式碼與權重皆 MIT**（HF 模型卡實查 license=mit），生成成果可商業使用（訓練資料授權為開發者宣稱，未獨立驗證）。2026-12-17 查證。

## When to Use

- 技能庫/遊戲需要「完整歌曲」：主題曲、有人聲的 BGM、長版配樂（10 秒–10 分鐘），或需要多語言歌詞（50+ 語言，含中文）。
- 需要精細控制：BPM、調性、拍號、段落結構（[verse]/[chorus]）、參考音訊、翻唱（cover）、局部重繪（repaint）、人聲→伴奏（Vocal2BGM）、音軌分離。
- **與其他路線分工**：短促互動音效（點擊、命中、升級）用程序化音效（game-audio 技能）；短 BGM 循環與環境音效可用 MusicGen/AudioGen（但權重 CC-BY-NC，僅非商業）；**凡涉及商業、公開分享素材包、或要人聲歌曲，一律優先 ACE-Step（MIT）**。
- 個人化：可用幾首歌訓 LoRA 抓自己的風格（Gradio 一鍵訓練，8 首歌約 1 小時 @ RTX 3090 12GB）。

## Prerequisites

- **硬體（官方 VRAM 分級）**：≤6GB——2B turbo、不用 LM（INT8＋CPU offload）；6–8GB——2B turbo＋0.6B LM；8–16GB——2B turbo/sft＋0.6B/1.7B LM（vLLM）；16–20GB——2B sft 或 XL turbo（需 offload）；≥20GB——XL 全速；≥24GB——XL sft＋4B LM 最佳品質。官方宣稱 <4GB VRAM 可跑（2B DiT 無 LM）、A100 一首 <2 秒、RTX 3090 <10 秒；社群實測 ComfyUI 內峰值 10.7–20GB（快取佔用），估算時留餘裕。
- **本機現況（2026-12-17 查證）**：Muse VM 無 GPU——不在本機跑；生成在有 GPU 的機器（使用者 Windows 電腦或雲端 GPU）離線產出，或用官方免費線上版 acemusic.ai 試作。CPU 可跑但慢，不適合批次。
- Python 3.11–3.12＋uv；CUDA 推薦，另支援 MPS/ROCm/Intel XPU/CPU（Windows ROCm 需 Python 3.12）。權重首次執行自動下載：Ace-Step1.5 基礎包約 10.1GB（DiT turbo 4.79GB＋1.7B LM 3.71GB＋文字編碼器 1.19GB）；XL turbo 約 20GB。安裝套件前依家規先問使用者（名稱/版本/用途）。
- 授權：MIT（程式碼＋權重）。生成歌曲可商用；若用參考音訊翻唱/重繪，來源音訊的權利另計。

## Procedure

1. 啟動方式三選一：Gradio UI（`uv run acestep`，:7860，試作調參用）；REST API（`uv run acestep-api`，:8001，批次/服務整合）；Python API（程式化批次生成，見下）。模型依 VRAM 自動分級選（.env 可指定 ACESTEP_CONFIG_PATH / ACESTEP_LM_MODEL_PATH）。
2. Python API 最小結構（官方 docs/en/INFERENCE.md）：
   ```python
   from acestep.handler import AceStepHandler
   from acestep.llm_inference import LLMHandler
   from acestep.inference import GenerationParams, GenerationConfig, generate_music
   dit = AceStepHandler()
   dit.initialize_service(project_root='.', config_path='acestep-v15-turbo', device='cuda')
   llm = LLMHandler()
   llm.initialize(checkpoint_dir='checkpoints', lm_model_path='acestep-5Hz-lm-1.7B')
   params = GenerationParams(caption='piano lo-fi, calm, instrumental',
                             lyrics='[Instrumental]', duration=60, bpm=82)
   config = GenerationConfig(batch_size=2, audio_format='wav')
   result = generate_music(dit, llm, params, config, save_dir='out/music')
   assert result.success, result.error
   ```
3. 內容控制：caption ≤512 字（曲風、樂器、情緒、音色）；lyrics ≤4096 字，用 [verse]/[chorus] 標段落，純音樂寫 [Instrumental]；metadata 可定 duration/BPM/key/拍號。turbo 步數 8（範圍 1–20）、shift 3.0；base/sft 步數 50、guidance 才有作用。LM 會做 query rewriting（把簡單描述擴成歌曲藍圖），低 VRAM 無 LM 時要自己寫完整 caption 與歌詞。
4. 進階任務：task_type 切換 cover（參考音訊翻唱）、repaint（指定秒數區間重生）、extract（音軌分離）、vocal2bgm；batch_size 一次生多個候選挑最好的。
5. 產出後處理：記錄 caption/lyrics/seed/模型版本供重現；BGM 用途剪循環或淡出、loudness 正規化、轉 mp3 壓體積；歌曲可附自動 LRC 歌詞時間軸。素材進空間 assets 時標示 ACE-Step 生成與 MIT 來源。

## Pitfalls

- 低 VRAM（≤6GB）無 LM 規劃：caption 寫太簡會品質不穩，要自己補齊樂器、結構、BPM、調性。
- ComfyUI/多模型快取會讓實際 VRAM 峰值遠高於官方 <4GB 宣稱；批次生成前先量測，必要時開 offload/量化。
- vLLM 後端在部分平台需額外設定；先用 pt 後端或 Gradio 驗證再上 vLLM。
- 歌詞語言與發音：中文歌詞建議用拼音友善的寫法並多生幾版挑選；專有名詞易唱錯。
- 生成歌曲的旋律可能與既有作品相似的風險自負；公開發布前人工試聽檢查，避免直接翻唱未授權音訊。

## Verification

- 2026-12-17 查證：HF API 實查 ACE-Step/Ace-Step1.5（license=mit、125,140 downloads）與 acestep-v15-xl-turbo（mit）；檔案大小（DiT turbo 4.79GB、XL 約 20GB）與官方 Model Zoo 一致；官方 README 的 VRAM 分級表、Quick Start（uv run acestep / acestep-api）與 Python API 入口（AceStepHandler/LLMHandler/generate_music）逐項核對。
- 範例程式碼通過 Python 語法解析；GenerationParams/GenerationConfig 欄位（caption、lyrics、duration、bpm、batch_size、audio_format）與官方 INFERENCE 文件一致。
- 未實際下載權重或生成（依家規：不下載模型權重、不執行上游 install 腳本；本機無 GPU，生成需使用者核准後在 GPU 機器執行）。
