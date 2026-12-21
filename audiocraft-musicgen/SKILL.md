---
name: audiocraft-musicgen
description: Use when 需要離線生成遊戲 BGM 或環境音效素材（文字→音樂 MusicGen、文字→音效 AudioGen）：Meta AudioCraft 摘要版，含模型大小、VRAM/CPU 可行性與授權結論。
---

# AudioCraft MusicGen / AudioGen（摘要整理版）

上游：facebookresearch/audiocraft（24,030★，2,734 forks；程式碼 MIT；**模型權重 CC-BY-NC 4.0**，見下方授權）。Repo 最後 commit 2025-03-13、PyPI 穩定版 1.3.0（2024-06）——**已凍結維護**，依賴鎖在舊版（Python 3.9–3.11、torch 2.1.0、torchtext 已封存），新環境安裝成本高。2026-12-17 查證。

## When to Use

- 遊戲/空間需要「離線預生成」的 BGM 循環或環境音效素材檔（wav/mp3），且用途是非商業（個人空間、粉絲作品、藍圖示範）。
- MusicGen：文字→器樂音樂（無人聲，訓練資料已去除人聲）；melody 版可給參考旋律做變奏。
- AudioGen：文字→音效/環境聲（雨聲、腳步、環境氛圍），輸出 16kHz。
- **何時改用程序化音效（game-audio 技能）**：UI 點擊、命中、升級等一次性短音效、需要即時觸發與零音檔體積時——程序化 Web Audio 即時合成，生成模型做不到即時、也不適合短促打擊音。分工：生成模型做「素材」（BGM、環境底噪、氛圍音），程序化做「互動音效」。

## Prerequisites

- **硬體**：GPU 強烈建議。small（300M）約 4GB VRAM；medium（1.5B）官方文件要求 ≥16GB（fp16 實測 8–12GB 可跑單條）；large（3.3B）約 16–24GB。CPU 可跑 small 但極慢（30 秒片段常需 10 分鐘以上），只適合離線批次試作。
- **本機現況（2026-12-17 查證）**：Muse VM 無 GPU、4 CPU、約 8GB RAM——不適合在本機跑生成；要生成需在有 GPU 的機器（使用者 Windows 電腦或雲端 GPU）離線產出素材再帶回空間。
- Python 3.9–3.11＋PyTorch 2.1.0＋ffmpeg；安裝套件前依家規先問使用者（名稱/版本/用途）。權重首次使用自 Hugging Face 下載（small 權重檔 0.84GB、medium 3.68GB、large 6.51GB，另加 EnCodec 0.24GB；HF repo 總量含 transformers 版更大）。
- **授權（重要）**：程式碼 MIT；**所有 facebook/musicgen-* 與 audiogen-medium 權重為 CC-BY-NC 4.0**（HF 模型卡 license 欄位實查一致）——生成成果限非商業用途、分享需署名。藍圖/空間若涉商業或收費，不可用此權重產出素材；改用 ACE-Step（MIT）或程序化音效。

## Procedure

1. 選模型：BGM 試作先 small 篩 prompt，定稿用 medium（官方稱品質/算力最佳平衡）；需要旋律變奏用 musicgen-melody；立體聲用 stereo-* 變體。音效用 facebook/audiogen-medium（唯一公開 AudioGen，1.5B，16kHz 輸出）。
2. MusicGen 最小範例（官方 docs/MUSICGEN.md 結構）：
   ```python
   from audiocraft.models import MusicGen
   from audiocraft.data.audio import audio_write
   model = MusicGen.get_pretrained('facebook/musicgen-small')
   model.set_generation_params(duration=8, top_k=250, temperature=1.0, cfg_coef=3.0)
   wav = model.generate(['lo-fi hip hop, warm rhodes, vinyl crackle, 82 bpm'])
   audio_write('bgm_loop', wav[0].cpu(), model.sample_rate, strategy='loudness')
   ```
3. AudioGen 最小範例：`AudioGen.get_pretrained('facebook/audiogen-medium')` → `set_generation_params(duration=5)` → `generate([...])` → 以 `sample_rate=16000` 存檔（勿用 44100 存，否則變速變調；需要 48k 再重採樣）。
4. 生成參數：單次上下文上限 30 秒（1,503 tokens）；更長靠 audiocraft 內建 sliding window 拼接，品質會漂移——遊戲 BGM 建議生成 8–30 秒後做無縫循環剪接（頭尾 crossfade），不要直接生成長曲。prompt 用英文（訓練以英文為主），寫明樂器、節奏 bpm、情緒；避免要求人聲。
5. 產出後處理：loudness 正規化（audio_write strategy='loudness'）、剪循環點、轉 mp3/ogg 壓體積、記錄 prompt＋模型＋seed 供重現；素材放空間 assets 並註明 CC-BY-NC 來源。

## Pitfalls

- **把 MIT 程式碼授權誤認成權重授權**：權重 CC-BY-NC，商業用途（收費空間、販售素材包）不可用；藍圖素材包若用 MusicGen 產出，必須標示 NC 與署名。
- 依賴凍結：torch 2.1.0 只支援到 sm_90，Blackwell 新卡無 kernel；Python 3.12+ 裝不上 torchtext。新機器優先考慮 ACE-Step 或 transformers 版 MusicGen（同權重、較新依賴，但仍 NC）。
- 30 秒以上生成靠滑窗拼接，段落銜接與風格會漂；BGM 一律短循環策略。
- AudioGen 16kHz 輸出高頻有限，尖銳音效（金屬、玻璃）細節不足；這類音效優先程序化合成或實錄素材。
- CFG（cfg_coef>1）每步雙倍 forward，估時間與記憶體要乘 2。

## Verification

- 2026-12-17 查證：HF API 實查 facebook/musicgen-small/medium/large/stereo-small、audiogen-medium 的 license 皆 cc-by-nc-4.0、gated=false；權重檔大小（state_dict.bin：small 0.84GB、medium 3.68GB、large 6.51GB、audiogen 3.68GB）與官方文件一致。
- 三段範例程式碼（MusicGen、AudioGen）通過 Python 語法解析；推論入口（get_pretrained→set_generation_params→generate→audio_write）與官方 docs 一致。
- 未實際下載權重或生成（依家規：不下載模型權重、不執行上游 install 腳本；安裝與生成需使用者核准且需 GPU 機器）。
