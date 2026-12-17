---
name: blender-skills
description: "Use when any Blender, bpy, .blend, or 3D asset request comes up — modeling, texturing, rigging, animation, rendering, export. Routes to the matching specialised Blender 5.2+ sub-skill. 3D 建模、綁骨、算繪。"
---

# Blender 3D Skills

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`c25bb382`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## Start with the core skill

- Use this collection first for any Blender, bpy, .blend or 3D asset request and route the work to the matching specialised sub skill.
- Require Blender 5.2 LTS or newer and confirm the installed version before running code, because the 5.x API changes break old tutorials.
- Work in small steps in a live session and print only what is needed, or run headless through the core run in Blender helper.
- Run the environment report as the first call in a session to learn the version, engines, GPU, add ons, units, colour management and scene counts.

## Route the work

- Send scene setup, units, naming, collections and asset libraries to blender-scene-setup.
- Send hard surface modelling, sculpting, retopology and UV work to blender-hardsurface-modeling, blender-sculpting and blender-retopology-uv.
- Send materials, texturing and baking to blender-pbr-materials, blender-texturing and blender-texture-baking.
- Send procedural modelling to blender-geometry-nodes and rigging, faces, animation, clothing and hair to blender-character-rigging, blender-facial-shapekeys, blender-animation, blender-clothing and blender-hair-grooming.
- Send rendering, lighting, stylised shading, environments, time of day and weather to blender-rendering, blender-lighting-lookdev, blender-stylized-npr, blender-environment-kits, blender-time-of-day and blender-weather-fx.
- Send simulation, optimisation, export, video, add on development and pipelines to blender-simulation, blender-game-optimization, blender-export-pipelines, blender-video-editing, blender-addon-development and blender-pipeline-automation.
- Send every finished asset to blender-asset-qa before delivery and use blender-workflow-recipes for end to end playbooks.

## Code rules

- Prefer the data API with `bpy.data`, `bmesh`, mesh attributes and numpy over operators, because operators depend on context and selection.
- Find nodes by type and never by name, because names are localised.
- Read enum values from the RNA definition before assigning them and handle dynamic enums inside try and except.
- Treat one unit as one metre and apply rotation and scale before bevels, modifiers, rigging, physics, baking and export.
- Collect names before applying or removing a modifier or object, because the old Python reference becomes invalid after the change.
- Save explicitly and save a backup copy before destructive batch edits.

## Verify before saying done

- Report numbers instead of adjectives and list tris, objects, materials, dimensions and the output files written.
- Run the asset QA check after any geometry change.
- Look at the result with a live view or with rendered review shots.
- Re read the output and confirm that exported files exist and are not empty.

## Source and safety

- Source is the repository at https://github.com/EL4CTEO/blender-skills and the licence is MIT, with 28 sub skills listed in its README.
- A Blender MCP server is optional, and without one the agent runs Blender in the background.
- No password, API key or credential request was found in the README or in the blender-core skill file read during learning.
- The skill runs Blender Python code on the user's own local files, so run it only on files the user supplied, keep a backup before destructive edits, and never delete data the agent did not create.
- The install scripts, test scripts and validation scripts in the upstream repository were not run during learning, so installation through those scripts remains untested here.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
