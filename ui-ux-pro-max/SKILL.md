# UI UX Pro Max

## When to use this skill

- Use this skill when the task involves UI structure, visual design decisions, interaction patterns, or user experience quality control.
- Use it for new pages, components, design systems, accessibility, responsive layout, typography, color, charts, and stack specific UI work.
- Skip it for pure backend logic, API and database design, infrastructure, or non visual scripts unless the task changes how something looks, feels, moves, or is interacted with.

## Decide what matters first

- Put accessibility first and check contrast at 4.5 to 1, alt text, keyboard navigation, and aria labels.
- Check touch targets at 44 by 44 pixels or larger, spacing of 8 pixels or more, and loading feedback.
- Check performance with WebP or AVIF images, lazy loading, and reserved space so layout shift stays low.
- Match the style to the product type, keep it consistent, and use SVG icons instead of emoji.
- Build mobile first, add a viewport meta tag, and avoid horizontal scroll and fixed pixel container widths.
- Use a base font size of 16 pixels, a line height of 1.5, and semantic color tokens instead of raw hex values in components.

## Query the local design data

- Run the bundled search tool from the directory that holds this skill with `python3 scripts/search.py "<query>" --domain <domain>`.
- Keep each query to one dominant intent with two to five meaningful terms and one useful constraint.
- Choose the smallest search mode that fits the request and verify the returned domain, top result, and fit before you apply it.
- Retry once with a narrower rewrite or an explicit domain or stack when the output is empty or off topic.
- State plainly when no verified match was found and label any general guidance as a fallback.

## Build a design system

- Use `--design-system` when a new project or page needs a coherent product wide visual direction.
- Run `python3 scripts/search.py "<product type> <industry> <keywords>" --design-system -p "Project Name"` to get pattern, style, colors, typography, effects, and anti patterns.
- Add `--persist` with `--output-dir` pointed at the project root to save a MASTER file and page overrides.
- Add `--tokens dtcg` or `--tokens css` with `--design-system` to export machine readable design tokens.
- Read an existing MASTER file before you regenerate it and never use `--force` without explicit user authorization.

## Supplement a focused concern

- Use `--domain` for a focused concern, such as `ux` for error handling, `color` for palettes, `typography` for font pairings, `icons` for icon guidance, `gsap` for animation presets, and `chart` for charts.
- Use `--stack` with the stack detected from the project, such as react, nextjs, vue, svelte, astro, angular, laravel, flutter, or html-tailwind.
- Detect the stack from the project files and never assume a stack when none is detectable.
- For right to left interfaces add `--rtl` and respect the returned rtl level before you recommend a style.

## Before you deliver

- Read the bundled pro rules and run the pre delivery checklist for icons, interaction feedback, light and dark contrast, safe areas, and accessibility.
- Check the critical and high impact rules a second time for accessibility, touch, performance, style, and layout.
- Say what you verified and label anything still untested.

## Source and safety

- Source the method from the UI UX Pro Max skill at https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- The bundled search tool runs locally in Python 3 with no external dependencies and the base stack runs with zero secrets.
- Extra integrations such as Figma, shadcn, and 21st-dev Magic are opt in only and need their own keys, so do not enable them unless the user asks.
- This skill asks for no password or credential by itself and sends no user data anywhere.
- The full data files live in the source repo, so clone it when you need the bundled search data and scripts.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
