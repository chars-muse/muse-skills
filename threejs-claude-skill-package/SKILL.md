---
name: threejs-claude-skill-package
description: "Use when building or debugging a Three.js web 3D scene: scene graph, renderer, geometries, materials, shaders, loaders, lighting, shadows, animation, post-processing, physics, React Three Fiber, WebGPU, WebXR. Three.js 開發與除錯。"
---

# Three.js Claude Skill Package (summary)

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`61a9c981`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


Use this skill when building or debugging a Three.js web 3D scene: scene graph,
renderer setup, geometry/materials/shaders, loaders, controls, lighting, shadows,
animation, post-processing, physics, React Three Fiber / Drei, WebGPU, IFC/BIM,
spatial audio, or WebXR. It is a routing summary for a 24-skill upstream package;
for deep detail on one topic, fetch that topic's upstream SKILL.md from the source
repo (links below) instead of guessing from memory.

## Baseline rules

- Target Three.js r160+ and use ES-module imports (`import { ... } from 'three'`).
  Do not use legacy global-script / non-module patterns.
- Three.js is Y-up, right-handed. Keep that in mind whenever converting from
  Z-up sources such as IFC/BIM data.
- Set up the renderer deliberately: tone mapping, colour management / colour
  space, pixel ratio, and render targets are not defaults to leave to chance.
  A black screen or wrong colours is usually a renderer / colour-space /
  lighting setup error before it is a geometry error.
- Dispose what you create: geometries, materials, textures and render targets
  leak GPU memory if they are never disposed. Reuse geometries/materials where
  many objects share them, and prefer `InstancedMesh` for many repeated objects.
- Prefer fixed-step simulation for physics and animation where determinism
  matters; never let a variable frame delta drive physics directly.

## The 24 upstream skills (by group)

### Core — foundation (4)
- Scene graph: Object3D hierarchy, traversal, layers, fog, coordinate conversion.
- Renderer: WebGLRenderer, tone mapping, colour management, render targets.
- Math: Vector3, Matrix4, Quaternion, Euler, Color, MathUtils.
- Raycaster: mouse picking, hover detection, InstancedMesh picking.

### Syntax — building blocks (5)
- Geometries: BufferGeometry, built-in geometries, InstancedMesh.
- Materials: PBR material types, textures, colour-space rules.
- Shaders: ShaderMaterial, GLSL, uniforms, ShaderChunk, onBeforeCompile.
- Loaders: GLTFLoader, DRACOLoader, KTX2Loader, TextureLoader.
- Controls: OrbitControls, MapControls, FlyControls, TransformControls.

### Implementation — feature recipes (11 in the README table; XR listed separately)
- Lighting: light types, image-based lighting, PMREMGenerator, HDR environments.
- Shadows: shadow maps, bias tuning, artifact diagnosis.
- Animation: AnimationMixer, crossfade, skeletal animation from GLTF.
- Post-processing: EffectComposer, bloom, SSAO.
- Physics: cannon-es and Rapier, with Three.js sync patterns (see below).
- React Three Fiber: Canvas, hooks, JSX mapping, event system.
- Drei: helper components for R3F.
- WebGPU: WebGPURenderer, TSL node materials, compute shaders (experimental).
- IFC viewer: BIM loading with web-ifc and @thatopen/components.
- Audio: 3D spatial audio, AudioListener, PositionalAudio.
- XR: WebXR VR/AR, controllers, hand tracking, hit testing.

### Errors — debugging (2)
- Performance: memory leaks, dispose patterns, draw-call optimisation.
- Rendering: black screen, wrong colours, z-fighting, shadow artifacts.

### Agents — orchestration (2)
- Scene builder: decision trees for composing a complete scene.
- Model optimizer: GLTF optimisation pipeline (Draco, KTX2, LOD).

## Physics: choosing an engine

- cannon-es (pure JS, ~100 KB): prototyping and simple scenes, under ~100 bodies,
  synchronous setup, simpler API. Enable sleeping bodies and use SAPBroadphase
  above ~20 bodies. Step with a fixed timestep in the animation loop.
- Rapier (Rust compiled to WASM, ~300–600 KB): production, determinism,
  continuous collision detection for fast objects, or more than ~100 bodies.
  It is async: `await RAPIER.init()` (or the compat package's init) before any
  Rapier API is touched, otherwise every class is undefined.
- Syncing is manual in both engines: every frame, copy each physics body's
  position/quaternion onto its mesh. cannon-es vectors are copy-compatible with
  Three.js; Rapier returns plain `{x, y, z}` / `{x, y, z, w}` objects, so use
  `.set(...)`, never `.copy(...)`, with Rapier values.
- Triangle-mesh colliders are static-only in both engines. Use a convex hull
  for dynamic concave geometry.
- In React, prefer `@react-three/rapier` for Rapier and `@react-three/cannon`
  for cannon-es rather than hand-wiring the loop.

## React Three Fiber / Drei

- Use R3F when the app is React-based, UI-heavy, or wants the pmndrs ecosystem.
  Keep the scene declarative in JSX and use R3F hooks for the render loop and
  events; do not fight the reconciler by mutating the scene graph imperatively
  from outside it.
- Note the version caveat below: upstream documents R3F 8.x, while newer
  projects may be on R3F 9 / React 19. Check the installed versions before
  following any R3F API detail from upstream verbatim.

## Common failure checklist

- Nothing moves in physics: the world is never stepped in the animation loop.
- Rapier throws on first use: init was not awaited.
- Objects tunnel through thin geometry: CCD is off on fast bodies.
- Colours look wrong: colour space / tone mapping mismatch, or a texture
  loaded without the correct colour-space flag.
- Z-fighting / shadow acne: depth precision and shadow bias need tuning,
  not more geometry.
- Performance collapse: undisposed resources, too many draw calls, or a
  physics world simulating far more bodies than the chosen engine suits.

## Source, licence and safety

- Source: https://github.com/Impertio-Studio/Three.js-Claude-Skill-Package
  (author OpenAEC Foundation; MIT licence). Upstream commit seen while learning:
  6c190f0db95d6e4b77d7843d181c6d3325c09d0e; created 2026-03-20.
- Safety check (2026-12-11): the README and the physics SKILL.md read during
  learning contain only Three.js documentation and code examples. No password,
  API key, token, credential request, data exfiltration, or suspicious command
  was found. The only install instructions are `git clone` / `git submodule`
  of the repo itself; no install or test script was run while learning this skill.
- No key or account is needed to use this skill. The libraries it covers
  (three, cannon-es, @dimforge/rapier3d, @react-three/fiber, drei, web-ifc)
  are ordinary public npm packages installed per project.
- Caution: the README's install snippet still points at the old
  `OpenAEC-Foundation` organisation URL, while the repo now lives under
  `Impertio-Studio`. Use the Impertio-Studio URL above, not the README snippet.

## Known limitations — read before relying on this

- This is a concise summary written from the README, the physics SKILL.md,
  and research-doc snippets read in the browser. The other 23 upstream
  SKILL.md files and their per-skill `references/` files (methods.md,
  examples.md, anti-patterns.md), plus `docs/`, `INDEX.md`, `CLAUDE.md`,
  `agents/` and other auxiliary files, were NOT copied into this skill.
  Fetch the specific upstream SKILL.md when a task needs its full detail.
- Nothing was installed, built, or tested while learning: no clone, no
  `npm install`, no example run. Code patterns above are upstream guidance,
  not locally verified.
- Version drift: upstream targets Three.js r160+ and R3F 8.x (March 2026).
  Newer Three.js releases, R3F 9 / React 19, and the current Rapier/Drei
  APIs may differ; verify against the installed package version and the
  official docs (threejs.org, rapier.rs, pmndrs docs) before shipping.
- WebGPU support is experimental upstream; treat its guidance as provisional.
- The companion cross-technology skills (IFC ↔ Three.js, BIM web viewer,
  coordinate systems) are mentioned in the README but are a separate package
  and are not included here.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search`
  to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and
  set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md),
  or build a custom connector.

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
