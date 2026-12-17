---
name: pixel-asset-master-skills
description: "Use when 使用者說做像素素材、生成遊戲精靈、做瓦片或精靈圖：標準化像素素材工作流，風格與策略六維確認後生成角色精靈、地圖瓦片、道具圖示、UI 與特效，輸出 PNG、sprite sheet 與調色板。"
---

# pixel-asset-master

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`1fd0518b`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


> 摘要版自訂技能（非上游原文逐字複製）。來源：https://github.com/424431185/pixel-asset-master-skills
> 授權：MIT。來源倉庫：公開，137 stars（讀取時），預設分支 main，commit 33d891c。
> 技能本體：`skills/pixel-asset-master/SKILL.md`（上游）。

## 這是什麼

一套 2D 像素遊戲素材生成的標準化工作流技能。把遊戲設計說明（文字或參考圖）變成遊戲可用的像素素材：角色精靈、地图瓦片、道具圖示、UI 元件、特效序列幀、背景場景，並輸出成個別 PNG 與精靈圖集（sprite sheet），附調色板檔案與素材清單。適用 Unity、Godot 等主流引擎，也適用網頁遊戲。

核心流程（嚴格依序，不可跨階段打包、不可預先做後面步驟）：

`遊戲說明 → 建立專案 → 風格確認 → 策略六維確認 → [圖片生成] → 執行生成 → 後處理 → 匯出`

## 什麼時候用

當使用者說「做像素素材」「生成遊戲精靈」「做瓦片」「做精靈圖」、或提到 pixel-asset-master 時使用。

## 執行紀律（上游強制）

- 步驟必須依序執行，前一步的輸出是下一步的輸入。
- 標示 ⛔ BLOCKING 的步驟要完全停下，等使用者明確回覆再繼續。
- 每個步驟開始前先核對該步驟的 GATE 前置條件。
- 生成像素圖的那一步必須由當前主代理全程做完，不可交給子代理。
- 每生成一個素材前，必須重讀 `spec_lock.md`；所有顏色、尺寸、調色板都以該檔為準。

## 七步流程摘要

1. **來源處理**：收遊戲設計說明。文字直接當設計 brief；參考圖用 `palette_analyzer.py` 分析風格、調色板、尺寸；遊戲設計文件抽出素材需求清單。產出：結構化的素材需求清單。
2. **專案初始化**：`python scripts/project_manager.py init <專案名> --size 32x32 --palette <調色板>`。專案存於 `projects/<名>_<尺寸>_<日期>/`，結構為 `design_spec.md`（人類可讀設計說明）、`spec_lock.md`（機器可讀執行契約）、`images/`（參考圖）、`assets/`（characters / tiles / items / ui / effects / backgrounds）、`animations/`、`sheets/`、`notes/`、`exports/`。有參考圖時用 `import-sources` 匯入。
3. **風格確認**：提供風格選項讓使用者選（⛔ BLOCKING）：NES 經典（16x16/32x32，每精靈 4–8 色）、SNES 復古（32x32/64x64，8–16 色）、現代像素（32x32/64x64，16–32 色）、極簡（8x8/16x16，2–4 色）、高密度細節（64x64/128x128，24–48 色）、高解析像素（256x256/512x512，64–96 色）、電影像素（1024x1024/2048x2048，128–256 色）。
4. **策略六維確認**（⛔ BLOCKING）：一次確認六項——畫布尺寸（8x8 至 2048x2048 預設，角色精靈圖建議 ≥64x64）、素材總數、目標平台（Unity / Godot / RPG Maker / 網頁等）、調色板（指定或由參考圖自動推導）、美術子風格（描邊／無描邊／抖動／賽璐珞）、動畫需求（面向：4 向／8 向／側面／單面；動作清單；每動作幀數）。常見動作與典型幀數：idle 2–4、walk 4–6、run 6–8、jump 4–6、fall 2–4、attack 4–6、hurt 2–3、die 4–6、cast 4–6、interact 2–4、climb 4–6、crouch 2–3、roll 4–6、swim 4–6。確認後產生 `design_spec.md` 與 `spec_lock.md`。
5. **圖片取得**：已有參考圖就跳過；需要更多參考可用 `image_gen.py` 或網路搜尋；不需要就直接依描述生成。
6. **執行生成**：依序逐一生成像素 PNG（先視覺建構、再用 `asset_validator.py` 做品質關卡、再寫每素材的設計筆記）。每素材生成前重讀 `spec_lock.md`，用宣告的畫布尺寸與調色板（必要時量化），存到對應 `assets/` 子目錄。
7. **後處理與匯出**：`finalize_assets.py`（量化、清邊、索引）→ `sprite_sheet.py`（打包精靈圖集）→ 匯出 `exports/<專案名>_<時間戳>.zip`，內含個別 PNG、圖集、調色板檔（GPL/PAL/ACT）與 `manifest.json`（尺寸、調色板、動畫 metadata）。

## 瓦片生成硬性標準（上游強制，9 條）

瓦片最容易看起來假，必須全部滿足：預設 64x64 RGB、地面瓦片無透明；嚴格量化到宣告調色板，禁抗鋸齒、半透明邊、超色漸層；可重複地形禁用明顯幾何圖案（置中十字、四等分、規律波浪、水平條紋、對稱角落圖案等），改用 Voronoi 不規則格、低頻雜訊、隨機色塊、隨機行走裂縫等；多層色彩分佈約 70% 主色、15% 深色、10% 淺色、5% 強調色；低頻值雜訊（兩八度）且邊緣要包覆以無縫平鋪；特徵點（裂縫、礦脈、苔蘚等）總像素 ≤1%；全屏看要平靜連續，禁椒鹽雜訊與白色斑點，地面／地下瓦片禁白色／近白像素；邊緣顏色與內部在 ±1 調色板階內，禁黑色邊框線；完成前用 2x2 拼貼驗證無縫、與相鄰瓦片過渡自然、旋轉 90°／翻轉後看起來不同、已量化到精確調色板、特徵密度 ≤1%。

## 配套工具（上游 scripts，未複製、未執行）

- `project_manager.py`：專案 init / validate / 管理
- `palette_analyzer.py`：調色板抽取與驗證
- `asset_validator.py`：像素素材品質檢查
- `sprite_sheet.py`：精靈圖集打包與匯出
- `image_gen.py`：多供應商 AI 圖片生成（可選）
- `finalize_assets.py`：後處理（量化、清理、索引）

前置需求（上游）：Python 3.8+、Pillow（`pip install -r requirements.txt`）。

## 模板與參考（未複製）

- 調色板庫：`templates/palettes/palettes_index.json`
- 尺寸預設：`templates/sizes/sizes_index.json`
- 精靈模板：`templates/sprites/sprites_index.json`（角色、瓦片、道具、UI）
- 獨立工作流：`workflows/create-palette.md`（調色板建立）、`workflows/batch-animate.md`（批次動畫幀生成）
- 角色切換：步驟 1–3 協調者、步驟 4 策略家（`references/strategist.md`）、步驟 5 圖片生成（`references/image-generator.md`）、步驟 6 執行者（`references/executor-pixel.md`）、步驟 7 後處理（`references/shared-standards.md`）；切換前宣告 `[Role Switch: <角色>]`。

## 回應語言

回覆語言跟使用者輸入一致；`design_spec.md` 必須維持原本英文模板結構，內容值可用使用者語言。

## 安全注意事項

- 本地優先：專案檔與生成素材預設存在本機 `projects/`；是否用到外部圖片生成 API，取決於使用者自己選擇接的 AI 工具／圖片供應商。
- 圖片生成是可選路徑；若使用 `image_gen.py` 的多供應商生成功能，需要使用者自備該供應商的 API key，絕對不要把真實 key、token、私人帳號資料寫進專案或 commit；倉庫的 `.env.example` 只是模板，`.env` 與真實 key 不可提交（上游 README「What Should Not Be Committed」亦明列）。
- 本技能不需要任何 key 即可使用其流程、模板與驗證部分；不要在對話中索取或存放 key。
- 上游 SKILL.md 的瓦片參考實作提及一條作者本機 Windows 路徑（`e:/神譜拾遺/...`），那只是作者本機範例路徑，不可照抄、也與本環境無關。

## 已知限制（本次學習）

- 只完整讀了 README（含 README_CN 存在但未逐字讀）與核心 SKILL.md 全文；`references/`、`templates/`、`workflows/`、`scripts/` 的檔案皆未複製、未執行、未逐行審查，使用時需回來源取用並先檢查。
- 上游輔助 Python 腳本未在本環境安裝、執行或驗證；Pillow 等依賴未安裝或檢查。
- 範例圖片與 sprite sheet（bamboo、sakura、willow、tile 系列等）未複製。
- 本摘要為改寫版，非逐字複製；細節（例如完整調色板清單、尺寸預設值、精靈模板佈局）以來源倉庫為準。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
