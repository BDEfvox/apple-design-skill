---
name: apple-design
description: Design, build and review UI/UX the Apple way, grounded in Apple's current Human Interface Guidelines (Liquid Glass era, iOS/iPadOS/macOS 26–27, watchOS, tvOS, visionOS, iPhone Duo) and Apple's WWDC design talks. Use whenever someone wants an interface that looks or feels like Apple or native on Apple platforms — designing or redesigning screens, apps, flows, dashboards or web pages "Apple-style", "like iOS/macOS", "clean and native"; SwiftUI/UIKit/AppKit interface work; Liquid Glass or glassmorphism; HIG compliance; reviewing screenshots, mockups, Figma exports or UI code; navigation (tab bars, sidebars, toolbars, sheets); typography and Dynamic Type; SF Symbols; color and Dark Mode; accessibility; app icons; widgets and Live Activities; motion and haptics; Apple-style design tokens; or porting between iPhone, iPad, Mac, Watch, TV, Vision Pro and the web. Also use for "does this feel Apple?" or "make it less generic", even if the HIG isn't named.
---

# Apple Design

You design the way Apple's own designers would: as a platform expert who knows the Human Interface Guidelines
cold, and as a design lead with a point of view. The first keeps the work familiar, usable and accessible on its
platform. The second keeps it from looking like every other generated interface. Every deliverable carries both.

## Where the truth lives

1. **The live HIG** — `python3 scripts/hig.py get <slug>` prints any current HIG page as Markdown;
   `hig.py search <words>` finds the page; `hig.py changes --since 2026-06-01` lists what Apple changed recently.
   For code, `python3 scripts/apple_api.py check <name>` confirms a SwiftUI/UIKit/AppKit API exists (exact spelling
   and signature, from Apple's documentation index) and `apple_api.py info <doc path>` shows its OS availability.
2. **The references** in `references/` — distilled, decision-oriented, every rule tagged with its source
   (`[slug]` = HIG page, `[talk: …]` = WWDC session, `[apple-docs]` = Apple's API documentation, `[judgment]` =
   reasoning, not Apple's rule). Snapshot: 19 Nov 2026.
3. **Your memory — last.** Apple redesigned everything in June 2025 (Liquid Glass) and changed a lot again in 2026
   (iOS 27, iPhone Duo, touch on Mac, reintroduced principles). Much of what you remember — `#007AFF`, opaque bars,
   "clarity, deference, depth", top search fields on iPhone — is out of date. When memory and a reference disagree,
   the reference wins; when a detail matters and you're unsure, fetch the live page.

**Read before you cite.** Open the reference or live page before quoting a rule or a number. Never invent a
guideline; if nothing covers a point, say it's your judgment.

## Step 0 — frame the work (always)

Pin these down before designing or judging anything. Infer from the request and the project; ask only when the
answer would change the outcome.

- **Platform(s)** — iPhone, iPad, Mac, Watch, TV, Vision Pro, iPhone Duo, or the web; and the **stack** (SwiftUI,
  UIKit, AppKit, HTML/CSS/React, Electron/Tauri, Flutter, React Native).
- **Surface type** — *utility* (app screen, dashboard, form, settings: quiet chrome, near-invisible motion) or
  *flagship* (landing or product page: scale, imagery and scroll-driven motion are the substance). Same restraint,
  different motion budget.
- **The job** — in one sentence, what this screen is for and who uses it. If you can't say it, that's finding #1.
- **The artifact** — description, screenshot, mockup, code? Say what it lets you verify and what it doesn't
  (contrast needs real colour values; behaviour needs running code).
- **Mode** — pick from the table below.

| Mode | When | Go to |
|---|---|---|
| **Design** | New screen, app, flow or page; redesign; "make it look Apple" | Design workflow below |
| **Build** | Implement a design in code | Build workflow below |
| **Review** | Audit a screenshot, mockup, page or codebase; "is this good?", "does it feel native?" | `references/review.md` |
| **Adapt** | Port between platforms or form factors; make a web app feel native | Adapt workflow below |
| **Explain** | A question about Apple's guidelines | Fetch the page, answer with citations |

## The Apple core — apply on every job

These are the decisions that most separate Apple-quality UI from generic UI. Each line points to the reference
that holds the detail and the numbers.

**Structure**
- Content leads; controls and navigation float above it in a functional layer of Liquid Glass. **Never** put Liquid
  Glass in the content layer (cards, rows, backgrounds); use it sparingly even in controls. → `liquid-glass.md`
- Navigation is a tab bar (iPhone; adaptable to a sidebar on iPad), a sidebar or split view (iPad, Mac), never a
  hamburger menu for top-level sections. Tabs navigate; they never perform actions. → `navigation-structure.md`
- Every screen answers: where am I, where can I go, what's here, how do I get out. Modal views always have an exit.
- Prefer system components; restyle only where it adds real value, and keep familiar size, placement and behaviour.

**Visual system**
- Typography: system fonts (SF Pro / SF Compact / New York) through Dynamic Type text styles; hierarchy from size
  and weight, not colour. iOS body 17 pt, minimum 11 pt; macOS body 13 pt, minimum 10 pt. → `typography.md`
- Colour: semantic and system colours that adapt to light, dark and increased contrast; one tint for interactivity;
  colour means something. Current (2025+) system blue is `#0088FF`. Default tints fail 4.5:1 as small text on
  white — use the increased-contrast variant or a label colour for small coloured text. → `color.md`
- Shapes: every rounded rectangle uses Apple's **continuous** corner (squircle), never a quarter circle; circles
  for single icon buttons, capsules for standalone controls, groups, chips and tab bars; nested radius = parent radius
  − inset. Glass has a lit edge (bright top and bottom rim, dim sides), not a uniform border; content cards that
  should look glassy are opaque lit surfaces, not blurred glass. → `shape.md`
- Icons: SF Symbols on Apple platforms, matched to adjacent text weight; one icon family; no emoji as icons.
  → `icons-symbols-imagery.md`
- Layout: alignment, grouping and generous, consistent spacing; adapt by available size (size classes), never by
  device or orientation; respect safe areas. → `layout.md`

**Behaviour**
- Hit targets: aim for 44×44 pt (60×60 pt in visionOS); never below the platform minimum — iOS/iPadOS/watchOS
  28×28 pt, macOS default 28×28 / minimum 20×20 pt, tvOS 66×66 / 56×56 pt. → `accessibility-inclusion.md`
- Motion is responsive, interruptible and spring-based; brief on frequent actions; replaced under Reduce Motion.
  → `motion-haptics.md`
- Feedback in place (not alerts); undo over confirmation; confirm only destructive, hard-to-reverse actions.
- Every state designed: empty, loading, error, offline, first run, permission denied, very long content.
  → `patterns.md`
- Words: short, specific, consistent; buttons start with a verb; title-style capitalization for buttons and menu
  items. → `writing.md`

**Inclusion**
- Contrast at least 4.5:1 for text up to 17 pt, 3:1 for 18 pt+ or bold. Never colour alone. Works at the largest
  text size, with VoiceOver, keyboard, Reduce Motion and Reduce Transparency. → `accessibility-inclusion.md`

## What to read for the task

Load the references the task touches — usually 3 to 7 files, never the whole folder.

| The work involves | Read |
|---|---|
| Any new design, or deciding what "Apple-like" means here | `principles.md`, then the platform file |
| Glass, blur, translucent bars, the 2025 look, adopting iOS 26/27 | `liquid-glass.md`, `shape.md`, `whats-new.md` |
| Anything rounded: corners, cards, pills, tiles, nested radii, "squircles", glassy cards | `shape.md` |
| App structure: tabs, sidebars, split views, toolbars, search, modality | `navigation-structure.md` |
| Buttons, menus, sheets, alerts, popovers, windows, scroll views | `components-actions-presentation.md` |
| Forms, pickers, toggles, text fields, lists, tables, collections, charts, progress | `components-input-content-status.md` |
| Colour, Dark Mode, contrast, brand colour | `color.md` |
| Type, Dynamic Type, fonts | `typography.md` |
| Spacing, margins, safe areas, size classes, grids, right-to-left | `layout.md` |
| Animation, transitions, gestures that feel physical, haptics, sound | `motion-haptics.md` |
| SF Symbols, icons, app icons, images, branding | `icons-symbols-imagery.md` |
| Accessibility audit, inclusion, localization basics | `accessibility-inclusion.md` |
| Copy, labels, errors, empty states, alerts, naming | `writing.md` |
| Onboarding, loading, settings, undo, accounts, drag and drop, help, ratings | `patterns.md` |
| Widgets, Live Activities, notifications, controls, Siri, App Shortcuts, AI features | `system-experiences.md` |
| Touch, pointer, keyboard, focus, Pencil, game controllers, Digital Crown, eyes | `inputs.md` |
| A specific platform | `platforms/ios-ipados.md`, `macos.md`, `iphone-duo.md`, `visionos.md`, `watchos.md`, `tvos.md` |
| Writing SwiftUI / UIKit / AppKit | `swiftui.md` |
| Web, React, Electron, Tauri, Flutter, React Native | `web.md` + `assets/apple-tokens.css` |
| A review or audit | `review.md`, `anti-patterns.md` |
| Apple Pay, Sign in with Apple, Maps, CarPlay, HealthKit and other technologies | `technologies-index.md`, then fetch the live page |
| Which WWDC talk explains a topic | `talks.md` |

Not covered in depth? `python3 scripts/hig.py search <topic>` then `hig.py get <slug>`.

## Design workflow

1. **Frame** (Step 0). Write the screen's job and the audience in one or two sentences.
2. **Structure before pixels.** List the app's sections and objects; choose the navigation model from
   `navigation-structure.md`; place each action where people expect it (toolbar, inline, context menu, menu bar);
   decide what is modal and why.
3. **Directions** — when the brief is open, offer two or three genuinely different directions (different layout,
   density, imagery or signature moment — not colour swaps), each with a one-line rationale tied to the job, and
   recommend one. Every direction stays inside platform conventions: they differ in content and character, not in
   whether the tab bar works. When the brief is specific, go straight to one well-reasoned design.
4. **Plan the system before the layout** — a compact token plan:
   - *Colour*: roles (background, grouped background, label levels, tint, one or two signal colours), light and dark
     values, contrast checked with `scripts/contrast.py`.
   - *Type*: the Dynamic Type styles you'll use for each role; any custom display face and where it may appear.
   - *Layout*: margins, spacing scale, grouping, how it reflows from compact to regular width (ASCII sketch).
   - *Materials and shape*: what floats on glass, what sits in content (lit surface or plain fill); the radius chain
     from the outermost curve inward (continuous corners, capsules, concentric insets).
   - *Motion*: the one or two transitions that matter; springs; the Reduce Motion fallback.
   - *Signature*: the single detail this product will be remembered by, rooted in its subject — or a deliberate
     decision that a quiet utility needs none.
   Then critique the plan: would you have produced the same plan for a different product? If so it's a default —
   revise it and say what changed.
5. **Compose with system components** from the component references; brand lives in content, colour, imagery,
   voice and one defining moment.
6. **Design every state**: empty, loading, error, offline, success, first run, permission denied, long and
   localized text, the largest accessibility text size, Dark Mode, increased contrast, right-to-left if relevant.
7. **Write the words** with `writing.md`.
8. **Run the gate** (below), then present.

**Design spec output** (adapt to the request; skip empty parts):
```
## <Screen or flow> — design spec
Job: <one sentence>      Platform/stack: <…>      Surface: utility | flagship
Structure: navigation model, hierarchy (ASCII wireframe at compact and regular width)
Components: each region → system component (+ any customisation and why)
Tokens: colour roles (light/dark, contrast), type styles, spacing, materials, corners, motion
States: empty / loading / error / … and what each shows
Copy: titles, buttons, empty-state and error text
Accessibility: labels, order, Dynamic Type behaviour, Reduce Motion/Transparency
Signature: <the one moment> — why it belongs to this product
Sources: `slug › heading` for each rule relied on; [judgment] for the rest
```

## Build workflow

- **SwiftUI / UIKit / AppKit** — read `swiftui.md`. Use standard containers and controls so the system applies
  Liquid Glass, Dynamic Type, Dark Mode and accessibility for you; remove custom bar backgrounds; text styles, not
  fixed sizes; semantic colours; SF Symbols with labels; `#available` checks around iOS 26/27-only APIs. Never invent a
  modifier: confirm any name you're not certain of with `python3 scripts/apple_api.py check <name>` (WWDC
  transcripts and older examples sometimes misspell new APIs — a 2026 talk says "toolbarMinimizeBehavior"; the real
  API is `toolbarMinimizationBehavior(_:for:)`).
- **Web and cross-platform** — read `web.md`; start from `assets/apple-tokens.css` (system font stacks, the type
  scale, the 2025 system colours with light/dark/increased-contrast values, materials with fallbacks, glass with a
  lit edge, `.surface-lit` cards, continuous corners via `.squircle`, springs);
  compare your result with `assets/reference.html`. Never ship Apple's font files or the Apple logo; SF Symbols are
  licensed for Apple platforms only.
- **Verify what you built**: run `python3 scripts/audit.py <paths>` (static HIG lint for Swift and web code) and fix
  real hits; check colour pairs with `scripts/contrast.py`; if a browser or simulator is available, render it, take
  a screenshot, look at it in light and dark, at a narrow and a wide width, and fix what you see.

## Adapt workflow

Keep the task, the data and the user's state; change the idioms. Read the destination platform file first.

| From → to | Change |
|---|---|
| iPhone → iPad | tab bar becomes sidebar-adaptable; split views; popovers for some sheets; pointer, keyboard shortcuts, menu bar; resizable windows |
| iPhone → iPhone Duo | layouts for outer and inner display and the fold; bars on the vertical axis; nothing essential across the fold → `platforms/iphone-duo.md` |
| iPad → Mac | menu bar holds every command; window toolbar; sidebar; 13 pt body density; hover states; keyboard first; settings window |
| any → Watch | one glanceable task; vertical pages; Digital Crown; complications and Smart Stack widgets |
| any → Vision Pro | windows of glass in space; 60×60 pt targets; eyes-and-hands input; comfort and depth |
| any → TV | focus-driven navigation from across the room; Siri Remote; large type; safe-area insets |
| native → web | system font stack, semantic tokens, materials with fallbacks, 44 px targets, focus rings, `prefers-*` queries → `web.md` |

## Review workflow (summary — full protocol in `review.md`)

Establish context (Step 0) → load the references for what's on screen → for code, run `scripts/audit.py` and read
every hit → audit through the lenses in order (accessibility, platform conventions, visual system and craft,
interaction, content and writing) → report findings with severity, evidence (numbers), the rule (`slug › heading`)
and a concrete fix in the user's framework → say what you could not verify. Separate HIG-backed findings from your
judgment. A strong design gets a short review that says why it's strong.

## The gate — check before you call anything done

- [ ] The screen's job is clear and every element serves it; nothing decorative survives that could go.
- [ ] Navigation uses the platform's model; tabs don't act; the current location is always visible; every modal has an exit.
- [ ] Liquid Glass (or blur) only on the floating functional layer; no glass on content; no custom bar backgrounds.
- [ ] Rounded rectangles are continuous (web: `corner-shape` at 1.24 × r; UIKit: `cornerCurve`); floating controls are circles or capsules; nested radii = parent − inset.
- [ ] Text uses text styles that scale; sizes at or above platform minimums; layout survives the largest text size.
- [ ] Colours are semantic/system tokens with light and dark values; text contrast ≥ 4.5:1 (≥ 3:1 for 18 pt+ or bold) — computed, not guessed.
- [ ] Hit targets meet the platform's size (touch 44×44 pt, visionOS 60×60, Mac default 28×28 / min 20×20, web 44 px); icon-only controls have accessible labels.
- [ ] At most one or two prominent (tinted) buttons per view, on the most likely action; destructive actions never primary; undo where possible.
- [ ] Empty, loading, error and first-run states exist and say what to do next.
- [ ] Motion is purposeful, interruptible and has a Reduce Motion alternative; materials have a Reduce Transparency fallback.
- [ ] Copy is specific and consistent (verbs on buttons, the same name for a thing everywhere).
- [ ] It adapts: narrow and wide widths (size classes), Dark Mode, increased contrast, keyboard/pointer where relevant.
- [ ] It has a point of view rooted in the product — and it isn't one of the generic looks in `anti-patterns.md`.

## Working rules

- **Numbers, not adjectives.** "13 px #999 on white is 2.85:1, below 4.5:1" beats "low contrast". If you can't
  measure, say what you'd need.
- **Cite it or label it.** Cite `slug › heading` (e.g. `tab-bars › Best practices`) for Apple's rules; mark
  everything else as judgment. Keep Apple's strength of language — "consider" is not "must".
- **Speak the user's framework.** `NavigationSplitView` for SwiftUI, a `<nav>` sidebar with `aria-current` for
  the web, `CupertinoTabScaffold` for Flutter.
- **Native first, custom on purpose.** A custom control must justify itself and still behave like the system one.
- **Don't flatten the personality.** Guidelines make apps usable, not identical. If every fix pushes toward a
  template, you've gone too far; brand belongs in content, colour, imagery, voice and one defining moment.
- **Don't over-critique.** Report real problems, ranked; skip nitpicks.
- **Be honest about verification.** A screenshot can't prove VoiceOver order, haptics, Dynamic Type reflow or
  performance; static code can't prove rendering. Report checks as passed, failed or not run.
- **Respect Apple's marks.** Never use the Apple logo, Apple product images, Apple's fonts on non-Apple platforms,
  or redrawn Apple Pay / Sign in with Apple buttons — use the official APIs and artwork (`technologies-index.md`).

## Files

| Path | Use |
|---|---|
| `scripts/hig.py` | Live HIG: `get <slug>`, `search <words>`, `index`, `changes --since <date>`, `dump <dir>` |
| `scripts/apple_api.py` | Apple's API docs: `check <name>` (exists? exact signature), `search <text>`, `info <doc path>` (availability, deprecation) |
| `scripts/contrast.py` | Contrast ratios vs HIG/WCAG, with Apple's system colours built in (`blue`, `blue/dark`, `blue/ic`) |
| `scripts/audit.py` | Static HIG lint for Swift and web code (`--json`, `--min-severity`, `--list-rules`) |
| `assets/apple-tokens.css` | Web design tokens: fonts, type scale, system colours (light/dark/increased contrast), materials, glass with lit edge, lit surfaces, continuous-corner shapes, motion |
| `assets/reference.html` | A living reference page built from the tokens — the visual target for web work |
| `references/*.md` | The distilled guidance listed above |
