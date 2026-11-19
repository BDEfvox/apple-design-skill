# R1: dickwu/apple-design-skill and ehmo/platform-design-skills

Research sub-agent report. Read-only analysis of the cloned repos. No scripts were run. Fidelity was checked against `research/hig-corpus/` (current HIG, Nov 2026) and `research/canonical-facts.md`. Paths below are relative to each repo root unless stated. Corpus paths are relative to `research/hig-corpus/`.

Conventions: quotes are at most 25 words. Where the frontmatter description is longer, I quote the opening and say so.

---

## dickwu/apple-design-skill  (3578 stars, license: none found)

**Licence note:** the clone has no `LICENSE` file. `README.md` ("Origin and license") says the guideline text belongs to Apple and is "reproduced" for review, and that the skill is "provided as they are". Treat it as all rights reserved until the author confirms a licence.

### 1. What it is
- **Target:** a design reviewer and improver for Apple's HIG. It applies the HIG to native iOS, iPadOS and macOS (SwiftUI, UIKit, AppKit) and, as design principles, to Flutter, React Native, Tauri and Electron. The `cross-platform.md` file translates vocabulary for those stacks.
- **Mode:** both. It runs a review (five audit lenses, fixed report format with severity tags) and a "design improvement mode" (`SKILL.md:393-422`). It also has a code-audit mode for source code and Apple Pay.
- **Size:** `SKILL.md` is about 4,300 words. `references/hig/` holds 124 Markdown files (123 HIG pages plus the curated `liquid-glass.md`), about 170k words in total, mostly verbatim Apple text. The hand-written companions (`code-audit.md`, `cross-platform.md`, `heritage.md`) total about 5,000 words. `references/hig-lookup.md` is about 4,300 words. `scripts/pull-hig.mjs` is about 3,900 words of JavaScript.

### 2. Structure
Three tiers, and the routing is good:
1. **`SKILL.md` as router.** It has a references table (`SKILL.md:34-42`), a "Load by what is on screen" table (`:62-83`) that maps UI elements to page files, and a full index of every page by Apple's section (`:85-107`). It states the loading budget: "Load about 8 to 12 files per review, never the whole directory" (`:49`).
2. **Hand-written companions.** `liquid-glass.md`, `code-audit.md`, `cross-platform.md` and `heritage.md` each carry a note saying they are hand-written and never overwritten by the pull script.
3. **Verbatim Apple pages** in `references/hig/`, each with a source line and "Last change on Apple's site" header (e.g. `references/hig/widgets.md:6`).

Progressive disclosure is done well. The weak point is that the 8-to-12 budget is advice to the model with no enforcement. `SKILL.md` is also long (about 4,300 words) for a router, because the five lenses are written out in full in the router rather than in a separate file.

### 3. Trigger description
Frontmatter `description` (`SKILL.md:3-15`, folded). First 25 words, verbatim:
> "Cross-platform UI/UX design reviewer grounded in Apple's Human Interface Guidelines (123 pages pulled from developer.apple.com, including 57 component pages) plus a design-craft lens for distinctive, non-templated"

The rest is a long trigger list (audit, dark mode, Liquid Glass or glassmorphism, iPhone Duo, Apple Pay, widgets, onboarding, app icons, generative AI, "make this look less generic", and so on) plus "Works for SwiftUI, UIKit, AppKit, Flutter, React Native, Tauri, and Electron." The trigger coverage is broad and well chosen.

### 4. Workflow (as the skill instructs it)
1. **Establish context** (`SKILL.md:134-157`): platform and framework, app category and audience, the artifact (and what can't be verified from it), the design's one-sentence thesis, and the user's goal.
2. **Load references** by the always-load set (`accessibility`, `layout`, `typography`, `color`, plus the platform overview) and the on-screen table. Unless the app is SwiftUI, UIKit or AppKit, also load `cross-platform.md`.
3. **Audit through five lenses, in order** (`:164-287`): (1) accessibility, where failures are Critical; (2) platform conventions; (3) visual design and craft; (4) interaction; (5) content and writing.
4. **Write the report** in a fixed template (`:289-316`): Summary, Critical, Improvements, Craft notes, What works, Platform notes. Every finding is tagged Critical, High, Medium or Low.
5. **Derive the rating from the tags** (`:330-334`), with explicit rules: "Critical issues" when any Critical finding exists; "Needs work" when several High findings exist; and so on.
6. **Improvement mode** (`:393-422`): ground the design in the subject; plan a compact token system; critique the plan against "would you have produced this same plan for a similar brief about a different product?"; propose concrete changes (exact colours with contrast ratios); sequence the work; critique again.

### 5. HIG fidelity
Checked against the corpus. Rated 4/5.

**Matches (verified against corpus):**
- Hit region 44×44 pt, 60×60 pt in visionOS: `references/hig/buttons.md:24`. Corpus `buttons.md:21` agrees.
- Default and minimum text sizes, iOS 17/11 and macOS 13/10: `references/hig/typography.md` tables and `accessibility.md:30-31`. Corpus `typography.md:15-19` agrees.
- Dynamic Type "Large (default)" rows, e.g. Large Title 34/41 (`typography.md:178`), Caption 2 11/13. Every row matches the corpus table exactly.
- Contrast: "Up to 17 pts 4.5:1; 18 pts 3:1; Bold 3:1" (`accessibility.md:39-41`). Matches corpus `accessibility.md:45-47`.
- Control sizes: iOS 44×44 / 28×28, macOS 28×28 / 20×20 (`accessibility.md:76-77`). Matches.
- "Keep the number of prominent buttons to one or two per view" (`buttons.md:32`). Matches.
- Apple Pay button minimums 100×30 pt and 140×30 pt, margin 1/10 height (`apple-pay.md:237-241`). Matches corpus `apple-pay.md:336-339`.
- Liquid Glass dimming layer "35% opacity" (`liquid-glass.md:40`, `:95`). Matches corpus `materials.md:35`.
- SF Symbols 7 gradient rendering (`sf-symbols.md:44`). Matches corpus `sf-symbols.md:57`.
- Design principles: eight, reintroduced June 2026 (`design-principles.md`, lookup row dated 2026-06-08). Matches.
- iPhone Duo page dated 9 Sep 2026 (`designing-for-iphone-duo.md:6`). Matches.
- Widgets and Live Activities last changed 13 Oct 2026 (`widgets.md:6`, `live-activities.md:6`). Matches corpus `widgets.md:474`.
- Search as a tab, "A tab bar can include a dedicated search tab at the trailing end" (`tab-bars.md:46`). Matches corpus.
- No fixed tab count; overflow "More" tab to be avoided (`tab-bars.md`, "Avoid overflow tabs"). Matches canonical fact 7. The repo does not invent a count.
- No "8pt grid" rule anywhere (`grep` for 8pt / 8-point / multiples of 8 finds nothing). Matches canonical fact 6.
- "Don't use Liquid Glass in the content layer" (`liquid-glass.md:26`). Matches corpus `materials.md`.

**Canonical facts 1–16 (`research/canonical-facts.md`), dickwu:** facts 1–4, 6–13, 15 and 16 are matched or consistent (see bullets below). Fact 5 cannot be checked, because the colour values were lost in conversion. Fact 14 (Mac touch input) is missed. No stale colour values were found in the repo (the grep returned no hits on dickwu either).

**Errors and gaps:**
- **Stale: Mac touch input (28 Oct 2026) is missing.** `references/hig/designing-for-macos.md` contains no "touch" guidance and has no "Last change" line. Corpus `designing-for-macos.md` has a changelog row "October 28, 2026 | Added guidance for touch input." The lookup table shows "-" for that page. Canonical fact 14 is missed. Likely cause: the pull ran on 28 Oct, the same day, before the change.
- **Gap: system colour values are lost.** `references/hig/color.md:156` replaces every value with a placeholder ("*image: colors unified blue light*"). The corpus carries them only in image alt text (R-0,G-136,B-255). The skill cannot check canonical fact 5 and gives no values. This is a gap rather than an error, because the skill gives no wrong numbers.
- **Four pages are stale against Apple's change log.** I compared every entry in `research/hig-changes-since-2025-06.txt` (72 entries) with the "Last change on Apple's site" header in each dickwu file. Four 28 Oct 2026 changes are missing: `pointing-devices.md` (dickwu header 2023-06-21; Apple adds Mac touch-revealed controls), `gestures.md` (2024-09-09; adds gestures and touch input on macOS), `designing-for-macos.md` (no date; adds touch input), and `app-icons.md` (2026-06-08; adds app icon format options). The lookup table shows the same stale dates. A refresh that does not compare dates misses same-day changes like these.
- **Pages the changelog lists that dickwu omits by design:** `shareplay`, `wallet`, `immersive-experiences` and `game-center`. Their omission is deliberate, so they are not errors, but see the omitted-pages point below.
- **Labelled judgment with invented numbers:** `references/hig/liquid-glass.md`, "Cross-platform translation › Properties to replicate", gives blur 20–40 px, fill 60–80%, saturation 1.2–1.5×. The file says these are "a practical starting point, not a specification". That is honest, but these numbers must not be presented as Apple's.
- **Icon Composer (fact 16) is covered:** `references/hig/app-icons.md:24`, `:34` describe layered foreground images in Icon Composer. Match. The page's "Refined guidance for Liquid Glass" header is also current, but it lacks the 28 Oct format-options update noted above.
- **Destructive role never primary (fact 9):** `references/hig/buttons.md:61`, "Don't assign the primary role to a button that performs a destructive action". Match.
- **Monochrome labels on coloured content (fact 10):** `buttons.md:36`, `tab-bars.md:34`, `toolbars.md:36`, and `liquid-glass.md:45` ("Symbols and text on it default to monochrome"). Match.
- **Scroll edge effects and adaptable sidebar (fact 15):** `references/hig/liquid-glass.md` (scroll edge effect in the review checklist, item 6), `sidebars.md:36` (adaptable sidebar style), and the search-as-tab line `tab-bars.md:46`. Match, apart from the stale pages noted above.
- **Omitted pages with thin reasons** (`scripts/pull-hig.mjs`, `OMITTED_PAGES`, mirrored in `hig-lookup.md` "Pages Apple publishes that are not included"). Several iPhone-relevant pages are excluded: Wallet ("Apple Wallet passes"), Tap to Pay on iPhone, SharePlay ("FaceTime feature"), Action button, Camera Control, Game Center. Some of these matter for a checkout or iOS review. Reasoning is judgment, so label it.
- **Not verified from this corpus:** `references/code-audit.md` cites `UIDesignRequiresCompatibility` and App Store Review Guideline 4.9. Neither is in the HIG corpus. I did not verify them. `heritage.md` cites archived editions 1980–2014, which are not in the corpus either.

**Numeric spot-check (12 claims):**

| # | Claim | Where | Corpus check | Outcome |
|---|---|---|---|---|
| 1 | 44×44 pt hit region; 60×60 visionOS | buttons.md:24 | buttons.md:21 | match |
| 2 | iOS text default 17, min 11 | typography.md:18 | typography.md:15 | match |
| 3 | macOS text default 13, min 10 | typography.md:19 | typography.md:16 | match |
| 4 | Large Title 34/41 at Large | typography.md:178 | typography.md:234 | match |
| 5 | Caption 2 11/13 at Large | typography.md (Large section) | typography.md:244 | match |
| 6 | Contrast 4.5:1 to 17 pt; 3:1 at 18 pt+ and bold | accessibility.md:39-41 | accessibility.md:45-47 | match |
| 7 | iOS control 44/28, macOS 28/20 | accessibility.md:76-77 | accessibility.md:108-109 | match |
| 8 | 1–2 prominent buttons per view | buttons.md:32 | buttons.md:29 | match |
| 9 | Apple Pay 100×30 pt | apple-pay.md:237 | apple-pay.md:338 | match |
| 10 | Liquid Glass dimming 35% | liquid-glass.md:95 | materials.md:35 | match |
| 11 | Blue system colour values | color.md:156 | color.md (image alt text) | cannot verify, values removed |
| 12 | Mac touch input, 28 Oct 2026 | designing-for-macos.md | corpus changelog row | **miss** (absent) |

### 6. Unique strengths
1. **Routing by what is on screen** (`SKILL.md:62-83`). A table maps "Sheets, dialogs, popovers, alerts" to `modality.md`, `sheets.md`, `alerts.md`, and so on. It makes page loading targeted, which matters for a large reference set.
2. **Severity and rating rules that are deterministic** (`SKILL.md:321-334`). The rating follows from the tags, so reviews are repeatable. Worth borrowing as is.
3. **Citation format** (`SKILL.md:336-338`): `tab-bars.md › Best practices`, plus a short quote. Keeps findings checkable.
4. **Anti-template craft lens** (`SKILL.md:239-254`). It names the three generated-UI looks to avoid and asks "Remove one accessory". Good for the "make it less generic" goal without breaking HIG.
5. **Plan-critique step in improvement mode** (`SKILL.md:411-412`): "Would you have produced this same plan for a similar brief about a different product? Then it is a default."
6. **`references/code-audit.md`**. A search-pattern table, each row citing its guideline and giving the replacement (Apple Pay buttons and marks, Liquid Glass misuse, iPhone Duo fixed widths and bar placement). Strongest tool-like content in either repo. Borrow the pattern and the replacement column.
7. **`references/hig/liquid-glass.md`**. A clear two-layer model, the "which variant" table, and a seven-item review checklist (`Review checklist`, items 1–7). Ready-made for the new skill.
8. **`references/heritage.md`**. Maps the classic principles to the 2026 principles and says the current page wins. Its "Superseded advice" table is useful for explaining conflicts.
9. **`scripts/pull-hig.mjs` design.** Fetches per-page JSON from Apple's data endpoint, has an on-disk cache, a concurrency limit of 6, prune and no-prune flags, and a generated lookup table with an "Apple last changed" column (`hig-lookup.md`). This is the right way to refresh a corpus.
10. **`references/cross-platform.md`**. A vocabulary table (Apple term → Flutter / React Native / Tauri / Electron term) that makes the skill usable outside native apps.

### 7. Weaknesses
- **One current-era gap:** Mac touch input is missing (see Errors). The refresh did not catch a change made the same day.
- **Copyright exposure:** about 170k words of Apple's text are redistributed, with no licence. The skill's own README says it is "not affiliated with or endorsed by Apple", which does not settle the question.
- **Colour values lost** through the image-placeholder conversion.
- **Some invented numbers** in the cross-platform Liquid Glass translation (labelled, but easy to lift without the label).
- **Omitted pages** with weak reasons (see Errors).
- **No tests, evals or CI** in the repo. Quality rests on the author.
- **Bloat risk:** the router is long, and the budget rule is advisory.

### 8. Tooling
- **`scripts/pull-hig.mjs`** (Node 18+, no dependencies). From the code: crawls the six HIG sections from Apple's JSON endpoint; keeps iOS, iPadOS and macOS pages; drops tvOS, visionOS and watchOS-only text; relabels platform headings (phone, tablet, desktop); renders Markdown; writes `hig-lookup.md`. HTTP status is checked and an error is thrown. The cache avoids refetching. Pruning removes files no longer in the crawl unless `--no-prune` is set, and `--force-prune` is defined. Robustness looks good on reading. I did not run it, and the repo has no tests for it.
- **Refresh procedure (`AGENTS.md`, "Refreshing the references"):** `node scripts/pull-hig.mjs --cache .cache` pulls the pages. The script crawls "158 pages as of October 2026", omits pages on a named list, and records each omission in `hig-lookup.md`. It rewrites cross-references as local links and keeps each page's change log. Pruning is guarded: a run that would prune more than a tenth of files stops and needs `--force-prune`. After a run, the author must update page counts in `README.md`, `SKILL.md` and `AGENTS.md`, and refresh `liquid-glass.md` if a linked page changed.
- **Checks before finishing (`AGENTS.md`, "Checks before finishing any change"):** `node --check` on the script; a second run that must change nothing (idempotence); no `doc://` links left in `references/hig`; `npx skills add . --list` must find the skill; every page in `references/hig` must appear in the `SKILL.md` page table; and every page `SKILL.md` names must exist. The last two keep the router and the page set in step in both directions. These are good checks.
- **What the checks do not cover:** nothing compares Apple's change dates with the copied pages. That is why the four stale pages above got through.
- No evals, unit tests, linters beyond `node --check`, or CI in the repo.

### 9. Borrow list (ranked)
1. **`references/code-audit.md` pattern-and-replacement tables** (Apple Pay, Liquid Glass, iPhone Duo). Borrow the structure: pattern → finding → guideline → replacement, with a test suggestion.
2. **The routing table by on-screen element** (`SKILL.md:62-83`) and the page index. Use it to keep reviews to 8–12 pages.
3. **Deterministic severity and rating rules** (`SKILL.md:321-334`) and the citation format (`:336-338`).
4. **The `pull-hig.mjs` refresh design plus the "Apple last changed" lookup column.** Borrow the design, but add a date check against the changelog so a same-day change like the Mac touch update is caught.
5. **The anti-template craft lens and plan-critique step** (`SKILL.md:239-254`, `:411-412`), for the "not generic" goal.

---

## ehmo/platform-design-skills  (646 stars, license: MIT)

**Licence:** `LICENSE` is MIT, "Copyright (c) 2026" with no name. Frontmatter `license: MIT` in each skill.

### 1. What it is
- **Target:** one skill per platform. Apple: iOS, iPadOS, macOS, watchOS, visionOS, tvOS. Also web (WCAG 2.2 and MDN, not Apple) and Android (Material Design 3, out of scope here). Code examples are SwiftUI and UIKit, plus CSS for web.
- **Mode:** rule-based reference. The README says "evaluate, improve, or create". Each skill has an Evaluation Checklist and an Anti-Patterns list, so review is the main use.
- **Size (words, `wc -w`):** iOS `SKILL.md` 4,724; iPadOS 3,478; macOS 5,061; watchOS 2,502; visionOS 3,449; tvOS 2,883; web 5,301 (plus 2,017 in `web/rules/_sections.md`); Android 5,121 (not reviewed in depth). All skill text files together, excluding Android and `Apple_HIG.pdf`, come to about 44,000 words. The PDF (2.4 MB) was not counted or text-extracted.

### 2. Structure
Per skill: `SKILL.md` (frontmatter `name`, `description`, `license`, `metadata`), `AGENTS.md` (quick context, 250–440 words), `metadata.json` (version, date, abstract, references), and `rules/_sections.md`. The top-level folder adds `README.md`, `CHANGELOG.md`, `AGENTS.md` and `Apple_HIG.pdf`.

- `rules/_sections.md` is an index: rule IDs and one-line summaries (e.g. visionOS `WN-01 | Glass material background`). It is not the rule text, except for `web`, where `_sections.md` holds sectioned rule text with `<!-- SECTION -->` markers. The top-level `AGENTS.md` describes it as "a rule index", which matches.
- Each `SKILL.md` holds all of its rules.
- **Progressive disclosure is weak:** one monolithic 3–5k-word file per platform. The sectioned `web/rules/_sections.md` shows the author knows the problem but has not applied it consistently. Note that `web` duplicates content in `SKILL.md` and `_sections.md`.
- Rule IDs differ by platform: iOS uses `Rule N.N`; visionOS uses `WN-01`, `MD-01`, `OR-06`; watchOS uses `W-GL-02`. Counting "rules" across platforms is therefore not reliable.

### 3. Trigger description
Quoted from the frontmatter.

- **iOS** (`skills/ios/SKILL.md:3-4`): "Apple Human Interface Guidelines for iPhone. Use when building, reviewing, or refactoring SwiftUI/UIKit interfaces for iOS." Then: "Triggers on tasks involving iPhone UI, iOS components, accessibility, Dynamic Type, Dark Mode, or HIG compliance."
- **macOS**: "Apple Human Interface Guidelines for Mac. Use when building macOS apps with SwiftUI or AppKit, implementing menu bars, toolbars, window management, or keyboard shortcuts."
- **visionOS**: "Apple Human Interface Guidelines for Apple Vision Pro. Use when building spatial computing apps, implementing eye/hand input, or designing immersive experiences."
- **Others** follow the same pattern (`Apple Human Interface Guidelines for …`, then "Use when …", then "Triggers on …"). Descriptions are short and specific, which suits routing.

### 4. Workflow
There is no step-by-step workflow. The skill is a reference. The order it implies is: read the category table (`AGENTS.md`), read the rules for the area being built or reviewed, then run the Evaluation Checklist (iOS `SKILL.md:991-1048`), then check the Anti-Patterns (`:1051-1070`). The "Never Do" list in `AGENTS.md` is the fast path.

### 5. HIG fidelity
Checked against the corpus. Rated 2/5. The core accessibility floor is right; many specific rules are invented or misquoted, and the Apple skills are pre-Liquid Glass.

**Coverage gap (the most important finding):** a case-sensitive search of every skill for "Liquid Glass", "glassEffect", "iOS 26", "Icon Composer", "SF Symbols 7" and "iPhone Duo" finds nothing. The only "glass" matches are `visionos` (the visionOS glass material, which is correct) and `magnifyingglass` symbol names. The CHANGELOG's latest entry is "v1.1.1 — March 2026". Liquid Glass shipped in 2025, so the skill set was not refreshed for the largest visual change in the guidelines.

**Matches (verified against corpus):**
- Hit target 44 pt (iOS 1.1) — matches corpus `accessibility.md:108`.
- iOS minimum text 11 pt (iOS 3.5) — matches corpus `typography.md:15`.
- visionOS minimum target 60 pt (`visionos/SKILL.md:54-55`, EH-02) — matches `buttons.md:24` (60×60 pt in visionOS).
- visionOS windows use the system glass material by default (`visionos/SKILL.md:126-127`, WN-01) — matches corpus `materials.md:119`.
- tvOS body text minimum 29 pt (`tvos/SKILL.md:137-138`) — the corpus tvOS default is 29 pt, minimum 23 pt (`typography.md`, platform table). Matches the default, but the skill's "minimum" is the corpus default.
- Alerts "maximum 3" buttons (iOS 7.2) — matches corpus `alerts.md:47` ("up to three buttons").
- WCAG numbers in the web skill: 4.5:1 normal, 3:1 large (≥24 px or ≥18.66 px bold), 44 px AAA target, 320 px reflow — all correct WCAG figures.

**Errors and invented rules:**
- **Invented 8 pt grid.** iOS `SKILL.md:113-115` (Rule 1.5 "8pt Grid Alignment"), `:1000` (checklist), and macOS `:836` and `:1072`. Apple has no such rule. Canonical fact 6 applies.
- **Invented 20 pt margins and 8/20 pt spacing** for macOS (`macos/SKILL.md:836`). Not in the corpus.
- **Invented list row height.** iOS `:575` and `:1032`: "Minimum row height is 44pt." Not in the corpus. The 44 pt figure is a touch-target size, not a row height.
- **Tab count stated as current HIG.** iOS `:125` "Use a tab bar at the bottom ... for 3 to 5 top-level sections", repeated at `:972` and `:1003`. Canonical fact 7 says there is no fixed count. Also `:156` "If you have more than 5 sections … use a 'More' tab", which contradicts the HIG's "Avoid overflow tabs" (`tab-bars.md`).
- **Fabricated statistic.** iOS `:1055`: hamburger menus "reduce feature discoverability by up to 50%". No source.
- **Splash screens:** iOS `:1061`: "Never show splash screen logos". The HIG says: "If you need a splash screen, consider displaying it at the beginning of your onboarding flow" (`launching.md:17`). The skill's absolute rule overstates the HIG.
- **Bold text contrast misquoted.** iOS `:360`: "3:1 for large text (18pt+ or 14pt+ bold)". The corpus says "All | Bold | 3:1" (`accessibility.md:41`): bold text of any size needs 3:1.
- **Sign in with Apple:** iOS `:865` says to "Present it as the first option". The HIG asks for equal prominence and no scrolling to reach it (`sign-in-with-apple.md:60`). Position is not specified there.
- **Single flat app icon (canonical fact 16 stale version):** macOS `:675`, "Provide a high-quality 1024x1024 app icon." Nothing about layered Liquid Glass icons, Icon Composer or appearance variants. It is the "single flat 1024 PNG" version the canonical file lists as stale.
- **Dynamic Type "up to approximately 200%"** (iOS `:238`). Not in the corpus, unverified.
- **watchOS minimum text:** `watchos/SKILL.md:24`: "Minimum effective body text is 16pt". The corpus gives 16 pt as the *default* and 12 pt as the *minimum* (`typography.md`, platform table). The skill's threshold is too high and the wrong figure.
- **watchOS timing:** `watchos/SKILL.md:18`, "within 2 seconds" and `:23` "5 seconds or less". Not in the corpus.
- **watchOS screen-size table** (`:29-37`, pixel widths and corner radii). Not in the corpus. Unverified.
- **tvOS safe area:** `tvos/SKILL.md:153`: "Keep all critical content within the safe area (60pt inset from edges)". Corpus `layout.md:101`: 60 pt top and bottom, **80 pt** from the sides. The side margin is wrong.
- **tvOS card size:** `:73` and `:371` "250x150pt" minimum. Not in the corpus. Also `:133`, viewing distance "8-12 feet". Corpus says "often 8 feet or more" (`designing-for-tvos.md:13`).
- **visionOS target table** (`visionos/SKILL.md:107-116`): buttons 60–80 pt, list rows 60/80 pt, tab items 60/72 pt. Only the 60 pt minimum is in the corpus. The rest is unverified.
- **visionOS distances** (`:26-32`): "1-2 meters", "default ~1.5 meters", "arm's length (~0.5 meters)". Not in the corpus. Unverified.
- **macOS control height** (`:1100`): "compact (22-28pt height)". The corpus has 28 pt default and 20 pt minimum (corpus `accessibility.md:109`). Roughly right, but the 22 is not sourced.
- **Web focus indicator** (`web/SKILL.md:128`): "WCAG 2.2 requires focus indicators to have a minimum area of the perimeter … times 2px". This is WCAG (not HIG), and not verified against the corpus. From my knowledge of WCAG 2.2, this is criterion 2.4.13 (Focus Appearance), which is AAA, not a 2.2 AA requirement. Treat the attribution as probably wrong until checked.
- **Web disabled-text contrast** (`web/SKILL.md:188`): `--text-disabled: #767693 /* on white: ~4.5:1, borderline */`. I computed 4.39:1 on white, which **fails** 4.5:1. Also `#555770` is ~7.0:1, not ~6.5:1, and `#1a1a2e` ~17:1, not ~16:1. Small, but the skill's own tokens fail its own rule.

**Numeric spot-check (12 claims):**

| # | Claim | Where | Corpus check | Outcome |
|---|---|---|---|---|
| 1 | iOS 44 pt targets | ios/SKILL.md:19 | accessibility.md:108 | match |
| 2 | iOS min text 11 pt | ios/SKILL.md:292 | typography.md:15 | match |
| 3 | iOS 3–5 tabs | ios/SKILL.md:125 | tab-bars.md (no count) | **wrong**: no count |
| 4 | 8 pt grid | ios/SKILL.md:113 | no hits | **invented** |
| 5 | Bold text 3:1 only at 14 pt+ | ios/SKILL.md:360 | accessibility.md:41 | **misquote** (any size) |
| 6 | No splash logos ever | ios/SKILL.md:1061 | launching.md:17 | **overstated** |
| 7 | Min row height 44 pt | ios/SKILL.md:575 | no hits | **invented** |
| 8 | tvOS safe area 60 pt all edges | tvos/SKILL.md:153 | layout.md:101 | **wrong** (sides 80) |
| 9 | watchOS minimum text 16 pt | watchos/SKILL.md:24 | typography.md (16 default, 12 min) | **wrong** (default, not min) |
| 10 | visionOS 60 pt minimum target | visionos/SKILL.md:55 | accessibility.md:111 | match |
| 11 | tvOS body 29 pt | tvos/SKILL.md:138 | typography.md (tvOS 29/23) | match (default) |
| 12 | 50% discoverability loss | ios/SKILL.md:1055 | no source | **invented** |

**Canonical facts 1–16 (`research/canonical-facts.md`), checked for the ehmo skills:**

| # | Fact | ehmo result |
|---|---|---|
| 1 | 44 pt; 60 pt visionOS | Match: iOS 1.1 (`ios/SKILL.md:19`); visionOS EH-02 (`visionos/SKILL.md:55`) |
| 2 | Default and minimum text sizes | Partial: tvOS 29 pt body matches the default; watchOS "minimum 16" is the default (`watchos/SKILL.md:24`) |
| 3 | iOS Dynamic Type Large table | Not stated. Only "approximately 200%" (`ios/SKILL.md:238`), unverified |
| 4 | Contrast minimums | Partial: 4.5:1 and 3:1 correct, bold rule wrong (`ios/SKILL.md:360`) |
| 5 | System colour values | No stale values found (grep for 007AFF, FF3B30, FF9500, 5856D6, AF52DE, 0,122,255 gave no hits). No current values either |
| 6 | No 8 pt grid | **Error:** `ios/SKILL.md:113-115`, `:1000`; `macos/SKILL.md:836`, `:1072` |
| 7 | No fixed tab count | **Error:** `ios/SKILL.md:125`, `:972`, `:1003` ("3 to 5") |
| 8 | Liquid Glass, layer rules | **Absent.** No mention anywhere in the Apple skills (see Coverage gap) |
| 9 | Prominent button; destructive never primary | Partial: `ios/SKILL.md:510-515` covers the prominent style. The destructive-never-primary rule is not stated |
| 10 | Monochrome labels on glass | **Absent** (no glass in the skill) |
| 11 | SF Symbols rendering modes and animation | Match in substance: `ios/SKILL.md:654-719` (rendering modes, symbol effects). No SF Symbols 7 version named |
| 12 | Design principles (June 2026) | **Absent.** No mention of Apple's eight principles |
| 13 | iPhone Duo | **Absent** |
| 14 | Mac touch input (28 Oct 2026) | **Absent.** `macos/SKILL.md:1100` ("Large touch-sized targets … Mac controls should be compact") is written for pointer-only Macs and does not reflect the touch guidance |
| 15 | Search as a tab; scroll edge; adaptable sidebar | **Absent.** Search is `.searchable` (`ios/SKILL.md:613-629`), with no search tab, and no scroll-edge or adaptable-sidebar guidance |
| 16 | Layered app icons, Icon Composer | **Error:** single flat 1024 icon (`macos/SKILL.md:675`); no Icon Composer or appearances |

### 6. Unique strengths
1. **Rule anatomy with Correct/Incorrect pairs** (e.g. iOS Rule 2.4, `:172-181`). Each rule has an impact tier, an ID and a counter-example. Easy for an agent to apply and check.
2. **Evaluation checklist and Anti-Patterns per platform** (iOS `:991-1070`). Quick-audit layer with tick-box items. Borrow the format.
3. **Stable rule IDs** in the index (`visionos/rules/_sections.md`: `WN-01`, `MD-01`, `OR-06`). Lets reviews cite a rule by ID.
4. **Reference tables for quick lookup**: tvOS "Text Size Reference" (`tvos/SKILL.md:158-166`), visionOS "Target Size Reference" (`visionos/SKILL.md:107-116`), watchOS "Screen Dimensions" (`:29-37`). Good format, but only the sourced rows should be kept.
5. **Concrete SwiftUI API guidance** that is current for the iOS 17 era: `symbolEffect` and `contentTransition(.symbolEffect(.replace))` (iOS 7.11), `.searchable` with `searchSuggestions` (7.6), `ShareLink` (10.4), `LocationButton` (9.6), `scenePhase` handling (10.6). Check against the current SDK before reuse.
6. **macOS keyboard and command rules**: "Stable Command Names and Locations" (`macos/SKILL.md:143`), Escape/Return/Delete conventions (`:468-500`), and a keyboard quick-reference table (`:976`).
7. **visionOS glass and eye-input rules** (`visionos/SKILL.md:126-127`, `:54-55`). Accurate per `materials.md:119` and `accessibility.md:111`.
8. **Web WCAG coverage** with CSS examples: label-in-name (WCAG 2.5.3, `web/_sections.md`), reflow at 320 px, target sizes, `prefers-reduced-motion`. Useful only if the new skill covers web.
9. **Versioning discipline**: a CHANGELOG with explicit notes that Human Processor Model guidance "does not override Apple HIG" (`CHANGELOG.md`, v1.1.1). Clear provenance.
10. **Clear licence**: MIT, so the material is reusable.

### 7. Weaknesses
- **No Liquid Glass, iOS 26, Icon Composer, SF Symbols 7 or iPhone Duo** in any Apple skill. The CHANGELOG has no entry after March 2026. The Apple skills describe the pre-2025 HIG.
- **Invented or unsourced rules** presented as HIG: 8 pt grid (iOS, macOS), 20 pt margins (macOS), 44 pt list rows (iOS), 250×150 pt cards (tvOS), visionOS list and tab sizes, watchOS timing, and a 50% statistic.
- **Stated as current HIG but contradicting it:** 3–5 tabs and "More tab after 5"; "never" splash screens; first-position Sign in with Apple.
- **Misquotes:** bold-text contrast threshold; watchOS minimum; tvOS side margin; WCAG 2.4.13 attributed to 2.2 AA; a disabled-text token that fails its own rule.
- **Overclaiming count:** README says "450+ rules". Rule counts across platforms are not comparable (different ID schemes), so this can't be checked, and the count is not a quality measure.
- **Duplication and bloat:** `web` repeats its content across `SKILL.md` and `rules/_sections.md`. The 36 KB iOS `SKILL.md` has many generic items ("Be clear and direct"-level advice).
- **Unverified platform claims:** iPadOS Stage Manager and Slide Over (`ipados/SKILL.md`). These do not appear in the corpus `designing-for-ipados.md` or `multitasking.md`. Not confirmed either way; they need checking before reuse.
- **Scope drift:** web and Android skills are not Apple HIG, and they add size without serving the Apple brief.

### 8. Tooling
- **No scripts, tests, evals, linters or refresh pipeline** in the repo. `metadata.json` and `CHANGELOG.md` are maintained by hand.
- **`Apple_HIG.pdf`** (2.4 MB, PDF 1.7) is included as the source, but the repo has no tool linking rules to the PDF. I did not extract its text, so I could not confirm which HIG edition it captures.
- **`README.md` says "Built by scraping"**, but no scraper is in the repo. Provenance of the rule text cannot be checked from the repo.
- Robustness: nothing to assess beyond manual review. Given the errors above, the lack of tests is the main risk.

### 9. Borrow list (ranked)
1. **Rule anatomy and stable IDs** (Correct/Incorrect pairs, impact tier, ID as in `visionos/rules/_sections.md`). Good for citable rules in the combined skill.
2. **Per-platform Evaluation Checklist and Anti-Patterns** (iOS `:991-1070`). Use as the quick-audit layer after the detailed review.
3. **Platform reference tables, but only sourced rows.** Keep visionOS 60 pt minimum targets, tvOS 29 pt body text and the tvOS 60/80 pt safe area (corrected). Drop the unsourced sizes.
4. **macOS keyboard and command rules** (`macos/SKILL.md:143`, `:468-500`, `:976`): stable command names, Escape/Return/Delete conventions.
5. **SwiftUI API snippets for symbols, search, share and location** (iOS `:654-719`, `:613-629`, `:931-938`, `:876-883`), verified against the current SDK before use.

Do **not** borrow the 8 pt grid, the list-row height, the 3–5 tab rule, the splash-screen ban, or the 50% statistic.

---

## Cross-repo comparison

| repo | best at | worst at | fidelity score 1–5 |
|---|---|---|---|
| dickwu/apple-design-skill | Verbatim, current-era HIG corpus (Liquid Glass, Duo, June and Sept 2026 changes); routing, severity rules, code-audit patterns, refresh script | Misses the 28 Oct 2026 Mac touch change; colour values lost; licence unclear; some invented numbers in the glass translation | 4 |
| ehmo/platform-design-skills | Platform breadth (six Apple platforms plus web); rule anatomy, checklists, anti-patterns; MIT licence | No Liquid Glass or 2025–26 changes; invented 8 pt grid, list heights and stats; tab count, splash and bold-contrast misquotes; no tooling | 2 |

## Scope and limits of this report
- **dickwu:** read in full: `SKILL.md`, `references/code-audit.md`, `references/cross-platform.md`, `AGENTS.md`. Read in large part: `references/hig/liquid-glass.md`, `references/heritage.md` (opening and principles), `references/hig-lookup.md` (first ~120 lines and the omitted-pages list), `scripts/pull-hig.mjs` (the CLI, crawl and omission logic; not every helper). The 124 `references/hig/` files were compared with the corpus by file set, by changelog dates, and by the specific claims in the tables. Individual page text was sampled, not read in full. `GEMINI.md` was read in part and `.cursorrules` was not read (it is the same size as `GEMINI.md`).
- **ehmo:** read in full: `skills/ios/SKILL.md`, `skills/ios/AGENTS.md`, `CHANGELOG.md`, `README.md`, `LICENSE`. The other Apple platform `SKILL.md` files (iPadOS, macOS, watchOS, visionOS, tvOS) and `skills/web/SKILL.md` were read by section and by grep. `skills/android` was outlined only.
- Scripts were read, not run. No repo code was executed.
- Not verified against the corpus: the WCAG 2.4.13 attribution (from my knowledge of WCAG, not the HIG); `UIDesignRequiresCompatibility`; App Store Guideline 4.9; archived editions in `heritage.md`; iPadOS Stage Manager and Slide Over claims; the ehmo `Apple_HIG.pdf` contents.
- No WebSearch or external sources were used.
