#!/usr/bin/env python3
"""Read-only symmetric circular pill geometry calculator; Python standard library."""
import argparse
import json
import math


def geometry(height, icon, padding, border=0, width=None):
    values = [height, icon, padding, border] + ([] if width is None else [width])
    if not all(math.isfinite(v) for v in values):
        raise ValueError("All lengths must be finite CSS pixels.")
    if height <= 0 or icon <= 0 or padding < 0 or border < 0:
        raise ValueError("Height and icon must be positive; padding/border nonnegative.")
    if width is not None and width < height:
        raise ValueError("Width must be at least height for a horizontal pill.")
    if icon + 2 * border > height:
        raise ValueError("Icon does not fit the inner height; revise sizing first.")
    r = height / 2
    corner = r * r * (1 - math.pi / 4)
    delta = 2 * corner / height
    inset = r - icon / 2 - border
    return {
        "effective_radius_px": r,
        "corner_cutout_px2": corner,
        "end_cutout_px2": 2 * corner,
        "text_compensation_px": delta,
        "candidate_text_padding_px": padding + delta,
        "target_icon_padding_inside_border_px": inset,
        "icon_margin_if_existing_padding_kept_px": inset - padding,
        "note": "Text compensation is an outer-contour area heuristic; verify rendering."
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--height', required=True, type=float)
    p.add_argument('--icon', required=True, type=float)
    p.add_argument('--padding', required=True, type=float)
    p.add_argument('--border', default=0, type=float)
    p.add_argument('--width', type=float, help='Optional outer width, must be >= height')
    a = p.parse_args()
    try:
        result = geometry(a.height, a.icon, a.padding, a.border, a.width)
    except ValueError as exc:
        p.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
