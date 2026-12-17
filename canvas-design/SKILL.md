---
name: canvas-design
description: "Use when the user asks for a poster, static visual art, or a design piece. Creates original visual designs delivered as PDF or PNG with a design philosophy. 海報、視覺設計、靜態圖像創作。"
---

# Canvas Design

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`14f1fd70`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## When to use this skill

- Use this skill when the user asks for a poster, a piece of art, a design, or another static visual piece.
- Create original visual designs and never copy an existing artist work.
- Deliver a design philosophy as a markdown file and the finished piece as one PDF or PNG file.

## Create the design philosophy

- Name a movement in one or two words, such as Brutalist Joy or Chromatic Silence.
- Write the philosophy in four to six paragraphs that cover space and form, color and material, scale and rhythm, composition and balance, and visual hierarchy.
- Keep text in the philosophy about visual expression and spatial communication, not about layouts or templates.
- Stress craftsmanship in the philosophy so the finished work looks labored over with care by someone at the top of the field.
- Keep the philosophy generic enough to guide interpretation and leave room for creative choices.

## Find the subtle reference

- Identify the quiet conceptual thread in the original request before you draw anything.
- Weave that thread into form, color, and composition without announcing it.
- Let a person who knows the subject feel it intuitively while everyone else sees a strong abstract composition.

## Create the canvas

- Make one single page that is highly visual and design forward unless the user asks for more pages.
- Use repeating patterns and perfect shapes and let a limited color palette feel intentional and cohesive.
- Keep text minimal and treat it as a visual element, with nothing falling off the page and nothing overlapping.
- Use different fonts for text and search the bundled canvas fonts in the source repo for a design forward choice.
- Check every element for breathing room, clear separation, and proper margins before you finish.

## Refine the work

- Take a second pass and refine what already exists instead of adding more graphics.
- Make the existing composition more cohesive and extremely crisp while keeping the philosophy and minimalism intact.
- Stop when the piece looks pristine and ready to display, then deliver the PDF or PNG beside the philosophy file.

## Source and safety

- Source the method from the canvas design skill in the Anthropic skills repo at https://github.com/anthropics/skills/tree/main/skills/canvas-design
- Read the source before you copy any detail from it and do not paste its full text into a reply.
- This skill asks for no password, API key, or credential and sends no user data anywhere.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- Use the source repo above for the bundled fonts and the full method when the summary here is not enough.

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
