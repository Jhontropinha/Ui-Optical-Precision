# Geometry and CSS adaptation

## Coordinate model

All lengths below are CSS pixels after conversion to a common unit. Use the outer border box unless stated otherwise. H = outer height, W = outer width, r = effective circular corner radius, b = uniform border width, s = square icon-box side, p = existing inline padding (inside the border). A full horizontal pill assumes W >= H and equal semicircular ends; r = H/2. If W < H, it is not this model. CSS scales overlapping radii; computed style alone may report the specified rather than the used radius. Do not plug 999 into the formula simply because CSS says 999px. For ordinary symmetric circular corners, clamp r to min(W/2,H/2). Elliptical or unequal radii need a different model.

## 1. Icon concentricity

The end-cap center is r from the outer inline edge and H/2 from the outer top. A centered icon of width s has its near edge at r - s/2. Required padding inside a uniform border is r - s/2 - b. If an existing padding p is kept, internal icon margin = r - s/2 - b - p. Mirror for inline-end; logical properties support RTL. For symmetric vertical padding py and icon occupying the entire inner content height, this reduces to the video's `calc(var(--py) - var(--px))`.

Example: H=40, s=24, b=0, p=16. r=20, target padding=8, margin=-8. The icon center changes from 28 to 20 pixels from the end. For a 20px icon instead, target padding=10, not 8. With a 1px border and the original 24px icon, target internal padding is 7. Reject negative target padding rather than clipping an oversized icon; check minimum hit area and actual visible ink. For a rectangular rounded component that is not a full pill, corner centers are not necessarily the component's vertical midpoint; do not force the pill formula on it.

## 2. Text-side compensation

A square corner of side r loses A = r²(1 - π/4) in a circular cutout. A symmetric end has two such corners. Across reference height H, the equivalent mean width is delta = 2A/H. For a full pill (H=2r), delta = r(1 - π/4) ≈ 0.2146018366r. Add this to the intended text-end padding as a starting hypothesis. The video's example H=40, r=20, p=16 gives A=85.8407 px² per corner, total 171.6815 px², delta=4.2920 px and padding=20.2920 px. A baseline of 16px without compensation has approximate mean visual space 11.708px in this simplified model. This is not an exact measure of how a human sees a glyph. It averages over the full outer height, not glyph height; border, text metrics, icon shapes and background can change the result. Reassess visually. The Tutor example reports a 1.6px adjustment; it is not a universal constant.

For a border-aware example, the icon formula explicitly subtracts b. Text compensation above uses outer shape only; it is a heuristic even with borders, not an exact inner-contour result. If precision on the inner contour matters, measure that contour and relevant height consistently.

## 3. Role-aware edges

- leading icon + label: icon at start cap, text compensation at end.
- label + trailing icon: reverse using logical sides.
- icon + label + icon: both ends use icon geometry; preserve internal gaps.
- text only: evaluate both text ends equally; do not apply compensation twice to one end.
- icon only: use centered circular or existing icon control with accessible name and adequate target; no text compensation.
- loading icon, hidden optional icon, or conditional children: resolve the actual rendered role; prefer explicit component variants or data attributes over broad `:first-child` rules. Ensure conditional content also updates the variant.

Prefer CSS custom properties, logical padding and existing design-system tokens. With a known single-line geometry, e.g. `--height: 2.5rem; --icon-size: 1.5rem; --radius: calc(var(--height) / 2); --text-compensation: calc(var(--radius) * 0.2146018366);`, these adapt with root font size. The reference demo uses `min-block-size` and a single-line assumption with normal intrinsic width. If content wraps or the actual height differs from the token, fall back to baseline styles or recompute using actual dimensions; never force a fixed height that clips text. Check fit at small viewports. Do not adopt newer CSS typed arithmetic without checking supported browsers; the dimensionless coefficient avoids length-squared arithmetic in CSS. See the example asset for a complete, intentionally isolated implementation.

## 4. Broader application (extension, not a claim from the video)

For rounded nested cards, consistent inset d can suggest inner radius max(0, outer radius - d) when contours are concentric. For uneven insets, elliptical radii, cards with different semantic hierarchy or independently styled corners, preserve intentional design. Text ink, SVG path bounds, baseline and line-height may matter more than box centers. Use shared scale/tokens and visual comparison; do not prescribe a universal 8px grid or forced pixel rounding. Subpixel CSS lengths are legitimate. Avoid applying optical compensation to a grid or layout that is already aligned intentionally.
