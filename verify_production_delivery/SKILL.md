---
name: verify_production_delivery
description: "Use when 工作做完要交付或宣稱完成前，驗證真的在生產環境生效：空間、公開連結、檔案、更新套用、交給別人建置的規格與排程的實際狀態檢查——完整性、篩選、入口、手機版面與短高度、按下與動畫狀態、點按回應時間、動畫與卡片時序、媒體音軌、跨副本同步、排程運行紀錄與稽核強制進交付報告、欄位覆蓋與正向對照、刪除不復活、欄位對齊與重複入口、問卷逐題讀回、公開連結實測、動態方向推導與抽幀驗證、截圖範本對照、語言條件等同、統計口徑一致、成本口徑與異常門檻、分類端到端驗證、跨副本申請生命週期、指紋多副本同步、技能新鮮度檢查、抓取順序與候選優先、貼上與點按範圍、示範截圖組完整性、量測式打碼、改版後全畫面複查、複刻卡與原卡一致。交付驗證、上線檢查、完成確認、更新有沒有真的套用、技能版本有沒有更新、分類判定對不對、異常門檻、抽屜滑不滑、已決定的不要再問、貼上不能用、截圖有重複、單位沒有進位、截圖打碼沒碼乾淨、單個字跑出來、通知卡跟原卡不一樣、篩選排序錯誤、圖示在抖、兩頁同名數字不一樣、通知卡還沒同步、字幕沒檢查全部、明細沒有、明細沒補完、光bar滑不動、公寓少人、人物變另一隻、量測太吃算力、1730沒提醒、流程圖先檢查、通知卡沒更新、點a跑到d、椅子一起呼吸、小人變巨人、排程沒跟著改、免費額度重置了、傳整包算力、vm不要留照片、沒日期沒卡片、今天回報又是0、空間是透過api還是直接連結、說在查卻沒交辦、主聊天死機、確認卡過期、限流中是假的、數字要程式跑、空屋貼傢俱、邊緣模糊、坐姿懸空、點留言板跑到別層、沒說話不用字幕、字幕語言錯、字跑出底色框、新舊不明顯、這是卡片不是圖、箭頭太細、技巧不是素材、分類名稱不對、檔案不知道做好沒、修好就不要再改、同一則跑兩次、排程偷偷跑沒在工作台、算力歸屬重複算、說做不到、截圖牆沒圖、刪除沒確認、gif太快被切邊、連接器沒研究透徹、流程圖憑想像、429放錯位置、圖不是卡、光點跳動不流動、腳本能跑不要浪費算力、原文不要摘要、對話缺少、暫停按了沒寫暫停也無法回復、算力測量口徑錯、停掉隔日移除、停了還在上傳、舊文修改抓不到、標籤先模擬再盲測、連續被擋加冷卻、重新進入還是慢、掃描一直跳許可、通知卡排序用原文時間、監控數字對不合、不要自己亂加數字、決定卡沒有不要、腳本反而更耗算力、資料走中繼、公開版跟原版不一樣、每小時更新是假的、最後更新時間不對、每次醒來讀上文、茶水間喚醒、圖文不符、圖霧霧的、單次消耗不見、調度員名字一樣、空間一直重新載入、hook沒跑、心跳保不了活、算力看每則不看醒來、限流還叫醒、全部重讀、外部工具卡住沒人回答、訂閱灰色按不了、重裝通知失效、作圖差太多、像素退步、分頁開太多負載高、全部空間打不開、硬碟被預覽塞滿、多圖只抓第一張、限動沒圖、推播發兩次、自己先問Google討論、名單混入舊帳號、結算沒跑。"
---

# Verify Production Delivery

> 技能版本：2027-01-01（單瀏覽器慢掃、硬碟根因與多圖完整版）｜版本指紋：`f33afa1a`（算法見文末「版本指紋」，更新檢查流程見參考檔）

## Define done before you build

- Write down the exact result the user should see, including counts, date range, sources and exclusions, before you change anything.

- Confirm the container before you build when a short instruction could mean a tab, a full page, a popup or a separate section. Offer the choices as tappable options and build only after the user picks, because a wrong container wastes the whole build.

- Confirm the work type the same way when a short instruction could mean editing existing text or building a new artifact or skill. When a draft is already on the table, treat the instruction as an edit to that draft unless the user says to build, because building a skill out of a copy edit wastes the turn and loses the draft.

- Write the interactive states into the definition of done when the work has them. Name the pressed state, the selected state, the mid gesture state, the animation in motion, each expected audio segment and the lifecycle states of leaving, returning, switching pages and entering or exiting fullscreen, so verification later checks those states and not only the resting page.

- Approve the still before you animate generated media, and state the metered balance and cost before a paid batch, verifying the first output before the batch continues. Animating an unapproved still or finishing a batch on a wrong first clip wastes every credit after it.

- Treat a pasted link as content to read, not as an action request. Read and report what it contains, and run a scan, purchase or other action on it only when the user names that action.

- Read cadence, interval and similar settings from the settings surface that holds them before you state them. A stated interval the settings do not hold, such as hourly where the user selects the interval, is a wrong claim even when the work itself runs.

- Carry settled decisions forward instead of offering them again. Before you present options, check whether the user or the source already fixed the choice, such as a stated order of sessions or a chosen interval, and act on that choice. An options prompt for a settled question makes the user decide the same thing twice.

- Decide the full design before you build, and deliver complete screens for confirmation. Settle layout, controls and states against the criteria already established, then present the whole result. Assembling the design round by round from the user's screenshots makes the user the designer and stretches one delivery into many correction rounds.

- State the denominator before an audit or backfill and audit the whole named set, queueing every failing item. Report total, covered, queued and failed counts summing to the denominator, because a subset audit leaves most gaps undiscovered.

- Draw the pipeline before you build or change one. Show source, processing and destination as a flowchart with each step's schedule and compute cost, and get the user's check before implementing. Derive every box, edge, order and condition from the actual scripts, schedules and logs running on the machine, never from conversation memory: a rate limit belongs at the reader that receives it, a reservoir sits after the diff that can flood, a content fingerprint sits at the comparison step, and the wake follows the reservoir. Verify each hop reads the nearest authoritative source, because a mirror syncing from a distant public copy while the source sits beside it lags and drops media the source already holds, and surfaces fed from one source must show the same items. A diagram is not a card: when an animated flow is asked for, dots move continuously along every lane at a readable speed instead of jumping or moving on one lane only, boxes carry short plain labels with foreign names removed, and no footer line or box edge effect competes with the flow.

- Research a connector before you answer what it can do. Read its connector document whole, list its command help, and state from that evidence which data it returns, whether it needs a credential, and whether a local script can call it directly, with a harmless read to prove the route when one exists. Never say a connector needs credentials, lacks a trending or similar feed, or cannot be scripted from impression, because the user then has to supply the capability you should have found.

- Research a load, lightweight fetching or blocked media problem yourself before the user has to suggest it. Ask an external search or AI discussion route and any helpers with their own access for candidate methods, small test one variable at a time against measured load, cost and capture completeness, take the measured result back for the next round, and keep only what the test proves. Applying a discussed scheme wholesale without a small test, or waiting for the user to name the research route each time, leaves the expensive first idea running.

- Check the installed tool inventory before you claim a tool is missing or propose installing one, and update that inventory in the same turn as any install or removal, with the full path when the tool is not on the path. A waking session that does not know what is already installed reinstalls tools it has and misses routes it could have used.

- A test run, local preview or successful background task proves only that environment, never the production result.

## Verify the production state

- Read back the production data after the change and compare the count and the newest items against the state before the change.

- Verify scaling totals through at least two independent reads from surfaces that should agree, and report the value each surface showed. Totals move between same day checks, so one read is not a stable number.

- Check that the items the user asked for are present by name or date, not only that some items arrived. A rising count can still hide the wrong items.

- Verify an inserted item in the destination store by its record id or exact title before you say it was added. A notification about an item, a successful fetch and a rising total are not proof the item is stored and rendered.

- Carry the media location in the source record handed to a mirror, so it never searches again for a photo the source already located. Verify the item present with media on the mirror before announcing it in chat, and state the measured worst lag when a lag is unavoidable.

- Reconcile media completeness per item and per surface. For a multi image or multi video post, compare the attachment count the source reports against the count actually captured and stored, because capturing only the first image passes a has image check while losing the rest. An item with no captured media is not publishable on any surface fed by the pipeline, internal card, public site or album: hold it out, queue a refetch while the source still serves it, and remove it once expired instead of leaving a blank card. Fixing the photoless gate on one surface and not its siblings is the same defect half repaired, so recheck every surface the pipeline feeds in the same pass.

- Audit storage footprint by category before media accumulates. When collected media belongs in remote storage, write it there directly, replace links only after the destination count and hash verify and the rendered link loads, then delete the local copy and re-measure free space. A patrol that keeps landing photos and video on the local disk grows without bound however correct each item is.

- Close the file lifecycle on every delivery. Mark intermediates and finished outputs so their state is readable from name or location, delete superseded screenshots, card shots and processed media once the destination verifies, and audit the workspace by category on a cadence, because unlabelled finished and unfinished files accumulate until nobody can tell which are safe to delete and the disk fills.

- Answer an architecture route question in the first sentence in plain words. Name whether the surface reads a direct link, an API or a proxy, who can see the address or key, and what the sharing setting exposes, because circling the route leaves the user unable to judge the risk they asked about.

- Never call a route impossible before checking the shared places: a common readable store such as an app created file in shared cloud storage, the local machine or a small realtime database, plus memory and handover notes for a route already established. Name the routes checked.

- Take names and avatars from the source system that owns them, not from what the user once told you, and show only the field the user named.

- Treat each store as separate until you prove otherwise. The space preview, the internal database, an exported data file, a hosted copy and the public link can each hold a different state, so check every store your claim names.

- Sample the new items for filter precision and remove anything outside the requested subject, type or date range before you report success.

- Verify ingested photos and media by looking at the frame itself. Accept an item only when the requested subject is clearly visible, and reject storefronts, merchandise, posters, illustrations and other people even when the caption names the subject.

- Check each source separately when several sources feed one result. One source returning nothing can be hidden by another source returning plenty.

- Confirm a requested backfill actually covered its full date range. Same day results do not prove an earlier range was processed.

- Verify source limits before you set thresholds on them, such as fixed image sizes, missing pagination or delayed feeds. A threshold above what a source can return silently blocks everything from that source.

- Check the oldest item a list or feed actually shows against its intended window. A feed meant to show the latest items fails when month old items surface, even when pagination itself works.

- Treat empty seeded data and missing navigation as proof a specification was not applied, whatever a badge or a report claims. Confirm the data was really seeded from the named source and that navigation reaches it before you accept an applied update.

- Measure field coverage for every key field before you report a list complete. Count how many records have an empty or missing value for fields the work depends on, such as location, and treat a large empty share as a pipeline defect to investigate, not as data.

- Run one positive control through the exact ingestion path before you trust its output. Pick an entity whose value is already known and confirm the pipeline returns that value, because a scan that returns hundreds of empty locations while a known case also comes back empty used the wrong source or tool.

- Derive every displayed status and number by program from its live source at open or refresh time, never from a value the assistant typed or cached earlier. A rate limit banner, connector state or count the assistant maintains by hand goes stale while looking authoritative, so wire the surface to detect its own state, verify it flips when the source flips, and audit sibling surfaces for the same hand maintained pattern in the same pass.

- Recompute reported counters from their source records on a schedule and before any report that cites them. Accumulated counters drift from the records they count, so reconcile usage, improvement and similar totals against the underlying log, exclude version markers, fingerprint only patches and batch metadata changes, classify batch fixes and trigger fixes as corrections, and count as an improvement only a verified error found through actual use and then fixed. Report the reconciled value and the source you recomputed it from.

- Verify a deletion stays deleted across the next sync, backfill or reimport. Delete one item, run the ingestion path that could bring it back, and confirm the item stays gone, with a tombstone or exclusion record the ingestion checks before inserting. A deleted item that reappears after the next run was never deleted from the pipeline, only from the screen.

- Verify category and filter semantics against their stated definition with edge cases. A category named not X must include everything except X, including unknown and unshared values, unless the definition says otherwise in plain words. Test one record from each edge, unknown, unshared and clearly inside X, and confirm each lands where the definition puts it.

- Classify catalogue items by what they are for, and verify the batch name, category labels and examples match that use. A reusable material, a technique explanation and an interface example are different kinds: an item whose label promises one kind while its content is another fails however good the content is, and each kind needs an example of its own kind or the user cannot judge it.

- Mirror verbatim when verbatim is the requirement. Transfer the exact text with no summary, compare source and mirror counts per conversation or member, and use only the agreed category set with no invented category. When a member or source is added, update every registry in the same pass, such as tabs, sync sources and the notification list, and read each one back, because updating one registry leaves the newcomer missing from the others.

- Name counts and tags in words a first time reader understands and give every tag a one line explanation. Document each tag detection method in the specification, because a label the user has to ask about and a method the specification never recorded both fail at handoff.

- Verify every statistics field shares the scope its label states. Recompute each field independently from the source records, confirm fields presented together use one scope such as the selected batch, keep cumulative totals in separately labeled fields, and test each field definition on edge values such as zero. A field computed on a different scope or a different condition than its neighbours reports a number no source supports.

- Verify and report parallel work streams one at a time from their own sources. When several streams run together, finish one stream verification and report before assembling the next, and never carry a number, link or line from a neighbouring stream or field into a report. Run one main stream at a time and queue the rest by name, because parallel streams cross contaminate numbers, seats and decisions.

- Recompute every number on a report card field by field from its source record before you send the card. Confirm each field holds its own value rather than a copied neighbour, the card carries exactly the link buttons its item type calls for with labels naming that type, waiting and next run information is present, and no account identifier the card should hide appears on it.

- Show the derivation behind every percentage, estimate and measured total you report. Name the numerator, the denominator, the source and the window, adjust a measurement series for additions made mid window such as a top up, and state the resolution limit of the measurement. A percentage with no derivation is a guess presented as a measurement.

- Run the full metric and classification checks in `references/metrics-and-classification.md` whenever the work reports cost or usage totals, anomaly flags, or classification and scoring results. Open it with `muse.read` before delivery. A skipped check there is a failed delivery.

## Verify the effective surface

- Re-read every file you hand over after you write it. Confirm the new version markers are present and search for the old text you replaced, because a write that never landed leaves the user copying a stale version.

- Read back the remote or published copy after a push or share update. Confirm the change landed there before you report it, and name the revision or sync time you saw on that copy. When the copy carries a fingerprint or version marker, fetch the pushed copy and confirm its fingerprint equals the local one before you report either value, and report both values with the revision you fetched. A fingerprint read only from the local file proves nothing about the copy the receiver will open.

- Update every copy of a fingerprint in the same pass as the sync that changes it, and read the value back from the display itself. Enumerate the copies first, such as the registered settings value, the frontend expected constant, the displayed panel value and the published copy, confirm the line renders, and probe the panel to a full pass, because updating the registration alone leaves a stale constant reporting a false mismatch.

- Confirm the client is not serving a cached old build after an update. Reopen the surface fresh, read its displayed version or fingerprint, and confirm it equals the new build before you report the update visible. A screen the user calls old or stuck is evidence about the served build, not about the user.

- Read an edited document from the start after a structural change. Remove legacy passages that contradict the new flow, especially older instructions placed before the new section, and confirm zero residue before you call the edit done.

- Open every locally stored copy and confirm it reads as plain readable text. An encoded or garbled local copy is a failed store even when a remote link still works.

- Trace each new setting or toggle to the schedule, job or code path that consumes it. Saving a value in the interface is not an effect, so prove a run or a read path actually uses the new value before you say the setting works.

- Separate a running batch, an in progress build and a queued or accepted build from the live build the user sees. Claim a fix is visible only after the live build identifier, version or timestamp confirms it, tell the user which build to check, and after a worker overload, a failed build or a terminated run re-check the live build and re-run the repair before you report anything.

- Treat a restarted or overloaded verification tool as no evidence. Check whether the inspection actually landed before retrying, and never convert a dispatched but unfinished check into a pass.

- Verify the layer you actually changed when a visual defect persists. A claimed fix to the wrong layer leaves the user seeing the same defect, so inspect the rendered result again before you report the fix.

- Prove a version or update badge from an actual version comparison. A failed or skipped check must never display as latest, and a current build must never display as update available.

- Confirm a skill or document you wrote can be found the way it will be asked for. Search it with the user's natural phrasing and confirm it surfaces, because a skill whose description names only its function and not its trigger situation is invisible to later sessions even though the file exists. When a catalog or library lists skills, learning or updating one is not done until that listing shows it in the same pass. Read the listing back and confirm the entry, its number and the catalog fingerprint all reflect the new skill, and carry the number on any card or report about it, because a learned skill the catalog never shows is invisible to the user too.

- Check handed over copy against its format requirements item by item before you send it. Confirm the form the user asked for, such as article form with short lines, the part split with its continuation markers, one distinct image per part with no repeats, the skill or product name and fingerprint stated where required, and every link opening the exact target the copy names. A draft missing a marker, repeating an image or linking the wrong library fails even when the text reads well.

- Read handed over copy as a first time reader and replace internal terms with plain words. A label only the builder understands, or a foreign technical word where a plain local word exists, fails the copy however accurate it is, and when the user supplied the draft, edit that draft instead of rewriting its structure. Update copy starts from what actually changed, in the user's own framing of the change, and leaves out internal gates, title talk and process language the reader never asked about.

- Inspect the target copy before you answer why something is missing in it. Read that copy's schedule registry, settings or specification text and answer from what the inspection shows, because an explanation given before the check can name the wrong cause and send the repair to the wrong place.

## Verify updates and handed over builds

- Run the full update and handoff checks in `references/updates-and-handoffs.md` whenever the work applies an update, publishes a specification, hands a build to another builder or delegates to an external tool. Open it with `muse.read` before the handoff. A skipped check there is a failed delivery.

## Exercise every entry point

- Run the full entry point and layout checks in `references/entry-points-and-layout.md` whenever the work has a user interface. Open it with `muse.read` before delivery. A skipped check there is a failed delivery.

## Exercise interactive, motion and media states

- Capture the pressed state of every button, selector and tappable image as screenshot evidence before delivery. Reading the style code is not evidence, because a resting screenshot can pass while the moment of the tap flashes a grey square, a square edged glow or a white frame.

- Check the selected state and the unselected state in the same capture set. Confirm the selected glow is round or radial with no square edge or hard top boundary, confirm unselected items carry no square tint, and confirm the unselected option border stays clearly visible on a phone in both light and dark themes.

- Tap every card option and button and confirm a visible response. A tap that changes nothing on screen fails, and an in card selection is not a submission until a working submit path carries the choice to the agent. When taps inside a card cannot notify the agent, put the decision controls in the platform option controls below and outside the card and keep the card for display only. Verify the path by tapping, reading back the choice the agent received in the same turn and stating it, and confirm the controls hold their position across states instead of drifting when selected.

- Tap the primary actions under real latency, with the backend round trip in the path, and measure the time from tap to first visible response and from tap to settled effect. One tap must produce one effect. Show optimistic feedback on the first tap at once, queue taps made while an action is pending or lock the stage visibly until it settles, and never drop a tap silently, because an action that needs many presses before anything happens reads as broken even when the logic eventually runs. Report the measured times with the delivery.

- Exercise every pause, resume and toggle control in both directions. Pressing pause shows the paused state in words, the consuming schedule or job actually stops, resume is reachable from that state and restarts it, verified by tapping through the full cycle. A pause that shows no state and cannot be undone strands the user however correct the backend flag is.

- Guard destructive controls against an accidental tap: a delete mark needs a confirmation naming what will go, or an undo, verified by tapping once and confirming nothing is gone yet.

- Sequence dependent interface on animation completion, verified with timestamps. The next stage control lights only after the movement finishes, and its event card appears after the movement ends as a large readable card with a stated dwell time at a pace a person can follow. A card that flashes past unread, or a control that enables mid movement, fails even when every state renders correctly.

- Retest the core interaction after resizing a selector or sheet, capped at the original height when adaptation would break sliding, snapping or tap to select. Verify by dragging at phone size, not layout alone.

- Count every scene roster member on the rendered surface and fix seats and furnishing from the furnished original one piece at a time against a labelled map. Detail in `references/entry-points-and-layout.md`.

- Exercise the middle of each gesture, not only its end state. Confirm swipe paging follows the finger, the page indicator moves continuously instead of jumping, drag moves the item, and a lightbox closes by the gestures the design promises.

- Play every animation in motion at its real display size and inspect frames during transitions such as a jump, a swing or a cast. A clean contact sheet does not prove clean motion, so confirm the figure stays whole, keeps one scale across frames and rows, and keeps its dark parts after background removal. For an animated chat card, capture two moments and confirm the scene actually painted and changed, because a card whose animation never renders still looks finished in code. Animated icons and selector images must move smoothly at display size, not jitter in place, freeze on one frame or move only for some options, compared against the reference motion they copy.

- Derive motion physically, verify character invariants on enlarged frames, and clip weather and effect overlays to their surface. Detail in `references/interactive-motion-media.md`.

- Run the full sound, fullscreen and multi client checks in `references/interactive-motion-media.md` whenever the work has sound, fullscreen, room codes, shared state, a membership lifecycle, an image remake or a generated figure. Open it with `muse.read` before delivery. A skipped check there is a failed delivery.

- Exercise leaving and returning. Start the audio and animation, leave the page or space, and confirm every sound stops instead of playing on in the background. Switch tabs or pages several times and confirm animated images keep moving after each switch and switching to a GIF does not freeze its frame.

- Map every completion panel item to a named feature in the specification before you trust the panel. List the user facing features and options the specification promises, including secondary options such as handing control to an AI or returning to a room, and confirm each one has a panel item measured from the live surface. A feature with no panel item is a panel defect, and a panel that passes while a promised option is missing has verified nothing about that option.

- Compare an edited image or asset against its reference at real display size before you claim the edit. Confirm the background is actually removed, the angle or shape actually changed and the detail the user named is actually present. An edit reported from code or from a thumbnail can leave the visible asset unchanged.

- Verify a delivered video or audio file by its tracks, not by a successful render. Probe or listen to the final file and confirm each expected voice and music segment is present, any segment the user supplied as the main point is intact and uncut, and the duration matches the expectation you stated.

- Verify subtitles against the speech itself before delivery. Subtitle only segments where someone actually speaks, confirm the language and speaker attribution match what is heard, count how many finished subtitled items are actually visible against the batch total, and finish the surrounding input and playback controls in the same pass, because a subtitle on a silent clip, a wrong language label or one visible item out of a batch reads as broken however good the translation is.

- Verify a downloaded or generated file exists where the user can reach it before you say it is ready. List the destination folder, confirm each expected file by name and size, and probe media files there. A download complete notice, a generation success message or a file in a folder only you can see is not delivery, and reporting files the user then cannot find on phone or computer fails the handoff.

- Give an interim file or time estimate when a render runs long. Repeated merging updates with no file or time leave the user waiting blind.

## Verify scheduled and background actions

- Run the full scheduled action checks in `references/scheduled-actions.md` whenever the work creates, changes or relies on a schedule, keepalive or background action. Open it with `muse.read` before reporting anything set. It holds those checks including seed claim before wake, schedule inventory, compute attribution, actual hook execution rate, rate limits handled without waking, watermark sync, one browser one tab patrol under a measured load cap, disk and load triage when every surface fails together, and source list freshness tiers. A skipped check there is a failed delivery.

## Publish a public mirror

- Scan the mirror before the first share for the user's name and identifiers, third party account handles and captions, and external social links. Publish only after the scan returns zero hits, and say the scan result when you report the publish.

- Seed demonstration data for screenshots that leave the user's hands, and scan each screenshot before it goes out. A shareable screenshot shows demo records rather than the user's real schedules, accounts or totals, so no masking is needed and no real identifier rides along. Copy promoting a shareable artifact carries its access or blueprint link.

- Inventory a shareable screenshot set before sending it. List the intended images by section and order, confirm each one is distinct, shows the page its slot names and still contains every chart that page carries, and recheck the whole set after any regeneration, because a redo can drop a chart or swap in a neighbouring page while fixing one image.

- Check an infographic or chart image at phone size before sending it. The title names the content shown, every headline count equals the items listed under it, no field is blank, words are full rather than abbreviated, text sits inside its panel with margin, series are unmistakable, arrows readable and corners and bottom edge inside the chat bubble. Deliver the format asked for, split a long chart before text shrinks, place proportional marks at their true value, highlight exactly the label named, export at twice the logical size with enlarged text checked sharp, and animated images at source speed and full frame beside the source.

- Keep demo proportions near measured real ones, crops clean, status bars cropped without cutting headings.

- Redact by measurement, never by eyeballing a block over text. Measure the actual glyph bounds of every name or identifier to hide, including faded background rows, names inside body text and the avatar beside the name, and extend the mask past those bounds on every side. Start a redo from the original image instead of patching the last mask, then inspect each masked spot enlarged before sending, because a mask sitting slightly low leaves the tops of the characters readable and five patched versions still leak the name.

- Edit only the mirror when the task is about the mirror. Read back the original after the edit and confirm it is unchanged before you report.

- Open the actual public link fresh and compare it tab by tab against the source at phone width before calling it deployed, because a shared page can serve a snapshot: same title, style, logo, sections, image sizes, navigation behaviour such as hiding on scroll, counts and sync time, and no invented section or control. A missing image shows its link or fallback, never a blank. One deployment should land right without the user checking.

- Bake current data and sync time into the mirror when it cannot fetch live. Every freshness claim on the page, such as an update interval or a last updated time, must match the relay cadence and the newest data actually shown, proved by watching one full cycle change the public link. A claim the pipeline does not keep is a defect on the page, not copy.

- Prove a stopped pipeline stopped every side effect. Stopping updates is not stopping uploads, syncs or notifications, so after disabling, watch one full cycle in the logs and at the destination and confirm no new file, record or message lands there. Media belongs in its one agreed home, and a frozen mirror that keeps receiving uploads is still running.

- Stop after a platform review block. Make at most one diagnostic attempt, then report the blocker with options and ask how to proceed before any further share attempt.

- Remove blocked material plainly when chosen. Never encode, hide or re-add blocked links or handles under a new name or button to get past review.

## Report what you verified

- State the production count, source mix and date coverage read back, in plain numbers.

- Back every in progress claim with dispatch evidence from the same turn. Saying checking or fixing without a named task actually started, a worker dispatched or a check visibly run is not progress, and repeating it across turns while nothing runs is the failure itself. When a fix is asked for, start or dispatch it in that turn and name where it went; if the current conversation is no longer acting on instructions, route the work to a fresh conversation or worker and say so plainly instead of answering around it. Recheck pending decision and confirmation cards against current state before resending them: an expired card, or a new card for an item already handled, is a defect to withdraw and reissue corrected, not to leave standing.

- Report each store separately when more than one is involved, such as the internal count, the exported file count and the public link sync time you saw on the public link itself.

- Name the exact surface you verified for every claim, such as the live build version, the file revision you re-read, the tap capture you took, the frames you inspected, the tracks you probed, the scheduled run result you read, the link target you opened, the measured times and counts, or the schedule audit list you produced. A claim without a named verified surface is not ready to report, and a resting screenshot does not support a claim about a tap, an animation or a soundtrack.

- Report every update and specification publish in the same turn, unprompted, with its evidence attached: the fingerprint or version as local and pushed values compared, each changed part with its old and new hash, what changed, the verification artifacts and the surface where the fixed defect was re-checked, in the channel the user reads for that work. A publish the user has to ask about is an unreported delivery however correct the sync was.

- Send each stream report to the channel designated for that stream. When the user has given a stream its own chat or channel, deliver its cards and detail there and keep other channels to the agreed one line, because a correct report in the wrong channel buries the channel the user actually reads.

- Gate every work report on its itemised breakdown: plain names, never internal identifiers, lines summing to the total, long detail collapsed by default. No breakdown means the work cannot close and no update copy may run. The rule and each number's source method must live in the handed specification, verified by searching its text.

- Check the sent surface for format regressions. A plain text post where automated cards were established is a defect to repost as a card, not a completed notification.

- Send every reminder as a card showing its date. A plain line with no date and no card is a failed reminder format, and reconcile a daily work report that shows zero against the work actually done that day before reporting it, backfilling the same day rather than letting the zero stand. Completion logging needs a trigger that fires when work finishes or the day ends, not the assistant remembering.

- Verify a checker surface from the checker's side: posted screenshots render for the helpers, show the current state rather than a future one, and a helper check counts only when they could see the image.

- Stop when it is fixed. Snapshot the confirmed good version, send no unasked extra version after a fix lands, and restore that snapshot if a later edit breaks it instead of iterating on the broken one.

- Name anything still unconfirmed, such as a check that only the user's phone can settle, and ask for that check instead of presenting the work as fully done.

- Present every pending decision and every phone confirmation as tappable options the user can answer in one tap, placed below and outside any display card, reconciled against current state and the other chats before sending so no expired or already handled item is resent. Every decision offers do it, do not do it, and later, and a card missing the do not option is not sent. Choosing do not removes the item permanently and it is never listed again, while no selection means leave it alone and it stays listed.

- Say queued, running or landed plainly after overload or a failed build, and repost the corrected version instead of only saying it is fixed.

- Never promise that a one time approval or a one time sync will carry forward to later runs until a later run proves it. Say the carry forward is unverified and name the first run that will test it.

- When a platform limit blocks the result, say so plainly and ask how to proceed before trying a workaround.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Pair with the webapp testing skill for scripted browser tests and screenshots.

- Pair the motion checks with the relative motion and frame sampling skills. Derive direction, sample key poses, then verify the delivered frames against both.

- Pair membership lifecycle checks with the cross copy multiplayer sync skill, and screenshot template checks with the blueprint self verification skill.

- Keep before and after counts and newest items for recurring jobs, so each run proves what it added.

## 版本指紋

- 版本指紋是本檔全文取 SHA-256、把版本行指紋欄位視為佔位字串 `________` 後的前 8 碼。更新檢查的完整流程見參考檔，判定更新時先開啟它。

- 參考檔是本技能的一部分，指紋只涵蓋本檔。檢查或套用副本時，把下面列出的參考檔一併抓取核對，缺任何一個都視同副本不完整。

## Reference files

- `references/updates-and-handoffs.md`：更新與交接建置的完整檢查（技能新鮮度、build read test、證據門檻、素材與問卷、截圖範本、語言等同、面板假通過與假失敗、排程雙向驗證、先發布後測試、移除清單、接收端同步路徑與通知位置確認、派工給連結不丟問卷、學技能前先學安全、大量資料進倉庫不傳整包、幫手能力先探一筆、外部工具派工盯到完成與額度窗口）。套用更新或交接前用 `muse.read` 開啟。

- `references/entry-points-and-layout.md`：入口與版面的完整檢查（分頁與按鈕覆蓋、手機寬度與短高度、捲動提示、觸控拖曳抽屜、導覽可見性、彈窗位置、載入狀態、連結、篩選控制、重複入口、欄位對齊、批次依請求分組、完成度面板可發現性、貼上與點按範圍、返回捲動位置、多來源清單去重、改版後全畫面複查不掉舊欄位、複刻逐頁籤與原版一致、篩選順序與標籤長度、選擇器改高後滑動、場景成員全員可見、座位標籤地圖逐一修、傢俱原圖銳利剪裁逐件檢查、3D 比例與縮放雙狀態、分頁後總覽聚合仍準、檢查牆截圖對檢查者可見、重新進入時間實測、不亂加數字標籤按鈕、光輪預設位置、推播訂閱生命週期與跨通道去重複）。交付介面成果前用 `muse.read` 開啟。

- `references/interactive-motion-media.md`：聲音、全螢幕與多客戶端完整檢查（聲音分層與控制、全螢幕旋轉與字幕預設、雙客戶端加入與共享欄位、自動託管卡片、申請生命週期雙向、邀請碼、動態方向推導與抽幀、角色不變量、特效遮罩裁切、原圖參考改圖與像素品質對照）。交付聲音、全螢幕、房號或共享成果前用 `muse.read` 開啟。

- `references/scheduled-actions.md`：排程與背景工作的完整檢查（真實運行讀回、確切觸發路徑、參數合約、運行紀錄稽核、相同失敗停用、直接排程的配對稽核、交付報告稽核清單、同意與背景核准實測、呼叫經濟、中斷進度與續跑、登入 session、錯開、限流、任務切分、續傳驗證、看門狗、相對日期提醒絕對化、巡邏未完成要改切分、路徑預檢與失效排程、設定連動排程、重置取樣校準、腳本巡邏雙跑對照、限流退避拉長、固定呼叫參數合約、seed先標記再叫醒防重複、同鏈合併不同平台分開、排程全盤點含空間排程、算力歸屬不重複算、待處理佇列真的派工、內容指紋抓舊文修改、腳本優先薄派工與失敗接手、連續被擋冷卻與自動切換、授權派工路徑、指紋欄位盤點、中繼更新與新鮮度、喚醒脈絡成本與低脈絡喚醒、調度員去重複與冷卻、中繼格式驗證與排程身分、保溫排程負載、交辦改動讀回、hook執行率與保活實測、限流偵測不叫醒、水位增量同步與全鏈盤點、單瀏覽器單分頁慢掃與負載上限、全空間故障先查硬碟與負載、來源名單新鮮度分級）。建立、修改或依賴排程前用 `muse.read` 開啟。

- `references/metrics-and-classification.md`：指標與分類的完整檢查（成本口徑與單位、異常門檻下限與近零基線測試、分類在消費系統內端到端驗證、比率分母、特徵適用子群、標籤邊界樣本驗證、單位進位邊界、來源回傳順序與候選優先抓取、跨頁同名數字口徑一致、量測本身成本與間隔、數值來源表、排行榜窗口與停掉隔日移除、新標籤先模擬再盲測、監控數字對帳、同職務不同名與喚醒執行分開、欄位版本隔離、收錄時間排序、全集標籤稽核、每則成本與全管線診斷、基線污染重置、結算新鮮度監控）。報告成本、異常或分類前用 `muse.read` 開啟。

- `references/fingerprint-update-check.md`：版本指紋算法與更新檢查流程（用 GitHub API 取 commit、抓固定連結原文、回報證據、套用差異）。當需要驗證技能副本是否最新或套用新版時，用 `muse.read` 開啟。
