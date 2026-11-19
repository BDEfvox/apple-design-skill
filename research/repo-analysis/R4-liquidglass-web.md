# R4 — Liquid Glass and web Apple-style skills: repo analysis

Analyst: research sub-agent R4 · Date: 19 Nov 2026 · Brief: `research/repo-analysis/_BRIEF.md`
Repos are untrusted; nothing was executed. Corpus checked: `research/hig-corpus/` (materials, color, buttons, typography, accessibility, layout, sidebars, scroll-views, motion, sf-symbols, dark-mode, game-controls) and `research/wwdc-transcripts/B-*`.

Method notes
- Frontmatter descriptions are quoted in part (first clause, then "…") because the brief's 25-word quote cap is shorter than several of them. Full text is at the path given.
- "Unverified" means the claim is not in the corpus or the B- transcripts. It does not mean wrong.
- Coverage differs by repo. I read the core files in full and sampled the rest by grep; each section says which.

---

## Cross-check: Liquid Glass API names

Checked against `materials.md`, `color.md`, `buttons.md` and the B- transcripts. Used by the repos below.

| API name | In corpus or B- transcripts? | Where it appears in the repos | Note |
|---|---|---|---|
| `glassEffect(_:in:)` | Yes: `materials.md:177` links it; WWDC25 323 uses it on custom views | haider, Dimillian | Default shape is a capsule (WWDC25 323, line ~139) |
| `GlassEffectContainer` | Yes (WWDC25 323) | haider, Dimillian | Groups glass so elements share a sampling region |
| `glassEffectID` + `@Namespace` | Yes (WWDC25 323) | haider, Dimillian | Morph pattern |
| `.interactive()` (SwiftUI) / `isInteractive` (UIKit) | Yes (WWDC25 323, WWDC25 284) | haider, Dimillian | Transcript: "add the interactive modifier to the glass effect" on iOS |
| `backgroundExtensionEffect()` | Yes (`layout.md:25`) | haider | Name confirmed |
| `ToolbarSpacer(.flexible / .fixed)` | Yes (WWDC25 323) | haider | Confirmed |
| `tabBarMinimizeBehavior(.onScrollDown)` | Yes (WWDC25 323, WWDC25 284) | haider | Confirmed |
| `scrollEdgeEffectStyle` | Yes (WWDC25 323) | — | Not used by these repos |
| `sharedBackgroundVisibility` | Yes (WWDC25 323) | — | Not used |
| `UIGlassEffect`, `UIGlassContainerEffect` | Yes (WWDC25 284) | haider (platform note) | Confirmed |
| `cornerConfiguration`, `.containerConcentric` | Yes (WWDC26 289, AppKit) | — | Not used |
| `.glass()` / `.prominentGlass()` | Yes, but as **UIKit** `UIButtonConfiguration` (WWDC25 284, line 131) | haider, Dimillian as `.buttonStyle(.glass)` / `.buttonStyle(.glassProminent)` | The sources confirm the concept, not the SwiftUI spelling |
| `presentationBackground` advice ("consider removing that and let the new material shine") | Yes (WWDC25 323) | haider `SKILL.md:162` ("Do NOT add .presentationBackground()") | Supported by the transcript |
| `glassEffectUnion` | **Not in sources** | haider, Dimillian (`liquid-glass.md`) | Unverified |
| `scrollExtensionMode(.underSidebar)` | **Not in sources** | Dimillian `liquid-glass.md:225` | Unverified |
| `toolbar(removing: .title)` | **Not in sources** | haider | Unverified |
| `Glass.identity`, `.tint(.clear)` on macOS | **Not in sources** | haider (`SKILL.md:56`, `platform-specifics.md:116`) | Unverified |
| `safeAreaBar(edge:)` | **Not in sources** | Dimillian ui-patterns `top-bar.md:9` | Unverified |
| `matchedTransitionSource`, `navigationTransition(.zoom)` | Not in the B- set (one `navigationTransition` hit elsewhere) | Dimillian ui-patterns `matched-transitions.md:10,23` | Unverified; see bug below |
| `symbolEffect(.drawOn)` | `symbolEffect` appears in transcripts; `.drawOn` does not | haider `SKILL.md:215` | Unverified |

Corpus fact that matters most here: `materials.md:17` says "Don't use Liquid Glass in the content layer." Several repos break this (see stormaref and Dimillian).

---

## haider-nawaz/liquid-glass-skill  (84 stars, license MIT)

Path root: `plugins/liquid-glass/skills/liquid-glass/` for skill files (`README.md` is at the repo root).

Note: `README.md:72–74` says MIT, but the repo has no `LICENSE` file.

1. **What it is.** Native SwiftUI (iOS/iPadOS/macOS/watchOS/tvOS/visionOS 26). Mode: generate, migrate, and review. Size: `SKILL.md` ~940 words, plus 5 references (platform-specifics 824, migration-guide 1,018, pitfalls 1,056, api-reference 1,170, examples/landmarks-patterns 1,214), about 6.2k words in total, plus README and two manifests.

2. **Structure.** One `SKILL.md` with quick-start APIs, a migration workflow, pitfalls, and architecture notes. Each section ends with a pointer to a reference ("For detailed migration steps, see …"). Progressive disclosure is reasonable. `SKILL.md` restates some API content that `api-reference.md` also covers, so the two can drift. Not read in full: `migration-guide.md`, `api-reference.md`, most of `pitfalls-and-solutions.md`.

3. **Trigger description** (`SKILL.md:3`, truncated): "Build and migrate iOS, macOS, iPadOS, watchOS, tvOS, and visionOS apps with Apple's Liquid Glass design system (iOS 26+, macOS 26 Tahoe+). Use when creating new SwiftUI apps …" Good keyword coverage (`.glassEffect()`, `GlassEffectContainer`, `.buttonStyle(.glass)`).

4. **Workflow** (as the skill tells the agent to run it).
   - Quick start: pick the API (custom view glass, glass button, toolbar, tab bar, sheet, background extension).
   - Migration, existing apps: (1) compile with the Xcode 26 SDK; (2) remove custom toolbar backgrounds; (3) replace custom materials on navigation with glass; (4) wrap grouped glass in `GlassEffectContainer`; (5) add `backgroundExtensionEffect()` to hero images; (6) update SF Symbol variants; (7) test Reduced Transparency, Increased Contrast and Reduced Motion (`SKILL.md`, "Migration Workflow").
   - Pitfalls: each is a "Problem / Cause / Solution" entry with BAD/GOOD code.

5. **HIG fidelity.**
   - Matches:
     - "Never apply glass to content itself (lists, tables, media, text blocks)." (`SKILL.md:23`) matches `materials.md:17`.
     - `.clear` for media-rich backgrounds (`SKILL.md:~50–56`) matches `materials.md:21`.
     - `.interactive()` only for touch/pointer elements matches WWDC25 323 ("add the interactive modifier", iOS).
     - `tabBarMinimizeBehavior(.onScrollDown)` and `ToolbarSpacer` match WWDC25 323 and 284.
     - Advice to drop custom sheet backgrounds matches WWDC25 323 ("consider removing that and let the new material shine").
   - Errors and gaps:
     - `pitfalls-and-solutions.md:22` "Cause: Glass cannot sample other glass." This is a paraphrase of the container behaviour in WWDC25 323 ("share their sampling region"), not a source quote. Unverified as worded.
     - `pitfalls-and-solutions.md:192`: "each requiring 3 offscreen textures." No source; unverified.
     - `platform-specifics.md:116`: "Always apply `.tint(.clear)` to glass buttons on macOS." Stated as a rule with no source. Unverified.
     - `README.md:13`: "with tested solutions for known issues". The repo has no tests or evals, so this overstates.
   - Numeric claims: none in `SKILL.md` (no point sizes, hit targets or spacing). Nothing to score.
   - Rules presented as Apple's that are not in the HIG: the performance folklore (`pitfalls:192`) and the `.tint(.clear)` macOS rule.
   - Stale visuals: none. Everything is iOS 26-era.

6. **Unique strengths.**
   - The BAD/GOOD pitfall format, e.g. `pitfalls:175–176`: "// BAD - opacity doesn't trigger morph" next to conditional rendering. Concrete and easy to test. Worth borrowing.
   - The migration list (`SKILL.md`, "Migration Workflow") starts with "compile with the Xcode 26 SDK", which is correct: system components adopt glass automatically. Borrow this ordering.
   - Morph recipe (`SKILL.md` section 4) combining `@Namespace`, `glassEffectID` and `GlassEffectContainer` with a toggle button. Small and correct against WWDC25 323.
   - Platform notes that are specific and useful (macOS button tint; iOS interactive only).
   - Landmarks patterns file (`examples/landmarks-patterns.md`) is anchored to Apple's own sample (README:67–68 links it).

7. **Weaknesses.**
   - Almost no HIG content: no hit targets, type, colour rules or "when not to glass" beyond "never content".
   - Several API names are unverified in our sources (see table above).
   - "Tested" language with no tests (README:13, 47).
   - No Reduced Transparency guidance beyond a checklist word.
   - Refers to fetching the "latest Apple documentation" but gives no pinned version or date.

8. **Tooling.** None. No scripts, tests, evals or CI. Only `marketplace.json` and `plugin.json`. Nothing to assess for robustness.

9. **Borrow list** (ranked).
   1. Migration workflow ordering (Xcode 26 SDK first; then remove custom bars; then containers; then accessibility tests). Ours can cite it as the adoption path.
   2. BAD/GOOD pitfall format for the "looks right but isn't" cases (opacity vs conditional morph; hit testing with `contentShape`).
   3. Morph recipe (`glassEffectID` + container + `@Namespace`), with the `.buttonStyle(.glassProminent)` spelling flagged as unverified until checked against Xcode 26 docs.
   4. macOS platform notes, once verified.
   5. `#available` gating with a non-glass fallback. Dimillian's `SKILL.md:35` has the same rule; keep one copy.

---

## stormaref/LiquidGlassSkill  (20 stars, license MIT)

Path root: `plugins/liquid-glass/skills/liquid-glass/` for `SKILL.md`, `references/`, `assets/`; `README.md` is at the repo root.

1. **What it is.** Web: CSS tokens plus an Angular directive that does SVG-displacement refraction. Not Apple's API; it is a web imitation. Mode: generate and review (SKILL "Adding glass" and "Checklist"). Size: `SKILL.md` 974 words; `refraction.md` 1,096; `recipes.md` 734; `liquid-glass.css` 1,123; `liquid-glass.directive.ts` 1,935; `demo.html` 450; README 560. About 6.8k words plus a demo screenshot.

2. **Structure.** Good. `SKILL.md` holds the four rules, the tier table and a checklist. Detail is pushed to `refraction.md` (mechanism and porting) and `recipes.md`. The CSS and directive are real files that can be copied. Progressive disclosure is done well. Only the "four rules" section and the tier table were read closely; `recipes.md` was grep-sampled.

3. **Trigger description** (`SKILL.md:3`, truncated): "Liquid glass — Apple-style frosted, refracting surfaces. Use when the user asks for glassmorphism, frosted/translucent panels, cards, menus or a glass topbar; …" Note the explicit "cards" and "glassmorphism" triggers, which push the skill onto content cards.

4. **Workflow.**
   - Four rules (`SKILL.md:22–58`): (1) build a backdrop first; (2) the glass is colourless; (3) a child of a glass panel paints no surface; (4) refraction is progressive enhancement and cannot be feature-queried.
   - Pick a tier (`SKILL.md:60–70`): `liquid-glass-chip`, `liquid-glass` + directive, `liquid-glass-menu`, `liquid-glass--modal`.
   - Adding glass (`SKILL.md:73–80`): link CSS; set `data-theme` before paint; apply tiers; port directive if not Angular; run checklist.
   - Checklist (`SKILL.md:81` on).

5. **HIG fidelity.**
   - Matches:
     - Colourless glass: `liquid-glass.css:46–47`, "Colorless by design — the hue comes through the panel from the backdrop". Matches `color.md:57` ("By default, Liquid Glass has no inherent color").
     - Reduced motion is handled (`css:273–279`) and blur is not animated; matches `accessibility.md:170` ("Avoiding animating into and out of blurs").
   - Errors and gaps:
     - Glass on content cards. `SKILL.md:67` tier row: "cards, panels, topbars, circular controls, FABs" and `recipes.md:7` "### Card". `materials.md:17` says "Don't use Liquid Glass in the content layer." This is the most important error in this repo.
     - Hover lift on glass cards (`css:174–181`, `translateY(-2px)`). Not in the HIG; reinforces the card pattern.
     - No Reduced Transparency handling anywhere in the CSS (grep for `prefers-reduced-transparency` returns nothing). `dark-mode.md:17` tells you to test with Reduce Transparency on.
     - No `@supports` fallback for `backdrop-filter`. The fallback is `blur(3px) saturate(125%)` (`css:163`), which is weak; Safari gets almost no legibility help.
   - Rules not from the HIG:
     - Violet/pink/cyan ambient mesh (`css:75–77`), and the page background `#e8eaef`. These are a web aesthetic, not Apple's.
     - Timings `180ms` and `cubic-bezier(0.16, 1, 0.3, 1)` (`css:35–36`). Not Apple's. The skill does not claim they are.
   - Numeric claims: none attributed to Apple. 0 HIG numbers to spot-check.
   - Stale visuals: none (no pre-2025 claims), but the look is a glassmorphism look, not Liquid Glass.

6. **Unique strengths.**
   - Refraction pipeline written down as steps (`refraction.md`, "The pipeline": bake a displacement map into a canvas; SVG filter `feImage → feDisplacementMap → feGaussianBlur`; point `backdrop-filter` at it). Clear and portable.
   - Honest engine gating. `directive.ts:146–155` uses the UA brands to detect Chromium, with the comment that feature queries cannot tell (Safari "parses it and paints nothing", `SKILL.md` rule 4). This is the right call and is hard to learn.
   - Per-size cache with reference counting (`directive.ts:199–215`). Same-size cards share one filter.
   - Supersampled map and a cap on map size (`directive.ts:56–68`, `MAX_MAP_EDGE = 1400`). Avoids a huge data URL on large surfaces.
   - Tier system (`SKILL.md:60–70`): the menu and modal tiers trade transparency for readable labels. Good idea; borrow the logic, not the colours.
   - Attribution kept in the directive header (`directive.ts:4–9`, MIT of liquid-glass-js). The licence chain is correct.

7. **Weaknesses.**
   - Glass on cards, contrary to the HIG (above).
   - Invented palette and timings, presented as the look of Apple.
   - Chromium-only refraction; the other browsers get the blur fallback only.
   - No reduced-transparency or `@supports` fallback.
   - Duplicated dark tokens (`css:85–118` and `css:244–268`), acknowledged in the file header (`css:22–24`).

8. **Tooling.** None. No tests, lint or build. `demo.html` is a manual page. The directive is TypeScript that imports `@angular/core`, so it needs a build step not included. Not compiled here.

9. **Borrow list** (ranked).
   1. Refraction pipeline and formulas (`refraction.md`) for a web refraction option, with the Chromium-only caveat stated up front.
   2. Engine gating by UA brands rather than `@supports` (`directive.ts:146–155`).
   3. Menu and modal tiers for legibility over busy content (`SKILL.md:60–70`).
   4. Per-size filter cache with refcount (`directive.ts:199–215`).
   5. "A child of a glass panel paints no surface" (`SKILL.md:50–55`). Correct per `materials.md` ("Liquid Glass forms a distinct functional layer"). Keep, and do not borrow the card tier.

---

## xenitV1/liquid-glass-skill  (15 stars, license MIT)

Path root: repo root (`SKILL.md`, `assets/`, `references/`, `examples/`).

1. **What it is.** Web, with native routes. Frontmatter name is `apple-liquid-glass`. Ships `tokens.css` (HIG-derived colour, type and glass tokens), `refraction.js` (refraction for Chromium, with a cloned-source "mirror" mode for Safari and Firefox), three demo pages and screenshots. Mode: generate and review (a checklist, "Before you call it done"). Size: `SKILL.md` 3,170 words; references about 11.3k words across six files (materials 2,174, color 1,710, components 1,679, typography 1,353, platforms 1,357, motion-accessibility 1,036); `tokens.css` 2,278 words; `refraction.js` 2,115; examples about 6k; README 742.

2. **Structure.** Best of the set. `SKILL.md` gives rules with corpus quotes and points to a reference at the end of each section; the references hold the detail. A route table (`SKILL.md:25–31`) splits web from native. Known gaps are listed explicitly (`SKILL.md:369–381`). Not read in full: `color.md`, `materials.md`, `components.md`, `platforms.md`, `typography.md` (grep-sampled).

3. **Trigger description** (`SKILL.md:3–15`, truncated): "Apple's Liquid Glass design language (iOS 26 / macOS 26 HIG) made buildable on any platform: the content/chrome two-layer model, regular vs clear glass, real refraction …" Use-when list includes Apple-style phrases and "glassmorphism" and "frosted glass".

4. **Workflow.**
   - Route (`SKILL.md:25–31`): web/Electron/Tauri → tokens + refraction.js; iOS/macOS → system material; Android → Haze; Flutter → BackdropFilter; Windows/Linux → draw in-app.
   - Start from `tokens.css`; verify contrast and tap targets rather than pasting blindly (`SKILL.md:85–89`).
   - Apply the 13 non-negotiables (`SKILL.md:141–187`).
   - Run the "Before you call it done" checklist (`SKILL.md:326–348`).

5. **HIG fidelity.** The most accurate repo in this set, with some errors.
   - Checked against the corpus (matches):
     1. Two-layer model: `SKILL.md:55–57` quotes `materials.md:17` ("Don't use Liquid Glass in the content layer"). Exact match.
     2. Colour rationing quote (`SKILL.md:147–150`) matches `color.md:67` ("Apply color sparingly to the Liquid Glass material").
     3. iOS Large text ladder, all 11 styles (`SKILL.md:195–206`; `tokens.css:95–105`) match `typography.md` Large (Dynamic Type) table exactly.
     4. macOS body 13/16 and Large Title 26/32 (`SKILL.md:208–210`) match the macOS table in `typography.md`. "Headline is Bold" on macOS is also correct.
     5. Minimum text sizes: iOS 11 pt, macOS 10 pt (`SKILL.md:213`) match `typography.md:13–17`.
     6. Clear-glass dimming layer at 35% (`SKILL.md:267–268`) matches `materials.md:35`.
     7. Contrast minimums 4.5:1 up to 17 pt, 3:1 at 18 pt+ and bold (`SKILL.md:251–252`) match `accessibility.md:45–47`.
     8. System colours: all nine `--sys-*` light values in `tokens.css:47–55` match the `color.md` light column (e.g. `--sys-blue: #0088FF`, `--sys-indigo: #6155F5`, `--sys-pink: #FF2D55`). All nine dark values (`tokens.css:150–158`) match the dark column (e.g. `--sys-red: #FF4245`, `--sys-purple: #DB34F2`).
     9. Grey: `--ground: #F2F2F7` is systemGray6 light (`tokens.css:20`) and `--label-3: #8E8E93` is systemGray (`tokens.css:28`). Both match `color.md`.
     10. Tracking table (`SKILL.md:221–224`): "tightest around 19–20pt (≈ −0.45pt), then positive from about 24pt (+0.40pt at 29–34pt)". Matches the SF Pro tracking table in `typography.md` (17 pt −0.43; 19 −0.45; 20 −0.45; 24 +0.07; 29–34 +0.40; 80 0).
     11. Motion: "Apple names no universal easing curve" (`SKILL.md:300–307`). Consistent with `motion.md:63`, which says system easing is built in and cannot be customised. Good.
     12. Reduce Motion: no animating into or out of blurs (`SKILL.md:312–314`). Matches `accessibility.md:170`.
     13. Computed contrast: white on `#0088FF` is 3.52:1 (`tokens.css:39–41`, says ~3.5:1); `--label-3` on ground is 2.92:1 (`tokens.css:503`, says ~2.9:1). Both correct.
   - Errors and gaps:
     1. Hit targets: `SKILL.md:185` ("Hit targets are at least 44×44pt on iOS") matches `buttons.md:21` (hit region of at least 44×44 pt). The corpus is mixed on this point: `accessibility.md:106–108` lists 44 pt as the iOS default and 28 pt as the minimum. Not an error in the skill; noted for canonical-facts row 1.
     2. White text on the tint fails contrast for small text. `tokens.css:490–494` (`.side-row[aria-current]`) sets `color: var(--on-tint)` (white) on `background: var(--tint)` with 13 px, 600 weight text (`tokens.css:485`). That is 3.5:1, which fails the 4.5:1 rule for text under 17 pt. The file's own comment (`tokens.css:39–41`) warns about exactly this.
     3. Body size. `tokens.css:220` sets body to `var(--t-subhead)` (15 px). `SKILL.md:201` lists Body as 17/22. The token file and the skill disagree.
     4. "In Apple's figures it is close to opaque" (regular glass, `SKILL.md` Material section). Not checkable in the corpus, which gives no opacity values. Unverified.
     5. "Separators are 0.5px at ~12% opacity" (`SKILL.md:157–158`). Not in the corpus. Unverified.
     6. Reduced Transparency fallback (`tokens.css:525–535`). Apple's corpus only says to test legibility with Reduce Transparency on (`dark-mode.md:17`). The skill says so honestly (`SKILL.md:316–318`). Fine, but it is our design, not Apple's.
     7. Dark "ground" values (`tokens.css:131–132`, `#131316` and `#0B0B0D`) are not Apple's systemGray6 dark (`#1C1C1E`) or black base; the comments call them "base". Acceptable as a design choice; should not be presented as Apple.
     8. Provenance claim: "Browser behaviour of refraction.js checked in Chromium and Firefox on 2026-10-12" (`SKILL.md:365–366`). No tests or logs in the repo. Unverifiable from the repo.
     9. README says the script is "rim refraction for Chromium, safe no-op elsewhere" (`README.md:105`). The code and README body (`README.md:24–27`) describe a Safari/Firefox mirror mode. Inconsistent.
     10. Demo header `examples/glass-components.html:498` uses `data-refract` without `data-refract-source`, although `SKILL.md:125` says "Always give hero and demo glass a source." In Safari the header therefore gets blur only.
   - Numeric claims checked: 14 across the tables and checklist (items 1–13 in the matches list, plus the hit-target sentence). Errors: 3 (body size) and 2 (contrast, a rule the skill states, not a number). The hit-target sentence is correct against `buttons.md:21`.
   - Rules presented as Apple's that are not in the HIG: `cubic-bezier(0.22, 1, 0.36, 1)` and `(0.32, 0.72, 0, 1)` with 200–320 ms (`SKILL.md:303–307`). The skill labels these as its own choices, which is correct.
   - Stale visuals: none.

6. **Unique strengths.**
   - Known gaps list (`SKILL.md:369–381`): "do not fill these with invention". Lists the missing rim width, press-state pixels, toolbar height, and concentric-radius formula. Model for our skill's honesty.
   - Non-negotiables with direct corpus quotes (`SKILL.md:141–187`). Each one is traceable.
   - Token file with light/dark palettes, each light value traceable to the corpus (`tokens.css:16–124`).
   - Uneven rim primitive (`tokens.css:290–306`): a 1 px gradient ring with a mask, brightest top-left. This is how to get a bevel without a sticker border. The sheen (`tokens.css:275–288`) is the other half.
   - Mirror-mode refraction (`refraction.js:24–31`, `264–304`): clones the source element, bends the copy with a CSS filter, and keeps it aligned each frame. A real cross-browser answer, with its limits stated (the copy is a snapshot).
   - Fallback trio: `@supports` opaque fallback (`tokens.css:262–271`), Reduce Transparency (`tokens.css:525–535`), Reduce Motion (`tokens.css:537–545`). Separate queries for separate causes (`SKILL.md:343–346`).
   - Component patterns: inset grouped list with a hairline that starts past the thumbnail (`tokens.css:450–476`, `left: 86px`); segmented control (`tokens.css:422–446`); section titles in sentence case (`tokens.css:499–505`).
   - Final checklist (`SKILL.md:326–348`).

7. **Weaknesses.**
   - The white-on-tint contrast error and the body-size mismatch (above).
   - `refraction.js` cost: `buildMap` is per-pixel with `Math.pow` and has no size cap (`refraction.js:120–156`); the stormaref directive caps its map (`directive.ts:68`). Mirror mode runs `getBoundingClientRect` on every mirror element every frame (`refraction.js:324–335`), which thrashes layout on pages with many glass elements.
   - Some confident claims are not backed by anything in the repo (see items 4, 5, 8).
   - Native references (`platforms.md`) are short summaries, not full recipes.

8. **Tooling.** None: no scripts, tests, lint or CI. Demo pages and a `refresh()` API on `window.LiquidGlassRefraction` (`refraction.js:391`). The JS is a self-contained IIFE and is easy to test in isolation; no tests were included.

9. **Borrow list** (ranked).
   1. Non-negotiables with corpus quotes and the "Known gaps — do not fill these with invention" section (`SKILL.md:141–187`, `369–381`).
   2. HIG-verified colour and type tokens (`tokens.css:16–124`). Verified above; use as the basis for our token block, with the contrast and body-size issues fixed.
   3. Fallback trio with separate `@supports` and `prefers-reduced-transparency` queries (`tokens.css:262–271`, `525–535`).
   4. Mirror-mode refraction for Safari and Firefox (`refraction.js:264–304`), with the snapshot caveat, plus the size cap from stormaref.
   5. Rim-and-sheen primitive (`tokens.css:275–306`).

---

## Dimillian/Skills  (4031 stars overall, license MIT)

Scope: `swiftui-liquid-glass/` and `swiftui-ui-patterns/` only.

### swiftui-liquid-glass

Path root: `swiftui-liquid-glass/` (so `references/liquid-glass.md` is `swiftui-liquid-glass/references/liquid-glass.md`).

1. **What it is.** Native SwiftUI, iOS 26+. Mode: generate, refactor, and review. Size: `SKILL.md` 470 words; `references/liquid-glass.md` 908 words; `agents/openai.yaml`.

2. **Structure.** Compact. A decision tree (`SKILL.md:11–27`) routes between review, improve and implement. Reference is one file. Progressive disclosure is minimal and fine for this size.

3. **Trigger description** (`SKILL.md:3`): "Implement, review, or improve SwiftUI features using the iOS 26+ Liquid Glass API. Use when asked to adopt Liquid Glass in new SwiftUI UI, refactor an existing feature to Liquid Glass, or review Liquid Glass usage for correctness, performance, and design alignment."

4. **Workflow.** Pick path (review / improve / implement). Then Core Guidelines (`SKILL.md:29–35`), Review Checklist (`SKILL.md:37–43`: availability, composition, modifier order, interactivity, transitions, consistency), and an Implementation Checklist (`SKILL.md:45–51`).

5. **HIG fidelity.**
   - Matches:
     - `interactive()` only for elements that respond to touch (`SKILL.md:41`) matches the WWDC25 323 advice.
     - Morphing only when hierarchy changes with animation (`SKILL.md:27`) matches WWDC25 323 (`glassEffectID` on expanding badges).
     - `.buttonStyle(.glassProminent)` for "Confirm" (`SKILL.md:83–85`) matches `buttons.md:29` (prominent style for the most likely action).
     - Fallback for pre-26 systems (`SKILL.md:35`, `56–65`) uses `.ultraThinMaterial`, which corresponds to the standard materials in `materials.md:67`. Sensible.
   - Errors and gaps:
     - `SKILL.md:20`: "Identify target components for glass treatment (surfaces, chips, buttons, cards)." Surfaces and cards are content-layer. Contradicts `materials.md:17`. Error.
     - No rule against glass in the content layer. The review checklist does not include it.
     - No numeric HIG claims (hit targets, text sizes, spacing). Nothing to spot-check.
     - Unverified API names: `scrollExtensionMode(.underSidebar)` (`liquid-glass.md:225`), `glassEffectUnion` (`liquid-glass.md:111–125`), and the SwiftUI button-style spelling (see cross-check table).
   - Stale visuals: none.

6. **Unique strengths.**
   - Review checklist as six binary checks (`SKILL.md:37–43`). Easy for a reviewer to run.
   - `#available` gating with a non-glass fallback (`SKILL.md:56–66`).
   - Morph example (`liquid-glass.md:142–172`): `@Namespace`, `glassEffectID`, `GlassEffectContainer(spacing: 40.0)`, and a `withAnimation` toggle. Matches WWDC25 323.
   - Advice to apply glass after layout modifiers (`SKILL.md:32`).

7. **Weaknesses.** Thin on design. Contains the cards error. Says nothing about hit targets, type, colour, or Reduce Transparency. The "always seek guides" line (`liquid-glass.md:5`) defers to outside sources instead of stating rules.

8. **Tooling.** None.

9. **Borrow list** (ranked).
   1. Six-check review checklist format (`SKILL.md:37–43`).
   2. Morph recipe (`liquid-glass.md:142–172`).
   3. Availability fallback snippet (`SKILL.md:56–66`), with materials mapped to `materials.md:67`.
   4. Modifier-order rule (`SKILL.md:32`).

### swiftui-ui-patterns

Path root: `swiftui-ui-patterns/`.

Read: `SKILL.md` in full; `top-bar.md`, `matched-transitions.md` and `sheets.md` (in part); the other 27 reference files grep-sampled for numbers, anti-patterns and HIG-like claims.

1. **What it is.** SwiftUI code architecture and component patterns (navigation, sheets, state, async, lists, grids, previews, performance). Not a design skill. Mode: generate and refactor. Size: `SKILL.md` 1,029 words; 30 reference files, about 9.8k words.

2. **Structure.** Strong. `SKILL.md` gives a quick start (existing project vs new scaffold), general rules, a state-ownership table (`SKILL.md:41–54`), a cross-cutting reference list, anti-patterns, a six-step workflow, and an index (`components-index.md`). Each component reference has a fixed template: intent, minimal usage, pitfalls, performance, and paths to examples in the repo (`SKILL.md:85–89`). Good progressive disclosure.

3. **Trigger description** (`SKILL.md:3`, truncated): "Best practices and example-driven guidance for building SwiftUI views and components, including navigation hierarchies, custom view modifiers, and responsive layouts with stacks and grids. Use when creating or refactoring SwiftUI UI, …"

4. **Workflow** (`SKILL.md:74–81`): (1) define state, ownership and minimum OS; (2) decide dependencies (environment vs initialiser); (3) sketch hierarchy and presentation points, then "Build and verify no compiler errors before proceeding"; (4) async loading with `.task`; (5) previews and accessibility labels; (6) validate with a build, and "If the build fails: read the error message carefully". Step 3 and 6 assume an Xcode build is available to the agent.

5. **HIG fidelity.** Not a HIG repo, so fidelity is mostly N/A. What there is:
   - `top-bar.md:42` "Use `safeAreaBar` when available; it integrates better with the navigation bar." `safeAreaBar` is not in the sources. Unverified.
   - `top-bar.md:45–49` "Avoid heavy, opaque backgrounds that fight the navigation bar." Consistent with `scroll-views.md:34–40` (scroll edge effect; automatic style preferred).
   - `tabview.md:101`: `.tabPlacement(.pinned)` for "iOS 26 `.searchable` tab content". Not in sources. Unverified.
   - Numeric values in examples (`list.md:32` insets 12/16/6/16; `grids.md:17` min 120; `macos-settings.md:45` slider 9…96) are code examples, not HIG claims.
   - Numeric HIG claims: 0 to spot-check.

   **Likely issue, `matched-transitions.md:21–27`.** The source ID is derived from `selected`, which is nil until the tap that presents the sheet:
   ```swift
   ThumbnailView()
     .matchedTransitionSource(id: selected?.id ?? "", in: namespace)
   ```
   Each thumbnail should carry its own item ID (the file's own rule, line 12: "Keep IDs stable across view updates"). As written, every thumbnail's source ID is `""` until selection, and the zoom destination uses `item.id`. The example shows one thumbnail, but with several, each would derive its source ID from the same `selected` value, so the zoom cannot match each one. Likely issue; not run.

6. **Unique strengths.**
   - State-ownership table (`SKILL.md:41–54`): narrowest tool first; "Do not introduce a reference model when plain value state is enough."
   - Version-gating pair in `top-bar.md:7–30`: an iOS 26 path and an explicit fallback with `safeAreaInset` and a hidden toolbar background.
   - Workflow step 6 (`SKILL.md:81`) makes build and preview checks explicit and tells the agent what to do when they fail.
   - Per-component template (`SKILL.md:85–89`) and "Adding a new component reference" rules (`SKILL.md:91–95`).
   - Sheets guidance: prefer `sheet(item:)`, and sheets own their actions (`SKILL.md:38`).

7. **Weaknesses.** Not design. The matched-transitions issue. Unverified iOS 26 names. Long reference list (30 files) whose quality I did not check file by file. Repo-level scripts (`build_docs_index.py`, git hooks) are outside this skill.

8. **Tooling.** None inside the two skills (`agents/openai.yaml` only, display metadata). Repo-level scripts exist but belong to other skills.

9. **Borrow list** (ranked).
   1. Per-reference template and index routing (`SKILL.md:85–95`). Useful for our skill's own structure.
   2. Version-gating pattern for new APIs (`top-bar.md`), with the fallback written out.
   3. Workflow step 6, the build-and-preview loop with "If the build fails" instructions (`SKILL.md:81`).
   4. Sheet rules (`sheets.md`, `SKILL.md:38`).
   5. State-ownership table (`SKILL.md:41–54`). Low priority for a design skill, but cheap to include.

---

## chaos-xxl/apple-design-skill  (26 stars, license MIT)

Path root: repo root (`prompts/`, `CLAUDE.md`, `tests/`, `examples/`).

1. **What it is.** Web frontend generator (HTML/CSS, optional Tailwind) built to imitate apple.com marketing pages. No Swift, no HIG use, no Liquid Glass. Mode: generate only. Size: six prompt modules totalling about 11.5k words (main 1,296; design-tokens 1,296; typography 1,679; copywriting 1,957; layout-patterns 2,624; image-curation 2,665); a condensed self-contained `CLAUDE.md` (2,438 words); three examples (prompt plus output); tests (`tests/helpers/parser.ts`, `parser.test.ts`); README 860; CHANGELOG 135.

2. **Structure.** Clear entry point (`prompts/main.md`) with a decision table (`main.md:65–73`), a loading order (`main.md:75–85`) and a responsibility table (`main.md:158–170`). The module split is good. `CLAUDE.md` duplicates the modules in condensed form; I did not check it against them, so drift is possible. Grep-only: copywriting, layout-patterns, image-curation.

3. **Trigger description.** No frontmatter. The closest is `manifest.json`: "AI Skill for generating Apple-style frontend UI code." Triggers are whatever the host uses; the README gives sample prompts (README:45–60).

4. **Workflow.**
   - Onboarding: one round of three questions (purpose, sections, tone) before code, unless the request is already detailed (`main.md:39–59`).
   - Map answers to modules (`main.md:49–53`).
   - Load modules in order: tokens → typography → copywriting → images → layout (`main.md:77–83`).
   - Output HTML with CSS custom properties; Tailwind on request; rules (`main.md:144–150`).

5. **HIG fidelity.** Largely not HIG. Scored on the numbers below.
   - Matches:
     1. Body text 17 px (`typography.md:160`). Matches the iOS default body size (`typography.md` Large table).
     2. Caption 12 px (`typography.md:165`). Matches Caption 1 at Large (12).
     3. Accent blue used sparingly (`main.md:28`: "Use accent blue (#0066CC) sparingly") is consistent with `color.md:67`'s spirit.
   - Errors and conflicts:
     1. Blue `#0066CC` (`design-tokens.md:29`) is the older apple.com link blue, not the HIG system blue (`#0088FF` in `color.md`). Stale.
     2. Breakpoints 734/1068/1440 (`design-tokens.md:262–264`; `main.md:31`: "matching Apple's own responsive grid"). No source in the corpus. Presented as Apple's grid. Unsourced attribution.
     3. Display tracking `--apple-tracking-en-title: -0.015em` (`design-tokens.md:216`; `typography.md:199–206`). The HIG SF Pro table is positive at 24–35 pt (for example +0.38 pt at 28 pt). Contradicts the direction the corpus gives at those sizes.
     4. Gradient text in purple/pink/blue/green (`design-tokens.md:170–179`) conflicts with `color.md:67` ("Apply color sparingly"). Presented as something "Apple frequently uses" (`design-tokens.md:165`); not in the corpus.
     5. CJK tracking `+0.04em` (`design-tokens.md:213`) and CJK weight 900 (`design-tokens.md:89`; `typography.md:239`, "Apple's Chinese site uses very heavy weights for impact"). Not in the corpus. Unverified attribution.
     6. Section gaps 80–120 px and content width 980–1,200 px (`main.md:26, 30`). Not HIG; presented as Apple's rules.
     7. Radii 18 px (cards) and 980 px (pills) (`design-tokens.md:114–119`). Not HIG.
     8. Hero headline 48–80 px (`main.md:27`; `typography.md:149–152`). Not HIG.
     9. No accessibility or contrast rule anywhere in the modules (grep for "contrast", "44", "accessib" finds only unrelated hits). Gap against `accessibility.md:45–47` and the 44 pt control rule.
     10. No Liquid Glass. Grep for "glass" in the repo returns nothing. The skill predates the Liquid Glass design language the corpus describes as current.
   - Numeric claims checked: 12 (6 matches or consistent, 6 errors or unsourced). Score 1.

6. **Unique strengths.**
   - Language-aware font stacks and CJK detection (`typography.md:279–295`): detects zh-CN, zh-TW, ja, ko, en from the prompt and character ranges. The only repo here that handles more than one script. Borrow the detection logic.
   - Responsibility table (`main.md:158–170`): says plainly what the skill does not do (no network calls, no API calls). Good for a skill with image search suggestions.
   - Token-extraction helpers (`tests/helpers/parser.ts`): pull `--var: value;` pairs from fenced CSS blocks and parse fenced JSON. This is a ready base for a validator that checks token blocks in our skill against the corpus values.
   - Image curation tests (`image-curation.md:13–23`): five visual tests, "Reject any image that fails even one." Good checklist format, not HIG.
   - One-round onboarding questions (`main.md:39–59`). Pattern worth considering for our interview step.

7. **Weaknesses.**
   - Stale colour, no Liquid Glass, invented breakpoints and tracking direction (above).
   - Tests overclaim. `CHANGELOG.md:19` says "Property-based and unit tests for prompt content validation". Only `parser.test.ts` exists and it tests the parser helpers, not the prompts.
   - Examples break the skill's own rule. `main.md:146` says "Always use CSS custom properties for token values", but `examples/pricing-page/output.html` hard-codes `letter-spacing: 0.05em`.
   - Hotlinked Unsplash images in examples (`examples/feature-showcase/output.html`), while `main.md:174` says the skill "does not make network requests". The rule that generated pages "MUST include real photographs" (`image-curation.md:364`) pushes the output towards external images.
   - Heavy duplication (`CLAUDE.md` plus modules).

8. **Tooling.** Vitest and fast-check are configured (`package.json`, `vitest.config.ts`, `tests/**/*.test.ts`), and `tsconfig` is present. Tests are unit tests of the parser only. The parser is regex-based, so robustness is fine for its job but it validates nothing about content. No CI config in the repo.

9. **Borrow list** (ranked).
   1. Token-extraction parser (`tests/helpers/parser.ts`) as the start of a token validator against corpus values.
   2. Font-stack and CJK detection logic (`typography.md:279–295`), with the weight claims dropped unless sourced.
   3. Responsibility-boundary table (`main.md:158–170`).
   4. One-round onboarding questions (`main.md:39–59`).
   5. Five-test image checklist (`image-curation.md:13–23`), if imagery becomes part of scope.

---

## SudewaJay/apple-design-skill  (12 stars, license MIT)

Path root: `apple-design/` for skill files (so `hig-foundations.md` is `apple-design/references/hig-foundations.md`).

1. **What it is.** Covers app UI (HIG + Liquid Glass) for iOS/iPadOS/macOS, marketing and landing pages in the apple.com style, and Figma guidance. Mode: generate and review ("Quality bar — self-check"). Size: `SKILL.md` 902 words; `hig-foundations.md` 1,232; `hig-components.md` 1,030; `hig-patterns.md` 819; `code-implementation.md` 907; `marketing-pages.md` 614; `figma-workflow.md` 690; total about 6.2k words, plus a packaged `release/apple-design.skill` zip and README (543).

2. **Structure.** Good routing. `SKILL.md` has a deliverable→reference table (`SKILL.md:21–27`) and a mixed-request rule (`SKILL.md:29`). Read in full: `SKILL.md`, `hig-foundations.md`, `code-implementation.md`, `marketing-pages.md`. Grep-only: `hig-components.md`, `hig-patterns.md`, `figma-workflow.md`. The release zip's `SKILL.md`, `hig-foundations.md` and `code-implementation.md` are byte-identical to the source files I checked.

3. **Trigger description** (`SKILL.md:3`, truncated): "Apply Apple's current design language (Human Interface Guidelines + Liquid Glass, mid-2026) to any UI work — app interfaces in the iOS/iPadOS/macOS style, and marketing/landing pages in the Apple.com style …" Broad, with good synonyms ("Cupertino", "frosted glass", "floating tab bars").

4. **Workflow.**
   - Route by deliverable (`SKILL.md:21–27`).
   - Apply core philosophy (`SKILL.md:33–41`).
   - Font strategy (`SKILL.md:43–50`).
   - Quality bar, eight questions (`SKILL.md:52–61`), ending "Would a casual observer accept a screenshot of this as an Apple app / apple.com?"
   - Brand conflict: keep structure, swap only the tint, and say so (`SKILL.md:63`).

5. **HIG fidelity.** The best numeric record of the non-Apple repos. Most values match the corpus. Several do not.
   - Verified matches (corpus):
     1. System tints, light and dark, all 11 (`hig-foundations.md:34–44`) match `color.md`, e.g. Blue `#0088ff` / `#0091ff`; Cyan dark `#3cd3fe` (60,211,254); Mint light `#00c8b3`.
     2. Grey ladder, all 11 (`hig-foundations.md:47`) match `color.md` systemGray 2–6 light and dark.
     3. iOS Large type table (`hig-foundations.md:59–69`) matches `typography.md`.
     4. macOS type table (`hig-foundations.md:71`) matches the macOS table in `typography.md`.
     5. Minimum text sizes (`hig-foundations.md:73`) match `typography.md:13–18`, including tvOS 23/29 and visionOS 12/17.
     6. Control sizes (`hig-foundations.md:104`) match `accessibility.md:106–112` exactly (iOS 44/28; macOS 28/20; tvOS 66/56; visionOS 60/28; watchOS 44/28).
     7. tvOS safe area 60 pt top/bottom, 80 pt sides (`hig-foundations.md:84`) matches `layout.md:101`.
     8. SF Symbols: nine weights and three scales (`hig-foundations.md:88`) match `sf-symbols.md:81–83`.
     9. Scroll edge effect styles automatic, soft, hard (`hig-foundations.md:17`) match `scroll-views.md:34–40`.
     10. Four standard materials (`SKILL.md`, `hig-foundations.md:15`) match `materials.md:67`.
     11. Clear glass dimming at 35% (`hig-foundations.md:11`; `code-implementation.md:67–68`) matches `materials.md:35`.
     12. Contrast rules 4.5:1 and 3:1 (`hig-foundations.md:106`) match `accessibility.md:45–47`.
     13. Reduce Motion: replace zooms and z-depth with fades, and blurs (`hig-foundations.md:100`) match `accessibility.md:168–170`.
   - Errors:
     1. Tracking, `SKILL.md:50`: "~`-0.003em` at 17px → `-0.015em` at 48px → `-0.022em` at 80px+". The corpus tracking table gives −0.026em at 17 pt, +0.35 pt (+8/1000 em) at 48 pt, and 0 at 80 pt. All three values are wrong, and the direction is reversed at 48 pt.
     2. Tracking in code, `code-implementation.md:47–49`: `h1.hero … letter-spacing: -.022em` at 48–96 px; `h2.section … -.015em` at 32–56 px; `p.subhead … letter-spacing: .011em` at 21 px. Corpus at 21 pt is −0.018em, so the `+.011em` contradicts the table; the hero and section values contradict the positive tracking the table gives at 28–48 pt.
     3. Hit targets, `SKILL.md:57`: "Are hit targets ≥ 44×44pt (28×28 macOS)". The 44 pt figure matches `buttons.md:21`. The "(28×28 macOS)" part is the macOS *default* control size (`accessibility.md:109`), not a minimum (macOS minimum is 20×20), so the parenthesis mixes default and minimum. Imprecise rather than wrong.
     4. "Spacing on a 4/8 grid (4, 8, 12, 16, 20, 24, 32)" (`hig-foundations.md:77`; `figma-workflow.md:56`). No such rule in the corpus. Canonical fact #6 flags exactly this as invented.
     5. Screen margins 16 pt (iPhone) and 20 pt (large phones/iPad) (`hig-foundations.md:77`). Not in the corpus. Unverified.
     6. Device reference frames iPhone 17 Pro 402×874, 17 Pro Max 440×956, iPhone 16 393×852, iPad Pro 834×1210 (`hig-foundations.md:83`). Not in the corpus. Unverified; these look like device specs, not HIG.
     7. Component specs: grabber 36×5 pt (`hig-components.md:50`), settings icon 29×29 pt (`hig-components.md:43`), inset group radius 10 pt (`hig-components.md:41`), toggle 51×31 px (`code-implementation.md:121`). None appear in the corpus. Unverified, presented as HIG values.
     8. "Springs over duration curves" and `--ease-apple: cubic-bezier(0.28, 0.11, 0.32, 1)` (`code-implementation.md:27, 155`), "0.3–0.4s" (`:125`), Framer spring `stiffness:340, damping:30` (`:125`). Not HIG; `motion.md:63` says system easing is built in and cannot be customised. The code presents these as "defaults", which is fair, but the file is a web approximation of a curve Apple does not publish.
     9. Glass recipe (`code-implementation.md:57–66`) gives a dark value only in a comment (`/* dark mode: rgba(30,30,32,.55) */`), with no dark rule, no `@supports` fallback (`:59–60`) and no Reduce Transparency fallback. Not HIG; a completeness gap.
     10. Marketing nav bar `rgba(251,251,253,0.8)` with `blur(20px)` (`marketing-pages.md:58`) is the pre-Liquid-Glass look. The file offers a glass capsule alternative (`:61`), so the choice is left open.
     11. Hairline rule. `SKILL.md:17` says "never a hard hairline by default". `marketing-pages.md:60` says "Hairline bottom border only after scroll begins." Not a clear contradiction, but inconsistent guidance on the same element.
     12. SF licence claim (`SKILL.md:45–46`): "licensed for Apple-platform design and development only". A legal assertion not in the corpus. Unverified; should be checked before we repeat it.
   - Numeric claims checked: 13 matches listed plus 12 errors or unverified items above. Score 3 (most numbers verified; tracking, grid and hit-target errors are significant).
   - Rules presented as Apple's that are not in the HIG: 4/8 grid (item 4), margins (5), device frames (6), component specs (7), easing and springs (8).
   - Stale visuals: the marketing nav recipe (item 10) and the apple.com-style gradient headline (`marketing-pages.md:31`).

6. **Unique strengths.**
   - Accurate reference tables for colour, grey, type, minimums and control sizes (`hig-foundations.md`), which I verified line by line against the corpus. The most reusable numbers in this set.
   - Semantic colour tokens with light/dark pairs (`code-implementation.md:8–35`): `label`, `label-2`, `bg-grouped`, `bg-grouped-cell`. Matches the semantic approach of `color.md`.
   - Routing table and mixed-request rule (`SKILL.md:21–29`).
   - Eight-point quality bar (`SKILL.md:52–61`), with a concrete screenshot test at item 8.
   - Brand-conflict rule (`SKILL.md:63`): swap only the tint and say so. Good.
   - Grouped-list recipe (`code-implementation.md:110–121`) with a 44 px row minimum and a separator inset to the left (`margin-left:16px`, though the skill's own `hig-components.md:41` says inset to text alignment).
   - Reduce Motion gate in the code (`code-implementation.md:136–142`).

7. **Weaknesses.**
   - Tracking errors across three files; the numbers are the most likely to be copied.
   - "4/8 grid", margins and device frames presented as HIG.
   - Invented easing and spring values.
   - Glass recipe without dark, `@supports` or Reduce Transparency handling.
   - Grouped list separator starts at `margin-left:16px` (`code-implementation.md:115`), but the skill's own `hig-components.md:41` says separators inset to text alignment. The 16 px inset puts the hairline under the icon column. Internal inconsistency, not an Apple rule.
   - Release zip duplicates the sources. Currently identical, so no drift yet, but nothing keeps it in sync.

8. **Tooling.** None. No scripts, tests, lint or CI. The release `.skill` is a plain zip of the references.

9. **Borrow list** (ranked).
   1. Verified colour, grey, type and control-size tables (`hig-foundations.md:32–104`). Check against the corpus again before use, since the tracking errors show drift.
   2. Routing table and mixed-request rule (`SKILL.md:21–29`).
   3. Eight-point quality bar (`SKILL.md:52–61`).
   4. Semantic token structure (`code-implementation.md:8–35`) with dark variants.
   5. Brand-conflict rule (`SKILL.md:63`).

---

## Notes on canonical-facts.md (found while checking)

- **Row 1 (hit region): confirmed.** `buttons.md:21` says a hit region of at least 44×44 pt (60×60 pt in visionOS). The corpus is mixed, though: `accessibility.md:106–108` lists 44 pt as the iOS *default* control size and 28 pt as the *minimum*, and `game-controls.md:26` gives 44 pt for frequent controls. Suggest row 1 quotes both, so repos are not marked wrong for picking one.
- **Row 6 (no 8 pt grid).** Confirmed. SudewaJay states a 4/8 grid as HIG (`hig-foundations.md:77`).
- Rows 2–5, 7–16: not re-checked here beyond the figures in this report. Row 5 (system colours, iOS 26+ values) matches `color.md` for every colour I compared (light and dark).

---

## Cross-repo comparison

| Repo | Best at | Worst at | Fidelity (1–5) |
|---|---|---|---|
| haider-nawaz/liquid-glass-skill | Concrete SwiftUI migration path and BAD/GOOD pitfalls; API names mostly confirmed by WWDC25 | No HIG content; unverified API spellings; "tested" claims with no tests | 3 |
| stormaref/LiquidGlassSkill | Refraction pipeline, engine gating, filter cache, menu/modal legibility tiers | Glass on cards (contrary to `materials.md:17`); invented palette; no reduced-transparency or `@supports` fallback | 2 |
| xenitV1/liquid-glass-skill | Corpus-traceable colour, type and tracking tokens; honest "known gaps"; mirror-mode refraction for Safari/Firefox | White-on-tint small text fails 4.5:1; body size mismatch; some unsourced claims | 4 |
| Dimillian/Skills (swiftui-liquid-glass + swiftui-ui-patterns) | Compact review checklist; morph recipe; state-ownership table and component-template structure | Glass targeted at "cards"; matched-transition source-ID issue (likely); unverified iOS 26 names; not a design skill | 3 |
| chaos-xxl/apple-design-skill | Multi-script font stacks with CJK detection; token-extraction parser that can seed a validator | apple.com-marketing look; stale `#0066CC`; no Liquid Glass; invented breakpoints; tracking direction contradicts corpus; tests overclaimed | 1 |
| SudewaJay/apple-design-skill | Most accurate numeric tables (tints, greys, type, minimums, control sizes) and clean routing | Tracking values wrong at 17/48/80 pt; "4/8 grid" and margins as HIG; invented easing; glass recipe without dark or fallbacks | 3 |
