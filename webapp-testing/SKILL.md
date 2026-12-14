# Webapp Testing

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
