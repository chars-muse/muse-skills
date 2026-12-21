---
name: video-use-editing
description: Agent 影片剪輯流程（browser-use/video-use 摘要版）：逐字稿驅動剪輯、EDL 決策、渲染後自評，含 12 條製作正確性硬規則。
---

# Video Use Editing（摘要整理版）

上游：browser-use/video-use（MIT，32,448★，2026-10 更新）。核心思想：LLM 不看影片、讀影片——逐字稿＋按需視覺圖取代逐幀餵食（45M tokens 噪音→12KB 文字）。

## When to Use
剪口播/訪談/教學/旅遊影片：去贅字與死空檔、調色、燒字幕、加動畫覆蓋；或處理巡邏抓到的影片素材。

## Prerequisites
ffmpeg（必備）；逐字時間戳 ASR（上游用 ElevenLabs Scribe，需 API key——我們已有 ElevenLabs 連接器；或 WhisperX 替代）。yt-dlp 可選（下載來源）。

## Procedure
1. **Layer 1 逐字稿（永遠載入）**：每來源一次 ASR 取得逐字時間戳＋說話者分離＋音訊事件；打包成 `takes_packed.md`（片語級、約 12KB）當 LLM 主閱讀面。
2. **Layer 2 視覺合成圖（按需）**：`timeline_view` 產 filmstrip＋波形＋逐字標籤 PNG，只在決策點（模糊停頓、重拍比較、切點檢查）呼叫。
3. **流程**：Transcribe → Pack → LLM 推理 → EDL（剪輯決策表）→ Render → Self-Eval（在每個切點對渲染結果跑 timeline_view 查跳畫面/爆音/字幕被蓋；有問題修＋重渲染，最多 3 次）。
4. **先提案後執行**：盤點來源→提策略→使用者核准→才動刀；輸出全放 `<videos_dir>/edit/`，`project.md` 存 session 記憶。
5. **12 條硬規則（製作正確性）**：字幕最後疊（不被覆蓋蓋住）；逐段抽出→lossless `-c copy` 串接（避免重複編碼）；每切點 30ms 音訊淡入淡出防爆音；覆蓋用 `setpts=PTS-STARTPTS+T/TB` 對齊；主 SRT 用輸出時間軸偏移換算；永不切在字中間（吸附逐字邊界）；切邊留 30–200ms padding（吸收 ASR 漂移）；只用逐字 verbatim ASR（不用句級 SRT）；逐字稿依來源快取；多動畫平行 subagent；策略先核准；輸出只進 edit/。

## Pitfalls
- 上游 install.md 會要求貼 ElevenLabs API key——金鑰走安全庫流程，不進聊天/檔案。
- 句級字幕（SRT 模式）會丟失亞秒空隙資訊，去贅字失效。
- 單次 filtergraph 全做會讓每段被重複編碼，畫質劣化。

## Verification
實測：以 ffmpeg 模擬其管線——4 秒測試片逐段抽出（調色＋30ms 淡入淡出）→ `-c copy` 串接，輸出 3.02 秒正確（2026-12-17 實測）；12 條硬規則與上游 SKILL.md 逐條對照一致。
