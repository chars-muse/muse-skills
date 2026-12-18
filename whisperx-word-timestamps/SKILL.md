---
name: whisperx-word-timestamps
description: Transcribe TWICE videos, Korean listening clips or any speech audio into subtitles with accurate word-level timestamps and speaker labels using the WhisperX pipeline (VAD segmentation, faster-whisper batching, wav2vec2 forced alignment, pyannote diarization) — use when plain Whisper utterance timestamps drift by seconds, when subtitles must sync to words for karaoke-style highlighting or sentence cards, or when multiple speakers need separation; includes when faster-whisper alone is enough.
---

# WhisperX 逐字時間戳字幕（摘要整理版）

> 技能版本：2026-12-18（初版）｜版本指紋：`2662bcf5`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-18）
- 初版：把 WhisperX 的「VAD 切段＋批次辨識＋強制對齊＋說話者分離」管線整理成相簿影片字幕預熱與韓文聽力素材可用的技能。起因是 TWICE 影片字幕與韓文句子卡都需要逐字時間軸，而一般 Whisper 只給句子級時間戳、常差數秒。

來源（2026-12-18 查證，先查 awesome-hub-gh 索引 `captions.asr`／`captions.word-timing`，再以 GitHub 現況驗證）：
- m-bain/whisperX（BSD-2-Clause，26,911 stars，最近 push 2026-11-21 `8d8e43bf`，pyproject 版本 3.8.7rc1，要求 Python >=3.10,<3.14）https://github.com/m-bain/whisperX
- SYSTRAN/faster-whisper（MIT，27,583 stars，最近 push 2026-12-17 `995f3adf`）https://github.com/SYSTRAN/faster-whisper — WhisperX 的辨識後端（CTranslate2），也可單獨用。
安全檢查：只讀 README、LICENSE、pyproject.toml 文字；相依為 torch／ctranslate2／faster-whisper／pyannote-audio／transformers 等公開套件，pyproject 查無自訂安裝腳本；未執行上游 install/test/npx，未安裝任何上游程式，未存任何憑證。注意：說話者分離需 pyannote 模型（Hugging Face 需接受條款並用 token 下載）——token 一律走安全憑證流程、不得寫進技能或記憶；不需要分離說話者時可完全略過該步。

## When to Use

- 影片字幕要對到「字」：TWICE 影片字幕預熱、逐字高亮（karaoke 式）、點字跳播、韓文聽力句子卡要標出每個詞的起訖時間。
- 一般 Whisper 句子時間戳漂移數秒、或長音檔逐句時間不可靠時：WhisperX 用 wav2vec2 強制對齊把轉錄文字對回音訊，逐字時間誤差遠小於句子級。
- 多人對話要分說話者（訪談、綜藝片段標記誰在說話）時用 pyannote diarization 給每段加 speaker 標籤。
- 只要快速逐字稿、不在意逐字時間：單用 faster-whisper 就夠（更輕、無對齊模型）；本技能的對齊步驟是為了時間精度而存在，不要無條件全跑。

不適用：即時串流字幕（WhisperX 是批次管線）；純音樂/無語音影片；需要雲端 API 規模化轉錄的場景（先評估成本與隱私，TWICE 素材優先本機處理）。

## Prerequisites

- 先確認音訊品質與語言：先抽 16kHz 單聲道音訊；韓文/中文/英文先指定語言，不要讓模型猜（猜錯整段報廢）。
- 硬體預算：large-v2 批次推論約需 <8GB GPU 記憶體（上游數據，beam_size=5）；CPU 也能跑但慢，先用小模型在 1 分鐘片段上量速度再決定全量。
- 對齊模型依語言選 wav2vec2 模型（韓文需韓文對齊模型）；語言沒有對齊模型時退回句子級時間戳並明說，不要假裝逐字準確。
- 模型下載走 Hugging Face 快取；pyannote diarization 需要 HF token 時，用安全憑證流程提供，絕不把 token 寫進腳本、技能或日誌。

## Procedure

1. **VAD 切段**：先用語音活動偵測切出有語音的段落再辨識。VAD 預處理可減少無語音段的幻覺文字（hallucination），也是批次化的前提——先切段、再批次，不要整段長音檔直接丟模型。
2. **批次辨識（faster-whisper 後端）**：以 CTranslate2 的 faster-whisper 跑批次推論（上游宣稱 large-v2 約 70 倍即時速度）。先用小模型試跑 1 分鐘，量實際速度與錯字率，再決定模型大小；beam_size 與批次大小依記憶體調。
3. **強制對齊（逐字時間）**：把轉錄文字送 wav2vec2 對齊模型，輸出每個詞的 start/end。對齊後逐字檢查：時間必須單調遞增、詞與詞不可重疊到不合理；對齊失敗的詞保留句子級時間並標記，不要丟掉。
4. **說話者分離（可選）**：需要時跑 pyannote diarization，把 speaker 標籤依時間重疊指派給每個詞/句；重疊區間以重疊比例最大者為準，並保留「未知說話者」而不是硬猜。
5. **斷句與輸出**：依停頓（約 >0.7 秒）與標點斷成字幕句，每句保留逐字時間陣列；輸出 SRT/VTT（句級）＋ JSON（逐字級）雙份，JSON 是句子卡/高亮功能的資料來源。
6. **品質抽查**：隨機抽 5 句人工對音訊聽一遍，量時間偏移；偏移系統性偏大就回頭檢查 VAD 門檻與對齊模型語言，不要逐句手改掩蓋管線問題。

## Pitfalls

- 把句子級時間戳當逐字用：一般 Whisper 的時間可差數秒，逐字高亮會明顯跟不上；要逐字就必須跑對齊步驟。
- 跳過 VAD：無語音段（音樂、掌聲、靜音）容易生出幻覺字幕；VAD 切段是防幻覺的第一道，不要省。
- 對齊模型語言不符：用英文對齊模型對韓文會產出看似精確實則錯誤的時間；語言沒有對齊模型時誠實退回句級。
- diarization 硬指派：重疊說話、多人同聲時標籤不可靠；保留未知標籤，錯標比不標更糟。
- 模型大小盲目求大：large 模型慢且吃記憶體；先以小片段量測「速度×錯字率」再選，字幕預熱是批次工作、可以排程，不要卡住即時流程。
- 憑證外洩：HF token 不得寫入腳本、技能、記憶或日誌；只走安全憑證流程。

## Verification

- 逐字時間檢查：輸出 JSON 中每個詞 start<end、整體單調遞增、相鄰詞重疊率低；任一詞時間倒退即管線有誤。
- 斷句檢查：停頓 >0.7 秒處必斷句；每句字幕長度適合閱讀（過長再依標點切）。
- 抽查證據：附 5 句抽查的時間偏移量測（人工聽測對比逐字時間），偏移中位數寫進報告；只宣稱「已產生字幕」不算通過。
- 本機邏輯實測（2026-12-18，stdlib 模擬，未執行上游程式）：VAD 停頓斷句、逐字時間單調性、diarization 重疊指派三項邏輯以合成資料驗證通過，腳本見每日自學紀錄。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
