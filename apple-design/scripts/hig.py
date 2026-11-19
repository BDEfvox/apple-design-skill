#!/usr/bin/env python3
"""Read Apple's Human Interface Guidelines as Markdown, straight from Apple.

developer.apple.com renders the HIG with JavaScript, but every page is also
served as structured JSON. This script fetches that JSON and turns it into
clean Markdown, so the current, authoritative HIG text is one command away.

Usage:
  hig.py get <slug-or-url> [--images] [--refresh]   one page as Markdown
  hig.py search <words...>                           find pages by title/summary
  hig.py index [--refresh]                           every page: slug, section, title
  hig.py changes [--since YYYY-MM-DD]                change-log entries from every page, newest first
  hig.py dump <dir> [--refresh]                      every page to <dir>/<slug>.md

Examples:
  hig.py get buttons
  hig.py get https://developer.apple.com/design/human-interface-guidelines/tab-bars
  hig.py search "text field"
  hig.py changes --since 2026-06-01

Pages are cached in ~/.cache/apple-hig for 7 days (--refresh skips the cache).
Standard library only; Python 3.8+.
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

BASE_JSON = "https://developer.apple.com/tutorials/data/design/human-interface-guidelines"
BASE_WEB = "https://developer.apple.com/design/human-interface-guidelines"
CACHE_DIR = os.path.join(os.path.expanduser("~"), ".cache", "apple-hig")
CACHE_MAX_AGE = 7 * 24 * 3600
USER_AGENT = "Mozilla/5.0 (Macintosh) hig-reader/1.0"


# --------------------------------------------------------------------------
# Fetching and caching
# --------------------------------------------------------------------------

def slug_from(arg):
    """Accept a slug, a web URL, a doc:// identifier or a JSON URL."""
    s = arg.strip().rstrip("/")
    s = re.sub(r"\.json$", "", s)
    s = re.sub(r"[?#].*$", "", s)
    m = re.search(r"human-interface-guidelines/?(.*)$", s, re.IGNORECASE)
    if m:
        s = m.group(1)
    return s.strip("/").lower()


def fetch_json(slug, refresh=False):
    os.makedirs(CACHE_DIR, exist_ok=True)
    name = slug.replace("/", "__") or "_root"
    path = os.path.join(CACHE_DIR, name + ".json")
    if not refresh and os.path.exists(path) and time.time() - os.path.getmtime(path) < CACHE_MAX_AGE:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    url = BASE_JSON + (("/" + slug) if slug else "") + ".json"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    last_err = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.loads(r.read().decode("utf-8"))
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f)
            return data
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise SystemExit("No HIG page called '%s'. Try: hig.py search <words>" % slug)
            last_err = e
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            last_err = e
        time.sleep(1.5 * (attempt + 1))
    if os.path.exists(path):  # stale cache beats nothing
        sys.stderr.write("warning: fetch failed (%s); using cached copy\n" % last_err)
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    raise SystemExit("Could not fetch %s: %s" % (url, last_err))


# --------------------------------------------------------------------------
# DocC render JSON -> Markdown
# --------------------------------------------------------------------------

class Renderer:
    def __init__(self, refs, images=False):
        self.refs = refs or {}
        self.images = images

    # ---- inline ----
    def inline(self, nodes):
        out = []
        for n in nodes or []:
            t = n.get("type")
            if t == "text":
                out.append(n.get("text", ""))
            elif t == "strong":
                inner = self.inline(n.get("inlineContent")).strip()
                out.append("**%s**" % inner if inner else "")
            elif t == "emphasis":
                inner = self.inline(n.get("inlineContent")).strip()
                out.append("*%s*" % inner if inner else "")
            elif t in ("codeVoice",):
                out.append("`%s`" % n.get("code", ""))
            elif t == "newTerm":
                out.append("**%s**" % self.inline(n.get("inlineContent")))
            elif t in ("inlineHead",):
                out.append("**%s**" % self.inline(n.get("inlineContent")))
            elif t in ("superscript", "subscript", "strikethrough"):
                out.append(self.inline(n.get("inlineContent")))
            elif t == "reference":
                out.append(self.reference(n))
            elif t == "link":
                out.append("[%s](%s)" % (n.get("title") or n.get("destination"), n.get("destination")))
            elif t == "image":
                out.append(self.image(n.get("identifier")))
            elif t == "symbol":
                out.append("")
            else:
                if "inlineContent" in n:
                    out.append(self.inline(n["inlineContent"]))
                elif "text" in n:
                    out.append(n["text"])
        return "".join(out)

    def reference(self, n):
        ident = n.get("identifier", "")
        ref = self.refs.get(ident, {})
        title = n.get("overridingTitle") or ref.get("title") or ""
        if not title and ref.get("titleInlineContent"):
            title = self.inline(ref["titleInlineContent"])
        url = ref.get("url") or ident
        if url.startswith("/"):
            url = "https://developer.apple.com" + url
        if not title:
            title = url
        return "[%s](%s)" % (title, url)

    def image(self, ident):
        ref = self.refs.get(ident or "", {})
        alt = (ref.get("alt") or "").strip()
        if not self.images:
            return ("[Image: %s]" % alt) if alt else ""
        url = ""
        variants = ref.get("variants") or []
        if variants:
            # prefer light-mode, highest scale
            variants = sorted(variants, key=lambda v: ("dark" in (v.get("traits") or []), v.get("url", "")))
            url = variants[0].get("url", "")
        return "![%s](%s)" % (alt or "image", url)

    # ---- blocks ----
    def blocks(self, nodes, depth=0):
        parts = []
        for n in nodes or []:
            md = self.block(n, depth)
            if md is not None and md.strip() != "":
                parts.append(md.rstrip())
        return "\n\n".join(parts)

    def block(self, n, depth=0):
        t = n.get("type")
        if t == "heading":
            lvl = max(2, min(6, int(n.get("level", 2))))
            return "#" * lvl + " " + n.get("text", "")
        if t == "paragraph":
            return self.inline(n.get("inlineContent")).strip()
        if t in ("unorderedList", "orderedList"):
            lines = []
            for i, item in enumerate(n.get("items", []), 1):
                body = self.blocks(item.get("content"), depth + 1)
                marker = ("%d." % i) if t == "orderedList" else "-"
                body_lines = body.split("\n") if body else [""]
                pad = " " * (len(marker) + 1)
                lines.append(marker + " " + body_lines[0])
                lines.extend((pad + l) if l.strip() else "" for l in body_lines[1:])
            return "\n".join(lines)
        if t == "aside":
            name = n.get("name") or (n.get("style") or "Note").capitalize()
            body = self.blocks(n.get("content"), depth)
            return "\n".join("> " + l if l else ">" for l in ("**%s:** %s" % (name, body)).split("\n"))
        if t == "table":
            return self.table(n)
        if t == "tabNavigator":
            out = []
            for tab in n.get("tabs", []):
                body = self.blocks(tab.get("content"), depth)
                out.append("**[%s]**\n\n%s" % (tab.get("title", ""), body))
            return "\n\n".join(out)
        if t == "row":
            cols = [self.blocks(c.get("content"), depth) for c in n.get("columns", [])]
            return "\n\n".join(c for c in cols if c.strip())
        if t == "links":
            items = []
            for ident in n.get("items", []):
                ref = self.refs.get(ident, {})
                url = ref.get("url", ident)
                if url.startswith("/"):
                    url = "https://developer.apple.com" + url
                items.append("- [%s](%s)" % (ref.get("title") or url, url))
            return "\n".join(items)
        if t == "termList":
            out = []
            for item in n.get("items", []):
                term = self.inline(item.get("term", {}).get("inlineContent"))
                defi = self.blocks(item.get("definition", {}).get("content"), depth)
                out.append("- **%s** — %s" % (term, defi))
            return "\n".join(out)
        if t == "small":
            return "<small>%s</small>" % self.inline(n.get("inlineContent"))
        if t == "thematicBreak":
            return "---"
        if t == "codeListing":
            return "```%s\n%s\n```" % (n.get("syntax") or "", "\n".join(n.get("code", [])))
        if t == "video":
            ref = self.refs.get(n.get("identifier", ""), {})
            alt = ref.get("alt", "")
            return ("[Video: %s]" % alt) if alt else ""
        if "content" in n and isinstance(n["content"], list):
            return self.blocks(n["content"], depth)
        if "inlineContent" in n:
            return self.inline(n["inlineContent"])
        return ""

    def table(self, n):
        rows = n.get("rows", [])
        if not rows:
            return ""
        def cell(c):
            txt = self.blocks(c).replace("\n\n", "<br>").replace("\n", " ")
            return txt.replace("|", "\\|").strip()
        grid = [[cell(c) for c in row] for row in rows]
        width = max(len(r) for r in grid)
        grid = [r + [""] * (width - len(r)) for r in grid]
        if n.get("header") == "row":
            head, body = grid[0], grid[1:]
        else:
            head, body = [""] * width, grid
        out = ["| " + " | ".join(head) + " |", "|" + "---|" * width]
        out += ["| " + " | ".join(r) + " |" for r in body]
        return "\n".join(out)


def page_markdown(slug, data, images=False):
    r = Renderer(data.get("references", {}), images=images)
    title = data.get("metadata", {}).get("title", slug)
    md = ["# " + title, "", "Source: %s/%s" % (BASE_WEB, slug), ""]
    abstract = r.inline(data.get("abstract")).strip()
    if abstract:
        md += ["*" + abstract + "*", ""]
    for sec in data.get("primaryContentSections", []):
        md.append(r.blocks(sec.get("content")))
        md.append("")
    # collection pages list their children
    for ts in data.get("topicSections", []) or []:
        if ts.get("title"):
            md.append("## " + ts["title"])
        for ident in ts.get("identifiers", []):
            ref = data.get("references", {}).get(ident, {})
            line = "- [%s](https://developer.apple.com%s)" % (ref.get("title", ident), ref.get("url", ""))
            ab = r.inline(ref.get("abstract")).strip()
            if ab:
                line += " — " + ab
            md.append(line)
        md.append("")
    text = "\n".join(md)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


# --------------------------------------------------------------------------
# Index of all pages (crawls the collection tree)
# --------------------------------------------------------------------------

def build_index(refresh=False):
    os.makedirs(CACHE_DIR, exist_ok=True)
    ipath = os.path.join(CACHE_DIR, "_index.json")
    if not refresh and os.path.exists(ipath) and time.time() - os.path.getmtime(ipath) < CACHE_MAX_AGE:
        with open(ipath, encoding="utf-8") as f:
            return json.load(f)
    pages, seen = [], set()

    def visit(slug, section):
        if slug in seen:
            return
        seen.add(slug)
        data = fetch_json(slug, refresh)
        refs = data.get("references", {})
        title = data.get("metadata", {}).get("title", slug)
        abstract = Renderer(refs).inline(data.get("abstract")).strip()
        role = data.get("metadata", {}).get("role", "")
        if slug:
            pages.append({"slug": slug, "title": title, "section": section,
                          "role": role, "abstract": abstract})
        for ts in data.get("topicSections", []) or []:
            for ident in ts.get("identifiers", []):
                url = refs.get(ident, {}).get("url", "")
                if "/design/human-interface-guidelines/" not in url:
                    continue
                child = slug_from(url)
                child_section = section if slug else refs.get(ident, {}).get("title", child)
                if slug and role == "collectionGroup" and section != title:
                    child_section = section + " › " + title
                visit(child, child_section)

    visit("", "")
    with open(ipath, "w", encoding="utf-8") as f:
        json.dump(pages, f, indent=1)
    return pages


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------

def cmd_get(args):
    images = "--images" in args
    refresh = "--refresh" in args
    rest = [a for a in args if not a.startswith("--")]
    if not rest:
        raise SystemExit("usage: hig.py get <slug-or-url>")
    for a in rest:
        slug = slug_from(a)
        sys.stdout.write(page_markdown(slug, fetch_json(slug, refresh), images))
        sys.stdout.write("\n")


def cmd_index(args):
    for p in build_index("--refresh" in args):
        print("%-42s %-38s %s" % (p["slug"], p["section"][:38], p["title"]))


def cmd_search(args):
    words = [w.lower() for w in args if not w.startswith("--")]
    if not words:
        raise SystemExit("usage: hig.py search <words>")
    scored = []
    for p in build_index():
        hay_t = (p["title"] + " " + p["slug"]).lower()
        hay_a = p["abstract"].lower()
        score = sum(3 if w in hay_t else (1 if w in hay_a else 0) for w in words)
        if all(w in hay_t or w in hay_a for w in words):
            score += 2
        if score:
            scored.append((score, p))
    scored.sort(key=lambda x: -x[0])
    if not scored:
        print("No match. Run `hig.py index` to see every page.")
    for _, p in scored[:15]:
        print("%-36s %s — %s" % (p["slug"], p["title"], p["abstract"][:110]))


MONTHS = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july",
                                       "august", "september", "october", "november", "december"], 1)}


def page_changes(slug, data):
    """Return [(iso_date, slug, text)] from a page's 'Change log' table."""
    md = page_markdown(slug, data)
    m = re.search(r"^## Change log\s*$(.*)", md, re.MULTILINE | re.DOTALL)
    if not m:
        return []
    out = []
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        dm = re.match(r"([A-Za-z]+)\s+(\d{1,2}),\s*(\d{4})", cells[0])
        if dm and dm.group(1).lower() in MONTHS:
            iso = "%s-%02d-%02d" % (dm.group(3), MONTHS[dm.group(1).lower()], int(dm.group(2)))
            out.append((iso, slug, " ".join(cells[1:])))
    return out


def cmd_changes(args):
    since = "0000"
    if "--since" in args:
        i = args.index("--since")
        since = args[i + 1] if i + 1 < len(args) else since
    refresh = "--refresh" in args
    entries = []
    for p in build_index(refresh):
        entries += page_changes(p["slug"], fetch_json(p["slug"], refresh))
    entries = sorted((e for e in entries if e[0] >= since), reverse=True)
    if not entries:
        print("No change-log entries since %s." % since)
    for iso, slug, text in entries:
        print("%s  %-30s %s" % (iso, slug, text))


def cmd_dump(args):
    rest = [a for a in args if not a.startswith("--")]
    if not rest:
        raise SystemExit("usage: hig.py dump <dir>")
    out = rest[0]
    os.makedirs(out, exist_ok=True)
    pages = build_index("--refresh" in args)
    for p in pages:
        md = page_markdown(p["slug"], fetch_json(p["slug"]), "--images" in args)
        with open(os.path.join(out, p["slug"].replace("/", "__") + ".md"), "w", encoding="utf-8") as f:
            f.write(md)
    with open(os.path.join(out, "_index.md"), "w", encoding="utf-8") as f:
        f.write("# HIG index\n\n| slug | section | title | summary |\n|---|---|---|---|\n")
        for p in pages:
            f.write("| %s | %s | %s | %s |\n" % (p["slug"], p["section"], p["title"], p["abstract"].replace("|", "/")))
    print("wrote %d pages to %s" % (len(pages), out))


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help", "help"):
        print(__doc__)
        return
    cmd, args = argv[1], argv[2:]
    cmds = {"get": cmd_get, "index": cmd_index, "search": cmd_search, "changes": cmd_changes, "dump": cmd_dump}
    if cmd not in cmds:
        # bare slug: treat as `get`
        return cmd_get(argv[1:])
    cmds[cmd](args)


if __name__ == "__main__":
    main(sys.argv)
