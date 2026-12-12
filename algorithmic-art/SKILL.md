# Algorithmic Art

## When to use this skill

- Use this skill when the user asks for art made with code, generative art, algorithmic art, flow fields, or particle systems.
- Create original algorithmic art and never copy an existing artist work.
- Deliver an algorithmic philosophy as a markdown file and the finished piece as one self contained HTML file with inline p5.js.

## Create the algorithmic philosophy

- Name a movement in one or two words, such as Organic Turbulence or Quantum Harmonics.
- Write the philosophy in four to six paragraphs that cover computational processes, noise and randomness, particle behavior, temporal evolution, and parametric variation.
- Stress craftsmanship in the philosophy so the final algorithm looks refined through countless iterations by someone at the top of the field.
- Keep the philosophy specific about direction and concise enough to leave room for interpretive implementation.

## Find the conceptual seed

- Identify the quiet conceptual thread in the original request before you write code.
- Weave that thread into parameters, behaviors, and emergence patterns without announcing it.
- Let a person who knows the subject feel it intuitively while everyone else sees a strong generative composition.

## Build the p5.js piece

- Read `templates/viewer.html` first and use it as the literal starting point.
- Keep the fixed sections exactly as shown, including layout, sidebar structure, seed controls, and action buttons.
- Replace only the variable sections, namely the p5.js algorithm, the parameter object, and the parameter controls.
- Use seeded randomness with `randomSeed` and `noiseSeed` so the same seed always produces the same output.
- Define tunable parameters for quantities, scales, probabilities, ratios, angles, and thresholds.
- Keep the algorithm, parameters, and UI controls inline in one HTML file and load p5.js from its CDN.

## Add exploration controls

- Show the current seed and add previous, next, random, and jump controls.
- Add sliders for numeric parameters and color pickers where the palette should be adjustable.
- Add regenerate, reset, and download PNG buttons that all work.
- Update the art in real time when a parameter changes.

## Source and safety

- Source the method from the algorithmic art skill in the Anthropic skills repo at https://github.com/anthropics/skills/tree/main/skills/algorithmic-art
- The viewer template and generator reference are copied under `templates/` in this skill folder.
- This skill asks for no password, API key, or credential and sends no user data anywhere.
- It loads p5.js from a public CDN at runtime, which is the only outside fetch in the finished piece.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
