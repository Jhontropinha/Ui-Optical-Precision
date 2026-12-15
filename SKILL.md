---
name: ui-optical-precision
description: Create, audit, or refine web UI optical alignment, concentric pill buttons, icon/text spacing, effective corner radii, and consistent component geometry. Use for frontend CSS, visual polish, design-system components, badges, chips, tabs, and screenshot-based spacing fixes; skip unrelated backend, algorithm, or purely functional tasks.
---

# UI Optical Precision

Apply geometric reasoning and rendered evidence to improve existing visual designs. Preserve the user's requested scope, design language, semantic behavior, and project conventions. Do not redesign unrelated UI or turn every control into a pill.

## Portability

This skill uses the open Agent Skills format. Follow the host agent's discovery, permissions, and execution mechanisms. The optional `agents/openai.yaml` file is Codex-specific and is not required by other agents. Resolve references, assets and scripts relative to the skill directory. If the host cannot access files, a terminal or a browser, use the supplied materials and available tools, perform calculations manually when needed, and explicitly report missing validation. Never assume capabilities based solely on the model name.

## Workflow

1. Inspect the project and applicable repository instructions (such as AGENTS.md, CLAUDE.md, GEMINI.md, or the host agent's equivalent). Locate shared components, styles, tokens, variants, and existing visual/browser tests. Establish whether the task is audit-only or implementation. For an audit, do not edit source unless asked.
2. Establish a baseline: render the affected views when browser tools are available; record viewport, theme, direction, font size, state and screenshots. Inspect computed dimensions, padding, border widths, radius, icon bounds, text line-height and gap. If no browser is available, inspect source and mark visual checks as pending; never claim visual verification from code alone.
3. Diagnose the actual problem. Separate box alignment, visible glyph alignment, circular concentricity, edge-area compensation and component-to-component consistency. Distinguish intentional asymmetry from a defect. Prioritize repeated or clearly visible defects rather than adding speculative micro-adjustments.
4. For circular ends, read `references/geometry.md`. Compute the actual rendered radius and the center of the end cap. For a circular icon with a square box of side s, the target distance from outer inline edge to icon box is r - s/2 for a centered full pill. Subtract the border and existing padding when computing the required adjustment. Inspect SVG viewBox and visible ink before treating a box center as optical center. Use logical properties. If dimensions are unknown or the icon does not fit, retain safe spacing and measure before changing it.
5. For a text-facing rounded edge, estimate compensation from the two corner cutouts divided by the reference height. For a uniform full pill with height H and radius H/2, this equals r * (1 - pi/4). Add to the baseline text-side padding only when a visual comparison supports the adjustment. This is an area-based heuristic, not a universal perception law. For rectangular or mildly rounded controls, retain normal tokens unless evidence indicates an issue. Do not use a declared 999px radius as the physical radius. CSS may legitimately use it to draw a pill.
6. Resolve each end from its actual visible content role (icon or text). Cover leading icon, trailing icon, both icons, text-only and icon-only; do not assume first child is always an icon. Preserve interior gap and avoid double-counting padding or margins. For arbitrary heights, wrapping, asymmetric corners, mixed units or complex shapes, use measured geometry or safe existing spacing rather than hardcoding the video example. Prefer reusable tokens, scoped selectors and simple CSS over runtime JS; do not introduce a dependency solely for this correction. The standalone `assets/pill-example.html` is a reference, not a required component library.
7. Implement the smallest change that resolves the issue at the shared source. Keep native semantics, accessible names for icon-only controls, focus indicators, hit areas, contrast, disabled/loading states, RTL and text zoom. Do not shrink text, clip labels or change interactive behavior to achieve alignment. Avoid blanket offsets, transforms, negative margins on interactive hit targets, global selectors and visual-only hiding of content. A negative margin on an internal decorative icon is acceptable when derived from geometry and checked for overlap.
8. Run relevant existing lint, typecheck, build and tests using the project's toolchain. Re-render before/after with matching conditions if possible. Check icon positions, text-only and mixed variants, narrow/wide layouts, long translated labels, 200% zoom or enlarged text, keyboard focus, relevant themes and RTL. Read `references/validation.md` for the checklist and evaluation prompts. Fix regressions, revert unnecessary adjustments and report unavailable checks explicitly.
9. Deliver a concise summary: observed issue, measured or inferred geometry, change and rationale, files touched, verification results, and remaining limitations. Never invent measurements or claim screenshots/tests were run if they were not. Do not commit, publish or deploy unless authorized.

## Supporting resources

- `references/geometry.md`: formulas, assumptions, CSS adaptation and worked examples; consult before computing offsets.
- `references/video-notes.md`: source-derived observations and boundaries; consult when explaining the original technique.
- `references/validation.md`: acceptance checklist and invocation/evaluation cases.
- `scripts/optical_geometry.py`: optional offline calculator for a symmetric pill, e.g. `python scripts/optical_geometry.py --height 40 --icon 24 --padding 16`. Run from the skill directory or use its resolved path. Requires Python 3 only; never edits project files.
- `assets/pill-example.html`: standalone before/after demo with all content variants, no dependencies. Adapt the idea, not the demo palette or dimensions, to the project.
