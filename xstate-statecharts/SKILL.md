---
name: xstate-statecharts
description: Model complex, event-driven logic (game turns, job lifecycles, multi-step flows) as explicit state machines/statecharts with XState v5 — states, events, guards, actions and actors — so illegal transitions are impossible by construction instead of guarded by scattered booleans; includes when to prefer Zustand or TanStack Query instead.
---

# XState 狀態圖（回合與流程狀態機，摘要整理版）

> 技能版本：2026-12-17（初版）｜版本指紋：`617f4a8b`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-17）
- 初版：把 XState 的狀態機/狀態圖/actor 方法整理成空間與遊戲可用的流程建模技能。起因是地產大亨裁判回合、巡檢任務生命週期、藍圖問卷這類「步驟＋分支＋逾時＋中斷」邏輯，目前靠布林旗標與 if 巢狀硬撐，非法狀態（例如未擲骰就買地、已結案又被重跑）要靠人腦記住去擋。

來源（2026-12-17 查證）：
- statelyai/xstate（MIT，30,660 stars，最近 commit 2026-12-16 `3d47cfc2`）https://github.com/statelyai/xstate
- 上游要點：`xstate` 套件零 runtime 相依；以事件驅動、狀態機、狀態圖（SCXML 啟發）與 actor 模型處理複雜邏輯；核心 API 為 `createMachine`／`createActor`，事件只能走機器定義過的轉移，未定義的事件不改變狀態。
安全檢查：只讀 README、LICENSE、package.json 與 docs 文字；核心 package.json 查無 postinstall 等安裝腳本；未執行上游 install/test/npx，未安裝任何上游程式。本技能為方法摘要，導入時先確認空間建置環境可引入 npm 套件並鎖定版本。注意版本線：repo 預設分支 `next` 已是 v6 beta（6.0.0-beta.13，文件安裝指令為 `xstate@beta`）；正式空間用 v5 穩定線（`xstate@^5`），v6 待正式版再評估遷移（上游有 xstate-v5-to-v6 遷移文件）。

## When to Use

- 邏輯有明確「階段」且階段之間有合法/非法轉移時：遊戲回合（擲骰→移動→結算→換人）、對局裁判（等待加入→進行中→結算→結束）、任務生命週期（排隊→執行→完成/失敗/逾時重試）、問卷/精靈流程（步驟間可返回、可中斷續填）。
- 出現「布林旗標爆炸」：isLoading、isError、hasSubmitted、isPaused 互相組合出不可能狀態，或同一事件在不同畫面行為不一致時。
- 需要把流程畫出來給人看、或用模型自動產生測試路徑時（狀態圖可視化、@xstate/test 模型式測試）。
- 與既有技能分工：伺服器資料快取/重抓用 tanstack-query-server-state；單純客戶端共用狀態用 zustand-client-state；本技能只管「事件驅動的流程邏輯」，三者可並存（機器管流程、Query 管資料、Zustand 管 UI 偏好）。

不適用：只有開/關兩態的簡單開關（useState 就夠）；純資料 CRUD 沒有流程分支；需要跨裝置權威仲裁的同步問題本身（那是後端裁判/資料庫交易的工作，狀態機只負責單一權威端內部的轉移合法性）。

## Prerequisites

- 先列事件清單再畫狀態：使用者/系統/計時器會送出哪些事件（擲骰、逾時、斷線、取消），每個事件在每個狀態下應該發生什麼、或明確忽略。
- 區分「狀態」與「資料」：階段是狀態（有限、可列舉）；金額、位置、計數等連續值放 context，不要為每個數值開一個狀態。
- TypeScript 環境用 `setup()` 先宣告 types（context、events、input），讓事件與守衛全程有型別檢查；不要用未型別化的字串事件硬寫。

## Procedure

### 建模
1. 畫狀態圖先於寫程式：初始狀態、每個狀態接受的事件、轉移目標、進入/離開動作。圖上走不通的路徑（死狀態、無出路的等待）先在圖上修掉。
2. 用 `createMachine`（v5 建議經 `setup({ types, actions, guards, actors })` 建立）寫機器：`states` 定義階段，`on` 定義事件轉移，`guard` 擋條件不符的轉移（例如餘額不足不能買地），`assign` 更新 context，`entry`/`exit` 做進入/離開副作用。
3. 非同步工作用 actor 邏輯表達，不要塞進轉移函式：`invoke` 跑 Promise actor（`fromPromise`）、訂閱型用 `fromCallback`/`fromObservable`；子流程用 `spawnChild` 產生子 actor（例如每個玩家一個 actor、裁判機器統籌）。逾時用 `after` 延遲轉移（例如 30 秒未操作自動換人），不要自己 setTimeout 再猜狀態。
4. 並行與歷史：同時進行的子流程用 parallel states（例如「回合進行」與「聊天連線」並行）；中斷後要回到先前子狀態用 history state（例如暫停選單關閉後回原步驟）。
5. 執行：`createActor(machine).start()` 建立實例，`actor.send({ type: '...' })` 送事件，`actor.getSnapshot()` 讀目前狀態與 context；React 端用 `@xstate/react` 的 `useMachine`/`useSelector` 只訂閱需要的切片，避免整棵重渲染。

### 落地到我們的場景
6. 地產大亨裁判：把回合流程做成權威端狀態機（等待擲骰→移動動畫→落地結算→購買/付租決策→換人），所有玩家事件先過機器，未定義轉移直接忽略並記錄，杜絕「沒擲骰先買地」這類非法操作；斷線託管＝事件（PLAYER_DISCONNECTED）轉入託管子狀態，AI 代打走同一組事件。
7. 巡檢/排程任務：任務生命週期機器（queued→running→done/failed/timeout→retry），重試次數與退避放 context＋guard，結束狀態分明（成功/失敗/跳過），報告直接讀 snapshot，不再用旗標拼湊「到底跑完沒」。
8. 問卷/精靈：每一步一個狀態、答案存 context、返回用明確 BACK 事件、送出前用 guard 驗證必填；中斷續填靠持久化 snapshot（`actor.getPersistedSnapshot()` 存檔、還原時以 snapshot 建立 actor），不要自己重建進度。

### 驗證流程本身
9. 模型式測試：用 `@xstate/test` 從機器自動產生路徑覆蓋每個狀態與轉移，斷言每條路徑的最終 snapshot；非法事件測試：對每個狀態送未定義事件，斷言狀態不變。
10. 上線前把狀態圖匯出成圖（Stately 工具或 graph 工具）人工走一遍：每個狀態都有出路、每個等待都有逾時或取消路徑、結束狀態真的結束。

## Pitfalls

- 把資料塞成狀態：狀態數隨數值爆炸（hp_1、hp_2…）。連續值一律 context，狀態只表階段。
- 在轉移裡做副作用：轉移函式必須純粹可預測；網路、計時、寫檔放 entry/exit 動作或 actor，否則測試與還原都會失真。
- 用 v6 beta API 寫正式空間：預設分支文件已是 beta 線（`xstate@beta`）；正式導入鎖 v5，遷移 v6 前先讀上游遷移文件逐項對。
- 機器管太寬：把伺服器快取、表單欄位值也塞進機器，會與 TanStack Query/Zustand 重疊打架。機器只管流程階段與轉移合法性。
- 忽略未定義事件的紀錄：機器預設忽略非法事件是優點，但生產環境要把被忽略的事件記 log，否則玩家操作無反應時無從除錯。
- snapshot 還原不驗版本：持久化 snapshot 跨版本還原前先驗機器版本，舊 snapshot 套新機器可能落在不存在的狀態；版本不符就重置並告知使用者。

## Verification

- 非法轉移測試：對每個狀態送出全部未定義事件，snapshot 狀態不變（自動化斷言通過，非人工宣稱）。
- 路徑覆蓋：@xstate/test 或等價走訪覆蓋每個狀態與每條轉移至少一次，報告附覆蓋清單。
- 逾時路徑實測：等待型狀態在逾時後確實轉移（實跑計時證據），取消/中斷路徑能回到定義的狀態。
- 持久化還原：中途存 snapshot、重建 actor，狀態與 context 與存檔當下一致；版本不符時走重置路徑並有提示。
- 與分工邊界核對：伺服器資料仍由 TanStack Query 管理、機器內無重複快取；量測機器導入前後非法操作攔截次數或 bug 數，附數字。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
