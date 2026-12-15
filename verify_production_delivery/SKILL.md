# Verify Production Delivery

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`5035f974`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## Define done before you build

- Write down the exact result the user should see, including counts, date range, sources and exclusions, before you change anything.

- Treat a test run, a local preview and a successful background task as evidence about that environment only. None of them proves the production result changed.

- Split a heavy background job into small single purpose jobs when one run must fetch, filter, translate and store from several sources. A job that ends mid run with no result is a failed delivery, not a partial success.

## Verify the production state

- Read back the production data after the change and compare the count and the newest items against the state before the change.

- Check that the items the user asked for are present by name or date, not only that some items arrived. A rising count can still hide the wrong items.

- Verify an inserted item in the destination store by its record id or exact title before you say it was added. A notification about an item, a successful fetch and a rising total are not proof the item is stored and rendered.

- Treat each store as separate until you prove otherwise. The space preview, the internal database, an exported data file, a hosted copy and the public link can each hold a different state, so check every store your claim names.

- Sample the new items for filter precision and remove anything outside the requested subject, type or date range before you report success.

- Verify ingested photos and media by looking at the frame itself. Accept an item only when the requested subject is clearly visible, and reject storefronts, merchandise, posters, illustrations and other people even when the caption names the subject.

- Check each source separately when several sources feed one result. One source returning nothing can be hidden by another source returning plenty.

- Confirm a requested backfill actually covered its full date range. Same day results do not prove an earlier range was processed.

- Verify source limits before you set thresholds on them, such as fixed image sizes, missing pagination or delayed feeds. A threshold above what a source can return silently blocks everything from that source.

## Exercise every entry point

- Open every tab, card type and button that should reach the new behavior, not only the one path you built first. A detail view wired to one list and missing from another is a common miss.

- Check the phone sized layout for stretched cards, oversized gaps, headers repeated where they do not belong and controls covering the content.

- Test scroll and hide behaviors on the element that actually scrolls in the built page. Listening on the wrong container passes a quick check and fails for the user.

- Watch any loading state through to completion in the real page. A refresh that finishes on the server while the page keeps spinning is not finished for the user.

- Cap repeated work such as translation or download retries, reuse stored results for unchanged items, and poll for completion with a timeout so a stuck state surfaces instead of spinning forever.

## Publish a public mirror

- Scan the mirror before the first share for the user's name and identifiers, third party account handles and captions, and external social links. Publish only after the scan returns zero hits, and say the scan result when you report the publish.

- Edit only the mirror when the task is about the mirror. Read back the original after the edit and confirm it is unchanged before you report.

- Open the actual public link in a fresh check after sharing and compare its title, counts and sync time against the internal state. A shared page can serve a snapshot taken at share time and can block outside data fetches, so internal freshness never proves public freshness.

- Bake the current data and its sync time into the mirror at share time when the public page cannot fetch live data. Claim an automatic public update only after you watch one full cycle change the public link end to end.

- Stop after a platform review block. Make at most one diagnostic attempt to confirm the cause, then report the blocker with clear options and ask the user how to proceed before any further share attempt.

- Remove blocked material plainly when the user chooses that route. Never encode, hide or re-add blocked links or handles under a new name or button to get past review.

## Report what you verified

- State the production count, source mix and date coverage you actually read back, in plain numbers.

- Report each store separately when more than one is involved, such as the internal count, the exported file count and the public link sync time you saw on the public link itself.

- Name anything still unconfirmed, such as a check that only the user's phone can settle, and ask for that check instead of presenting the work as fully done.

- Never promise that a one time approval or a one time sync will carry forward to later runs until a later run proves it. Say the carry forward is unverified and name the first run that will test it.

- When a platform limit blocks the requested result, say so plainly and ask how the user wants to proceed before trying a different workaround.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Pair this check with the webapp testing skill when a local page needs scripted browser tests and screenshots before it ships.

- Keep a short before and after snapshot of counts and newest items for recurring jobs, so each run can prove what it added.

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
