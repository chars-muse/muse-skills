# Motion Design

## Decide before animating

- Run the eight step checklist before creating an animation and name the emotional target, the motion personality, the primary property, the duration, the easing family, the hero element, the secondary and ambient layers, and the one third rules.
- Satisfy three pillars first and ask what the viewer should feel, what micro story the motion tells, and how the motion stays believable.
- Build three layers in every animation and add a primary action, a secondary supporting motion and an ambient background layer.
- Pick one motion personality per project and apply it consistently, choosing from Playful, Premium, Corporate and Energetic.

## Timing and easing

- Match duration to the element type and use short durations for tooltips and button feedback, medium durations for cards and modals, and longer durations for page transitions and dramatic reveals.
- Scale duration with travel distance and make entrances longer than exits.
- Use decelerating ease for entrances, accelerating ease for exits, smooth ease for on screen motion and sine based ease for looping ambient motion.
- Never use linear easing for spatial movement and reserve linear motion for spinners and progress bars.

## Choreography and patterns

- Lead with the hero element and keep all elements entering from the same direction.
- Keep total stagger under 500 milliseconds and keep no more than one third of the elements in active motion at once.
- Keep motion travel under one third of the screen without an intermediate keyframe change.
- Use the entrance and exit, state feedback, ambient and multi element patterns in the upstream skill when the work matches one of those recipes.
- Combine position or scale with opacity for important state changes and do not rely on opacity alone.

## Quality and troubleshooting

- Check the result against the upstream quality checklist and fix robotic motion by adding easing curves and arc paths.
- Fix slow feeling motion by shortening duration for the element type and using ease out.
- Fix flat feeling motion by adding secondary and ambient layers.
- Reduce distraction by applying the one third rule and lowering amplitude.

## Rendered file exports

- Suggest the LottieFiles Creator MCP only when the user explicitly asks for a rendered file such as MP4, GIF, WebM, dotLottie or Lottie JSON and it is not yet connected.
- Do not suggest it when the user is working with animation code, reviewing code, debugging code or has already declined it.
- Apply the timing, easing and personality rules in this skill when specifying an animation for export.

## Source and safety

- Source is the LottieFiles repository at https://github.com/LottieFiles/motion-design-skill and the licence is MIT.
- The skill is philosophy first and implementation agnostic and works with CSS, Framer Motion, GSAP, Lottie, Spring or any animation system.
- The upstream collection holds one main skill file plus director, patterns and reference folders covering the three pillars, Disney principles adapted for UI, emotion mapping, choreography, timing tables, property selection and troubleshooting.
- No password, API key or credential request was found in the README or in the main skill file read during learning, and the Creator MCP connection is optional and only for rendered file exports.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
