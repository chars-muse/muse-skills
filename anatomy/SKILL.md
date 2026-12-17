---
name: anatomy
description: "Use when 要把一個概念或想法講清楚、做互動圖解或等距機器圖：把概念做成一台真的會動的機器（isometric machine figure），零件的運動就是解釋，不用方框箭頭流程圖。"
---

# Anatomy Interactive Machine Diagrams

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`f1b807b7`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## Name the idea, not the drawing

- Ask the user to name the idea in one line and invent a real machine whose working is the concept, instead of drawing boxes and arrows.
- State in one sentence what moves and what that motion means.
- Use the idea itself as the prompt and only name the object when the user already knows it, adding the true numbers that matter.
- Add the word interactive for a figure that answers the pointer and keyboard, WebGL for fire, water, plasma, moving air and light, and 3D for parts that really turn in depth.

## Follow the one rule

- Keep the object as the explanation and do not use floating labels, leader lines, balloons or arrows.
- Build a recognisable machine from many small parts that each do something, with at least forty parts grouped into base, structure, mechanism, controls and one lit subject.
- Collect the real numbers and behaviour first and write them as a small model that the motion and the readout both read.
- Never copy a reference picture and use a reference only for finish, materials and mood.

## Size the work before building

- Size a request as a Figure with 40 to 80 parts, a Hero with 80 to 150 parts, or an Epic for a whole vehicle, building or plant.
- Build a Figure without asking, announce a Hero first and then build it, and never start an Epic without the user because it takes six hours or more.
- Put a working page in the browser within the first hour and spend the remaining time deepening it.

## Draw with the fixed rules

- Use one isometric camera looking down at 30 degrees from a corner, with parallel edges staying parallel.
- Paint every part as a solid in depth order so what is in front hides what is behind, with no see through edges.
- Shade each side by the way it faces the light, with a lighter top, and light exactly one part, the one the reader should watch.
- End every line on a face, another line or a dot, keep text out of the drawing apart from one tiny engraved label at most, and keep every readout true to the model that moves the parts.
- Build the geometry once, paint back to front, frame the figure in a card with a title, interaction hint and live readout, and make it live with calm time based motion, an idle tour, pointer and keyboard input, and stillness under reduced motion.

## Verify like a critic

- Check screenshots, contact sheets and crops at four times magnification and fix faults such as a cable passing through a duct or a blade folding into a sliver.
- Treat the first figure as a draft, play with it, notice what feels off, say so, and ask again.
- Offer a printable version on A4 or US Letter when the user asks, using the same page and model in poster, drawing or handout form.

## Reuse a figure in code

- Output framework free TypeScript that produces SVG and HTML, or React components for a React or Next.js site, in a dark or a light theme.
- Reuse a finished figure from the `anatomy-figures` package and import only the figure needed, with one of the dark, light, paper, blueprint or sepia themes or custom colour tokens.
- Use the custom element form when the page has no React.

## Source and safety

- Source is the official site at https://skills.wheresryan.sh/anatomy and the licence is MIT for the skill and for the figures.
- Install the skill with `npx skills add wheresryan22/anatomy` or download the skill zip and unzip it into the skills folder, as described on that site.
- This file is a summary written from that official site, because the full upstream SKILL.md ships inside the downloadable skill zip and was not read as a plain file during learning, so check the downloaded skill before relying on details not covered here.
- No password, API key or credential request was found on the site pages read during learning, and the skill produces local SVG, HTML and TypeScript code with no data upload described on those pages.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
