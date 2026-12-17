---
name: pixelforge
description: "Use when 批量產像素素材：技能與道具圖示、九宮格 UI、特效 VFX、地圖瓦片 autotile、多方向行走圖：純 Python 像素素材引擎，鎖同一色票，匯出 Aseprite/Godot/Unity/Phaser/GIF。"
---

# PixelForge（純 Python 像素素材引擎）

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`1b086fa0`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：github.com/ervareza/agent-skill-pixel-art（26 stars，MIT，2026-12-12 查證）。純 Python＋Pillow 的像素素材引擎：8 個引擎模組、21 個 CLI、15 層角色 rig、16 色票、67 個自動測試。零外部二進位依賴。

## When to Use

- 批量產像素素材：技能圖示、RPG 道具圖示、九宮格 UI、技能特效（VFX）、地圖瓦片（Wang/Blob autotile、等角）。
- 技能庫 MMORPG 模式：產 16×16/32×32 技能節點圖示、成就徽章、經驗寶石、任務圖示，全部鎖同一色票保持一致。
- 多方向行走圖（1/2/4/8 向、8–128px、2–60 幀）與匯出 Aseprite/Godot/Unity/Phaser/RPG Maker/GIF/Indexed PNG。

## Prerequisites

- Python 3.9+ 與 Pillow>=9.0.0（上游 requirements 只此一項）。使用前先審 scripts/ 腳本再跑。

## Procedure

- 先看預設與色票：pixel_studio.py info 列引擎預設與 16 色票，選定全專案共用色票（如 endesga-32）再產圖。
- 角色：character_gen.py 指定 archetype、尺寸、方向數、動作（idle/walk/run/attack/cast/hurt/die）、幀數/fps、色票；15 層 rig（shadow/cape/torso/head/hair/sword/outline 等）可逐層匯出換裝。
- 圖示與 UI：assets 模組產 RPG 道具與 9-slice UI 元件；小尺寸（8×8–16×16）先確保剪影可讀再上色。
- 瓦片：tileset_gen.py 產 Wang 16/Blob 47 autotile 與 2:1 等角地塊（無縫靠 toroidal FBM/Voronoi）。
- 特效：vfx_gen.py 種子化程序特效（爆炸/火焰/傳送門等 12 種），同種子可重現。
- 清洗：sprite_clean.py 把 AI 生成的髒 PNG 清成嚴格色票鎖定的像素圖（去棋盤格背景、色票映射）。
- QA：qa 模組自動檢查 AA、孤兒像素、色票外顏色、鋸齒/雙像素、裁切、循環衛生、無縫性；產圖後必跑 QA 再交付。
- 匯出：exporters 寫原生 .aseprite、Godot .tres、Unity/Phaser JSON、RPG Maker 3×4、GIF、Indexed PNG；網頁用 GIF/PNG＋image-rendering: pixelated。

## Pitfalls

- 星數低（26），引擎是程序化生成，角色美感上限不如手繪/AI 母圖路線；圖示與瓦片最適合，角色主視覺考慮 sprite-forge 路線。
- 不鎖色票批量產圖會每張色調不一；全專案先定色票。
- 跳過 QA 直接交付會混入孤兒像素與色票外顏色，小圖放大立刻現形。

## Verification

- QA 檢查全過（無孤兒像素、色票內、循環乾淨）；圖示在實際顯示尺寸（1x 與放大）都可讀；匯出檔在目標環境開啟正常。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
