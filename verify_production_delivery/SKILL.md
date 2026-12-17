---
name: verify_production_delivery
description: "Use when 工作做完要交付或宣稱完成前，驗證真的在生產環境生效：空間、公開連結、檔案與排程的實際狀態檢查——完整性、篩選、入口、手機版面、按下與動畫狀態、媒體音軌、公開連結實測。交付驗證、上線檢查、完成確認。"
---

# Verify Production Delivery

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`970ddeb5`（全文 SHA-256 前 8 碼。計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

> 本次更新（2026-12-17）：補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法），修復自然問法搜不到本技能的問題。

## Define done before you build

- Write down the exact result the user should see, including counts, date range, sources and exclusions, before you change anything.

- Confirm the container before you build when a short instruction could mean a tab, a full page, a popup or a separate section. Offer the choices as tappable options and build only after the user picks, because a wrong container wastes the whole build.

- Write the interactive states into the definition of done when the work has them. Name the pressed state, the selected state, the mid gesture state, the animation in motion, each expected audio segment and the lifecycle states of leaving, returning, switching pages and entering or exiting fullscreen, so verification later checks those states and not only the resting page.

- Treat a test run, a local preview and a successful background task as evidence about that environment only. None of them proves the production result changed.

## Verify the production state

- Read back the production data after the change and compare the count and the newest items against the state before the change.

- Re-read scaling totals instead of assuming they are stable. A party total changed from 648 to 749 between two same day checks, so verify a total through at least two independent reads, such as party state and character card, and report the value each surface showed.

- Check that the items the user asked for are present by name or date, not only that some items arrived. A rising count can still hide the wrong items.

- Verify an inserted item in the destination store by its record id or exact title before you say it was added. A notification about an item, a successful fetch and a rising total are not proof the item is stored and rendered.

- Treat each store as separate until you prove otherwise. The space preview, the internal database, an exported data file, a hosted copy and the public link can each hold a different state, so check every store your claim names.

- Sample the new items for filter precision and remove anything outside the requested subject, type or date range before you report success.

- Verify ingested photos and media by looking at the frame itself. Accept an item only when the requested subject is clearly visible, and reject storefronts, merchandise, posters, illustrations and other people even when the caption names the subject.

- Check each source separately when several sources feed one result. One source returning nothing can be hidden by another source returning plenty.

- Confirm a requested backfill actually covered its full date range. Same day results do not prove an earlier range was processed.

- Verify source limits before you set thresholds on them, such as fixed image sizes, missing pagination or delayed feeds. A threshold above what a source can return silently blocks everything from that source.

- Check the oldest item a list or feed actually shows against its intended window. A feed meant to show the latest items fails when month old items surface, even when pagination itself works.

- Treat empty seeded data and missing navigation as proof a specification was not applied, whatever a badge or a report claims. Confirm the data was really seeded from the named source and that navigation reaches it before you accept an applied update.

- Audit counters before you report them. Version markers and fingerprint only patches are not improvements or uses, so exclude batch metadata changes from improvement counts and show the corrected total when a count was inflated.

## Verify the effective surface

- Re-read every file you hand over after you write it. Confirm the new version markers are present and search for the old text you replaced, because a write that never landed leaves the user copying a stale version.

- Read back the remote or published copy after a push or share update. Confirm the change landed there before you report it, and name the revision or sync time you saw on that copy.

- Read an edited document from the start after a structural change. Remove legacy passages that contradict the new flow, especially older instructions placed before the new section, and confirm zero residue before you call the edit done.

- Open every locally stored copy and confirm it reads as plain readable text. An encoded or garbled local copy is a failed store even when a remote link still works.

- Trace each new setting or toggle to the schedule, job or code path that consumes it. Saving a value in the interface is not an effect, so prove a run or a read path actually uses the new value before you say the setting works.

- Separate a running batch, an in progress build and a queued or accepted build from the live build the user sees. Claim a fix is visible only after the live build identifier, version or timestamp confirms it, tell the user which build to check, and after a worker overload, a failed build or a terminated run re-check the live build and re-run the repair before you report anything.

- Treat a restarted or overloaded verification tool as no evidence. Check whether the inspection actually landed before retrying, and never convert a dispatched but unfinished check into a pass.

- Verify the layer you actually changed when a visual defect persists. A claimed fix to the wrong layer leaves the user seeing the same defect, so inspect the rendered result again before you report the fix.

- Prove a version or update badge from an actual version comparison. A failed or skipped check must never display as latest, and a current build must never display as update available.

## Exercise every entry point

- Open every tab, card type and button that should reach the new behavior, not only the one path you built first. A detail view wired to one list and missing from another is a common miss.

- Dismiss first run overlays before judging a first screen. An onboarding modal can cover the main panel in a fresh capture and look like missing content, so capture again after skipping it and treat DOM text as supporting evidence until the unobstructed screen is seen.

- Inspect the phone layout at real device width before delivery. Confirm nothing is clipped by fixed buttons or safe areas, labels and their numbers do not break apart, long text splits into lines instead of being cut off at an edge, and no stretched cards, oversized gaps, repeated headers or controls cover the content. Measure numeric grids at narrow width too, requiring scrollWidth no greater than clientWidth at 320 to 360 pixels for dates and long numbers in multi column cards, with clamp sized text or a break at a hyphen.

- Check every scrolling row, popup, sheet, panel and page region in both directions for a visible affordance such as a peek of the next item or an arrow. Scroll each one to the end, confirm the last item is reachable and not hidden under a fixed bar, and confirm a visible way back such as a floating back to top control or persistent navigation, then use it. A detail page must also offer a working route back to its list, because a scrollable region with no hint reads as fixed to the user.

- Confirm new content does not push the primary element below the fold. A speech bubble, heading or main control squeezed under other content fails the layout even when nothing is clipped.

- Open every popup, sheet and modal on the phone layout. Confirm it is centered or anchored as intended, its top is not clipped, and it closes or stays open with a reason exactly as the action outcome requires.

- Compare previews with the real rendered output when both exist. A preview card and the chat card it predicts must match in content and layout, and any difference you find is a defect to fix before delivery.

- Exercise empty, long, duplicate and already done states, not only the happy path. Confirm one shot popups fire once and unavailable actions are visibly disabled with a reason.

- Dedupe repeated items by their content, such as the same text with the same media, and not only by id or link. Read the rendered feed or list after the change and confirm no exact duplicate entries remain.

- Test scroll and hide behaviors on the element that actually scrolls in the built page. Listening on the wrong container passes a quick check and fails for the user.

- Watch every loading state through to completion in the real page. A refresh that finishes on the server while the page keeps spinning is not finished for the user, and a loading spinner must clear once a video starts instead of spinning over playing video, so measure how long subtitle or media preparation takes, prewarm or cache it when it runs long, and surface a timeout instead of an endless extraction state.

- Cap repeated work such as translation or download retries and reuse stored results for unchanged items.

- Measure the first screen of any list, album or wall past roughly sixty items before delivery. Record the first page request count, the transferred size and the time to first visible content, paginate on the backend instead of loading everything at once, and report the before and after numbers.

- Open every link you hand over and confirm it lands on the intended entry point. A link to a folder with no index, a wrong target or a dead page is a failed delivery, and links go out as tappable links rather than text the user must copy unless copying is the task.

- Exercise filter and category controls with their real option count. More than four options belong in one dropdown or selector rather than a row of buttons, a long category strip must stay findable without a long sideways slide, and each function keeps one entry point.

## Exercise interactive, motion and media states

- Capture the pressed state of every button, selector and tappable image as screenshot evidence before delivery. Reading the style code is not evidence, because a resting screenshot can pass while the moment of the tap flashes a grey square or a square edged glow.

- Check the selected state and the unselected state in the same capture set. Confirm the selected glow is round or radial with no square edge or hard top boundary, confirm unselected items carry no square tint, and confirm the unselected option border stays clearly visible on a phone in both light and dark themes.

- Tap every card option and button and confirm a visible response. A tap that changes nothing on screen fails, and an in card selection is not a submission until a working submit path carries the choice to the agent.

- Exercise the middle of each gesture, not only its end state. Confirm swipe paging follows the finger, the page indicator moves continuously instead of jumping, drag moves the item, and a lightbox closes by the gestures the design promises.

- Play every animation in motion at its real display size and inspect frames during transitions such as a jump, a swing or a cast. A clean contact sheet does not prove clean motion, so confirm the figure stays whole, keeps one scale across frames and rows, and keeps its dark parts after background removal. For an animated chat card, capture two moments and confirm the scene actually painted and changed, because a card whose animation never renders still looks finished in code.

- Exercise leaving and returning. Start the audio and animation, leave the page or space, and confirm every sound stops instead of playing on in the background. Switch tabs or pages several times and confirm animated images keep moving after each switch and switching to a GIF does not freeze its frame.

- Enter and exit fullscreen on the phone layout. Confirm fullscreen does not crash, a landscape video rotates or offers a rotate control, the promised exit gesture works, subtitles default to the language the user set without a manual switch, and any subtitle hint stays small or outside the video instead of covering it.

- Test multi client flows with two independent clients or copies. Confirm a second player can join by room code from the other copy, the game can start at the minimum player count, and a host leaving or reconnecting does not silently end the room for everyone.

- Verify a delivered video or audio file by its tracks, not by a successful render. Probe or listen to the final file and confirm each expected voice and music segment is present, any segment the user supplied as the main point is intact and uncut, and the duration matches the expectation you stated.

- Give an interim file or a plain time estimate when a media render runs long. Repeated merging updates with no file and no time leave the user waiting blind, and a silent file delivered after a long wait fails twice.

## Verify scheduled and background actions

- Run a new or changed schedule, keepalive or background action once for real and read its run result before you call it set. A created schedule proves nothing about whether the action accepts its arguments or finishes.

- Derive required arguments from the action schema at call time and supply every one. Compute date arguments such as today at runtime in the user's timezone instead of omitting them or hardcoding a stale date.

- Stop a repeating identical failure instead of letting it fire on schedule. When the same error repeats, repair the cause or disable the job, then report how many runs failed and what changed.

- Split a heavy background job into small single purpose jobs and size each run to finish well inside the worker time limit. Measure the per item time, checkpoint progress as items complete, and resume from the checkpoint so a terminated run continues instead of restarting or losing its place. A job that ends mid run with no result is a failed delivery, not a partial success.

- Verify committed effects before retrying a run whose outcome is uncertain. Read back the rows, files or counts the run may have written, and make inserts idempotent so a retry neither duplicates records nor fails on a conflict.

- Treat a worker report that the work is not finished as not done. Read the remaining queue count and finish or reschedule the remainder before you report completion.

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

- Name the exact surface you verified for every claim, such as the live build version, the file revision you re-read, the schedule run that consumed a setting, the tap capture you took, the transition frames you inspected, the tracks you probed, the leave and return test you ran, the scheduled run result you read, the link target you opened or the first screen numbers you measured. A claim without a named verified surface is not ready to report, and a resting screenshot does not support a claim about a tap, an animation or a soundtrack.

- Name anything still unconfirmed, such as a check that only the user's phone can settle, and ask for that check instead of presenting the work as fully done.

- Say queued, running or landed in plain words after any overload or failed build, and repost the corrected version for the user to see instead of only saying it is fixed.

- Never promise that a one time approval or a one time sync will carry forward to later runs until a later run proves it. Say the carry forward is unverified and name the first run that will test it.

- When a platform limit blocks the requested result, say so plainly and ask how the user wants to proceed before trying a different workaround.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Pair this check with the webapp testing skill when a local page needs scripted browser tests and screenshots before it ships.

- Keep a short before and after snapshot of counts and newest items for recurring jobs, so each run can prove what it added.

## 版本指紋與更新檢查

- 計算指紋時對本檔全文取 SHA-256，把版本行指紋欄位視為佔位字串 `________`，再取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者。

- 判定更新前先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）。不要只抓 main 的 raw 就判定，因為 CDN 快取可能回舊版，把有新版誤判成完全相同。API 不通時才退用加時間戳參數的 main raw，連續抓兩次且兩次指紋一致才可判定。兩次不一致就標檢查未完成並稍後重抓，不能因此宣稱已是最新。

- 回報更新檢查時貼出證據：抓到文字裡的版本行原文、兩個指紋值（手上副本的指紋和這次抓到的指紋）、取檔用的 commit SHA。退用 main raw 時改附兩次抓取時間戳與兩次指紋。只說已是最新或完全相同而沒貼證據，視同未檢查，必須重做。日期不是判定依據，指紋才是。

- 指紋不同時列出章節差異並逐項套用，保留使用者本地改動。本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行並重算指紋，附上舊指紋、新指紋與差異清單作為證據。缺證據視同未完成。
