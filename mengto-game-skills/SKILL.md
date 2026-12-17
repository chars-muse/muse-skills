---
name: mengto-game-skills
description: "Use when 用 Three.js 做可玩的瀏覽器 3D 遊戲：等距 ARPG 垂直切片、關卡與戰鬥、敵人怪物 AI、背包、特效音效、QA 與發佈。3D 網頁遊戲開發全流程。"
---

# MengTo 遊戲技能 — 瀏覽器遊戲開發與戰鬥系統

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`b9e62b86`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## 用途（一句話）

- 用 Three.js / 瀏覽器技術做可玩網頁遊戲的工作流：從等距 ARPG 垂直切片、關卡與戰鬥設計、敵人／怪物／AI、背包與回饋，到特效、測試與發佈。

## 何時用

- 要做可玩的瀏覽器遊戲、動作 RPG、第一人稱劍＋法術、元素法術、釣魚／種田／烹飪等生活系統、駕駛小鎮、角色與怪物、遊戲 UI／音效／VFX 時。
- 要先定玩法迴圈與可驗證的垂直切片，而不是先堆美術或特效時。
- 不適用：純網頁設計／落地頁（改用 web-design 技能）、純 3D 渲染場景（改用 3d 技能）、非 Three.js 的原生遊戲引擎專案。

## 開始前先問

- 目標是完整可玩迴圈，還是單一系統（戰鬥／敵人／背包／關卡）？
- 平台：桌機鍵鼠、手機觸控，還是兩者都要？有無減少動態（reduced motion）需求？
- 角色／怪物資產從哪來：程序化、現成模型，還是圖片轉 3D（後者可能需外部服務帳號，見限制）？
- 怎麼證明「可玩」：決定性測試狀態、存檔／讀檔、失敗重試的驗收方式是什麼？

## 核心心智模型

- 先做一個可玩迴圈再擴範圍：標題／選角 → 移動 → 一次遭遇 → 獎勵 → 成長 → 繼續；每片垂直切片都要有可玩路線與決定性測試狀態。
- 內容與執行期狀態分離：職業、裝備、敵人、區域、遭遇、任務用資料驅動合約定義；執行期狀態保持可序列化、可決定性重現。
- 戰鬥是明確的狀態機，不是動畫猜測：每個招式都要寫明前搖（startup）、有效幀（active）、收招（recovery）、取消規則、資源、接觸形狀、傷害／架勢、冷卻與回饋。
- 命中以權威接觸事件為準，不從畫面推斷物理結果；每一次接觸只結算一次（穩定的招式 ID＋目標 ID）；視覺／音效在已結算的模擬事件下游。
- 敵人三層分工：`build-threejs-enemy-systems` 定可攜式敵人內容與執行期編排；`build-game-monster-system` 管單隻怪物的骨架／插槽／碰撞／動畫狀態；`tune-enemy-ai` 決定敵人「要做什麼」（感知、意圖、間距、狀態轉換）。
- 戰鬥設計與遭遇設計分工：`design-action-combat` 定單一戰鬥招式與結果；`design-game-encounters` 把招式組成場地、波次、目標、Boss 階段與獎勵的壓力與節奏。

## 關鍵做法（按系統）

### 垂直切片與架構（build-isometric-arpg）

- 先盤點現有進入點、場景迴圈、內容模型、控制與存檔模型、測試，再定基線；不要從過期分支開始整合。
- 切片順序：移動／相機／碰撞／選取目標／暫停重開 → 一個戰鬥招式＋接觸、傷害、架勢、收招、死亡 → 一隻會預告（telegraph）且可反制的敵人 → 一次獎勵與原子性背包／成長更新 → 一次區域轉換或目標完成。
- 集中管理時間、傷害、冷卻與內容數值，不在各元件重複戰鬥時鐘；裝備、拾取、存檔遷移與重置要原子且冪等；為 Boss 階段、空背包、被打斷動作、存檔遷移等難測狀態提供查詢參數或 fixture。

### 戰鬥（design-action-combat）

- 每個招式寫明前搖、有效窗、收招、取消、資源、接觸形狀、傷害／架勢、冷卻、回饋；預告、危險、接觸、收招在正常相機距離下要看得懂。
- 防禦各有用途：拉開距離、閃避、時機格擋、打斷或資源交換；避免無懲罰招式、收招迴圈、無法避免的傷害與無腦連發；Boss 階段要改變決策壓力，但不推翻已學會的時機。
- 決定性測試：過早／過晚時機、錯誤方向、超出範圍、多目標、被打斷、階段變化、冷卻邊界、暫停／逐幀、換裝、重複輸入；用種子或可查詢的評審場景，不靠長時間通關來測。

### 敵人與遭遇

- 敵人內容合約：原型、招式組、模型／骨架／碰撞／插槽慣例、執行期 hook、 fallback 與 fixture。
- AI 調校要公平、有界、可重現：感知、意圖、導航、間距與攻擊決策；遭遇則排場地、敵人角色、生成節奏、 hazard、目標、Boss 階段、失敗恢復與獎勵。

### 第一人稱劍＋法術（build-first-person-spellblade）

- 先用一條短路線驗證：開闊地走到門口、舉劍、格擋移動中的對手、再從門框旁施法；多數相機、手腕與瞄準錯誤在這條路線上就會現形。
- 玩法用世界空間姿態，另用手部相機做構圖：先渲染世界、清深度再畫手部、保留顏色緩衝；光向、曝光、霧色與玩家處一致；武器靠近固體表面時要收回。
- 握把以實際模型校準：標掌跟、食指／小指指節、虎口，在掌墊間放握把插槽；量肩到肘、肘到腕的綁定姿態長度，用雙骨 IK（每臂獨立求解器＋自然肘側極點）求解，扭轉分攤到前臂。
- 每隻手每個動作只有一個姿態擁有者；雙手招式在釋放標記前保留雙手；取消的前搖不產生投射物；火花、音效、後座綁定在已確認的接觸點。
- 瞄準：先從玩法相機經準星 raycast 找意圖點（落空用有限距離），再從物理手部插槽掃向該點；先解近牆；若 viewmodel 視野角不同，前段樣本對齊渲染手掌、再收斂到世界軌跡，全程用世界軌跡做碰撞。

### 元素法術（build-elemental-spells，game-combat）

- 一次施法給 ID、元素、釋放標記、射程與效果壽命；在遊戲選定的動作點扣費與冷卻，釋放只消耗一次；取消、死亡、換場景時清掉待處理標記。
- 瞄準先看玩家視線，再從物理施法原點測路徑；移動投射物從上一模擬位置掃到下一位置、取最早固體命中，含跨 tick 的移動受擊體；撞牆即在該處結束。
- 發佈接觸事件（施法 ID、目標／表面、位置、法線、模擬時間），傷害、表面反應、命中音效與 VFX 都消費該事件；每目標每施法只計直接命中一次，持續燃燒另給有界的 tick 排程。
- 元素剪影要不同：火是緊湊熱核＋撕裂橘殼、拖慢餘燼；雷是實際接觸錨點間的細白絲＋淡藍暈、每放電只播一次形狀、延遲沿同路徑再擊；霜是窄面刻面碎片、亮前緣、深藍核心、短冷氣尾跡，命中後向外碎裂並在表面蔓延霜。
- 連鎖閃電：從上一個命中點搜下一個目標、有界跳躍半徑、測視線、記錄已訪 ID；裝飾分支不造成傷害；延遲跳躍要在放電時重查存活、距離與遮擋。

### 生活系統：釣魚／種田／烹飪（Bellwater）

- 釣魚：從一處岸邊、兩種魚、一個值得做的決策開始；狀態機 `idle → approach → cast → wait → bite → land → decide`，同一控制器管整段；每條魚有穩定 ID（與渲染實例分開）；咬鉤反應窗以「有效遊玩秒數」計，暫停時凍結；收穫時一次提交魚種、長度、個人最佳、獎勵與廚房轉交，籃子、魚的冷卻、圖鑑與獎勵一起提交。
- 種田／烹飪（僅讀了目錄層級的技能說明，未逐一讀全文）：按季節種作物與果樹、澆水、親手收穫；把食材做成影響村民工作速率的餐點；收穫與烹飪之間用預留槽位交接，廚房滿了就讓決策保持開啟。

### 玩家系統與回饋

- 背包（build-game-inventory）：一份有型別、可序列化的物品定義作唯一真相；拾取、裝備、卸下、交換、拖放、消耗、販售都當交易：先驗證來源所有權與目的地合法性，算出完整下一狀態，一次提交或原樣拒絕，提交有效後才持久化；絕不在確認合法目的地前移除物品；保留交換中的物品身份，防止重複註冊效果。
- VFX／音效回饋：效果要可讀、有界、物件池化、支援減少動態；音效把玩家意圖與戰鬥狀態連到有優先級、無障礙、瀏覽器安全的提示音。
- 遊戲內更新日誌（build-game-changelog）：版本連續、附可存取的發佈總帳。

### 角色與資產

- 角色模型（game-dev-character-model）：從描述或參考圖做寫實、可擺姿勢的綁定角色：A-pose 概念圖 → 圖片轉 3D → 綁定 → 按方向擺姿勢 → 展示間燈光 → 無頭截圖與檢查，產出帶貼圖的綁定 GLB。
- 角色定稿（character-turnaround-sheet）：先做簡報、情緒板、定稿表與正反面視圖，再餵給圖片轉 3D；圖片轉綁定角色（image-to-rigged-character）比較生成式（Tripo H3.5）與 Smart Mesh，綁定後在 Three.js 播放待機／走／跑並交叉淡入。
- 資產整合（build-hybrid-game-assets）：依執行期表現選擇匯入／程序化／生成／2D 資產，保留來源、比例、插槽、碰撞與預算；審查資產（build-vesperfall-review-assets）把透明目錄 PNG 與真實即時模型預覽配對，附來源、落地與決定性審查路線。
- 駕駛與世界（Tideworks，僅讀了目錄層級說明）：沿駕駛路線排日本港口小鎮、電車街市集與山丘寺廟；程序化 3D 車隊（量測車身段）、復古未來港口／城市、車庫改裝（烤漆與輪圈、每輛車存一套改裝並帶上路）。

### 戰鬥動畫與技能特效（game-combat）

- 戰鬥動畫（game-dev-combat-animation）：按數字寫標準（肘屈 10–152°、出招臂中段 80% 至少彎 20°、腕彎 ≤50°／轉 ≤45°、前臂與上臂扭轉各 ≤52°、抬臂 ≤105°、皮膚拉伸最差 1% ≤2×／擠壓 ≤3×、手永遠有姿態），逐幀在真實網格上量測，雙盲評審（取低分）＋盲測 A/B，核對全解析度畫面後才改。
- 技能打磨（game-dev-combat-skill-polish）：以 0–10 雙盲評分（可讀性：辨識、時機、身體、效果、反應；美術：細節質感、光、動態軌跡、打擊感、美術方向，對照 Diablo IV 等參考），用定格時鐘拍攝真實施法、做接觸時間條與特寫，先補最失分的項；結果要在招式／投射物／波浪抵達時才落地，不要在點擊瞬間。
- 四系技能 VFX（各有可重用 Three.js 模組＋五段演示＋評分卡）：雷電／能量（lightning-energy-skill-vfx：階梯先導、風暴雲能量球、地面沿裂縫爬行、折射氣浪、衝擊幀，閃光上限每秒 3 次）、火／煙（fire-smoke-skill-vfx：射線行進火焰、火牆與火龍捲、只被火照亮的炭煙、冷卻成灰的餘燼、熱霾）、水／水晶（water-crystal-skill-vfx：折射水球、珠串水流、鞭擊水浪、漣漪與雨、光線追蹤石英生長共振碎裂、鏡面潮池）、冰／霜（ice-frost-skill-vfx：CPU 生長樹枝狀霜、光線追蹤冰刺迸裂碎落、低霧堤、暴雪柱、閃爍雪地）。注意：這些 VFX 技能的盲評分數多在 5–6/10，未達 8/10，評分卡有寫明差距。

### 效能、測試、發佈

- 效能（optimize-threejs-games）：在代表性遭遇上量幀時間、draw call、記憶體與品質再動手，不犧牲操作與戰鬥可讀性。
- 測試（test-playable-web-games）：決定性測試＋短程真實遊玩，綠色建置不等於玩法證明；測 launch、新遊戲、控制、核心動作、遭遇、獎勵、背包／成長、存檔／繼續、失敗重試、暫停、設定、完成；加桌機鍵鼠、觸控直／橫、減少動態等裝置變體；用可種子化 fixture／除錯路由／查詢參數直測 Boss 階段、背包配置、存檔遷移、低血量等狀態；記錄重現步驟、預期與實際、嚴重度、裝置／視口與最短證據；測完關掉閒置瀏覽器頁面、開發伺服器與基準。
- 發佈（ship-web-games）：發佈一個已驗證的確切提交，並在生產環境獨立回讀驗證，與本機就緒分開證明。

## 常見陷阱

- 先堆系統再做可玩切片：第二個系統要在前一個有玩法證據、自動化覆蓋與穩定存檔路徑後才加。
- 用動畫驅動命中判定，或從畫面推斷物理結果。
- 戰鬥時鐘散落在各元件；裝備／拾取／存檔不是原子提交，導致丟失或複製物品。
- 敵人、怪物、AI 三層職責混在一起；戰鬥招式與遭遇編排混在一起。
- 閃光／衝擊幀無上限（VFX 技能上限：每秒最多 3 次閃光）；忽略減少動態模式。
- 圖片轉 3D 的角色未經綁定與姿態檢查就直接進遊戲；概念圖與即時模型預覽不一致。
- 只看建置通過就當作可玩證明；沒測存檔遷移、失敗重試與觸控。

## 延伸參考（上游連結，非本地檔案）

- 倉庫：https://github.com/MengTo/Skills
- 遊戲開發目錄：https://github.com/MengTo/Skills/blob/main/agent-skills/game-development/README.md
- 戰鬥目錄：https://github.com/MengTo/Skills/blob/main/agent-skills/game-combat/README.md
- Three.js 官方文件：https://threejs.org/docs/

## 來源與限制

- 來源：MengTo/Skills（Design+Code 創辦人 Meng To 整理），MIT 授權；倉庫 https://github.com/MengTo/Skills ，本次讀取的提交為 `05c9baf082f31086c43b7d1d4824bba89c2974b4`（2026-12-10 讀取時）。
- 本檔是自行整理的簡潔摘要版，非逐字抄錄原文；原文 SKILL.md、demo/index.html、PROMPT.md、assets、references、scripts、templates 均未複製到本機。
- 本次學的遊戲模組（以 `agent-skills/game-development/` 與 `agent-skills/game-combat/` 兩類為範圍；README 稱遊戲開發 42 個、戰鬥 7 個，共 49 個）：
  - **戰鬥 7 個，全數列出**：`build-elemental-spells`、`game-dev-combat-animation`、`game-dev-combat-skill-polish`、`fire-smoke-skill-vfx`、`ice-frost-skill-vfx`、`lightning-energy-skill-vfx`、`water-crystal-skill-vfx`。
  - **遊戲開發，已核對 slug 的**：`build-isometric-arpg`、`author-game-levels`、`build-game-map-editor`、`build-game-camera-controls`、`build-mobile-threejs-games`、`build-ultra-realistic-game-interiors`、`design-action-combat`、`build-threejs-enemy-systems`、`build-game-monster-system`、`tune-enemy-ai`、`design-game-encounters`、`build-game-inventory`、`create-game-vfx`、`build-game-audio-feedback`、`build-game-changelog`、`build-point-cloud-scan`、`build-lens-raindrops`、`build-3d-character-selector`、`game-dev-character-model`、`build-rigged-game-assets`、`build-hybrid-game-assets`、`build-vesperfall-review-assets`、`optimize-threejs-games`、`test-playable-web-games`、`ship-web-games`、`build-first-person-spellblade`、`build-wayfinder-hud`、`character-turnaround-sheet`、`image-to-rigged-character`、`build-game-fishing`。
  - **遊戲開發，目錄有提及、但本次未逐一核對 slug／未讀全文的**：Bellwater 的種田與烹飪、3D 建築、玻璃遊戲 UI、遊戲音效、3D 地形貼圖、3D 建造動畫、圖片轉 3D 角色、程序化 3D 車輛、復古 3D 世界、日本駕駛小鎮、客製車庫。這些只按目錄說明摘要，未確認其確切資料夾名與全文細節，需要時請先到上游目錄核對再用。
- **未學的模組**：`agent-skills/web-design/threejs/`（之前已另學為 `mengto-threejs`，本次不重複）；`agent-skills/3d/` 下 41 個 3D 渲染技能；`agent-skills/codex/`（含 `implement-fog-of-war`，雖與遊戲相關但屬 Codex 工作流類）、`illustration/`、`media/`、`video-editing/`、`ui/`、`workflow/` 等其他類別；以及遊戲開發類中上述未逐一核對的 Bellwater／Tideworks 子項全文。
- 逐字讀過全文的 SKILL.md（抽樣 7 篇）：`build-isometric-arpg`、`design-action-combat`、`test-playable-web-games`、`build-game-fishing`、`build-first-person-spellblade`、`build-elemental-spells`、`build-game-inventory`；其餘遊戲模組以兩份類別 README（game-development、game-combat）與倉庫 README 的描述為依據，未逐篇讀全文。
- 需要外部服務／帳號的可能項目（未驗證、未使用）：`image-to-rigged-character`、`image-to-3d-character`、`game-dev-character-model` 涉及 Tripo（H3.5）／Smart Mesh 等圖片轉 3D 服務，通常需要帳號或 API key；`game-dev-combat-skill-polish` 的盲評流程提到用子代理評審，無需外部 key，但其拍攝腳本需本機 headless Chrome 與專案自備的評審 hook。未把任何 key 寫入本技能。
- 限制：只讀了公開 GitHub 頁面文字，未執行安裝或測試腳本、未 git clone、未實際跑過任何 demo 或範例；demo/index.html、PROMPT.md、assets、scripts、templates、references 均未複製，使用時需自行到上游取用並對照當下版本；Four 系 VFX 技能的盲評分數未達 8/10，見上文。

## 安全檢查（2026-12-11）

- 已讀：倉庫 README（含目錄結構與 Current library）、`agent-skills/game-development/README.md` 全文、`agent-skills/game-combat/README.md` 前 260 行（含 7 個戰鬥技能的完整說明）、上述 7 篇 SKILL.md 全文。
- 抽樣內容皆為 Three.js／瀏覽器遊戲的流程教學（Markdown 工作流、數值規則、測試方法），未見要求密碼、API key、token，未見把使用者資料傳到外部服務，未見可疑下載／執行指令。
- 注意但未採納的項目：`game-dev-combat-animation` 提到 `scripts/install.sh` 會把工具複製進專案的 `.dream-loop/moves/`，`game-dev-combat-skill-polish` 的腳本使用環境變數（`HOOK`、`PAGE`、`READY`、`SETTINGS_KEY`、`CHROME`）與 headless Chrome CDP 拍攝；這些腳本未複製、未執行，僅在摘要中說明用途。`SETTINGS_KEY` 是本機拍攝設定用的環境變數名，不是外部服務憑證，但使用前請自行核對上游腳本。
- 結論：安全，可學習；不含任何憑證，執行面（demo／腳本／外部 3D 服務）需使用時再個別核對。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
