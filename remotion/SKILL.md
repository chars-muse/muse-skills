---
name: remotion
description: "Use when 用 React 做影片、渲染 MP4 或做程式化動畫影片：Remotion 以 frame 驅動 React 元件算繪影片，含字幕、音訊、時間控制與 Studio 預覽。React 影片、影片渲染、MP4。"
---

# Remotion

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`ce627c9d`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## 是什麼

Remotion 是一個用 React 寫影片的框架：影片內容就是 React 元件，動畫由影格編號（frame）驅動，最後透過內建瀏覽器算繪成 MP4、靜幀或可編輯的時間軸檔案。

這個技能是 Remotion 官方維護的 Agent Skills 合集（共 13 個子技能），教 AI 代理人依照官方最佳實踐在 Remotion 專案裡工作。適用對象包括 Claude Code、Codex、Cursor、Kimi Code、OpenCode 等代理人工具。

## 子技能總覽（路由器：remotion-best-practices）

不確定用哪一個時，先用 `remotion-best-practices`，它會把任務分派給正確的子技能。

| 子技能 | 用途 |
| --- | --- |
| remotion-best-practices | 總路由器，涵蓋其他所有技能 |
| remotion-create | 建立新專案或新 composition |
| remotion-markup | 寫 React 標記：composition、動畫、排版、媒體、特效、音訊、字體、時間控制 |
| remotion-studio | 開 Studio 預覽影片 |
| remotion-render | 算繪影片、靜幀，或匯出 OpenTimelineIO 時間軸 |
| remotion-maps | 地圖動畫：靜態地圖、路線與標記動畫、Mapbox / MapLibre / MapTiler、GeoJSON、CesiumJS 3D 飛行 |
| remotion-elements | 從 Element 元件庫找、安裝、使用可重複利用的影片元件 |
| remotion-captions | 字幕與上字幕指引 |
| remotion-saas | 把 Remotion 做成 SaaS / 自動化應用的架構指引（Player、Lambda、Vercel、Cloudflare、Express、客戶端算繪） |
| remotion-interactivity | 讓程式碼在 Studio 裡可點選、可編輯 |
| remotion-docs | 查 Remotion 官方文件、把任意文件頁取回成 Markdown |
| remotion-license | 授權資訊、常見問題、條款 |
| remotion-upgrade | 升級 Remotion、相關套件、相容的 Mediabunny 套件與已安裝的技能 |
| remotion-multimedia | 瀏覽器端多媒體處理（Mediabunny）：取得影音詮釋資料、裁剪等 |

## 安裝技能（只記錄文件寫法，實際安裝前請使用者確認）

在已有 Remotion 的專案裡：

```bash
npx remotion skills add
```

專案尚未安裝 Remotion 時，改用 skills CLI 或 GitHub CLI：

```bash
npx skills add remotion-dev/skills
gh skill install remotion-dev/skills
```

新建專案時一次帶入全部技能：

```bash
npx create-video@latest --skills
```

## 工作流程

### 1. 建立新專案

先檢查目前資料夾（含隱藏檔）再決定落點；空資料夾可直接建立，非空資料夾應建到新的子資料夾。需要 Node.js 與 Git；`create-video` 會順便安裝相依套件，若安裝出錯再於專案內跑 `npm i`。

```bash
# 空資料夾
npx create-video@latest --yes --blank --no-tailwind .
# 非空資料夾：建到子資料夾 my-video（換成合適名稱）
npx create-video@latest --yes --blank --no-tailwind my-video
cd my-video
```

注意：不要把 `.env`、`.git` 這類有意義的隱藏檔當成可丟棄的系統檔案刪掉；只有 `.DS_Store` 這類系統詮釋資料可先清掉。

### 2. 先開預覽再寫影片

專案能跑之後、動手寫 composition 之前，先開 Remotion Studio，讓使用者能即時看到變化並指揮方向；工作期間保持 Studio 開著。

```bash
npx remotion studio            # 自動開瀏覽器
npx remotion studio --no-open  # 只印出網址，由代理人在內建瀏覽器開該網址並確認載入
```

可用旗標：`--log=<error|warn|info|verbose>`、`--port=<number>`、`--force-new`。特定 composition 的網址形如 `http://localhost:3000/<composition-id>`。

### 3. 寫 React 標記（重點規則）

- 動畫一律用 `useCurrentFrame()` 搭配 `interpolate()` 驅動；CSS `transition` / `animation` 與 Tailwind 動畫 class 在算繪時不會正確運作，要改寫掉。
- `useCurrentFrame()` 只放在真正需要影格的最小元件裡，避免整個 composition 每幀重算；秒數換算一律用 `useVideoConfig()` 拿到的 `fps`。
- 插值呼叫寫在 `style` prop 內 inline，方便 Studio 編輯；動畫屬性優先用 `scale`、`translate`、`rotate` 等獨立屬性，少用 `transform` 字串。
- 時間曲線可用 `Easing.bezier()`、`Easing.spring()`；scale 動畫建議加 `output: 'perceptual-scale'`。
- 素材放專案根目錄的 `public/`，用 `staticFile()` 引用；也可直接傳遠端 URL。
- 影音用 `@remotion/media` 的 `<Video>` / `<Audio>`；圖片用 `<CanvasImage>`；動態 GIF / APNG / WebP / AVIF 用 `<AnimatedImage>`（非 Chrome 環境可用 `@remotion/gif`）。
- 視覺特效優先用 `@remotion/effects` 的內建效果並掛在支援 `effects` 的元件上（例如 `<Video>`、`<Img>`、`<CanvasImage>`、形狀元件等）；一般 HTML 元素不直接支援，要包進 `<HtmlInCanvas>` 再掛效果。效果種類涵蓋色彩校正、模糊與拖影、光影、變形、紋理、邊緣、像素化與轉場。
- 字體建議用 Google Fonts；本地字體、Lottie、3D（Three.js / React Three Fiber）、音訊視覺化、去背（video matting）、轉場、動態模糊、裁剪、字幕等，各有對應的細節文件，動手前先查 `remotion-docs`。
- 多片段時間軸：每個要獨立編輯的片段給自己一個 JSX 節點；多場景影片、連動 composition、參數化影片（Zod schema）各有專門寫法，寫之前先讀對應指引。
- 新寫的標記預設要在 Studio 可編輯；遵循 `remotion-interactivity` 的做法。
- 新增套件用 `npx remotion add <套件>`，讓它裝對版本（適用 `@remotion/*`、mediabunny、`zod`、`@huggingface/transformers`）。

### 4. 算繪（只在使用者明確要求時）

只有使用者明確說要算繪、匯出或要 MP4 時才跑算繪；預覽介面本身也有較直覺的算繪入口，可優先考慮。

```bash
npx remotion compositions                              # 列出 composition ID
npx remotion render [composition-id] out/video.mp4     # 一定要帶 composition ID
npx remotion render [composition-id] out/video.mp4 --props='{"title": "Hello"}'
npx remotion render [composition-id] out/video.mp4 --props=./props.json
npx remotion still                                     # 算繪靜幀
npx remotion render [composition-id] out/frames --frames=0,30,90 --image-format=png
```

- 用 Remotion 內建瀏覽器算繪，不要自行指定其他瀏覽器，除非使用者明確要求。
- 公司授權需求者算繪時要帶自己的授權 key：`--license-key=YOUR_API_KEY`；符合免費授權資格者改傳 `free-license`；只有手上有 key 時才帶這個參數，空值無效。測試算繪可加 `--is-production=false`，避免被計費。
- 要交給 DaVinci Resolve、Premiere 等剪輯軟體的可編輯時間軸時，匯出 OpenTimelineIO；一般影片與靜幀不需要走這條路。

### 5. 部署 Studio

使用者要求把 Studio 託管或用網址分享時，在專案根目錄跑 `bunx remotion bundle`（npm 用 `npx remotion bundle`），把產出的 `build/` 目錄發佈到靜態主機。Vercel、Netlify、GitHub Pages 的具體設定見官方文件。

## 注意事項

- 不要覆寫使用者在對話之外對程式碼做的修改；發現意料之外的變動時，先假設是故意的或向使用者確認。
- 專案版本（本次讀取時）：各子技能標示為 4.0.549；實際使用前以官方文件為準，API 與指令可能隨版本變動，動手前用 `remotion-docs` 查最新文件。
- 授權：Remotion 框架本身採自有授權（個人、非營利、3 人以下公司免費，較大公司需公司授權），與一般開源授權不同；本技能倉庫頁面未見 LICENSE 檔，授權狀態見 skill.yaml。商業使用前請先讀 `remotion-license` 子技能與官方授權頁。
- 需要額外 key 的情況：只有公司授權算繪才需要授權 key；免費授權資格者用 `free-license`。地圖子技能若用 Mapbox / MapTiler 等服務，可能另需該服務的 key（依各服務規定）。
- 本技能只做文字整理，未實際安裝、建立專案或算繪驗證；指令皆為文件記載，未在本機跑過。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
