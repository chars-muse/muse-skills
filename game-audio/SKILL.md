---
name: game-audio
description: "Use when 瀏覽器遊戲或空間要加音效或 BGM 又不想載入音檔：Web Audio 程序化生成點擊、命中、升級、爆炸等短音效與背景音樂，零外部音檔，可調音量與靜音設定。遊戲音效、SFX。"
---

# Game Audio（Web Audio 程序化遊戲音效）

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`478c7f00`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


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

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
