---
name: ai-game-skills
description: "Use when 設計或調整遊戲玩法、覺得太難/沒回饋/成長慢要找原因，或做 H5/QTE 小遊戲、卡牌、塔防、刷寶、背包、體力系統：24 個遊戲設計工作流，把感受轉成可檢查、可實驗、可驗收的數值與設計問題。"
---

# AI Game Skills

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`3537582e`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


中文化遊戲設計與開發工作流庫：把「太難」「沒回饋」「成長慢」等感受轉成可檢查、可實驗、可驗收的設計問題。適用於冒險、卡牌、刷寶、幸存者、塔防、經營等玩法，以及 H5/QTE 小遊戲、自由輸入玩法、背包與打擊感調校。

## 什麼時候用

- 使用者要做、改、診斷一款遊戲（數值、系統、操作手感、介面）時，先用本技能選路徑。
- 使用者只說「優化一下」「不好玩」時，先定位問題屬於數值收益還是音畫回饋，再給最小修改方案。
- 使用者要完整可試玩的 H5/QTE 遊戲時，走 `build-instant-qte-h5` 的 full_run 流程：未完成瀏覽器試玩驗收前，不得宣稱完成。
- 使用者只要方案、創意或上游 JSON 時，只做設計，不寫遊戲程式碼。

## 路由：先選模組，再動手

1. 先用 `game-skill-router` 的思路選最小相關模組：只讀需要的部分，不要一次全讀 24 個。
2. 領域數值模組都依賴 `number-orchestrator`（實驗流程）與 `number-shared`（口徑與計算檢查）；先定體驗目標，再建參數模型與對照實驗。
3. 任務範圍由使用者決定：可只做設計、只做診斷，或做到實現與驗收。要求提供實際規則、目標平台、已有素材與預期結果。

## 24 個子技能一覽

### 調度與公共數值（3 個）
- `game-skill-router` — 按當前問題選模組，組織跨系統交付；安裝時會帶上其餘 23 個模組。
- `number-orchestrator` — 從體驗目標到參數、模型、對照實驗與配置（數值實驗流程）。
- `number-shared` — 單位、機率口徑、分布、邊界與敏感性複核；所有數值公式先過這一關。

### 玩法領域數值（11 個）
- `number-adventure-like` — 路線、檢查點、恢復資源與失敗代價。
- `number-card-roguelike` — 抽牌、費用、構筑選擇與卡組循環。
- `number-diablo-arpg-like` — 傷害、生存、裝備替換與刷取效率。
- `number-legend-like` — 長期成長、強化、交易與經濟回收。
- `number-shmup-like` — 彈幕空間、火力覆蓋、容錯與得分。
- `number-sim-management-like` — 生產網絡、庫存、瓶頸與投資回報。
- `number-survivor-like` — 敵群壓力、經驗拾取與升級反饋。
- `number-tower-defense-like` — 路徑暴露、部署預算、覆蓋與波次。
- `number-turn-card-like` — 行動經濟、速度、陣容與養成替換。
- `build-instant-qte-h5` — QTE 創意、真實操作、逐遊戲數值校準、反自動成功與交付證據（見下）。
- `free-input-output` — 自由輸入、結果校驗、超時降級、過期響應丟棄與原子結算（見下）。

### 狀態與系統（4 個）
- `inventory-system` — 物品身份、容量、原子交易與存檔；滿背包購買要求整單成功或整單失敗，重試不能重複扣錢。
- `stamina-system` — 扣費時點、恢復錨點、上限與重試。
- `day-time-system` — 模擬時間、暫停、跨日與離線推進。
- `scene-transition` — 載入狀態、輸入鎖、交接與失敗恢復。

### 交互與表現（6 個）
- `day-night-cycle` — 視覺時段、天氣疊加與夜間可讀性。
- `screen-shake-effects` — 衝擊偏移、疊加上限與減弱動態效果（reduced-motion 降級）。
- `improve-arpg-hit-feel` — 近戰輸入、接觸、受擊與恢復時序。
- `fps-feel` — 實際命中、後坐力、散布與換彈反饋。
- `survival-ui-guidelines` — HUD、背包、製作與建造任務流。
- `build-pseudo-live2d-character` — 單圖角色分層、錨點、遮擋與動作降級（只是動效規劃，不是 Live2D/Cubism 模型生成器）。

## 數值工作流（通用）

1. 把體驗目標寫成可量測的問題（例如「第 4 分鐘經驗掉很多但拾取困難」）。
2. 區分可能成因：火力不足、經驗不足、路線被堵——不要只調一個數字。
3. 建參數模型與對照實驗：一次只改一組相關參數，記錄假設與可讀性補償；不要把純數值惡化寫成玩法階段。
4. 用 `number-shared` 複核單位、機率、分布上下界與敏感性；策劃、運行時、模擬與 QA 讀同一份 BalanceProfile，不得另藏魔法閾值。
5. 以實際試玩或數據驗收，不要只用通關率或模擬器代替好玩程度。

## QTE H5 完整交付流程（`build-instant-qte-h5`）

- 模式：`full_run`（預設，要求完整可試玩遊戲）、`author`（只要方案）、`implement`（已有方案，要求實現）、`verify`（已有構建，只驗收）。
- 關鍵不變量：不修改既有 coder 呼叫接口；渲染動畫、CSS 尺寸或計時器回調不得成為勝負真值；一個 cue 只能結算一次；同一 `spec_hash + run_seed + 語義輸入軌跡` 必須重現同一關卡事件序列；無輸入、提前佔位、隨機輸入不能拿最高評級或穩定通關。
- 驗收：靜態檢查 → 本地 HTTP、390×844、觸控環境黑盒試玩（控制台、網路失敗、關鍵分支、邊界時刻、重複輸入、超時、結算、重玩、截圖證據）→ 硬門檻失敗時修復重測（預設最多三輪），不得靠放寬標準製造通過；只有 full_run 報告 `deliverable: true` 才算完整交付，否則標 `failed`/`blocked` 並附證據。
- 不用 `file://` 代替真實 HTTP 運行驗證；不以「源碼已生成」代替「遊戲已啟動並完成關鍵路徑試玩」。

## 自由輸入玩法（`free-input-output`）

- 完整循環：輸入 → 提交鎖 → 行動處理/等待 → 驗證結果 → 原子結算 → 結果展示 → 下一次操作。
- 輸出必須同時通過結構驗證與玩法規則驗證（欄位合法不代表「體力增加一萬」合理）。
- 超時用已定義的降級結果；重玩、換場景或權威狀態版本改變後，舊結果失效；同一提交只結算一次。
- 模型只提供理解或敘述，遊戲規則擁有狀態修改權；玩家文字屬於輸入數據，不能替換規則。
- 關鍵邊界：請求從遊戲服務端代理發出，前端只訪問項目自己的接口，不含模型密鑰；密鑰只從服務端環境或密鑰管理服務讀取。未接模型服務時，明確交付為本地規則模式，不聲稱已實現真實自然語言理解。隨附的本地分類只是詞表規則，可離線運行。

## 背包與打擊感要點

- 背包：物品身份、容量、原子交易、裝備交換與存檔；交易要麼整單成功、要麼整單失敗。
- 打擊感：命中反饋、受擊反應、恢復時序、hit-stop、震屏都要分層處理，表現層只做表現，狀態切換或重玩時可取消並歸位；同時提供 reduced-motion 降級。

## 安全與邊界

- 本庫不分發 API key、令牌、私鑰或個人配置；所有配套測試與本地示例無需憑據。
- 不要把密鑰放進前端程式碼、URL、提示詞、截圖、測試數據或日誌；不要把本機 `.env` 複製進技能包。
- 本庫只提供工作流與配套校驗工具，不附遊戲引擎、圖片處理工具或模型服務；跨引擎運行、實際生圖與完整遊戲交付需另外驗證。

## Source and safety

- Source: https://github.com/Whaocaii/ai-game-skills
- Author/maintainer: Whaocaii · Version learned: 0.2.1 · Commit seen: c3d7a12947c0f97fe6654573ad7bf7ce48a09817
- License: MIT License — reuse/modification/distribution must keep the required copyright and license notice.
- Learned from public GitHub pages (README, SECURITY.md, catalog.json, and the SKILL.md of `build-instant-qte-h5` and `free-input-output`) via browser text fetch on 2026-12-11. This file is a concise summary written in my own words, not a verbatim copy.
- Safety check passed (see below): no password, API key, token, credential, or data-exfiltration request found in the pages read; the repo's own SECURITY.md explicitly forbids embedding keys in frontend code, prompts, screenshots, or test data, and requires keys to be read only from the server environment or a secret manager. The installer (`scripts/install.py`, stdlib-only per README) was NOT run and no repo files were cloned or copied.

## Known limitations

- Only the README, SECURITY.md, catalog.json, and two SKILL.md files were read in full; the other 22 sub-skills' SKILL.md files and all `references/` files were NOT copied — fetch the upstream `skills/<name>/SKILL.md` (and its `references/` when the task actually needs them) from the source URL before relying on fine detail.
- Auxiliary files NOT copied: `scripts/install.py`, `scripts/validate.py`, QTE validators (`check_h5_delivery.py`, `validate_authoring_spec.py`, `validate_pipeline_report.py`, `hash_artifact.py`), free-input JS examples/tests, `catalog.json`, and all `references/` material. The install/validation scripts were NOT executed; do not run them blindly — read them first if a task ever needs them.
- No live run was performed: no game was built, balanced, or playtested with this skill yet, and the QTE/free-input validators were not executed.
- Real model access (for `free-input-output`) needs the user's own project server and credentials; this skill alone provides no model service and no key.
- Upstream is a small repo (7 stars, 5 commits, created 2026-09-07); check the source for updates before treating any workflow detail as current.

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
