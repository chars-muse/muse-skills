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

## Safety

- Source the method from the webapp testing skill in the Anthropic skills repo at https://github.com/anthropics/skills/tree/main/skills/webapp-testing
- The bundled helper starts local servers and checks localhost ports only, and it asks for no password, API key, or credential.
- It sends no user data to any outside service.
- The helper and examples are copied under `scripts/` and `examples/` in this skill folder.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
