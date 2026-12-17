---
name: spritecook-skills
description: "Use when 已連接 SpriteCook MCP 要生成像素精靈、維持風格一致、給角色或動畫換裝換色，或借用其生成工作流（查額度、非同步輪詢、去背拋光）：SpriteCook 精靈生成與匯出 Godot。"
---

# SpriteCook Skills（SpriteCook 精靈生成工作流）

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`6aed9fea`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：github.com/SpriteCook/skills（69 stars，MIT，2026-12-12 查證）。這是 SpriteCook（spritecook.ai）AI 素材生成服務的 agent 技能包：生成精靈、拋光去背、做 UI 套件、動畫化、匯出 Godot。

## When to Use

- 已連接 SpriteCook MCP 時：生成像素精靈、用 reference_asset_id 維持風格一致、用 reskin_character/reskin_animation 給既有角色/動畫換裝換色（不重做動畫）。
- 借用其工作流概念到其他生成管線：先查額度、非同步輪詢、asset_id 清單管理、去背 alpha 門檻拋光。

## Prerequisites

- **需要外部服務**：必須連接 SpriteCook MCP 伺服器並消耗其點數（credits）；技能本身只教用法，不提供生成能力。未連接前只能學方法，不能實際生成。
- 連接外部 MCP 前需使用者同意（查詢與圖片會送到該服務）。

## Procedure

- 生成前先查 credits 餘額，大批量前估算消耗。
- 非同步生成遵守輪詢契約：拿到 asset_id 後輪詢完成，不要重複送出。
- 用 canonical sprite_url（與選用 spritesheet_url）輸出；把可重用的 asset_id 存進本機清單（manifest），之後用 reference_asset_id 鎖風格、edit_asset_id 只改既有素材。
- 模型選擇：新像素精靈/角色用 Nano Banana 2.1；精確尺寸（16–128px）單精靈用 Pixel Engine Image（純文字、已去背）。
- reskin：reskin_character 給動畫角色換色/材質/服裝（同身體不重動畫）；reskin_animation 把成品動畫換外觀存新資產。技能庫 MMORPG 可用來給 다현 像素小人換階段服裝（新手→大師）。
- 拋光：去背後輪廓破損先看已存的 alpha cutoff 設定，用本機 Pillow 小工具比較門檻，選好後經 MCP 存回（不重跑生成、不花點數）；精靈表先拋光再切片，動畫逐幀檢查邊緣閃爍。
- UI 套件：先定概念圖，再生成透明元件表、抽出命名控制項與狀態、定 9-slice 中繼資料。
- 動畫：上傳本機圖拿 asset_id 後動畫化；去背用 remove_background；edge_margin=6 防出框；簡單動作可用 auto_enhance_prompt。

## Pitfalls

- 沒連 MCP 就宣稱能生成是騙人；先確認連接與點數。
- 重跑生成修去背問題是浪費點數：先調 alpha cutoff。
- asset_id 不存清單，之後就無法鎖風格或 reskin。

## Verification

- 生成前 credits 足夠、生成後 asset_id 已入清單；去背邊緣逐幀檢查無閃爍；reskin 後身體/動畫不變、只換外觀。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
