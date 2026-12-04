# Anti-patterns: what makes UI look un-Apple or machine-made

> **Sources:** HIG `materials`, `color`, `buttons`, `tab-bars`, `toolbars`, `branding`, `alerts`, `onboarding`,
> `design-principles`, `typography`, `layout` (snapshot 19 Nov 2026) · Talks: Discoverable design (2021), Meet Liquid
> Glass (2025), Communicate your brand identity on iOS (2026) · plus the errors found across 20 public "Apple design"
> skills (`research/repo-comparison.md` in the project) · **Live check:** `python3 scripts/hig.py get <slug>`

Use this file as a last pass before presenting a design, and as the "template check" in a review. Each row says what
to do instead. `[judgment]` rows are taste and experience, not Apple rules — present them as such.

## Contents
1. Stale Apple — the pre-2025 look
2. Other platforms' idioms in an Apple context
3. Generated-UI clichés
4. Behaviour that fights the platform
5. Accessibility traps
6. "Apple rules" that aren't Apple's
7. Using Apple's assets

## 1. Stale Apple — the pre-2025 look

Most training data and public examples show iOS 7–18. Since June 2025 these read as old:

| Looks like | Instead | Source |
|---|---|---|
| Opaque, coloured or branded navigation/tab bars | Bars float on Liquid Glass; colour lives in the content beneath | `[toolbars; talk: Communicate your brand identity on iOS, 2026]` |
| `#007AFF`, `#FF3B30`, `#FF9500`, `#34C759`-era palettes copied as hex | System colours by name; 2025 values (blue `#0088FF`) only where you must use hex | `[color]` |
| Hairline under every bar; drop shadow under the nav bar | Scroll edge effect — only where floating UI overlaps scrolling content | `[scroll-views]` |
| Full-width rectangular buttons glued to screen edges | Capsules with margin from the edge; concentric shapes when nested | `[talk: Get to know the new design system, 2025]` |
| Arbitrary radii on nested elements ("pinched" corners) | Inner radius = outer radius minus padding | `[talk: Get to know the new design system, 2025]` |
| Quarter-circle corners (plain CSS `border-radius`, UIKit layers without `cornerCurve`) | Continuous corners everywhere; web: `corner-shape: superellipse(1.38)` at 1.24 × r (`shape.md`) | `[app-icons]` `[apple-docs]` |
| Search bar always parked under the large title on iPhone | Search tab, or search in a toolbar (often the bottom) | `[search-fields]` |
| Tinted icons everywhere in toolbars | Monochrome bar items; tint only the primary action | `[color; toolbars]` |
| Flat single-layer app icon | Layered icon with default, dark, clear and tinted variants | `[app-icons]` |
| Layout switched by "iPhone vs iPad" or orientation | Size classes and available width; every app resizable | `[layout]` |
| Menus that depend on icons | Text-first menu items (icons may be hidden in iOS 27 contexts) | `[menus; talk: What's new in SwiftUI, 2026]` |

## 2. Other platforms' idioms in an Apple context

| Idiom | Why it reads as foreign | Instead | Source |
|---|---|---|---|
| Hamburger menu / navigation drawer for top-level sections | Hides what the app does; Apple's testing found people unsure what was inside | Tab bar (iPhone), sidebar (iPad, Mac) | `[talk: Discoverable design, 2021; tab-bars]` |
| Floating action button | Material pattern | Primary action in the toolbar (trailing, prominent) or inline | `[toolbars]` `[judgment]` |
| Ripple effects, 48 dp targets, Roboto, Material elevation shadows | Android visual language | Press states, 44×44 pt targets, SF/system fonts, materials and layering | `[buttons; typography]` `[judgment]` |
| Toasts / snackbars for routine confirmation | Not an Apple component; vanishes before people read it | Feedback in place (row updates, inline status), or nothing when the result is visible | `[feedback]` `[judgment]` |
| Underlined blue text links inside native app UI | Web idiom | Buttons, rows with chevrons, or tinted text buttons | `[judgment]` |
| Custom "‹ Back" capsule with text | Duplicates and fights the system Back button | The standard Back button and swipe-to-go-back | `[toolbars]` |
| Right-click-only or hover-only features on iPad/touch Macs | Unreachable by touch | Visible controls, context menus with long-press/secondary click, reveal on touch too | `[pointing-devices; gestures]` |
| Settings as a giant scrolling web form | Not how Apple groups settings | Inset grouped list, sections with footers; macOS Settings window with panes | `[settings]` |
| Dark-only "pro" theme with no light mode | Ignores the person's appearance choice | Support both; never force one appearance app-wide | `[dark-mode]` |

## 3. Generated-UI clichés

These patterns signal "an AI made this" more than any rule violation. They're judgment, not HIG — but they are why
designs feel generic. `[judgment]` throughout unless tagged.

| Cliché | Instead |
|---|---|
| **Glass everywhere** — frosted cards, frosted panels, frosted page backgrounds ("glassmorphism") | Glass only for the floating control layer; content on solid or standard-material surfaces `[materials]` |
| **Frosted-pane glass** — white 20 % fill, uniform 1 px white border, big blur, square-ish corners | Lit edge (bright top and bottom, dim sides), dark outer hairline, mostly-backdrop fill, capsule or circle shape (`shape.md` §4) `[judgment] (measured)` |
| **Card soup with one radius** — every box 12 px, nested boxes 12 px, buttons 12 px | Capsules and circles float; continuous rounded rectangles hold content; nested radius = parent − inset `[talk: Get to know the new design system, 2025]` |
| **Fragmented cards** — every item in its own bordered, tinted card, often with a coloured left bar | One grouped surface with separators (inset grouped list); cards only for truly independent objects |
| **Gradient text, purple-to-blue gradient heroes, neon glows** | Solid colour type; one accent; imagery from the product |
| **The three-up feature grid** of identical icon + title + blurb cards | Show the actual product; vary scale and rhythm; one idea per section |
| **Big number over a tiny label** stat tiles everywhere, invented "data-rich" numbers | Only numbers that mean something, in tabular figures, with context |
| **Template palettes**: warm cream + high-contrast serif + terracotta; near-black + one acid accent; hairline broadsheet with zero radius | A palette with a reason rooted in the subject; on Apple platforms, semantic colours plus one tint |
| **Emoji as icons**; mixed icon sets; icons on every row for decoration | SF Symbols (Apple platforms) or one open icon family on the web, used where they aid recognition `[icons]` |
| **Eyebrow labels and 01 / 02 / 03 markers** on content that isn't a sequence | Structure that says something true; numbers only for real sequences |
| **Everything centred**, everything the same size, timid even padding | Leading-aligned reading order, clear hierarchy, generous space where it groups and separates `[layout]` |
| **Decoration that does nothing**: blobs, noise textures, shadows on flat items, animated gradients | Remove it; spend boldness on one signature moment tied to the product `[design-principles: Delight]` |
| **Inter / Roboto as "the Apple font"** on the web | The system font stack (`system-ui, -apple-system…`) — see `web.md` |
| **Fake device chrome**, hand-drawn status bars and Dynamic Islands | Real screenshots in Apple's official device frames (Apple Design Resources), or no frame |
| **Placeholder copy** ("Lorem ipsum", "Welcome to the app!") | Real, specific content; empty states that say what to do next `[writing]` |

## 4. Behaviour that fights the platform

| Pattern | Instead | Source |
|---|---|---|
| Alert on launch; alert to confirm something undoable; alert as routine feedback | Feedback in place; undo; alerts only for important, actionable information | `[alerts; feedback]` |
| Onboarding carousel or forced tour before the app | Launch straight into content; teach in context; make any guided flow skippable | `[onboarding; design-principles]` |
| Permission prompts on first launch | Ask in context, when the feature needs it, with a clear purpose | `[privacy; design-principles]` |
| A tab that performs an action (e.g. "+" tab that opens a composer) | Tabs navigate; put the action in a toolbar | `[tab-bars]` |
| Hiding or disabling tabs when a section is empty | Keep tabs stable; explain the empty state inside | `[tab-bars]` |
| Several prominent buttons per view; a destructive button styled as primary | One or two prominent buttons on the likely action; destructive never primary | `[buttons]` |
| Modal flows with no visible way out | Cancel / Close always available | `[modality]` |
| Redefining standard gestures (swipe back, pinch) | Keep standard meanings; custom gestures only as shortcuts | `[gestures]` |
| Long, fixed-duration, non-interruptible animations on frequent actions | Brief, interruptible spring motion; less motion on frequent actions | `[motion]` |
| Colour-coded status in list values (red/green numbers everywhere) | Neutral values; colour only for genuine status, with a second cue | `[color; accessibility]` |

## 5. Accessibility traps

| Trap | Instead | Source |
|---|---|---|
| Grey-on-grey secondary text (e.g. `#8E8E93` on white = 3.26:1) | Label colours that pass 4.5:1 (check with `scripts/contrast.py`) | `[accessibility]` |
| Default tint as small text on white (system blue 3.52:1) | Increased-contrast tint (blue `#1E6EF4`, 4.57:1) or label colour | `[color]` |
| Fixed font sizes; 10–12 px body text on the web | Text styles / rem-based scale; body 17 pt (iOS), 13 pt (macOS) | `[typography]` |
| `outline: none`, no focus ring | Visible `:focus-visible` ring | `[keyboards]` |
| Icon-only buttons with no label | Accessible name on every control | `[accessibility]` |
| Information only in colour, only on hover, or only by gesture | A second cue; visible controls | `[accessibility]` |
| Autoplaying parallax and looping motion with no Reduce Motion path | Respect Reduce Motion; offer a static alternative | `[motion; accessibility]` |
| Blur behind text with no Reduce Transparency fallback | Opaque fallback | `[materials; accessibility]` |
| Zoom disabled on the web (`user-scalable=no`) | Allow zoom | `[judgment]` |

## 6. "Apple rules" that aren't Apple's

Public skills and blog posts repeat these as HIG. They're not in the current HIG — don't cite them as Apple's.

| Claim | Reality |
|---|---|
| "Apple uses an 8-pt grid" | The HIG says use consistent spacing; it defines no grid. A 4/8 scale is a fine convention — label it as yours. `[layout]` |
| "Use 3–5 tabs" / "max 5 tabs" | The current tab-bar page gives no count ("use the appropriate number"; avoid overflow). The macOS *tab view* control says avoid more than six. `[tab-bars; tab-views]` |
| "Clarity, deference and depth are Apple's principles" | The 2026 HIG lists eight: purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, delight. `[design-principles]` |
| "Animations should take 0.3 s" / fixed duration scales | The HIG gives no universal durations; Apple uses springs (duration + bounce). `[motion; talk: Animate with springs, 2023]` |
| "Liquid Glass = CSS glassmorphism" | Liquid Glass is a functional-layer material with lensing and adaptive behaviour; never for content. `[materials]` |
| "Only use Liquid Glass when asked" | Standard components adopt it automatically; *custom* glass should be sparing. `[materials]` |
| "Contrast must be 7:1" | HIG minimum: 4.5:1 up to 17 pt, 3:1 at 18 pt+ or bold (7:1 is WCAG AAA). `[accessibility]` |
| "`#F5F5F7` background and `#1D1D1F` text are Apple's UI colours" | Those are apple.com marketing-page values, not app UI tokens; apps use semantic colours. `[judgment]` |
| "SF Pro is fine to ship on the web" | Apple's fonts are licensed for Apple platforms; use the system font stack. `[judgment]` |
| Specific margins and row heights "from the HIG" (e.g. 16/20 pt margins, 44 pt rows) | Not stated in the current HIG snapshot; use system layout margins and list styles, or label values as your convention. `[layout; lists-and-tables]` |

## 7. Using Apple's assets

- Never use the Apple logo, Apple product photos or Apple trademarks as decoration in a generated UI. `[judgment]`
- Never redraw Apple Pay, Sign in with Apple, Wallet or other technology buttons and marks — use Apple's APIs and
  official artwork. `[apple-pay; sign-in-with-apple]`
- SF Symbols are for Apple-platform apps; symbols depicting Apple products can't be modified. On the web, use an
  open icon set with a similar stroke. `[sf-symbols]` `[judgment]`
- Device frames: use Apple's official Design Resources (and their licence terms) rather than hand-drawn bezels.
  `[judgment]`
