# Game Audio（Web Audio 程序化遊戲音效）

來源：github.com/PlayableIntelligence/game-creator 的 skills/game-audio/SKILL.md 與 sfx-engine.md（400 stars，MIT，2026-12-12 更新與查證；技能版本 1.3.0）。用 Web Audio API 程序化生成 BGM 與音效，零外部音檔、零套件依賴；Strudel 為選配（AGPL-3.0，預設不用）。

## When to Use

- 瀏覽器遊戲/空間要加音效或 BGM、但不想載入音檔時。
- 技能庫 MMORPG 的升級音、打怪命中音、打退爆炸音、領取 EXP 音、UI 點擊音等一次性音效。
- 需要可調音量、靜音開關且記住設定的音訊系統時。

## Prerequisites

- 瀏覽器環境（Web Audio API 內建）；AudioContext 必須在使用者手勢（click/keydown）中建立或 resume，否則被 autoplay 政策擋下。
- 先想清楚音效清單與觸發事件（命中、升級、拾取、點擊…），音效接事件不接輪詢。

## Procedure

- 架構：單一 AudioManager 持有 AudioContext 與 master GainNode（所有聲音過同一條總線，靜音只改 master gain）；AudioBridge 把遊戲事件接到音效播放；sfx.js 放一次性音效、BGM 用 step sequencer 排程。
- 三個基本合成器：
  - playTone(freq, type, duration, gain, filterFreq)：OscillatorNode（sine/square/triangle/sawtooth）→ BiquadFilter lowpass → GainNode（指數衰減包絡到 0.001 防爆音）→ master。
  - playNotes(notes, type, noteDuration, gap, …)：多音符依序排程（ctx.currentTime + i*gap），做旋律型音效（升級琶音、得分雙音）。
  - playNoise(duration, gain, lpfFreq, hpfFreq)：白噪聲 buffer → 高低通濾波，做爆炸、揮擊 whoosh、打擊噪感。
- 常用配方（音高參考 C4=261.63、E5=659.25、C6=1046.5）：
  - 升級/powerUp：playNotes([261.63, 329.63, 392, 523.25, 659.25], 'square', 0.1, 0.06) 上行琶音
  - 得分：playNotes([659.25, 987.77], 'square', 0.12, 0.07)
  - 命中：playTone(65.41, 'square', 0.15, 0.3, 800) 低頻短擊
  - 跳躍：square 261.63→1046.5 指數滑音 0.1s
  - 死亡：playNotes 下行五音 [392, 329.63, 261.63, 220, 174.61]
  - 點擊/選擇：playTone(523.25, 'sine', 0.08–0.2)
  - 揮擊：playNoise(0.25, 0.15, 6000, 800)
- BGM sequencer：用 audio clock 排程（ctx.currentTime + offset），不要用 setTimeout 排節奏；提前約 100ms 排、每 25ms 檢查；pattern 用音符陣列解析，加入變化避免單調重複。
- 混音：master gain 0.2–0.5；每個音效過自己的 GainNode 形塑包絡；BGM 音量低於音效；提供靜音開關與音量滑桿、設定存 localStorage。
- 變化感：同音效隨機微調音高/增益（±5%）避免機關槍感；同時播放數設上限、間隔太近的丟棄或偷最舊的。

## Pitfalls

- AudioContext 在手勢外建立會 suspended、完全沒聲音且不報錯；務必在 pointerdown/keydown 內 init/resume。
- 包絡不用 exponentialRamp 收尾會爆音（click/pop）；起音也要有極短 attack。
- 用 setTimeout 排節奏會漂移；節奏類一律 audio clock。
- 節點播完要 stop/disconnect，不累積殭屍節點。
- 音量沒壓縮時多音效疊加會破音；master 後可加 DynamicsCompressor。
- Strudel 選配會引入 AGPL-3.0 義務，預設只用原生 Web Audio。

## Verification

- 在瀏覽器逐一實播每個音效（Web Audio 時序和直覺不同，要實際聽）；檢查手勢前無聲、手勢後正常。
- 離線渲染驗證：用 OfflineAudioContext 渲染每個配方，峰值落在 0.05–0.99、結尾靜音（無爆音尾巴）。
- 靜音開關、音量滑桿、重整後設定保留；連續快速觸發不破音、不累積節點。
