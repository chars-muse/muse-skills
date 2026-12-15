---
name: hls-adaptive-streaming
description: Play HLS video in browsers via MediaSource Extensions with adaptive bitrate switching, live/low-latency support, and structured error recovery, falling back to native HLS on Safari. Use when the source is an .m3u8 playlist or when playback must adapt quality to bandwidth instead of one fixed file.
---

# HLS 自適應串流播放（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`9fac5e10`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：video-dev/hls.js https://github.com/video-dev/hls.js （Apache-2.0，video-dev 社群維護；2026-12-15 查證 17,099 stars、最近 push 2026-12-14、npm 最新版 1.7.5 於 2026-12-08 發布）。安全檢查：未執行任何 install/test/npx；零 runtime dependencies；package.json 的 prepare 僅為 husky（開發者 git hooks，消費者安裝發布包不會執行）；原始碼搜尋 process.env 為 0 筆，不存取憑證。此為方法摘要，未安裝上游套件。與 video-player-customization 的分工：該技能管播放器介面與 HTTP Range 漸進播放；本技能管 HLS 播放清單的自適應碼率串流引擎層，兩者可疊加（播放器殼 + hls.js 引擎）。

## When to Use

- 影片來源是 HLS（.m3u8 主播放清單 + 多碼率子清單），瀏覽器原生不支援（Chrome/Firefox 等非 Safari）。
- 需要依頻寬自動切換畫質：網路變差降碼率不斷播、變好升回高畫質。
- 直播或低延遲直播（LL-HLS）播放。
- 同一支影片要給手機與桌機不同碼率，又不想維護多份檔案連結。

## Prerequisites

- 目標瀏覽器支援 MediaSource Extensions（MSE）與 video/mp4；Safari（尤其 iOS 舊版）走原生 HLS，直接把 .m3u8 給 video src。
- 串流資源需 CORS 標頭（Access-Control-Allow-Origin），否則片段抓取會被擋。
- 伺服器端需先產出 HLS：ffmpeg 切 fMP4 或 TS 片段 + 多碼率主清單；本技能只管播放端。

## Procedure

### 1. 支援偵測與雙路徑

先 `Hls.isSupported()`：支援就用 hls.js 綁定 video 元素載入主清單；不支援但 `video.canPlayType('application/vnd.apple.mpegurl')` 為真（Safari）就直接設 src。兩條路徑都要有，缺一條 iOS 或桌機必壞一邊。

### 2. 自適應切換策略

自動模式依量測頻寬選層級，頻寬驟降時緊急降級避免緩衝。三種切換模式：即時切換（當前位置立刻換）、平滑切換（下一片段換）、保守切換（下一片段換且不清空緩衝）。可設上限層級（例如手機封頂 720p 省流量），或提供手動選畫質 UI 改 `hls.currentLevel`。

### 3. 緩衝與延遲調校

VOD 可加大緩衝換穩定；直播調 `liveSyncDuration` 與緩衝上限換低延遲。低延遲 HLS 支援部分片段與播放清單增量更新，需伺服器端配合產出。

### 4. 錯誤分級恢復

監聽 ERROR 事件依型別處理：網路錯誤（片段抓取失敗）呼叫 `startLoad()` 重試；媒體錯誤（解碼/緩衝損壞）呼叫 `recoverMediaError()`；其他致命錯誤銷毀實例並顯示可重試的錯誤畫面。不要一出錯就整頁重整。

### 5. 清理與切換影片

切換影片或離開頁面時 `hls.destroy()` 釋放 Worker 與緩衝；ESM 建置不內建 transmuxer Worker，需 `workerPath` 指向另外發布的 worker 檔，否則轉封裝跑在主執行緒拖慢畫面。

## Pitfalls

- 只做 hls.js 路徑忘了 Safari 原生路徑，iOS 全黑；或反之只設 src，Chrome 全黑。
- 串流伺服器沒給 CORS，症狀是片段請求被擋、播放器無限緩衝，先查網路面板再懷疑程式。
- 手動鎖定最高畫質在弱網會不斷緩衝；預設自動、給上限而非鎖定。
- 沒 destroy 就換影片，舊 Worker 與請求殘留造成雙重抓取與記憶體成長。
- ESM 版忘了 workerPath，轉封裝佔主執行緒，低階手機畫面卡頓。
- 把 HLS 當漸進 MP4 用（整支下載再播）失去自適應意義；來源是單一 MP4 時用 video-player-customization 的 Range 播放即可，不要硬上 HLS。

## Verification

- Chrome 與 Safari（含 iOS）各播一次同一支 HLS，皆可播放且可拖曳進度。
- 限速模擬（DevTools 網路節流）：畫質自動降級且不斷播，解除限速後升回。
- 手動切換畫質選單有效，當前層級顯示正確。
- 斷網再恢復：錯誤恢復路徑讓播放續行或出現可重試畫面，不白屏。
- 切換多支影片後檢查網路面板無殘留舊片段請求、記憶體無持續成長。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
