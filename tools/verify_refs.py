#!/usr/bin/env python3
"""Check that numbers, hex colours and API names in the skill's references exist in the sources.

Sources searched: the HIG corpus (Markdown, including developer-documentation link URLs), the WWDC transcripts,
and the extracted system-colour table. Talk *notes* are not searched (they are derived and could carry errors).

Lines tagged [judgment] are skipped (they are labelled as non-Apple reasoning).

Usage: verify_refs.py [file-or-dir ...]   (default: apple-design/references and apple-design/SKILL.md)
Prints, per file, each token that could not be found, with its line number. Exit 0 always.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPUS = os.path.join(ROOT, "research", "hig-corpus")
TRANS = os.path.join(ROOT, "research", "wwdc-transcripts")
COLORS = os.path.join(ROOT, "research", "data", "system-colors.md")


def load_sources():
    texts = []
    for d in (CORPUS, TRANS):
        for fn in os.listdir(d):
            if fn.endswith((".md", ".txt")):
                texts.append(open(os.path.join(d, fn), encoding="utf-8").read())
    texts.append(open(COLORS, encoding="utf-8").read())
    blob = "\n".join(texts)
    return blob, blob.lower()


UNIT = r"(?:pt|px|points?|ms|milliseconds?|seconds?|s|%|°|degrees|meters?|metres?|m|cm|Hz|ppi|fps|in(?:ch(?:es)?)?)"
NUM_RE = re.compile(r"(?<![\w#.])(\d+(?:\.\d+)?)(?:\s?[x×]\s?(\d+(?:\.\d+)?))?\s?(" + UNIT + r")(?![\w])")
RATIO_RE = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?):1\b")
HEX_RE = re.compile(r"#[0-9A-Fa-f]{6}\b")
# Pre-2025 system colours that references cite on purpose, as values to avoid.
STALE_HEX = {"#007AFF", "#FF3B30", "#FF9500", "#5856D6", "#AF52DE", "#5AC8FA", "#30B0C7", "#00C7BE", "#32ADE6", "#FF2D55", "#34C759", "#FFCC00"}
CODE_RE = re.compile(r"`([^`\n]{2,80})`")


def looks_like_api(tok):
    t = tok.strip()
    if " " in t and not t.startswith("."):
        return False
    if t.startswith(("python3", "scripts/", "references/", "http", "--", "#")) or t.endswith((".md", ".py", ".css", ".html", ".json")):
        return False
    if re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)+", t):  # slugs, CSS properties
        return False
    if re.fullmatch(r"[a-z]+", t):  # plain lowercase words: may be slugs or simple values
        return False
    if re.search(r"[{};<>=]|:\s", t):  # code snippets / CSS declarations
        return False
    # camelCase, PascalCase with a lowercase run, dotted members, or calls
    return bool(re.search(r"[a-z][A-Z]|^\.?[A-Z][a-z]+[A-Z]|^\.[a-z]|\(|^UI[A-Z]|^NS[A-Z]", t))


def api_variants(tok):
    t = tok.strip().lstrip(".")
    base = re.split(r"[(\s]", t)[0]
    parts = [p for p in re.split(r"[.]", base) if p]
    out = {base.lower()}
    if parts:
        out.add(parts[-1].lower())
    return out


def check_file(path, blob, low):
    misses = []
    for no, line in enumerate(open(path, encoding="utf-8"), 1):
        if "[judgment]" in line:
            continue
        for m in NUM_RE.finditer(line):
            a, b, unit = m.group(1), m.group(2), m.group(3)
            if b:
                pats = [r"\b%sx%s\b" % (re.escape(a), re.escape(b)), r"\b%s×%s\b" % (re.escape(a), re.escape(b)),
                        r"\b%s by %s\b" % (re.escape(a), re.escape(b))]
            else:
                if float(a) in (0, 1, 2, 100):
                    continue
                pats = [r"(?<![\d.])%s(?![\d.])" % re.escape(a)]
            if not any(re.search(p, blob) for p in pats):
                misses.append((no, "number", m.group(0)))
        for m in RATIO_RE.finditer(line):
            if m.group(0) not in blob:
                misses.append((no, "ratio", m.group(0)))
        for m in HEX_RE.finditer(line):
            if m.group(0).upper() not in STALE_HEX and m.group(0).upper() not in blob.upper():
                misses.append((no, "hex", m.group(0)))
        for m in CODE_RE.finditer(line):
            tok = m.group(1)
            if looks_like_api(tok) and not any(v in low for v in api_variants(tok)):
                misses.append((no, "api", tok))
    return misses


def main(args):
    targets = args or [os.path.join(ROOT, "apple-design", "references"), os.path.join(ROOT, "apple-design", "SKILL.md")]
    files = []
    for t in targets:
        if os.path.isdir(t):
            for dp, _, fns in os.walk(t):
                files += [os.path.join(dp, f) for f in fns if f.endswith(".md")]
        elif os.path.exists(t):
            files.append(t)
    blob, low = load_sources()
    total = 0
    for f in sorted(files):
        misses = check_file(f, blob, low)
        total += len(misses)
        rel = os.path.relpath(f, ROOT)
        print("== %s — %d unverified" % (rel, len(misses)))
        for no, kind, tok in misses:
            print("  %5d  %-6s %s" % (no, kind, tok))
    print("\nTOTAL unverified tokens: %d (review each: fix, source it, or tag the line [judgment])" % total)


if __name__ == "__main__":
    main(sys.argv[1:])
