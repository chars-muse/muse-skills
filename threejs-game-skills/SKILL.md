---
name: threejs-game-skills
description: "Use when 要用 Three.js 做、升級、打磨或發佈可玩的瀏覽器 3D 遊戲，從小原型到可發佈成品：遊戲總監路由玩法、AAA 圖形與 VFX、UI、除錯與 QA 發佈。"
---

# Three.js Game Skills

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`30e7f8ae`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## Use this first

- Use this skill when Shin asks to build, upgrade, polish, debug, or ship a playable 3D game in the browser with Three.js — from a small arcade prototype to a premium, release-ready game.
- Start with the director role (`threejs-game-director`): it owns the end-to-end outcome and pulls in specialist modules phase by phase. Do not load every module up front.
- Respect the scope in Shin's own words. "A small arcade game" means build the good version of that, and stop. "Premium", "AAA", "polished", "high-fidelity", "showcase", "release-ready", or "less basic" means the full pipeline: a first playable slice alone is not done, and "less basic" means the current visuals were rejected.
- A narrow edit stays a narrow edit, even on a premium game: load only the affected specialist(s).

## Director workflow

- Order of work: playable loop first, then the visual and interface depth actually asked for, then browser evidence that it works.
- Say in one sentence what you are about to do before the first tool call; give a short update at each phase finish, important find, or change of direction; lead the final answer with the outcome.
- For a substantial build, start with a short design brief, a core-loop contract, and a level/encounter plan. Fix art direction, camera scale, and hero/readability targets early, and check a representative playable scene with real assets before multiplying levels, waves, or enemy variants.
- Keep a compact progress note for substantial builds (`artifacts/game-progress.md`): intent and constraints, decisions, completed work, pending asset jobs with task IDs/checkpoint paths, remaining defects, next actions. A correction updates affected work only; completed assets are preserved, not regenerated.
- If delegation is available, use a lead plus up to two workers for independent work (e.g. asset generation alongside gameplay), each with its own files, input/output contract, and acceptance criteria. Keep blocking integration work with the lead. Without delegation, work directly.
- For substantial gameplay, graphics, or animation changes, one focused independent review against the raw captures/code and the relevant rubric can catch missed defects. Resolve findings without recursive review cycles.
- Report what was run and what was seen. If something could not be run, say so instead of claiming completion.

## The ten modules (director + nine specialists)

| Phase | Module | Owns |
| --- | --- | --- |
| Director | `threejs-game-director` | Whole-game entry point: scope and quality bar, phase-gated routing, continuity notes, asset recovery, evidence |
| 1. Loop & feel | `threejs-gameplay-systems` | Design brief, core loop, levels, entities, input, camera, physics choice, scoring, objectives, game feel (hitstop, screenshake, easing, impact feedback) |
| 2. World & look | `threejs-aaa-graphics-builder` | Hero/world models, PBR material kits, lighting, surface shaders, technical art budgets, 10-category visual scorecard |
| 3. Signature VFX | `threejs-aaa-vfx-builder` | Combat/ability/weapon/explosion/shield VFX, 5-beat choreography (anticipation → impact → aftermath), soft particles, trails, optical impact post-passes |
| 4. Interface | `threejs-game-ui-designer` | HUDs, menus, overlays, pause/win/lose screens, responsive layout, safe areas, icons, touch controls, text fit |
| 5. Triage & perf | `threejs-debug-profiler` | Blank canvas, runtime/render/shader errors, loading issues, resize/mobile bugs, draw calls, triangles, textures, memory |
| 6. QA & ship | `threejs-qa-release` | Production build, browser QA, screenshots, canvas pixel checks, visual-regression harness, bot playtests, release risk report |
| Asset: 3D | `threejs-3d-generator` | Tripo API text/image-to-3D: hero models, vehicles, props, weapons, rigging, animation retargeting, GLB/FBX conversion |
| Asset: 2D | `threejs-image-generator` | Gemini image generation: concept art, textures, decals, skies, backgrounds, icons, logos, GUI art, image-to-3D inputs |
| Asset: Audio | `threejs-audio-generator` | ElevenLabs SFX, music tracks/loops, ambience, UI sounds, announcer lines, dialogue TTS, voice conversion, cleanup |

- Phase-gated loading: complete games load gameplay first (kick off asset generation early when external assets are in scope), then graphics, then VFX when combat/ability/impact work enters scope, UI once game state is stable, debug on defects or bottlenecks, and QA for browser/release verification. Read each module's reference files only when that task begins.
- Premium bar: every visible surface is authored, not just the hero — player, enemies, interactables, ground/world kit, HUD and menu states, lighting, materials, feel, and target-device performance. Unrefined primitives, empty arenas, box skylines, generic stat-card HUDs, and glow-or-fog-only detail are prototype placeholders unless Shin explicitly chose that style.
- Premium scorecard: 10 categories from the graphics builder's visual scorecard, judged with its calibration anchors and measured inspector metrics, not a personal rubric. Premium means no category below 2 and an average of at least 2.3.

## Verification before claiming done

- Scale checks to the change. A full game needs: production build (`npm run build`), a local browser run, console/page error check, Playwright screenshots, a canvas non-blank pixel check with measured metrics (colour entropy, edge density, luminance contrast, render-budget rows), desktop + mobile viewport checks, an interaction check of the main control path, and the premium visual scorecard when premium quality was claimed.
- Add for release-ready claims: bot playtest metrics, a visual test-harness decision (baselines added/extended/skipped), a performance snapshot when graphics/assets/shaders/post-processing changed, and UI text-fit/overlap/safe-area/touch-target checks when UI changed.
- Animated models and signature multi-phase VFX need short motion captures, not only stills: rig deformation, clip transitions, foot sliding, anticipation → impact → aftermath timing, attack/contact sync.
- For substantial builds, put design artifacts, asset task IDs/paths, captures and motion evidence, renderer/physics metrics, tests, and the scorecard in `artifacts/final-evidence.md` and link it. For narrow edits, report only affected behaviour and checks.
- Premium/AAA claims must not rest on a static scene, placeholder cubes, a generic stat-card HUD, or unverified screenshots. The game needs an active playable loop and a filled scorecard.

## Assets: procedural first, generated only when wanted

- The core skills work with no paid API key. If keys are missing or credits are exhausted, continue with procedural/local assets and report the limitation; do not silently downgrade a paid job or submit duplicate paid jobs. Explicitly procedural or no-external-service requests stay procedural.
- Optional generation keys (only when Shin wants AI-generated assets):
  - `TRIPO_API_KEY` — Tripo, for 3D models (text/image-to-3D, GLB/FBX, rigging, retexturing)
  - `GEMINI_API_KEY` — Gemini image API, for concepts, textures, skies, icons, GUI art
  - `ELEVENLABS_API_KEY` — ElevenLabs, for SFX, music, ambience, UI sounds, voice/TTS
- Never commit API keys and never put them in browser-side game code. Keys belong in the shell profile / environment of local agent tooling only; generated assets are then saved into the game project. If generation is in scope, probe credential status first (the upstream probe prints only `KEY=SET|MISSING` per provider) before assuming a key is missing, and report the probe output plus the fallback plan when generation is blocked.
- With keys set, premium hero surfaces (player, boss, creature, vehicle, ship, weapon, signature building) get generated assets; procedural kits handle repeated props, decals, collision proxies, and instanced volume. Premium active gameplay includes event-driven audio.

## Source and safety

- Source: https://github.com/majidmanzarpour/threejs-game-skills — public repo, MIT licence, 3,626 stars at time of learning (2026-12-11). Created by Majid Manzarpour.
- Safety check (2026-12-11, from reading the README and the `threejs-game-director` SKILL.md in the browser): no password, credential, or token is required for the core skills; the three API keys above are optional and only for AI asset generation. No instruction to send user data anywhere was found; generated assets are saved locally into the game project. No suspicious commands were found in the pages read. The upstream install commands (`npx skills add …`, `./install.sh`) and maintainer scripts were NOT run during learning, per task instructions.
- This summary was written in my own words from the README and director SKILL.md; it is not a verbatim copy of the upstream text.

## Known limitations — what was NOT copied or verified

- Only the README and the director module's SKILL.md were read in full. The nine specialist SKILL.md files, their `references/`, `scripts/`, and `assets/` were not copied: when a specialist phase begins, fetch that module's SKILL.md from the source repo (under `skills/<module>/SKILL.md`) and follow it, rather than assuming this summary covers its detail.
- Not copied: the Vite + TypeScript + Three.js scaffold (`threejs-gameplay-systems/assets/threejs-vite-game/`, with deterministic test hooks, seeded RNG, and Playwright smoke/visual/bot-playtest templates), the drop-in TypeScript VFX starter kit (`threejs-aaa-vfx-builder/assets/vfx-kit/`), the visual-scorecard calibration screenshots, and the helper scripts (`create_threejs_game.py`, `inspect-threejs-canvas.mjs`, `check_evidence.py`, `probe_asset_credentials.sh`). Fetch them from the source repo when actually needed; do not invent their contents.
- Upstream install/test scripts were not run and nothing was executed from this repo, so no helper script has been verified locally. The evidence-checker only verifies artifact coverage and run ID, not aesthetic quality or gameplay correctness.
- The three generation providers need Shin's own keys and (paid) credits; without them, only procedural/local assets are available. Key setup is Shin's choice — do not request or store keys in chat.
- Note: the task brief said "nine modules"; the repo actually ships ten skills — the director plus nine specialists. This summary follows the repo.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills (e.g. `webapp-testing` for Playwright checks, `frontend-design` / `ui-ux-pro-max` for UI polish).
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
