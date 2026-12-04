# Shape: continuous corners, capsules, concentricity and surfaces

> **Sources:** HIG `app-icons`, `toolbars`, `widgets`, `buttons`, `materials` (checked 4 Dec 2026) ·
> Talks: Get to know the new design system (2025), Meet Liquid Glass (2025), Build a UIKit app with the new design (2025), Build a SwiftUI app with the new design (2025), Modernize your AppKit app (2026), Design for spatial user interfaces (2023) ·
> Apple docs: `RoundedCornerStyle`, `RoundedRectangle`, `Shape.rect(cornerRadius:style:)`, `Capsule`, `ConcentricRectangle`, `Edge.Corner.Style`, `ContainerRelativeShape`, `CALayer.cornerCurve`, `UICornerConfiguration`, `UICornerRadius`, `NSViewCornerConfiguration` ·
> Web: CSS Borders and Box Decorations Level 4 (`corner-shape`), MDN, caniuse (Dec 2026) · Measurements: `research/corner-research.md`, `tools/fit_corner_shape.py`

Generated "Apple-style" UI most often gives itself away through its shapes: quarter-circle corners, the same radius on every nested box, and glass drawn as a white frosted rectangle. Read this file whenever you draw anything rounded. It covers the corner curve, which shape to use where, how nested radii relate, and how glass, cards and tags stack. Where glass is allowed is covered in `liquid-glass.md`; the CSS lives in `assets/apple-tokens.css` §6–7.

## Contents
1. The continuous corner
2. The shape vocabulary
3. Choosing radii: work from the outside in
4. Surfaces: glass, lit surfaces and plain fills
5. Anatomy of real screens
6. Native implementation (SwiftUI, UIKit, AppKit)
7. Web implementation
8. Mistakes and review checks

---

## 1. The continuous corner

An ordinary rounded corner is a quarter circle: a straight edge runs into an arc, and the curvature jumps from zero to 1/r at that point. Your eye sees the jump as a faint kink, and highlights along the edge show it plainly. Apple's corners are **continuous**: curvature ramps up from the straight edge, so the curve starts earlier (about 1.53 × r from the corner) and settles into the bend smoothly. People call this a squircle.

- **Apple uses one corner curve across hardware, icons and UI.** "The system applies masking to produce rounded corners that precisely match the curvature of other rounded interface elements throughout the system and the bezel of the physical device itself." `[app-icons]`
- **SwiftUI rounded rectangles are continuous by default.** `RoundedCornerStyle.continuous` is "Continuous curvature rounded rect corners"; `.circular` is "Quarter-circle rounded rect corners". `RoundedRectangle(cornerRadius:style:)`, `Shape.rect(cornerRadius:style:)` and `Capsule(style:)` all default to `.continuous`. `[apple-docs]`
- **UIKit and Core Animation are not.** `CALayer.cornerCurve` (iOS 13+) "Defaults to 'kCACornerCurveCircular'" (QuartzCore SDK header `CALayer.h`); set `.continuous`. iOS 26's `cornerConfiguration` is the modern route (§6). `[apple-docs]` (`apple_api.py` doesn't index QuartzCore, so it reports `cornerCurve` as missing. The property exists.)
- **Apple's own numbers:** `CALayer.cornerCurveExpansionFactor(.continuous)` returns **1.528665**: the continuous corner reaches 1.53 × r along each edge, against 1.0 for a circle. `[apple-docs] (run on the macOS 27 SDK)`
- **"Inner radius plus padding equals outer radius; set corners to continuous."** `[talk: Design for spatial user interfaces, 2023]`
- **Measured on iOS 26 screenshots:** a Shortcuts tile corner fits the continuous curve with 0.27 px RMS error, against 0.70 px for the best circle. A Piru panel fits at 0.27 vs 0.39 px, and a Piru card at 0.23 vs 0.31 px. `[judgment] (measured: research/corner-research.md)`

**When it shows.** The difference is up to 1.25 % of r in position, but the kink is what you notice. It is most visible on large radii (tiles, panels, sheets, icons) and wherever a lit edge or border follows the corner. Small radii (under ~8 pt) hardly differ.

## 2. The shape vocabulary

Apple's design system has three shape types: fixed, capsule and concentric `[talk: Get to know the new design system, 2025]`. In practice you pick from five:

| Shape | Geometry | Use | Seen in |
|---|---|---|---|
| **Circle** | width = height, capsule radius | Single icon-only buttons (Back, Close, Search, Compose), glass or plain | Shortcuts back button, Piru search, T3 compose |
| **Capsule** | radius = half the height | Standalone buttons, button rows, groups of bar buttons sharing one glass background, tab bars, search fields, text inputs, segmented controls, chips/tags, toasts | Home Screen "Search" pill, Piru's top-right action group and accessory bar, T3 tab bar and filter chips |
| **Continuous rounded rectangle** | fixed radius, continuous curve | Content containers: cards, tiles, panels, inset-grouped lists, popovers, alerts, sheets, widgets, app icons, vertical stacks of text buttons | Shortcuts tiles, Piru panel and cards, Home Screen folders, the Dock |
| **Concentric** | parent radius − inset | Anything nested inside a rounded container: a card in a panel, a button in a sheet, a selected item in a bar, artwork in a widget | Piru cards in the panel, T3 selected tab in the tab bar, icons in the Dock |
| **Fixed** | constant radius | Elements that never nest and never stand at a screen edge | Small tiles in list rows |

- **Prefer circular or capsule-shaped buttons; use rounded rectangles for text buttons in a vertical stack and capsules in a horizontal row.** The HIG says this on its visionOS buttons page; iOS 26's capsule bars follow the same logic. `[buttons]` `[judgment] (for iOS)`
- **Bordered macOS buttons are capsules by default.** Mini, Small and Medium keep rounded rectangles for density; Large is a capsule. `[talk: Get to know the new design system, 2025]`
- **A capsule is never a "rounded rectangle with a big radius".** Its ends are true half-circles at every size. Pick capsule or rounded rectangle on purpose. If a rounded rectangle's continuous radius would exceed about a third of its height, make it a capsule. `[judgment]`

## 3. Choosing radii: work from the outside in

Every radius on screen derives from the one outside it. Start at the outermost curve and subtract.

1. **Outermost curve.** On iPhone this is the display corner. Apple doesn't publish a single value; current iPhones measure roughly 55–62 pt `[judgment]`. On iPad and Mac it is the window. In a web page you choose it: the largest panel or sheet radius.
2. **Each nested shape:** `r_inner = r_outer − inset`, with a floor so tiny insets don't go square. "If a corner feels pinched or flared, the inner shape probably needs to be concentric." `[talk: Get to know the new design system, 2025]`
3. **Near a screen edge on phone, use a capsule with extra margin;** on iPad and Mac, a concentric shape aligned to the window edge. `[talk: Get to know the new design system, 2025]`
4. **Components that sit both nested and alone** take a concentric shape with a **fallback (minimum) radius**. `[talk: Get to know the new design system, 2025]`
5. **Custom bar components** need radii concentric with the bar's corners. Standard buttons, text fields, headers and footers already are. `[toolbars]`
6. **Widgets:** "Coordinate the corner radius of your content with the corner radius of the widget" via `ContainerRelativeShape`. `[widgets]`

**Starter scale for web and custom UI** (Apple-equivalent radii, which the tokens scale for the curve; `[judgment]`, anchored on measurements):

| Token | r | Typical element |
|---|---|---|
| `--radius-xs` | 6 | Small icon tiles in rows (a 30 px tile ≈ 7) |
| `--radius-sm` | 10 | Text fields in vertical forms, keys, small badges that aren't capsules |
| `--radius-md` | 14 | Compact cards, menu rows, sidebar selection |
| `--radius-lg` | 20 | Cards, inset-grouped lists, popovers |
| `--radius-xl` | 28 | Tiles and panels (a Shortcuts tile measures ≈ 28 pt), sidebars, alerts |
| `--radius-2xl` | 38 | Sheets and large panels near the screen edge |

**Worked chain (the Piru-style journal):** panel r 38 with 12 px padding → cards r 38 − 12 = 26 → tags are capsules (they don't nest a radius, so they are exempt). Piru itself measures panel ≈ 18 pt and card ≈ 15.5 pt at ≈ 6.5 pt inset, slightly rounder than strictly concentric (≈ 12 pt). That reads fine because the inset is small. Going rounder than concentric with a small inset is tolerable; going squarer, so that the corner pinches, never is. Default to strict concentric. `[judgment] (measured)`

## 4. Surfaces: glass, lit surfaces and plain fills

The look that makes iOS 26 apps feel right comes from three surface tiers stacked in the right order. Mixing them up produces glassmorphism slop.

| Tier | Layer | What it is | Examples |
|---|---|---|---|
| **Liquid Glass** | Functional (floats) | System glass; on the web, a backdrop blur with a lit edge | Tab bar, toolbar groups, floating circle buttons, accessory bar, sidebar, popovers |
| **Lit surface** | Content (scrolls) | An opaque fill, optionally tinted with the item's colour at 6–8 %, with the same lit edge as glass. **No backdrop blur.** | Piru's journal entries, cards in a panel, widget-like tiles |
| **Plain fill / recessed fill** | On top of either | A tint at low alpha, or a darker fill, inside a surface. Never glass on glass. | Tags ("oral"), selected tab in a glass bar, segmented selection, the play button on a Shortcuts tile |

- **Glass is only for the functional layer.** Cards, rows and panels get lit surfaces or plain fills. `[materials]` `[talk: Meet Liquid Glass, 2025]`
- **Things on top of glass use fills, transparency and vibrancy** so they read as part of the material. `[talk: Meet Liquid Glass, 2025]` A selected tab is a recessed capsule (T3: #070707 inside a #1D1D1D bar), not a second glass pill. `[judgment]` (measured)
- **The cards people call "glass pills" aren't glass.** Piru's cards sample as opaque #2B241E and #1E2728 on a #222 panel. They look glassy because of the lit edge and the tint, not because of blur. Build them as lit surfaces. `[judgment] (measured)`

**Anatomy of the glass look** (dark mode samples from Piru and T3; light mode mirrors it) `[judgment] (measured)`:
- **Fill:** mostly backdrop. Over black the bar reads #1B1B1B to #1D1D1D: dark grey, not white frost. `[judgment]` (measured)
- **Lit edge:** a 1 px rim, bright along the top (#535353 to #5A5A5A) **and** bottom (#555555), fading to almost nothing on the sides. It isn't a uniform border. `[judgment]` (measured)
- **Inner sheen:** a few pixels of light just inside the top and bottom edges, fading into the fill. `[judgment]` (measured)
- **Outer hairline:** a dark line just outside the shape (#121212 on black), then a soft, wide, low drop shadow. `[judgment]` (measured)
- **Symbols:** monochrome by default. Piru tints its glass symbols with the app accent (pink), which works because the accent means "this app's action". Keep it to one colour.

Lit surfaces copy that edge: bright top and bottom rim, dark side hairline, faint sheen. The tint and a fill that is a touch darker or lighter than the panel separate the card. Shadows aren't needed.

## 5. Anatomy of real screens

- **Home Screen.** Icons, folders and the Dock all share the continuous curve; the Dock is a large glass rounded rectangle concentric with the display, with icons inside at a matching inset. The Search pill is a capsule. `[judgment] (observed)`
- **Shortcuts.** Two-column tiles with continuous r ≈ 28 pt and a vertical gradient fill. The play button is a circle with a white fill at ~15 % (a fill on the tile, not glass). Bar buttons: a circle for Back, a capsule for "Select", a circular glass "+" floating at the bottom centre. `[judgment] (observed)`
- **New Shortcut (Apple Intelligence prompt).** One large continuous-corner card with a warm glow, a capsule text field, a circular close button. The keyboard keys are continuous rounded rectangles in a container whose top corners follow the display. `[judgment] (observed)`
- **Piru (Journal).** Timeline on the left; on the right a panel (r ≈ 18 pt) holding lit, tinted cards with capsule tags; the title centred; one glass capsule groups Filter and More at top right; at the bottom a glass circle, a glass capsule accessory (a mini dose curve, the item, "+") and a glass search circle; small capsule chips mark times on the timeline. `[judgment] (observed)`
- **T3 Code.** A glass capsule tab bar with a recessed, concentric selected capsule; a separate circular glass compose button beside it; filter chips are capsules with a fill and a hairline; list rows are plain (no cards), separated by space. In a thread: a circular back button, a glass capsule grouping three icons, and a capsule composer holding a circular send button. `[judgment] (observed)`

The pattern: **circles and capsules float, continuous rounded rectangles hold content, nested radii shrink by the inset, and nothing floating is a square-cornered box.**

## 6. Native implementation (SwiftUI, UIKit, AppKit)

Names checked against Apple's documentation on 4 Dec 2026 (`python3 scripts/apple_api.py check <name>`).

**SwiftUI**
```swift
// Continuous is the default: no style argument needed.
RoundedRectangle(cornerRadius: 20)                 // style: .continuous by default
.clipShape(.rect(cornerRadius: 20))                // replaces .cornerRadius(20), deprecated in iOS 27.3
.background(.fill.tertiary, in: .capsule)          // capsule tag

// Concentric with the container (iOS 26+), with a minimum when standing alone:
ConcentricRectangle(corners: .concentric(minimum: .fixed(12)), isUniform: true)
.containerShape(.rect(cornerRadius: 38))           // declare the parent's shape for concentric children
ContainerRelativeShape()                           // widgets: follows the widget's corners (iOS 14+)

// Glass in a non-capsule shape: pass the shape.
.glassEffect(.regular, in: .rect(cornerRadius: 28))
```
- `.cornerRadius(_:antialiased:)` is **deprecated (iOS 27.3)**: "Use clipShape(_:style:) or fill(style:) instead." `[apple-docs]`
- Never pass `style: .circular` unless you are matching a non-Apple design on purpose.
- `glassEffect` defaults to a capsule `[talk: Build a SwiftUI app with the new design, 2025]`; pass the shape for anything else.

**UIKit**
```swift
view.layer.cornerRadius = 20
view.layer.cornerCurve = .continuous                // default is circular (iOS 13+)

// iOS 26+: corner configuration, concentric with the container
view.cornerConfiguration = .corners(radius: .containerConcentric(minimum: 12))
view.cornerConfiguration = .capsule()               // capsule, optionally capsule(maximumRadius:)
view.cornerConfiguration = .uniformCorners(radius: .fixed(20))
```
Glass views (`UIVisualEffectView` + `UIGlassEffect`) default to a capsule; when nested, set `cornerConfiguration = .corners(radius: .containerConcentric(minimum:))`. The 2025 talk says "containerRelative"; that spelling exists only in SwiftUI (`Shape.containerRelative`). `[talk: Build a UIKit app with the new design, 2025]` `[apple-docs]`

**AppKit** — override `cornerConfiguration` returning `NSViewCornerConfiguration?`; use `NSViewCornerRadius.containerConcentric` with a minimum so every corner stays rounded, or `uniformCorners`; `NSViewCornerConfiguration.capsule(maximumRadius:)` for capsules. `[talk: Modernize your AppKit app, 2026]` `[apple-docs]`

## 7. Web implementation

CSS `border-radius` draws quarter circles. **`corner-shape`** (CSS Borders 4) changes the curve inside the border-radius box: `round` = `superellipse(1)`, `squircle` = `superellipse(2)`, with exponent 2^K. `border`, `outline`, `background`, `overflow` clipping and `backdrop-filter` follow the shape; `box-shadow` scales the path rather than following it exactly. Support (caniuse, Dec 2026): Chrome/Edge 139+, Firefox 164+, Safari 27.3+ (iOS row not confirmed). Treat it as progressive enhancement.

**The fit.** Apple's continuous corner of radius r ≈ `corner-shape: superellipse(1.38)` with `border-radius: 1.24 × r`. Against the community Bézier curve the max error is 0.4 % of r; against a corner rendered by Core Animation itself it is 0.5–0.8 % of r, within measurement noise of the best fit and under 0.25 px at r = 28. A plain circle is off by 1.25–1.4 %; the `squircle` keyword at the same radius is off by **19 %**, which looks visibly too square. `[judgment] (measured: tools/fit_corner_shape.py, research/corner-research.md)`

```css
/* apple-tokens.css §7 — write the Apple radius in --r; the scale only applies where corner-shape exists */
.squircle { border-radius: var(--r); }
@supports (corner-shape: superellipse(2)) {
  .squircle { border-radius: calc(var(--r) * var(--squircle-scale));   /* 1.24 */
              corner-shape: superellipse(var(--squircle-k)); }          /* 1.38 */
}
/* nested: subtract first, then scale */
.card { --r: calc(var(--panel-r) - var(--panel-pad)); }
```

Rules:
- **Write radii as Apple-equivalent values and scale only inside `@supports`.** Browsers without `corner-shape` then get round corners at the right size, not at 1.24×.
- **Subtract, then scale:** `(R_outer − inset) × 1.24`, never `R_outer × 1.24 − inset`.
- **Capsules stay `round`.** Don't add `corner-shape` to `999px` or `50%` radii. If `1.24 × r` exceeds half the shorter side the browser clamps it into a squarish pill: make it a capsule.
- **Lit edge, not `border`.** Draw the rim as a masked `::before` ring (`padding: 1px`, vertical gradient bright → dim → bright, `mask-composite: exclude`) with `border-radius: inherit; corner-shape: inherit`. Don't use `border-image`, which ignores the radius. `.glass` and `.surface-lit` in the tokens do this.
- **Exact SVG paths only for heroes.** A `clip-path: path()` built from Apple's curve is exact everywhere, but it clips shadows and needs recomputing on resize. Use it for one hero element at most, never for body UI. `[judgment]`
- **Reduce Transparency / Increased Contrast / forced colours** drop the blur and the rim (the tokens do); the shape stays.
- **React Native:** set `borderCurve: 'continuous'` next to `borderRadius` (iOS only; Android draws circular arcs). `[judgment] (verify in the React Native docs)`

## 8. Mistakes and review checks

- Quarter-circle corners on large containers (`border-radius` with no `corner-shape`; `layer.cornerRadius` without `cornerCurve`; `.cornerRadius()` in SwiftUI). `audit.py` flags these (SW017–SW019, WB015).
- `corner-shape: squircle` at the existing radius: too square. Use `superellipse(1.38)` at 1.24 × r.
- The same radius on parent and child, which pinches the corner, or a child radius larger than the parent's at a big inset, which flares it.
- Rounded rectangles where capsules belong (standalone buttons, bar groups, chips, search fields), or capsules where rounded rectangles belong (vertical stacks of text buttons, cards).
- Square or barely rounded floating controls.
- Glass drawn as a white frosted box with a uniform 1 px white border. Real glass has a lit edge (bright top and bottom, dim sides), a dark outer hairline in dark mode and a mostly-backdrop fill.
- Backdrop blur on content cards to get the "glass pill" look. Use a lit surface.
- A selected item in a glass bar drawn as another glass pill. Use a recessed fill.

**Review checks:** every rounded rectangle continuous; every nested radius = parent − inset (± a little, never pinched); capsules and circles for floating controls; glass only on floating controls; content cards opaque with at most a lit edge; tags and selections as fills.
