---
name: rotjs-roguelike-toolkit
description: Generate roguelike dungeon content with rot.js algorithms — seeded RNG, map generators (cellular, digger, BSP-style, mazes), shadowcasting field-of-view, A*/Dijkstra pathfinding, lighting and turn schedulers — with reproducibility checks (same seed, same map) and a dormant-upstream caveat: vendor or pin, never depend on new releases.
---

# rot.js 地城工具箱（隨機地城演算法，摘要整理版）

> 技能版本：2026-12-17（初版）｜版本指紋：`86b2368f`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-17）
- 初版：把 rot.js 的地城演算法整理成等角/俯視角地城遊戲可用的生成技能。起因是黯境獵手這類地城遊戲需要「可重現的隨機地圖、視野遮蔽、敵人尋路、回合排程」，目前各遊戲技能談的是畫面與手感，沒有一套成形的地城生成方法；自己從零寫 BSP/細胞自動機/陰影投射既慢又容易寫錯邊界。

來源（2026-12-17 查證）：
- ondras/rot.js（BSD-3-Clause，2,739 stars，版本 2.2.1）https://github.com/ondras/rot.js
- 上游要點：TypeScript 寫成的 roguelike 工具箱，提供 ES2015 模組（lib/）與預建 bundle（dist/rot.js，global `ROT`）；模組涵蓋 RNG、地圖生成、FOV、Path、Lighting、Scheduler/Engine、字串生成等，附互動手冊與範例。
安全檢查：只讀 README 與 package.json 文字，未執行上游 install/test，未安裝任何上游程式；package.json 的 scripts 只有 test（make test），無 install/postinstall 腳本；函式庫本身不連網、不存取憑證。**休眠警告（誠實標示）**：repo 最後 commit 為 2024-11-13（`46782e24`），devDependencies 停留在 2021 年版本——演算法成熟穩定但上游已休眠。本技能定位為「取演算法方法」：導入時鎖定 2.2.1 或把需要的模組 vendor 進專案並註明來源，不要期待上游修 bug，也不要跑它的舊建置/測試工具鏈。

## When to Use

- 地城/迷宮型遊戲需要程序生成地圖時：洞窟（細胞自動機）、房間＋走廊（digger/uniform）、迷宮（Eller/icey/divided）等，依玩法挑生成器。
- 需要視野遮蔽（FOV）：玩家只能看到視線範圍、牆後敵人不顯示，用 shadowcasting 計算可見格，配合已探索記憶（explored map）做戰爭迷霧。
- 敵人/寵物尋路：A*（有目標點）或 Dijkstra 圖（多目標/逃跑/群體趨向），取代手寫 BFS 的邊界錯誤。
- 回合制排程：依速度決定行動順序（Speed scheduler）、行動耗時（Action scheduler），取代自己維護優先佇列。
- 與既有技能分工：threejs-game-skills/mengto 管渲染與遊戲結構；game-feel 管手感；本技能只管「地城內容的生成與空間推理」，產出是格子資料，渲染層自己接（等角、俯視、ASCII 皆可）。

不適用：手工設計的固定關卡（生成器幫不上忙）；需要物理碰撞的連續空間移動（格子演算法是離散的，連續空間用物理引擎）；超大世界串流生成（rot.js 是單張地圖工具，大世界要分塊與串流設計另做）。

## Prerequisites

- 先定義格子語意：牆/地板/門/水等格子類型、可通行性（passable）判定、視線阻擋（blocks light）判定，兩個判定分開（玻璃牆擋路不擋光）。
- 種子紀律：所有隨機走同一個 seeded RNG（`ROT.RNG.setSeed(seed)`），地圖、掉落、敵人配置共用同一种子流，存檔只存種子＋玩家行為即可重現；禁止在生成流程中混用 Math.random，否則重現性破功。
- 生成後必驗連通性：生成器不保證所有地板互通（細胞自動機尤其），流程必須包含連通檢查與修復（見 Procedure 第 3 步），不驗證就出貨等於把玩家關進死房間。

## Procedure

### 生成地圖
1. 依玩法挑生成器：洞窟感用 `ROT.Map.Cellular`（隨機填充→平滑迭代→取最大連通區）；房間走廊用 `ROT.Map.Digger` 或 `Uniform`（房間＋走廊、門的位置可控）；經典 rogue 房間格用 `ROT.Map.Rogue`；迷宮用 `EllerMaze`/`IceyMaze`/`DividedMaze`。生成器以 callback 逐格回報（x, y, value），把結果寫進自己的格子陣列，不要直接耦合渲染。
2. 設定生成參數並記錄：地圖寬高、填充率、迭代次數、房間尺寸範圍，全部連同種子寫進關卡紀錄；調參時一次只改一個參數並重跑連通與密度量測（地板比例、房間數）。
3. 連通性驗證與修復：從玩家出生點做 flood fill，算可達地板比例；不可達區域二選一——填成牆（取最大連通區）或鑿走廊連接。驗證標準：出生點到出口/樓梯/關鍵房間全部可達，量測數字寫進測試（見 Verification）。
4. 內容配置走同一 RNG：敵人、寶箱、陷阱只放在可達地板上，避開出生點安全半徑；配置密度（每百格敵人數）與地圖參數一起記錄，方便平衡調整時對照 game-balance-analysis 的方法。

### 視野、光照與尋路
5. FOV 用 `ROT.FOV.RecursiveShadowcasting`（或 PreciseShadowcasting 求精確）：輸入 blocks-light 判定，輸出可見格與可見度；玩家移動才重算，不要每幀全圖重算。已探索格另存 explored 陣列，渲染分三態：可見（全亮）、已探索（暗）、未探索（黑）。
6. 光照用 `ROT.Lighting` 做光源衰減與反射近似（火把、魔法光）；光照只影響渲染亮度，不影響 FOV 可見判定，兩者不要混為一談。
7. 尋路用 `ROT.Path.AStar`（單目標、topology 4 或 8）或 `ROT.Path.Dijkstra`（多目標、逃跑、趨向最近目標）：passable 判定與地圖語意共用同一函式；路徑快取以「目標格＋地圖版本」為鍵，地圖變動（開門、破牆）就失效重算；敵人數量多時用 Dijkstra 圖一次算全圖距離場共用，不要每隻敵人各跑一次 A*。
8. 回合排程用 `ROT.Scheduler.Speed`（依速度）或 `Action`（依行動耗時）＋ `ROT.Engine` 驅動：每個 actor 實作 act() 回傳 Promise 或耗時，引擎依排程逐個推進；玩家回合等待輸入時引擎暫停，輸入後 resume——這與 xstate-statecharts 的回合狀態機分工：排程管「誰先動」、狀態機管「這一步合不合法」。

### 導入方式
9. 取用方式二選一：鎖版引入 `rot-js@2.2.1`（ES 模組 lib/ 按需 import，只帶用到的模組）；或把需要的模組原始碼 vendor 進專案並保留 BSD 授權註記與來源連結。休眠上游不要跑它的 make test/舊工具鏈驗證，改用自己專案的測試驗證演算法行為（Verification）。
10. 渲染解耦：rot.js 的 Display 是 ASCII/終端取向，我們的等角/俯視渲染不要用它；只取資料層（Map/FOV/Path/Scheduler/RNG），格子資料轉成自己的場景物件。

## Pitfalls

- 混用 Math.random：生成流程任何一處用了未播種隨機，同種子就生不出同地圖，存檔重現與 bug 重現全失效。隨機入口只留 RNG 一個。
- 生成完不驗連通：細胞自動機常生出孤島；沒做 flood fill 驗證就出貨，玩家會被關在死區。連通驗證是硬步驟不是選配。
- FOV 每幀全圖重算：地圖大時直接吃掉幀預算；只在玩家移動或光源變動時重算，並量測重算毫秒數。
- passable 與 blocks-light 共用一個判定：玻璃、矮牆、深水這類格子兩個判定不同，共用會讓視野或尋路悄悄出錯。兩個判定函式分開寫、分開測。
- 每隻敵人各跑 A*：敵人一多就爆 CPU；用 Dijkstra 距離場共用，或分幀攤平尋路請求（每幀只算 N 隻）。
- 依賴休眠上游修 bug：2.2.1 之後無新版承諾；遇到演算法邊界問題在 vendor 副本修並註記，不要等上游。
- 把 Display 搬進圖形遊戲：Display 是字元格渲染，與等角/俯視場景不合；只取資料層。

## Verification

- 重現性測試：同種子連跑兩次生成，地圖格子陣列雜湊一致；不同種子雜湊不同。附雜湊值與種子。
- 連通性測試：出生點 flood fill 可達率達標（關鍵點 100% 可達），不可達地板比例有數字且處置明確（填牆或鑿通）。
- FOV 正確性：手工小地圖（牆後格子）斷言不可見、開闊處可見；三態渲染（可見/已探索/未探索）截圖證據。
- 尋路正確性：已知地圖上 A* 路徑長度等於手算最短路徑；無路時回傳空路徑而非卡死；地圖變動後快取失效重算有測試。
- 排程正確性：速度不同的 actor 行動順序符合預期（快者先動、耗時長者後動），以行動序列 log 斷言。
- 效能量測：最大地圖尺寸下生成耗時、FOV 重算耗時、單次尋路耗時三個數字，附地圖尺寸與裝置/環境說明。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
