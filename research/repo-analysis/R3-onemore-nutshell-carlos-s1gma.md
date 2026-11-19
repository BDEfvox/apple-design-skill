# R3 — onemore, apple-design-skill (Nutshell), apple-hig-skills (Carlos), apple-design-skills (s1gma)

Analysis date: 19 Nov 2026. Canonical facts: `research/canonical-facts.md`. HIG check corpus: `research/hig-corpus/` (173 pages, snapshot 19 Nov 2026). Repos were read, not run: no repo script, test or eval was executed (the 146 onemore tests were counted, not run). Repo paths are relative to each repo root.

Stars and licences are as given in the brief, except where a repo's own files disagree (noted).

---

## JubaKitiashvili/onemore  (34 stars, license MIT)

Licence: `LICENSE` and `package.json:31` both say MIT.

### 1. What it is
- **Target:** cross-platform. Generates and reviews UI for SwiftUI, UIKit, React, React Native, Flutter, Tailwind, shadcn, Vue, Svelte, Next, Nuxt, Astro and NativeWind (13 stacks, `CLAUDE.md`), plus apple.com-style web. The design rules are web-heavy.
- **Mode:** both. Generate (build a page, fix a component, animate) and review (39-rule HIG checklist, WCAG 2.2 audit, video-reference to motion spec).
- **Size (approx., excluding showcase PNGs and `__pycache__`):** `SKILL.md` ~1.5k words; six agents ~8.7k words (`agents/onemore-analyze.md` alone ~5.2k); `docs/` ~42k words; 34 CSV files ~5k words; 8 Python modules ~4.5k lines including tests; 12 HTML showcase demos.
- **Version:** `VERSION` says 2.3.0; `CLAUDE.md` says "v1.0.0 — core complete". One is stale.

### 2. Structure
- `SKILL.md` is a router. It classifies intent into one of seven routes (build, fix, animate, review, accessibility, video, redesign) and dispatches one of six agents. Each agent loads a named subset of `docs/*-rules.md`. The routing table (`SKILL.md:172–179`) is clear.
- Progressive disclosure is partly done. Agents load rule files by task, and `build` says "Match to the task". But `SKILL.md` itself repeats a large priority table, quick-reference and anti-pattern table, and every rule file is 2–12k words, so the first read is heavy.
- Data layer: `data/` holds 34 CSVs (foundations, components, patterns, platforms, stacks, audit, reasoning). `scripts/search.py` and `scripts/core.py` run a pure-Python BM25 search over them (`MAX_RESULTS = 5`).
- The agents are persona-branded ("Steve Jobs", "Jony Ive" in `CLAUDE.md`), which is fun but adds nothing to the rules.

### 3. Trigger description (verbatim, frontmatter)
> "Apple HIG design intelligence with 6 specialized agents. Use this skill whenever the user asks to build, create, design, or implement ANY user interface — landing pages, dashboards, mobile apps, web apps, components, or screens. Also use when they ask to fix, improve, or polish UI elements (buttons, cards, hover effects, animations, spacing, colors), review or audit design quality, check accessibility or WCAG compliance, analyze a reference video for motion patterns, or redesign anything visual. Triggers on: 'build me a landing page', 'make this look like apple.com', 'fix the animation', 'the hover feels jerky', 'check accessibility', 'WCAG audit', 'redesign this page', 'add scroll animations', 'dark mode', 'make it feel premium', reference video files (.mp4/.mov/.webm/.gif), and any mention of Apple HIG, spring physics, materials, vibrancy, SF Symbols, SwiftUI design, React Native UI, Tailwind styling, shadcn/ui theming, Framer Motion, GSAP, Three.js, or Lottie in a UI context. Do NOT trigger for backend code, database queries, API endpoints, CI/CD, deployment, testing frameworks, or non-visual programming tasks."

The trigger is broad and explicit, with a clear negative list. Its weakness is that "make it feel premium" and "dark mode" will fire it on almost any UI request, which is the intent.

### 4. Workflow
1. Classify intent to one route (`SKILL.md:75–166`).
2. Build-from-scratch: vision agent writes a creative brief → user confirms → build agent implements → review agent gates (`SKILL.md:84–92`).
3. Fix: build agent directly, optional review.
4. Animate: animate agent with animation rules and craft sections 1–3, 7.
5. Review: review agent runs all checklists and returns pass/fail with fixes.
6. Accessibility: a11y agent audits and auto-fixes (`agents/onemore-a11y.md`).
7. Video: `onemore-analyze` (Gemini or OpenAI if a key is configured, else ffmpeg frames) → blueprint and build prompt → animate or build.
8. Each route creates TaskCreate progress items (`SKILL.md:20–71`).

### 5. HIG fidelity

**Matches (verified against the corpus):**
- 44 pt minimum touch target, 60 pt on visionOS — `SKILL.md:234` ("44px minimum (60px visionOS)"). Matches corpus (accessibility.md / buttons.md: "at least 44x44 pt — in visionOS, 60x60 pt"). Note the unit is written as px, not pt.
- iOS type table — `data/foundations/typography.csv:4,5,7,8,14` (Large Title 34/41, Title 1 28/34, Title 3 20/25, Headline 17/22, Caption 2 11/13) match the corpus iOS Large (default) table, `typography.md` ~L230–240.
- System green `#34C759` (`data/foundations/colors.csv:3`) matches corpus light Green 52,199,89 (`color.md:199`).
- Contrast 4.5:1 for text (`SKILL.md:235`). Matches corpus (accessibility/color: "no lower than 4.5:1").

**Errors (stale or wrong), with quotes:**
- `data/foundations/colors.csv:2` — `systemBlue,systemBlue,#007AFF,#0A84FF`. Stale. Corpus light Blue is 0,136,255 (`color.md:203`). Same staleness for Red (`colors.csv:8`, `#FF3B30` vs 255,56,60), Orange (`colors.csv:5`, `#FF9500` vs 255,141,40) and Indigo (`colors.csv:4`, `#5856D6` vs 97,85,245). These are the pre-2025 values the canonical list flags.
- `data/platforms/ios.csv:4` — "tabbar,TabBar,height,49,pt,standard". Not found anywhere in the corpus; unverified and probably pre-iOS 26.
- `data/foundations/typography.csv:2` — "extraLargeTitle,Extra Large Title,36,Bold,…,ios". Extra Large Titles are visionOS-only in the HIG (`typography.md:150`). Labelled as iOS here.
- `data/foundations/typography.csv:16` — "macTitle1,Title 1 (macOS),22,Regular,…,28". Corpus macOS Title 1 is 22/26. Leading wrong.
- `data/audit/hig-checklist.csv:20` (AX-04) — "Minimum body font size is 15pt; avoid sub-12pt text". The HIG minimum on iOS is 11 pt (`typography.md:13–15`). Invented, and it contradicts the repo's own `docs/design-system-rules.md:66`: "MINIMUM font size: 11pt (Caption 2)".

**Rules presented as Apple's that are not in the HIG:**
- "4pt grid" / "8pt grid" — `SKILL.md:222` ("Spacing (4pt grid)"), `docs/design-system-rules.md:74–78` ("Spacing Scale (4pt/8pt grid)"), `:142` ("ALWAYS use 8pt grid increments"). Canonical fact 6: the HIG has no such rule.
- "Minimum 8pt spacing between interactive elements" — `data/audit/hig-checklist.csv:4` (SP-01). The HIG says button centres should be at least 60 pt apart (buttons.md, "centers are always at least 60 pts apart").
- "Display text should not exceed 34pt for body content" — `data/audit/hig-checklist.csv:9` (TY-03). No HIG basis.
- "Max 5 tabs" — `docs/patterns-rules.md:780`. The HIG says "use the appropriate number of tabs" (tab-bars.md:17). No fixed count.
- Easing "cubic-bezier(0.25, 0.1, 0.25, 1) — Apple's standard" — `SKILL.md:232`, `data/patterns/animation.csv`, `docs/patterns-rules.md:41–748`. This is the CSS web default `ease`, not an HIG value.
- "Content width 980px" — `docs/design-system-rules.md:98` ("Apple's standard content width"). An apple.com web value, not HIG.
- "Never #000 or #fff — use #1d1d1f" — `SKILL.md:237`. Presented as Apple's rule, and contradicted by the repo's own `data/foundations/colors.csv:17` (`label,label,#000000,#FFFFFF`).
- `scripts/redesign.py:112` (COLOR-001) — flags any `#000` as a violation with fix "#1d1d1f". Enforces the invented rule above as a lint.
- Corner radii "button 12, card 10/16/24, sheet 21" — `data/foundations/corners.csv`, `data/audit/hig-checklist.csv:16`. No such figures found in the corpus pages that discuss corners. Unverified; treated as invented.

**Internal contradictions:** the grid (4pt in `SKILL.md`, 4/8 in `design-system-rules.md`, 8 in `checklist`), body minimum (11 pt vs 15 pt), black text (never `#000` vs `label` = `#000000`), and tab counts (fixed max 5 in docs, none in HIG).

**Numeric spot-check (15 claims against the corpus):**

| # | Claim (file:line) | Corpus value | Outcome |
|---|---|---|---|
| 1 | Touch target 44 px / 60 px visionOS (`SKILL.md:234`) | 44 x 44 pt; 60 x 60 pt visionOS | Match (unit wrong: px vs pt) |
| 2 | systemBlue light `#007AFF` (`colors.csv:2`) | 0,136,255 (`color.md:203`) | Stale |
| 3 | systemRed light `#FF3B30` (`colors.csv:8`) | 255,56,60 (`color.md:196`) | Stale |
| 4 | systemOrange light `#FF9500` (`colors.csv:5`) | 255,141,40 (`color.md:197`) | Stale |
| 5 | systemIndigo light `#5856D6` (`colors.csv:4`) | 97,85,245 (`color.md:204`) | Stale |
| 6 | systemGreen light `#34C759` (`colors.csv:3`) | 52,199,89 (`color.md:199`) | Match |
| 7 | iOS Large Title 34/41 (`typography.csv:4`) | 34/41 | Match |
| 8 | iOS Title 3 20/25; Caption 2 11/13 (`typography.csv:7,14`) | 20/25; 11/13 | Match |
| 9 | macOS Title 1 22/28 (`typography.csv:16`) | 22/26 | Mismatch (leading) |
| 10 | iOS Extra Large Title 36/44 (`typography.csv:2`) | visionOS only (`typography.md:150`) | Wrong platform |
| 11 | Min body text 15 pt (`hig-checklist.csv:20`) | iOS min 11 pt (`typography.md:15`) | Wrong |
| 12 | Min spacing 8 pt between targets (`hig-checklist.csv:4`) | centres ≥60 pt apart (buttons.md) | Wrong / invented |
| 13 | Tab bar height 49 pt (`platforms/ios.csv:4`) | not in corpus | Unverified |
| 14 | Content max-width 980 px (`design-system-rules.md:98`) | not an HIG value (apple.com web) | Not HIG |
| 15 | Button radius 12 pt (`corners.csv`) | not in corpus | Unverified |

Score: 4 matches (1, 6, 7, 8), 4 stale or wrong (2–5), 2 mismatches (9–10), 2 wrong or invented (11–12), 3 unverified or not HIG (13–15). The corpus-verified part is a typography table and a few colour values. The rest is invented or web-only.

### 6. Unique strengths
- **Weighted audit checklist.** `data/audit/hig-checklist.csv` gives every rule an id, category, `check_instruction` (how to test it), severity and weight. Example: `CL-02` "Toggle dark mode and inspect every screen for unreadable or missing colors", weight 10. Worth borrowing as the format for our review rubric, with the values rechecked.
- **Zero-dependency BM25 over CSVs.** `scripts/core.py` (pure Python, stdlib only, k1 1.5 / b 0.75). Retrieval over stack-specific CSVs (`data/stacks/*.csv`, 13 files) lets the agent pull only the matching rows. A reasonable pattern for keeping a large reference out of context.
- **Token export.** `scripts/exporter.py` emits the same token set as tailwind, css, swiftui, flutter, scss, json and react-native. Useful if our skill needs to hand designers code tokens.
- **Eval structure.** `evals/evals.json` has five end-to-end scenarios (build landing page, fix hover, accessibility audit, review, improve section). `evals/trigger-eval.json` has 20 labelled queries (`should_trigger` true/false). The trigger set is the more reusable part.
- **Video-to-motion pipeline.** `agents/onemore-analyze.md:129` extracts frame composites with ffmpeg (`fps=3,scale=640:-1,tile=3x2`) before any model call. Out of scope for us, but the frame-tile trick is useful.
- **Animation "rules" with a "why".** `data/patterns/animation.csv` marks each entry with a `source` (SwiftUI preset / Observed / Common / apple.com). The idea of tagging provenance is good, even though the values are mostly web.

### 7. Weaknesses
- **Stale and invented HIG values** (section 5). The colour table is the pre-2025 palette, and it is the table the agent would copy first.
- **Invented "Apple rules".** The 4/8pt grid, 980 px width, `#1d1d1f` text, cubic-bezier easing, and 5-tab cap are not in the HIG and are stated as Apple's.
- **Self-contradiction.** Grid, font minimum, black text and tab count disagree across files (section 5).
- **Version mismatch.** `VERSION` 2.3.0 vs `CLAUDE.md` v1.0.0.
- **Web-first, but labelled Apple.** Most of the motion and layout rules are apple.com web conventions (GSAP, scroll reveals, stagger timings, `prefers-reduced-motion`). The HIG has no equivalent.
- **Bloat.** Six agents, nine docs, twelve demo pages, about 30 screenshots (binary files, which also inflate raw `wc -w` counts). Most of it does not change the rules.
- **Security and hygiene.**
  - `bin/onemore.js:16` builds `execSync(\`python3 "${searchPy}" ${args.join(' ')}\`)`. User arguments are concatenated into a shell string with no quoting, so an argument with shell metacharacters runs as shell.
  - `scripts/gemini_analyze.py:205, 227, 262` puts the API key in the URL query string (`?key={api_key}`). Keys in URLs end up in logs and proxies.
  - `agents/onemore-analyze.md:120–123` reads `gemini_api_key` from `~/.claude/skills/onemore/onemore.local.md` frontmatter, so keys sit in a plain file.
- **Missing platforms in practice.** Claims 13 stacks, but the HIG rules are iOS-first; watchOS and tvOS rules are thin (`data/platforms/watchos.csv`, 10 rows).
- **Generic persona layer.** The "Steve Jobs" and "Jony Ive" agent personas add tone but no checkable content.

### 8. Tooling
- `bin/onemore.js` — Node wrapper that shells out to `scripts/search.py`. Robust-looking but see the quoting issue above.
- `scripts/search.py`, `scripts/core.py` — BM25 search (CLI). Clean, stdlib-only, `MAX_RESULTS` 5.
- `scripts/design_system.py` — renders design-system tables as Markdown from CSVs. Read-only.
- `scripts/platforms.py` — platform metrics lookup from `data/platforms/*.csv`.
- `scripts/exporter.py` — token export to 7 formats (`generate_tailwind`, `generate_css`, `generate_swiftui`, etc.). Pure string building.
- `scripts/redesign.py` — regex scanner over a project's files for HIG "violations" (COLOR-001 etc.) with fix hints. The rules carry the invented values from section 5.
- `scripts/gemini_analyze.py` — video upload to Gemini or GPT-4o plus ffmpeg frames. Makes outbound calls with a key in the URL.
- `tests/` — 146 pytest test functions across 7 test modules (counted, not run). Test names suggest coverage of CLI, exporter, search, platforms, redesign. No CI config in the repo.
- `evals/` — five end-to-end scenarios and 20 trigger cases. No runner in the repo that I found.
- `data/audit/hig-checklist.csv` — 39-rule checklist (the number matches `SKILL.md:49`).
- `sync/hig-changelog.md` — exists; not reviewed.
- Robustness: the Python looks tidy; the risks are in the data and the shell wrapper, not the code paths I read.

### 9. Borrow list (ranked)
1. **Checklist format** (`data/audit/hig-checklist.csv`): id, check_instruction, severity, weight. Adopt the schema for our review rubric. Re-derive every value from the corpus; do not copy the values.
2. **Trigger eval set** (`evals/trigger-eval.json`, 20 labelled queries). Adopt the approach to test our skill's routing.
3. **Stack-specific retrieval over CSVs** (`scripts/core.py` BM25). Only if our references grow beyond what the topic index handles; otherwise skip.
4. **Provenance tags per value** (`data/patterns/animation.csv`, `source` column). Use a stricter version (see section 9 of s1gma for the confidence-label comparison).
5. **Do not borrow** the colour and grid values, the 980 px/`#1d1d1f` rules, or the regex scanner's rule set.

---

## NutshellEngineering/apple-design-skill  (24 stars, license Apache-2.0)

Licence: `LICENSE.md` and `.claude-plugin/plugin.json` say Apache-2.0. The README badge links to a different repository's licence (`TomRegan/comparatorverifier`). A copy-paste fault.

### 1. What it is
- **Target:** platform-neutral HIG reference, covering iOS, iPadOS, macOS, watchOS, tvOS, visionOS, games, and technologies. No code target. The skill says it "never" makes API claims.
- **Mode:** answers questions and writes component and screen specs from templates. Explicitly not a compliance checker (`SKILL.md`, Gotchas).
- **Size:** 157 article files under `skills/apple-design-skill/references/` plus `topic-index.md`, roughly 280k words in total. `SKILL.md` ~1.3k words. A plugin manifest and marketplace file are included.

### 2. Structure
- Six sections (Getting started, Foundations, Patterns, Components, Inputs, Technologies) with an `index.md` each. Components has an extra level of eight category folders.
- `SKILL.md` gives two routes: (1) grep `references/topic-index.md` (a flat list of every article with a one-line summary), or (2) browse the section index. It then says to read the matched article in full.
- Generative workflows: "Designing a new component" (five steps, output template) and "Designing a screen" (decompose into navigation shell, primary content, supporting patterns).
- Progressive disclosure is good at the section level. A flat `topic-index.md` is the cheapest lookup in the set.
- Gotchas section warns that a tab *bar* and a tab *view* are different components.

### 3. Trigger description (verbatim, frontmatter)
> "Provides Apple's Human Interface Guidelines (HIG) for designing, building, and reviewing native UI/UX on iOS, iPadOS, macOS, watchOS, tvOS, and visionOS. Covers system components (buttons, sheets, menus, lists, pickers, navigation), input methods (gestures, Apple Pencil, Digital Crown, Camera Control, keyboards), foundational design elements (color, typography, materials, motion, SF Symbols, accessibility, dark mode, app icons), interaction patterns (onboarding, search, drag and drop, notifications, undo/redo), platform-specific considerations, and technologies (Siri, Apple Pay, HealthKit, SharePlay). Use whenever the user is designing, building, or reviewing UI for an Apple platform, choosing between system components, asking what Apple recommends for an interaction or visual element, checking HIG compliance, or asking about Apple design terminology — even without saying \"HIG\" explicitly."

Broad, with a good "even without saying HIG" clause. It lacks negative triggers (for example, it would also fire on a backend question that mentions an iPhone).

### 4. Workflow
1. Identify the topic. Grep `topic-index.md`, else browse the section index.
2. Read the whole matched article (`SKILL.md`, "Finding the right article").
3. Cross-check adjacent articles when a question spans sections (example given: destructive actions → buttons, color, feedback).
4. Platform check: state which platform each answer applies to.
5. For a component: find the nearest system component, pull materials/color/typography/motion, check accessibility and the platform page, then fill the spec template (Anatomy, States, Sizing, Material, Motion, Accessibility, Platform notes, Implementation note).
6. For a screen: decompose, then use the screen template.
7. Answer rules: cite what the article says; do not invent guidance; say when a question is outside the mirror.

### 5. HIG fidelity

**Matches (verified against the corpus):**
- Default and minimum iOS text size: "| iOS, iPadOS | 17 pt | 11 pt |" (`references/foundations/typography.md:24`). Corpus table lines 13–15 match.
- Touch target: "| iOS, iPadOS | 44x44 pt | 28x28 pt |" (`references/foundations/accessibility.md:117`) and visionOS 60x60 pt (`:120`). Match.
- Colour values, light mode: Red 255,56,60 (`references/foundations/color.md:205`); Orange 255,141,40 (`:206`); Green 52,199,89 (`:208`); Blue 0,136,255 (`:212`); Indigo 97,85,245 (`:213`). All match corpus `color.md:196–204`. The current (2025+) palette is used.
- macOS type table: "| Large Title | Regular | 26 | 32 | Bold |" (`typography.md:186`) and the rest of the macOS table (through Caption 2 10/13 at `:196`) match corpus macOS table.
- Search is a tab: `components/navigation-and-search/search-fields.md:65` ("#### Search as a tab"). Current behaviour.
- Tab bar mention: `tab-bars.md:62` ("A tab bar can include a dedicated search tab"). Current.

**Errors and gaps:**
- **Missing iOS Dynamic Type tables.** `references/foundations/typography.md:178` ("### iOS, iPadOS Dynamic Type sizes"), `:180` ("### iOS, iPadOS larger accessibility type sizes") and `:212` ("### watchOS Dynamic Type sizes") are headings with no content. The corpus has 7 iOS size tables (xSmall to xxxLarge) and 5 AX tables. The iOS Large (default) table (Large Title 34/41, Body 17/22, Caption 2 11/13) is absent from the skill. Canonical facts 2 and 3 cannot be answered from this skill. This is a conversion loss, not an editorial choice.
- **Missing newest page.** `designing-for-iphone-duo` is not in the mirror (corpus page dated 9 Sep 2026). Canonical fact 13.
- **Stale snapshot.** `references/foundations/materials.md:5` has `timestamp: 2026-07-10`. Anything changed after July is missing: iPhone Duo (Sep), Touch input on Mac (28 Oct, canonical fact 14).
- **watchOS table** at `typography.md:212` is also empty. Watch type cannot be answered.

**Rules presented as Apple's that are not in the HIG:** none found. The mirror is verbatim, and I did not find an invented grid or number in the references. The skill does not introduce its own numbers.

**Numeric spot-check (14 claims against the corpus):**

| # | Claim (file:line) | Corpus value | Outcome |
|---|---|---|---|
| 1 | iOS default 17 pt / min 11 pt (typography.md:24) | 17 / 11 (typography.md:15) | Match |
| 2 | iOS touch target 44x44 pt (accessibility.md:117) | 44x44 pt | Match |
| 3 | visionOS touch target 60x60 pt (accessibility.md:120) | 60x60 pt | Match |
| 4 | iOS secondary icon 28x28 pt (accessibility.md:117) | 28x28 pt (accessibility table) | Match |
| 5 | Blue light 0,136,255 (color.md:212) | 0,136,255 (color.md:203) | Match |
| 6 | Red light 255,56,60 (color.md:205) | 255,56,60 (color.md:196) | Match |
| 7 | Orange light 255,141,40 (color.md:206) | 255,141,40 (color.md:197) | Match |
| 8 | Green light 52,199,89 (color.md:208) | 52,199,89 (color.md:199) | Match |
| 9 | Indigo light 97,85,245 (color.md:213) | 97,85,245 (color.md:204) | Match |
| 10 | macOS Large Title 26/32 (typography.md:186) | 26/32 (macOS table) | Match |
| 11 | macOS Caption 2 10/13 (typography.md:196) | 10/13 (macOS table) | Match |
| 12 | iOS Large Title 34/41 (default) | (typography.md:230–240) | Gap: not in mirror |
| 13 | iOS Body 17/22 | (corpus iOS Large table) | Gap: not in mirror |
| 14 | watchOS Dynamic Type sizes | (corpus watchOS table) | Gap: heading only |

Score: 11 match, 3 gaps. No wrong numbers found in the content that is present.

### 6. Unique strengths
- **Flat `topic-index.md`.** A single grep answers most questions. Cheapest lookup of the four sets.
- **Verbatim mirror with platform sections.** Articles keep the per-platform subsections (`typography.md`, `materials.md`). That is the right structure for a skill that must not blur iOS and watchOS.
- **Templates with a boundary line.** The component and screen templates end with "Implementation note: This spec covers design intent … It does not specify SwiftUI/UIKit/AppKit API names". Good discipline. Borrow the boundary.
- **Gotchas list.** "a tab *bar* navigates between top-level app sections, a tab *view* switches panes of content in place". Short and useful.
- **Source attribution in metadata** (`content-source: "Apple Human Interface Guidelines, mirrored via sosumi.ai"`, `content-owner: "Apple Inc."`). Honest about provenance.

### 7. Weaknesses
- **Broken iOS type section** (section 5). The single most-asked numeric fact is missing.
- **No refresh path.** No script or manifest records what was mirrored and when, beyond per-file `timestamp`s. Nothing tells the user a file is stale.
- **Not a checker.** By design (`SKILL.md`, Gotchas). It cannot audit a UI.
- **Dated.** July 2026 snapshot. Misses iPhone Duo and Mac touch.
- **No generative ground truth.** The component/screen templates tell the agent to "pull concrete values from the HIG article", which is fine only if the values are present, and they are not for iOS type.
- **Mixed fidelity of text.** Some articles carry image alt text ("[Image: …]" in corpus) and some carry only `![…](url)` links; the agent cannot see images unless it fetches them, and `SKILL.md` says to.

### 8. Tooling
- None in the repo. No scripts, tests, evals or refresh tools.
- `.claude-plugin/plugin.json` and `marketplace.json` — packaging only.
- `references/topic-index.md` — generated flat list. Its generator is not in the repo. I cannot tell whether it is complete; 157 article names match the corpus except for `designing-for-iphone-duo` (missing) and naming (`in-app-purchase` vs corpus `apple-in-app-purchase`).
- Robustness: unknown. The mirror's table loss suggests the conversion step is not checked.

### 9. Borrow list (ranked)
1. **Flat topic index plus grep-first routing** (`SKILL.md`, "Fast path"). Cheap and effective. Adopt.
2. **Component and screen templates with an API boundary line** (`SKILL.md`, "Designing a new component"). Adopt the templates; add a numeric-source requirement (every size must cite a corpus page).
3. **Verbatim per-platform subsections** (`references/*.md`). Adopt the structure for our references so that iOS and watchOS values never mix.
4. **Gotchas list** (`SKILL.md`, Gotchas). Adopt; add our own from the canonical-facts "stale value" column.
5. **Do not borrow** the mirror as is. Re-fetch the iOS type tables and the Duo page from the corpus before any use. (Also: the repo's `README` licence badge points to another project's licence; fix before reusing any text.)

---

## CarlosZiegler/apple-hig-skills  (12 stars, license MIT)

Licence: `LICENSE` ("MIT License, Copyright (c) 2026 Carlos Ziegler") and README agree.

### 1. What it is
- **Target:** native Apple platforms (iOS, iPadOS, macOS, watchOS, tvOS, visionOS, Mac Catalyst) plus "thoughtful web adaptations". Framework-neutral; tells the agent to preserve SwiftUI, UIKit or React Native.
- **Mode:** both. Generate (principles, workflows, adaptation tables) and review (`implementation-review.md`, a procedure with observable questions).
- **Size:** 21 `SKILL.md` files (~6.3k words in total, ~300 words each), 159 reference files (158 HIG topic references + one implementation-review procedure; ~100 words each), `README.md` (~1k words), `SOURCE-INVENTORY.json` (~4.3k words, one entry per page). About 30k words overall.

### 2. Structure
- Twenty-one skills, one per HIG cluster (principles, ios, platforms, foundations, accessibility, navigation, controls, menus, presentation, content, patterns, media, inputs, spatial, system-experiences, privacy-identity, commerce, health, connected-technologies, ai, games).
- Every `SKILL.md` has the same three sections, confirmed on all 21: `## Apply the skill`, `## Topic references`, `## Source use`.
- Topic references are listed in the skill with the instruction "Select the topic that matches the design decision; do not load this entire list by default." That is the best progressive-disclosure phrasing in the four repos.
- Each skill has `agents/openai.yaml` (display name and short description for Codex). Harmless, not needed for Claude.
- The `Source use` paragraph is identical across all 21 skills. Sensible boundary text, but it repeats 21 times.

### 3. Trigger description (verbatim, frontmatter, all 21)
- **apple-design-principles:** "Apply Apple’s Human Interface Guidelines design principles to product concepts, design tradeoffs, or interface critiques for Apple platforms. Use for reasoning about experience quality rather than detailed component specifications."
- **apple-design-ios:** "Design, implement, or review iPhone interfaces using Apple’s iOS Human Interface Guidelines. Use for iOS screen structure, touch ergonomics, adaptive behavior including the foldable iPhone Duo, and integration with iPhone system experiences."
- **apple-design-platforms:** "Adapt an Apple-platform product for iPadOS, macOS, watchOS, or tvOS, including Mac Catalyst. Use when platform conventions, windowing, viewing distance, and input models affect the design."
- **apple-design-foundations:** "Design or review the visual foundations of an Apple-platform interface: layout, typography, color, appearance, materials, motion, icons, imagery, branding, and interface writing."
- **apple-design-accessibility:** "Design or audit accessible and inclusive Apple-platform interfaces, including VoiceOver, larger text, alternate inputs, motion accommodations, and right-to-left localization."
- **apple-design-navigation:** "Choose or review navigation and search structures for Apple apps, including tabs, sidebars, split views, toolbars, hierarchical browsers, and search placement and scope."
- **apple-design-controls:** "Choose and specify Apple UI controls for actions, selection, values, text entry, and forms. Use for button semantics, pickers, toggles, fields, sliders, and keyboard behavior."
- **apple-design-menus:** "Design Apple app command menus, context and edit menus, menu bars, Dock menus, and Home Screen quick actions, with discoverable commands and platform-correct organization."
- **apple-design-presentation:** "Choose and review Apple presentation containers: alerts, action sheets, sheets, popovers, panels, windows, and share sheets. Use when interruption, task scope, dismissal, or window behavior matters."
- **apple-design-content:** "Design Apple app content presentation using lists, tables, collections, charts, images, scroll views, labels, gauges, and progress indicators. Use for information display and content interaction."
- **apple-design-patterns:** "Design common Apple app flows such as onboarding, launching, loading, collaboration, file management, feedback, settings, multitasking, and undo. Use for task behavior across screens and states."
- **apple-design-media:** "Design Apple audio, video, live-viewing, haptic, photo-editing, AirPlay, SharePlay, or audio-recognition experiences, including playback transitions and media-specific feedback."
- **apple-design-inputs:** "Design and review Apple app input behavior for gestures, physical keyboards, pointers, Apple Pencil, focus, remotes, device motion, and hardware buttons."
- **apple-design-spatial:** "Design visionOS, spatial, immersive, or augmented-reality interfaces using Apple HIG guidance for windows, depth, eye targeting, gestures, immersion, and physical comfort."
- **apple-design-system-experiences:** "Design an Apple app’s experiences outside its main window: widgets, Live Activities, notifications, Control Center controls, Siri, App Shortcuts, App Clips, complications, and Top Shelf."
- **apple-design-privacy-identity:** "Design Apple app privacy and identity flows: contextual permissions, account creation and deletion, Sign in with Apple, and in-person ID verification. Focuses on user experience rather than backend security implementation."
- **apple-design-commerce:** "Design Apple Pay checkout, in-app purchases and subscriptions, Wallet passes, or Tap to Pay on iPhone merchant experiences using Apple’s commerce HIG guidance."
- **apple-design-health:** "Design Apple health and fitness experiences involving HealthKit, CareKit, ResearchKit, workouts, or Activity rings, with appropriate data-access UX and domain-specific presentation."
- **apple-design-connected-technologies:** "Design Apple HIG experiences for connected technologies such as CarPlay, HomeKit, maps, iCloud, NFC, and iMessage apps or stickers. Use when integration behavior changes the user experience."
- **apple-design-ai:** "Design or review generative AI, recommendations, predictions, and machine-learning features in Apple apps, including transparency, correction, feedback, and non-AI fallback behavior."
- **apple-design-games:** "Design or adapt game interfaces for Apple platforms, including onboarding through play, input alternatives, platform-specific controls, accessibility, and Game Center integration."

These are the strongest set of descriptions in the four repos: each names the job, lists the components, and gives a "use when" boundary. The "Focuses on user experience rather than backend security implementation" clause is an example of a good scope limit.

### 4. Workflow (the shared template)
Every skill follows the same `Apply the skill` flow. The `ios` skill is the richest. In order:
1. Establish the primary task, supported configurations (including iPhone Duo), minimum OS and framework.
2. Model destinations, navigation state and scoped modal tasks before arranging controls.
3. Specify what happens after Back, cancellation, backgrounding, interruption and deep-link reentry.
4. For implementation, use platform components and verify API availability against the target SDK. For visual design, annotate states rather than show one idealised screenshot.
5. Read `implementation-review.md` when delivering or reviewing a screen. It gives a table of adaptation contexts (smaller screen, accessibility text, dark/increased contrast, keyboard, VoiceOver, background return, long translation/RTL, iPhone Duo poses) with observable questions.
6. Keep the framework and deployment target; say which claims are source guidance and which are hard requirements.

The other skills use the same paragraph shape, with domain-specific checks (for example, `principles`: "tie every critique to an observable behavior or a concrete revision").

### 5. HIG fidelity

**Matches:**
- Reference count: README says "158 HIG topic references, plus one additional iOS implementation and review procedure", and 159 reference files exist. Match. The corpus has 173 pages, including 15 navigation pages; README's "173 discovered pages" matches the corpus file count.
- Tab bars: "while avoiding overflow and unnecessary fragmentation" (`apple-design-navigation/references/tab-bars.md`) is consistent with corpus `tab-bars.md:17` and the More-tab overflow rule. Carlos does not state the More-tab behaviour itself, so this is a thin match, not a detailed one.
- iPhone Duo: `apple-design-ios/references/designing-for-iphone-duo.md` and `tab-bars.md` say the system places tab bars and toolbars on the side of the outer display. Match corpus `designing-for-iphone-duo.md` ("the system places toolbars and tab bars on the side to maximize the vertical space"). Carlos says "vertical rail"; the corpus does not use the word "rail". Paraphrase, not error.
- Colour guidance: "Do not copy a system color’s current RGB value into a fixed token" (`apple-design-foundations/references/color.md:4`). Consistent with HIG and it avoids the stale values that appear in other repos.

**Errors:**
- None found in the content I read. The skill names no numeric values for type, touch, colour or spacing (see below).

**Stale or thin:**
- `SOURCE-INVENTORY.json:3` — `"checked": "2026-09-08"`. Predates the Mac touch-input update (28 Oct 2026, canonical fact 14). `apple-design-platforms/references/designing-for-macos.md:9` only says ported touch layouts "often need changes", with no current guidance.
- `apple-design-ios/references/designing-for-iphone-duo.md:53` — "React Native / Expo (SDK 58, iOS 27, Xcode 27.1)". Version-specific, not in the HIG corpus, and will date fast. Unverified.

**Numbers deliberately withheld.** Carlos gives almost no numbers. `apple-design-foundations/references/typography.md:9` says "Verify current per-platform recommended sizes, Dynamic Type tables, and tracking guidance when exact values are needed." The corpus values it does not state include iOS default/minimum 17/11 pt, 44 x 44 pt and 60 x 60 pt targets, 4.5:1 contrast and the Large Title 34/41 table. Carlos never states them wrongly, but a user will not learn them from the skill. Scored as a thin-content weakness, not a fidelity error.

**Numeric spot-check.** Carlos makes four numeric or version claims in total (checked on the 4 above). Ten-plus numeric claims could not be checked because the skill does not make them. For the record: the "159 reference files" and "173 pages" counts match; the iPhone Duo claim matches corpus; the "avoid overflow" and More-tab claims match corpus; the "SDK 58 / iOS 27 / Xcode 27.1" version claim is not in the corpus. Outcome: 3 match, 1 unverified.

### 6. Unique strengths
- **Progressive-disclosure wording.** `apple-design-*/SKILL.md` "Topic references … do not load this entire list by default." Adopt.
- **Source-use boundary paragraph** (`## Source use`, all 21): "Distinguish a source recommendation from a hard platform requirement and from your own proposed implementation." Adopt almost verbatim.
- **Implementation-review adaptation table** (`apple-design-ios/references/implementation-review.md`): contexts × observable questions (smaller screen, accessibility text, dark/increased contrast, keyboard, VoiceOver, background return, long translation/RTL, iPhone Duo poses). Adopt as a review checklist.
- **SOURCE-INVENTORY.json.** One entry per page: URL, `checked` date, `source_sha256`, skill, reference path, coverage note. Gives drift detection without an online check. Adopt the schema.
- **Scope in descriptions.** Examples: "Focuses on user experience rather than backend security implementation" (privacy-identity) and "Use when interruption, task scope, dismissal, or window behavior matters" (presentation). Adopt this habit.
- **Explicit no-numbers stance.** Avoids the stale-value problem entirely. Costs usefulness; see weaknesses.
- **Accurate Duo coverage.** Only repo of the four that covers the iPhone Duo page properly, with its own procedure.

### 7. Weaknesses
- **Thin.** About 100 words per reference (`references/*.md`). `apple-design-foundations/references/typography.md` is 132 words and gives no sizes. An agent using it learns when to consult Apple, not what the value is. That is the central trade-off.
- **Dated.** 8 Sep 2026 snapshot. Misses the 28 Oct Mac touch update.
- **Boilerplate.** "Source use" repeats 21 times. The "Apply the skill" bodies share the same shape. Harmless, but dilutes the per-skill content.
- **No examples or checkable output.** No templates, no spec output format (contrast with Nutshell's). Review procedure is good but has no checklist with pass/fail.
- **Codex-first packaging.** `agents/openai.yaml` in every skill; README install examples lead with `--agent codex`.
- **Version-specific claims** (SDK 58 / iOS 27) in a repo that otherwise avoids numbers.

### 8. Tooling
- None in the repo beyond the install instructions. No scripts, tests, evals or refresh tools.
- `SOURCE-INVENTORY.json` — drift metadata (URL, check date, source hash, skill and reference mapping). Robust as metadata; no script reads it, so drift is not detected automatically. The README is clear that hashes "do not certify that Apple’s current pages are unchanged".
- `npx skills@latest add …` — third-party installer (vercel-labs/skills), referenced in README. Not reviewed.
- Robustness: no code to fail. The metadata is accurate for the snapshot: 21 skills, 158 articles, 15 navigation pages.

### 9. Borrow list (ranked)
1. **Progressive-disclosure wording and the three-section `SKILL.md` template** (all 21 `SKILL.md`). Adopt for the combined skill.
2. **Source-use boundary** (`## Source use`): source recommendation vs hard requirement vs own proposal. Adopt.
3. **Implementation-review adaptation table** (`apple-design-ios/references/implementation-review.md`). Adopt as the review step.
4. **SOURCE-INVENTORY.json schema** (per-page URL, checked date, source hash, skill and reference mapping). Adopt for our corpus, and add a script that re-hashes the corpus.
5. **Descriptions with scope limits** (all 21 frontmatters). Adopt the pattern; pair it with Nutshell's "even without saying HIG" trigger clause.

---

## s1gmamale1/apple-design-skills  (41 stars, license MIT)

Licence: `LICENSE` ("MIT License, Copyright (c) 2026 s1gmamale1") and README "Every non-trivial claim is confidence-labeled".

### 1. What it is
- **Target:** Apple-style **web and marketing** pages (apple.com class) first, with native iOS/iPadOS/macOS/visionOS/watchOS anatomy and SwiftUI/UIKit component notes. Also covers delivery infrastructure and "inferred" server architecture.
- **Mode:** generate (build, restyle) and critique ("make it feel Apple-grade"). The hub's "Restraint first" section is a review lens.
- **Size:** 9 `SKILL.md` files (~4.7k words in total), 24 reference files (~118k words, the largest reference set of the four). Plus README (~400 words) and install scripts (`install.sh` 134 words, `install.ps1` 191 words). `_validation/`, `_planning/`, `_research/` are git-ignored and not shipped.

### 2. Structure
- **Hub** (`skills/apple-design/SKILL.md`) with a routing table to eight children. Sends the reader to `references/restraint-and-antislop.md` before any effect recipe.
- **Children** each have a `SKILL.md` and 1–5 reference files of 1k–11k words. Largest: `motion-animation.md` (11.3k), `layout-grid-spacing.md` (9.1k), `app-component-anatomy.md` (6.7k), `materials-liquid-glass.md` (6.5k).
- **Progressive disclosure:** partial. Each `SKILL.md` tells the agent which reference to read, but reference files are long and cross-linked. An agent that reads "motion" loads 11k words.
- **Two-axis model in the hub** (`skills/apple-design/SKILL.md:24–28`): restraint axis (decoration vs meaning) × surface axis (utility vs flagship). Surface sets the motion budget. This is the strongest idea in the set and is treated in section 6.
- **Interaction family** (navigation models, state and feedback, perceived performance, scroll-as-input) is a clean split of "how it behaves" from "how it looks" (`apple-design-interaction`).

### 3. Trigger description (verbatim, frontmatter, the 9 skills)
- **apple-design (hub):** "Use when building, restyling, critiquing, or making any interface feel Apple-grade / premium / Cupertino-quality, or when you need Apple's design philosophy (Human Interface Guidelines — clarity, deference, depth), the 2025 Liquid Glass design language, or a map into deep Apple references. This is the HUB; route to apple-design-foundations/-materials/-motion/-os/-web/-backend/-tactics for specifics. Keywords: apple design, HIG, human interface guidelines, design philosophy, clarity deference depth, liquid glass, iOS 26, macOS Tahoe, visionOS, apple-grade, premium UI, cupertino, design system, make it look apple."
- **apple-design-foundations:** "Use when choosing colors, typography, or layout/spacing for an Apple-style interface — semantic & dynamic system colors, Display P3 wide gamut, dark mode, the San Francisco type family, Dynamic Type, the 8-point grid, safe areas, and bento layouts. Part of the apple-design family. Keywords: apple color, semantic colors, system colors, label color, systemBlue, P3 wide gamut, dark mode, SF Pro, San Francisco font, New York serif, dynamic type, type scale, tracking, 8pt grid, 4pt, spacing, safe area, layout margins, bento grid, readable content width."
- **apple-design-interaction:** "Use when deciding HOW an Apple-style interface should BEHAVE — the functional UX/interaction logic, not the looks. Navigation-model decisions (push vs sheet vs modal vs tab vs popover vs split-view vs full-screen, back behavior, deep-linking, state restoration), state & feedback behavior (loading/skeleton timing, empty/error/disabled states, optimistic UI, pull-to-refresh, pagination), perceived-performance rules (latency thresholds, instant feedback, prefetch, progressive loading), input/focus/keyboard/pointer handling + hit-target affordances, and scroll-as-input decisions (when cinematic scroll helps vs hurts, scroll affordance, momentum, inertia, scroll-jacking prohibition, scroll-driven UX decision). Part of the apple-design family. Keywords: navigation model, push pop, sheet vs modal, tab bar, back behavior, deep link, state restoration, loading state, skeleton, empty state, optimistic UI, pull to refresh, perceived performance, latency threshold, prefetch, focus order, keyboard navigation, hit target, affordance, pointer vs touch, scroll as input, scroll affordance, momentum, inertia, scroll-jacking, when cinematic scroll, scroll-driven UX decision."
- **apple-design-materials:** "Use when implementing translucent glass surfaces, vibrancy/blur materials, the 2025 Liquid Glass language, app icons (the continuous-corner squircle), or SF Symbols. Part of the apple-design family. Keywords: liquid glass, vibrancy, blur, backdrop-filter, frosted glass, translucency, material, ultraThinMaterial, glassEffect, specular highlight, lensing, app icon, squircle, superellipse, continuous corner, corner-shape, icon grid, SF Symbols, symbol rendering mode, hierarchical palette multicolor, symbol effect."
- **apple-design-motion:** "Use when animating an Apple-style interface — spring physics, the signature smooth/snappy/bouncy springs, fluid interruptible transitions, hero/continuity transitions, gestures (swipe, drag, context menu, Dynamic Island, swipe actions), haptic feedback, control/loading micro-interactions, and the web aliveness primitives (continuous scroll-progress motion + pointer-reactive sugar). Part of the apple-design family. Keywords: apple animation, spring, springs, damping fraction, response, fluid interface, interruptible, matchedGeometryEffect, zoom transition, hero, gesture, swipe to dismiss, drag, velocity handoff, context menu, haptics, taptic engine, sensory feedback, micro-interaction, button press, prefers-reduced-motion, css linear() spring, easing, scroll-progress, scroll progress mapping, damped scroll, scroll smoothing, mapRange, magnetic button, tilt, pointer-reactive, spotlight."
- **apple-design-os:** "Use when designing app UI for Apple operating systems — iOS/iPadOS surfaces (sheets, detents, tab bars, large titles, widgets, lock screen, Dynamic Island), macOS (windows, traffic lights, sidebars, menus, vibrancy), visionOS spatial design, watchOS (complications, Digital Crown), or the standard UIKit/SwiftUI component anatomy (nav bars, lists, forms, buttons, alerts, search, empty states). Part of the apple-design family. Keywords: iOS design, iPadOS, macOS Tahoe, visionOS, watchOS, spatial, ornament, sheet, presentationDetents, tab bar, navigation bar, large title, sidebar, traffic lights, widget, dynamic island, stage manager, components, SwiftUI, List, Form, button hierarchy, ContentUnavailableView, alert, searchable."
- **apple-design-web:** "Use when building an apple.com-style marketing/product page — the landing-page formula (sticky translucent nav, product-as-hero, full-bleed feature sections, bento grids, fat footer), scroll-driven storytelling, plus the interaction inventory that makes a flagship page feel ALIVE (continuous damped scroll-progress, theme morph, sticky-stack pinning, text wipe, ambient float), the hero media pipeline (video scrub, image sequence, asset sourcing), and Apple's front-end engineering (progressive enhancement, vanilla JS, perf discipline). Part of the apple-design family. Keywords: apple.com, marketing page, landing page, hero, scrollytelling, video scrub, interaction inventory, cross-section theme morph, sticky-stack, chaptered pinning, ambient float, canvas image sequence, createImageBitmap, WebGL 3D viewer, parallax, animation-timeline, scroll-driven animation, IntersectionObserver, progressive enhancement, srcset lazy load, frosted nav, media assets, device frame, CC0, asset sourcing."
- **apple-design-backend:** "Use when reasoning about how Apple delivers and serves its experiences — the observable web delivery/infra (multi-CDN, mzstatic image-transform URLs, image formats, HLS adaptive video, caching, HTTP/2-3) and the reverse-engineered, INFERRED server-side architecture (CloudKit, APNs, StoreKit, Sign in with Apple, Private Cloud Compute, iCloud sync). Part of the apple-design family. Keywords: apple cdn, akamai, mzstatic, image transform url, srcset picture, HLS m3u8, http3 quic, cache-control immutable, content-hash fingerprint, frame-sequence delivery, createImageBitmap, KTX texture, video scrub, cloudkit, APNs push, StoreKit, sign in with apple, private cloud compute, icloud sync, conflict resolution, backend, infrastructure, reverse-engineered, inferred architecture."
- **apple-design-tactics:** "Use when you need Apple's accessibility / inclusive-design bar (VoiceOver, Dynamic Type reflow, Reduce Motion/Transparency, contrast, 44pt targets, WCAG 2.2 AA) or its marketing / persuasion / brand tactics (whitespace as luxury signal, product-as-hero photography, the confident benefit-led copy voice, pricing presentation & anchoring, the one-idea-per-section reveal cadence). Part of the apple-design family. Keywords: accessibility, a11y, VoiceOver, dynamic type, reduce motion, prefers-reduced-motion, reduce transparency, prefers-contrast, focus-visible, WCAG, inclusive design, curb-cut, marketing, brand, copywriting, persuasion, whitespace, pricing anchoring, product photography, hero headline, reveal cadence, keynote."

The descriptions are the most keyword-stuffed of the four (long "Keywords:" tails). That helps retrieval; it also makes the trigger text long.

### 4. Workflow
The hub is a decision procedure, not a workflow:
1. Pick the two axes (restraint, surface) before any effect (`apple-design/SKILL.md:24–28`).
2. Apply the universal rules: defer to content, semantic colours, spring-based and interruptible motion, 44 pt targets, reflow for Dynamic Type, graceful material degradation (`:61–67`).
3. Read `restraint-and-antislop.md` first.
4. Route to the child skill for the specifics. The table at `:45` onward maps "Need" to "Skill".
5. Labels: every claim tagged `[observed]`, `[documented]`, `[inferred]` or `[speculative]` (section 6).

### 5. HIG fidelity

**Matches:**
- Touch target 44 pt (`apple-design/SKILL.md`, universal rules). Match corpus.
- Dynamic Type has 7 standard levels (`apple-design-foundations/references/typography.md:107`). Match (corpus: xSmall to xxxLarge).
- Title 1 28 pt Regular default (`typography.md:114`). Match (corpus Large: Title 1 28/34).
- The Liquid Glass guidance in `materials-liquid-glass.md` ("reserve for the navigation and control layer") is consistent with corpus `materials.md`.

**Errors and stale values:**
- **Pre-2025 system colours.** `apple-design-foundations/references/color-systems.md:104` — `.systemBlue | #007AFF | #0A84FF`. Light Blue is 0,136,255 in the corpus (`color.md:203`); dark blue 0,145,255. Also `:106` (`#FF3B30`, corpus 255,56,60), `:107` (`#FF9500`, corpus 255,141,40) and `:112` (`#5856D6`, corpus 97,85,245). Stale.
- **The file contradicts itself.** `color-systems.md:13` — "Hard-coding `#007AFF` instead of `.systemBlue` … is a contract violation". Then the same file's table lists `#007AFF` as the system value (`:104`, `:50`). The labelled value is the stale one.
- **Invented 8pt grid as HIG.** `apple-design-foundations/SKILL.md:21` — "**8-point grid** (4pt half-steps for tight gaps)". The corpus has no grid rule (canonical fact 6). `layout-grid-spacing.md:11` says "The 8pt unit is not…" and `:1620` labels the "8pt grid rationale" as "well-documented and cross-confirmed". It is not in the HIG.
- **Invented timings.** `apple-design-motion/references/motion-animation.md:139` — "Quick state transition (chip, toggle) | 200–300 ms | spring (snappy)". No HIG basis.
- **Invented policy.** `apple-design/SKILL.md:26–28` — "**Utility** … motion near-invisible, springs ≤300ms, cinematic effects OFF". The ≤300 ms cap is the skill's own rule.
- **Editorial rule stated as Apple's real default.** `apple-design/SKILL.md:30` — "**Light is the default; dark is the exception.** Do **not** default to a dark hero." This is the skill's stance, not an HIG statement.
- **Unsourced statistic labelled as observed.** `apple-design-os/references/ios-ipados.md:129` — "3–5 tabs produce 20–30% faster navigation than 6+ [observed — cited in HIG-aligned UX research]". No source is given, and an "observed" label suggests verification in product. Not found in the corpus.
- **Tab count stated as a rule.** `apple-design-interaction/references/navigation-models.md:187` — "**Minimum 2, maximum 5 tabs.**" Also `apple-design-os/references/app-component-anatomy.md:75` ("Limit: 2–5 tabs on iPhone"). The HIG gives no fixed count (corpus `tab-bars.md:17`).
- **Unverified WWDC numbers.** `apple-design-interaction/references/perceived-performance-and-input.md:599` — "WWDC18 timing numbers (hysteresis 10 pt, double-tap ~500 ms)". Not in corpus; labelled as primary-source.
- **Third-party HIG numbers, labelled as HIG-based.** `apple-design-os/references/visionos-watchos.md:693` admits "watchOS metrics are drawn from third-party HIG summaries rather than live Apple HIG pages". The file's header says "[documented]"-level detail; a reader would not know.

**Numeric spot-check (15 claims against the corpus):**

| # | Claim (file:line) | Corpus value | Outcome |
|---|---|---|---|
| 1 | 44 pt minimum target (apple-design/SKILL.md, universal rules) | 44x44 pt | Match |
| 2 | 7 standard Dynamic Type levels (foundations/typography.md:107) | xSmall–xxxLarge (7) | Match |
| 3 | Title 1 28 pt Regular (foundations/typography.md:114) | Title 1 28/34 | Match |
| 4 | systemBlue light `#007AFF` (color-systems.md:104) | 0,136,255 (`color.md:203`) | Stale |
| 5 | systemBlue dark `#0A84FF` (color-systems.md:104) | 0,145,255 | Stale |
| 6 | systemRed `#FF3B30` (color-systems.md:106) | 255,56,60 | Stale |
| 7 | systemOrange `#FF9500` (color-systems.md:107) | 255,141,40 | Stale |
| 8 | systemIndigo `#5856D6` (color-systems.md:112) | 97,85,245 | Stale |
| 9 | "8-point grid" (foundations/SKILL.md:21) | no grid rule | Not HIG |
| 10 | Quick transition 200–300 ms (motion-animation.md:139) | none | Invented |
| 11 | Utility springs ≤300 ms (apple-design/SKILL.md) | none | Invented |
| 12 | 3–5 tabs → 20–30% faster (ios-ipados.md:129) | none | Unsourced, labelled "observed" |
| 13 | Min 2, max 5 tabs (navigation-models.md:187) | "appropriate number" (tab-bars.md:17) | Not HIG |
| 14 | Hysteresis 10 pt, double-tap ~500 ms (perceived-performance:599) | not in corpus | Unverified |
| 15 | Watch metrics from third-party summaries (visionos-watchos.md:693) | n/a | Self-disclosed |

Score: 3 match, 5 stale, 7 not HIG, invented or unsourced. The colour table is the largest problem because the file also states the rule that it breaks.

### 6. Unique strengths
- **Two-axis decision** (`apple-design/SKILL.md:21–28`). Restraint (decoration vs meaning) × surface (utility vs flagship). Surface sets the motion budget. "Same restraint discipline, opposite motion budget — the surface sets the budget." Adopt. It answers the question "how much motion" which the HIG leaves to judgement.
- **Restraint-first checklist** (`references/restraint-and-antislop.md`, 1.3k words): "Remove it — does the design lose meaning, or just decoration?" Adopt as a review gate.
- **Confidence labels** (section 6 below). The idea of tagging each claim by evidence type is worth borrowing in a simpler form.
- **Interaction family** (`apple-design-interaction`): separates behaviour (navigation model, loading and empty states, latency thresholds, focus, scroll-as-input) from look. Useful split for our skill, since HIG pages mix the two.
- **Anti-slop traps** (`restraint-and-antislop.md`): a named list of failure modes ("Gradient-text 0–1×, not every heading"). Good for review output.
- **Licensing and scope honesty** in README and `media-assets-and-delivery.md`: explicitly no Apple reference frames redistributed; licence notes for third-party sources (CC BY-SA, GSAP licence). Good practice.
- **Install by symlink, never clobber** (`install.sh`, `install.ps1`). Practical.

### 7. Weaknesses
- **Stale colour table that contradicts its own rule** (section 5).
- **Invented metrics** labelled as observed or as HIG (section 5).
- **Scope creep into reverse-engineering.** `apple-design-backend` describes Apple's CloudKit, APNs and Private Cloud Compute architecture as "reverse-engineered, INFERRED". The file's own confidence line is "CONFIDENCE: 52%". Not HIG content, and risky to ship as design guidance.
- **Apple.com as the benchmark.** Most of `apple-design-web`, `apple-design-motion` and `apple-design-tactics` describes apple.com marketing pages, not HIG. The README sells this as "Apple-grade", which blurs the line between HIG and a marketing site.
- **Size.** ~118k words of reference. Most of an agent's context budget would go to one motion file.
- **Stylistic opinions as rules.** "Light is the default", "Gradient-text 0–1×", "Bento once". Reasonable taste, but not Apple's.
- **Keyword stuffing** in every description (section 3).

### 8. Tooling
- `install.sh` — creates symlinks from `skills/*` into `~/.claude/skills` and `~/.agents/skills`, skips existing names. `set -euo pipefail`. Simple and correct as far as I can read it. No checks on the target, so a same-named unrelated skill is silently kept.
- `install.ps1` — same logic with directory junctions for Windows, and a comment explaining why not `ln -s`. Read in full; sound.
- No tests, lint or refresh scripts are shipped. `_validation/`, `_planning/` and `_research/` are git-ignored, so any validation work the author did is not in the repo.
- `.gitattributes` — present. Not reviewed in detail.

### 9. Borrow list (ranked)
1. **Two-axis decision (restraint × surface)** — `apple-design/SKILL.md:24–28`. Adopt the concept: the surface type sets the motion budget. Put it in our skill as an explicit first step.
2. **Restraint-first review checklist** — `references/restraint-and-antislop.md`. Adopt the "does it lose meaning or just decoration" test as a review gate, not as a claim of HIG.
3. **Evidence labels, simplified.** The `[observed]/[documented]/[inferred]/[speculative]` scheme is useful; the per-file percentages (52%, 78%, 82%) are not calibrated and should not be copied. Use two or three source tiers instead: HIG-verbatim (corpus page cited), Apple-observed (live product or apple.com, dated), and our own recommendation. Label every number with its tier.
4. **Interaction family split** — `apple-design-interaction`. Adopt the behaviour-vs-look split for our reference layout.
5. **Do not borrow** the colour table, the 8pt grid, the timing numbers, the ≤300 ms rule, or the backend reverse-engineering.

**Confidence-label system (for the cross-repo comparison)** — What it is and how it works:
- **Definition:** `apple-design/SKILL.md:68–70` — every non-trivial claim is tagged `[observed]` (verifiable in the product), `[documented]` (Apple HIG, WWDC or docs), `[inferred]` (reasoned, unconfirmed) or `[speculative]` (educated guess). The hub says to treat `[inferred]` and `[speculative]` as "analysis, never fact".
- **Per-file score:** many reference files end with a `CONFIDENCE: NN% — …` footer that names what is well-sourced and what is not (for example `layout-grid-spacing.md:1620` 78%; `gestures-interaction.md` 82%; `inferred-backend-architecture.md:500` 52%). The percentage is the author's self-assessment. No method is given.
- **Per-row column:** some tables carry a `Confidence` column (`apple-design-os/references/macos.md:47, 178`).
- **Where it works:** the backend file is the clearest. It says which services are documented (CloudKit, APNs, StoreKit) and which architecture is inferred, and it scores itself 52%.
- **Where it fails:**
  - Labels are not applied consistently. `[observed]` is attached to a third-party statistic (`ios-ipados.md:129`).
  - `[documented]` is used for claims that rest on third-party summaries (`visionos-watchos.md:693` says so itself).
  - The labels track how a claim was sourced, not whether it is HIG. A `[documented]` claim about apple.com or WWDC is not an HIG claim, and the scheme gives no way to tell.
  - The percentages look precise and are not calibrated.
- **Net:** a useful idea (evidence tiers on every claim) with weak execution. Borrow the tiers, drop the percentages, and tie the top tier to a corpus page.

---

## Cross-repo comparison

| repo | best at | worst at | fidelity score 1–5 |
|---|---|---|---|
| JubaKitiashvili/onemore | Checklist schema, trigger eval set, retrieval over CSV data, token export | Stale and invented HIG values (colour table, 4/8pt grid, 980 px, 5-tab cap); self-contradictions; shell and API-key hygiene | 2 |
| NutshellEngineering/apple-design-skill | Verbatim mirror with a flat topic index; component and screen templates with an API boundary | Missing iOS and watchOS Dynamic Type tables; no iPhone Duo page; July 2026 snapshot with no refresh path | 3 |
| CarlosZiegler/apple-hig-skills | Progressive-disclosure wording; source-use boundary; implementation-review adaptation table; SOURCE-INVENTORY schema; accurate Duo coverage | Thin (≈100 words per reference); withholds numbers; 8 Sep 2026 snapshot; boilerplate repeated 21 times | 4 |
| s1gmamale1/apple-design-skills | Two-axis restraint × surface model; restraint-first checklist; interaction-family split; evidence tiers | Stale colour table that contradicts its own rule; invented metrics labelled as observed or HIG; apple.com and backend reverse-engineering presented as design guidance | 2 |

Scoring notes: fidelity 4 for Carlos reflects no errors found, with thinness and a dated snapshot; Nutshell scores 3 because what is present is accurate but the iOS type section is empty; onemore and s1gma score 2 because their stale colour values and invented rules would enter the combined skill unless removed.

Cross-check against the canonical list (`research/canonical-facts.md`):
- **onemore:** fails fact 5 (stale colours) and fact 6 (grid); fact 3 (iOS Dynamic Type) is correct; fact 7 (tab count) is stated as a fixed cap.
- **Nutshell:** meets fact 2 (iOS default/minimum sizes) and fact 15 (search as a tab); fails fact 3 by omission (iOS Dynamic Type table empty); misses fact 13 (iPhone Duo) and fact 14 (Mac touch, Oct 2026) through staleness.
- **Carlos:** meets fact 8 (Liquid Glass reserved for the control layer) and fact 13 (iPhone Duo); avoids facts 2–7 by not stating numbers; misses fact 14 (Mac touch).
- **s1gma:** fails fact 5 (stale colours), fact 6 (8pt grid) and fact 7 (tab count); meets fact 1 (44 pt).
