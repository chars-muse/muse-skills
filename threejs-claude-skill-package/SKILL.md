# Three.js Claude Skill Package (summary)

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
