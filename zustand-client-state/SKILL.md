---
name: zustand-client-state
description: Keep React client state in small selector-based stores instead of prop drilling or a heavyweight global store: components subscribe to slices, updates stay outside React when needed, middleware adds persistence/devtools. Use for game state, UI state shared across distant components, or any state that is not server data.
---

# Zustand 客戶端狀態管理（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`cd345a2e`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：pmndrs/zustand https://github.com/pmndrs/zustand （MIT，Poimandres 維護；2026-12-15 查證 59,122 stars、最近 push 2026-12-14、v5.1.0，peer 支援 React >=18）。安全檢查：未執行任何 install/test/npx；package.json 無 install/prepare hooks、零 runtime dependencies；原始碼搜尋 process.env 與 fetch( 皆為 0 筆，不存取憑證、不發網路請求。此為方法摘要，未安裝上游套件；Muse 空間若不能引入套件，照本技能以 useSyncExternalStore 自寫等價的 selector store。

## When to Use

- 狀態被相距很遠的元件共用（遊戲血量/背包、播放器狀態、全域 UI 開關），prop drilling 已失控。
- 高頻更新的狀態（遊戲迴圈、指標位置）需要只重繪訂閱該切片的元件。
- React 元件外也要讀寫狀態（遊戲邏輯、事件處理、非 React 模組）。
- 需要把部分狀態持久化到 localStorage（設定、進度），或接 devtools 除錯。

## Prerequisites

- React >=18（底層用 useSyncExternalStore）。
- 先分清楚：伺服器資料歸 tanstack-query-server-state，不要塞進 client store 手動同步；Zustand 只管客戶端狀態。
- store 依領域切小（player、ui、settings 各一個），不要一個巨型 store 裝全部。

## Procedure

### 1. 一個 store 一個領域，selector 訂閱切片

`create` 定義狀態與 action；元件用 selector 只取需要的欄位（`useStore(s => s.hp)`），該欄位沒變就不重繪。需要多欄位時用 shallow 比對，避免每次回傳新物件造成無限重繪。

### 2. Action 寫在 store 裡，元件只呼叫

狀態變更邏輯集中在 store 的 action 函式，元件不直接 setState 拼湊。複雜更新可用 immer middleware 寫可變式語法、產出不可變結果。

### 3. 元件外存取

`store.getState()` / `store.setState()` / `store.subscribe()` 可在 React 外使用：遊戲迴圈讀玩家狀態、事件系統寫入、測試直接驅動，不需經過元件樹。

### 4. Middleware 按需疊加

- persist：選定欄位存 localStorage，版本號 + migrate 函式處理舊存檔格式（遊戲存檔升級必備）。
- devtools：開發期看狀態變化時間軸。
- subscribeWithSelector：只在特定切片變化時觸發副作用（例如血量歸零觸發結算）。

### 5. 高頻狀態與 React 分離

每幀變化的數值（座標、計時）不要進 React 訂閱路徑造成整樹重繪；存在 vanilla store 或 ref，由 canvas/遊戲迴圈直接讀，React 只訂閱低頻的衍生狀態（分數、階段）。

## Pitfalls

- selector 回傳新物件/新陣列（如 `s => ({ a: s.a })`）會每次都視為變化造成重繪風暴；改用 shallow 或拆成多個 selector。
- 把伺服器資料鏡像進 store 再手動 invalidate，是雙重真相；伺服器狀態交給 Query 層。
- persist 沒設 version/migrate，改欄位後舊存檔會讓畫面壞掉；存檔格式變更必須附遷移與驗證。
- store 切太碎又互相 import 會形成循環依賴；跨 store 協調放在 action 層或事件層，不要在 selector 裡互相讀。
- 在 selector 裡做昂貴計算且不 memo，會在每次 store 變化時重算；衍生計算放 action 或用 memo 包裝。

## Verification

- 改一個欄位時，只有訂閱該欄位的元件重繪（React DevTools profiler 或 render 計數驗證）。
- 元件外呼叫 action 後，畫面正確更新；訂閱者收到通知次數符合預期。
- persist 後重新整理：設定/進度還原；改版號後舊存檔經 migrate 正確載入，不白屏。
- 高頻更新場景量測 frame time，確認 React 重繪沒有拖慢遊戲迴圈，附數字交付。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
