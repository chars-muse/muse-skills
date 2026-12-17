---
name: ui-ux-pro-max
description: "Use when the task involves UI structure, visual design decisions, interaction patterns, or UX quality control: new pages, components, design systems, color, typography, accessibility, responsive layout, charts. UI/UX 設計指導與查詢。"
---

# UI UX Pro Max

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`90d9056a`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 新增「Choose selection controls by option count」與「Progressive disclosure and settings structure」兩節：依選項數選控制項（2–5 分段、6+ 下拉、30+ 加搜尋）、漸進揭露兩層上限、同功能單一入口、設定頁分組與搜尋、三狀態、捲到底完整可見、手勢可發現性。依據 Material 3、Apple HIG、NN/g 研究。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## When to use this skill

- Use this skill when the task involves UI structure, visual design decisions, interaction patterns, or user experience quality control.
- Use it for new pages, components, design systems, accessibility, responsive layout, typography, color, charts, and stack specific UI work.
- Skip it for pure backend logic, API and database design, infrastructure, or non visual scripts unless the task changes how something looks, feels, moves, or is interacted with.

## Decide what matters first

- Put accessibility first and check contrast at 4.5 to 1, alt text, keyboard navigation, and aria labels.
- Check touch targets at 44 by 44 pixels or larger, spacing of 8 pixels or more, and loading feedback.
- Check performance with WebP or AVIF images, lazy loading, and reserved space so layout shift stays low.
- Match the style to the product type, keep it consistent, and use SVG icons instead of emoji.
- Build mobile first, add a viewport meta tag, and avoid horizontal scroll and fixed pixel container widths.
- Use a base font size of 16 pixels, a line height of 1.5, and semantic color tokens instead of raw hex values in components.

## Query the local design data

- Run the bundled search tool from the directory that holds this skill with `python3 scripts/search.py "<query>" --domain <domain>`.
- Keep each query to one dominant intent with two to five meaningful terms and one useful constraint.
- Choose the smallest search mode that fits the request and verify the returned domain, top result, and fit before you apply it.
- Retry once with a narrower rewrite or an explicit domain or stack when the output is empty or off topic.
- State plainly when no verified match was found and label any general guidance as a fallback.

## Build a design system

- Use `--design-system` when a new project or page needs a coherent product wide visual direction.
- Run `python3 scripts/search.py "<product type> <industry> <keywords>" --design-system -p "Project Name"` to get pattern, style, colors, typography, effects, and anti patterns.
- Add `--persist` with `--output-dir` pointed at the project root to save a MASTER file and page overrides.
- Add `--tokens dtcg` or `--tokens css` with `--design-system` to export machine readable design tokens.
- Read an existing MASTER file before you regenerate it and never use `--force` without explicit user authorization.

## Choose selection controls by option count

- 2 to 5 short, fixed single-choice options: segmented control or one row of buttons, every choice visible at a glance.
- 6 or more options, long labels, or counts that can grow (names, dates, tallies): a select menu or dropdown. Mark single selection with a trailing checkmark, multi-select with leading checkboxes. Past roughly 30 options, add search at the top of the menu with a clear no-results state.
- A select holds a value and shows the chosen value in the field; a dropdown menu holds commands that fire immediately. Do not mix the two intents in one control.
- Binary settings: switch when the change applies immediately, checkbox when it applies on submit. Never fake a toggle with two buttons.
- Filter chips (Material 3) suit zero-or-many filtering above a list and apply immediately; for exactly-one-of-a-few, a segmented control is clearer. Selected state needs a checkmark, fill, or outline change, never color alone.
- Tabs switch content pages and set nothing; a segmented control sets a value or switches the view of the same content.

## Progressive disclosure and settings structure

- Keep frequently used options on the first layer; defer advanced or rare ones behind one clearly labeled reveal. The label must say what is inside (information scent), not just "More".
- Limit disclosure to two levels. Needing a third level means the feature set should be simplified or regrouped, not nested deeper.
- One entry point per function per screen. The same action appearing in a group header, a toolbar, and an overflow panel is a layout defect; keep one and remove the rest.
- Settings pages: group by the user's mental model (aim for 7 or fewer items per group), frequent settings first, destructive or irreversible actions in their own clearly separated group, search once the total passes roughly 20 items. Every row shows its current value; instant-apply settings get no save button, saved settings say so.
- Every list or data region ships three non-happy-path states: empty (why it is empty plus a next action), loading (skeleton or progress past about 1 second), error (plain-language cause plus retry). Never a blank screen or an endless spinner.
- Every scrollable region must scroll fully to its end: last item completely visible with at least safe-area plus 16px of clearance, a visible scroll affordance, and fixed headers or footers that never cover content.
- Gesture-only actions (long press, swipe, double tap) need a visible alternative entry or a first-use hint. Every tap gets visual feedback within 100ms; async actions show progress and a success or failure result.

## Supplement a focused concern

- Use `--domain` for a focused concern, such as `ux` for error handling, `color` for palettes, `typography` for font pairings, `icons` for icon guidance, `gsap` for animation presets, and `chart` for charts.
- Use `--stack` with the stack detected from the project, such as react, nextjs, vue, svelte, astro, angular, laravel, flutter, or html-tailwind.
- Detect the stack from the project files and never assume a stack when none is detectable.
- For right to left interfaces add `--rtl` and respect the returned rtl level before you recommend a style.

## Before you deliver

- Read the bundled pro rules and run the pre delivery checklist for icons, interaction feedback, light and dark contrast, safe areas, and accessibility.
- Check the critical and high impact rules a second time for accessibility, touch, performance, style, and layout.
- Say what you verified and label anything still untested.

## Source and safety

- Source the method from the UI UX Pro Max skill at https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- The bundled search tool runs locally in Python 3 with no external dependencies and the base stack runs with zero secrets.
- Extra integrations such as Figma, shadcn, and 21st-dev Magic are opt in only and need their own keys, so do not enable them unless the user asks.
- This skill asks for no password or credential by itself and sends no user data anywhere.
- The full data files live in the source repo, so clone it when you need the bundled search data and scripts.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
