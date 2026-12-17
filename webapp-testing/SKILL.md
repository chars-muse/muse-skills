---
name: webapp-testing
description: "Use when testing a local web app with Playwright: verify frontend behavior, debug UI, capture screenshots, and read browser logs on localhost. 網頁測試、前端驗證、截圖除錯。"
---

# Webapp Testing

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`bf4a6d47`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## When to use this skill

- Use this skill to test a local web application with Playwright, verify frontend behavior, debug UI behavior, capture screenshots, and view browser logs.
- Test only apps the user owns or asked you to test, and test only on localhost or a local file.

## Choose the approach

- Read the HTML file directly to identify selectors when the app is static HTML.
- Treat the app as dynamic when direct reading fails or is incomplete.
- Start the server with the bundled helper when no server is running yet.
- Run `python3 scripts/with_server.py --help` first to see usage, then run the helper as a black box.
- Use the helper for one server or for several servers, such as a backend and a frontend together.

## Write the Playwright script

- Write native Python Playwright scripts with `sync_playwright()` and always close the browser when done.
- Launch Chromium in headless mode and wait for `networkidle` before you inspect a dynamic app.
- Take a screenshot or inspect the DOM, identify selectors from the rendered state, and then execute actions with those selectors.
- Use descriptive selectors such as text, role, CSS selectors, or IDs.
- Add waits with `wait_for_selector` or `wait_for_timeout` where the page needs time to settle.

## Use the bundled helper

- Start one server with `python3 scripts/with_server.py --server "npm run dev" --port 5173 -- python your_automation.py`.
- Start several servers by repeating the `--server` and `--port` pair for each server.
- Keep only Playwright logic in your automation script because the helper manages server lifecycle.
- Run scripts with `--help` first and do not read large helper source files into context unless a custom solution is truly necessary.

## Verify touch drag and pressed states

- Probe tools often lack swipe and drag operations, so gesture smoothness and press feedback end up unverified. Verify them with real touch events in headless Chromium instead of claiming smoothness from code review.
- Run the bundled verifier: `python3 scripts/touch_drag_verify.py --url <url> --track-selector <pager-track> --indicator-selector <tab-indicator> --press-selector <press-targets> --out-dir <dir>`. It dispatches CDP touch events in fixed steps and records positions per step.
- Finger-follow check: the tracked element must move 1:1 with the finger at every step (within 2px). A jump at direction lock or a discrete page switch fails.
- Indicator check: a tab indicator must interpolate proportionally during the drag and slide on tap switches. A snapping indicator reads as jumpy even when pages move smoothly.
- Settle check: on release the track springs exactly onto a page boundary; a short drag springs back to the original page. Record the settled transform, not just a screenshot.
- Pressed-state check: hold touchstart on each press target and screenshot the active frame. Grey tap-highlight boxes only appear mid-press, so resting screenshots cannot prove the fix. Require `* { -webkit-tap-highlight-color: transparent !important; }` plus transparent button bodies when a grey box appears.
- Frame timing caveat: headless screenshot capture starves frames and inflates per-frame deltas. Judge continuity from recorded positions (monotonic, proportional), and drive spring animations from real elapsed time so settle duration is frame-rate independent.
- Screenshots land in the output dir: mid-drag (two pages side by side), settled, and one pressed frame per target. Attach them as the verification evidence.

## Safety

- Source the method from the webapp testing skill in the Anthropic skills repo at https://github.com/anthropics/skills/tree/main/skills/webapp-testing
- The bundled helper starts local servers and checks localhost ports only, and it asks for no password, API key, or credential.
- It sends no user data to any outside service.
- The helper and examples are copied under `scripts/` and `examples/` in this skill folder.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
