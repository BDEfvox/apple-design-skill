#!/usr/bin/env python3
"""Fit CSS `corner-shape: superellipse(K)` + a radius scale to Apple's continuous ("squircle") corner.

Apple's continuous rounded-rect corner is not a true superellipse. The curve below is the widely used
reverse-engineering of UIKit's continuous corner (published by PaintCode for iOS 7 and reused in many
open-source "continuous corners" libraries): three cubic Beziers joined by two short lines, reaching
1.52866483 x r along each edge. It is a community measurement, not an Apple-published formula, but CALayer.cornerCurveExpansionFactor(.continuous)
returns 1.528665, and a corner rendered by Core Animation (macOS 27 SDK) lies within 0.005 r of it
(research/corner-research.md).

CSS Borders 4 defines superellipse(K) inside the border-radius box R x R as |x|^n + |y|^n = 1 with n = 2^K
(K=1 is the ordinary round corner, `squircle` is K=2). This script searches K and R/r for the smallest
maximum distance between the two curves, in units of r.

Result (Dec 2026): K = 1.38, R = 1.24 r, max error 0.0040 r. A plain circle (K=1, R=r) is off by 0.0125 r;
`corner-shape: squircle` at the same radius (K=2, R=r) is off by 0.187 r.

Usage: python3 tools/fit_corner_shape.py [--fast]
"""
import math
import sys

L = 1.52866483
SEGMENTS = [  # (start, control1, control2, end) in (u, v): u along the top edge from the corner, v down the side
    ((L, 0), (1.08849323, 0), (0.86840689, 0), (0.66993427, 0.06549600)),
    ((0.66993427, 0.06549600), None, None, (0.63149399, 0.07491100)),
    ((0.63149399, 0.07491100), (0.37282392, 0.16905899), (0.16905899, 0.37282392), (0.07491100, 0.63149399)),
    ((0.07491100, 0.63149399), None, None, (0.06549600, 0.66993427)),
    ((0.06549600, 0.66993427), (0, 0.86840689), (0, 1.08849323), (0, L)),
]


def apple_points(steps=200):
    pts = []
    for p0, c1, c2, p3 in SEGMENTS:
        for i in range(steps):
            t = i / steps
            if c1 is None:
                pts.append((p0[0] + (p3[0] - p0[0]) * t, p0[1] + (p3[1] - p0[1]) * t))
            else:
                m = 1 - t
                pts.append(tuple(m ** 3 * p0[k] + 3 * m * m * t * c1[k] + 3 * m * t * t * c2[k] + t ** 3 * p3[k]
                                 for k in (0, 1)))
    pts.append((0, L))
    return pts


def superellipse_points(R, K, steps=400):
    n = 2 ** K
    out = []
    for i in range(steps + 1):
        th = (math.pi / 2) * i / steps
        c, s = math.cos(th), math.sin(th)
        out.append((R * (1 - c ** (2 / n)) if c > 0 else R, R * (1 - s ** (2 / n)) if s > 0 else R))
    return out


def max_error(R, K, pts, stride=5):
    curve = superellipse_points(R, K)
    worst = 0.0
    for u, v in pts[::stride]:
        if u > R and v > R:
            continue
        d = min(math.hypot(u - a, v - b) for a, b in curve)
        if u >= R:
            d = min(d, abs(v))  # straight top edge beyond the corner box
        if v >= R:
            d = min(d, abs(u))
        worst = max(worst, d)
    return worst


def main():
    fast = "--fast" in sys.argv
    pts = apple_points()
    ks = [1.0 + x / (20 if fast else 50) for x in range(0, 21 if fast else 51)]
    rs = [1.0 + x / (20 if fast else 100) for x in range(0, 13 if fast else 61)]
    best = min((max_error(R, K, pts), R, K) for K in ks for R in rs)
    print("best fit: corner-shape: superellipse(%.2f); border-radius: %.2f x r   (max error %.4f r)"
          % (best[2], best[1], best[0]))
    print("plain circle, same radius:          max error %.4f r" % max_error(1.0, 1.0, pts))
    print("corner-shape: squircle, same radius: max error %.4f r" % max_error(1.0, 2.0, pts))


if __name__ == "__main__":
    main()
