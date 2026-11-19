#!/usr/bin/env python3
"""Check color contrast against Apple's HIG minimums (and WCAG), with Apple's system colors built in.

Usage:
  contrast.py <foreground> <background> [--size PT] [--bold]
  contrast.py <fg> <bg> <fg2> <bg2> ...            several pairs at once
  contrast.py --system [background]                 every system color as text on a background
                                                    (default: white and black)

Colors: #RGB, #RRGGBB, #RRGGBBAA, rgb(…)/rgba(…), or an Apple system color name with an optional
appearance suffix: blue, blue/dark, blue/ic (increased contrast, light), blue/ic-dark, systemGray6/dark.
Semi-transparent foregrounds are composited over the background first.

HIG minimums (accessibility page, Nov 2026): text up to 17 pt needs 4.5:1; 18 pt and up, or bold text
of any size, needs 3:1. WCAG 2.2 AA uses the same 4.5:1 / 3:1 split (large = 18 pt, or 14 pt bold);
AAA is 7:1 / 4.5:1. Non-text UI parts (icons, control borders) need 3:1 under WCAG 1.4.11.

Examples:
  contrast.py "#8E8E93" white            secondary gray text on white
  contrast.py blue white --size 15       is system blue OK for 15 pt link text on white?
  contrast.py --system "#F2F2F7"         all system colors on grouped-background gray
"""

import re
import sys

# Apple system colors, iOS/iPadOS 26+ values from the HIG color page (Specifications), snapshot 19 Nov 2026.
SYSTEM = {
    "red": ("#FF383C", "#FF4245", "#E9152D", "#FF6165"),
    "orange": ("#FF8D28", "#FF9230", "#C55300", "#FFA056"),
    "yellow": ("#FFCC00", "#FFD600", "#A16A00", "#FEDF43"),
    "green": ("#34C759", "#30D158", "#008932", "#4AD968"),
    "mint": ("#00C8B3", "#00DAC3", "#008575", "#54DFCB"),
    "teal": ("#00C3D0", "#00D2E0", "#008198", "#3BDDEC"),
    "cyan": ("#00C0E8", "#3CD3FE", "#007EAE", "#6DD9FF"),
    "blue": ("#0088FF", "#0091FF", "#1E6EF4", "#5CB8FF"),
    "indigo": ("#6155F5", "#6D7CFF", "#564ADE", "#A7AAFF"),
    "purple": ("#CB30E0", "#DB34F2", "#B02FC2", "#EA8DFF"),
    "pink": ("#FF2D55", "#FF375F", "#E7124D", "#FF8AC4"),
    "brown": ("#AC7F5E", "#B78A66", "#956D51", "#DBA679"),
    "systemgray": ("#8E8E93", "#8E8E93", "#6C6C70", "#AEAEB2"),
    "systemgray2": ("#AEAEB2", "#636366", "#8E8E93", "#7C7C80"),
    "systemgray3": ("#C7C7CC", "#48484A", "#AEAEB2", "#545456"),
    "systemgray4": ("#D1D1D6", "#3A3A3C", "#BCBCC0", "#444446"),
    "systemgray5": ("#E5E5EA", "#2C2C2E", "#D8D8DC", "#363638"),
    "systemgray6": ("#F2F2F7", "#1C1C1E", "#EBEBF0", "#242426"),
    "white": ("#FFFFFF",) * 4,
    "black": ("#000000",) * 4,
}
APPEARANCE = {"": 0, "light": 0, "dark": 1, "ic": 2, "ic-light": 2, "ic-dark": 3}


def parse(c):
    s = c.strip()
    key = s.lower().replace(" ", "")
    name, _, app = key.partition("/")
    if name in SYSTEM:
        if app not in APPEARANCE:
            raise ValueError("unknown appearance '%s' (use light, dark, ic, ic-dark)" % app)
        return parse(SYSTEM[name][APPEARANCE[app]])
    m = re.fullmatch(r"rgba?\(([^)]*)\)", key)
    if m:
        parts = [p for p in re.split(r"[,\s/]+", m.group(1)) if p]
        r, g, b = (float(p[:-1]) * 2.55 if p.endswith("%") else float(p) for p in parts[:3])
        a = 1.0
        if len(parts) > 3:
            a = float(parts[3][:-1]) / 100 if parts[3].endswith("%") else float(parts[3])
        return (r / 255, g / 255, b / 255, a)
    h = key.lstrip("#")
    if len(h) in (3, 4):
        h = "".join(ch * 2 for ch in h)
    if len(h) not in (6, 8) or not re.fullmatch(r"[0-9a-f]+", h):
        raise ValueError("can't read color '%s'" % c)
    vals = [int(h[i:i + 2], 16) / 255 for i in range(0, len(h), 2)]
    return tuple(vals) if len(vals) == 4 else (*vals, 1.0)


def composite(fg, bg):
    a = fg[3]
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3)) + (1.0,)


def luminance(c):
    def ch(v):
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in c[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    bg = composite(bg, (1, 1, 1, 1)) if bg[3] < 1 else bg
    fg = composite(fg, bg)
    l1, l2 = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def verdict(r, size, bold):
    large = (size is not None and size >= 18) or bold
    need = 3.0 if large else 4.5
    hig = "PASS" if r >= need else "FAIL"
    aaa_need = 4.5 if large else 7.0
    aaa = "AAA" if r >= aaa_need else ("AA" if r >= need else "below AA")
    scope = ("%g pt" % size if size else "text up to 17 pt") + (" bold" if bold else "")
    return "%s HIG (needs %.1f:1 for %s) · WCAG %s · non-text UI %s" % (
        hig, need, scope, aaa, "OK" if r >= 3 else "below 3:1")


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    size, bold, args = None, False, []
    i = 1
    while i < len(argv):
        a = argv[i]
        if a == "--size":
            size = float(argv[i + 1]); i += 2; continue
        if a == "--bold":
            bold = True; i += 1; continue
        args.append(a); i += 1
    if args and args[0] == "--system":
        bgs = args[1:] or ["white", "black"]
        for bgname in bgs:
            bg = parse(bgname)
            print("\nSystem colors as text on %s" % bgname)
            print("%-14s %-8s %7s   %s" % ("color", "variant", "ratio", "for text up to 17 pt"))
            for name in SYSTEM:
                if name in ("white", "black"):
                    continue
                for app in (("light", "ic") if luminance(bg) > 0.5 else ("dark", "ic-dark")):
                    r = ratio(parse(name + "/" + app), bg)
                    print("%-14s %-8s %6.2f:1   %s" % (name, app, r, "PASS" if r >= 4.5 else ("3:1 only (large/bold)" if r >= 3 else "FAIL")))
        return
    if len(args) < 2 or len(args) % 2:
        raise SystemExit("give colors in foreground/background pairs (see --help)")
    for k in range(0, len(args), 2):
        fg, bg = parse(args[k]), parse(args[k + 1])
        r = ratio(fg, bg)
        print("%s on %s: %.2f:1 — %s" % (args[k], args[k + 1], r, verdict(r, size, bold)))


if __name__ == "__main__":
    try:
        main(sys.argv)
    except ValueError as e:
        raise SystemExit("error: %s" % e)
