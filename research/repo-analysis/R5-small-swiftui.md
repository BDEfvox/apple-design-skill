# R5 — Small Apple-design skills and SwiftUI skills

Research sub-agent report. Six repos: four "Apple HIG / design" skills (web, macOS, SwiftUI visual design) and two SwiftUI engineering skills (twostraws, AvdLee).

**Method and coverage.** Repos were read from the scratchpad clones (untrusted; nothing executed). Nothing was run and no subagents were used. HIG checks were made against `hig-corpus/` and `canonical-facts.md`. Where a repo's claim has no counterpart in the corpus, it is marked **unverified**, not wrong. Parts I did not read in full are listed per repo under *Coverage*. Frontmatter `description`s are quoted in full because item 3 asks for verbatim text; they run past the 25-word quote limit.

Paths are relative to each repo root. Line numbers are from the files as cloned.

---

## naplesblue/apple-design-skill  (292 stars, license MIT)

**Coverage:** read in full: `SKILL.md`, `design-system.md`, `app.md` (sections 0–3 and grep of the rest). Grepped: `tokens.css`, `components.md`, `motion.md`. Not read: `patterns.md`, `checklist.md`, `review.md`, `icons.md`, `reference.html`, `examples/*`, `README*`.

1. **What it is.** A framework-free web design system ("Apple Liquid Glass" aesthetic) for HTML/CSS: tokens, components, page recipes, a phone-shell spec (`app.md`), motion, icons, and a review mode. Target: web, plus iOS-style app screens inside a device frame. Mode: **generate and review** (`review.md`). Size: 14 text files, about 14.5k words including examples; `SKILL.md` ≈1,420 words, `design-system.md` ≈1,430, `app.md` ≈1,330.

2. **Structure.** `SKILL.md` is a router. It has a "Two modes" section (Build / Review), a numbered Build workflow of eight steps, each with a read-when condition (e.g. step 5: "If it's an App / iOS screen … read `app.md`"; step 6: interactive layers → `motion.md`). Progressive disclosure is done well: heavy files load only for the case that needs them. A visual ground truth (`reference.html`, "check against reference.html") and a gate checklist close the loop.

3. **Trigger description (verbatim):**
   > Build Apple-grade web UI — the "macOS Liquid Glass" aesthetic. Use when designing or building any page, component, or interface that should feel like the latest Apple (apple.com / Apple Newsroom / macOS): light grey-white ground, unified white surfaces with hairline dividers, restrained typography with negative tracking, frosted glass used only where layers overlap, and color reserved for accent. Covers fluid motion for interactive layers (springs, interruptibility, reduced-motion). Portable across projects (any stack) — ships tokens, copy-paste components, line icons, a reference page, and a self-check. Trigger on "Apple style", "liquid glass", "make it look like apple.com", "clean Apple UI", "苹果风", "液态玻璃".

4. **Workflow (Build mode, `SKILL.md:38–47`).** 1 Read `design-system.md`. 2 Drop in `tokens.css`. 3 Pick a page recipe from `patterns.md` and run its decision trees. 4 Compose from `components.md`. 5 For iOS screens, read `app.md` (and `icons.md`). 6 For dialogs/sheets/popovers, read `motion.md`. 7 Check against `reference.html`. 8 Run `checklist.md`. Review mode (`SKILL.md:36`): find the real visual surface → score against the system → prioritised findings → fix toward tokens.

5. **HIG fidelity.**

   *Matches*
   - `design-system.md:83` — "controls need ≥44px **hit area** even when the visual is smaller." Matches `buttons.md:21` (hit region ≥44×44 pt).
   - `SKILL.md:20` — "frosted glass used only where layers truly overlap." Consistent with `materials.md:17` ("Don't use Liquid Glass in the content layer") and canonical #8.
   - `app.md:57` — large title at 34 px. Matches the Large Title default (34/41) in `typography.md`, Large (default) table.

   *Errors and unsupported claims*
   - `design-system.md:32` — "Apple blue (action/link/focus) `#0071e3`". This is a web-page blue, not a HIG system colour. HIG Blue is 0,136,255 (`color.md:203`; canonical #5).
   - `SKILL.md:1–3` / `design-system.md:2` — names the skill "apple-liquid-glass" and calls `backdrop-filter: saturate(180%) blur(20px)` "liquid glass" (`design-system.md:89–93`). Canonical fact #8 lists "glassmorphism = Liquid Glass" as a stale/wrong version. HIG Liquid Glass is a system material with its own rules (`materials.md:11–19`), not a CSS blur recipe.
   - `design-system.md:72` — radius tiers `999 / 6 / 12 / 16 / 18 / 22 / 26 px`, with the note "don't invent in-between". No HIG basis; invented.
   - `design-system.md:62` — "**Iron rules:** … long body line-height ≥ 1.85". Presented as a rule; not HIG. Web typography choice.
   - `design-system.md:85` — container `720/1080 px`, section gap `clamp(34px,6vw,56px)`. Web layout values, not HIG.
   - `app.md:18` — "tab bar 49 content + 34 safe = 83". Not in the corpus. The only tab-bar height in `tab-bars.md:82` is tvOS (68 pt). Also, tab bars and sidebars are Liquid Glass navigation elements (`layout.md:23`, `materials.md:15`), so this flat translucent bar is pre-Liquid Glass chrome. **Unverified; likely stale.**
   - `app.md:9–14` — device frame: screen 393×852 (matches the 393×852 device row in `widgets.md:395`), Dynamic Island 125×37, status 59. The island and status values are not in the corpus. **Partly unverified.**

   *Numeric spot-checks (10)*
   | # | Claim (file:line) | Corpus | Result |
   |---|---|---|---|
   | 1 | 44 px hit area (`design-system.md:83`) | `buttons.md:21`, 44×44 pt | ✅ match |
   | 2 | Large Title 34 px (`app.md:57`) | `typography.md`, Large (default) 34/41 | ✅ match |
   | 3 | Device screen 393×852 (`app.md:12`) | `widgets.md:395` device row | ✅ match (device size, not an HIG rule) |
   | 4 | Accent `#0071e3` (`design-system.md:32`) | `color.md:203` Blue 0,136,255 | ❌ not HIG |
   | 5 | Dynamic Island 125×37 (`app.md:14`) | none | ❓ unverified |
   | 6 | Tab bar 49 + 34 = 83 (`app.md:18`) | none for iOS (tvOS 68 pt only) | ❓ unverified, likely stale |
   | 7 | Radius tiers 6/12/16/18/22/26 (`design-system.md:72`) | none | ❌ invented |
   | 8 | Line-height ≥ 1.85 "iron rule" (`design-system.md:62`) | none | ❌ invented as rule |
   | 9 | Glass `blur(20px) saturate(180%)` (`design-system.md:89–93`) | none (no blur values in HIG corpus) | ❓ unverified; not HIG Liquid Glass |
   | 10 | Container 720/1080 px (`design-system.md:85`) | none | ❌ web-only; not HIG |

6. **Unique strengths.**
   - **Visual ground truth + gate.** `SKILL.md:46–47` and `:62–71` make the output check against a rendered `reference.html` and a short self-check before "done". Worth borrowing as our regression anchor.
   - **Scroll-edge hairline rule.** `design-system.md:112–116`: show the nav hairline only after content scrolls beneath it (`.scrolled` class). Matches the scroll-edge effect in `scroll-views.md:34`, and the HIG reason is clear.
   - **Hit-area vs visual-size rule.** `design-system.md:83`: a 26 px visual toggle still needs a 44 px hit box. Clean and correct.
   - **Wayfinding / feedback / forgiveness foundations.** `SKILL.md:25–31`: "every screen answers four questions", "easy undo beats confirmation dialogs". Good HIG-derived content for the generic layer.
   - **Device-shell pitfalls.** `app.md:52` (home indicator above sheets at z-index 80, "a common hand-roll bug") and `app.md:57` (static 34 px title "reads as web page in a phone"). Useful, specific failure modes.

7. **Weaknesses.**
   - Conflates HIG Liquid Glass with CSS blur (see §5). The name and the glass recipe would mislead a reader who expects the system material.
   - Many invented "iron rules" (radius tiers, 1.85 line-height, 720/1080) carry the same weight as HIG facts.
   - Pre-Liquid Glass chrome values for iOS (tab bar 49, device chrome).
   - Accent colour is apple.com's web blue, not the system colour.
   - Web-only; no SwiftUI or native mapping beyond the "Portable" note at `SKILL.md:49`.

8. **Tooling.** None. The clone has no scripts, tests, CI or evals. `reference.html`, `examples/*.html` and `examples/screenshots/*.png` are the only visual fixtures, checked by eye. `tokens.css` is the single source for values. Robustness: not applicable.

9. **Borrow list (ranked).**
   1. The **ground-truth reference page plus gate checklist** pattern (`SKILL.md:46–47`, `:62–71`).
   2. **Scroll-edge hairline** and **hit-area vs visual** rules (`design-system.md:83`, `:112–116`), both HIG-aligned.
   3. **Four wayfinding questions** and feedback/forgiveness foundations (`SKILL.md:25–31`).
   4. **Device-shell hand-roll pitfalls** (`app.md:52`, `:57`), after verifying the device values.
   5. Do **not** borrow the glass recipe, radius tiers, or accent colour as HIG.

---

## axiaoge2/Apple-Hig-Designer  (232 stars, license MIT)

**Coverage:** read in full: `SKILL.md`. Read: `REFERENCE.md` headings and the Tab Bar / Bottom Sheet sections; grepped for `@media`, `backdrop`, `49px`, `sheet`. Not read: `resources/components.jsx`, `resources/design-tokens.css`, `resources/ui-patterns.md` (headings only), `README*`.

1. **What it is.** A web/HTML-CSS and React (JSX) skill that imitates Apple HIG and iOS/macOS styling: tokens, component CSS, a long pattern reference, and JSX components. Target: web (with iOS and macOS styling). Mode: **generate**. Size: `SKILL.md` ≈1,610 words (445 lines); `REFERENCE.md` ≈3,330 words (1,792 lines); `resources/ui-patterns.md` ≈2,340; `components.jsx` ≈2,220; `design-tokens.css` ≈2,090. Total ≈12.4k words.

2. **Structure.** `SKILL.md` is self-contained: it carries full token blocks and component specs inline, then links to `REFERENCE.md` and `resources/` in a final list (`SKILL.md:431–435`). Progressive disclosure is partial: the same token values appear both in `SKILL.md` (e.g. lines 93–163) and in `resources/design-tokens.css`, which invites drift. The skill has no ordered workflow.

3. **Trigger description (verbatim):**
   > Design Apple-style iOS/macOS interfaces following Human Interface Guidelines. Creates HIG-compliant components with SF Symbols, San Francisco typography, and proper accessibility. Supports optional modern effects. Use when designing Apple-style UI, iOS/macOS interfaces, HIG-compliant components, or implementing design system specifications.

4. **Workflow.** None as steps. The closest is the output contract at `SKILL.md:369–383` ("always include": complete runnable code; light/dark via custom properties; design rationale; responsive breakpoints; accessibility attributes), then a best-practices checklist at `SKILL.md:413–425`.

5. **HIG fidelity.**

   *Matches*
   - `SKILL.md:212` — primary button `min-height: 44px`; `SKILL.md:420` — touch targets 44×44 pt. Matches `buttons.md:21`.
   - `SKILL.md:185` — visionOS "Minimum 60 points tap area". Matches `buttons.md:21`.
   - `SKILL.md:73–82` — Dynamic Type sizes for Caption 2 11, Caption 1 12, Footnote 13, Subhead 15, Body 17, Headline 17, Title 3 20, Title 2 22, Title 1 28, Large Title 34. All match the **Large (default)** table in `typography.md`.
   - `SKILL.md:250–252` — alerts "Maximum 3 buttons", avoid "OK" for destructive actions. Matches `alerts.md:47` (up to three buttons) and `alerts.md:67` (OK only for informational alerts).
   - `SKILL.md:244–248` — sheet detents `large` and `medium`, with a grabber. Matches `sheets.md:77` and `sheets.md:87`.

   *Errors and unsupported claims*
   - `SKILL.md:97–106` and `:134–142` — system colours are pre-iOS 26: Blue `#007AFF`, Red `#FF3B30`, Orange `#FF9500`, Indigo `#5856D6`, Purple `#AF52DE`, Teal `#5AC8FA`, plus pre-2025 dark variants. HIG Blue is 0,136,255 (`color.md:203`; canonical #5 lists the stale values).
   - `SKILL.md:168` ("**8pt Grid System**"), `:419` ("Following 8pt grid"). No 8-point grid in the HIG; canonical #6 names this exact error.
   - `SKILL.md:216–220` and `:379–383` — "Glass Effect (Optional – Only When Requested)"; "Solid backgrounds by default". Contradicts `layout.md:23` ("Take advantage of the Liquid Glass material on all platforms that support it") and `materials.md:19` ("Use Liquid Glass effects sparingly"). The rule is stale: it treats glass as an opt-in extra rather than the control-layer default.
   - `SKILL.md:332` — SF Symbols used as Unicode glyphs in web markup (`􀣋`). **Licence risk:** SF Symbols is licensed for Apple platforms; check before shipping web output that uses them.
   - `SKILL.md:232` — tab bar `height: 49px`. Not in the corpus for iOS. **Unverified; likely stale.**
   - `SKILL.md:254` — alert `Width: 270px`, `radius 14px`. Not in the corpus. **Unverified; likely invented.**
   - `SKILL.md:277` — "Spring-like easing" `cubic-bezier(0.175, 0.885, 0.32, 1.275)`. Not HIG; a generic overshoot curve presented as "Apple's preferred".
   - `SKILL.md:256–260` — grouped list "10px border-radius, inset separators start at 60px". Not in the corpus. **Unverified.**

   *Numeric spot-checks (10)*
   | # | Claim (file:line) | Corpus | Result |
   |---|---|---|---|
   | 1 | 44 pt touch (`SKILL.md:212`, `:420`) | `buttons.md:21` | ✅ |
   | 2 | visionOS 60 pt (`SKILL.md:185`) | `buttons.md:21` | ✅ |
   | 3 | Large Title 34 (`SKILL.md:82`) | typography Large | ✅ |
   | 4 | Title 1 28 (`SKILL.md:81`) | typography Large | ✅ |
   | 5 | Title 3 20 (`SKILL.md:79`) | typography Large | ✅ |
   | 6 | Caption 2 11 (`SKILL.md:73`) | typography Large | ✅ |
   | 7 | Blue `#007AFF` (`SKILL.md:97`) | `color.md:203` 0,136,255 | ❌ stale |
   | 8 | "8pt grid" (`SKILL.md:168`) | no grid in corpus | ❌ invented |
   | 9 | Max 3 alert buttons (`SKILL.md:252`) | `alerts.md:47` | ✅ |
   | 10 | Tab bar 49 px (`SKILL.md:232`) | none for iOS | ❓ unverified, likely stale |
   | 11 | Alert width 270 px (`SKILL.md:254`) | none | ❓ unverified |

6. **Unique strengths.**
   - **Output contract for generated UI** (`SKILL.md:369–383`): complete code, light/dark, rationale, responsive breakpoints, accessibility attributes. A concrete deliverable spec worth copying.
   - **Semantic token naming** (`SKILL.md:93–163`): `--label-primary/secondary/tertiary`, `--bg-secondary`, `--separator`. Mirrors the HIG semantic-colour idea. Keep the names; replace the values with current ones.
   - **Breadth of component specs** (buttons, toolbars, sheets, alerts, lists, tab bars at `SKILL.md:211–260`) in one place. Each has a short, checkable rule.
   - **Dynamic Type table** (`SKILL.md:73–82`) is correct for the Large default and could be reused as the verified type scale.
   - **Opt-in effects principle** (`SKILL.md:216–218`): the instinct to make glass a deliberate choice is sound even though the default is wrong for current HIG.

7. **Weaknesses.**
   - Pre-iOS 26 colour set and the "glass is optional" stance: both stale against the current HIG.
   - Invented numbers presented as Apple's: 8pt grid, 270 px alerts, 49 px tab bars, 60 px inset.
   - Token values duplicated in `SKILL.md` and `resources/design-tokens.css`, so they can drift.
   - `REFERENCE.md` is 1,790 lines, which invites context bloat when loaded.
   - SF Symbols glyphs used on the web (licence question).
   - No accessibility rule beyond contrast and reduced motion (`SKILL.md:342–357`); no VoiceOver, Voice Control or Dynamic Type mechanics.

8. **Tooling.** None. No scripts, tests or evals. Screenshots only (`screenshots/`). Robustness: not applicable.

9. **Borrow list (ranked).**
   1. The **output contract** (`SKILL.md:369–383`).
   2. **Semantic token naming** scheme (`SKILL.md:93–163`), with current HIG values.
   3. The **verified Dynamic Type table** (`SKILL.md:73–82`).
   4. **Component spec checklist** format (short, checkable rules per component), keeping only HIG-backed numbers.
   5. Do **not** borrow the colour set, the 8pt grid, the optional-glass default, or the unverified pixel values.

---

## Wholiver/swiftui-design-skill  (214 stars, license MIT)

**Coverage:** read in full: `SKILL.md`, `references/anti-ai-slop.md`, `references/design-review.md`, `references/typography-color.md` (key parts), `references/layout-patterns.md` (grep plus key sections). Grepped: `swift-extensions.md`. Not read in full: `README*`, `RELEASE-v1.0.0.md`, `templates/brand-spec.md`, `metadata.json` (read, short).

1. **What it is.** A SwiftUI visual-design skill for iOS/macOS: design direction, layout, typography and colour tokens, anti-"AI slop" rules, brand protocol, and a five-dimension design review. Mode: **both** (generate via design direction and build workflow; review via the 5-dimension rubric). Size: `SKILL.md` ≈1,620 words (270 lines); six reference files ≈4,600 words; `templates/brand-spec.md` ≈390 words. Total ≈8.4k words.

2. **Structure.** `SKILL.md` has principles → brand protocol → design-direction workflow → build workflow → common-mistakes table → a topic router to six one-level-deep references (`SKILL.md:244–253`). Good: it cross-links the sister skill for compile errors and performance (`SKILL.md:26–28`). Weakness: the anti-slop list is repeated in `SKILL.md:87–103`, in `references/anti-ai-slop.md`, and in the review checklist.

3. **Trigger description (verbatim):**
   > SwiftUI frontend visual design skill. Creates beautiful, distinctive iOS/macOS interfaces that avoid generic AI slop patterns. Covers design direction, layout systems, typography, color, spacing, brand integration, and design review. Use when designing new SwiftUI views, reviewing UI quality, creating iOS prototypes, choosing visual styles, improving app aesthetics, or when the UI looks generic or AI-generated.

4. **Workflow.**
   - *Brand asset protocol* (`SKILL.md:109–115`): ask → search → download → verify hex values → write `brand-spec.md`.
   - *Design direction* (`SKILL.md:129–155`): 1 understand context (5 min) → 2 recommend three directions from five "schools" (table at `:139–145`) → 3 visual anchors (palette, type pairing, density, signature detail) → 4 user chooses.
   - *Build* (`SKILL.md:161–223`): 1 define tokens before coding → 2 layout hierarchy → 3 typography hierarchy → 4 one "signature detail" per screen → 5 run the 5-dimension review.

5. **HIG fidelity.**

   *Matches*
   - `typography-color.md:172` — minimum touch target 44×44 pt. Matches `buttons.md:21`.
   - `typography-color.md:11` — Display 28–34 pt. Covers the Large Title (34) and Title 1 (28) range.
   - `typography-color.md:14–15` — Body 15–17, Caption 12–13. Covers Body 17 and Caption 1 12.
   - `design-review.md:89` — "Touch targets are ≥ 44×44pt." Matches.

   *Errors and unsupported claims*
   - `typography-color.md:16` — "Footnote | 11pt". HIG Footnote at Large (default) is **13/18** (`typography.md`, Large table; canonical #3). 11 pt is Caption 2.
   - `typography-color.md:14`/`:23–36` and `anti-ai-slop.md:76`, `:114` — every role is a fixed size: `Font.system(size: 28, weight: .bold, design: .serif)`, `Font.system(size: 16)`. This defeats Dynamic Type. The HIG says to use recommended defaults and respect text size (`accessibility.md:25`; `typography.md` Dynamic Type sections). **Serious accessibility error in code examples.**
   - `typography-color.md:15` — "Subhead 17pt Medium" (`:13`). HIG Subheadline is **15/20** (canonical #3). 17 is Headline. Mismatch.
   - `SKILL.md:117`, `:234`; `typography-color.md:152` ("Spacing System (8pt Grid)"); `design-review.md:66` — "8pt grid". No such rule in HIG (canonical #6).
   - `swift-extensions.md:47–57` — `Color(light:dark:)` uses `UIColor` and `Color(uiColor:)`. This contradicts the skill's own rule to avoid UIKit (`SKILL.md:231`), and `Color(uiColor:)` is UIKit-only. **Likely does not compile on macOS**, despite the iOS/macOS claim (`SKILL.md:3`). Verify before use.
   - `anti-ai-slop.md:96` — `.foregroundColor(.gray)` in the "banned" example. Deprecated in favour of `foregroundStyle` (cf. twostraws `SKILL.md:60`).
   - `SKILL.md:100` — "Serif display font (e.g., New York, Georgia)". New York is Apple's serif; Georgia is not. The HIG corpus does not recommend a serif display face (**unverified**; a style choice).
   - `layout-patterns.md:66` — "Corner radius should be consistent (12–16pt for cards)". Not in corpus. **Unverified; invented.**
   - `typography-color.md:169–171` — padding 16 pt (phone), section spacing 24–32 pt. Not in corpus. **Unverified.**

   *Numeric spot-checks (10)*
   | # | Claim (file:line) | Corpus | Result |
   |---|---|---|---|
   | 1 | 44×44 pt touch (`typography-color.md:172`) | `buttons.md:21` | ✅ |
   | 2 | Display 28–34 pt (`typography-color.md:11`) | Large Title 34, Title 1 28 | ✅ |
   | 3 | Body 15–17 pt (`typography-color.md:14`) | Body 17 | ✅ (range is loose) |
   | 4 | Caption 12–13 pt (`typography-color.md:15`) | Caption 1 12 | ✅ (range is loose) |
   | 5 | Footnote 11 pt (`typography-color.md:16`) | Footnote 13/18 | ❌ |
   | 6 | Subhead 17 pt (`typography-color.md:13`) | Subheadline 15/20 | ❌ |
   | 7 | "8pt grid" (`SKILL.md:117`) | none | ❌ invented |
   | 8 | Card radius 12–16 (`layout-patterns.md:66`) | none | ❓ unverified |
   | 9 | Padding 16 pt phone (`typography-color.md:169`) | none | ❓ unverified |
   | 10 | Title 3 "Heading 20–24 semibold" (`typography-color.md:12`) | Title 3 20 semibold, Title 2 22 | ✅ |

6. **Unique strengths.**
   - **Anti-slop catalogue with before/after SwiftUI** (`anti-ai-slop.md`, Rules 1–4 and onward): each rule gives the banned code, why, and a replacement. Very concrete for review comments.
   - **Five-dimension review rubric** (`design-review.md:3–150`): scored 1–10 per dimension with explicit criteria per band, a checklist per dimension, a fix-anything-under-7 rule and a summary template. Strong rubric to borrow.
   - **Design-direction step** (`SKILL.md:136–145`): force three distinct directions before choosing. Good for vague briefs.
   - **Brand verification protocol** (`SKILL.md:109–117`): "Verify — confirm colors match official sources (check hex values)"; a concrete quality threshold.
   - **Placeholder over bad implementation** (`SKILL.md:68–72`): gray placeholders over generated SVG art. A sound principle.
   - **Explicit cross-skill routing** (`SKILL.md:26–29`): sends compile and performance issues elsewhere.

7. **Weaknesses.**
   - Fixed point sizes throughout the code, which breaks Dynamic Type and the HIG.
   - Wrong Footnote and Subhead values; invented 8 pt grid and radius values presented as rules.
   - `UIColor`-based extension in a skill that bans UIKit; probable macOS compile break.
   - No Liquid Glass coverage at all (the only "glass" hits are SF Symbol names `magnifyingglass`). A notable gap for iOS 26+ visuals.
   - Heavy aesthetic opinion ("banned" patterns, "warm" palette) with no HIG basis for those choices.
   - Duplication of anti-slop rules across three places.

8. **Tooling.** None executable. `metadata.json`; `RELEASE-v1.0.0.md`; `templates/brand-spec.md` as a fill-in template. No tests. Robustness: not applicable.

9. **Borrow list (ranked).**
   1. The **five-dimension review rubric** and score bands (`design-review.md`).
   2. The **anti-slop before/after catalogue** structure (`anti-ai-slop.md`), rewritten with Dynamic Type-friendly code (`Font.system(.title, design: .serif)` is already in `swift-extensions.md:90`).
   3. The **design-direction three-option step** (`SKILL.md:136–145`).
   4. The **brand verification protocol** (`SKILL.md:109–115`).
   5. Do **not** borrow the fixed type scale, the 8 pt grid, the `UIColor` extension, or the Footnote/Subhead values.

---

## ceorkm/macos-design-skill  (159 stars, license MIT per README; no LICENSE file in the clone)

**Coverage:** read in full: `SKILL.md`. Read: `references/layout-and-composition.md` (key sections), `references/visual-design.md` (type, colour, dark-mode sections), `references/interaction-patterns.md` (shortcuts and motion). Not read in full: `README.md` (grepped).

1. **What it is.** A macOS "native-feel" design guide for building Mac-style UIs in web tech (HTML/CSS, Electron, Tauri), with a native-frameworks note. Mode: **generate**, with a pre-flight checklist for review. Size: `SKILL.md` ≈460 words (50 lines); three references ≈3,750 words; `README.md` ≈530 words.

2. **Structure.** `SKILL.md` gives a short core philosophy, then a "Before You Code" routing table (`SKILL.md:16–20`): all apps → `layout-and-composition.md`; shortcuts/panels/toasts → `interaction-patterns.md`; colour/type → `visual-design.md`. Progressive disclosure is correct and concise. No examples or templates beyond inline CSS.

3. **Trigger description (verbatim):**
   > Design and build native-feeling macOS application UIs. Use this skill whenever the user asks to create a desktop app, macOS app, Mac-style interface, Apple-style UI, system utility, or anything that should look and feel like a native Mac application. Also trigger when users mention "native feel", "desktop app design", "Apple design patterns", "sidebar layout", "traffic lights", or want to build tools/utilities that feel like they belong on macOS. This skill covers layout, composition, interaction patterns, animations, light/dark mode, and all the subtle details that make an app feel like Apple built it.

4. **Workflow.** No ordered steps. `SKILL.md:26–35` is a ten-item "Quick-Start Checklist" used as a pre-flight: layout (top bar, sidebar, centre), traffic lights integrated, top ~50 px draggable, empty states, keyboard shortcuts, light and dark, search, drag and drop, micro-animations, onboarding.

5. **HIG fidelity.**

   *Matches*
   - `visual-design.md:138–143` — macOS Large Title 26, Title 1 22, Title 2 17, Body 13, Callout 12. Match the macOS built-in text styles table in `typography.md` (Large Title 26/32; Title 1 22/26; Title 2 17/22; Body 13/16; Callout 12/15).
   - `visual-design.md:16–18` — "Do NOT directly invert colors between modes." Consistent with `color.md:17` (test light, dark and increased contrast separately).
   - `SKILL.md:30` / `interaction-patterns.md:19–28` — every primary action needs a keyboard shortcut; standard chords (⌘N, ⌘F, ⌘W, ⌘,). Consistent with `the-menu-bar.md:42` ("Support the keyboard shortcuts defined for the standard menu items").

   *Errors and unsupported claims*
   - `visual-design.md:144` — Footnote **12 px**. macOS Footnote is **10** pt (`typography.md`, macOS built-in text styles). Error.
   - `visual-design.md:145` — Caption 1 **11 px**. macOS Caption 1 is **10** pt. Error.
   - `visual-design.md:141` — Title 3 **15 px, Semibold**. Size matches (15); the corpus emphasized weight is Semibold but the base weight is Regular. Minor.
   - `visual-design.md:140–146` — Subheadline (11/14) is missing from the table.
   - `visual-design.md:93–100` and `:52–53` — colours: Blue `#007AFF`, Green `#34C759`, Red `#FF3B30`, Orange `#FF9500`, Yellow `#FFCC00`, Purple `#AF52DE`, Pink `#FF2D55`, Teal `#5AC8FA`. These are the pre-iOS 26 system values; HIG Blue is 0,136,255 (`color.md:203`; canonical #5).
   - `SKILL.md:43` — "Rounded corners: 10px for windows, 8px for cards, 6px for buttons, 4px for inputs." Not in corpus; **unverified**. The window radius of 10 px may be close to the system, but no source is given.
   - `layout-and-composition.md:48` (top bar ~50 px), `:70` (sidebar 200–260 px), `:134–135` (traffic lights 12 px diameter, 8 px spacing), `:100–102` (gap 12–16, padding 16–24, card radius 8). Not in corpus; **unverified; presented as exact.**
   - `interaction-patterns.md:82–89` — easing curves and durations `150 / 250 / 400 ms`. Not HIG; generic values presented as system timing.

   *Numeric spot-checks (10)*
   | # | Claim (file:line) | Corpus | Result |
   |---|---|---|---|
   | 1 | macOS Large Title 26 (`visual-design.md:138`) | 26/32 | ✅ |
   | 2 | macOS Title 1 22 (`visual-design.md:139`) | 22/26 | ✅ |
   | 3 | macOS Body 13 (`visual-design.md:142`) | 13/16 | ✅ |
   | 4 | macOS Callout 12 (`visual-design.md:143`) | 12/15 | ✅ |
   | 5 | macOS Footnote 12 px (`visual-design.md:144`) | 10 | ❌ |
   | 6 | macOS Caption 1 11 px (`visual-design.md:145`) | 10 | ❌ |
   | 7 | Blue `#007AFF` (`visual-design.md:93`) | 0,136,255 | ❌ stale |
   | 8 | Top bar ~50 px (`layout-and-composition.md:48`) | none | ❓ unverified |
   | 9 | Traffic lights 12 px (`layout-and-composition.md:135`) | none | ❓ unverified |
   | 10 | Corner radius 10 px windows (`SKILL.md:43`) | none | ❓ unverified |

6. **Unique strengths.**
   - **Keyboard-shortcut-first interaction section** (`interaction-patterns.md:14–59`): every primary action has a shortcut, show hints in labels, a shortcut cheat-sheet and onboarding through use. This is the only macOS-specific interaction depth among the six repos and it fits the HIG menu-bar guidance.
   - **Dark-mode "don't invert" rule with reasoning** (`visual-design.md:16–18`): dark mode needs more differentiation, not inverted contrast. Good, correct explanation.
   - **Window archetype with a diagram** (`layout-and-composition.md:14–26`): traffic lights + top bar + sidebar + content; with "When to Skip the Sidebar" (`:37–39`). Clear decision guidance.
   - **Quick-access (Spotlight-like) windows** (`layout-and-composition.md:168`): floating, no traffic lights. A useful macOS-only archetype.
   - **Ten-item pre-flight** (`SKILL.md:26–35`): compact and easy to apply.

7. **Weaknesses.**
   - No accessibility section. The skill mentions "accessible" once (`SKILL.md:32`) and has no VoiceOver, contrast, Reduce Motion or keyboard-navigation guidance. The HIG has these (`accessibility.md`).
   - Wrong macOS Footnote and Caption sizes; stale colours; many exact pixel values with no source.
   - Web-first implementation (Electron/Tauri); no AppKit or SwiftUI mapping.
   - Overclaims: "all the subtle details that make an app feel like Apple built it" (description) with values it cannot back.
   - No licence file in the clone, though the README says MIT.

8. **Tooling.** None. No scripts, tests or evals. Robustness: not applicable.

9. **Borrow list (ranked).**
   1. The **keyboard-shortcut section** (`interaction-patterns.md:14–59`), checked against the menu-bar guidance.
   2. The **"don't invert colours" rule** and its reasoning (`visual-design.md:16–18`).
   3. The **window archetype and "skip the sidebar" decision** (`layout-and-composition.md:14–39`).
   4. The **quick-start pre-flight list** format (`SKILL.md:26–35`).
   5. Do **not** borrow the macOS footnote/caption sizes, the colour set, or the pixel values; correct them against `typography.md` first.

---

## twostraws/SwiftUI-Agent-Skill — `swiftui-pro/`  (6,589 stars, license MIT)

**Coverage:** read in full: `SKILL.md`, `references/design.md`, `references/accessibility.md`, `references/resizability.md`. Grepped: `api.md`, `navigation.md` (for Liquid Glass). Not read in full: `views.md`, `data.md`, `performance*.md`, `api.md`, `navigation.md`, `swift.md`, `hygiene.md`, `localization.md`. Scope per the task brief: design, accessibility, HIG, layout, Liquid Glass, and review output.

1. **What it is.** A SwiftUI **code-review** skill: checks SwiftUI code for modern APIs, maintainability, performance and HIG-related design, and reports findings with fixes. Target: SwiftUI (iOS 27 focus, Xcode 27.x). Mode: **review** (it says "do not apply unrelated modernization without being asked", `SKILL.md:12`). Size: `SKILL.md` ≈810 words (122 lines); twelve references ≈8,800 words (`design.md` ≈530; `accessibility.md` ≈380; `resizability.md` ≈1,590; `views.md` ≈940; `data.md` ≈970; `performance.md` ≈950; `api.md` ≈1,480; others smaller).

2. **Structure.** `SKILL.md` is a ten-step review process, each step naming its reference (`:16–26`), plus a load policy: "Keep `references/performance-plus.md` out of routine reviews" (`:30`). Partial reviews load only relevant files (`:28`). Dense bullet references. This is very good progressive disclosure: the load policy is explicit and the references are one level deep.

3. **Trigger description (verbatim):**
   > Comprehensively reviews SwiftUI code for best practices on modern APIs, maintainability, and performance. Use when reading, writing, or reviewing SwiftUI projects.

4. **Workflow (`SKILL.md:14–26`).** 1 deprecated API (`api.md`) → 2 views and animation (`views.md`) → 3 data flow (`data.md`) → 4 navigation (`navigation.md`) → 5 design and HIG (`design.md`) → 6 resizing and iPhone Duo (`resizability.md`) → 7 accessibility (`accessibility.md`) → 8 localization → 9 performance (`performance.md`) → 10 Swift and hygiene. Output (`:46–54`): group by file; each issue gives line(s), the rule violated, and a before/after snippet; skip clean files; end with a prioritised summary. Scope rule (`:10`): "Report only genuine problems – do not nitpick or invent issues."

5. **HIG fidelity.** The repo makes few numeric claims, so most checks are qualitative.

   *Matches*
   - `design.md:14` — "Apple's minimum acceptable tap area for interactions on iOS is 44x44." Matches `buttons.md:21`.
   - `design.md:13` — "Preserve access to the same features at every window size … must not make a feature disappear." Matches `designing-for-iphone-duo.md:61` ("Maintain the same functionality across device poses").
   - `resizability.md:31` and `:36` — vertical toolbars and tab bars on the outer display. Matches `designing-for-iphone-duo.md:63` ("Follow the system's vertical layout for toolbars, tab bars, and navigation controls").
   - `resizability.md:23` — remove padding that imitates a system safe-area inset. Matches `layout.md:87`–`:101` (safe areas) and `designing-for-iphone-duo.md:69` ("build your layouts with layout margins and safe area insets").
   - `resizability.md:53` — reserved regions for the fold and cameras; `:53–54` — "Frames already account for right-to-left mirroring." Matches `designing-for-iphone-duo.md:79–81` (outer camera always reserved, inner camera only when active, folding region conditional).
   - `accessibility.md:4–5` — "Do not force specific font sizes. Prefer Dynamic Type." Matches `accessibility.md:25` ("Use recommended defaults for custom type sizes").
   - `accessibility.md:13` — "Never use `onTapGesture()` unless you specifically need tap location or tap count." Consistent with HIG guidance that controls should be buttons (`buttons.md:21`); not a numeric claim.

   *Errors, gaps and unsupported claims*
   - No **Liquid Glass design guidance**. The only mentions are `api.md:60` ("contentMarginsRemoved() … when the glass should fit the image") and `navigation.md:11` ("so Liquid Glass animates from the right source"). Nothing on where glass belongs (`materials.md:17`: not in the content layer) or how sparingly to use it (`materials.md:19`). **Gap.**
   - No **typography, colour or spacing** HIG guidance beyond "use `bold()`" and "avoid hard-coded padding" (`design.md:30–32`). These are coding rules, not HIG values. Intentional but limits HIG fidelity.
   - `SKILL.md:35` — "iOS 27 exists, and is the default deployment target for new apps." **Unverified** against the corpus; a platform fact the reviewer depends on.
   - `resizability.md:7` — "Builds made with Xcode 26 run on iPhone Duo in a conventional iPhone-shaped compatibility area." **Unverified**; a platform-behaviour claim with no corpus source.
   - `design.md:34` — "The font size `.caption2` is extremely small, and is generally best avoided." Opinion, not HIG; reasonable.

   *Numeric spot-checks (10)*
   | # | Claim (file:line) | Corpus | Result |
   |---|---|---|---|
   | 1 | 44×44 pt minimum (`design.md:14`) | `buttons.md:21` | ✅ |
   | 2 | Outer display "wider and considerably shorter" (`resizability.md:3`, `:16`) | `designing-for-iphone-duo.md:63` ("wider and shorter") | ✅ |
   | 3 | Outer camera always reserved; inner only while active (`resizability.md` Fold section) | `designing-for-iphone-duo.md:79–80` | ✅ |
   | 4 | Fold changes size without relaunch (`resizability.md:17`) | none | ❓ unverified |
   | 5 | Outer display is used when the device is closed; no split content across displays ("Fold and camera geometry" section) | `designing-for-iphone-duo.md:23` | ✅ consistent |
   | 6 | iOS 27 default deployment target (`SKILL.md:35`) | none | ❓ unverified |
   | 7 | Xcode 26 builds in iPhone-shaped area (`resizability.md:7`) | none | ❓ unverified |
   | 8 | Dynamic Type "recommended defaults" (`accessibility.md:4`) | `accessibility.md:25` | ✅ (principle) |
   | 9 | Resize/fold rules: "Treat window dimensions as changeable" (`resizability.md:3`) | `designing-for-iphone-duo.md:49` ("Build your app to resize") | ✅ consistent |
   | 10 | `ConcentricRectangle` for shapes next to screen/sheet edges (`design.md:12`) | none | ❓ unverified (API claim) |

   Note: the iPhone Duo claims are API-level and mostly outside the HIG corpus; they are consistent with the corpus where it speaks.

6. **Unique strengths.**
   - **Review output contract** (`SKILL.md:46–54`, example `:56–106`): group by file, cite lines, name the rule, give before/after. The example shows an accessibility label fix, a deprecated API fix and a data-flow fix in one report, prioritised. Strong template for our review mode.
   - **Scoping discipline** (`SKILL.md:10–12`): "Report only genuine problems … do not nitpick or invent issues"; "suggest unrelated modernization separately; do not apply it without being asked." Essential for a review skill that would otherwise bloat.
   - **Explicit load policy** (`SKILL.md:28–30`): partial reviews load only what they need; heavy performance references are withheld from routine work.
   - **Resizing and iPhone Duo checklist** (`resizability.md:63–`): "inspect every screen, sheet, and popover on both displays in all rotations", including vertical bars, partial folds, Split View and right-to-left. Concrete and HIG-consistent; a good test list.
   - **Accessibility rules set** (`accessibility.md:7–14`): icon-only buttons need text; `Menu` needs a title; `Image(decorative:)` for decoration; `accessibilityInputLabels()` for Voice Control. Clear and checkable.
   - **Concrete HIG-consistent layout rules** (`design.md:10–14`): no `UIScreen.main`; `containerRelativeFrame`; `ViewThatFits`; no feature gated to regular size class.

7. **Weaknesses.**
   - No Liquid Glass design guidance despite iOS 27 framing.
   - Thin on visual HIG (type scale, colour, spacing values, materials), by design, so it cannot stand alone as a design skill.
   - Several API and platform claims are unverified against the corpus (iOS 27 default, Xcode 26 compatibility area).
   - Review-only: no generation guidance.
   - Dense, rule-per-line references; hard to skim.

8. **Tooling.** None executable. `agents/openai.yaml`, `.claude-plugin/plugin.json` and `marketplace.json` are packaging only. No tests or evals in the clone. Robustness: not applicable.

9. **Borrow list (ranked).**
   1. The **review output contract** and example (`SKILL.md:46–106`).
   2. The **scoping rule** — genuine problems only; suggest unrelated changes separately (`SKILL.md:10–12`).
   3. The **explicit load policy** (`SKILL.md:28–30`).
   4. The **resizing / iPhone Duo "check every screen on both displays" list** (`resizability.md:63–`), cross-checked against `designing-for-iphone-duo.md`.
   5. The **accessibility rule set** (`accessibility.md:7–14`) for review findings.

---

## AvdLee/SwiftUI-Agent-Skill — `skills/swiftui-expert-skill/`  (3,933 stars, license MIT)

**Coverage:** read in full: `skills/swiftui-expert-skill/SKILL.md`, `references/liquid-glass.md`, `references/iphone-duo.md` (first 40 lines), `references/accessibility-patterns.md` (first 120 lines), `references/layout-best-practices.md` (grep). Grepped: all references for HIG and numeric claims; `latest-apis.md` (head and headings). Read: `.agents/skills/update-swiftui-apis/SKILL.md`; `scripts/record_trace.py` (docstring, command structure); `tests/` (test names); `.github/workflows/release.yml` (first 40 lines); `.github/scripts/sync-readme.js` (first 30 lines). Not read: most of the 40 references (`view-structure`, `state-management`, `charts`, `macos-*`, `document-apps`, etc.), `analyze_trace.py` internals, `instruments_parser/*`, `llms.txt`, `AGENTS.md`, `INSTALLATION.md`.

1. **What it is.** A SwiftUI **engineering** skill: write, review, refactor and migrate SwiftUI for iOS and macOS. It covers state, layout, performance, accessibility, Liquid Glass, iPhone Duo, macOS, charts, documents, and Instruments trace recording and analysis. Target: native SwiftUI. Mode: **both** (review/implement) plus trace tooling. Design-relevant content is a minority. Size: `SKILL.md` ≈1,590 words (158 lines); 40 reference files ≈45,000 words; scripts (`record_trace.py`, `analyze_trace.py`, eight `instruments_parser` modules) ≈1,900 words of Python; `.agents/.../update-swiftui-apis` ≈620 words plus a 506-word scan manifest. Whole repo ≈73k words.

2. **Structure.** `SKILL.md` has operating rules (`:8–20`), task workflows for review, improve, implement, record trace and trace-driven improvement (`:22–96`), a Topic Router mapping 40 references (`:98–136`), and a "hard rules" correctness checklist (`:138–158`). Progressive disclosure is strong: "search `references/latest-apis.md` … look up only the APIs relevant to the task" (`:11`). The references are long (`view-structure.md` 791 lines; `state-management.md` 527; `list-patterns.md` 537), so loading all of them would be costly.

3. **Trigger description (verbatim):**
   > Use when writing, reviewing, or refactoring SwiftUI code for iOS or macOS, including state and `@Observable` data flow, view composition, resizable layouts, safe areas, display scale, performance, lists, environment, localization, animation, Liquid Glass, and API migration. Also use for iPhone Duo, foldable, or large-display layouts (`NavigationSplitView` on large displays, iPhone tab sidebar, two-column reflow, foldable grids, `ArrangementView`, `ReservedRegion`), hinge effects, vertical bars, `@State` initialization or synthesized-property diagnostics, `@ContentBuilder` ambiguity, `reorderable` drag/drop, custom `AsyncImage` `URLSession`, swipe actions outside List, item-bound `alert`/`confirmationDialog`, `ToolbarOverflowMenu`, `AnimatableValues`, Document APIs (`Document`/`DocumentReader`), and Instruments `.trace` capture or analysis.

4. **Workflow (`SKILL.md`).**
   - *Review* (`:24–36`): read code → identify topics → flag deprecated APIs (hard-deprecated replaced; soft-deprecated flagged only) → Topic Router per topic → validate `#available` gating → for broad reviews, split into focus areas.
   - *Implement* (`:38–43`): data flow first (owned vs injected) → views for diffing → animation pattern → `Button` for all taps → `#available` fallbacks.
   - *Trace* (`:45–96`): confirm target → pick template → record → stop → analyse (scope, window, main analysis, interpret, fan-in, ground in source, prioritised plan, edit only if asked).

5. **HIG fidelity.** The repo deliberately avoids numeric HIG claims, so few numbers can be checked.

   *Matches*
   - `iphone-duo.md:13–19` ("Choose the Technique by Screen Structure") and `layout-best-practices.md:221` ("Apple prefers an even column count whenever a division exists"). Match `designing-for-iphone-duo.md:93` ("In a grid-style layout, prefer an even number of columns").
   - `iphone-duo.md:37` ("Hinge effects, not layout"). Consistent with the Duo page's "Build your app to resize … use size classes" (`designing-for-iphone-duo.md:49`).
   - `iphone-duo.md`, "Displays and Continuity" section: "Preserve navigation state, content hierarchy, and functionality across those transitions." Matches `designing-for-iphone-duo.md:61`.
   - `layout-best-practices.md:43` — avoid fixed frames such as 390×844; consistent with `designing-for-iphone-duo.md:69` ("steer clear of fixed widths").
   - `accessibility-patterns.md:17–19` — Dynamic Type styles and `@ScaledMetric` for non-text sizes. Consistent with `accessibility.md:25`.
   - `liquid-glass.md:403–405` — scroll edge effect "blurs and fades content under system toolbars". Matches `scroll-views.md:34`.
   - `liquid-glass.md:419–429` (Best Practices) — "Apply glass to every element (use sparingly)" is listed as a "Don't"; "Add custom darkening backgrounds behind toolbars" is also listed as a "Don't" (`:429`). Consistent with `materials.md:19` ("Use Liquid Glass effects sparingly").

   *Errors and unsupported claims*
   - `SKILL.md:17` and `liquid-glass.md:22` — "**Only adopt Liquid Glass when explicitly requested by the user.**" This contradicts `layout.md:23` ("Take advantage of the Liquid Glass material on all platforms that support it") and `materials.md:19` ("Standard components … pick up the appearance … automatically"). The stance is conservative; the HIG expects Liquid Glass on navigation and controls by default. **Stale/wrong default.**
   - `layout-best-practices.md:132` — "Apple's iPhone Duo guidance says not to just stretch the compact layout: reflow stacked content into two columns when width allows." The cited page (`designing-for-iphone-duo.md`) says to prefer adaptive containers and even column counts (`:93`); it does not say "reflow stacked content into two columns". **Overattributed to the HIG.**
   - `liquid-glass.md:401` — "Partial-height sheets use a Liquid Glass background by default." Not stated in the corpus `sheets.md`. **Unverified.**
   - `liquid-glass.md:397` — toolbar icons "use **monochrome rendering** by default". Not verified in the corpus. **Unverified.**
   - `liquid-glass.md:112` — "Glass cannot sample other glass." API-level technical claim. **Unverified** here.
   - `iphone-duo.md:3` — "iPhone Duo support in Xcode 27.1 and the iOS 27.1 SDK is beta. Confirm behavior against the shipping SDK." Good caveat; keep it.

   *Numeric spot-checks (10)* — the repo has few numbers; these are the checkable ones.
   | # | Claim (file:line) | Corpus | Result |
   |---|---|---|---|
   | 1 | 44×44 `.frame(width: 44, height: 44)` (`liquid-glass.md:273`) | `buttons.md:21` | ✅ (code sample, consistent) |
   | 2 | `.frame(minWidth: 44)` (`view-structure.md:91`) | `buttons.md:21` | ✅ (code sample) |
   | 3 | Even column count (`layout-best-practices.md:221`) | `designing-for-iphone-duo.md:93` | ✅ |
   | 4 | 390×844 example frame (`layout-best-practices.md:43`) | `widgets.md:395` device row | ✅ (used only as a counter-example) |
   | 5 | Dynamic Type recommended defaults (`accessibility-patterns.md:19`) | `accessibility.md:25` | ✅ (principle) |
   | 6 | "Only adopt Liquid Glass when explicitly requested" (`SKILL.md:17`) | `layout.md:23`, `materials.md:19` | ❌ stance |
   | 7 | Duo two-column reflow (`layout-best-practices.md:132`) | `designing-for-iphone-duo.md:93` | ❌ overattributed |
   | 8 | Sheets default glass (`liquid-glass.md:401`) | `sheets.md` silent | ❓ unverified |
   | 9 | Monochrome toolbar icons (`liquid-glass.md:397`) | none | ❓ unverified |
   | 10 | `visibilityPriority` iOS 27+ availability (`toolbar-patterns.md:129`) | none | ❓ unverified (API version) |

6. **Unique strengths.**
   - **Duo technique ladder** (`iphone-duo.md:13–19`): classify the screen first (pushed rows → `NavigationSplitView`; cards → two-column reflow; peer regions → `ArrangementView`; supplementary panel → keep compact pattern; custom chrome → reserved regions). It warns that starting from `ArrangementView` "tends to misread the screen." The best structured guidance among the six repos for the new device.
   - **Hinge is an effect, not a layout input** (`iphone-duo.md:37`). A crisp, correct rule.
   - **Liquid Glass API reference with fallbacks** (`liquid-glass.md:24–34`, `:108–123`, `:354–391`): `#available` guards, a `GlassEffectContainer` rationale ("glass cannot sample other glass"), modifier order, and a conditional fallback extension. Reusable as code; the default-stance line should be changed to "use sparingly" to match the HIG.
   - **Topic Router + correctness checklist** (`SKILL.md:98–158`): hard rules (violations are always bugs), a table of 40 topics. Very strong progressive-disclosure format.
   - **Soft- vs hard-deprecation policy** (`SKILL.md:12`, `:26`, `:33`): replace hard-deprecated APIs; flag soft-deprecated ones without rewriting during feature work. Sensible scope discipline.
   - **Maintenance pipeline** (`.agents/skills/update-swiftui-apis/SKILL.md:15–86`): scan Apple docs via a manifest, compare against existing entries, update `latest-apis.md` with a fixed entry format and a quick-lookup table, open a PR. Directly applicable to keeping our HIG content current after each HIG refresh.
   - **Accessibility-patterns** (`accessibility-patterns.md:15`): "Prefer `Button` over `onTapGesture` … provides VoiceOver support, focus handling, and proper traits for free."

7. **Weaknesses.**
   - The "only when requested" glass stance conflicts with the current HIG.
   - Duo guidance attributed to the HIG beyond what the page says (`layout-best-practices.md:132`).
   - Very little HIG numeric or visual guidance; the skill is an engineering reference, not a design reference.
   - Large references (up to 791 lines) and 45k words of references: heavy to load.
   - Several API and platform claims are beta (iPhone Duo, iOS 27.1); `iphone-duo.md:3` flags this, but the references do not uniformly.
   - Trace tooling is macOS-only (Xcode `xctrace`), and the design skill is not the place for it. It inflates the skill's footprint for design tasks.

8. **Tooling** (read from code; not run).
   - `scripts/record_trace.py` — wraps `xctrace record`. Modes: record (stop on Ctrl+C, stop-file or time limit), `--list-devices`, `--list-templates`. Attach / launch / all-processes are mutually exclusive, and all-processes needs explicit acknowledgement. Starts `xctrace` with `subprocess.Popen(..., start_new_session=True)` and forwards SIGINT for clean finalisation (`record_trace.py:132`). Docstring at `:1–17`. Looks robust for a CLI wrapper; error paths not exercised here.
   - `scripts/analyze_trace.py` plus `instruments_parser/` (`xctrace.py`, `hitches.py`, `hangs.py`, `swiftui.py`, `causes.py`, `correlate.py`, `time_profiler.py`, `summary.py`, `events.py`, `xml_utils.py`) — parses `.trace` output into JSON: hitches, hangs, SwiftUI updates, cause graph, log/signpost windows. Not reviewed in detail.
   - `tests/` — four tests: `test_analyze_trace.py` (one: script runs when its folder is not on `sys.path`), `test_record_trace.py` (three: redacts every environment value; all-processes requires acknowledgement; acknowledgement rejected without all-processes). Thin coverage; the redaction and acknowledgement tests are the valuable ones.
   - `.github/workflows/release.yml` — manual `workflow_dispatch`, `main` only, semver validation (`^[0-9]+\.[0-9]+\.[0-9]+$`), fails if tag exists. Sound.
   - `.github/scripts/sync-readme.js` plus `sync-readme-references.yml` — regenerates the README reference list from the references folder, preserving existing descriptions. Keeps docs in step with files.
   - `.agents/skills/update-swiftui-apis` — a maintenance skill (Sosumi MCP required) that scans Apple docs and updates `latest-apis.md`. It is a refresh process, not a runnable script.

9. **Borrow list (ranked).**
   1. The **Duo technique ladder** (`iphone-duo.md:13–19`) — a screen-structure-first decision tree. Adopt the idea for our Duo guidance.
   2. The **Topic Router + hard-rules checklist** format (`SKILL.md:98–158`) for our combined skill.
   3. The **Liquid Glass API reference and fallback pattern** (`liquid-glass.md:354–391`, `:108–123`) — with the default stance corrected to the HIG's "use sparingly, navigation and controls by default".
   4. The **refresh pipeline** (`update-swiftui-apis/SKILL.md`) — a repeatable scan → diff → update → PR loop, adaptable to a HIG-corpus refresh.
   5. The **soft- vs hard-deprecation policy** (`SKILL.md:12`, `:26`) — scope discipline for migration advice.

---

## Cross-repo comparison

| repo | best at | worst at | fidelity score 1–5 |
|---|---|---|---|
| naplesblue/apple-design-skill | Visual ground truth (`reference.html`) + gate; scroll-edge and hit-area rules; device-shell pitfalls | Equates HIG Liquid Glass with CSS blur; invented radius/line-height "rules"; apple.com web blue as accent; pre-iOS 26 tab bar | 3 |
| axiaoge2/Apple-Hig-Designer | Breadth of component specs; output contract; correct Large Dynamic Type table | Pre-iOS 26 system colours; invented 8 pt grid; "glass only when requested"; unverified px values; SF Symbols glyphs on web | 2 |
| Wholiver/swiftui-design-skill | Anti-slop before/after catalogue; five-dimension review rubric; design-direction step | Fixed point sizes (breaks Dynamic Type); Footnote 11 pt and Subhead 17 pt wrong; 8 pt grid; `UIColor` extension (probable macOS break); no Liquid Glass | 2 |
| ceorkm/macos-design-skill | Keyboard-shortcut section; "don't invert colours" reasoning; macOS window archetype | macOS Footnote 12 px and Caption 11 px wrong (corpus 10); stale colours; unsourced pixel values; no accessibility | 2 |
| twostraws/SwiftUI-Agent-Skill (swiftui-pro) | Review output contract; scoping rule; iPhone Duo / resizing checklist consistent with HIG; accessibility rules | No Liquid Glass or visual HIG guidance; several platform claims unverified; review-only | 4 |
| AvdLee/SwiftUI-Agent-Skill (swiftui-expert-skill) | Duo technique ladder; topic router and hard-rules checklist; Liquid Glass fallbacks; refresh pipeline and tests | "Only when requested" glass stance contrary to HIG; Duo two-column claim overattributed; very little HIG numeric or visual guidance | 4 |

**Across the six:** the only repos whose numbers survive the corpus check are the ones that cite few numbers (twostraws, AvdLee). The repos that give exact sizes and colours (axiaoge, Wholiver, ceorkm) carry stale or invented values. No repo connects Liquid Glass to the current HIG rule that it belongs on the navigation and control layer and not in content (`materials.md:17`), though naplesblue gets the placement right in CSS form. Dynamic Type is handled correctly in twostraws and AvdLee and wrong in Wholiver's code examples.
