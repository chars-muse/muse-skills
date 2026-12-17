---
name: algorithmic-art
description: "Use when the user asks for generative art, algorithmic art, flow fields, particle systems, or art made with code. Delivers an algorithmic philosophy plus one self-contained p5.js HTML piece. 生成藝術、演算法藝術、粒子、流場。"
---

# Algorithmic Art

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`0381ab7d`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## When to use this skill

- Use this skill when the user asks for art made with code, generative art, algorithmic art, flow fields, or particle systems.
- Create original algorithmic art and never copy an existing artist work.
- Deliver an algorithmic philosophy as a markdown file and the finished piece as one self contained HTML file with inline p5.js.

## Create the algorithmic philosophy

- Name a movement in one or two words, such as Organic Turbulence or Quantum Harmonics.
- Write the philosophy in four to six paragraphs that cover computational processes, noise and randomness, particle behavior, temporal evolution, and parametric variation.
- Stress craftsmanship in the philosophy so the final algorithm looks refined through countless iterations by someone at the top of the field.
- Keep the philosophy specific about direction and concise enough to leave room for interpretive implementation.

## Find the conceptual seed

- Identify the quiet conceptual thread in the original request before you write code.
- Weave that thread into parameters, behaviors, and emergence patterns without announcing it.
- Let a person who knows the subject feel it intuitively while everyone else sees a strong generative composition.

## Build the p5.js piece

- Read `templates/viewer.html` first and use it as the literal starting point.
- Keep the fixed sections exactly as shown, including layout, sidebar structure, seed controls, and action buttons.
- Replace only the variable sections, namely the p5.js algorithm, the parameter object, and the parameter controls.
- Use seeded randomness with `randomSeed` and `noiseSeed` so the same seed always produces the same output.
- Define tunable parameters for quantities, scales, probabilities, ratios, angles, and thresholds.
- Keep the algorithm, parameters, and UI controls inline in one HTML file and load p5.js from its CDN.

## Add exploration controls

- Show the current seed and add previous, next, random, and jump controls.
- Add sliders for numeric parameters and color pickers where the palette should be adjustable.
- Add regenerate, reset, and download PNG buttons that all work.
- Update the art in real time when a parameter changes.

## Source and safety

- Source the method from the algorithmic art skill in the Anthropic skills repo at https://github.com/anthropics/skills/tree/main/skills/algorithmic-art
- The viewer template and generator reference are copied under `templates/` in this skill folder.
- This skill asks for no password, API key, or credential and sends no user data anywhere.
- It loads p5.js from a public CDN at runtime, which is the only outside fetch in the finished piece.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
