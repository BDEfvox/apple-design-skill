# Web, HTML/CSS/React and cross-platform shells

> **Sources:** HIG `materials`, `color`, `typography`, `layout`, `motion`, `buttons`, `toolbars`, `tab-bars`, `sidebars`, `sheets`, `alerts`, `accessibility`, `dark-mode`, `branding` (snapshot 19 Nov 2026) · Talks: Springs (2023) ·
> **Live check:** `python3 scripts/hig.py get materials`

How to make a web UI feel like a current (2025–2026, Liquid Glass era) Apple app or apple.com page without faking Apple assets and without glassmorphism slop. The HIG is platform guidance, not web guidance: **most web techniques here are `[judgment]`** unless an HIG slug is shown. Ready-to-use code: `assets/apple-tokens.css` (tokens, classes) and `assets/reference.html` (the visual target; open it next to your output and compare). Concepts live in sibling files and are linked, not repeated.

## Contents

1. [Start here: surface type and quick recipe](#1-start-here-surface-type-and-quick-recipe)
2. [Fonts and type](#2-fonts-and-type)
3. [Colour](#3-colour)
4. [Materials and glass on the web](#4-materials-and-glass-on-the-web)
5. [Layout and adaptation](#5-layout-and-adaptation)
6. [Component equivalents](#6-component-equivalents)
7. [Motion](#7-motion)
8. [Input](#8-input)
9. [Icons](#9-icons)
10. [Accessibility on the web](#10-accessibility-on-the-web)
11. [Flagship pages like apple.com](#11-flagship-pages-like-applecom)
12. [Electron, Tauri, Flutter, React Native](#12-electron-tauri-flutter-react-native)
13. [Mistakes](#13-mistakes)
14. [Token cheat sheet and file map](#14-token-cheat-sheet-and-file-map)

---

## 1. Start here: surface type and quick recipe

**Pick the surface first.** Apple's identity is restraint (deference of chrome to content); the surface sets how much motion and scale you may spend. `[judgment]` (restraint × surface idea from the s1gmamale1 repo, reworded)

| | Utility surface (app, dashboard, admin, form, settings) | Flagship surface (landing, product page, launch page) |
|---|---|---|
| Goal | Get a task done; content leads | Make one product feel inevitable |
| Type | Dynamic-Type-like scale, 17 px body | Large display type, tight tracking, huge whitespace |
| Motion | Near-invisible: short springs, state feedback only | Motion is the substance: scroll-driven scenes, pinned sections |
| Glass | Bars, tab bar, toolbar buttons, popovers | The nav bar only; the hero is real imagery |
| Colour | Semantic system colours, one tint | Neutral canvas, one accent, real product colour |
| Density | Rows, lists, grouped surfaces | One idea per screen-height |

**Quick recipe for a utility app** (what `reference.html` demonstrates):
1. Link `apple-tokens.css`; use semantic tokens (`--label`, `--background`, `--grouped-background`, `--tint`), never raw hex.
2. Page background `--grouped-background`; content in one inset-grouped surface (`--secondary-grouped-background`), rows ≥ 44 px, hairline separators.
3. Chrome: a toolbar with glass button groups and **one** prominent action; sidebar on wide screens, floating glass tab bar on narrow. Glass nowhere else. `[materials]`
4. Large title at top, 17 px body, secondary text via `--secondary-label`, tints only for interactive things.
5. Test: dark mode, increased contrast, reduced motion, reduced transparency, 200 % browser text size, keyboard only.

## 2. Fonts and type

**Use the system stack; never ship Apple's font files.** SF Pro, SF Mono and New York are licensed for use in apps on Apple platforms, not for `@font-face` on the web. `system-ui` resolves to SF Pro on Apple devices and to the native UI font elsewhere, which is the correct "Apple-native" outcome. `[typography]` `[judgment]`

```css
--font-text: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial,
  "PingFang SC", "Hiragino Sans", "Noto Sans CJK SC", sans-serif;
--font-rounded: ui-rounded, …;  --font-serif: ui-serif, "New York", …;  --font-mono: ui-monospace, "SF Mono", Menlo, …;
```

**Rules**
- **Use the Dynamic Type "Large (default)" table as your scale, 1 pt = 1 CSS px.** Body 17/22, Headline 17 semibold/22, Large Title 34/41, Title 1 28/34, Title 2 22/28, Title 3 20/25, Callout 16/21, Subhead 15/20, Footnote 13/18, Caption 1 12/16, Caption 2 11/13. Exposed as `--text-<style>-size|leading|weight|tracking` and `.text-<style>` classes. `[typography]`
- **Default web body is 17 px, not 14–16 px.** Do not drop to 12 px body; the HIG minimum default size on iOS/iPadOS is 17 pt and the smallest is 11 pt (macOS 13 / 10). Use `[data-density="mac"]` (body 13 px) only for dense desktop tools. `[typography]`
- **Size in `rem` and leave `html { font-size }` alone** so the browser's text-size setting scales the whole UI; never set `maximum-scale`/`user-scalable=no`. `[accessibility]` `[judgment]`
- **Tracking comes from the SF Pro table (1/1000 em), converted by dividing by 1000** (17 pt: −26 → −0.026em; 34 pt: +12 → +0.012em; 80 pt and up: 0). Tracking changes with size, so tight display type is *not* "−0.02em everywhere": at 24–35 pt the table is positive. The tokens carry per-style values. `[typography]`
- **Beware double tracking in Safari.** WebKit appears to apply the system font's own size-dependent tracking already; the tokens switch their explicit tracking off where `font: -apple-system-body` parses (`--tracking-on: 0`). `[judgment]` Verify in your target browsers. For arbitrary display sizes (hero text), interpolate from the table or just use the nearest style.
- **Optionally track the user's iOS text size in Safari** with the `font: -apple-system-body` keyword family (supported in WebKit only). Treat as progressive enhancement behind `@supports (font: -apple-system-body)`. `[judgment]` verify.
- **Emphasis by weight, not size.** Semibold for headline/labels, bold sparingly; avoid ultralight/thin weights at small sizes. `[typography]`
- **Numerals:** `font-variant-numeric: tabular-nums` for anything that updates or aligns in columns (prices, stats, timers); proportional elsewhere. `.tabular` is provided. `[judgment]`
- **Multi-script UIs:** keep the Latin stack first and append CJK/Indic/Arabic system families (`"PingFang SC"`, `"Hiragino Sans"`, `"Noto Sans CJK …"`); set `lang` on elements so the browser picks the right glyph variants; give CJK slightly more leading than Latin (about 1.5×) and don't letter-space it. `[judgment]` (from chaos-xxl `typography.md`, reworded)
- **Limit to one or two text styles per component**; hierarchy comes from the table, not from custom sizes. `[judgment]`
- **Serif/rounded/mono are accents:** `--font-serif` (New York look) for editorial text, `--font-mono` for code; don't use rounded for body copy. `[judgment]`

Full tables for every platform: see `typography.md`.

## 3. Colour

Concepts, exact values and Dark Mode rules: see `color.md`. Web specifics:

- **Semantic first.** Write `color: var(--label)`, `background: var(--grouped-background)`, never `#000`/`#fff`/`#f5f5f7`. Names mirror UIKit semantic colours (`label`, `secondaryLabel`, `separator`, `fill`, `systemGroupedBackground`…), so the same design decisions carry across. `[color]`
- **The tokens use `light-dark()` + `color-scheme`.** One declaration per token covers light/dark; `@media (prefers-contrast: more)` swaps in the increased-contrast column; `:root[data-theme="dark"|"light"]` overrides. Set `data-theme` in an inline script before first paint to avoid a flash. `[judgment]`
- **System colours are the iOS/iPadOS 26+ values** (blue `#0088FF` light / `#0091FF` dark, red `#FF383C`, orange `#FF8D28`, green `#34C759`, indigo `#6155F5`…). The old `#007AFF` family is superseded; do not use it. `[color]`
- **Tint vs tint-text (measured).** `--tint` (system blue) is for *non-text* marks: icons, toggles, selection. As small text it fails: `#0088FF` is 3.52:1 on white and 3.15:1 on gray 6 (HIG: 4.5:1 up to 17 pt). Use `--tint-text` (light `#1A66E6` = 5.14:1 white, 4.60:1 gray 6; dark `#3AA5FF` = 8.01:1 black, 5.31:1 on #2C2C2E). Those two text values and `--tint-fill` are `[judgment]` derivations; the HIG's own increased-contrast blue `#1E6EF4` measures 4.57:1 on white but 4.10:1 on gray 6. `[accessibility]` `[color]`
- **White on `#0088FF` fails too** (3.52:1). Filled buttons use `--tint-fill` `#0A6FE0` with `--on-tint` white = 4.81:1. `[judgment]`
- **UIKit's secondaryLabel (alpha .6) fails on web.** Measured 3.44:1 on white and 3.30:1 on gray 6, below 4.5:1. The tokens raise it (`rgba(60,60,67,.82)` = 6.33:1 / 5.88:1) and keep `--secondary-label-uikit`. Tertiary text is 5.02:1 / 4.72:1. Hierarchy then comes from size and weight rather than faint grey. Label/fill/separator alphas are UIKit values, not in the HIG: verify in Apple Design Resources. `[judgment]`
- **Colour is never the only signal.** Pair red/green status with an icon or text. `[color]` `[accessibility]`
- **One accent.** `--tint` drives interactive elements only; status colours (green/red/orange) mean status only. Avoid accent-coloured labels on glass over colourful content; prefer monochrome labels there. `[buttons]` `[color]`
- **Dark mode is its own palette**, not inverted light: elevated surfaces get lighter (`--background` → `--secondary-background` → `--tertiary-background`), shadows nearly vanish, separators are translucent. Test both. `[dark-mode]`
- **Increased contrast:** respond to `prefers-contrast: more` (done in the tokens: IC colour column, stronger separators, solid instead of glass). **Forced colours:** add `@media (forced-colors: active)` rules: system colours, visible borders on controls, keep focus outlines (done for glass in the tokens). `[accessibility]` `[judgment]`
- **Verify with** `python3 scripts/contrast.py <fg> <bg>`; run `python3 scripts/audit.py <path>` for web findings (WB001–WB015).

## 4. Materials and glass on the web

Concepts (layers, regular vs clear, concentric shapes, scroll edge effects, brand identity): see `liquid-glass.md`. Web translation:

**Where glass is allowed (functional layer):** toolbars and their button groups, tab bar, sidebar chrome, popovers/menus, sheet chrome (grabber/header area), floating controls over media. **Never:** cards, list rows, content panels, tables, page backgrounds, whole sections. Content sits *under* glass; glass is not the content's container. `[materials]`

**Rules**
- **Use Liquid Glass sparingly; don't layer glass on glass.** A child inside a glass control paints no second surface (no glass-in-glass, no card-in-glass). `[materials]`
- **Clear glass only over visually rich media**, and add a 35 % dark dimming layer when the media behind is bright (`.glass-dim` on the media wrapper). Over plain backgrounds use regular glass. `[materials]`
- **Prefer monochrome labels on glass.** Tinted/accent text over colourful backdrops loses contrast; the one prominent action gets a *solid* tint fill, not tinted glass. `[buttons]` `[judgment]`
- **Content-layer translucency is different.** `.material-ultrathin|thin|regular|thick` are for sidebars, popovers and panels *behind content*; they aren't Liquid Glass and the alphas are `[judgment]`. `[materials]`

**The recipe** (`.glass` in the tokens). What sells it is the **lit edge**: a 1 px rim, bright along the top and bottom and nearly invisible on the sides, with a faint sheen just inside. A uniform white border reads as "frosted panel". In dark mode the fill is mostly backdrop (a bar over black reads #1B1B1B), with a dark hairline outside. `[judgment] (measured from iOS 26 screenshots; shape.md §4)`
```css
.glass {
  position: relative;
  border-radius: 999px;                              /* capsule groups, circles for one icon; .squircle for containers */
  -webkit-backdrop-filter: blur(20px) saturate(180%);
  backdrop-filter: blur(20px) saturate(180%);        /* keep BOTH prefixes: Safari needs -webkit- */
  background: linear-gradient(var(--glass-sheen), transparent 32%, transparent 70%, var(--glass-sheen)) padding-box,
              var(--glass-bg);
  box-shadow: 0 0 0 .5px var(--glass-edge), 0 8px 28px var(--glass-shadow-color);
}
.glass::before {                                     /* the lit edge: a masked ring that follows radius AND corner-shape */
  content: ""; position: absolute; inset: 0; pointer-events: none; padding: 1px;
  border-radius: inherit; corner-shape: inherit;
  background: linear-gradient(var(--glass-rim-hi), var(--glass-rim-lo) 30%, var(--glass-rim-lo) 70%, var(--glass-rim-hi));
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
  -webkit-mask-composite: xor; mask-composite: exclude;
}
```
CSS cannot reproduce the lensing (edge refraction, light that reacts to motion) of real Liquid Glass; this is an approximation for small floating controls. Say so in comments; don't present it as "Liquid Glass".

**Glassy content cards without glass.** For cards that should look like Piru's "glass pills" (tinted, lit, sitting in a panel), use `.surface-lit` inside `.panel`: an opaque fill tinted 6–8 % with `--lit-tint`, the same lit edge, continuous corners concentric with the panel, and `.tag` capsules inside. There's no backdrop-filter, so it is legal in the content layer and cheap to scroll. A selected item inside a glass group is `.glass-selected`, a recessed fill, never a second glass pill. `[materials]` `[talk: Meet Liquid Glass, 2025]` `[judgment]`

**Fallbacks (separate causes, separate queries).** `[judgment]` (fallback trio idea from xenitV1, rewritten)
- `@supports not (backdrop-filter: blur(1px))` → opaque grey surface.
- `@media (prefers-reduced-transparency: reduce)` → near-opaque, no blur. Browser support is still limited; keep the fallback anyway.
- `@media (prefers-contrast: more)` → solid `--background` with a 1 px `--separator` border.
- `@media (forced-colors: active)` → `Canvas` background with `CanvasText` border.
- Legibility over *unknown* content: give menus and modal popovers a higher-alpha tier (about .85–.95) than bar buttons; stormaref's menu/modal tiers are a good model, their palette isn't. `[judgment]`

**Performance.** Every `backdrop-filter` is a compositing layer that re-blurs on scroll. Keep blurred areas small (bars, pills), at most a handful visible at once, avoid animating `blur()` radius, avoid on huge elements, and never nest. On low-power devices prefer the opaque fallback. `[judgment]`

**Optional true refraction (Chromium only).** The community technique: bake a displacement map to a canvas/data-URI, build an SVG filter (`feImage` → `feDisplacementMap` → blur) and point `backdrop-filter: url(#filter)` at it. This works in Chromium; Safari and Firefox ignore SVG-filter backdrops (Safari parses the declaration and paints nothing), so gate by engine (UA brands), not `@supports`, and keep the plain blur as the default for everyone else. Mirror-mode alternatives (a cloned background under the control) exist but cost layout every frame. Treat refraction as a flourish on one or two hero controls; never for body UI. `[judgment]` (xenitV1 `refraction.js` mirror mode, stormaref engine gating; both repos' glass-on-cards use is wrong and not adopted)

**Scroll edge effect.** Instead of a hard bar bottom border, fade content under a toolbar with a soft gradient from the page background (`reference.html` toolbar); a hairline only appears once content scrolls beneath. `[judgment]`

## 5. Layout and adaptation

Concepts (margins, safe areas, size classes, grids): see `layout.md`, `navigation-structure.md`.

- **Spacing:** the tokens give `--space-1…10` = 4, 8, 12, 16, 20, 24, 32, 40, 48, 64 px. A 4-px scale is web convention, *not* HIG ("use consistent spacing"); don't write "Apple's 8-pt grid". `[layout]` `[judgment]`
- **Margins:** `--margin-compact: 16px`, `--margin-regular: 20px` are judgment values; the HIG snapshot gives no iOS margin figures. Keep text lines readable: cap long text at `--readable-width` (42rem). `[judgment]`
- **Safe areas:** set `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">` and pad fixed bars with `env(safe-area-inset-*)` (`--safe-top|right|bottom|left`). Without `viewport-fit=cover` the insets are 0 and edges are letterboxed. `[layout]` `[judgment]`
- **Hit area vs visual size.** Minimum hit region is 44×44 pt (60×60 in visionOS). The glyph can be smaller; grow the target with padding or a pseudo-element (`.switch-hit::after`, `.touch-target`). Space targets so adjacent hit areas don't overlap. `[buttons]` `[accessibility]`
- **Adapt navigation by width.** Sidebar when wide; floating tab bar when narrow; same destinations in both. Use `@media (min-width: 820px)` (judgment) or container queries as size classes:
  ```css
  .app { container-type: inline-size; }
  @container (min-width: 52rem) { .sidebar { display: flex } .tabbar { display: none } }
  ```
  Don't key layout off user-agent or "isMobile"; key it off available width. `[layout]` `[sidebars]` `[tab-bars]` `[judgment]`
- **Tab bar:** no fixed tab count in the current HIG ("use the appropriate number of tabs", avoid an overflow "More"). Search can be a tab; tab bars can minimise on scroll. Don't cite "3–5 tabs max". `[tab-bars]`
- **Sidebar:** top-level sections, short labels, optional icon colours; collapsible on narrow. `[sidebars]`
- **Inset-grouped lists: one unified surface with hairline separators, not a stack of bordered cards.** Rounded container (`--radius-lg`, continuous), rows share one background, separators start after the icon/text edge, last row has none. Fragmented bordered cards are the single most common "AI dashboard" tell. `[judgment]` (naplesblue; matches iOS grouped lists)
- **Continuous corners:** plain `border-radius` draws quarter circles; Apple's corners are continuous. Use `.squircle` with `--r` (the Apple-equivalent radius). Inside `@supports (corner-shape: superellipse(2))` it becomes `corner-shape: superellipse(1.38)` at `1.24 × r`, the measured match to Apple's curve. The bare `squircle` keyword at the same radius is 19 % off (too square). Capsules (`999px`) stay round. Support: Chrome/Edge 139+, Firefox 164+, Safari 27.3+ (caniuse, Dec 2026); others fall back to round corners at the right size. See `shape.md` §7. `[app-icons]` `[judgment] (measured)`
- **Concentric corners:** inner radius = outer radius − inset (`.concentric`, with `--radius-container` and `--inset`; clamp with `max()` so tiny insets don't go square). Subtract first, then scale for the curve. Controls on glass use `--radius-capsule`. Named radii (`--radius-xs|sm|md|lg|xl|2xl` = 6, 10, 14, 20, 28, 38) are `[judgment]`, anchored on measured iOS 26 screens. See `shape.md` §3.
- **Content first.** Let content extend under bars (sticky bars over scrolling content); don't box the page in a card. `[layout]`
- **Page widths:** apps fill the window with a readable content column (about 44 rem in `reference.html`); marketing pages use a wider hero with a narrower text column. `[judgment]`

## 6. Component equivalents

Behaviour and HIG rules per component: see `components-actions-presentation.md`, `components-input-content-status.md`, `navigation-structure.md`. Use native elements first; add ARIA only where no native element exists.

| Apple component | HTML / ARIA | Key behaviour (web) |
|---|---|---|
| Button (prominent / tinted / bordered / plain / destructive) | `<button>` | One prominent per view (the HIG says at most one or two); style not size marks the preferred choice; destructive never primary; ≥ 44 px; press = scale .97 `[buttons]` |
| Toggle (switch) | `<button role="switch" aria-checked>` or `<input type="checkbox" role="switch">` | Label via `aria-labelledby`; Space/Enter toggle; 51×31 visual, 44 px hit; state visible without colour `[judgment]` |
| Segmented control | `<div role="radiogroup">` of real `<input type="radio">` in `<label>` | Arrow keys native; selected segment lifts; 2–5 short options `[judgment]` |
| List / inset grouped list | `<ul>` of `<li>`; rows are `<a>`/`<button>`/`<label>` | Chevron = navigates; value label = secondary text; min row 44 px |
| Navigation bar / large title | `<header>` + `<h1>` | Large title collapses to inline on scroll (use `position: sticky` + scroll-driven opacity) `[judgment]` |
| Tab bar | `<nav aria-label>` with `<a aria-current="page">` | Floating glass on narrow; keep destinations few — the HIG sets no count, and labels must stay legible at the narrowest width; label under icon `[tab-bars]` |
| Sidebar | `<nav aria-label>` with links | Wide screens; `aria-current` for selection; collapsible `[sidebars]` |
| Toolbar | `<header role="banner">` / `role="toolbar"` groups | Glass groups of icon buttons; trailing prominent action; group related actions `[toolbars]` |
| Sheet | `<dialog>` + `showModal()` | Bottom sheet on narrow, centred on wide; include a grabber on a *resizable* sheet; Escape and outside-tap dismiss; `aria-labelledby` `[sheets]` (grabber) `[judgment]` (rest) |
| Alert | `<dialog role="alertdialog" aria-labelledby aria-describedby>` | Short title, 1–2 sentences; safe action gets initial focus (`autofocus` on Cancel for destructive); no outside-tap dismiss; destructive button red text/tint `[judgment]`; see `components-actions-presentation.md` |
| Popover / menu | `popover` attribute (+ anchor positioning where supported) or a `<details>`-free disclosure with `aria-expanded` | Anchored to trigger, light dismiss, Escape closes, focus returns; menus: `role="menu"`+`menuitem`, arrow keys `[judgment]` |
| Context menu | `contextmenu` event **plus** a visible alternative (long-press on touch, a "⋯" button) | Never the only route to an action `[judgment]` |
| Search field | `<form role="search">` + `<input type="search">` + visible/`.sr` `<label>` | Capsule, magnifier, clear button native; `enterkeyhint="search"` `[judgment]` |
| Text field | `<input>` / `<textarea>` with `<label>` | Label above or leading; error text linked via `aria-describedby`; correct `type`/`autocomplete`/`inputmode` |
| Picker / select | native `<select>` (default) | Prefer native on touch; custom listbox only when you can match keyboard and screen-reader behaviour `[judgment]` |
| Stepper | two `<button>`s with `aria-label`s in a group, or `<input type="number">` | Hold-to-repeat optional; show current value |
| Slider | `<input type="range">` | Style the track/thumb, don't replace; show value if it matters |
| Progress | `<progress>` / `role="progressbar"` with `aria-valuenow` | Determinate when you know; spinner only when you don't; `aria-busy` on region |
| Disclosure | `<details><summary>` | Chevron rotates; summary ≥ 44 px |
| Empty state | `<section>` + icon + `h2` + one sentence + one action | Say what to do next in a short sentence; see `writing.md` |

## 7. Motion

Concepts (springs, interruptibility, Reduce Motion): see `motion-haptics.md`.

- **Springs via `linear()`.** The tokens give `--ease-spring-smooth` (no overshoot, damping ratio 1), `--ease-spring-snappy` (tiny overshoot), `--ease-spring-bouncy` (visible overshoot), generated from damped-spring step responses. They are look-alikes, not Apple's curves (Apple configures springs with duration + bounce). Start with smooth; add bounce only for momentum or playful gestures. `[judgment]` `[talk: Springs, 2023]`
- **Duration is the settle time with `linear()`**: `--duration-quick: 200ms` for press/toggle feedback, `--duration-base: 450ms` for sheets and large moves. `[judgment]`
- **Utility surfaces:** keep motion near-invisible (state feedback, ≤ ~300 ms). Flagship pages may spend more. `[judgment]`
- **Interruptible by default.** Use CSS *transitions* for UI state (they retarget mid-flight when the target changes); use keyframes for one-shots. For gestures use the Web Animations API (`element.animate`, then `commitStyles()`/read `getComputedStyle` to start from the current value) and pointer events so a drag can grab an animation mid-flight. `[judgment]`
- **Animate `transform` and `opacity`**, not `top/left/width/height`/`blur`. `[judgment]`
- **View Transitions API for continuity** (`document.startViewTransition`, `view-transition-name` on the shared element) to morph list → detail or thumbnail → full view; always provide the non-animated path. Browser support varies; feature-detect. `[judgment]`
- **Dialogs:** use `@starting-style` or a small keyframe for enter; `dialog[open]` + `::backdrop`. Exit animation is optional.
- **Press states:** scale to ~.97 and slightly dim; release springs back. Provide a `:focus-visible` style that is *not* hover. `[judgment]`
- **Reduced motion:** `@media (prefers-reduced-motion: reduce)`: replace movement (slides, zooms, parallax, springs with bounce) with cross-fades or nothing; drop autoplaying video loops and scroll-jacking. The tokens zero the durations. `[accessibility]` `[motion]`
- **Don't animate to decorate.** Every animation should show cause, continuity or state. `[motion]`

## 8. Input

Concepts: see `inputs.md`.

- **Design for touch first, pointer second.** Apple's touch targets (44 px) work for mice too; add hover as a *bonus*. Gate hover styles: `@media (hover: hover) and (pointer: fine) { .row:hover { … } }` so touch devices don't get sticky hover. `[judgment]`
- **Never hover-only.** No content, actions or tooltips that only appear on hover; give every hover reveal a focus and tap equivalent. (audit rule WB013) `[accessibility]`
- **Focus is always visible for keyboard users.** `:focus-visible` with a 3 px `--focus-ring` offset by 2 px; never `outline: none` without a replacement. `[accessibility]`
- **Keyboard:** Tab order follows reading order; Enter/Space activate buttons; Escape closes sheets/popovers; arrow keys within radiogroups, menus, tabs; provide shortcuts for frequent actions on desktop (⌘/Ctrl), listed in a menu or help, never required. `[judgment]`
- **Gestures need buttons.** Swipe-to-delete, pull-to-refresh and long-press all need visible alternatives. `[judgment]`
- **Text input:** use the right `type`, `inputmode`, `autocomplete`, `enterkeyhint`; set font-size ≥ 16 px in inputs to avoid iOS Safari zoom-on-focus (17 px body satisfies this). `[judgment]`
- **Pointer feedback on desktop:** subtle row highlight (`--tertiary-fill`), `cursor: pointer` only on real controls. `[judgment]`

## 9. Icons

Concepts and SF Symbols rendering modes: see `icons-symbols-imagery.md`.

- **SF Symbols are licensed for Apple platforms; don't embed them in web pages.** Use one open icon family with a stroke weight that matches your text weight (e.g. Lucide, Phosphor or Tabler; verify licence), drawn in `currentColor` at 1.5–2 px stroke, 24 px grid, rounded caps/joins. Mixing families is the tell. `[judgment]`
- **Icons inherit text colour** (`stroke: currentColor`) so they follow dark mode, tint and disabled states for free. `[judgment]`
- **Labels beat icon-only.** Icon-only buttons need `aria-label`; toolbars may be icon-only because tooltips/labels exist elsewhere. `[accessibility]`
- **Don't use emoji as interface icons**; don't use Apple product glyphs or the Apple logo (audit WB011), which are trademarked. App-icon-like tiles in settings rows are fine: a coloured rounded square + white glyph. `[branding]`
- **Hand-drawn SVGs** (as in `reference.html`) should be simple, consistent, 24-px-grid shapes; if you can't draw it cleanly, pick an open-source icon.

## 10. Accessibility on the web

Concepts: see `accessibility-inclusion.md`.

- **Semantic HTML first:** `header`, `nav`, `main`, `section` with headings, `ul`/`li` for lists, `button` vs `a` (navigates vs acts), `label` for every control, `dialog` for modals.
- **Allow zoom and text scaling.** No `user-scalable=no`/`maximum-scale=1` (audit WB002); `rem` sizes; layouts survive 200 % text. `[accessibility]`
- **Contrast:** text up to 17 pt needs 4.5:1; 18 pt+ or bold text 3:1; non-text UI parts 3:1 (WCAG 1.4.11). Measure with `scripts/contrast.py`. Check text *over glass or media* too. `[accessibility]`
- **Targets:** 44×44 px minimum hit region (audit WB009). `[buttons]` `[accessibility]`
- **Custom controls get roles and states:** `role="switch"` + `aria-checked`, `aria-pressed`, `aria-expanded`, `aria-current`, `aria-selected`; keep ARIA in sync with visual state. No ARIA is better than wrong ARIA. `[judgment]`
- **Focus management:** move focus into a dialog on open, trap it (native `<dialog>.showModal()` does), return it to the trigger on close; alerts: initial focus on the safe action. `[judgment]`
- **Reduce Motion / Reduce Transparency / Increase Contrast / dark mode** are separate user settings with separate media queries; handle each. `[accessibility]`
- **Don't convey state by colour alone; don't rely on hover or gesture alone.** `[accessibility]`
- **Language and direction:** set `lang`; use logical properties (`margin-inline-start`, `inset-inline-end`) so RTL works; mirror chevrons and back icons. `[layout]` `[judgment]`

## 11. Flagship pages like apple.com

Surface rule from §1: motion and scale are the substance, restraint is still the discipline.

- **Show the real product** with *your own* imagery or footage; no placeholders, blobs or hand-drawn device frames. One hero, one message. `[judgment]`
- **Large display type** (clamp 40–96 px), weight 600–700, line-height ≈ 1.05–1.1, short headlines in sentence case; tracking from the SF table (positive at 24–35 pt, near 0 from ~80 pt), not a blanket negative value. `[typography]` `[judgment]`
- **Whitespace and one accent.** Neutral canvas, one tint, product colour supplies the rest. Alternate light/dark bands deliberately. `[judgment]`
- **Light-first.** Don't default to a dark hero; dark bands for emphasis. `[judgment]`
- **Scroll-driven scenes with CSS, not scroll listeners:**
  ```css
  @supports (animation-timeline: view()) {
    .reveal { animation: rise linear both; animation-timeline: view(); animation-range: entry 0% cover 35%; }
  }
  @keyframes rise { from { opacity: 0; transform: translateY(40px) scale(.98) } }
  @media (prefers-reduced-motion: reduce) { .reveal { animation: none } }
  ```
  `animation-timeline: scroll()` for page-progress effects; `position: sticky` for pinned scenes. Fallback: render the final state with no animation. Avoid scroll-jacking (never override native scroll speed/direction). `[judgment]`
- **Glass belongs in the nav bar only**, floating over the hero. Gradient text 0–1 times per page.
- **What not to copy:** Apple's logo, product photos, marketing copy, product names (iPhone, MacBook, AirPods, Liquid Glass as a brand claim), SF Pro files, exact page layouts. Copy the *principles* (hierarchy, pacing, restraint). `[branding]`
- **Performance is part of the feel:** responsive images (`srcset`, AVIF/WebP), `loading="lazy"` below the fold, video `preload="metadata"` with poster, `content-visibility: auto` for long pages, honour `prefers-reduced-data` where available. `[judgment]`

## 12. Electron, Tauri, Flutter, React Native

State only what you can verify in the framework's own docs; every line here is `[judgment]` and should be checked against the current version.

| Shell | Native look levers | Notes |
|---|---|---|
| **Electron** | `BrowserWindow` options `vibrancy` (macOS) and `visualEffectState`, `titleBarStyle: 'hidden'`/`'hiddenInset'`, `trafficLightPosition`, `transparent: true`; Windows `backgroundMaterial` and `titleBarOverlay`; `nativeTheme.themeSource` and `nativeTheme.shouldUseDarkColors` | With vibrancy, make the app background transparent and let CSS panels (sidebar) be translucent so native material shows through; keep the traffic lights clear (≈ 70–80 px of leading inset in `hiddenInset`); make the top bar a drag region (`-webkit-app-region: drag`) and mark buttons `no-drag` |
| **Tauri** | window effects/vibrancy via the `window-vibrancy` crate or `windowEffects` config; `titleBarStyle: Overlay`; `transparent`; macOS private API required for transparency | Same CSS approach as Electron; keep a solid fallback for platforms without effects |
| **Flutter** | `CupertinoApp`, `CupertinoPageScaffold`, `CupertinoNavigationBar`, `CupertinoTabBar`, `CupertinoButton`, `CupertinoSwitch`, `CupertinoSlidingSegmentedControl`, `showCupertinoDialog`, `showCupertinoModalPopup`, `CupertinoColors`; `.adaptive` constructors (e.g. `Switch.adaptive`) pick the platform look | Cupertino widgets follow the older (pre-Liquid-Glass) look unless updated; check the current Flutter release before promising glass; use `CupertinoTheme`/`MediaQuery.platformBrightness` for dark mode and `MediaQuery.textScaler` for text scaling |
| **React Native** | `PlatformColor('label')`, `PlatformColor('systemBlue')` (iOS semantic colours), `DynamicColorIOS({ light, dark })`, `Platform.select`, `useColorScheme`, native `Switch`, `ActionSheetIOS`, `SafeAreaView`/safe-area-context | `PlatformColor` gets you the *real* system values (including the iOS 26+ blue) for free; prefer native components over web-style clones; `Pressable` needs ≥ 44 pt `hitSlop` |

Vocabulary map (web → native idiom): *card/panel* → grouped list or inset grouped section; *modal* → sheet; *toast* → inline status or alert; *hamburger drawer* → sidebar or tab bar; *tooltip* → help tag/label; *dropdown* → menu or pop-up button; *accordion* → disclosure; *navbar* → navigation bar + toolbar. (Idea from the dickwu `references/cross-platform.md` repo; that repo has no licence, so this table is independently written.) For the native SwiftUI route see `swiftui.md`.

## 13. Mistakes

| Mistake | Why it reads as un-Apple / AI-generated | Do instead |
|---|---|---|
| Glass on cards, panels, page backgrounds | Glass is the functional layer only `[materials]` | Opaque or grouped surfaces for content; glass for bars/controls |
| Glass-on-glass, many blurred layers | Illegible and slow | One glass layer per control group |
| `#007AFF` / pre-2025 colours | Superseded system values `[color]` | `--system-blue` etc. from the tokens |
| Tint as small text; white on `#0088FF` | Fails 4.5:1 | `--tint-text`; `--tint-fill` + `--on-tint` |
| `rgba(60,60,67,.6)` secondary text | 3.44:1 on white | `--secondary-label` |
| Gradient text on every heading, purple-blue gradients, glow | Generic AI look | Solid text; one accent |
| A grid of bordered, shadowed cards | Fragmented; not how iOS groups content | One inset-grouped surface with hairlines |
| Emoji as icons; mixed icon families; Apple glyphs/logo | Inconsistent / trademarked | One open icon family in `currentColor` |
| Hand-drawn fake iPhone/Mac frames | Looks faked; use real product imagery | Real screenshots or none |
| Hover-only reveals; tooltips as the only label | Unusable on touch/keyboard | Focus + tap equivalents, visible labels |
| `outline: none` | Keyboard users lose position | `:focus-visible` ring |
| 12–14 px body text, light weights | Below default sizes `[typography]` | 17 px body, rem-based |
| Inter (or any web font) sold as "the Apple font" | Not SF; adds weight | `system-ui` stack |
| `@font-face` of SF files | Licence violation (audit WB010) | System stack |
| Blanket `letter-spacing: -0.02em` | Tracking varies with size `[typography]` | Per-style tracking from the tokens |
| Centre-aligned everything, huge rounded corners everywhere | Not concentric, not Apple | Align to grid; concentric radii |
| `border-radius` alone on cards, tiles, sheets | Quarter-circle corners: a visible kink where Apple's curve is continuous (audit WB015) | `.squircle` / `corner-shape: superellipse(1.38)` at 1.24 × r |
| `corner-shape: squircle` at the existing radius | 19 % too square compared with Apple's curve | `superellipse(1.38)` with the radius × 1.24 |
| One radius on every box, nested or not | Pinched corners; looks templated | Capsules/circles float; nested radius = parent − inset |
| Glass with a uniform 1 px white border, white frost in dark mode | "Frosted panel", not Liquid Glass | Lit edge (bright top and bottom, dim sides), dark hairline, mostly-backdrop fill |
| `backdrop-filter` on content cards for a "glass pill" look | Glass in the content layer `[materials]`; costly on scroll | `.surface-lit` (opaque tinted fill + lit edge) |
| `user-scalable=no`, px font sizes | Blocks zoom / text scaling | rem, allow zoom |
| Sheets/alerts that cannot be dismissed by keyboard | Focus trap | `<dialog>` + Escape |
| Motion on every element; bounce everywhere | Calls attention to itself `[motion]` | Smooth springs; motion only for state |
| Dark mode = `filter: invert()` or one dark colour | Wrong elevation and contrast | Semantic tokens with real dark values |
| "8-pt grid" claimed as Apple's | Not in the HIG `[layout]` | Say "4-px convention" |

## 14. Token cheat sheet and file map

| Need | Token / class (`assets/apple-tokens.css`) |
|---|---|
| Fonts | `--font-text`, `--font-display`, `--font-rounded`, `--font-serif`, `--font-mono` |
| Type | `--text-<style>-size|leading|weight|tracking`, `.text-large-title … .text-caption2`, `.tabular`, `[data-density="mac"]` |
| System colours | `--system-red … --system-brown`, `--system-gray … --system-gray6` |
| Semantic | `--label`, `--secondary-label`, `--tertiary-label`, `--quaternary-label`, `--background`, `--secondary-background`, `--tertiary-background`, `--grouped-background`, `--secondary-grouped-background`, `--tertiary-grouped-background`, `--separator`, `--opaque-separator`, `--fill`…`--quaternary-fill`, `--link`, `--placeholder`, `--tint`, `--tint-text`, `--tint-fill`, `--on-tint`, `--destructive` |
| Materials | `--material-ultrathin|thin|regular|thick`, `--material-blur`, `.material-*` |
| Glass | `.glass`, `.glass-clear`, `.glass-dim` (35 %), `.glass-selected`, `--glass-*` (`--glass-rim-hi|lo`, `--glass-sheen`, `--glass-edge`) |
| Lit surfaces (content) | `.panel`, `.surface-lit` (`--lit-tint`), `.tag` (`--tag-tint`, `--tag-text`) |
| Shape | `.squircle` (`--r`), `.concentric` (`--radius-container`, `--inset`), `--squircle-k` (1.38), `--squircle-scale` (1.24), `--radius-capsule`, `--radius-xs|sm|md|lg|xl|2xl` |
| Spacing | `--space-1…10`, `--target-min` (44 px), `--margin-compact|regular`, `--safe-*`, `.safe-pad`, `.touch-target` |
| Motion | `--ease-spring-smooth|snappy|bouncy`, `--duration-quick|base` |
| Focus | `--focus-ring`, base `:focus-visible` rule |

**Measured text-token contrast** (`scripts/contrast.py`, HIG minimum 4.5:1 up to 17 pt): `--secondary-label` 6.33 (white) / 5.88 (gray 6) light, 6.36 (black) / 5.27 (#2C2C2E) dark · `--tertiary-label` 5.02 / 4.72 light, 5.22 (#1C1C1E) / 4.68 (#2C2C2E) dark · `--tint-text` 5.14 / 4.60 light, 8.01 (black) / 5.31 (#2C2C2E) dark · `--destructive` 5.16 / 4.63 light, 4.74 (#2C2C2E) dark · white on `--tint-fill` 4.81.

**Not verifiable from the HIG snapshot:** label/fill/separator alphas (UIKit values), iOS layout margins, glass alphas and blur radii, rim width and colours, the superellipse fit (based on a community reverse-engineering of UIKit's curve), press-state scale, spring parameter values, Safari's tracking behaviour, and framework option names in §12. Verify before stating them as Apple's.

Related: `liquid-glass.md`, `color.md`, `typography.md`, `layout.md`, `motion-haptics.md`, `accessibility-inclusion.md`, `anti-patterns.md`, `review.md`.
