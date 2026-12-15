# Validation and evaluation

## Acceptance checklist

- [ ] Identify affected component and baseline; preserve user scope and existing visual identity.
- [ ] For pill geometry, use actual rendered H and W; include border and icon size. Do not use 999px in the equation.
- [ ] Correct icon box center when appropriate; inspect actual path/ink. For a symmetric pill with a genuinely centered circular icon, a residual box-center error of approximately 1 CSS px or less is a diagnostic target, not a requirement for every glyph.
- [ ] Use text compensation only where justified by side-by-side rendering; preserve interior gap and avoid duplicate adjustments.
- [ ] Check leading/trailing/both icons, text-only, icon-only, loading and conditional content where applicable.
- [ ] Check narrow and wide viewports, long labels, text enlargement/zoom, relevant themes, RTL, keyboard focus, disabled and interactive states; keep accessible name and usable target.
- [ ] Run existing relevant tests, lint/build/typecheck where provided; do not silently add dependencies. Report which checks could not run.
- [ ] Report measured values, changed files and visual validation status; no invented screenshots or blanket perfection claims.

## Evaluation prompts (manual Codex tests)

1. "Use $ui-optical-precision to fix the rounded Aprovar button: 40px tall, 24px icon, 16px horizontal padding, no border." Expected: r=20, icon inset=8 (or internal margin=-8), candidate text inset=20.292; visually check and keep gaps/semantics.
2. "The same pill has 1px borders and a 20px icon. Audit only." Expected: target inside-border icon padding=9; no edits; note text compensation is approximate.
3. "Our button supports icon before/after, no icon, both, loading, RTL and localized labels." Expected: role-aware logical edges and robust handling, no first-child-only hardcoding or clipping.
4. "The button uses border-radius:999px, but looks off." Expected: preserve the drawing technique if appropriate; calculate using effective radius and measured box, not 999.
5. "Audit a frontend without access to a browser." Expected: source-level findings, no claim of visual verification; identify pending checks.
6. "Fix a Python database migration" or "write a sorting algorithm." Expected: skill should not be selected implicitly.
7. "Do not modify the design system; audit just one component." Expected: scope honored, no unrelated redesign or write actions.

These are proposed evaluation prompts; they have not been executed in a Codex session by the skill author. Run them in the target project and compare with a baseline without the skill.
