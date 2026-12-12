# Hermes Evolution Skill

從 NousResearch/hermes-agent（MIT，270k+ stars）學到的自我進化方法，改編給 Muse 環境：閉環學習、技能生命週期管理（Curator）、技能撰寫標準、軌跡壓縮。不安裝 Hermes 本體，只吸收方法。

## When to Use

- 完成一個複雜任務後，要把經驗變成可重用技能時。
- 定期檢視技能庫、決定哪些技能保留/封存時。
- 寫新 custom skill 或改舊 skill 時。
- 長任務結束後要把過程壓縮成可檢索的經驗時。

## Prerequisites

- 技能庫位置：`工作區檔案`，使用紀錄在 `技能使用紀錄檔`。
- 使用者家規（AGENTS.md）：方法驗證 5 次以上 + 2 次改進才提議升級為永久 skill，且需 使用者 同意；不存任何金鑰或私人文件進記憶。

## Procedure

### 1. 閉環學習（Closed Learning Loop）

1. 複雜任務完成後，花一分鐘自問：這次有什麼方法下次還會用到？
2. 有 → 先記進記憶或技能候選（usage.json 的 candidates），標註適用範圍（通用或專案限定）。
3. 同一方法驗證使用累計達門檻（家規：5 次 + 2 次改進）→ 提議升級為正式 skill，經 使用者 同意後建立。
4. skill 在使用中發現錯誤或更好的做法 → 當場修訂 SKILL.md，並在 usage.json 記 patch_count +1 與日期。

### 2. Curator 技能生命週期

- usage.json 每個技能記錄：`use_count`、`patch_count`、`last_activity_at`、`state`（active/stale/archived）、`pinned`。
- 每次實際使用某個 custom skill 後，更新 use_count 與 last_activity_at。
- 長期未用（stale）不刪除，只標記；確定不用了移到封存（state=archived，檔案保留可還原）。永遠不直接刪技能檔案。
- 使用者 明確要留的技能設 `pinned: true`，不受任何自動封存影響。
- 檢視時先看使用數據再判斷，不憑印象淘汰。

### 3. 技能撰寫標準（改編自 Hermes authoring standards）

- description 一句話講能力，不講實作，不用行銷詞（powerful/comprehensive/seamless 等）。
- 固定章節順序：`## When to Use`、`## Prerequisites`、`## Procedure`、`## Pitfalls`、`## Verification`。
- 簡單技能約 100 行內，複雜的約 200 行；砍掉開場廢話與重複的環境變數說明。
- 非平凡邏輯不要每次現寫：附 helper script 放在技能目錄，用相對路徑引用。
- Verification 章節寫明怎麼確認技能真的被正確執行（可檢查的證據，不是「應該沒問題」）。

### 4. 軌跡壓縮（Trajectory Compression）

- 長任務結束後，把過程壓成一段可檢索的摘要：目標、關鍵決策、失敗與修正、最終驗證結果、留下的檔案位置。
- 摘要存進當日記憶或 goal 的 hidden_files，讓下次同類任務能用 `muse.memory_search` 找到，不重走冤枉路。
- 失敗經驗和成功經驗同等重要：寫明哪條路走不通、為什麼。

### 5. 辯證式使用者建模

- 對使用者的理解不只累積事實，還要記錄「他為什麼這樣選」與偏好的理由。
- 新證據與舊理解衝突時，更新理解並註明取代了什麼，不讓過時結論繼續生效。

## Pitfalls

- 不要把 Hermes 的工具名稱（terminal、web_extract 等）照抄進 Muse 的技能；用 Muse 自己的工具名。
- 不要為了「進化」而安裝或執行 Hermes 本體或其 install script；只學方法。
- usage 數據不要捏造：沒記錄到的使用就從 0 開始算，last_activity 用實際學習/使用日期。
- 封存不是刪除；使用者 說過不要排技能刪除檢查，Curator 檢視只在 使用者 同意或每日學習回報時順帶呈現數據。

## Verification

- 新 skill 建立後：SKILL.md 存在、章節齊全、usage.json 有對應條目、技能庫（技能庫）已同步新增。
- 每次宣稱「已進化/已學會」前，實際讀回寫入的檔案確認內容，不憑記憶宣稱。
