# Source notes

Source: user-supplied MP4, about 104 seconds, identified by the end card as José Carlos Amorim (@josecarlosamorim.ai). Reviewed the visible frames, diagrams, code and burned-in Portuguese captions at regular intervals plus closer samples of the formulas. Audio was not transcribed; this is not a complete speech transcript. Timestamps are approximate.

The original video's educational content and inspiration are credited to José Carlos Amorim. Jonatha Maicon (Jhontropinha) independently adapted the demonstrated concepts into the Agent Skills format; this is not a claim of endorsement or collaboration.

Creator profiles supplied for attribution:
- [Instagram](https://www.instagram.com/josecarlosamorim.ai?fqnt=MTJzbnlwOXFvOGo5bA==)
- [YouTube](https://youtube.com/@josecarlosamorim-ai?si=VAuOfjKC9tk-WcMP)

The repository's MIT license does not extend to the original video or third-party materials.

| Time | Observed teaching |
| --- | --- |
| 00:00–00:17 | The "Aprovar" pill looks good at first. Example uses vertical padding 0.5em (8px in its illustrated scale), horizontal padding 1em (16px), and nominal radius 999px. |
| 00:18–00:33 | Icon is off the circular cap center by 8px in the example; the rounded text end loses area, making 16px nominal space appear closer to 12px on average. |
| 00:34–00:40 | Icon adjustment: `margin-inline-start: calc(var(--py) - var(--px));` yields the illustrated 8px surrounding space. |
| 00:41–00:52 | Corner cutout is r²(1 − π/4); spreading the two symmetric cutouts across the illustrated height yields roughly 4.3px compensation. Text side example shows `calc(1em + 4.3px)`. The displayed equation is mathematical notation, not valid executable CSS by itself. |
| 00:53–01:02 | Using 999px in the geometry produces incorrect numerical results; the illustrated 40px height implies r=20px. The video shows `--r: calc(var(--altura) / 2)`. |
| 01:03–01:08 | Individual children define what space they need at their ends, so icon placement changes or absence can be handled. The on-screen `:first-child` / `:last-child` example is schematic, not a complete selector strategy. |
| 01:09–01:17 | Before/after of the Tutor pill, with the icon centered and the example labeled as a 1.6px error (20px vs 21.6px). |
| 01:18–01:41 | Multiple small geometric inconsistencies across an interface accumulate; applying consistent rules improves visual cohesion. |

The reusable skill operationalizes these observations for Codex and other compatible agents. Role-aware selectors, border-aware formulas, accessibility, RTL, responsive checks, nested cards, evaluation prompts and the calculator are engineering additions, not attributed verbatim to the video. The math describes an average cutout width and does not establish a universal psychophysical law of aesthetics. The goal is to use it as a testable starting point and preserve designs when no issue is demonstrated.
