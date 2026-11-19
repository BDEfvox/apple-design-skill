#!/usr/bin/env python3
"""Check every API-like identifier in the skill's Markdown against Apple's documentation indexes.

Usage: check_apis.py [file-or-dir ...]   (default: apple-design/references and apple-design/SKILL.md)
Prints each identifier that is NOT a documented symbol, with Apple's closest names. Uses apple_api.py's cache.
"""
import difflib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "apple-design", "scripts"))
import apple_api  # noqa: E402

FRAMEWORKS = ["swiftui", "uikit", "appkit", "widgetkit", "activitykit", "avkit", "tipkit", "appintents",
              "corehaptics", "symbols", "charts", "mapkit", "storekit", "authenticationservices"]
CODE_RE = re.compile(r"`([^`\n]{2,90})`")
# Things in backticks that are not Apple APIs (CSS, HTML, ARIA, files, slugs, shell, JS/web APIs)
SKIP = re.compile(r"^(--|\.\.|#|@media|@supports|prefers-|env\(|var\(|calc\(|linear\(|python3|scripts/|references/|"
                  r"assets/|http|<|aria-|role=|:focus|:hover|navigator\.|document\.|window\.|matchMedia|"
                  r"font-|backdrop-|letter-|border|box-|color-mix|system-ui|ui-|-apple-|-webkit-)", re.I)
WEB_WORDS = {"popover", "dialog", "inputmode", "enterkeyhint", "showModal", "linear", "requestAnimationFrame",
             "IntersectionObserver", "startViewTransition", "animate", "ResizeObserver", "PlatformColor",
             "CupertinoTabScaffold", "CupertinoNavigationBar", "CupertinoButton", "BrowserWindow", "vibrancy",
             "titleBarStyle", "visualEffectState", "trafficLightPosition", "backgroundMaterial"}


def candidates(tok):
    t = tok.strip()
    if SKIP.match(t) or " " in t.strip() and not re.match(r"^\.?[A-Za-z_][\w.]*\(", t):
        return []
    if re.search(r"[{};=<>]|:\s|\s{2}", t) or t.endswith((".md", ".py", ".css", ".html", ".json", ".swift")):
        return []
    if re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)+", t) or re.fullmatch(r"[a-z]+", t) or re.fullmatch(r"[\d.%a-z]+", t):
        return []
    base = re.split(r"[(\s]", t.lstrip("."))[0]
    if not base or base in WEB_WORDS:
        return []
    if not re.search(r"[a-z][A-Z]|^[A-Z][a-z]+[A-Z]|^UI[A-Z]|^NS[A-Z]|^[A-Z][a-z]+$|\(", base + ("(" if "(" in t else "")):
        return []
    parts = [p for p in base.split(".") if p]
    return [parts[-1]] if parts else []


def main(args):
    targets = args or [os.path.join(ROOT, "apple-design", "references"), os.path.join(ROOT, "apple-design", "SKILL.md")]
    files = []
    for t in targets:
        if os.path.isdir(t):
            for dp, _, fns in os.walk(t):
                files += [os.path.join(dp, f) for f in fns if f.endswith(".md")]
        elif os.path.exists(t):
            files.append(t)
    names = set()
    for fw in FRAMEWORKS:
        try:
            for e in apple_api.load_index(fw):
                names.add(e["name"])
                names.add(e["name"].split(".")[-1])  # nested types: UIButton.Configuration -> Configuration
        except SystemExit:
            print("note: no index for", fw)
    lower = {n.lower(): n for n in names}
    pool = sorted(names)
    total = 0
    for f in sorted(files):
        misses = []
        for no, line in enumerate(open(f, encoding="utf-8"), 1):
            for m in CODE_RE.finditer(line):
                for c in candidates(m.group(1)):
                    if c in names:
                        continue
                    hint = lower.get(c.lower()) or ", ".join(difflib.get_close_matches(c, pool, n=3, cutoff=0.8))
                    misses.append((no, m.group(1), hint))
        if misses:
            print("== %s" % os.path.relpath(f, ROOT))
            for no, tok, hint in misses:
                print("  %5d  %-45s %s" % (no, tok[:45], ("→ " + hint) if hint else ""))
            total += len(misses)
    print("\n%d identifier(s) not found as documented Apple symbols in: %s" % (total, ", ".join(FRAMEWORKS)))


if __name__ == "__main__":
    main(sys.argv[1:])
