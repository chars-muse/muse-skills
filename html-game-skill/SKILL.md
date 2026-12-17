---
name: html-game-skill
description: "Use when 要做極簡 2D 瀏覽器遊戲、canvas game 或 HTML game：原生 HTML/CSS/JavaScript 與 Canvas API、零執行期依賴、單一自包含 HTML 檔。3D 或多人連線遊戲不適用。"
---

# HTML Game Skill — 極簡 2D 瀏覽器遊戲（摘要版）

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`290b5a3d`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


> 來源：https://github.com/kawaicutout/html-game-skill（作者 kawaicutout，預設分支 master，2026-12-11 讀取時 commit `023da8f`，repo 僅 1 個 commit、0 stars）
> 本檔是自行整理的簡潔摘要，不是原文逐字抄錄。原文 SKILL.md 全文約 1320 行、另有 INSTALL.md、範本與 `references/troubleshooting.md`，需要細節時回來源 repo 閱讀。
> 授權：來源 repo 未附 LICENSE 檔案，README / SKILL.md / INSTALL.md 內也未聲明授權條款，**授權不明**。只把本摘要當作設計方法參考；如要直接複製上游範本程式碼或散布其產出前，先確認授權。

## 用途

用原生 HTML、CSS、JavaScript 與 Canvas API 做極簡 2D 瀏覽器遊戲，**遊戲本體零執行期依賴**，產出為單一自包含 HTML 檔（不需伺服器，`file://` 就能開、可直接上傳到任何靜態空間）。適用：瀏覽器小遊戲、Canvas 互動 demo、像素風遊戲。

## 何時用

- 使用者要做「遊戲」「canvas game」「browser game」「HTML game」「2D game」時。
- 不適用：3D 遊戲（改用 threejs 系列技能）、需要多人連線／後端／帳號的遊戲（本技能不覆蓋伺服器與連線）。

## 核心原則

- **零執行期依賴**：遊戲程式碼不用任何 npm 套件；只有建置工具可用依賴（esbuild）。
- **小檔案**：每個檔案 < 150 行、理想 < 100 行；按領域拆分（`ui-menu.js`、`audio-sfx.js`…），不要一個大檔。
- **純函式**：遊戲邏輯是 `update(state, inputs, dt) → newState`，無副作用、不碰 DOM。
- **不可變狀態**：狀態是單一純物件（plain object），更新前先複製（`cloneState`），絕不在原地修改。
- **純資料實體**：實體是型別化的純物件，不用 class、`new`、`this`、繼承。
- **ES 模組**：src 檔案之間用 `import` / `export`；建置工具再打包。
- **不准瀏覽器彈窗**：不用 `alert()` / `confirm()` / `prompt()` / `Notification.requestPermission()`，訊息一律用遊戲內 UI 顯示。

## 專案結構（上游慣例）

```
game-project/
├── index.html        # 含 canvas 與 UI 覆層的殼
├── style.css         # 最小樣式（字體、版面、各畫面）
├── src/
│   ├── main.js       # 進入點：啟動、遊戲迴圈、接線
│   ├── state.js      # 純狀態工廠 createState() / cloneState()
│   ├── entities.js   # 實體工廠（純資料物件）
│   ├── update.js     # 純更新函式
│   ├── render.js     # Canvas 繪製（讀狀態 → 繪圖呼叫）
│   ├── input.js      # 輸入（可輪詢的按鍵狀態）
│   └── hud.js        # 純格式化輔助
├── data/config.json  # 玩法調校常數（關卡、敵人、速度、顏色）
├── docs/             # 路線圖、設計筆記、changelog
├── assets/           # 圖片、音效（要用需先取得同意）
├── .tmp/             # 暫存／測試／session 資料，git-ignored、可隨意刪
└── dist/index.html   # 建置出的單一檔案成品
```

## 遊戲迴圈

- 用 `requestAnimationFrame` + delta time，**絕不用 `setInterval` / `setTimeout` 做遊戲更新**。
- `dt = (timestamp - lastTime) / 1000`，並封頂 `Math.min(dt, 0.05)`（約 50ms），避免切換分頁回來後時間暴衝。
- 每幀流程：`state = update(state, input.poll(), cappedDt)` → `render(state)`。迴圈只更新資料、讓 `render()` 畫，不要在迴圈裡重建畫面。

## 狀態與更新

- 狀態是單一純物件，例如 `{ phase: 'menu' | 'playing' | 'gameover', score, entities: [], spawnTimer }`。
- 不要用模組層級的可變全域變數（如 `let lives = 3`）、不要把 DOM 參照存進狀態（放 renderer 的 closure）。
- `update()` 只讀輸入快照與狀態、回傳新狀態；每幀過濾掉已收集／已出界的實體，避免實體無限累積。

## 渲染

- `render(state)` 只讀狀態畫 Canvas，不每幀重建 DOM。
- DOM 參照在初始化時快取一次；HUD 只改 `textContent` / `className` / `style`。
- **絕對不要**在遊戲迴圈用 `innerHTML`、每幀新增／移除子元素、每幀重建 HUD——會破壞焦點、中斷輸入、造成版面抖動。
- 畫面切換用 CSS class 顯示／隱藏預先寫在 HTML 裡的各畫面（menu / game over 等），不要在遊戲中建立或銷毀畫面元素。
- HiDPI：canvas 依 `devicePixelRatio` 縮放，否則會糊。

## 輸入（輪詢式，鍵盤＋觸控＋手把同一 API）

- 事件只負責記錄，遊戲迴圈每幀呼叫一次 `poll()` 拿快照 `{ keys, touch, gamepad }`，避免事件與迴圈競態。
- 鍵盤：`keydown`/`keyup` 維護一個 `Set`；方向鍵／空白／Enter 要 `preventDefault()`；視窗失焦（`blur`）時清空按鍵與觸控，避免卡鍵。
- 觸控：**不要瞬移到觸點**，把觸點存為 `touchTarget`，每幀用指數緩動靠近：`factor = 1 - Math.exp(-touchLerpSpeed * dt)`（速度 6–8 較自然，放 `config.json` 調）。按住拖曳時目標持續更新，玩家會平滑滑動。
- 手把：每幀 `navigator.getGamepads()[0]` 輪詢，無手把回傳 `null`，不需事件監聽。
- 觸控 CSS：`body { touch-action: none; user-select: none; -webkit-touch-callout: none; }`，`touchmove` 要 `preventDefault()` 以免捲動頁面。

## 畫面與 UI

- 遊戲預設佔滿整個瀏覽器視窗：`html, body { width: 100%; height: 100%; overflow: hidden; }`，canvas `width/height: 100%`，監聽 `resize`／方向改變同步尺寸；固定解析度（如 320×240 復古）時在 `config.canvas` 設 `mode: "fixed"` 加寬高，CSS 再縮放。
- 所有可互動元素都要能被鍵盤／手把觸及：原生 `<button>` / `<a>` / `<input>` 本來就可聚焦；自訂控制加 `tabindex="0"`，方向鍵在選單內循環聚焦、Enter／Space 啟動；暫時無效的項目用 `disabled` 而不是從 DOM 移除（移除會破壞聚焦順序）。
- 安全區：HUD 用 `env(safe-area-inset-*)` 避開瀏海／圓角，例如 `top: max(12px, env(safe-area-inset-top, 12px))`。
- 手機按鈕要有足夠點擊區（建議 `min-width: 200px` 或至少 10px / 2vw padding）；文字不要小於 `1rem`（16px），用 `clamp()` 做流暢縮放，如 `.hud-score { font-size: clamp(16px, 3vw, 24px); }`。
- 視覺精修（動畫選單、主題、響應式版面）可搭配已有的 **frontend-design** 技能；SVG 圖示／HUD 圖形上游建議用 `svg-creator` 技能（本環境未收錄）。

## 資料檔（JSON）

- 關卡、敵人生成表、武器數值、調校常數放 `data/*.json`（如 `config.json`：`canvas`、`gameplay`、`colors`），不要把魔術數字散在 JS 裡。
- 用 ES 模組語法 `import config from '../data/config.json'`；esbuild 打包時會把 JSON 內聯進成品，執行期不需 `fetch()`。
- 注意：原生瀏覽器 ESM 尚未全面支援 import JSON，**改完原始檔一定要先建置再開成品來跑**，不要直接開未打包的檔案。

## 建置（上游工具鏈，未在本機執行／驗證）

- 上游做法：`router.sh` / `router.bat` 呼叫 `scripts/build.ts`，用 esbuild 把 JS 打包、把 CSS 內聯成 `<style>`、把 JS 注入為單一 `<script>`，再壓縮 HTML，輸出 `dist/index.html`（壓縮版）與 `dist/index-dev.html`（可讀版）。產出不需伺服器。
- 上游腳手架：`router.sh init my-game` 會產生上述結構與一個可玩範本（收集光球、躲避障礙），含引用本技能的專案 README。
- **本環境的建議做法**：不要為了用這套工具而盲目跑上游腳本。`router.sh` / `build.ts` / `init.ts` 尚未逐行審查，且建置要 Node.js ≥ 18 並以 `npx` 取得 esbuild 與 ts-node（見 skill.yaml 的限制）。若只需要單一 HTML 成品，優先直接手寫單一 HTML 檔（符合本環境 artifact／TWICELAND 遊戲已用的做法）；真的要用上游建置流程時，先讀 `router.sh`、`scripts/build.ts`、`scripts/init.ts` 再決定。

## 大型素材與 sidecar 檔

- 預設全部內聯。大圖、音軌、影片內聯不划算時，可放 `dist/` 旁邊用相對路徑引用，但 sidecar 檔在 `file://` 下常被瀏覽器擋 `fetch()`，**需伺服器託管才可靠**；未經使用者明確同意用伺服器託管前，不要加 sidecar 檔。

## 常見陷阱檢查表

| 陷阱 | 解法 |
| --- | --- |
| 每幀重建 DOM（如迴圈裡用 `innerHTML`） | 快取參照，只改 `textContent` / `classList` |
| 切換分頁後 dt 暴衝 | `Math.min(dt, 0.05)` |
| 視窗失焦後卡鍵 | `blur` 時清空按鍵 |
| 分頁隱藏時遊戲繼續跑 | Page Visibility API 暫停 |
| HiDPI 模糊 | 依 `devicePixelRatio` 縮放 canvas |
| 點一下玩家就瞬移 | 朝 `touchTarget` 緩動，不要瞬移 |
| 拖曳時頁面捲動 | `touch-action: none`＋`touchmove` 攔截 |
| 手機按鈕難點 | 足夠的點擊區、`clamp()` 內距 |
| 長按選取文字 | body 加 `user-select: none` |
| 內容被瀏海遮住 | `env(safe-area-inset-*)` |
| 實體無限累積 | 每幀過濾死亡實體 |
| 可變狀態造成難查的 bug | 更新前 `cloneState()` |
| 輸入事件與迴圈競態 | 輪詢快照，不要在 update 讀事件 |
| 用 `setInterval` 當迴圈 | `requestAnimationFrame`＋dt |
| 初始化程式碼寫在迴圈裡 | 全部設定在第一次 `requestAnimationFrame` 前跑完 |
| 監聽器未清理造成洩漏 | `attach()` 回傳清理函式 |

## Canvas vs SVG

| 渲染 | 適合 |
| --- | --- |
| Canvas 2D | 大量移動物件、粒子、像素風、即時模擬 |
| SVG | UI、圖示、HUD、靜態或慢速變化的圖形 |

## 出貨前檢查清單

- 已建置，`dist/index.html` 可正常開啟；桌面與手機瀏覽器／觸控都測過。
- 分頁隱藏會暫停；失焦後無卡鍵；拖曳不捲頁；canvas 滿版且隨縮放／轉向反應；HiDPI 清晰。
- 按鈕點擊區足夠；已顧及安全區；幀率穩定（無 DOM 抖動）；全部素材已內聯、無外部網路請求；主控台無錯誤或警告。
- 自己無法驗證視覺時，寫出明確的手動測試步驟給使用者，不要聲稱版面正確；自動化測試逾時或不穩定時，請人手動測試，不要一直重跑自動化。

## 已知限制（見 skill.yaml）

- 本摘要只根據 README、SKILL.md、INSTALL.md 的公開頁面文字整理；`router.sh`、`router.bat`、`scripts/build.ts`、`scripts/init.ts`、範本檔、`references/troubleshooting.md` 都**沒有複製、沒有逐行審查、沒有執行**。
- 上游 repo 沒有 LICENSE，授權不明；repo 僅 1 commit、0 stars，成熟度低。
- 需要 Node.js ≥ 18 與 npx 取得 esbuild／ts-node 才能用上游建置流程；遊戲本體本身不需要。
- 深入的音訊、輸入、全螢幕、canvas 與初始化順序問題在上游 `references/troubleshooting.md`，本摘要未收錄。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
