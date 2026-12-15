---
name: video-player-customization
description: "客製化 HTML5 影音播放器：Plyr/Artplayer/Video.js 選型與客製（主題變數、控制列、倍速、PiP、快捷鍵、手勢）、內嵌字幕抽取管線（ffprobe→ffmpeg→WebVTT）、localStorage 進度記憶與自動連播。"
---

# 客製化影音播放器（Video Player Customization）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`0d2da912`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：Plyr 官方 README（sampotts/plyr，MIT）、ArtPlayer 官方文件與 README（zhw2590582/ArtPlayer，MIT）、Video.js 官方文件（Apache-2.0）、ffmpeg/ffprobe 字幕抽取實測。適用情境：自架影音串流網頁（後端以 HTTP Range 餵原生 `<video>`），需要換掉瀏覽器或雲端硬碟內建播放器的陽春介面。

## When to Use

- 做影音串流/點播網頁，要主題配色、倍速、畫中畫、快捷鍵、字幕切換等客製控制。
- 影片有內嵌字幕軌（mov_text/ASS/SRT），瀏覽器不顯示，需要抽成 WebVTT 掛 `<track>`。
- 需要記憶播放進度（續播）、自動連播、播放清單搜尋等播放器周邊功能。
- 在 Plyr / Artplayer / Video.js 之間選型。

## Prerequisites

- 後端串流端點必須支援 HTTP Range（206 Partial Content + `Accept-Ranges: bytes`），否則進度條拖曳（seek）會整支重載。三個框架都只是 `<video>` 的 UI 殼，seek 能力來自後端。
- 字幕抽取需要伺服器有 ffmpeg/ffprobe（`ffmpeg -version` 驗證）。
- 前端用 CDN 引入即可，不需建置流程；正式環境建議鎖版本號。

## Procedure

### 1. 三框架選型對照

| 面向 | Plyr | Artplayer | Video.js |
|---|---|---|---|
| 授權 | MIT | MIT | Apache-2.0 |
| 定位 | 輕量、無障礙優先的播放器殼 | 功能最全的現代播放器 | 老牌框架，v10 轉向 player/media/skin 組件架構 |
| 主題客製 | CSS 變數（`--plyr-color-main` 等設計 token）+ BEM class 覆寫 | CSS 變數（`--art-*`）+ `theme` 選項、layers/controls 完全自訂 HTML | v7 用 CSS skin；v10 選 skin（Neutral/Default/Compat/Scaffold）或改 skin 原始碼 |
| 控制列 | `controls` 陣列挑選，官方元件：play-large/rewind/play/fast-forward/progress/current-time/duration/mute/volume/captions/settings/pip/airplay/fullscreen | controls/contextmenu/setting/layers 皆可自訂項目與 HTML | v7 controlBar children 組合；v10 skin 內建、改 skin 原始碼 |
| 倍速 | `speed: {selected, options}`，settings 選單 | 內建 Play Speed 設定 | `playbackRates` 陣列（v10 `defaultPlaybackRates`，預設 0.5–2 每 0.25） |
| PiP | `pip` 控制（瀏覽器支援時顯示） | 原生 PiP + WebKit PiP，另有 Document PiP 外掛 | 內建 PiP 按鈕（v7 `pictureInPictureToggle`） |
| 快捷鍵 | 內建：空白/K 播放、←/→ seekTime、↑/↓ 音量、M 靜音、F 全螢幕、C 字幕、0–9 百分比；`keyboard: {focused, global}` | `hotkey` 系統可自訂新增/移除 | v7 `userActions.hotkeys` 可覆寫 fullscreen/mute/playPause 鍵；v10 Hotkey/Gesture 組件 |
| 手勢（手機） | 基本 clickToPlay，無雙擊快進/長按倍速 | 內建手勢：水平滑動 seek、雙擊、長按等（`gesture` 選項） | v10 skin 內建 tap 手勢；v7 需外掛 |
| 字幕 | WebVTT `<track>` 多軌、captions 設定選單；只吃 VTT | 直接支援 .vtt/.ass/.srt；字幕時間偏移、開本地字幕；multiple-subtitles 外掛做雙字幕、jassub 外掛渲染 ASS 特效 | TextTrack API 完整，vtt.js 解析；雙字幕需自理 |
| 外掛生態 | 無正式外掛系統（靠 API 與事件自接） | 豐富：danmuku 彈幕、hls/dash control、vtt-thumbnail、chromecast、chapter、ambilight、asr 等 | 生態最大（v7 時代外掛海量）；v10 轉 feature bundle 組合 |
| 串流整合 | 只包原生 media；HLS/DASH 要自己接 hls.js 餵 `<video>` | `customType` 接 hls.js/dash.js/flv.js/shaka | 內建 VHS（HLS/DASH 自適應串流）是其招牌 |
| CDN | `https://cdn.plyr.io/3.7.8/plyr.css` + `plyr.polyfilled.js`（或 jsDelivr `plyr` 套件） | `https://cdn.jsdelivr.net/npm/artplayer/dist/artplayer.js`（全域 `window.Artplayer`；舊瀏覽器用 `artplayer.legacy.js`） | `https://vjs.zencdn.net/8.x/video.min.js` + CSS（v10 走 npm 組件） |
| 維護狀態注意 | 3.x 仍可用，但長期維護方向不明朗，新專案先評估 | 活躍更新（5.x） | v10 大改版，v7 文件與外掛不完全相容，查文件先確認版本 |

**選型結論**：
- 需求是「好看的深色主題 + 倍速/PiP/快捷鍵/字幕切換 + 進度記憶」這類標準客製：**Plyr**，設定最少、CSS 變數換色最快、無障礙完整。
- 需要手機手勢（雙擊快進、長按倍速）、彈幕、截圖、ASS 字幕原樣渲染、雙字幕：**Artplayer**。
- 需要 HLS/DASH 自適應串流、廣告（IMA）、DRM 或企業級生態：**Video.js**。

### 2. Plyr 客製範例（已驗證的最小完整設定）

```html
<link rel="stylesheet" href="https://cdn.plyr.io/3.7.8/plyr.css">
<video id="player" controls playsinline></video>
<script src="https://cdn.plyr.io/3.7.8/plyr.polyfilled.js"></script>
```

```css
:root {
  --plyr-color-main: #7c5cff;                 /* 主色：進度條、按鈕 hover */
  --plyr-video-background: #000;
  --plyr-video-controls-background: linear-gradient(transparent, rgba(0,0,0,.8));
  --plyr-menu-background: rgba(24,24,30,.95);
  --plyr-menu-color: #f2f2f5;
  --plyr-captions-background: rgba(0,0,0,.8);
  --plyr-captions-text-color: #fff;
  --plyr-control-radius: 8px;
}
```

```js
const player = new Plyr('#player', {
  controls: ['play-large','rewind','play','fast-forward','progress','current-time',
             'duration','mute','volume','captions','settings','pip','fullscreen'],
  settings: ['captions','speed'],
  captions: { active: true, language: 'auto', update: true },
  speed: { selected: 1, options: [0.5, 0.75, 1, 1.25, 1.5, 1.75, 2] },
  seekTime: 10,                                  // rewind/fast-forward 與 ←/→ 的秒數
  keyboard: { focused: true, global: true },     // global：頁面任何焦點都能用（輸入框除外）
  tooltips: { controls: true, seek: true },
});
```

切換影片（清單點選）：用 `player.source` 一次給 sources + tracks，不要自己改 `<video src>` 再塞 `<track>`，Plyr 會重建軌道清單。

```js
function play(v) {
  player.source = {
    type: 'video', title: v.name,
    sources: [{ src: '/api/stream/' + v.id, type: v.mimeType || 'video/mp4' }],
    tracks: [{ kind: 'captions', label: '中文', srclang: 'zho',
               src: '/api/subtitles/' + v.id + '/2.vtt', default: true }],
  };
  player.once('loadedmetadata', () => {           // 進度還原必須等 metadata 載入後
    const saved = loadProgress()[v.id];
    if (saved > 5 && saved < player.duration - 10) player.currentTime = saved;
    player.play().catch(() => {});
  });
}
```

### 3. Artplayer 優勢情境速記

```js
const art = new Artplayer({
  container: '.artplayer-app',   // 容器必須有明確寬高，播放器尺寸跟容器走
  url: '/api/stream/FILE_ID',
  theme: '#7c5cff',
  pip: true, screenshot: true, setting: true, playbackRate: true,
  gesture: true,                 // 手機手勢
  subtitle: { url: '/api/subtitles/FILE_ID/2.vtt', type: 'vtt' },
  plugins: [artplayerPluginDanmuku({ danmuku: [] })],  // 彈幕等外掛
});
```

Artplayer 實例不是 reactive 的：改 option 物件不會自動更新，要走它的 API（`art.switchUrl()`、`art.subtitle.switch()` 等）。字幕可直接給 .ass/.srt URL（內建解析），ASS 特效要完整渲染用 jassub 外掛；雙字幕用 multiple-subtitles 外掛。

### 4. 內嵌字幕抽取管線（ffprobe → ffmpeg → WebVTT → `<track>`）

瀏覽器不會顯示 MP4/MKV 的內嵌字幕軌（mov_text/subrip/ass），必須在伺服器抽成 WebVTT 再掛 `<track>`。流程：

```bash
# 1) 列字幕軌（index、codec、語言、標題）
ffprobe -v error -select_streams s \
  -show_entries stream=index,codec_name:stream_tags=language,title \
  -of json <input>

# 2) 抽指定軌轉 WebVTT（-map 用軌的絕對 index 或 0:s:N）
ffmpeg -y -v error -i <input> -map 0:s:0 -c:s webvtt out.vtt
```

要點：
- **mov_text 不能 `-c:s copy`**：會報 `Unsupported subtitles codec: mov_text`，必須轉碼（`-c:s webvtt` 或省略 `-c:s` 讓副檔名決定）。ASS 要保留樣式才 `-c:s copy` 出 .ass，但瀏覽器 `<track>` 只吃 VTT，轉 VTT 會丟掉大部分 ASS 樣式（字體/顏色/位置特效）。
- **input 可以是串流 URL**：把自己後端的 Range 串流端點（`http://127.0.0.1:PORT/api/stream/:id`）當 ffmpeg 輸入，ffmpeg 會用 Range 請求跳讀，不必整支下載到磁碟。ffprobe 同理。
- **快取**：抽出的 VTT 以 `<fileId>-<streamIndex>.vtt` 落盤快取，第二次直接回檔案；字幕軌清單也可快取（檔案不變時）。
- **安全**：字幕端點要跟串流端點同一道白名單檢查（檔案必須在允許的資料夾樹/登記表內），`streamIndex` 驗證為非負整數，ffmpeg 參數用 execFile 陣列傳遞、不要拼 shell 字串。
- **圖形字幕抽不出來**：PGS（hdmv_pgs_subtitle）、VobSub 是圖片，要 OCR 才有文字；ffprobe 看到這類 codec 就直接告知不支援，不要讓 ffmpeg 硬轉報錯。
- **燒錄字幕（hardsub）無解**：字幕已燒進畫面像素，ffprobe 列不到字幕軌（streams 為空）就是燒錄或無字幕，只能 OCR 或語音辨識重做，不屬於抽取管線。

後端端點形狀（Node/Express 範例要點）：
- `GET /api/subtitles/:fileId` → ffprobe 列軌 JSON（index/codec/language/title）
- `GET /api/subtitles/:fileId/:streamIndex.vtt` → 快取命中回檔，否則 ffmpeg 抽取後回 `text/vtt`

前端掛載：Plyr 把 tracks 放進 `player.source.tracks`；Artplayer 用 `subtitle.url` 或 `art.subtitle.switch(url, {type:'vtt'})`。多軌時每軌一個 track，`default: true` 只給一軌。

### 5. 進度記憶與自動連播模式

```js
const PROG_KEY = 'player-progress';
const loadProgress = () => { try { return JSON.parse(localStorage.getItem(PROG_KEY)) || {}; } catch { return {}; } };
function saveProgress(id, sec) {
  const all = loadProgress();
  if (sec > 5) all[id] = Math.floor(sec); else delete all[id];
  localStorage.setItem(PROG_KEY, JSON.stringify(all));
}
```

- 存：`timeupdate` 節流（每 5 秒存一次，不要每次事件都寫 localStorage）；`pause` 與 `beforeunload` 補存。
- 還原：`loadedmetadata` 後才設 `currentTime`；進度 >5 秒且距結尾 >10 秒才續播（接近看完就從頭，避免一點開就結束）。
- 清：`ended` 時清掉該支進度（sec=0 走 delete 分支）。
- 清單 UI 順手顯示「看到 m:ss」標籤，幫使用者找回進度。
- 自動連播：`ended` 事件 + 開關（開關狀態也存 localStorage）；連播切換走同一個 play()，進度還原邏輯自動適用。清單很長時加搜尋框（前端過濾檔名即可，不用後端）。

### 6. 與 Range 串流的搭配

- 播放器只負責 UI；seek、倍速、PiP 都作用在底層 `<video>`，串流品質取決於後端 Range 實作（206、正確的 Content-Range/Content-Length、`Accept-Ranges: bytes`）。
- 倍速是瀏覽器端 `playbackRate`，不需後端配合；PiP 用 `requestPictureInPicture`，iOS Safari 需 `playsinline` 且 PiP 支援有限（iPhone 上 PiP 行為與桌面不同，控制鈕可能不出現，屬平台限制不是 bug）。
- 字幕 `<track>` 的 VTT 檔要同源或 CORS 允許，否則軌道載入失敗但不會報明顯錯誤（字幕靜默不顯示）。

## Pitfalls

- **設 `player.source` 會重置 currentTime**：切換來源後直接設進度會被吃掉，必須在 `loadedmetadata`（或 `canplay`）事件裡還原進度並呼叫 play。
- **tracks 必須跟 source 一起給**：Plyr 切 source 時會重建軌道；先設 source 再另外 append `<track>` 容易被清掉或不生效。字幕軌要晚一點才查到（後端探測慢）時，重設一次含 tracks 的 source 並重新還原進度。
- **mov_text `-c:s copy` 必失敗**：MP4 字幕抽取一律轉碼到 webvtt/srt；只有同格式（SRT 軌→.srt、ASS 軌→.ass）才能 copy。
- **燒錄字幕誤判**：畫面看得到字幕但 ffprobe 無字幕軌 = 燒錄字幕，抽取管線無能為力，先講清楚再談 OCR/ASR，不要讓使用者以為是程式壞掉。
- **ASS 轉 VTT 丟樣式**：位置、字體特效、卡拉OK 逐字效果都會消失；需要原樣 ASS 時改用 Artplayer + jassub，或伺服器端燒錄。
- **keyboard global 與搜尋框衝突**：`global: true` 時在輸入框打字按空白會被攔截播放/暫停；Plyr 預設會避開需要輸入的元素，但自訂全域快捷鍵要自己檢查 `document.activeElement`。
- **iOS 自動播放限制**：`player.play()` 可能被瀏覽器拒絕（回傳 rejected promise），要 `.catch()` 吞掉並讓使用者手動按播放，不要讓未處理的 rejection 噴滿 console。
- **Video.js 版本文件混淆**：v7 與 v10 API 差異極大（options/plugins vs 組件/skin），查文件與範例先確認版本，v7 外掛不能直接用在 v10。
- **Plyr 維護風險**：3.x 長期維護不明朗；新專案若在意長期支援，先評估 Artplayer 或 Video.js v10，Plyr 適合既有/穩定需求。
- **字幕端點安全**：串流與字幕端點都要白名單檢查（登記表/資料夾樹），否則 fileId 可被替換讀取任意檔案；ffmpeg 一律 execFile 陣列參數。
- **快取失效**：字幕 VTT 快取以 fileId+軌 index 為 key；來源檔案被替換（同 id 內容變）時要能清快取，否則字幕對不上。

## Verification

執行測試（2026-12-15，本機 ffmpeg 8.1.2）：

1. 產生帶 mov_text 字幕軌的測試影片（testsrc + sine + SRT 轉 mov_text、語言 zho）：
   `ffmpeg -f lavfi -i testsrc=... -i subs.srt -c:s mov_text test.mp4` 成功。
2. ffprobe 列軌：`streams: [{index: 2, codec_name: "mov_text", tags: {language: "zho"}}]`，與管線預期一致。
3. 抽取轉 VTT：`ffmpeg -i test.mp4 -map 0:s:0 -c:s webvtt out.vtt` 產出有效 WebVTT（`WEBVTT` 檔頭、兩段 cue 時間與文字正確，含中文）。
4. mov_text copy 失敗驗證：`-c:s copy` 出 .srt 報 `Unsupported subtitles codec: mov_text`，證實 Pitfalls 的轉碼要求。
5. 無字幕軌檔案：ffprobe `-select_streams s` 回 0 軌，證實「列不到軌 = 燒錄或無字幕」的判定方式。
6. 專案一致性：Drive 串流專案（Node+Express+Plyr 3.7.8 CDN）的 Plyr 設定與本 skill 範例一致（controls 含 rewind/fast-forward/captions/pip、speed options 0.5–2、seekTime 10、keyboard global、captions active）；後端 `/api/subtitles/:fileId` 與 `/:streamIndex.vtt` 端點以本機 Range 串流 URL 當 ffprobe/ffmpeg 輸入、VTT 落盤快取，與第 4 節管線相同。Range 串流本身實測 206 + 中段 seek 正常（0–1023 與 1MB 處 Range 皆 206）。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
