# apple-design — a Claude skill for designing UI the Apple way

A [Claude skill](https://docs.claude.com/en/docs/claude-code/skills) for designing, building and reviewing interfaces
that look and feel like Apple made them, grounded in Apple's current
[Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines) (Liquid Glass era, through
the November 2026 HIG: iOS/iPadOS/macOS 26–27, watchOS, tvOS, visionOS, iPhone Duo, touch on Mac) and 65 WWDC design
talks.

It works for native apps (SwiftUI, UIKit, AppKit) and for the web (Apple-style dashboards and pages), and it can
review screenshots, mockups and UI code.

## What's in it

| Path | What |
|---|---|
| `apple-design/SKILL.md` | The router: framing, modes (Design, Build, Review, Adapt, Explain), Apple's core rules, routing table, workflows, done-gate |
| `apple-design/references/` | 29 decision-oriented references (~7.9k lines): Liquid Glass, shape (continuous corners, concentric radii, surfaces), colour, type, layout, motion, icons, accessibility, writing, navigation, components, patterns, system experiences, inputs, each platform, SwiftUI, web, review, anti-patterns, talks. Every rule is tagged `[slug]` (HIG page), `[talk]`, `[apple-docs]` or `[judgment]` |
| `apple-design/scripts/hig.py` | Reads the live HIG: `get`, `search`, `index`, `changes --since`, `dump` |
| `apple-design/scripts/apple_api.py` | Checks API names against Apple's docs: `check <name>`, `search`, `info <path>` (availability) |
| `apple-design/scripts/contrast.py` | Contrast checker with Apple's system colours built in |
| `apple-design/scripts/audit.py` | Static HIG lint for Swift and web code (34 rules) |
| `apple-design/assets/` | `apple-tokens.css` (web design tokens) and `reference.html` (a living reference page) |
| `apple-design/evals/` | 3 test cases (prompts + assertions) |
| `apple-design-workspace/` | First eval run, grading and a static review page |
| `research/repo-comparison.md` | Comparison of 20 public Apple-design skills and what was taken from each |
| `research/` | Per-repo analyses, talk notes, the fact sheet used for scoring, and the briefs each reference was written from |
| `tools/`, `tests/` | Maintenance scripts and tests for `audit.py` |

The scripts need only Python 3 (standard library). They cache Apple's pages in `~/.cache/apple-hig` and
`~/.cache/apple-docs`.

## Install

Claude Code looks for skills in `~/.claude/skills/<name>/SKILL.md`. Clone the repo and link the skill folder in:

```sh
git clone https://github.com/BDEfvox/apple-design-skill.git
mkdir -p ~/.claude/skills
ln -s "$PWD/apple-design-skill/apple-design" ~/.claude/skills/apple-design
```

Or copy `apple-design/` into `~/.claude/skills/` (or a project's `.claude/skills/`). In the Claude apps, zip the
`apple-design` folder and upload it as a custom skill.

Then ask for things like "design a settings screen the Apple way", "make this dashboard feel like macOS", "review this
SwiftUI view against the HIG" or "does this feel Apple?". It triggers on its own; `/apple-design` calls it directly.

## Results

On three test cases (a web dashboard, a SwiftUI settings review and a multiplatform app spec), Claude Sonnet passed
35 of 36 checks with the skill and 29 of 36 without it. The gap was biggest on the web dashboard: without the skill it
used the pre-2025 `#007AFF` blue, a secondary text colour at 3.44:1 contrast, 30–38 px buttons and no
reduced-transparency fallback. Details in `apple-design-workspace/iteration-1/benchmark.md`. It's a small test set, so
treat it as a sanity check, not a benchmark.

## Keeping it current

Apple edits the HIG several times a year (the big changes come each June at WWDC, smaller ones in September, October
and December).

Apple's own text (the HIG pages, WWDC transcripts and the platform digests built from them) is **not** in this repo:
the references paraphrase it, apart from short attributed quotes, spec values, and the dated HIG change-log lines in
`references/whats-new.md`. The verification tools need the full text, so download it first:

```sh
python3 apple-design/scripts/hig.py dump research/hig-corpus --refresh
python3 tools/platform_digests.py research/hig-corpus research/platform-digests
python3 tools/fetch_wwdc_transcripts.py research/wwdc-transcripts
```

Then:

1. **See what changed:** `python3 apple-design/scripts/hig.py changes --since <last refresh date> --refresh`
2. **Refresh the colour data:**
   `python3 tools/extract_colors.py research/hig-corpus/color.md research/data/system-colors.json`
3. **Update the references** that own the changed pages. The source line at the top of each file lists its slugs:
   `grep -rl '<slug>' apple-design/references`. Regenerate the change table in `references/whats-new.md`.
4. **Verify:**
   - `python3 tools/verify_refs.py`: every number, colour and ratio in the references must exist in the corpus or
     transcripts, or the line is tagged `[judgment]`.
   - `python3 tools/check_apis.py`: every API-like name must exist in Apple's documentation index. WWDC transcripts
     often misspell new APIs, so always check them this way.
   - `python3 -m unittest discover -s tests`: the `audit.py` tests.
5. For new WWDC talks, add their IDs to `groups` in `tools/fetch_wwdc_transcripts.py`, run it, and summarise the new
   talks into `research/talk-notes/`.

## Licence and credit

MIT for the original code and text (see `LICENSE`). The references paraphrase and cite Apple's HIG and WWDC sessions,
which are © Apple Inc. This project is independent and not affiliated with or endorsed by Apple; Apple product names
are Apple's trademarks.

The method borrows ideas from 20 community skills, credited in `apple-design/CREDITS.md`.
