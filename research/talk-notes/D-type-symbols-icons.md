# Typography, SF Symbols, icons and color — notes from Apple design talks

## How to Pick a Custom Font (WWDC, 2017)
URL: https://developer.apple.com/videos/play/wwdc2017/815/
- **Core ideas**
  - Pick a typeface by answering two questions: what is the intended use, and what impression should the app make.
  - Describe any letterform with two terms: *structure* (the path the tool follows) and *contrast* (stroke modulation).
  - Text faces must stay readable when scaled down: lower contrast, sturdier strokes, looser spacing at small sizes.
  - Display faces can take high contrast, extreme weights and decorative styles, and should be spaced tightly.
  - Style carries learned associations that differ from person to person, so learn what people expect from a style.
  - Pair fonts by typographic contrast (size, weight or style). Start small: two typefaces is the sensible default.
  - Equal point sizes can look different in scale; compare candidates side by side and pick the closest match rather than tweaking point sizes.
- **Concrete guidance** — none numeric and no API names. Qualitative rules as spoken: avoid extremes of weight or style in text; make a stylistic difference "strong enough to be obvious" when pairing; pick a font for its style, not its name.
- **Examples Apple used** — none from Apple apps. The talk uses hypothetical apps: a sign-painter conference schedule, a dictionary, and a news layout.
- **One short quote** — "A headline usually looks better if it's tightly spaced."
- **Still current?** The structure, contrast, text-versus-display and pairing principles hold. The 2017 font examples are illustrative only; later talks cover SF optical sizes and variable fonts (2020) and width styles (2022).

## Introducing SF Symbols (WWDC, 2019)
URL: https://developer.apple.com/videos/play/wwdc2019/206/
- **Core ideas**
  - Symbols are vector images drawn to match SF weights and specified in typographic points, so they sit on the same baseline as text.
  - Scales (small, medium, large) change a symbol's size while its point size stays the same; each scale is weight-matched and optically centred on cap height.
  - Do not constrain a symbol by width and height. Let it take its natural size, driven by point size, text style or configuration.
  - Default to centre alignment, vertical and horizontal. Use baseline alignment when a label has two lines; UIKit uses the symbol's typographic information.
  - Custom symbols start from an exported SVG template whose layers are named by weight and scale. Xcode uses that template directly.
  - Symbols have no intrinsic colour: they render as template images in the tint colour. Avoid caching and rasterizing them.
- **Concrete guidance**
  - "over 1,000 to choose from" (as spoken).
  - Default scale is medium; small and large are selected through the Typography panel, or through OpenType features (as spoken: "open Type Features").
  - Template minimum: regular at medium scale, then the regular scales; add bold for the bold text setting; for all Dynamic Type styles, include medium and bold too.
  - `UIImage(systemName:` takes the name copied from the SF Symbols app.
  - `SymbolConfiguration` with a large scale, applied with `preferredSymbolConfiguration` on `UIImageView`. `SymbolConfiguration(font:` matches a font; configurations are immutable and combined with `applying`.
  - Symbol point sizes are font point sizes, not screen dimensions. A symbol at 28 points is not 28 × 28 points.
  - `baselineOffsetFromBottom` is in points; going up is positive. Zero means the baseline is the bottom of the image. `withBaselineOffsetFromBottom` adds a baseline to an ordinary image.
  - System buttons default to `body large`. Regular buttons get a medium-scale preset. Bar buttons are large in non-compact size classes and medium in compact ones.
  - `withTintColor` tints an image; `draw(at` is preferred over `draw(in` for symbols; `withConfiguration` sets size and weight on an image.
- **Examples Apple used**
  - Voice Memos: the time control uses Arabic numerals in the Arabic locale.
  - Wi-Fi networks list: the info button as the model for system buttons.
  - Demo apps in the talk: a slideshow speed control, a comments list with an avatar placeholder, and a pop-over with actions.
- **One short quote** — "Symbol point sizes are not screen point sizes."
- **Still current?** The principles hold: point-based sizing, scales, baseline and centre alignment, template customisation, no rasterizing. The 2019 symbol count and the iOS 13 rounder, heavier look are superseded by later symbol releases, including SF Symbols 7 (2025).

## What's New in iOS Design (WWDC, 2019)
URL: https://developer.apple.com/videos/play/wwdc2019/808/
- **Core ideas**
  - Every app should support Dark Mode. Think of Dark Mode as the lights being dimmed, not everything being flipped.
  - Use semantic colours (named by purpose, not value) so they adapt between modes without two parallel palettes.
  - Hierarchy comes from label levels (primary, secondary, tertiary, quaternary) and from base versus elevated backgrounds. Elevated is used for foreground and sheet content.
  - Prefer semi-transparent fill and separator colours. Use opaque grays where transparency would look broken, such as overlapping grid lines.
  - Over materials, use vibrancy rather than solid colours.
  - Use UIKit controls rather than recreating them; use the system palette in custom controls.
  - A modal is for switching modes, not for the animation. Keep buttons on cards, since not everyone will swipe.
  - Every object should have a contextual menu, and its actions should remain available elsewhere in the interface.
- **Concrete guidance**
  - Dynamic tint variants: aim for a contrast ratio of 4.5 to 1 or higher between Light and Dark variants (as spoken: "4.5 to 1").
  - Tint colours get lighter in Dark Mode and darker in Light Mode.
  - Four materials: thick, regular, thin, ultra-thin. Regular is the default.
  - Six fully opaque gray values. SF Symbols now has "over 1500 symbols"; each comes in nine weights, with small, medium and large scales.
  - Large-title navigation bars draw without background or shadow; these fade back in when content scrolls under them.
  - Card-style sheets: swipe down anywhere to dismiss; scrolled content scrolls back to the top first.
  - Contextual menus: tap and hold; the preview stacks above the menu on iPhone in portrait, and on iPad with three commands or fewer. Destructive actions are labelled red.
- **Examples Apple used**
  - Contacts: base background when alone, elevated when shown in a modal from Phone.
  - Mail on iPad: a slide-over, side-by-side multitasking, and a compose sheet.
  - Settings: master-view large-title navigation bar with no background or shadow.
  - Calendar: a child view for event detail, a modal sheet for create and edit.
- **One short quote** — "it's often helpful to think about the lights as having been dimmed rather than everything being flipped inside out."
- **Still current?** Semantic colours, label hierarchy, the 4.5 to 1 contrast check, the modal-for-mode rule and context menus hold. The flat four-material set, the large-title bar with no background, and the card-sheet visuals predate Liquid Glass (iOS 26) and are superseded.

## The details of UI typography (WWDC, 2020)
URL: https://developer.apple.com/videos/play/wwdc2020/10175/
- **Core ideas**
  - Changing point size has subtle effects on legibility. Optical sizes balance legibility and detail, and letter spacing and letterforms change with size.
  - Old approach: two separate designs, SF Text below 20 points and SF Display from 20 points up.
  - Variable fonts put optical size on an axis, so one font adapts continuously. Design tools expose sliders; predefined instances are usually better for system fonts.
  - Tracking is added space between glyphs on top of the side bearings. It is not kerning. Tracking should be size-specific.
  - Leading is the space between lines; line height includes it. Change leading through text styles, not by hand.
  - Text styles bundle weight, point size and leading; use them for hierarchy and for Dynamic Type.
  - Override system typography only in exceptional cases.
- **Concrete guidance**
  - SF Pro now moves from Text to Display between 17 and 28 points (replacing the hard break at 20 points). Use the new tracking values in that range.
  - `tight` tracking table: use the tracking API for truncated strings, not kerning, and the tight tracking table so the system tightens text legibly.
  - Leading: tight reduces line height by two points and loose increases it by two points on iOS and macOS; watchOS adjusts by one point.
  - Body example: 22-point line height; tight gives 20, loose gives 24.
  - Emphasized styles come from the bold symbolic trait on a text-style descriptor (for example title1). The actual weight can be medium, semibold, bold or heavy.
  - `fontDescriptor withDesign` (as spoken) applies SF Pro Rounded, New York or SF Mono designs.
  - `UIFontMetrics` (from iOS 11) with `scaledFont` scales a custom font. `ScaledMetric` scales constants such as padding.
  - SwiftUI: `font(.custom` with `relativeTo:` (defaults to body from iOS 14) and `fixedSize` for a font that does not scale.
  - CSS names: `system-ui`, `ui-rounded`, `ui-serif`, `ui-monospace`.
  - Catalyst: iOS sizes at 77%; "Optimize Interface for Mac" in Xcode gives the new Mac sizes.
- **Examples Apple used**
  - Calendar: emphasized weight for the month and year header.
  - Mail: emphasized large-title text style on the large navigation title.
  - Fitness: tight leading. Maps: loose leading for long text.
  - Books and Reminders: SF Pro Rounded.
- **One short quote** — "You should only override the default system behavior in exceptional cases."
- **Still current?** The optical-size, tracking, text-style and Dynamic Type principles hold. Superseded: the old hard 20-point Text/Display break, and tracking values from before this talk. The 17–28 point transition and its tracking tables are the current behaviour the talk describes; the 2022 width axis adds to it. The large-title bar look is superseded by Liquid Glass.

## Meet the expanded San Francisco font family (WWDC, 2022)
URL: https://developer.apple.com/videos/play/wwdc2022/110381/
- **Core ideas**
  - SF is a family: SF Pro and SF Pro Rounded (main system fonts), SF Compact and SF Compact Rounded (watchOS), SF Mono, and SF Arabic and SF Arabic Rounded.
  - Width is a new SF Pro axis, added next to weight and optical size, because those two could not cover some needs in Photos, News and Maps.
  - A width changes horizontal proportions only. Vertical proportions and stem thickness stay consistent, so widths mix predictably.
  - Styles near the centre of the style map are neutral; styles at the edges, with extreme weight or width, are expressive and suit attention-getting places.
  - Narrow widths save space in headlines, but legibility limits them. Compressed can be too tight for long passages.
  - Contrast in both width and weight makes a stronger hierarchy than either alone.
  - SF Pro covers Latin, Greek and Cyrillic. For other scripts, the talk advises having a fallback plan.
- **Concrete guidance**
  - Widths: Condensed, Compressed and Expanded, joining Regular width.
  - Weights run from Ultralight to Black; each SF Arabic weight is one of nine.
  - News example: a headline runs five lines in regular width, four in Condensed, and three in Compressed (as spoken).
  - Maps: Expanded width with loose tracking for large geographic labels such as mountain ranges. No API names given; fonts download from developer.apple.com.
- **Examples Apple used**
  - Photos: Memories titles mixing Compressed and Expanded.
  - News: Condensed and Compressed headlines; Expanded for captions and bylines.
  - Maps: several SF widths for roads, countries and continents.
  - Reminders and Fitness: SF Arabic Rounded.
- **One short quote** — "Remember that fonts are design tools that are meant to make interfaces beautiful, but most importantly legible and accessible."
- **Still current?** Current. Width, weight and hierarchy principles hold, and the 2022 families are still the system fonts. No visual specifics are superseded by Liquid Glass here.

## Say hello to the new look of app icons (WWDC, 2025)
URL: https://developer.apple.com/videos/play/wwdc2025/220/
- **Core ideas**
  - Icons use a Liquid Glass material with edge highlights, frostiness and translucency. It makes icons look lit from within and responds to gyro input on the Home Screen.
  - Appearance modes: a monochrome glass in light or dark, a dark tint that adds colour to the foreground, and a light tint where colour is infused into the glass.
  - One unified grid for all platforms, with a rounder corner radius for the rounded rectangle and a framed circle for circular artwork.
  - On macOS the canvas now acts as a mask; include secondary elements such as tabs within it.
  - Layer foreground shapes for depth, but avoid realistic 3D perspectives that compete with the material. Use frontal, flat views.
  - Reduce overlapping and remove baked-in static effects such as drop shadows and bevels; let the material supply them.
  - Use softer light-to-dark backgrounds and colour backgrounds; avoid pure white and pure black.
- **Concrete guidance**
  - Canvas: 1024 pixels for iOS, iPadOS and macOS; 1088 pixels for watchOS, which overshoots the rounded rectangle.
  - Templates for Figma, Sketch, Photoshop and Illustrator are on the Apple Design Resources page.
  - "Ideally, sharp edges and thin lines should be avoided." Use bolder line weights for elements that receive the material.
  - Existing rounded-rectangle Mac icons are masked or extended automatically; irregular ones have drop shadows removed and are auto-scaled, but redrawing to fill the canvas is better.
  - No API names.
- **Examples Apple used**
  - Messages: single foreground layer with translucency.
  - Podcasts: stacked shapes replace a stencil style.
  - Chess: frontal, flatter view replaces a 3D one.
  - Preview: magnifier with a clear focus point.
  - Photos: fewer overlapping petals, updated colours.
  - Home: fewer layers, rounder shapes.
  - Settings: rounder gear wheels. Contacts (Mac): divider tabs included in the canvas. Photo Booth: redrawn to fill the canvas.
- **One short quote** — "We've also developed a System Light and System Dark gradient that should be used instead of pure white or black backgrounds."
- **Still current?** Current. This is the design language that replaces the earlier per-device artwork and the baked-in effects this talk tells designers to remove.

## What's new in SF Symbols 7 (WWDC, 2025)
URL: https://developer.apple.com/videos/play/wwdc2025/337/
- **Core ideas**
  - Symbols are built from outlined shapes, not stroked paths. Some shapes use two paths in opposite directions so each can animate on its own.
  - Draw animates symbols along their paths, like handwriting. It has On and Off presets.
  - Variable draw shows progress as a path rendered to a percentage over a reduced-opacity layer. A symbol uses variable colour or variable draw, not both, at render time.
  - Magic Replace matches shared enclosures and can combine Draw Off on the outgoing symbol with Draw On on the incoming one.
  - Gradients come from one source colour, applied across all rendering modes, for symbols at any size.
  - Custom symbols need guide points that tell the system where each path draws.
- **Concrete guidance**
  - Draw playback options: By Layer (default), Whole Symbol, and Individually.
  - Draw Off has a reverse switch.
  - Guide points: at least two per path; the start point is an open circle and the end point a closed circle; corner points are diamonds.
  - Annotate the regular weight. The system interpolates ultralight and black. The talk says "nine different weights and three scales" and that only three need annotating.
  - Adaptive end caps are available only on single-direction symbols.
  - An arrowhead must be a separate path to become an attachment.
  - API: `symbolEffect` modifier; in the SwiftUI example, the symbol draws off and back on when `isHidden` changes. AppKit and UIKit take Draw On or Draw Off. Variable draw uses the variable value mode; gradient rendering is set with a SwiftUI view modifier or through the symbol configuration in UIKit and AppKit.
- **Examples Apple used**
  - wind (draws left to right); an Arabic character (right to left); heart (two paths); line.diagonal; line.3.horizontal; wave.3.up (bidirectional from the centre); circle; arrows; thermometer (variable draw on the meter layer only); scribble.variable.
- **One short quote** — "Draw animations rely on a set of guide points to be placed along the desired draw path."
- **Still current?** Current. Draw, variable draw, Magic Replace and gradients are all 2025 features.

## Create icons with Icon Composer (WWDC, 2025)
URL: https://developer.apple.com/videos/play/wwdc2025/361/
- **Core ideas**
  - Icon Composer turns exported layers into one `.icon` file that covers iPhone, iPad, Mac and Watch, with glass applied in the tool.
  - Keep source art flat and opaque. Add shadows, blur, specular and translucency in Icon Composer, not in the artwork.
  - Layer by Z-depth: the bottom layer is the background and each layer above sits in front. Separate colours into their own layers so variants are one fill change away.
  - Use vector exports where you can; PNG for gradients, raster images or anything SVG cannot express.
  - Never export the rounded-rectangle or circle mask; the system applies it.
  - Tune each appearance variant; for Watch, check optical balance on the circle and scale up any element that touches the canvas edge.
- **Concrete guidance**
  - Canvas: 1024 pixels for iPhone, iPad and Mac; 1088 pixels for Watch.
  - Six appearances, as listed: Default, Dark, Clear light, Clear dark, Tinted light, Tinted dark. The talk later says these were renamed to default, dark and mono, with the artwork producing the clear and tinted variants.
  - Groups: one by default, up to four. The talk used all four for Home.
  - Specular can be switched off per group; Liquid Glass can be switched off per layer.
  - Save the `.icon` file and drag it into Xcode, then choose it in the Project Editor.
  - Number layers in Z-order, or reorder them later.
  - No API names.
- **Examples Apple used**
  - Messages: one foreground layer.
  - Home: four groups, each layer its own piece of glass.
  - Translate: speech bubbles split into two layers, with type separated from bubbles.
  - Calendar: specular turned off on the group where the day tile looked pillowy.
  - Dictionary: the maroon bookmark lost against black, so the fill was changed for dark.
  - Siri: excluded the mask from the export.
- **One short quote** — "Essentially, each layer represents a step in Z depth, where the bottom is the background and the other stack on top."
- **Still current?** Current as a process, but the talk presents Icon Composer as a beta tool with features still to come. Check the tool's own settings before relying on exact appearance names.

## Synthesis for a designer agent
- **Type is a size-aware system.** Build with text styles and system fonts; let Dynamic Type and optical sizes do the work; override tracking and leading only for a clear reason.
- **Custom fonts must scale too.** Use `relativeTo`, `UIFontMetrics` or `ScaledMetric` so the design keeps its proportions when text size changes.
- **Symbols are typography.** Specify them by point size, text style and alignment, not by frame; let them take their natural size; use centre alignment by default and baseline alignment for multi-line labels.
- **Use names, not art, for standard glyphs.** Pick SF Symbols by name and customise via templates only when there is no match.
- **Colour is semantic.** Choose system and semantic colours for text, backgrounds and separators; for custom tints, check contrast in both modes against 4.5 to 1.
- **Hierarchy comes from contrast, not decoration.** Two typefaces is the default ceiling. Create contrast through width, weight or size, and keep text legible in narrow or wide variants.
- **Respect the glass.** For icons, produce flat, layered, opaque source art, remove baked shadows and bevels, and let the material add depth.
- **Avoid pure white and black** for icon backgrounds and for custom surfaces that must match system ones; use the system gradients or semantic colours.
- **Use modals only for mode changes.** Give sheets dismiss gestures and visible buttons; use full-screen only for focused editing.
- **Give every object a context menu,** and keep the same actions reachable from the main interface.
- **Animate to explain.** Use SF Symbols Draw and variable draw for progress and state changes, not decoration.
- **Don't rasterize or cache symbols.** Let the system render them at their natural size.
- **Account for invisible margins.** Symbols have margins that differ from symbol to symbol. Align by centre or baseline, not by frame edges, so symbols and text sit on the same visual line.

Tensions between talks:
- Expressive width and weight (2022) versus legibility for long text (2022 itself warns about Compressed).
- Brand custom fonts (2017, 2020) versus Dynamic Type and tracking rules, which the 2020 talk resolves with scaling APIs.
- Dark Mode contrast rules (2019) versus translucent Liquid Glass (2025), which the newer talks handle through layering and flat source art.

## Facts that need care
- Text/Display break: SF Text below 20 points and SF Display from 20 points was the old split; SF Pro moves between 17 and 28 points (2020).
- Leading: tight is minus two points, loose plus two points on iOS and macOS; watchOS uses one point.
- Symbol count: "over 1,000" (2019 SF Symbols talk) versus "over 1500" (2019 iOS Design talk). Use neither as a fixed number.
- Symbol point size is a font point size, not a screen width or height; a 17-point symbol renders large if you constrain its frame.
- `UIImage(systemName:` looks up system symbols only; `UIImage(named:` returns symbol images from the asset catalog before non-symbol images with the same name.
- `baselineOffsetFromBottom` is positive upward; zero means the baseline is the image's bottom edge.
- Button presets: system buttons `body large`; regular buttons medium scale; bar buttons large in non-compact and medium in compact size classes.
- Contrast: 4.5 to 1 or higher for dynamic tint variants (2019 talk).
- Canvas sizes: 1024 pixels for iPhone, iPad and Mac; 1088 pixels for Watch (2025 talks).
- Icon Composer appearance names: 220 talk speaks of light and dark tints; the Icon Composer talk lists six named appearances and later renamed them to default, dark and mono.
- Icon Composer groups: one by default, up to four.
- SF Symbols weights: nine, from Ultralight to Black; annotate the regular weight and three weights total for Draw.
- SF widths: Condensed, Compressed, Expanded, plus Regular. Use these names; the 2022 talk's "narrow" is a description of Condensed, not a separate width.
