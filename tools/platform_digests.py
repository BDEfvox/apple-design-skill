#!/usr/bin/env python3
"""Collect every page's 'Platform considerations' subsections into one digest per platform.
Usage: platform_digests.py <hig-corpus-dir> <out-dir>"""
import os, re, sys
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
PLATS = {"ios": "iOS", "ipados": "iPadOS", "macos": "macOS", "tvos": "tvOS", "visionos": "visionOS", "watchos": "watchOS"}
buckets = {k: [] for k in PLATS}
for fn in sorted(os.listdir(src)):
    if not fn.endswith(".md") or fn.startswith("_"):
        continue
    text = open(os.path.join(src, fn), encoding="utf-8").read()
    title = text.splitlines()[0].lstrip("# ").strip()
    slug = fn[:-3]
    m = re.search(r"^## Platform considerations\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        continue
    sec = m.group(1)
    for h in re.finditer(r"^### (.+?)\s*$(.*?)(?=^### |\Z)", sec, re.M | re.S):
        head, body = h.group(1), h.group(2).strip()
        body = "\n".join(l for l in body.splitlines() if not l.startswith("[Image:") and not l.startswith("[Video:"))
        body = re.sub(r"\n{3,}", "\n\n", body).strip()
        if not body:
            continue
        for key, name in PLATS.items():
            if re.search(r"\b" + name + r"\b", head, re.I):
                buckets[key].append("## %s (`%s`) — %s\n\n%s\n" % (title, slug, head, body))
    # pages that say "No additional considerations for X"
    nm = re.search(r"No additional considerations for ([^.]+)\.", sec)
for key, items in buckets.items():
    with open(os.path.join(out, key + ".md"), "w", encoding="utf-8") as f:
        f.write("# Platform considerations digest: %s\n\nEvery HIG page's platform-specific subsection that names %s, collected mechanically from the corpus.\n\n" % (PLATS[key], PLATS[key]))
        f.write("\n".join(items))
    print(key, len(items), "sections")
