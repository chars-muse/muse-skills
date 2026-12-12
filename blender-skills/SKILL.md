# Blender 3D Skills

## Start with the core skill

- Use this collection first for any Blender, bpy, .blend or 3D asset request and route the work to the matching specialised sub skill.
- Require Blender 5.2 LTS or newer and confirm the installed version before running code, because the 5.x API changes break old tutorials.
- Work in small steps in a live session and print only what is needed, or run headless through the core run in Blender helper.
- Run the environment report as the first call in a session to learn the version, engines, GPU, add ons, units, colour management and scene counts.

## Route the work

- Send scene setup, units, naming, collections and asset libraries to blender-scene-setup.
- Send hard surface modelling, sculpting, retopology and UV work to blender-hardsurface-modeling, blender-sculpting and blender-retopology-uv.
- Send materials, texturing and baking to blender-pbr-materials, blender-texturing and blender-texture-baking.
- Send procedural modelling to blender-geometry-nodes and rigging, faces, animation, clothing and hair to blender-character-rigging, blender-facial-shapekeys, blender-animation, blender-clothing and blender-hair-grooming.
- Send rendering, lighting, stylised shading, environments, time of day and weather to blender-rendering, blender-lighting-lookdev, blender-stylized-npr, blender-environment-kits, blender-time-of-day and blender-weather-fx.
- Send simulation, optimisation, export, video, add on development and pipelines to blender-simulation, blender-game-optimization, blender-export-pipelines, blender-video-editing, blender-addon-development and blender-pipeline-automation.
- Send every finished asset to blender-asset-qa before delivery and use blender-workflow-recipes for end to end playbooks.

## Code rules

- Prefer the data API with `bpy.data`, `bmesh`, mesh attributes and numpy over operators, because operators depend on context and selection.
- Find nodes by type and never by name, because names are localised.
- Read enum values from the RNA definition before assigning them and handle dynamic enums inside try and except.
- Treat one unit as one metre and apply rotation and scale before bevels, modifiers, rigging, physics, baking and export.
- Collect names before applying or removing a modifier or object, because the old Python reference becomes invalid after the change.
- Save explicitly and save a backup copy before destructive batch edits.

## Verify before saying done

- Report numbers instead of adjectives and list tris, objects, materials, dimensions and the output files written.
- Run the asset QA check after any geometry change.
- Look at the result with a live view or with rendered review shots.
- Re read the output and confirm that exported files exist and are not empty.

## Source and safety

- Source is the repository at https://github.com/EL4CTEO/blender-skills and the licence is MIT, with 28 sub skills listed in its README.
- A Blender MCP server is optional, and without one the agent runs Blender in the background.
- No password, API key or credential request was found in the README or in the blender-core skill file read during learning.
- The skill runs Blender Python code on the user's own local files, so run it only on files the user supplied, keep a backup before destructive edits, and never delete data the agent did not create.
- The install scripts, test scripts and validation scripts in the upstream repository were not run during learning, so installation through those scripts remains untested here.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
