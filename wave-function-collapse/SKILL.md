---
name: wave-function-collapse
description: Generate tilemaps, levels, and textures that locally resemble a hand-made example using Wave Function Collapse — extract NxN patterns or tile adjacency rules, collapse lowest-entropy cells, propagate constraints, handle contradictions with retry budgets, and validate connectivity and adjacency before shipping. Use when a game needs procedurally generated maps with a designed look (dungeon floors, village layouts, terrain tiles), when rot.js generators produce the wrong style, or when generating seamless tile textures from a small sample; 當遊戲需要「像手工設計的隨機地圖」或地城生成風格不對時用。
---

# Wave Function Collapse 程序生成（摘要整理版）

> 技能版本：2026-12-19（初版）｜版本指紋：`df0f3873`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-19）
- 初版：把 WFC 的兩種模型（overlapping／simple-tiled）、熵驅動塌縮、矛盾處理與生成後驗證整理成遊戲地圖生成技能，與 rotjs-roguelike-toolkit 分工（rot.js 管生成器/FOV/尋路，WFC 管「從範例學局部風格」）。

來源（2026-12-19 查證，GitHub 搜尋＋現況驗證）：
- mxgmn/WaveFunctionCollapse（MIT，25,624 stars，最近 commit 2026-03-22 `de7d22e7`）：原作，C# 實作，定義 overlapping 與 tiled 兩種模型與局部相似性（C1/C2）。https://github.com/mxgmn/WaveFunctionCollapse
- kchapelier/wavefunctioncollapse（MIT，529 stars，v2.1.0）：JavaScript port，零 runtime dependencies、package.json 無 scripts；上游最後 commit 2021-03-27（休眠），導入時鎖版或 vendor 並註明來源。https://github.com/kchapelier/wavefunctioncollapse
安全檢查：只讀 README/LICENSE/package.json，未執行上游 install/test、未安裝任何上游程式；JS port 無 postinstall、無相依套件。此為方法摘要，未安裝上游套件；實作時可鎖版引入或照本技能方法自行實作（演算法本身與函式庫無關）。已用於 Bad North、Caves of Qud、Townscaper 等遊戲的關卡生成（上游 README 列舉）。

## When to Use

- 地城/村落/地形需要程序生成，但要「像設計過的」：手工範例的局部風格（牆角怎麼接、水岸怎麼過渡）要被保留，純隨機生成器做不到。
- rot.js 的 cellular/digger 生成結果風格不對（太洞窟、太方正），需要從範例學習鄰接規則時。
- 從一小張範例圖生成大面積無縫紋理/地磚（periodic 輸出），或生成多張風格一致但不同的關卡變體。
- 需要可重現生成：同種子同地圖，存檔只存種子＋玩家行為（接 rotjs 的種子紀律）。

不適用：手工設計的固定關卡（生成器幫不上忙）；需要全域結構保證的生成（「一定有 Boss 房＋三把鑰匙」這類全域約束 WFC 保證不了，要用生成後驗證＋重試或改用 BSP/任務圖先行）；超大世界串流（WFC 是單張地圖工具，大世界要分塊與邊界銜接設計）。

## Prerequisites

- 先選模型：**overlapping**（從範例 bitmap 抽 NxN pattern，適合紋理/像素圖，N 常用 3）；**simple-tiled**（自己定義 tile 與鄰接規則，適合遊戲地圖，規則可控）。遊戲地圖優先 tiled，紋理優先 overlapping。
- 定義格子語意與鄰接規則：每個 tile 四邊的「接口」型別（牆面、開口、水邊、草地…），兩 tile 相鄰合法 iff 接口相容；規則寫成資料（tiles/subsets/constraints），不要散落在程式邏輯裡。
- 種子紀律：所有隨機走同一個 seeded RNG（生成、重試、內容配置共用），禁止混用 Math.random；重試換種子也要走 RNG 流並記錄第幾次嘗試。
- 先想好失敗策略：WFC 可能跑進矛盾（某格所有候選被排除），這是演算法本質（判定是否存在合法輸出是 NP-hard）；流程必須有重試預算與降級方案，不能無限重跑。

## Procedure

### 建模：從範例或規則出發
1. **Tiled 建模**：列出 tile 清單與每邊接口型別；用對稱性減少定義量（同一 tile 的旋轉/鏡射以 symmetry 參數展開，1=無對稱到 8=全對稱）；用 subsets 分組（只在特定區域啟用某組 tile，如「地城深層」子集）。
2. **Overlapping 建模**：準備範例 bitmap（自己畫的或授權素材，不要拿未授權圖片當範例生成商用資產）；N 從 3 起跳（N 越大越像範例但矛盾率越高、越慢）；periodicInput/periodicOutput 依「範例是否可平鋪、輸出是否要無縫」設定；ground 參數可指定底部專用 pattern（如地平線）。
3. **權重**：pattern/tile 的出現頻率就是權重（範例裡常見的 pattern 生成時也較常見，對應弱 C2）；要調整風格先改範例或權重，不要改演算法。

### 生成：觀察—塌縮—傳播迴圈
4. **初始化**：每格候選集合＝全部 pattern/tile（疊加態）；先套用邊界與預置約束（出生點、出口、固定房間先塌縮成指定 tile，讓傳播圍繞它們展開）。
5. **觀察**：選 Shannon 熵最低的未塌縮格（候選最少、最受約束的先決定），依權重隨機塌縮成一個候選。
6. **傳播**：把塌縮結果的約束往鄰居傳播——刪掉與已定格子不相容的候選；傳播中某格候選歸零＝矛盾，進步驟 7。
7. **矛盾處理**：記錄矛盾位置與當時種子/嘗試次數；策略三選一並寫死在流程裡：(a) 整張重跑換種子（最簡單，設重試上限如 20 次）；(b) 回溯到上一個觀察點換候選（實作較重，適合大圖）；(c) 放寬約束（放大 N 改小、放寬接口相容、移除最嚴格的子集限制）後重跑。重試耗盡仍失敗時降級：改用 rot.js 生成器或手工範本，不要讓生成卡死遊戲載入。
8. **分幀執行（遊戲內生成時）**：大圖生成不要一次跑完卡住主執行緒；用 iterate 式分步執行（每幀跑固定次數觀察/傳播），或在載入畫面分段執行並顯示進度；量測單張生成毫秒數寫進效能預算（接 motion-performance-audit 的幀預算觀念）。

### 生成後驗證（硬步驟，不驗不算完成）
9. **鄰接合法性全檢**：逐格檢查每個相鄰對都符合接口相容規則；合法率必須 100%，任何一對不合法代表實作或規則有 bug，不是「生成品質問題」。
10. **連通性驗證**：從出生點 flood fill 算可達比例；出生點→出口/樓梯/關鍵房間必須全部可達。不可達區域二選一：填牆取最大連通區，或鑿走廊連接（走廊 tile 也要符合鄰接規則，鑿完重驗鄰接）。
11. **內容配置走同一 RNG**：敵人、寶箱、陷阱只放在可達格、避開出生安全半徑；配置密度與生成參數（N、尺寸、種子、嘗試次數、生成耗時）一起記錄，方便平衡調整與 bug 重現。
12. **風格驗收**：生成 3–5 張不同種子的樣本並排看：局部風格是否像範例（牆角、水岸、門洞的接法）、有沒有範例裡不存在的怪 pattern（C1 違反）、整體分佈是否偏斜（某 tile 過多）。不過就回步驟 1–3 調範例/權重/規則，不要調演算法參數硬湊。

## Pitfalls

- 把 WFC 當全域保證：它只保證局部鄰接合法，不保證「有路通到 Boss 房」；連通與全域約束靠生成後驗證＋重試，跳過驗證就出貨等於把玩家關進死區。
- N 開太大：N=4–5 會讓 pattern 數爆炸、矛盾率飆高、生成變慢；先用 N=3 跑通，風格不夠像再逐步加大並量測矛盾率。
- 矛盾時無限重跑：沒有重試上限的生成會在某個種子上卡死載入畫面；上限、降級路徑、耗時量測三者缺一不可。
- 混用未播種隨機：生成或重試任何一處用了 Math.random，同種子就生不出同地圖，存檔與 bug 都無法重現。
- 範例圖授權不清：overlapping 的輸出是範例的局部重組，拿未授權圖片當範例生成的資產不能進公開/商用資產包；範例只用自製或授權素材並註記來源。
- 依賴休眠 JS port 修 bug：kchapelier port 2021 年後未更新；導入時鎖 v2.1.0 或 vendor 原始碼（MIT，保留授權註記），邊界問題在 vendor 副本修。
- 生成完直接渲染耦合：生成產出是格子資料，渲染層（等角/俯視/Three.js）自己接；不要把生成器與場景物件綁死，之後換渲染或加驗證都會痛。

## Verification

- 鄰接驗證：合成規則生成一張地圖，逐對檢查鄰接合法率 100%（腳本斷言，不用眼睛看）。
- 重現驗證：同種子生成兩次，兩張地圖逐格相同；換種子則不同（證明 RNG 真的有作用、沒有混入未播種隨機）。
- 矛盾驗證：故意給一組無解規則（如某 tile 要求鄰居是自己但又禁止），生成必須在重試上限內回報失敗並走降級路徑，不得無限迴圈。
- 連通驗證：生成地圖 flood fill 可達比例與關鍵點可達性寫成斷言；不可達時修復後重驗鄰接仍 100%。
- 本機邏輯實測（2026-12-19，stdlib 自寫 tiled WFC 合成測試）：鄰接合法、種子重現、矛盾重試三項通過，腳本見每日自學紀錄。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
