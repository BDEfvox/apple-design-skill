# Icons, SF Symbols, App Icons, Images and Branding

> **Sources:** HIG `sf-symbols`, `icons`, `app-icons`, `images`, `branding` (snapshot 19 Nov 2026) ·
> Talks: Introducing SF Symbols (2019), What's new in SF Symbols 7 (2025), Animate symbols in your app (2023),
> Say hello to the new look of app icons (2025), Create icons with Icon Composer (2025) ·
> **Live check:** `python3 scripts/hig.py get sf-symbols` (also `icons`, `app-icons`, `images`, `branding`)

Helps decide which glyph to use, how to render and animate it, how to build a current (Liquid Glass era) app icon, which image format and scale to ship, and how far to push brand expression. For colour values see `color.md`; for symbol/text sizing see `typography.md`; for glass material see `liquid-glass.md`.

## Contents
- SF Symbols: the default choice · weights and scales · alignment with text · variants · rendering modes · gradients · variable color and variable draw · animations · custom symbols · licence limits
- Interface icons and the standard-icons table
- App icons: layers, formats, appearances, design rules, specs, platform notes
- Images: scale factors, formats, platform notes
- Branding
- Web equivalents · Mistakes

---

## SF Symbols

**Use when** you need an icon in a toolbar, tab bar, context menu, button, list row, or inline with text. SF Symbols is the first choice for interface icons on Apple platforms; design a custom glyph only if nothing fits. `[sf-symbols]` `[icons]`
**Avoid when** the shape would be an app icon, logo or any trademarked use (see Licence limits).

**Rules**
- **Choose symbols by name, not by drawing a lookalike.** Symbols integrate with the San Francisco system font and align with text in all weights and sizes. `[sf-symbols]`
- **Check availability against your deployment target.** Symbols and features introduced in a given year are not available in earlier operating systems. `[sf-symbols]`
- **Symbols have no intrinsic colour.** They render as template images in the tint colour; don't rely on a default black (breaks in Dark Mode). `[talk: Introducing SF Symbols, 2019]`
- **Don't rasterize or cache symbol images.** Let the system render them at their natural size. `[talk: Introducing SF Symbols, 2019]`
- **Provide alternative text (accessibility labels) for custom symbols and custom icons.** `[sf-symbols]` `[icons]`

### Weights and scales

| Property | Fact |
|---|---|
| Weights | Nine, from ultralight to black; each corresponds to a San Francisco font weight `[sf-symbols]` |
| Scales | Three: small, medium (default), large; defined relative to the cap height of the system font `[sf-symbols]` |
| Total | 27 weight/scale combinations per symbol `[sf-symbols]` |
| Point size | Symbol sizes are font point sizes, not screen dimensions; a symbol set at 28 pt is not 28 x 28 pt `[talk: Introducing SF Symbols, 2019]` |

- **Match symbol weight to adjacent text weight.** A scale changes emphasis against nearby text without breaking weight matching at the same point size. `[sf-symbols]` `[icons]`
- **Use scale, not point size, to adjust emphasis next to text.** Small touches the cap-height lines, medium extends slightly past them, large nearly fills the vertical extent (plus.circle beside the word "Add"). `[sf-symbols]`
- **Don't constrain a symbol to a fixed width and height.** Let it take its natural size from the point size, text style or configuration; a frame breaks centring and can render a "17 pt" symbol very large. `[talk: Introducing SF Symbols, 2019]`
- **Default to centre alignment, horizontal and vertical.** Use baseline alignment when the label has two lines and the symbol belongs to the first. `[talk: Introducing SF Symbols, 2019]`
- **Align by centre or baseline, not frame edges.** Symbols carry invisible margins that differ per symbol, so frames won't match the text frame. `[talk: Introducing SF Symbols, 2019]`

**Build** (all names appear in the sources)
- SwiftUI: `imageScale(_:)`, `renderingMode(_:)`. UIKit: `UIImage.SymbolScale`, `UIImage(systemName:)`, `SymbolConfiguration`, `preferredSymbolConfiguration` on `UIImageView`, `withTintColor`. AppKit: `NSImage.SymbolConfiguration`. `[sf-symbols]` `[talk: Introducing SF Symbols, 2019]`
- A configuration built from a font (`SymbolConfiguration(font:`) matches that font, including custom fonts; configurations are immutable and combined with `applying`. `[talk: Introducing SF Symbols, 2019]`
- `baselineOffsetFromBottom` is in points, positive upward; 0 means the baseline is the image's bottom edge. `withBaselineOffset(fromBottom:)` adds a baseline to an ordinary image. `[talk: Introducing SF Symbols, 2019]`
- System button defaults: system buttons `body large`; regular buttons medium scale; bar buttons large in non-compact size classes and medium in compact. `[talk: Introducing SF Symbols, 2019]` (2019 UIKit presets; verify on a current SDK.)
- `UIImage(systemName:)` finds system symbols only; `UIImage(named:)` returns a custom symbol from the asset catalog before a non-symbol image of the same name. `[talk: Introducing SF Symbols, 2019]`

### Design variants

| Variant | Use for | Source |
|---|---|---|
| Outline (most common) | Toolbars, lists, anywhere a symbol sits beside text | `[sf-symbols]` |
| Fill | More emphasis; iOS tab bars, swipe actions, selection with an accent colour | `[sf-symbols]` |
| Slash | An item or action is unavailable | `[sf-symbols]` |
| Enclosed (circle, square, rectangle) | Better legibility at small sizes | `[sf-symbols]` |

- **Let the container choose outline vs fill.** An iOS tab bar prefers fill; a toolbar takes outline, so you usually don't specify it. `[sf-symbols]`
- **Don't ship your own selected/unselected art for standard components.** Toolbars, tab bars and buttons update the selected state automatically. `[icons]`
- Language- and script-specific variants (Latin, Arabic, Hebrew, Hindi, Thai, Chinese, Japanese, Korean, Cyrillic, Devanagari, several Indic numeral systems) switch automatically with device language. `[sf-symbols]`

### Rendering modes

| Mode | What it does | Use for |
|---|---|---|
| Monochrome | One colour on all layers | Default, toolbars, text-like UI `[sf-symbols]` |
| Hierarchical | One colour, different opacity per layer level (primary/secondary/tertiary) | Depth and emphasis in one accent colour `[sf-symbols]` |
| Palette | Two or more colours, one per layer; two colours on a three-level symbol means secondary and tertiary share the second colour | Coordinating with colour schemes `[sf-symbols]` |
| Multicolor | Intrinsic colours that carry meaning (leaf is green, trash.slash is red); some layers accept other colours | When the colour is part of the meaning `[sf-symbols]` |

- **Use system colours with every mode** so symbols adapt to accessibility settings, vibrancy and Dark Mode. `[sf-symbols]`
- **Verify each rendering mode in each context.** Size and background contrast change legibility; "automatic" picks the symbol's preferred mode but still check it. `[sf-symbols]`
- Layers are organised as primary/secondary/tertiary: `cloud.sun.rain.fill` has cloud, sun and raindrop layers. `[sf-symbols]`

### Gradients (SF Symbols 7+)
- **Gradient rendering makes a smooth linear gradient from one source colour**, across all rendering modes, system and custom colours, and custom symbols. It renders at any size but looks best large. `[sf-symbols]` `[talk: What's new in SF Symbols 7, 2025]`
- **Use it where you want to show depth and dimension**, not on every small toolbar glyph. `[talk: What's new in SF Symbols 7, 2025]` (talk says gradients "really stand out in larger instances"; the "not everywhere" framing is `[judgment]`)
- Build: set the colour rendering mode to gradient with a SwiftUI view modifier, or through the symbol configuration in UIKit/AppKit. `[talk: What's new in SF Symbols 7, 2025]`

### Variable color and variable draw
- **Use variable color for a value that changes (capacity, strength, volume), not for depth.** Layers receive colour as the value crosses thresholds between 0 and 100 percent; use hierarchical rendering for depth. `[sf-symbols]`
- **Let layers that don't change opt out** (the speaker body in `speaker.wave.3`). `[sf-symbols]`
- **Variable draw (SF Symbols 7)** renders a path to a percentage over a reduced-opacity layer; good for download progress, temperature. A symbol can support variable color and variable draw but only one applies at render time. `[talk: What's new in SF Symbols 7, 2025]`
- Crossfade between variable values is automatic in SwiftUI; in UIKit/AppKit use the automatic symbol content transition. `[talk: Animate symbols, 2023]`

### Animations

| Effect | Behaviour | Use for |
|---|---|---|
| Appear / Disappear | Symbol emerges / recedes | Showing or hiding a symbol with presence `[sf-symbols]` |
| Bounce | One elastic up/down movement, plays once by default | An action occurred or needs to happen `[sf-symbols]` |
| Scale | Persistent size change until you set a new scale or remove it | Selected item, tap feedback `[sf-symbols]` |
| Pulse | Opacity varies over time; only annotated layers by default | Ongoing activity, until a condition is met `[sf-symbols]` |
| Variable color | Layers change opacity in sequence; cumulative or iterative; can autoreverse; can hide inactive layers | Progress or activity: playback, connecting, broadcasting `[sf-symbols]` |
| Replace | Swaps one symbol for another: down-up (state change), up-up (forward progression), off-up (emphasises the next state or action) | State toggles `[sf-symbols]` |
| Magic Replace | Smart transition between related shapes (slashes draw on/off, badges appear/disappear); default replace; falls back to down-up for unrelated symbols; matches shared enclosures from SF Symbols 7 | Toggles like mic / mic.slash `[sf-symbols]` `[talk: What's new in SF Symbols 7, 2025]` |
| Wiggle | Moves back and forth on an axis | Highlight a change or call to action the person may miss `[sf-symbols]` |
| Breathe | Opacity and size rise and fall smoothly | Status change or ongoing activity such as a recording session `[sf-symbols]` |
| Rotate | Whole symbol or a part (By Layer, e.g. fan blades) | Task in progress, or mimicking a real object `[sf-symbols]` |
| Draw On / Draw Off (SF Symbols 7+) | Draws along a path through guide points, onscreen or offscreen; all layers, staggered, or one at a time | Progress, or reinforcing meaning such as a directional arrow `[sf-symbols]` |

- **Draw playback options:** By Layer (default, staggered start), Whole Symbol (all together, quicker), Individually (one layer at a time, draws attention to each movement). Draw Off has a reverse switch. `[talk: What's new in SF Symbols 7, 2025]`
- **Pulse vs breathe:** pulse changes opacity only; breathe changes opacity and size. `[sf-symbols]`
- **Animations work on all library symbols, every rendering mode, weight and scale, and on custom symbols.** `[sf-symbols]`

**Rules**
- **Apply symbol animations judiciously.** Too many overwhelm and distract. `[sf-symbols]`
- **Give every animation a clear purpose tied to the symbol's intent.** Each type has a discrete movement that signals a type of action; consider how it might be misread. `[sf-symbols]`
- **Use animation to carry information compactly** (feedback that something happened, status in little space). `[sf-symbols]`
- **Match animation to the app's tone** and brand identity. `[sf-symbols]`
- **Respect Reduce Motion** for looping effects (pulse, breathe, rotate). `[judgment]` see `motion-haptics.md`

**Build**
- SwiftUI: `symbolEffect` modifier. Indefinite effects take `isActive:`; discrete effects (bounce) take a `value` that triggers on change; `options` sets a preferred repeat count. `[talk: Animate symbols, 2023]`
- Names are dot-separated Swift: `.bounce`, `.variableColor.iterative.reversing`, `.scale.up`, `.appear`, `.disappear`. `[talk: Animate symbols, 2023]`
- Replace in SwiftUI: `contentTransition` with `symbolEffect`. Appear/Disappear as a layout-changing transition: `transition` with `symbolEffect`. `symbolEffectsRemoved` stops a view inheriting effects. `[talk: Animate symbols, 2023]`
- UIKit/AppKit: `addSymbolEffect`, `removeSymbolEffect`, `setSymbolImage`; `isSymbolAnimationEnabled` on `UIControl` and `UIBarButtonItem`. `[talk: Animate symbols, 2023]`
- Draw: `symbolEffect` modifier with Draw On/Off; override the By Layer default inline. `[talk: What's new in SF Symbols 7, 2025]`
- Effects are in the `Symbols` framework; `SymbolEffect` is the type. `[sf-symbols]`

### Custom symbols

**Use when** no system symbol matches. Start from the exported template of a similar symbol and edit it in a vector tool. `[sf-symbols]`

**Rules**
- **Use the template as a guide.** Match the system set in detail level, optical weight, alignment, position and perspective. Aim for simple, recognizable, inclusive, directly related to the action or content. `[sf-symbols]`
- **Annotate layers** to assign each a colour or hierarchy level (primary/secondary/tertiary); this enables the rendering modes. `[sf-symbols]`
- **Optimise layers for animation.** Annotate layers in the SF Symbols app; Z-order sets the colour order for variable color, front-to-back or back-to-front; layer groups move related layers together. `[sf-symbols]`
- **Draw whole shapes and use erase layers for cut-outs** (person.2.fill example) so animations behave. `[sf-symbols]`
- **Test with every animation preset.** Shapes can look wrong in motion. `[sf-symbols]`
- **Use negative side margins if a badge widens the symbol**, with names like `left-margin-Regular-M`. `[sf-symbols]`
- **Don't bake enclosures or badges into custom symbols;** use the component library to make variants consistent with system symbols. `[sf-symbols]`
- **For Draw, annotate guide points.** At least two per path (start = open circle, end = closed circle; corners = diamonds). Annotate the regular weight; ultralight and black are interpolated, and guide points must stay in the same order across the three. Adaptive end caps only on single-direction symbols. An arrowhead must be a separate path to attach. `[talk: What's new in SF Symbols 7, 2025]`
- **Minimum template content (2019 process):** regular weight at medium scale first, then the regular scales; add bold for the Bold Text setting; add medium and bold for all Dynamic Type styles. Layers are named by weight and scale. `[talk: Introducing SF Symbols, 2019]`
- **Don't design replicas of Apple products.** Apple products are copyrighted. `[sf-symbols]`

### Licence limits (what the HIG says)
- **Don't use SF Symbols, or confusingly similar images, in app icons, logos or any other trademarked use.** Read the terms and conditions in the SF Symbols app download. `[sf-symbols]`
- **Some symbols depict Apple products and features and are copyrighted.** You may display them in your app but not customise them; the SF Symbols app badges these with an Info icon and the inspector pane states the restrictions. `[sf-symbols]`
- SF Symbols are for Apple-platform apps; the symbol fonts are for design only, not for deployment. `[talk: Introducing SF Symbols, 2019]` (the "Apple platforms only" reading beyond that is `[judgment]`; check the licence)

---

## Interface icons (glyphs)

Interface icons use streamlined shapes and touches of colour to say one simple thing; app icons carry rich detail. Both interface icons and symbols are black-and-clear images; the system applies other colours to the black areas. `[icons]`

**Rules**
- **Make each icon a recognizable, highly simplified design with a familiar metaphor** tied directly to the action or content. `[icons]`
- **Keep size, level of detail, stroke weight and perspective consistent across every icon in the app,** whether custom, system or mixed. Adjust dimensions for visual weight (a light alarm clock needs more height to balance). `[icons]`
- **Match icon weight to adjacent text** unless you intentionally emphasise one. `[icons]`
- **Pad custom icons for optical centring** (a download arrow looks too low if geometrically centred). Adjustments are small but visible; bake them into asset padding. `[icons]`
- **Prefer gender-neutral human figures;** avoid images hard to recognize across cultures or languages. `[icons]`
- **Put text in an icon only when essential,** and localize any characters. For abstract text, supply a flipped right-to-left version. `[icons]`
- **Use vector (PDF or SVG) for custom interface icons.** PNG doesn't scale, so you'd need multiple versions each. `[icons]` `[images]`
- **Don't use replicas of Apple hardware;** if you must show hardware, use Apple Design Resources images or the SF Symbols for Apple products. `[icons]`
- **Add accessibility labels to custom icons.** `[icons]`

### Standard icons (common action → SF Symbol name) `[icons]`

| Group | Action → symbol |
|---|---|
| Editing | Cut → `scissors` · Copy → `document.on.document` · Paste → `document.on.clipboard` · Done → `checkmark` · Cancel → `xmark` · Delete → `trash` · Undo → `arrow.uturn.backward` · Redo → `arrow.uturn.forward` · Compose → `square.and.pencil` · Duplicate → `plus.square.on.square` · Rename → `pencil` · Move to → `folder` · Attach → `paperclip` · Add → `plus` · More → `ellipsis` |
| Selection | Select → `checkmark.circle` · Deselect → `xmark` · Delete → `trash` |
| Text formatting | Superscript → `textformat.superscript` · Subscript → `textformat.subscript` · Bold → `bold` · Italic → `italic` · Underline → `underline` · Align Left → `text.alignleft` · Center → `text.aligncenter` · Justified → `text.justify` · Align Right → `text.alignright` |
| Search | Search → `magnifyingglass` · Find → `text.page.badge.magnifyingglass` · Filter → `line.3.horizontal.decrease` |
| Sharing | Share → `square.and.arrow.up` · Print → `printer` |
| Accounts | Account → `person.crop.circle` |
| Ratings | Dislike → `hand.thumbsdown` · Like → `hand.thumbsup` |
| Layer ordering | Bring to Front → `square.3.layers.3d.top.filled` · Send to Back → `square.3.layers.3d.bottom.filled` · Bring Forward → `square.2.layers.3d.top.filled` · Send Backward → `square.2.layers.3d.bottom.filled` |
| Other | Alarm → `alarm` · Archive → `archivebox` · Calendar → `calendar` |

The snapshot lists these actions with no separate symbol name (they appear to share the neighbouring row's icon): Save, Close, Folder, Find and Replace, Find Next, Find Previous, Use Selection for Find, Export, User, Profile. Don't invent names for them; check the SF Symbols app. `[icons]`

### macOS document icons `[icons]`
- Supply any mix of background fill, centre image and text; the system composites onto the folded-corner shape. Without one, macOS builds an icon from your app icon and the file extension.
- Keep images simple with a reduced palette; document icons show as small as 16x16 px. Reduce detail at small sizes (fewer, thicker grid lines; remove them at 16x16).
- Don't put important content in the top-right corner of the background fill (the fold covers it).

| Asset | Sizes (@1x / @2x) |
|---|---|
| Background fill | 512x512 / 1024x1024 · 256x256 / 512x512 · 128x128 / 256x256 · 32x32 / 64x64 · 16x16 / 32x32 px |
| Centre image | 256x256 / 512x512 · 128x128 / 256x256 · 32x32 / 64x64 · 16x16 / 32x32 px |

- The centre image is half the document icon canvas; keep about 10% margin so the image fills about 80% of its canvas (205x205 px within 256x256). `[icons]`
- Supply a short term if the extension is unfamiliar (system capitalizes it and scales it to fit). `[icons]`

---

## App icons

**Use when** designing or reviewing an app icon. The icon appears on the Home Screen, in search, notifications, Settings and share sheets. `[app-icons]`

### Layers and tools
- **Prefer a layered icon.** Layered icons get depth and system effects (specular highlights, refraction, translucency) that adapt with icon size and vary across system versions. iOS, iPadOS, macOS and watchOS icons = one background layer plus one or more foreground layers. `[app-icons]`
- **Build iOS, iPadOS, macOS and watchOS icons in Icon Composer** (included with Xcode; also on the Developer site). There you set the background, place foreground layers, apply glass effects, annotate default/dark/mono variants, preview across system versions and export. `[app-icons]`
- **Output is one `.icon` file** covering iPhone, iPad, Mac and Watch; drag it into Xcode and choose it in the Project Editor. `[talk: Create icons with Icon Composer, 2025]`
- **tvOS:** two to five layers with parallax on focus. **visionOS:** a background plus one or two layers on top (Images page says two to three layers in all), shown as a 3D object. Add layers to an image stack in Xcode; preview with Parallax Previewer / Parallax Exporter from Apple Design Resources. `[app-icons]` `[images]`
- **Prefer clearly defined edges** on foreground layers; avoid soft or feathered edges so system highlights and shadows look right. `[app-icons]`
- **Vary opacity across foreground layers for depth.** Import opaque layers and adjust transparency in Icon Composer. `[app-icons]`
- **Backgrounds:** solid colours and gradients are supported natively in Icon Composer, so don't import a background image normally. If you do, it must be full-bleed and opaque. Choose a gradient that responds well to system lighting. `[app-icons]`
- **Layers: vector first.** SVG or PDF, outline artwork, convert text to outlines. PNG for mesh gradients and raster art (lossless). `[app-icons]` `[talk: Create icons with Icon Composer, 2025]`
- **Group layers to apply effects together;** groups expose extra Liquid Glass controls (specular, refraction, translucency). Icon Composer: one group by default, up to four; specular can be turned off per group, Liquid Glass off per layer. `[app-icons]` `[talk: Create icons with Icon Composer, 2025]`
- **Source art: flat and opaque.** Add shadow, blur, specular and translucency in Icon Composer, not in the artwork. Split colours onto their own layers so a dark variant is one fill change. Number export files in Z order. `[talk: Create icons with Icon Composer, 2025]`

### Icon formats (Oct 28, 2026 update) `[app-icons]`
| Format | Behaviour |
|---|---|
| Layered Icon Composer file (recommended) | Full control over where Liquid Glass applies and how colour works across appearances |
| Nonlayered bitmap (PNG) | System tries to segment foreground from background into two layers so dark and tinted work; applies glass to large simple shapes, **not** to small complex elements like text and thin lines |

- **Provide the Icon Composer format** unless the artwork is very complex or illustrative; bitmaps still get the specular edge treatment. `[app-icons]` `[talk: Create icons with Icon Composer, 2025]`
- Applies to iOS, iPadOS, macOS and watchOS. `[app-icons]`

### Appearances (iOS, iPadOS, macOS)
People choose default, dark, clear or tinted Home Screen icons; the system generates any variant you don't supply. `[app-icons]`

| Appearance | Notes |
|---|---|
| Default (light) | Your base design |
| Dark | Derive from the light icon; complementary colours; avoid excessively bright images; colour backgrounds give the most contrast `[app-icons]` |
| Clear (light/dark) | Translucent glass, even more subdued `[app-icons]` |
| Tinted (light/dark) | Dark tint adds colour to the foreground; light tint infuses colour into the glass `[talk: Say hello to the new look of app icons, 2025]` |

- Icon Composer previews six: Default, Dark, Clear light, Clear dark, Tinted light, Tinted dark; the talk says annotations were renamed default, dark and mono, with the artwork producing clear and tinted. `[talk: Create icons with Icon Composer, 2025]` (check the tool's current labels)
- **Keep core features the same in every appearance;** don't swap elements per variant. `[app-icons]`
- **Make dark and tinted icons feel at home beside system icons and widgets;** dark is more subdued, clear and tinted more so. Keep it visible, legible, recognizable. `[app-icons]`
- **Mono legibility:** make at least one element (usually the most prominent) white; map other colours to grays; tune the automatic conversion. `[talk: Create icons with Icon Composer, 2025]`
- **Alternate app icons** (iOS, iPadOS, tvOS, compatible visionOS apps): keep each closely related to your content, never mistakable for another app. iOS/iPadOS alternates need their own dark, clear and tinted variants and are subject to App Review. `[app-icons]`

### Shape, grid and design rules
- Shapes: iOS/iPadOS/macOS square with system-masked rounded corners; tvOS rectangular, rounded; visionOS and watchOS square, masked to a circle. **Supply unmasked square (or tvOS rectangular) layers;** pre-masked layers hurt highlights and give jagged edges. `[app-icons]`
- **Keep primary content centred** (especially visionOS, watchOS); use the grids in the production templates (Figma, Sketch, Photoshop, Illustrator) from Apple Design Resources. `[app-icons]` `[talk: Say hello to the new look of app icons, 2025]`
- One unified grid across platforms with a rounder corner radius; circular artwork has a framed circle. On macOS the canvas now acts as a mask, so include tabs and other secondary elements inside it; redraw irregular icons to fill the canvas. `[talk: Say hello to the new look of app icons, 2025]`
- **Embrace simplicity.** One core idea, minimal shapes, simple background; you needn't fill the canvas. `[app-icons]`
- **Keep a visually consistent design on all platforms you support.** `[app-icons]`
- **Consider filled, overlapping shapes** for depth, e.g. a lighter inner disc on a darker outer disc rather than outline-in-outline. `[app-icons]`
- **Text only if essential to the experience or brand.** Text doesn't support accessibility or localization and is often too small. A first-letter mnemonic is fine; avoid words like "Watch", "Play", "New", "For visionOS". On tvOS keep text above other layers. `[app-icons]`
- **Prefer illustrations to photos; don't replicate UI components or use screenshots.** Avoid extremely thin lines and sharp corners. `[app-icons]`
- **Don't use Apple hardware replicas** (copyrighted). `[app-icons]`
- **Let the system handle effects.** Don't bake in specular highlights, inter-layer drop shadows, bevels, blurs or glows; if you do, test in Icon Composer, a simulated device or a physical device. `[app-icons]`
- **Frontal, flat views over realistic 3D;** fewer overlapping elements; round corners and bolder strokes for elements that get the material. `[talk: Say hello to the new look of app icons, 2025]`
- **Backgrounds:** soft light-to-dark gradients suit the lighting; use the System Light / System Dark gradients instead of pure white or black; lean towards colour backgrounds so modes differ. `[talk: Say hello to the new look of app icons, 2025]`

### Specifications `[app-icons]`

| Platform | Layout shape | After masking | Layout size | Style | Appearances |
|---|---|---|---|---|---|
| iOS, iPadOS, macOS | Square | Rounded rectangle | 1024x1024 px | Layered | Default, dark, clear light, clear dark, tinted light, tinted dark |
| tvOS | Rectangle (landscape) | Rounded rectangle | 800x480 px | Layered (parallax) | N/A |
| visionOS | Square | Circular | 1024x1024 px | Layered (3D) | N/A |
| watchOS | Square | Circular | 1088x1088 px | Layered | N/A |

- Colour spaces: sRGB (colour), Gray Gamma 2.2 (grayscale), Display P3 (wide-gamut, iOS, iPadOS, macOS, tvOS, watchOS only). The system scales smaller sizes for you. `[app-icons]`
- The 1088 px watchOS canvas overshoots the rounded rectangle on the same grid; scale elements that touch the canvas edge so they still touch on Watch. `[talk: Create icons with Icon Composer, 2025]`

### Platform notes
- **tvOS:** keep a safe zone; the system crops foreground layers more than background when focused. `[app-icons]`
- **visionOS:** don't add a hole/concave shape to the background layer (shadow and highlights make it stand out). `[app-icons]`
- **watchOS:** don't use black as the icon background; lighten it. `[app-icons]`

---

## Images

### Resolution and scale factors `[images]`
A point is an abstract unit; on 2D platforms it maps to a varying number of pixels, in visionOS it's an angular value. Name bitmaps with `@1x`, `@2x`, `@3x` in the asset catalog.

| Platform | Scale factors to supply |
|---|---|
| iOS | @2x and @3x |
| iPadOS, watchOS | @2x |
| macOS, tvOS | @1x and @2x |
| visionOS | @2x or higher |

- **Provide high-resolution assets for every bitmap and every supported device;** design at the lowest resolution and scale up, placing vector control points at whole values so they stay aligned at 2x and 3x. `[images]`
- **Include a colour profile with each image;** test on a range of real devices (pixelation, stretching, compression). `[images]` see `color.md`

### Formats `[images]`
| Image type | Format |
|---|---|
| Raster / bitmap | De-interlaced PNG |
| PNG not needing 24-bit colour | 8-bit palette |
| Photos | JPEG (optimised) or HEIC |
| Stereo / spatial photos | Stereo HEIC |
| Flat icons, interface icons, flat artwork needing scaling | PDF or SVG |

### Platform differences
- **tvOS:** layered images (two to five layers) are required for parallax; a tvOS app icon must be layered, other focusable images including Top Shelf are strongly encouraged. Background layer must be opaque (error otherwise); keep text in the foreground; keep layering subtle; leave a safe zone; preview in Xcode, Parallax Previewer or Parallax Exporter, then on a real TV. Standard views with system focus APIs (such as `FocusState`) get parallax automatically; runtime-downloaded layered images need `.lcr` (made with `layerutil`). `[images]`
- **visionOS:** prefer vector art for 2D images; avoid bitmaps that scale up badly. If you rasterize, @2x is fine at common distances but may blur up close; higher resolutions cost file size and performance (especially over @6x), so apply high-quality image filtering. Spatial photos use stereo HEIC with spatial metadata; show them in standalone views (sheet or window) rather than inline; use the feathered glass background effect (`GlassBackgroundEffect`) for text over them; spatial scenes take seconds to generate, so use them for specific moments. `[images]`
- **watchOS:** avoid transparency to keep files small, except template images (complications, menu icons) where the system uses it to place colour. Autoscaling PDFs: design for 40mm/42mm at 2x; scale is 38mm 90%, 40mm 100%, 41mm 106%, 42mm 100%, 44mm 110%, 45mm 119%, 49mm 119%. `[images]`

---

## Branding

**Rules**
- **Branding defers to content.** A screen element that only displays a brand asset takes room from content. `[branding]`
- **Express brand through familiar components and standard patterns,** keeping size, placement and behaviour familiar when you customise. `[branding]`
- **Apply the accent/brand colour judiciously.** Use it for primary actions and status indicators (unread badges, selected tab icon), not on every control. To express brand through colour, consider placing it in the content layer so it scrolls beneath Liquid Glass controls and is picked up dynamically (airport-map example). `[branding]` see `liquid-glass.md`, `color.md`
- **Don't display your logo throughout the app** unless essential for context. `[branding]`
- **Don't treat the launch screen as branding;** it disappears too quickly. Use a welcome or onboarding screen instead. `[branding]` see `patterns.md`
- **Custom fonts:** consider them for headlines and subheads with system fonts for body and captions; they must stay legible and support Bold Text and Dynamic Type. `[branding]` see `typography.md`
- **Use your brand voice in written communication.** `[branding]` see `writing.md`
- **Apple trademarks must not appear in your app name or images.** `[branding]`

---

## Web equivalents `[judgment]`
- SF Symbols are licensed for Apple-platform apps; don't ship them in a website. Use an open icon set with a stroke weight that matches your text weight and a consistent grid (outline for chrome, fill for selected). `[judgment]`
- Mirror the weight/scale idea in CSS: size icons in `em`, centre them with the text line, and pick the stroke weight that matches the font weight. `[judgment]`
- Never redraw or approximate Apple-product symbols or the Apple logo; use a neutral generic device icon. `[sf-symbols]` `[icons]` (HIG bans replicas of Apple products)
- Web favicons / PWA icons: use a single simple mark on a solid or gradient field, no text, no screenshot. `[judgment]` (adapted from `app-icons`)

## Mistakes
- Fixed `width`/`height` on symbols, then wondering why they look off-centre. `[talk: Introducing SF Symbols, 2019]`
- Multicolor or palette rendering on every glyph; colourful icons on colourful content. `[judgment]`
- Mixing outline and fill, or mixed stroke weights, in one toolbar. `[icons]`
- Redrawing "share", "trash" or "settings" instead of using the standard symbol. `[icons]`
- App icon with baked-in shadows, bevels, gloss, a pre-rounded mask, text, a photo or a UI screenshot. `[app-icons]`
- Pure white or pure black icon backgrounds; a dark icon that swaps elements from the light one. `[app-icons]` `[talk: Say hello to the new look of app icons, 2025]`
- Using a single flat 1024 PNG as the only plan (stale; use layered Icon Composer files). `[app-icons]`
- Logo on every screen; brand colour on every control. `[branding]`
- Animating every symbol, or using looping effects with no meaning. `[sf-symbols]`
