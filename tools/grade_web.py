#!/usr/bin/env python3
"""Programmatic checks for the web-reading-dashboard eval. Usage: grade_web.py <index.html> -> JSON to stdout.

Each check returns passed + evidence. Checks that need judgment (glass placement, narrow-width nav) are heuristics;
the grader confirms them by reading the file / screenshots before recording a final verdict.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(os.path.dirname(HERE), "apple-design", "scripts")
sys.path.insert(0, SCRIPTS)
from contrast import parse, ratio  # noqa: E402


def blocks(css):
    """Yield (selector, body) for simple rule blocks, including those nested in @media."""
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        yield m.group(1).strip(), m.group(2)


def main(path):
    html = open(path, encoding="utf-8").read()
    css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S | re.I)) + "\n" + \
        "\n".join(re.findall(r'style="([^"]*)"', html))
    low = html.lower()
    res = []

    def add(text, ok, ev):
        res.append({"text": text, "passed": bool(ok), "evidence": ev})

    fonts = re.findall(r"font-family\s*:\s*([^;}{]+)", css)
    sys_stack = any(("system-ui" in f or "-apple-system" in f) for f in fonts)
    add("uses a system font stack and loads no font files",
        sys_stack and "@font-face" not in low and not re.search(r"\.(woff2?|otf|ttf)\b", low),
        "font-family values: %s" % [f.strip()[:60] for f in fonts[:3]])

    ext = re.findall(r"""(?:src|href)\s*=\s*["'](https?:)?//[^"']+""", html, re.I) + re.findall(r"url\(\s*['\"]?https?://", css, re.I) + re.findall(r"@import\s+url\(\s*['\"]?https?:", css, re.I)
    add("makes no external network requests", not ext, "external refs: %d" % len(ext))

    dark = "prefers-color-scheme: dark" in low.replace("  ", " ") or "prefers-color-scheme:dark" in low or "light-dark(" in low
    add("supports dark mode", dark, "prefers-color-scheme/light-dark present: %s" % dark)

    bf = [(s, b) for s, b in blocks(css) if "backdrop-filter" in b]
    content_words = re.compile(r"book|row|card|summary|stat|item|list|cell|tile|panel|content|main", re.I)
    chrome_words = re.compile(r"side|nav|tab|toolbar|bar|header|search|float|fab|glass|sheet|popover|menu|dialog|modal|top", re.I)
    bad = [s for s, b in bf if content_words.search(s) and not chrome_words.search(s)]
    add("blur/backdrop-filter only on bars and floating controls (heuristic)", not bad,
        "selectors with backdrop-filter: %s; suspicious: %s" % ([s[:40] for s, _ in bf], bad))

    stale = [h for h in ("007aff", "ff3b30", "ff9500") if h in low]
    add("does not use pre-2025 #007AFF/#FF3B30/#FF9500", not stale, "found: %s" % stale)

    # contrast: custom properties for text vs backgrounds, per appearance (rough)
    def props(scope_css):
        return {k: v.strip() for k, v in re.findall(r"(--[\w-]+)\s*:\s*([^;}{]+)", scope_css)}
    root_light = props(css.split("prefers-color-scheme")[0]) if "prefers-color-scheme" in css else props(css)
    notes, fails = [], []
    for name, val in root_light.items():
        if re.search(r"text|label|fg|ink|secondary|muted|subtle", name) and not re.search(r"bg|background|fill|size|weight|lead|track", name):
            for bgn in ("--bg", "--background", "--surface", "--card", "--grouped-background", "--system-background", "--secondary-background", "--bg-elevated", "--card-bg"):
                if bgn in root_light:
                    try:
                        r = ratio(parse(val), parse(root_light[bgn]))
                        notes.append("%s on %s %.2f" % (name, bgn, r))
                        if r < 4.5:
                            fails.append("%s on %s %.2f" % (name, bgn, r))
                    except Exception:
                        pass
    add("primary/secondary text >= 4.5:1 (light tokens; dark checked by hand)", not fails and notes,
        "measured: %s; fails: %s" % (notes[:6], fails))

    small = []
    for s, b in blocks(css):
        if re.search(r"button|\.btn|tab|side|nav|row|item|link|a\b", s, re.I):
            for prop, v in re.findall(r"(?<![-\w])(min-height|height)\s*:\s*(\d+(?:\.\d+)?)px", b):
                if 2 < float(v) < 44:
                    small.append("%s %s:%spx" % (s[:30], prop, v))
    has44 = bool(re.search(r"(min-height|height)\s*:\s*(4[4-9]|[5-9]\d)px", css)) or "--target" in css or "44px" in css
    add("controls have >= 44 px targets (heuristic)", has44 and not small, "44px present: %s; small: %s" % (has44, small[:5]))

    fv = ":focus-visible" in css
    bare = re.search(r"outline\s*:\s*(none|0)\b", css) and not fv
    add("visible focus styles, no bare outline:none", fv and not bare, ":focus-visible present: %s" % fv)

    add("respects prefers-reduced-motion", "prefers-reduced-motion" in low, "")
    fb = "prefers-reduced-transparency" in low or re.search(r"@supports\s+not\s*\(\s*(-webkit-)?backdrop-filter", low) or not bf
    add("fallback for reduced transparency / no backdrop-filter", fb, "")

    mq = re.findall(r"@media[^{]*\((?:max|min)-width\s*:\s*(\d+)px", css) + re.findall(r"@container", css)
    tabbar = re.search(r"tab-?bar|bottom-?nav|tabbar", low)
    add("narrow widths switch to tab bar / compact nav (heuristic)", bool(mq) and bool(tabbar), "width queries: %s; tab bar markup: %s" % (mq[:4], bool(tabbar)))

    sem = ("<nav" in low, bool(re.search(r'type="search"|role="search"', low)) and bool(re.search(r"aria-label|<label", low)),
           "<progress" in low or 'role="progressbar"' in low)
    add("accessible semantics: nav, labelled search, progress values", all(sem), "nav, search+label, progress: %s" % (sem,))

    # audit.py high findings
    out = subprocess.run([sys.executable, os.path.join(SCRIPTS, "audit.py"), path, "--json"], capture_output=True, text=True)
    try:
        findings = json.loads(out.stdout)
    except Exception:
        findings = []
    highs = [f for f in findings if f.get("severity") == "high"]
    res.append({"text": "(extra) audit.py high findings", "passed": not highs, "evidence": "%d findings, %d high: %s" % (len(findings), len(highs), [f["rule"] for f in findings])})
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
