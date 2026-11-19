#!/usr/bin/env python3
"""Extract the HIG system-color tables (RGB in image alt text) into JSON + Markdown.
Usage: extract_colors.py <hig-corpus>/color.md <out.json>"""
import json, re, sys
text = open(sys.argv[1], encoding="utf-8").read()
out = {}
for title in ["System colors", "iOS, iPadOS system gray colors"]:
    m = re.search(r"^### " + re.escape(title) + r"\s*$(.*?)(?=^#|\Z)", text, re.M | re.S)
    rows = []
    for line in m.group(1).splitlines():
        if not line.startswith("| ") or "---" in line or line.startswith("| Name"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        name = cells[0]
        api = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cells[1])
        vals = []
        for c in cells[2:]:
            v = re.search(r"R-(\d+),\s*G-(\d+),\s*B-(\d+)", c)
            vals.append([int(v.group(1)), int(v.group(2)), int(v.group(3))] if v else None)
        hexes = ["#%02X%02X%02X" % tuple(v) if v else None for v in vals]
        rows.append({"name": name, "api": api, "light": hexes[0], "dark": hexes[1],
                     "ic_light": hexes[2], "ic_dark": hexes[3], "rgb": vals})
    out[title] = rows
json.dump(out, open(sys.argv[2], "w"), indent=1)
for t, rows in out.items():
    print("##", t)
    print("| Name | API | Light | Dark | Increased contrast light | Increased contrast dark |")
    print("|---|---|---|---|---|---|")
    for r in rows:
        print("| %s | `%s` | %s | %s | %s | %s |" % (r["name"], r["api"], r["light"], r["dark"], r["ic_light"], r["ic_dark"]))
