# Review and audit protocol

> **Sources:** HIG `accessibility`, `buttons`, `tab-bars`, `toolbars`, `materials`, `color`, `typography`, `layout`,
> `feedback`, `alerts`, `modality`, `writing`, `design-principles` (snapshot 19 Nov 2026) · Talks: Essential Design
> Principles (2017), Discoverable design (2021), Principles of great design (2026) · Method borrowed from the best
> community skills (see `CREDITS.md`) · **Live check:** `python3 scripts/hig.py get <slug>`

Use this file for any critique: a screenshot, mockup, Figma export, live page, pull request or whole codebase.
The goal is a ranked list of real problems, each with evidence, the rule behind it and a concrete fix — plus an
honest statement of what the artifact could not show.

## Contents
1. Context and limits
2. Load the right rules
3. Run the tools first
4. The six lenses (in order)
5. Severity and the overall rating
6. Report format
7. Specialised reviews
8. Fix mode
9. Optional scorecard

## 1. Context and limits

Before judging, pin down (infer; ask only if the answer changes the verdict):
- **Platform and stack**, **surface type** (utility vs flagship), **audience**, **the screen's job** in one sentence.
- **What the user wants**: a full audit, one worry ("is the nav right?"), or direction for a redesign.
- **What the artifact can prove.** Be explicit; a limit is not a finding.

| Artifact | Can show | Cannot prove |
|---|---|---|
| Screenshot / mockup | Layout, hierarchy, copy, apparent spacing, components chosen, obvious contrast problems | Exact colours (unless sampled), Dynamic Type reflow, VoiceOver order, motion, haptics, states not shown |
| Figma / design file | Exact values, components, variants that exist | Runtime behaviour, accessibility labels, performance |
| Code | Components, tokens, text styles, labels, state handling, platform checks | Rendering, real contrast over images, feel of motion, build success |
| Running app / page | Behaviour, states, real rendering | Other devices and settings you didn't test |

Contrast is computed from real values (`scripts/contrast.py`), not estimated from a compressed image. If you can
only estimate, say "estimated" next to the number.

## 2. Load the right rules

Open the references for what is on screen (routing table in `SKILL.md`), usually 3–7 files, plus the platform file.
For web or non-Apple stacks also open `web.md`: the principles and foundations apply fully; Apple's platform
conventions apply as far as the product is meant to feel native to Apple users — say which parts you're applying.

**Read before you cite.** Cite only rules you have opened in a reference or the live page.

## 3. Run the tools first

- **Code:** `python3 scripts/audit.py <paths> --min-severity medium` — then open every hit and confirm it before
  reporting; drop false positives silently.
- **Colours:** `python3 scripts/contrast.py <fg> <bg> --size <pt>` for every text/background pair you can read
  (tokens, CSS, Figma values). Report the ratio.
- **Live page or simulator** (if a browser or device tool is available): check light and dark, a narrow and a wide
  width, the largest text size / 200% zoom, keyboard-only navigation, and Reduce Motion.

## 4. The six lenses (in order)

Audit in this order — an earlier lens's failures matter more than a later lens's. Each lens lists its checks and
the condition that fails it.

### Lens 1 — Accessibility (failures are **Critical**)
- Text contrast ≥ 4.5:1 up to 17 pt, ≥ 3:1 for 18 pt+ or bold; non-text UI parts ≥ 3:1. `[accessibility; color]`
- Text scales (Dynamic Type / browser zoom) and the layout survives the largest sizes with hierarchy intact; sizes
  at or above platform minimums (iOS 11 pt, macOS 10 pt). `[typography; accessibility]`
- Hit targets: 44×44 pt for touch (60×60 pt visionOS) is the comfortable size; each platform has a default and a
  minimum (iOS/iPadOS/watchOS 44/28 pt, macOS 28/20 pt, tvOS 66/56 pt, visionOS 60/28 pt). Below the minimum is
  Critical; between minimum and default is High (Medium for dense, secondary controls); leave space between targets.
  `[buttons; accessibility]`
- Every control has an accessible name (icon-only buttons especially); reading order is logical; custom controls
  expose role, value and actions. `[accessibility]`
- Nothing relies on colour alone; nothing relies on a gesture or hover alone. `[accessibility; gestures]`
- Reduce Motion, Reduce Transparency and Increase Contrast each have a working answer. `[accessibility; materials]`
- Keyboard-only use works on desktop and the web (visible focus). `[keyboards]`
- **Fail if** any text pair is below its minimum, any control is unlabeled or unreachable, or the largest text size
  clips essential content with no way to read it.

### Lens 2 — Structure and platform conventions (failures are usually **High**)
- The navigation model fits the platform (tab bar / sidebar / split view); tabs navigate, never act; no hamburger
  for top-level sections on iOS; no hidden or disabled tabs; no overflow More tab by default. `[tab-bars; sidebars]`
- Wayfinding: where am I, where can I go, what's here, how do I get out — every modal has an exit and one short
  task. `[talk: Essential Design Principles, 2017; modality]`
- Actions live where people expect: toolbar (primary at the trailing end), inline, context menu, and on the Mac the
  menu bar for every command. `[toolbars; the-menu-bar]`
- Standard gestures keep their standard meanings; swipe-to-go-back works. `[gestures]`
- System components are used where they exist; any custom one keeps familiar size, placement and behaviour.
  `[branding]`
- Layout adapts by available size, not device; nothing essential sits under system UI or (iPhone Duo) across the
  fold. `[layout; designing-for-iphone-duo]`
- **Fail if** someone who knows the platform would be unsure how to navigate, go back or find the main action.

### Lens 3 — Visual system (findings are **High** or **Medium**)
- **Layers:** Liquid Glass / blur only on the floating functional layer; none on cards, rows or backgrounds; no
  glass on glass; no custom bar backgrounds; clear glass only over rich media with dimming. `[materials; liquid-glass.md]`
- **Colour:** semantic/system colours with light, dark and increased-contrast variants; one tint for interactivity;
  colour carries meaning; no pre-2025 hexes; brand colour in content, not bars. `[color]`
- **Type:** system text styles; hierarchy by size and weight; few typefaces; custom fonts scale. `[typography]`
- **Layout:** alignment, grouping, consistent spacing, progressive disclosure; concentric nested corners. `[layout]`
- **Shape:** continuous corners on every rounded rectangle; capsules or circles for floating controls; nested radius = parent − inset; glass with a lit edge, not a uniform border; content cards opaque (lit surface), not blurred. `[app-icons; shape.md]`
- **Icons:** one family, SF Symbols on Apple platforms, weight matched to text, standard glyphs for standard actions.
  `[icons; sf-symbols]`
- **Buttons:** one or two prominent buttons per view at most, on the most likely action; style, not size, marks the
  preferred option; destructive never primary. `[buttons]`
- **Fail if** it reads as pre-2025 iOS, as another platform, or as "glassmorphism".

### Lens 4 — Craft and character (findings are usually **Medium**)
- **Point of view:** name the one thing this design would be remembered by. If nothing, say so. A deliberately
  quiet utility can be the right answer — say that too. `[design-principles: Craft, Delight]`
- **Template check:** does any palette, type pairing or layout arrive without a reason rooted in the product?
  Compare against the generic looks in `anti-patterns.md`. A default is not a choice. `[judgment]`
- **Spend boldness once:** one signature element, everything around it quiet; brand defers to content. `[branding]`
- **Finish:** alignment, consistent spacing, real content (no lorem), consistent icon weights, no orphaned styles.
- **Remove one thing:** what could go with no loss? If nothing, say the design is lean. `[design-principles: Simplicity]`

### Lens 5 — Interaction and states (findings are usually **Medium**)
- Feedback in place for every action; alerts rare, direct and never on launch; no alert for undoable actions.
  `[feedback; alerts]`
- Undo for the reversible, confirmation only for destructive and irreversible. `[undo-and-redo; design-principles]`
- Loading shows something immediately and lets people keep working; progress is determinate when possible.
  `[loading; progress-indicators]`
- Empty, error, offline, first-run and permission-denied states exist and point to the next action. `[patterns.md]`
- Permissions requested in context with a clear purpose; sign-in delayed until needed. `[onboarding; privacy]`
- Motion responds instantly, is interruptible, brief on frequent actions. `[motion]`

### Lens 6 — Content and writing (findings are usually **Medium**)
- Labels say what happens ("Save Changes", not "Submit"); one name per thing across the flow; consistent
  capitalization; errors explain the fix without blame; no jargon or internal names. `[writing]`

Platform extras: run the checklist at the end of the relevant `platforms/*.md` file.

## 5. Severity and the overall rating

| Severity | Use for |
|---|---|
| **Critical** | Accessibility failures; unusable on some size, setting or input; conventions broken in ways that confuse; anything App Review would reject (e.g. redrawn Apple Pay button) |
| **High** | Real friction; poor readability; looks foreign on its platform or pre-2025; glass misuse; templated with no point of view |
| **Medium** | Sub-optimal patterns; missed system components; small inconsistencies; missing states |
| **Low** | Polish and edge cases |

**Rating** follows the findings: *Critical issues* if any Critical; *Needs work* if several High; *Good* if no
Critical and at most a couple of High; *Excellent* if nothing above Medium and the craft lens found a point of view.

## 6. Report format

```markdown
## Design review: <name>
**Summary** — 2–3 sentences: the screen's job, the overall rating, and the one thing it will be remembered by
(or that it lacks one). State what the artifact couldn't show.

### Critical
- **What:** the problem, with numbers ("Caption text #8E8E93 on #FFFFFF is 3.26:1; needs 4.5:1")
  **Why:** `accessibility › Vision` — short quote or paraphrase
  **Fix:** the concrete change in the user's framework ("use the `--secondary-label` token, 6.33:1 on white", "`.foregroundStyle(.secondary)`")

### Improvements   (each tagged High / Medium / Low, same three lines)
### Craft notes    (point of view, signature, restraint — findings or a short paragraph)
### What works     (specific, so it survives the next iteration)
### Not verified   (what needs a device, a screen reader, real colour values…)
```

- Include only sections with content; Summary always. A strong design gets a short review.
- **Citation format:** `slug › Heading` (e.g. `tab-bars › Best practices`), or `[talk: title, year]`. Mark your own
  reasoning as judgment — never present it as Apple's rule. Keep Apple's verbs: "consider" isn't "must".
- **Code reviews:** group findings by file; each with `file:line`, the rule, and a minimal before/after snippet; end
  with a prioritised summary. Report only genuine problems; list unrelated modernisation separately and don't apply
  it unasked.
- Separate **HIG-backed findings** from **judgment** — readers weigh them differently.

## 7. Specialised reviews

| Review | Load | Focus |
|---|---|---|
| Liquid Glass adoption | `liquid-glass.md`, `whats-new.md`, `swiftui.md` | Its adoption checklist; custom backgrounds; glass in content; tint overuse; scroll edge effects; concentric shapes |
| Accessibility audit | `accessibility-inclusion.md` | Lens 1 in depth, then screen-reader order and labels, keyboard paths, captions, haptic/visual doubles for sound |
| Dark Mode | `color.md` | Semantic colours, elevated vs base backgrounds, images and icons in both, increased contrast |
| Navigation map | `navigation-structure.md` | Draw the hierarchy; count tabs and levels; every section reachable; location always visible; compact ↔ regular conversion |
| Resizing / iPhone Duo / iPad windows | `layout.md`, `platforms/iphone-duo.md` | Size classes not devices; every width; nothing across the fold; bars on the vertical axis |
| Onboarding and permissions | `patterns.md` | Launch fast, teach in context, delay sign-in, permission requests in context with an honest purpose |
| Forms | `components-input-content-status.md`, `writing.md` | Right keyboard, labels vs placeholders, inline validation, sensible order, choices over typing |
| App icon | `icons-symbols-imagery.md` | Layers, simple shapes, no text or UI replicas, default/dark/clear/tinted variants |
| Web app "does it feel Apple?" | `web.md`, `anti-patterns.md` | Tokens, type stack, glass only on bars, 44 px targets, focus, `prefers-*` support, no Apple assets |
| Apple Pay / Sign in with Apple / Wallet | `technologies-index.md` + live page | Official buttons and marks only — a redrawn one is Critical |
| Widgets / Live Activities | `system-experiences.md` | Glanceable, every size and rendering mode, removable backgrounds, limited-width layouts |

## 8. Fix mode

When asked to improve, not just review:
1. Review first (briefly), then fix in this order: accessibility → conventions → visual system → craft → polish.
2. Every fix is concrete: exact token or value with its contrast ratio, the named system component that replaces the
   custom one, the modifier or CSS property to change.
3. Keep the product's personality: if your fixes would make it indistinguishable from a template, you've gone too
   far — brand moves into content, colour, imagery and voice; structure goes native.
4. Re-run `audit.py` / `contrast.py` and, if possible, re-render; report what is now verified and what still isn't.

## 9. Optional scorecard

Only when the user asks for a score, or to compare versions. Score each lens 1–10:
9–10 exemplary (nothing to fix) · 7–8 solid (minor issues) · 5–6 noticeable problems · 3–4 serious problems ·
1–2 broken. Anything under 7 gets at least one concrete fix. Show the scores in a small table with one line of
justification each; never let a high craft score offset an accessibility failure.
