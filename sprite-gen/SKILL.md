---
name: sprite-gen
description: "sprite-gen 後製管線摘要：chroma 反混色去背、cutout、slice-sheet、video-loop 真實週期切循環、inspect-motion 腳步量測、runtime manifest。生成用 Flow 替代其 codex/grok provider。"
---

# Sprite-Gen（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`37e178e7`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：aldegad/sprite-gen（Apache-2.0，4,691 星，v4.4.0）。本機 clone 在 `~/workspace/sprite-gen/`，依賴僅 Pillow + NumPy（pyproject 已查）。**執行前先做安全檢查**（clone 內容曾觸發執行風險檢查，核准前只讀文字、不跑程式）。

## When to Use

- Flow 影片幀去背後出現破碎（人物斷裂、孔洞、邊緣殘色）時，用它的後製工具取代自製去背。
- 需要把影片切成無縫循環（walk/run 循環點）、量測腳步接觸與步幅時。
- 需要 runtime atlas + manifest（frame_layout 絕對矩形、per-state fps、loop 旗標）時。
- 單張圖去背（cutout）、多圖 sheet 切格（slice-sheet）、調色換色（recolor）。

## Prerequisites

- Python ≥3.11，獨立 venv 安裝（`python3 -m venv .venv && pip install -e .`），依賴 Pillow>=13、NumPy>=2.2.6<3。
- video 工具需 ffmpeg、img2webp；RIFE 補幀需 `sprite-gen rife install`（830MB 下載、保留 45MB、sha256 檢查）——無 GPU 時 walk/run 循環照原片切並警告。
- 生成 provider（codex/grok/openai/higgsfield/antigravity/cloud）**不使用**：生成走 Google Flow（image-to-video），sprite-gen 只接後製。`video-frames`/`video-loop` 可直接吃 Flow 的 mp4。

## Procedure

### 去背（核心，取代硬切）

三段式，順序固定（docs/chroma-alpha.md）：

1. **Hard key cut**：key 色距離球（`--key-threshold` 預設 96）＋邊框偵測到的實際塗色（`detect_background_key_rgb`，生成器常把 #00FF00 畫成暗綠，純 key 球會漏）。alpha=0 的像素 RGB 清零防光暈。
2. **Soft-alpha unmix（反混色）**：邊界混合像素解 `observed = (1-k)·subject + k·key`，分離出 despill 後的 RGB + 部分 alpha，保留抗鋸齒覆蓋斜坡，不塌成二值階梯。帶內混合限 key 距離 ≤2，帶外用 `--fringe-unmix-reach`（預設 4）。
3. **Trapped-spill despill**：主體內小簇 key 色污染（≤ `--spill-max-fraction` 0.005）原地校色、保留 alpha（不挖洞）；大面積 key 色視為有意材質不動。

第四段 **decontam**（video-frames/video-set 預設開）：從主體內部學 32 色 palette，把邊緣像素重新解釋為 `alpha·P + (1-alpha)·B`，色相取自主體、明暗取自像素本身，解決飽和主體（深紅髮）被 unmix 假設污染的問題。

- Key 選色：避開主體主色相，不要盲選 magenta。粉/紫/深紅主體用綠 key，綠/青主體用 magenta，不確定用 `--chroma-key auto`（距離評分、拒絕落在刪除半徑內的 key、記錄 score）。
- 退化來源（漸層背景、JPEG 色噪）用 `chroma.mode: "ycbcr"`：只在 CbCr 平面分離、Hermite alpha 斜坡、邊框 flood fill 保內部同色寶石；乾淨平 key 仍用預設 rgb 路徑（ycbcr 會留淡色邊）。
- 去背後驗證：主體主色必須存活（變黑=key 選錯）；白底檢查殘留 fringe。

### 幀萃取與圖集

- `extract`：連通元件萃取幀；找不到宣告幀數就 block（`--allow-slot-fallback` 僅除錯且須標明）。
- `compose-atlas`：產 `sprite-sheet-alpha.png` + `manifest.json.frame_layout`（絕對矩形、fps、loop），引擎不猜格子。
- `cutout <img> --white-check`：單圖去背，白/象牙走 matte、magenta/green 走 chroma engine。
- `slice-sheet --grid 3x2 --chroma-key magenta`：多圖 sheet 切格去背。
- Pixel art：Backbone Lattice 全圖量一組格線、所有切格對齊；pixel-unfake 路徑下游二值化 alpha（≥128 不透明），soft-alpha 輸入可平滑降級。

### 影片循環與量測

- `video-frames`：clip → 幀（含殘餘背景分離、spill 判斷）。
- `video-loop`：切在影片**真實週期點**；walk 數腳步交叉切乾淨兩步循環、平滑接縫；一次性動作切 rest→action→rest；jump 用高畫布、attack 用寬畫布。RIFE 修 jump 幀與多方向同循環長（`video-cycle-align`）。
- `inspect-motion --source <strip.json>`：唯讀量測——重複幀（exact/near IoU≥0.98）、bbox/anchor、edge contact、contact candidates。`--contacts 0:4,8:12 --foot-box x,y,w,h` 手動宣告同腳著地幀段做步幅量測；兩腳同框、腳離地、基線不一致時回 unverified（誠實標記，不假裝量到）。
- `shadow`：以腳錨點投影影子（squash/shear/opacity/blur）。
- `background-tile`：重複背景 quilting 接縫量測。
- `recolor`：palette map 確定性換色（同輸入同輸出 bytes）；`export-aseprite` 出 Phaser/Flame JSON。

### 接法範例（Flow 管線）

Flow 產 mp4 → `video-frames` 抽幀去背（decontam 開）→ `video-loop` 切循環 → `inspect-motion` 量腳步 → `compose-atlas` 出圖集+manifest。生成幀的主圖照 Flow 規則（16:9、70% 高、8–15% 邊距），背景要求純色 key 且與主體色相拉開。

## Pitfalls

- Key 選錯色相：刪除球會吃掉主體同色材質（深紅髮 under magenta、橄欖綠 under green），去背後先查主色存活。
- 生成器塗的 key 不是純色：只靠宣告 key 的球會整片背景存活，必須用邊框偵測的實際塗色。
- 主體內孤立的 key 色小簇是 spill 不是背景：despill 校色而非刪除，刪了會挖洞（自製硬切去背的破碎案例正是這類誤刪＋硬切的結果）。
- `inspect-motion` 的 contact 是人工宣告假設：輪廓幾何不能證明著地，量測 unverified 時不要當通過。
- Facing 偵測 record-only 且可能高信心出錯：mirror/regen 修正前先人工看圖；鏡像不保留左右配件（手錶、髮飾）。
- RIFE 未裝時 walk/run 循環不修 jump 幀、只警告：接縫品質要看警告再決定裝不裝。
- 雲端 provider（--provider cloud）會花 credits：先 --dry-run 報價、使用者同意才 --yes；預設不使用雲端。

## Verification

- 去背：白底與黑底各看一次邊緣（fringe 殘留）、主色存活、連通元件數與孔洞數不劣於自製去背基準。
- 循環：per-state GIF/contact sheet 目視循環點；inspect-motion 報告 duplicate_frames 與 contact confidence。
- 圖集：manifest frame_layout 矩形與實際幀對齊、anchor 在腳底。
- 實測基準（2026-12-15 實跑通過）：與自製去背（hole-fill 版）對照，碎片像素 slash1 451→221（−51%）、jump 1668→540（−68%）；量測產物存於本機測試資料夾。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
