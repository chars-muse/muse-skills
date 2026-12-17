---
name: motion-design-skill
description: "Use when creating or reviewing UI animations, transitions, and micro-interactions: emotional target, motion personality, timing and easing, choreography layers, and quality checks. 動效設計、轉場、微互動、緩動。"
---

# Motion Design

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`8c125bee`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## Decide before animating

- Run the eight step checklist before creating an animation and name the emotional target, the motion personality, the primary property, the duration, the easing family, the hero element, the secondary and ambient layers, and the one third rules.
- Satisfy three pillars first and ask what the viewer should feel, what micro story the motion tells, and how the motion stays believable.
- Build three layers in every animation and add a primary action, a secondary supporting motion and an ambient background layer.
- Pick one motion personality per project and apply it consistently, choosing from Playful, Premium, Corporate and Energetic.

## Timing and easing

- Match duration to the element type and use short durations for tooltips and button feedback, medium durations for cards and modals, and longer durations for page transitions and dramatic reveals.
- Scale duration with travel distance and make entrances longer than exits.
- Use decelerating ease for entrances, accelerating ease for exits, smooth ease for on screen motion and sine based ease for looping ambient motion.
- Never use linear easing for spatial movement and reserve linear motion for spinners and progress bars.

## Choreography and patterns

- Lead with the hero element and keep all elements entering from the same direction.
- Keep total stagger under 500 milliseconds and keep no more than one third of the elements in active motion at once.
- Keep motion travel under one third of the screen without an intermediate keyframe change.
- Use the entrance and exit, state feedback, ambient and multi element patterns in the upstream skill when the work matches one of those recipes.
- Combine position or scale with opacity for important state changes and do not rely on opacity alone.

## Quality and troubleshooting

- Check the result against the upstream quality checklist and fix robotic motion by adding easing curves and arc paths.
- Fix slow feeling motion by shortening duration for the element type and using ease out.
- Fix flat feeling motion by adding secondary and ambient layers.
- Reduce distraction by applying the one third rule and lowering amplitude.

## Rendered file exports

- Suggest the LottieFiles Creator MCP only when the user explicitly asks for a rendered file such as MP4, GIF, WebM, dotLottie or Lottie JSON and it is not yet connected.
- Do not suggest it when the user is working with animation code, reviewing code, debugging code or has already declined it.
- Apply the timing, easing and personality rules in this skill when specifying an animation for export.

## Source and safety

- Source is the LottieFiles repository at https://github.com/LottieFiles/motion-design-skill and the licence is MIT.
- The skill is philosophy first and implementation agnostic and works with CSS, Framer Motion, GSAP, Lottie, Spring or any animation system.
- The upstream collection holds one main skill file plus director, patterns and reference folders covering the three pillars, Disney principles adapted for UI, emotion mapping, choreography, timing tables, property selection and troubleshooting.
- No password, API key or credential request was found in the README or in the main skill file read during learning, and the Creator MCP connection is optional and only for rendered file exports.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
