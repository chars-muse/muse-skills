# Verify Production Delivery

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
