#!/usr/bin/env python3
"""Check SwiftUI / UIKit / AppKit API names against Apple's own documentation index.

Apple's documentation site is JavaScript, but each framework's symbol index and every symbol page are served as
JSON. This script reads them so you can confirm an API exists, see its exact spelling and signature, and check
which OS versions it needs — before writing it into code or a design spec.

Usage:
  apple_api.py check <name> [<name> ...] [--fw swiftui,uikit,appkit]
        exact-name lookup; prints each match's signature, kind and doc path, or close matches if none
  apple_api.py search <text> [--fw ...] [--limit N]
        substring search over symbol titles (e.g. "glass", "minimiz", "scrollEdge")
  apple_api.py info <doc-path-or-url>
        one symbol: summary, declaration, platforms it's available on (and deprecation)
        e.g. apple_api.py info /documentation/swiftui/view/glasseffect(_:in:)

Default frameworks: swiftui, uikit, appkit (any framework slug works, e.g. widgetkit, activitykit).
Indexes are cached in ~/.cache/apple-docs for 7 days (--refresh to re-download). Standard library only.

Examples:
  apple_api.py check toolbarMinimizationBehavior glassEffect GlassEffectContainer
  apple_api.py search prominent --fw swiftui
  apple_api.py info https://developer.apple.com/documentation/uikit/uiglasseffect
"""

import difflib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

BASE = "https://developer.apple.com/tutorials/data"
WEB = "https://developer.apple.com"
CACHE = os.path.join(os.path.expanduser("~"), ".cache", "apple-docs")
MAX_AGE = 7 * 24 * 3600
UA = "Mozilla/5.0 (Macintosh) apple-api-check/1.0"
DEFAULT_FW = ["swiftui", "uikit", "appkit"]


def fetch(url, cache_name, refresh=False):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, cache_name)
    if not refresh and os.path.exists(path) and time.time() - os.path.getmtime(path) < MAX_AGE:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    err = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.loads(r.read().decode("utf-8"))
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f)
            return data
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            err = e
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            err = e
        time.sleep(1.5 * (attempt + 1))
    if os.path.exists(path):
        sys.stderr.write("warning: fetch failed (%s); using cached copy\n" % err)
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    raise SystemExit("could not fetch %s: %s" % (url, err))


def symbol_name(title):
    """'func toolbarMinimizationBehavior(...) -> some View' -> 'toolbarMinimizationBehavior'."""
    t = title.strip()
    t = re.sub(r"^(@\w+\s+)*", "", t)
    m = re.match(r"(?:(?:static|class|final|override|nonisolated|mutating|optional)\s+)*"
                 r"(?:func|var|let|case|subscript|init|typealias|associatedtype|macro|operator)\b\s*([A-Za-z_][\w]*)?", t)
    if m:
        kw = t.split()[0] if not t.startswith(("static", "class", "final")) else None
        if m.group(1):
            return m.group(1)
        if "init" in t.split("(")[0]:
            return "init"
    m = re.match(r"([A-Za-z_][\w.]*)", t)
    return m.group(1) if m else t


def load_index(fw, refresh=False):
    data = fetch("%s/index/%s" % (BASE, fw), "index-%s.json" % fw, refresh)
    if data is None:
        raise SystemExit("no documentation index for framework '%s'" % fw)
    out = []

    def walk(nodes):
        for n in nodes:
            p = n.get("path")
            if p and n.get("type") not in ("groupMarker",):
                out.append({"title": n.get("title", ""), "path": p, "type": n.get("type", ""),
                            "name": symbol_name(n.get("title", "")),
                            "deprecated": bool(n.get("deprecated"))})
            if n.get("children"):
                walk(n["children"])

    walk(data.get("interfaceLanguages", {}).get("swift", []))
    seen, uniq = set(), []
    for e in out:
        if e["path"] not in seen:
            seen.add(e["path"])
            uniq.append(e)
    return uniq


def parse_args(argv):
    fws, refresh, limit, rest = list(DEFAULT_FW), False, 25, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--fw":
            fws = [x.strip().lower() for x in argv[i + 1].split(",") if x.strip()]
            i += 2
            continue
        if a == "--refresh":
            refresh = True
        elif a == "--limit":
            limit = int(argv[i + 1]); i += 2; continue
        else:
            rest.append(a)
        i += 1
    return fws, refresh, limit, rest


def owner(path):
    parts = path.strip("/").split("/")
    return "/".join(parts[1:-1]) if len(parts) > 2 else parts[1] if len(parts) > 1 else ""


def show(e, fw):
    dep = "  [DEPRECATED]" if e["deprecated"] else ""
    print("  %-8s %-10s %s%s\n           %s%s" % (fw, e["type"], e["title"][:150], dep, WEB, e["path"]))


def cmd_check(argv):
    fws, refresh, _, names = parse_args(argv)
    if not names:
        raise SystemExit("usage: apple_api.py check <name> ...")
    idx = {fw: load_index(fw, refresh) for fw in fws}
    missing = 0
    for raw in names:
        name = raw.strip().lstrip(".").split("(")[0]
        leaf = name.split(".")[-1]
        hits = [(fw, e) for fw in fws for e in idx[fw] if e["name"] == leaf]
        if "." in name:  # Type.member — prefer matches under that type
            typ = name.split(".")[-2].lower()
            scoped = [(fw, e) for fw, e in hits if ("/" + typ + "/") in e["path"].lower()]
            hits = scoped or hits
        if hits:
            print("FOUND  %s  (%d match%s)" % (raw, len(hits), "" if len(hits) == 1 else "es"))
            for fw, e in hits[:6]:
                show(e, fw)
            if len(hits) > 6:
                print("  … %d more" % (len(hits) - 6))
        else:
            missing += 1
            pool = sorted({e["name"] for fw in fws for e in idx[fw]})
            close = difflib.get_close_matches(leaf, pool, n=5, cutoff=0.75)
            ci = [n for n in pool if n.lower() == leaf.lower() and n != leaf]
            print("MISSING  %s%s" % (raw, ("  — did you mean: " + ", ".join(ci + close)) if (ci or close) else ""))
    if missing:
        print("\n%d name(s) not found in %s. Don't use them until confirmed." % (missing, ", ".join(fws)))


def cmd_search(argv):
    fws, refresh, limit, words = parse_args(argv)
    if not words:
        raise SystemExit("usage: apple_api.py search <text>")
    q = " ".join(words).lower()
    n = 0
    for fw in fws:
        for e in load_index(fw, refresh):
            if q in e["title"].lower():
                show(e, fw)
                n += 1
                if n >= limit:
                    print("… (limit %d; use --limit)" % limit)
                    return
    if not n:
        print("no titles contain '%s' in %s" % (q, ", ".join(fws)))


def render_inline(nodes, refs):
    out = []
    for n in nodes or []:
        t = n.get("type")
        if t == "text":
            out.append(n.get("text", ""))
        elif t == "codeVoice":
            out.append("`%s`" % n.get("code", ""))
        elif t == "reference":
            out.append(refs.get(n.get("identifier", ""), {}).get("title", ""))
        elif "inlineContent" in n:
            out.append(render_inline(n["inlineContent"], refs))
    return "".join(out)


def cmd_info(argv):
    fws, refresh, _, rest = parse_args(argv)
    if not rest:
        raise SystemExit("usage: apple_api.py info <doc-path-or-url>")
    p = rest[0]
    p = re.sub(r"^https?://developer\.apple\.com", "", p)
    if not p.startswith("/documentation/"):
        p = "/documentation/" + p.strip("/")
    p = p.lower().rstrip("/")
    data = fetch(BASE + p + ".json", "page-" + re.sub(r"[^a-z0-9]+", "_", p) + ".json", refresh)
    if data is None:
        raise SystemExit("no documentation page at %s%s" % (WEB, p))
    refs = data.get("references", {})
    md = data.get("metadata", {})
    print("%s  (%s)" % (md.get("title", p), md.get("symbolKind") or md.get("role", "")))
    print(WEB + p)
    ab = render_inline(data.get("abstract"), refs).strip()
    if ab:
        print("\n" + ab)
    for sec in data.get("primaryContentSections", []):
        if sec.get("kind") == "declarations":
            for d in sec.get("declarations", []):
                print("\n" + "".join(t.get("text", "") for t in d.get("tokens", [])))
    plats = md.get("platforms") or []
    if plats:
        print("\nAvailability:")
        for pl in plats:
            line = "  %-14s %s+" % (pl.get("name", ""), pl.get("introducedAt", "?"))
            if pl.get("beta"):
                line += " (beta)"
            if pl.get("deprecated") or pl.get("deprecatedAt"):
                line += "  deprecated %s" % (pl.get("deprecatedAt") or "")
            print(line)
    dep = data.get("deprecationSummary")
    if dep:
        print("\nDeprecated: " + " ".join(render_inline(b.get("inlineContent"), refs) for b in dep))


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help", "help"):
        print(__doc__)
        return
    cmds = {"check": cmd_check, "search": cmd_search, "info": cmd_info}
    if argv[1] not in cmds:
        raise SystemExit("unknown command '%s' (check, search, info)" % argv[1])
    cmds[argv[1]](argv[2:])


if __name__ == "__main__":
    main(sys.argv)
