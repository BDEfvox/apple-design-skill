#!/usr/bin/env python3
"""Static HIG lint for SwiftUI/UIKit and web code. Findings are leads, not verdicts: open each location first.

Usage:
  audit.py <path> [<path>...] [--json] [--min-severity low|medium|high] [--rules SW001,WB003] [--strict]
  audit.py --list-rules

Walks directories (skips .git, node_modules, build, dist, .next, Pods, DerivedData, .build, vendor, *.min.* files
and files over 1 MB). Swift: .swift. Web: .css .scss .sass .less .html .htm .jsx .tsx .js .ts .vue .svelte.

Output: text grouped by file (path:line  [SEVERITY] RULE  message, then fix: and hig: lines), or --json (a list of
{file, line, rule, severity, message, fix, hig}). Exit code 0, or 1 with --strict when there is a high finding.

Examples:
  audit.py ./MyApp                        lint a Swift project
  audit.py site/ --min-severity medium    web project, hide low findings
  audit.py src --rules WB003,WB014 --json
"""

import bisect
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
try:
    import contrast as _contrast  # sibling script: parse() and ratio()
except Exception:  # pragma: no cover - contrast.py missing
    _contrast = None

SKIP_DIRS = {".git", "node_modules", "build", "dist", ".next", "Pods", "DerivedData", ".build", "vendor"}
MAX_BYTES = 1024 * 1024
SWIFT_EXT = {".swift"}
CSS_EXT = {".css", ".scss", ".sass", ".less"}
MARKUP_EXT = {".html", ".htm", ".vue", ".svelte"}
SCRIPT_EXT = {".jsx", ".tsx", ".js", ".ts"}
SEV_ORDER = {"low": 0, "medium": 1, "high": 2}

# id, severity, message, fix, hig slugs
_RULES = [
    ("SW001", "medium", "Hard-coded colour; it won't adapt to Dark Mode or Increased Contrast.",
     "Use semantic system colours or asset-catalog colours with dark and increased-contrast variants.",
     ["color", "dark-mode"]),
    ("SW002", "high", "Fixed font size; text won't scale with Dynamic Type.",
     "Use text styles (.body, .headline ...) or @ScaledMetric / UIFontMetrics so Dynamic Type works.",
     ["typography"]),
    ("SW003", "low", ".foregroundColor is deprecated.", "Use .foregroundStyle(_:) instead.", ["color"]),
    ("SW004", "medium", "Tap target frame smaller than 44 pt.",
     "Touch targets: at least 44x44 pt (60x60 pt visionOS); grow with .contentShape or padding. (macOS controls: default 28x28 pt, minimum 20x20 pt — ignore this hit for Mac-only views.)",
     ["buttons", "accessibility"]),
    ("SW005", "high", "Icon-only Button with no text label or accessibility label.",
     'Use Button("Add Item", systemImage: "plus", action:) or add .accessibilityLabel.', ["accessibility"]),
    ("SW006", "low", "Content ignoring the safe area.",
     "Let only backgrounds extend under bars; keep controls and text inside the safe area.", ["layout"]),
    ("SW007", "medium", "UIScreen.main assumes a fixed screen size.",
     "Read size from the view/scene (GeometryReader, trait collection displayScale); iPhone apps are resizable in iOS 27.",
     ["layout"]),
    ("SW008", "medium", "Layout decided by device idiom.",
     "Lay out by size class / available width, not device idiom or orientation.", ["layout"]),
    ("SW009", "medium", "Liquid Glass used on content rows or too many times in one file.",
     "Liquid Glass is for the functional layer (controls, bars), not content rows or cards; use standard materials or plain surfaces.",
     ["materials"]),
    ("SW010", "medium", "Custom bar background.",
     "Remove bar backgrounds; put colour in the content layer and let the system glass handle bars.",
     ["toolbars", "tab-bars"]),
    ("SW011", "medium", "Looping or long animation in a file that never checks Reduce Motion.",
     r"Respect Reduce Motion: read @Environment(\.accessibilityReduceMotion) and swap motion for a fade or nothing.",
     ["motion", "accessibility"]),
    ("SW012", "medium", ".onTapGesture on Text/Image/HStack instead of a Button.",
     "Use Button so it gets accessibility traits, focus and press states.", ["buttons", "accessibility"]),
    ("SW013", "low", "Pre-2025 system colour hex (blue/red/orange).",
     "Use system colours (Color.blue / .tint); the 2025 values changed.", ["color"]),
    ("SW014", "medium", "App forces one appearance.",
     "Support both appearances; don't force light or dark app-wide.", ["dark-mode"]),
    ("SW015", "low", "NavigationView is deprecated.", "Use NavigationStack or NavigationSplitView.",
     ["layout", "split-views"]),
    ("SW016", "low", "Hamburger menu button.", "Prefer a tab bar or sidebar for top-level navigation.",
     ["tab-bars", "sidebars"]),
    ("SW017", "low", "`.cornerRadius(_:)` is deprecated and draws quarter-circle corners.",
     "Use .clipShape(.rect(cornerRadius: r)) (continuous by default) or ConcentricRectangle for nested shapes.",
     ["materials"]),
    ("SW018", "low", "Rounded shape forced to circular corners.",
     "Drop `style: .circular`; Apple's rounded rectangles use continuous corners (the SwiftUI default).",
     ["materials"]),
    ("SW019", "low", "layer.cornerRadius without cornerCurve = .continuous; UIKit layers default to circular corners.",
     "Set layer.cornerCurve = .continuous (iOS 13+), or on iOS 26+ use view.cornerConfiguration (UICornerConfiguration).",
     ["materials"]),
    ("WB001", "high", "font-size below 11px.",
     "11 pt is the iOS minimum and 17 pt the default body size; use >= 11px and body about 17px.", ["typography"]),
    ("WB002", "high", "Viewport meta blocks zoom.", "Allow zoom (remove user-scalable=no / maximum-scale=1).",
     ["accessibility"]),
    ("WB003", "high", "outline removed and no :focus-visible style anywhere in the file.",
     "Keep a visible focus ring (:focus-visible).", ["accessibility", "keyboards"]),
    ("WB004", "medium", "backdrop-filter without -webkit-backdrop-filter in the same rule.",
     "Add the -webkit- prefix for Safari.", ["materials"]),
    ("WB005", "medium", "backdrop-filter with no Reduce Transparency or @supports fallback.",
     "Provide an opaque fallback for Reduce Transparency (prefers-reduced-transparency) and unsupported browsers.",
     ["materials", "accessibility"]),
    ("WB006", "medium", "Animation or transition in a file with no prefers-reduced-motion.",
     "Add a prefers-reduced-motion: reduce block.", ["motion"]),
    ("WB007", "medium", "No Dark Mode support found in the scanned web files.",
     "Support Dark Mode with tokens (prefers-color-scheme, color-scheme).", ["dark-mode"]),
    ("WB008", "low", "Pre-2025 Apple colour hex.",
     "2025 values: blue #0088FF, red #FF383C, orange #FF8D28, indigo #6155F5, purple #CB30E0; use increased-contrast variants for small text.",
     ["color"]),
    ("WB009", "medium", "Button/link styled smaller than 44px.",
     "Hit target >= 44x44 px (pad the target if the visual is smaller).", ["buttons", "accessibility"]),
    ("WB010", "high", "@font-face ships Apple's SF / New York font files (licence forbids this).",
     "Don't ship Apple's fonts on the web; use system-ui, -apple-system, BlinkMacSystemFont stacks.",
     ["typography"]),
    ("WB011", "high", "Apple logo used.", "Never use the Apple logo in your UI.", ["branding"]),
    ("WB012", "medium", "viewport-fit=cover but no env(safe-area-inset-*) anywhere.",
     "Pad with env(safe-area-inset-*).", ["layout"]),
    ("WB013", "medium", "Content hidden until :hover, with no focus equivalent.",
     "Reveal on focus too (:focus-within / :focus-visible) and keep it reachable by touch (iPad and touch Macs).",
     ["pointing-devices"]),
    ("WB014", "high", "Text/background contrast below the HIG minimum.",
     "Raise contrast; check with scripts/contrast.py.", ["accessibility", "color"]),
    ("WB015", "low",
     "Rounded-rectangle border-radius with no corner-shape in the file; corners render as circular arcs, not Apple's continuous curve.",
     "Add progressive enhancement: inside @supports (corner-shape: superellipse(2)) set corner-shape: superellipse(1.38) "
     "and scale the radius by about 1.24 (see apple-tokens.css .squircle). Leave capsules (999px / 50%) round.",
     ["materials"]),
]
RULES = {r[0]: {"id": r[0], "severity": r[1], "message": r[2], "fix": r[3], "hig": r[4]} for r in _RULES}


# ---------------------------------------------------------------- text helpers

def _blank(m):
    return re.sub(r"[^\n]", " ", m.group(0))


def mask_comments(text, ext):
    """Blank out comments, keeping offsets and newlines."""
    text = re.sub(r"/\*.*?\*/", _blank, text, flags=re.S)
    if ext in MARKUP_EXT:
        text = re.sub(r"<!--.*?-->", _blank, text, flags=re.S)
    if ext in SWIFT_EXT:
        text = re.sub(r"(?<!:)//[^\n]*", _blank, text)
    elif ext in (".scss", ".sass", ".less") or ext in SCRIPT_EXT or ext in (".vue", ".svelte"):
        text = re.sub(r"(?<![^\s;{}(),])//[^\n]*", _blank, text)
    return text


def css_view(text):
    """Same-length view of a markup file where only <style> contents survive."""
    view = [c if c == "\n" else " " for c in text]
    for m in re.finditer(r"<style\b[^>]*>(.*?)</style>", text, flags=re.S | re.I):
        for i in range(m.start(1), m.end(1)):
            view[i] = text[i]
    return "".join(view)


def parse_blocks(text):
    """Find every { ... } block. Returns dicts with raw/full selector, own text (nested blocks blanked)."""
    blocks, stack = [], []
    n = len(text)

    def close(b, end):
        b["close"] = end
        own = list(text[b["open"] + 1:end])
        for ch in b["children"]:
            for k in range(ch["sel_start"] - (b["open"] + 1), min(ch["close"] + 1, end) - (b["open"] + 1)):
                if 0 <= k < len(own) and own[k] != "\n":
                    own[k] = " "
        b["own"] = "".join(own)
        b["own_off"] = b["open"] + 1
        b["start"], b["end"] = b["sel_start"], end + 1
        blocks.append(b)

    for i, ch in enumerate(text):
        if ch == "{":
            j = i - 1
            while j >= 0 and text[j] not in ";{}":
                j -= 1
            b = {"open": i, "sel_start": j + 1, "raw": " ".join(text[j + 1:i].split()), "children": [],
                 "parent": stack[-1] if stack else None}
            stack.append(b)
        elif ch == "}" and stack:
            b = stack.pop()
            close(b, i)
            if b["parent"] is not None:
                b["parent"]["children"].append(b)
    while stack:
        b = stack.pop()
        close(b, n)
        if b["parent"] is not None:
            b["parent"]["children"].append(b)

    def full(b):
        if "full" in b:
            return b["full"]
        p = b["parent"]
        pf = full(p) if p is not None else ""
        raw = b["raw"]
        if raw.startswith("@"):
            b["full"] = pf
        else:
            items = [s.strip() for s in raw.split(",") if s.strip()]
            pitems = [s.strip() for s in pf.split(",") if s.strip()] or [""]
            out = []
            for it in items:
                for p_ in pitems:
                    if "&" in it:
                        out.append(it.replace("&", p_))
                    else:
                        out.append((p_ + " " + it).strip())
            b["full"] = ", ".join(out)
        return b["full"]

    for b in blocks:
        full(b)
    return blocks


def inline_style_blocks(text):
    out = []
    for m in re.finditer(r"""\bstyle\s*=\s*(?:"([^"]*)"|'([^']*)')""", text, flags=re.I):
        g = 1 if m.group(1) is not None else 2
        out.append({"raw": "", "full": "", "own": m.group(g), "own_off": m.start(g), "start": m.start(g),
                    "end": m.end(g), "inline": True})
    return out


class Ctx(object):
    def __init__(self, path, text, ext):
        self.path, self.ext = path, ext
        self.raw = text
        self.text = mask_comments(text, ext)
        self.lines = self.text.split("\n")
        self._nl = [m.start() for m in re.finditer("\n", self.text)]
        self.findings, self._seen = [], set()

    def line_of(self, off):
        return bisect.bisect_left(self._nl, off) + 1

    def add(self, rule, line, detail=None):
        if (rule, line) in self._seen:
            return
        self._seen.add((rule, line))
        r = RULES[rule]
        msg = r["message"] + (" (%s)" % detail if detail else "")
        self.findings.append({"file": self.path, "line": line, "rule": rule, "severity": r["severity"],
                              "message": msg, "fix": r["fix"], "hig": list(r["hig"])})

    def add_at(self, rule, off, detail=None):
        self.add(rule, self.line_of(off), detail)


# ---------------------------------------------------------------- Swift

BTN = re.compile(r"\bButton\s*[({]")
TAP = re.compile(r"\.onTapGesture\b")
RE_CORNER_MOD = re.compile(r"\.cornerRadius\s*\(")
RE_CIRCULAR = re.compile(r"\bstyle:\s*\.circular\b|\bRoundedCornerStyle\.circular\b|\bcornerCurve\s*=\s*\.circular\b")
# assignment (not ==) of anything but a literal zero
RE_LAYER_RADIUS = re.compile(r"\.cornerRadius\s*=(?!=)(?!\s*(?:0(?:\.0+)?(?![\d.])|\.zero\b))")


def scan_swift(c):
    lines = c.lines
    text = c.text
    has_metrics = "UIFontMetrics" in text
    has_curve = "cornerCurve" in text
    has_reduce = re.search(r"ReduceMotion", text, re.I) is not None
    in_preview = False
    glass = []

    def btn_before(i, span=4):
        return any(BTN.search(lines[j]) or TAP.search(lines[j]) for j in range(max(0, i - span), i + 1))

    for i, ln in enumerate(lines):
        n = i + 1
        if re.search(r"#Preview|PreviewProvider", ln):
            in_preview = True
        if re.search(r"\bColor\(\s*(?:\.\w+\s*,\s*)?(?:red|hex)\s*:|\b(?:UI|NS)Color\(\s*red:|#colorLiteral", ln):
            c.add("SW001", n)
        if re.search(r"\.system\(\s*size:\s*\d", ln) and "relativeTo:" not in ln:
            c.add("SW002", n)
        if not has_metrics and re.search(r"UIFont\.systemFont\(ofSize:|\bUIFont\(name:", ln):
            c.add("SW002", n)
        if ".foregroundColor(" in ln:
            c.add("SW003", n)
        m = re.search(r"\.frame\(\s*width:\s*(\d+(?:\.\d+)?)\s*,\s*height:\s*(\d+(?:\.\d+)?)", ln)
        if m and (float(m.group(1)) < 44 or float(m.group(2)) < 44) and btn_before(i):
            ahead = "\n".join(lines[i:i + 4])
            ok = re.search(r"\.contentShape\(|\.padding\(", ahead) or re.search(
                r"\.frame\([^)]*\b(?:width|height|minWidth|minHeight):\s*(?:4[4-9]|[5-9]\d|\d{3,})\b", "\n".join(lines[i + 1:i + 4]))
            if not ok:
                c.add("SW004", n, "frame %sx%s" % (m.group(1), m.group(2)))
        if BTN.search(ln):
            win = [ln]
            for j in range(i + 1, min(len(lines), i + 7)):
                if BTN.search(lines[j]):
                    break
                win.append(lines[j])
            first4 = "\n".join(win[:5])
            wtext = "\n".join(win)
            if "Image(systemName:" in first4 and not re.search(r"\bText\(|\bLabel\(|\.accessibilityLabel|\.accessibility\(label:", wtext):
                c.add("SW005", n)
        if re.search(r"\.ignoresSafeArea\(|\.edgesIgnoringSafeArea\(", ln):
            c.add("SW006", n)
        if "UIScreen.main" in ln:
            c.add("SW007", n)
        if re.search(r"userInterfaceIdiom\s*[!=]=|\bswitch\b.*userInterfaceIdiom", ln):
            c.add("SW008", n)
        m = re.search(r"\.toolbarBackground\(\s*([^,)]*)", ln)
        if m and m.group(1).strip() not in (".hidden", ".automatic", ".visible"):
            c.add("SW010", n)
        if re.search(r"[aA]ppearance\w*(?:\(\))?\.background(?:Color|Image|Effect)\s*=", ln):
            c.add("SW010", n)
        if not has_reduce:
            if ".repeatForever" in ln:
                c.add("SW011", n)
            else:
                d = re.search(r"duration:\s*(\d+(?:\.\d+)?)", ln)
                if d and float(d.group(1)) >= 1.0 and re.search(r"[Aa]nimation|\.ease|\.linear|\.timingCurve", ln):
                    c.add("SW011", n, "%ss animation" % d.group(1))
        if TAP.search(ln) and _tap_on_plain_view(lines, i):
            c.add("SW012", n)
        if re.search(r"(?<![0-9A-Fa-f])(?:007AFF|FF3B30|FF9500)(?![0-9A-Fa-f])", ln, re.I):
            c.add("SW013", n)
        if not in_preview:
            if re.search(r"\.preferredColorScheme\(\s*\.(?:light|dark)\b", ln):
                c.add("SW014", n)
            if re.search(r"overrideUserInterfaceStyle\s*=\s*\.(?:light|dark)\b", ln):
                c.add("SW014", n)
        if re.search(r"\bNavigationView\b", ln):
            c.add("SW015", n)
        if "line.3.horizontal" in ln and btn_before(i):
            c.add("SW016", n)
        if RE_CORNER_MOD.search(ln):
            c.add("SW017", n)
        if RE_CIRCULAR.search(ln):
            c.add("SW018", n)
        if not has_curve and RE_LAYER_RADIUS.search(ln):
            c.add("SW019", n)

    # SW009: .glassEffect inside ForEach/List blocks, or more than 4 in one file
    depth, stack, pending = 0, [], None
    for i, ln in enumerate(lines):
        cols = {m.start() for m in re.finditer(r"\.glassEffect\(", ln)}
        if cols:
            glass.append(i + 1)
        for m in re.finditer(r"\b(?:ForEach|List)\s*[({]", ln):
            pending = (i, m.start())
        for col, ch in enumerate(ln):
            if col in cols and stack:
                c.add("SW009", i + 1, "inside ForEach/List")
            if ch == "{":
                if pending and (i > pending[0] or col >= pending[1]) and i - pending[0] <= 3:
                    stack.append(depth)
                    pending = None
                depth += 1
            elif ch == "}":
                depth -= 1
                if stack and stack[-1] == depth:
                    stack.pop()
    if len(glass) > 4:
        c.add("SW009", glass[4], "%d .glassEffect uses in this file" % len(glass))


def _tap_on_plain_view(lines, i):
    """Walk back through the modifier chain of .onTapGesture to its head view."""
    ln = lines[i].strip()
    if re.match(r"(?:Text|Image|HStack)\b", ln):
        return True  # head and modifier on one line
    if re.search(r"\b(?:Text|Image|HStack)\b[^\n]*\.onTapGesture", lines[i]) and not ln.startswith("."):
        return True
    j = i
    for _ in range(40):
        j -= 1
        if j < 0:
            return False
        prev = lines[j].strip()
        if not prev:
            return False
        if prev.startswith("}"):
            depth = 0
            k = j
            while k >= 0:
                depth += lines[k].count("}") - lines[k].count("{")
                if depth <= 0:
                    break
                k -= 1
            if k < 0:
                return False
            j = k
            prev = lines[j].strip()
        if prev.startswith("."):
            continue
        return re.match(r"(?:Text|Image|HStack)\b", prev) is not None
    return False


# ---------------------------------------------------------------- Web

RE_FS_CSS = re.compile(r"(?<![\w$@-])font-size\s*:\s*(\d*\.?\d+)\s*(px|rem|em|pt)\b", re.I)
RE_FS_JS = re.compile(r"""\bfontSize\s*:\s*['"]?(\d*\.?\d+)\s*(px|rem|em)?['"]?(?![\w.%])(?!\s*[*+/\-])""")
RE_FS_SHORT = re.compile(
    r"(?<![\w$@-])font\s*:\s*(?:(?:italic|oblique|normal|bold|bolder|lighter|small-caps|[1-9]00)\s+)*(\d*\.?\d+)(px|rem|em)\b", re.I)
RE_FS_TW = re.compile(r"\btext-\[(\d*\.?\d+)(px|rem)\]")
RE_OUTLINE = re.compile(r"""(?<![\w-])outline\s*:\s*['"]?(?:none|0(?:px)?)(?![\w.%-])""", re.I)
RE_BACKDROP = re.compile(r"(?<![\w-])backdrop-filter\s*:|\bbackdropFilter\s*:")
RE_ANIM = re.compile(r"(?<![\w-])(?:animation|transition)(?:-duration)?\s*:\s*([^;}\n]+)")
RE_TIME = re.compile(r"(?<![\w.-])(\d*\.?\d+)(ms|s)\b")
RE_PRE2025 = re.compile(r"#(?:007AFF|FF3B30|FF9500|5856D6|AF52DE)(?![0-9a-fA-F])", re.I)
COLOR_TOKEN = r"(#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\))"
RE_COLOR = re.compile(r"(?<![\w$@-])color\s*:\s*" + COLOR_TOKEN)
RE_BG = re.compile(r"(?<![\w$@-])background(?:-color)?\s*:\s*" + COLOR_TOKEN)
RE_BTN_SEL = re.compile(
    r"(?<![\w-])button(?![\w-])|\.btn|\[role=[\"']?button[\"']?\]|^a\.[\w-]|\.icon-button")
RE_DIM = re.compile(r"(?<![\w-])(height|min-height|width)\s*:\s*(\d*\.?\d+)(px|rem|em)\b")
# a single px length only: the lookahead rejects multi-value shorthands
RE_RADIUS_CSS = re.compile(
    r"""(?<![\w$@-])border-radius\s*:\s*(\d*\.?\d+)px(?=[ \t]*(?:!important[ \t]*)?(?:[;}"'\r\n]|$))""", re.I)
RE_RADIUS_JS = re.compile(
    r"""(?<![\w$-])borderRadius\s*:\s*(?:(\d+(?:\.\d+)?)|['"`](\d+(?:\.\d+)?)px['"`])(?=[ \t]*(?:[,}\r\n]|$))""")


def px_of(val, unit):
    v = float(val)
    unit = (unit or "px").lower()
    if unit in ("rem", "em"):
        return v * 16
    if unit == "pt":
        return v * 4.0 / 3.0
    return v


def innermost(blocks, pos):
    best = None
    for b in blocks:
        if b["start"] <= pos < b["end"] and (best is None or b["end"] - b["start"] < best["end"] - best["start"]):
            best = b
    return best


def scan_web(c, shared, info):
    text, ext = c.text, c.ext
    is_css = ext in CSS_EXT
    is_markup = ext in MARKUP_EXT
    is_script = ext in SCRIPT_EXT

    # blocks
    if is_markup:
        blocks = parse_blocks(css_view(text)) + inline_style_blocks(text)
    else:
        blocks = parse_blocks(text)
    sel_blocks = [b for b in blocks if (is_css or is_markup) and not b.get("inline")]

    # WB001 font-size < 11px
    for rx in (RE_FS_CSS, RE_FS_JS, RE_FS_SHORT, RE_FS_TW):
        for m in rx.finditer(text):
            unit = m.group(2) if m.lastindex and m.lastindex >= 2 else "px"
            px = px_of(m.group(1), unit)
            if 0 < px < 11:
                c.add_at("WB001", m.start(), "%s = %.3gpx" % (m.group(0).strip(), px))

    # WB002 viewport zoom lock
    for m in re.finditer(r"<meta\b[^>]*>", text, flags=re.S | re.I):
        tag = m.group(0)
        if re.search(r"""name\s*=\s*["']?viewport""", tag, re.I):
            for k in re.finditer(r"user-scalable\s*=\s*(?:no|0)\b|maximum-scale\s*=\s*1(?:\.0+)?(?![\d.])", tag, re.I):
                c.add_at("WB002", m.start() + k.start())
    for m in re.finditer(r"\buserScalable\s*:\s*false\b|\bmaximumScale\s*:\s*1(?![\d.])", text):
        c.add_at("WB002", m.start())

    # WB003 outline removed
    if not re.search(r"focus-visible", text):
        for m in RE_OUTLINE.finditer(text):
            b = innermost(blocks, m.start())
            if b is not None and (re.search(r"box-shadow|boxShadow|border-color|borderColor", b["own"])
                                  or re.search(r"tabindex|focus-inner", b.get("full", ""), re.I)):
                continue
            c.add_at("WB003", m.start())

    # WB004 / WB005 backdrop-filter
    first_backdrop = None
    for m in RE_BACKDROP.finditer(text):
        if re.search(r"\(\s*$", text[max(0, m.start() - 12):m.start()]):
            continue  # inside an @supports (...) condition, not a declaration
        if first_backdrop is None:
            first_backdrop = m.start()
        b = innermost(blocks, m.start())
        scope = b["own"] if b is not None else text[max(0, m.start() - 200):m.start() + 200]
        if not re.search(r"-webkit-backdrop-filter|WebkitBackdropFilter", scope):
            c.add_at("WB004", m.start())
    for m in re.finditer(r"-webkit-backdrop-filter|WebkitBackdropFilter", text):
        if first_backdrop is None:
            first_backdrop = m.start()
    if first_backdrop is not None and not re.search(
            r"prefers-reduced-transparency|@supports\s+(?:not\s*)?\(\s*(?:-webkit-)?backdrop-filter", text):
        c.add_at("WB005", first_backdrop)

    # WB006 motion without prefers-reduced-motion
    if not re.search(r"prefers-reduced-motion|useReducedMotion|motion-reduce|reducedMotion", text):
        hits = [m.start() for m in re.finditer(r"@keyframes\s+[\w-]+", text)]
        for m in RE_ANIM.finditer(text):
            val = m.group(1)
            if re.match(r"\s*['\"]?\s*none\b", val, re.I):
                continue
            if any(float(t.group(1)) > 0 for t in RE_TIME.finditer(val)):
                hits.append(m.start())
        if hits:
            c.add_at("WB006", min(hits))

    # WB008 pre-2025 hexes
    for m in RE_PRE2025.finditer(text):
        c.add_at("WB008", m.start(), m.group(0))

    # WB011 Apple logo
    for m in re.finditer(r"|&#x[fF]8[fF][fF];|&#63743;|\\f8ff\b|apple[-_ ]?logo", text, re.I):
        c.add_at("WB011", m.start())

    # WB012 viewport-fit=cover (needs the whole set)
    for m in re.finditer(r"""viewport-fit\s*=\s*cover|\bviewportFit\s*:\s*['"]cover""", text):
        if not shared["safe_area"]:
            c.add_at("WB012", m.start())

    # WB007 once per file set, on the first stylesheet
    if shared["wb007_file"] == c.path and not shared["color_scheme"]:
        c.add("WB007", 1)

    # WB015 circular-arc corners (first 3 per file)
    # React Native's borderCurve: 'continuous' (iOS) also counts as handling the curve
    if not re.search(r"corner-shape|cornerShape|borderCurve", text):
        hits = []
        for rx in (RE_RADIUS_CSS, RE_RADIUS_JS):
            for m in rx.finditer(text):
                if 12 <= float(next(g for g in m.groups() if g)) <= 200:
                    hits.append(m.start())
        for line in sorted({c.line_of(off) for off in hits})[:3]:
            c.add("WB015", line)

    if is_script:
        return

    # block-based rules
    # WB009 small button/link targets
    for b in sel_blocks:
        if b["raw"].startswith("@") or not b["full"]:
            continue
        hit = False
        for item in b["full"].split(","):
            last = re.split(r"[\s>+~]+", item.strip())[-1] if item.strip() else ""
            if "::" in last:
                continue
            if RE_BTN_SEL.search(last):
                hit = True
        if not hit:
            continue
        heights, widths = [], []
        for m in RE_DIM.finditer(b["own"]):
            px = px_of(m.group(2), m.group(3))
            if px <= 0:
                continue
            (widths if m.group(1) == "width" else heights).append((px, b["own_off"] + m.start()))
        for group in (heights, widths):
            if group and max(g[0] for g in group) < 44:
                c.add_at("WB009", group[0][1], "%gpx" % group[0][0])

    # WB010 @font-face loading Apple fonts
    for b in sel_blocks:
        if not b["raw"].lower().startswith("@font-face"):
            continue
        for m in re.finditer(r"src\s*:([^;]*)", b["own"], re.I | re.S):
            for u in re.finditer(r"url\(([^)]*)\)", m.group(1), re.I):
                if re.search(r"SF[-_ ]?Pro|SF[-_ ]?Compact|New[-_ ]?York", u.group(1), re.I):
                    c.add_at("WB010", b["own_off"] + m.start(1) + u.start())

    # WB013 hover-only reveal
    if not re.search(r":focus-within|:focus-visible", text):
        def norm(s):
            return " ".join(s.replace(":hover", "").split())
        bases = set()
        for b in sel_blocks:
            if ":hover" in b["full"] and re.search(r"opacity\s*:\s*1\b|visibility\s*:\s*visible", b["own"]):
                for it in b["full"].split(","):
                    if ":hover" in it:
                        bases.add(norm(it))
        if bases:
            for b in sel_blocks:
                if ":hover" in b["full"]:
                    continue
                m = re.search(r"(?<![\w-])opacity\s*:\s*0(?![\d.])|visibility\s*:\s*hidden", b["own"])
                if m and any(norm(it) in bases for it in b["full"].split(",")):
                    c.add_at("WB013", b["own_off"] + m.start())

    # WB014 contrast
    if _contrast is not None:
        for b in blocks:
            if b.get("raw", "").startswith("@") and not b.get("inline"):
                continue
            own = b["own"]
            fgs, bgs = list(RE_COLOR.finditer(own)), list(RE_BG.finditer(own))
            if not fgs or not bgs:
                continue
            fg, bg = fgs[-1], bgs[-1]
            try:
                r = _contrast.ratio(_contrast.parse(fg.group(1)), _contrast.parse(bg.group(1)))
            except Exception:
                continue
            large = False
            fm = RE_FS_CSS.search(own)
            if fm and px_of(fm.group(1), fm.group(2)) >= 18:
                large = True
            wm = re.search(r"font-weight\s*:\s*(\d+|bold|bolder)\b", own, re.I)
            if wm:
                w = wm.group(1).lower()
                if w in ("bold", "bolder") or (w.isdigit() and int(w) >= 600):
                    large = True
            need = 3.0 if large else 4.5
            if r < need:
                c.add_at("WB014", b["own_off"] + fg.start(),
                         "%s on %s is %.2f:1, needs %.1f:1" % (fg.group(1), bg.group(1), r, need))


# ---------------------------------------------------------------- walking and running

def collect(paths, notes):
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
                for nm in sorted(names):
                    files.append(os.path.join(root, nm))
        elif os.path.isfile(p):
            files.append(p)
        else:
            notes.append("path not found: %s" % p)
    out, seen = [], set()
    for f in files:
        ext = os.path.splitext(f)[1].lower()
        if ext not in SWIFT_EXT | CSS_EXT | MARKUP_EXT | SCRIPT_EXT:
            continue
        if ".min." in os.path.basename(f).lower():
            continue
        key = os.path.abspath(f)
        if key in seen:
            continue
        seen.add(key)
        try:
            if os.path.getsize(f) > MAX_BYTES:
                continue
        except OSError as e:
            notes.append("could not read %s: %s" % (f, e))
            continue
        out.append((f, ext))
    out.sort(key=lambda t: t[0])
    return out


def read_ctx(f, ext, notes):
    try:
        with open(f, "rb") as fh:
            data = fh.read()
    except Exception as e:
        notes.append("could not read %s: %s" % (f, e))
        return None
    if b"\x00" in data[:4096]:
        notes.append("skipped binary-looking file %s" % f)
        return None
    try:
        return Ctx(f, data.decode("utf-8", errors="replace"), ext)
    except Exception as e:  # pragma: no cover
        notes.append("could not parse %s: %s" % (f, e))
        return None


def run(paths, notes):
    ctxs = []
    for f, ext in collect(paths, notes):
        c = read_ctx(f, ext, notes)
        if c is not None:
            ctxs.append(c)
    web = [c for c in ctxs if c.ext not in SWIFT_EXT]
    shared = {
        "color_scheme": any(re.search(r"prefers-color-scheme|color-scheme|colorScheme|(?<![\w-])dark:", c.text) for c in web),
        "safe_area": any("safe-area-inset" in c.text for c in web),
        "wb007_file": None,
    }
    for c in web:
        if c.ext in CSS_EXT:
            shared["wb007_file"] = c.path
            break
    if shared["wb007_file"] is None:
        for c in web:
            if c.ext in MARKUP_EXT and re.search(r"<style\b|\bstyle\s*=|stylesheet", c.text, re.I):
                shared["wb007_file"] = c.path
                break
    for c in ctxs:
        try:
            if c.ext in SWIFT_EXT:
                scan_swift(c)
            else:
                scan_web(c, shared, None)
        except Exception as e:
            notes.append("error while scanning %s: %s: %s" % (c.path, type(e).__name__, e))
    out = []
    for c in ctxs:
        out.extend(c.findings)
    out.sort(key=lambda x: (x["file"], x["line"], x["rule"]))
    return out


def format_text(findings, notes):
    lines = []
    prev = None
    for f in findings:
        if prev is not None and f["file"] != prev:
            lines.append("")
        prev = f["file"]
        lines.append("%s:%d  [%s] %s  %s" % (f["file"], f["line"], f["severity"].upper(), f["rule"], f["message"]))
        lines.append("    fix: %s" % f["fix"])
        lines.append("    hig: %s" % ", ".join(f["hig"]))
    if lines:
        lines.append("")
    sev = {"high": 0, "medium": 0, "low": 0}
    per_rule = {}
    for f in findings:
        sev[f["severity"]] += 1
        per_rule[f["rule"]] = per_rule.get(f["rule"], 0) + 1
    lines.append("%d finding(s): %d high, %d medium, %d low" % (len(findings), sev["high"], sev["medium"], sev["low"]))
    if per_rule:
        lines.append("By rule: " + ", ".join("%s %d" % (k, per_rule[k]) for k in sorted(per_rule)))
    for n in notes:
        lines.append("note: " + n)
    lines.append("Heuristic findings — open each location and confirm before reporting it.")
    return "\n".join(lines)


def list_rules():
    rows = ["%-6s %-6s %-30s %s" % (r["id"], r["severity"], ", ".join(r["hig"]), r["message"]) for r in RULES.values()]
    return "ID     SEV    HIG                            MESSAGE\n" + "\n".join(rows)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if "--list-rules" in argv:
        print(list_rules())
        return 0
    as_json = strict = False
    min_sev, only, paths = "low", None, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--json":
            as_json = True
        elif a == "--strict":
            strict = True
        elif a in ("--min-severity", "--rules") or a.startswith(("--min-severity=", "--rules=")):
            if "=" in a:
                a, val = a.split("=", 1)
            else:
                i += 1
                if i >= len(argv):
                    sys.stderr.write("audit.py: %s needs a value\n" % a)
                    return 2
                val = argv[i]
            if a == "--min-severity":
                if val not in SEV_ORDER:
                    sys.stderr.write("audit.py: --min-severity must be low, medium or high\n")
                    return 2
                min_sev = val
            else:
                only = {r.strip().upper() for r in val.split(",") if r.strip()}
                bad = sorted(only - set(RULES))
                if bad:
                    sys.stderr.write("audit.py: unknown rule(s): %s (see --list-rules)\n" % ", ".join(bad))
                    return 2
        elif a.startswith("--"):
            sys.stderr.write("audit.py: unknown option %s\n" % a)
            return 2
        else:
            paths.append(a)
        i += 1
    if not paths:
        print(__doc__)
        return 2
    notes = []
    findings = run(paths, notes)
    findings = [f for f in findings if SEV_ORDER[f["severity"]] >= SEV_ORDER[min_sev]
                and (only is None or f["rule"] in only)]
    if as_json:
        print(json.dumps(findings, indent=2))
        for n in notes:
            sys.stderr.write("note: %s\n" % n)
    else:
        print(format_text(findings, notes))
    if strict and any(f["severity"] == "high" for f in findings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
