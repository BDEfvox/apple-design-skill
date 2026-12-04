# Liquid Glass

> **Sources:** HIG `materials`, `color`, `buttons`, `toolbars`, `tab-bars`, `sidebars`, `search-fields`, `scroll-views`, `sheets`, `app-icons`, `branding`, `designing-for-ios`, `designing-for-ipados`, `designing-for-macos` (snapshot 19 Nov 2026) ·
> Talks: Meet Liquid Glass (2025), Get to know the new design system (2025), Build a SwiftUI app with the new design (2025), Build a UIKit app with the new design (2025), Elevate the design of your iPad app (2025), Design with SwiftUI (Meet with Apple #270), Communicate your brand identity on iOS (2026), What's new in SwiftUI (2026), Modernize your UIKit app (2026), Modernize your AppKit app (2026) ·
> **Live check:** `python3 scripts/hig.py get materials` (also `color`, `toolbars`, `tab-bars`, `scroll-views`)

Use this file to decide where glass goes, which variant, how bars, sidebars and sheets should look over it, and how colour and brand sit on top. Which navigation pattern to pick lives in `navigation-structure.md`; colour values in `color.md`; web "glass" in `web.md`.

## Contents
- The two-layer model
- Where glass belongs and never belongs
- Variants: regular vs clear
- Standard materials (content layer)
- Scroll edge effects
- Shape: continuous corners, capsule, concentric, fallback radius
- Bars: tab bar, toolbar, search, sidebar, sheets
- Liquid Glass colour
- System settings and accessibility
- Brand identity within the system
- App icons
- What changed in 2026 (iOS 27)
- Adoption checklist for an existing app
- API names by framework
- Mistakes

## The two-layer model

| Layer | Holds | Material |
|---|---|---|
| **Functional layer** (floats above) | Tab bars, toolbars, sidebars, floating buttons, menus, popovers, sheet chrome, the thumb of a slider or toggle while touched | Liquid Glass |
| **Content layer** (underneath) | Lists, tables, cards, media, app backgrounds, brand colour and imagery | Standard materials, plain colours, your content |

- **Treat Liquid Glass as a distinct functional layer for controls and navigation, floating above content.** Content scrolls and peeks through it; legibility of the controls is the system's job. `[materials]`
- **Think of the app as two layers: a UI layer (navigation and actions) and a content layer.** Brand identity belongs in the content layer. `[talk: Communicate your brand identity on iOS, 2026]`
- **Let content run under bars and sidebars instead of boxing it in.** Letterboxed content between solid bars is the pre-iOS 26 look. `[talk: Get to know the new design system, 2025]` `[talk: Communicate your brand identity on iOS, 2026]`
- **In steady states (for example on first launch) avoid intersections between content and glass.** Reposition or scale the content so nothing sits under a glass element at rest. `[talk: Meet Liquid Glass, 2025]`
- **Controls sit on a system material or a scroll edge effect, not directly on content.** Without that separation contrast suffers (the Safari example). `[talk: Get to know the new design system, 2025]`

## Where glass belongs and never belongs

**Belongs**
- System bars, sidebars, menus, popovers, alerts and sheets: use the standard components and they pick it up. `[materials]`
- A small number of custom floating controls (Maps' floating map buttons are the model). `[talk: Build a SwiftUI app with the new design, 2025]`
- Transient interactive moments in content controls: sliders and toggles take on glass while a person is touching them. `[materials]`

**Never**
- **Don't use Liquid Glass in the content layer.** Cards, list rows, table views, page backgrounds: use standard materials or plain colour. A glass table view competes with the controls and muddies hierarchy. `[materials]` `[talk: Meet Liquid Glass, 2025]`
- **Avoid glass on glass.** Don't stack glass elements. For things on top of glass use fills, transparency and vibrancy so they read as a thin overlay that is part of the material. `[talk: Meet Liquid Glass, 2025]`
- **Use glass effects on custom controls sparingly.** Limit them to the most important functional elements; overuse distracts from the content. `[materials]`
- **Apply the material to the control itself, not its inner views.** `[talk: Get to know the new design system, 2025]`
- **Don't mix regular and clear variants.** `[talk: Meet Liquid Glass, 2025]`
- **Don't swap glass for a plain blur.** Liquid Glass is a different effect from a blur effect; use the glass API, not `UIBlurEffect`. `[talk: Build a UIKit app with the new design, 2025]`
- **Remove glass before another layer covers it.** Maps removes its floating glass buttons when the sheet expands, keeping one floating glass plane. `[talk: Build a UIKit app with the new design, 2025]`

**Decision**

| Element | Use |
|---|---|
| Navigation or action control floating over content | Standard component (glass automatically) |
| Custom floating control that is a top-level action | Custom glass, regular variant |
| Photo/video overlay control on rich, bright media | Clear variant plus dimming, only if the three conditions hold |
| Card, row, panel, background | Standard material or plain surface, no glass |
| A control inside a glass bar | No second glass layer; use fill/vibrancy |
| Web page | See `web.md` |

## Variants: regular vs clear

| | Regular | Clear |
|---|---|---|
| Behaviour | Blurs and adjusts luminosity of what is behind; full adaptive behaviour (shadow, tint, light/dark flip) | Highly translucent; **no adaptive behaviours**; permanently more transparent |
| Use | Default. Any size, over any content, anything on top. Use when background may hurt legibility or when there is much text: alerts, sidebars, popovers | Only over visually rich media backgrounds (photos, video) |
| Dimming | Not needed | Needed for legibility (see below) |

`[materials]` `[talk: Meet Liquid Glass, 2025]`

- **Default to regular.** Most system components use it. `[materials]`
- **Use clear only when all three hold:** (1) the element sits over media-rich content, (2) the content layer won't be harmed by a dimming layer, (3) the content on top of the glass is bold and bright. `[talk: Meet Liquid Glass, 2025]`
- **Add a dark dimming layer of 35% opacity behind clear glass when the content underneath is bright.** You don't need it if the underlying content is sufficiently dark, or when you use AVKit's standard media playback controls, which bring their own dimming. HIG says "consider" for the 35% layer. `[materials]`
- **For small clear elements, use localized dimming** so the surrounding content keeps its vibrancy. `[talk: Meet Liquid Glass, 2025]`
- **Check how legibility changes with size.** Small elements (nav bars, tab bars) flip between light and dark based on what's behind. Larger elements (menus, sidebars) adapt but don't flip, because the transition would distract; they look more opaque. Symbols and text on regular glass flip with it. `[talk: Meet Liquid Glass, 2025]` `[color]`
- **Glass gets thicker as it grows.** When glass morphs to a larger size (a menu from a toolbar button) it gains deeper shadows and stronger lensing; don't fake this with your own shadows. `[talk: Meet Liquid Glass, 2025]`

**Build:** SwiftUI `glassEffect(_:in:)` with `Glass.regular` / `Glass.clear`; UIKit `UIGlassEffect`. See [API names](#api-names-by-framework).

## Standard materials (content layer)

Use these, not glass, to separate things inside the content layer: blur, vibrancy and blending modes. `[materials]`

- **Choose materials by semantic meaning and recommended use, not by the colour they appear to give.** System settings can change appearance and behaviour. `[materials]`
- **Put vibrant colours on top of materials.** System vibrant colours stay legible; a plain `systemGray3` symbol on a material is hard to see. `[materials]`
- **Thickness trade-off:** thicker (more opaque) materials give better contrast for fine text; thinner (more translucent) keep context visible. `[materials]`
- **iOS/iPadOS:** four materials, ultra-thin, thin, regular (default), thick. Vibrant label levels: label (default), secondaryLabel, tertiaryLabel, quaternaryLabel; avoid quaternary on thin and ultra-thin because contrast is too low. Fills: fill (default), secondaryFill, tertiaryFill. One separator level. `[materials]`
- **macOS:** `NSVisualEffectView` materials with designated purposes; two blending modes, behind window and within window. `[materials]`
- **tvOS:** Liquid Glass appears in navigation and in system experiences (Top Shelf, Control Center); some elements (image views, buttons) become glass when focused. Standard materials: ultraThin = full-screen views needing a light scheme; thin = overlays needing a light scheme; regular = overlays; thick = overlays needing a dark scheme. `[materials]`
- **visionOS:** windows use the system `glass` material (not Liquid Glass); prefer translucency to opaque colour. See `platforms/visionos.md`. `[materials]`
- **watchOS:** keep the default material behind full-screen modals; don't strip it. `[materials]`

## Scroll edge effects

A blur-and-fade at the edge of a scroll view that keeps floating bars and controls distinct from scrolling content. It replaces hard divider lines. `[talk: Get to know the new design system, 2025]` `[scroll-views]`

| Style | Look | Use |
|---|---|---|
| **Automatic** | System-chosen | Preferred. More opaque separation for top toolbars with many controls, text outside glass controls, and pinned table headers `[scroll-views]` |
| **Soft** | Variable blur, gradual fade | Subtle; suits interactive glass buttons and inputs. Test legibility thoroughly if you force it `[scroll-views]` |
| **Hard** | More opaque blur with a defined edge | Dense UIs, interactive text, controls with no background, pinned accessory views or column headers; mostly seen on macOS `[talk: Meet Liquid Glass, 2025]` |

- **Only use a scroll edge effect when a scroll view is behind floating interface elements.** It is not decoration, doesn't darken like an overlay. `[scroll-views]`
- **Apply one scroll edge effect per view.** Don't mix or stack soft and hard. In split views each pane may have its own; keep their heights consistent so they align. `[scroll-views]` `[talk: Get to know the new design system, 2025]`
- **Prefer `automatic`.** The 2025 design talk called soft "the default" on iOS and iPadOS and hard "mostly" macOS; the June 2026 HIG and UIKit talk supersede that. If you use custom bars, add the effect manually where the top layer needs extra clarity. `[scroll-views]`
- **Remove your own gradients, scrims and bar backgrounds behind bar items.** They interfere with the system effect. `[talk: Build a SwiftUI app with the new design, 2025]`
- **2026 change:** UIKit's `.automatic` no longer switches between soft and hard; it has its own visuals. Re-check any override, especially `.soft`, which no longer matches the default. In macOS 27, automatic resolves to a hard edge when free-floating text (such as the window title) is present. `[talk: Modernize your UIKit app, 2026]` `[talk: Modernize your AppKit app, 2026]`
- **Custom floating controls over a scroll view get the effect too:** UIKit `UIScrollEdgeElementContainerInteraction` on a container of your own buttons. `[talk: Build a UIKit app with the new design, 2025]`
- **Content may pass under toolbars and sidebars** (draw below the toolbar, extend beneath the sidebar), which is the point of the effect. `[talk: Elevate the design of your iPad app, 2025]`

**Build:** SwiftUI `scrollEdgeEffectStyle`; UIKit `UIScrollEdgeEffect.Style` (`.hard`); AppKit `NSScrollEdgeEffectStyle`.

## Shape: continuous corners, capsule, concentric, fallback radius

Full treatment, with radii, screen anatomies and web code: **`shape.md`**. Corners follow the hardware bezel. Shapes nest by aligning radii and margins around a shared centre. `[talk: Get to know the new design system, 2025]`

- **Every rounded rectangle uses the continuous ("squircle") corner, not a quarter circle.** App icon masks "precisely match the curvature of other rounded interface elements throughout the system and the bezel" `[app-icons]`; SwiftUI shapes default to `.continuous` `[apple-docs]`; UIKit layers need `cornerCurve = .continuous`; on the web use `corner-shape: superellipse(1.38)` at 1.24 × r (see `shape.md` §7). 

| Shape | Radius | Use |
|---|---|---|
| **Fixed** | Constant | Elements that don't nest |
| **Capsule** | Half the container's height | Touch-friendly standalone controls, bars, buttons, sliders, switches |
| **Concentric** | Parent's radius minus padding | Anything nested in a rounded container (artwork in a card, a button in a sheet or bar) |

`[talk: Get to know the new design system, 2025]`

- **Use a capsule with extra margin near the screen edge on phone layouts.** `[talk: Get to know the new design system, 2025]`
- **On iPad and Mac use a concentric shape aligned to the window edge.** `[talk: Get to know the new design system, 2025]`
- **For components that sit both inside a container and on their own, use a concentric shape with a fallback radius.** The concentric value applies when nested; the fallback applies when standing alone. `[talk: Get to know the new design system, 2025]`
- **If a corner feels pinched or flared, the inner shape probably needs to be concentric.** Let the system compute inner radii. `[talk: Get to know the new design system, 2025]`
- **Custom components in a bar need corner radii concentric with the bar's corners.** Standard buttons, text fields, headers and footers already are. `[toolbars]`
- **Keep your own design language in the same "key" as the system:** use these three shape types so custom components harmonise. `[talk: Get to know the new design system, 2025]`

**macOS control shapes.** Bordered buttons are capsule by default in the new design; Mini, Small and Medium keep rounded rectangles for density (inspectors, compact panels); Large uses a capsule; X-Large is new and meant for emphasis in spacious areas. `[talk: Get to know the new design system, 2025]` `[talk: Build a SwiftUI app with the new design, 2025]`

**Build:** SwiftUI `ConcentricRectangle(corners: .concentric(minimum: .fixed(12)), isUniform: true)`, `containerShape(_:)`, `RoundedRectangle`/`.rect(cornerRadius:)` (continuous by default) `[apple-docs]`; UIKit `cornerConfiguration` (default for glass is a capsule; `.corners(radius: .containerConcentric(minimum:))` nests; the talk's "containerRelative" is SwiftUI-only), `layer.cornerCurve = .continuous`; AppKit override `cornerConfiguration` returning `NSViewCornerConfiguration?`, with `.containerConcentric` on `NSViewCornerRadius` plus a minimum value so every corner stays rounded, or `uniformCorners` for equal radii.

## Bars: tab bar, toolbar, search, sidebar, sheets

Which one to choose: `navigation-structure.md`. This section is the visual and behavioural side.

### Universal bar rules
- **Remove custom bar backgrounds, borders and tinted fills.** Hierarchy now comes from layout and grouping, not decoration. `[talk: Get to know the new design system, 2025]` `[toolbars]`
- **UIKit: don't set `UIBarAppearance` or `backgroundColor` on navigation bars and toolbars.** They interfere with the glass. Bars are transparent by default. `[talk: Build a UIKit app with the new design, 2025]`
- **Keep the tab bar and toolbar native.** Customising them loses built-in animation and accessibility. Express personality in content. `[talk: Design with SwiftUI, Meet with Apple #270]`
- **Reduce toolbar backgrounds and tinted controls.** Let the content layer inform the bar's colour; use a scroll edge effect where needed to separate bar from content. `[toolbars]`
- **Icons are monochrome in more places, including toolbars.** Tint a symbol only to convey meaning (a call to action, a next step). `[talk: Build a SwiftUI app with the new design, 2025]`
- **Prefer symbols over text in bars, but use a text label when no symbol is unambiguous** (edit, select). Pencil can mean annotate; a checkmark can read as confirm. `[toolbars]` `[talk: Get to know the new design system, 2025]`
- **Avoid a label colour similar to the content-layer background** behind it. Over bright, colourful content keep the default monochrome look. `[toolbars]` `[tab-bars]` `[buttons]`

### Tab bars
- **iPhone: the tab bar floats above content on a glass background that lets content peek through.** `[tab-bars]`
- **Minimize on scroll.** For tab bars with an attached accessory (Music's MiniPlayer) you can minimize the bar and move the accessory inline when people scroll down; tapping a tab or scrolling to the top exits it. In the minimized layout the bar collapses into the current tab at the leading bottom corner, the accessory sits at bottom centre and the search tab at the trailing corner. `[tab-bars]`
- **Accessory content is persistent, not contextual.** Media playback fits; a checkout button belongs with its content. When the accessory is inline there's less room, so drop secondary controls (Music hides some). `[talk: Get to know the new design system, 2025]` `[talk: Build a UIKit app with the new design, 2025]`
- **Search can be a dedicated tab at the trailing end.** Two styles: standard tab (landing page with suggestions, good for rich content) or button appearance (keyboard opens straight away, then returns to the previous tab). Detail: `search-fields` HIG. `[tab-bars]` `[search-fields]`
- **Don't disable or hide tab buttons when content is unavailable**; explain empty sections instead. Avoid overflow (More) tabs. `[tab-bars]`
- **Keep the bar visible while navigating** (except under a modal). `[tab-bars]`
- **Badges:** red oval with white number or "!" , reserved for critical information. `[tab-bars]`
- **Selected-tab symbol and label use the tint colour**; that is expected use of accent. `[color]`
- **iPadOS:** tab bar near the top; can convert to a sidebar (`sidebarAdaptable`) or stay fixed (`tabBarOnly`). A toolbar and tab bar can share the top row. `[tab-bars]` `[toolbars]`
- **2026 (iOS 27):** any tab can be made prominent and stays visible when the bar collapses on scroll (SwiftUI prominent tab role, UIKit `prominentTabIdentifier`), shown at the bottom trailing edge. The talk's example is a shopping-cart tab; reserve it for one distinct destination. `[talk: What's new in SwiftUI, 2026]` `[talk: Modernize your UIKit app, 2026]`

### Toolbars and navigation bars
- **Items are grouped automatically; each group shares one glass background.** Image buttons share; text buttons, system Done/Close and prominent buttons get their own background. `[talk: Build a UIKit app with the new design, 2025]`
- **Group by function and frequency; aim for at most three groups in general.** Navigation and critical actions (Done, Close, Save) sit in their own distinct sections. `[toolbars]`
- **Never put a text button next to a symbol button in one group**; it can read as one combined action. Separate with fixed space. `[toolbars]` `[talk: Get to know the new design system, 2025]`
- **One prominent action, on the trailing side.** Use the prominent style for Done or Submit; it separates and tints the action. In the iOS toolbar it often shows as a blue checkmark; on macOS a prominent text button. `[toolbars]` `[talk: Get to know the new design system, 2025]`
- **More menu for secondary actions;** don't add an overflow menu by hand (the system adds one on iPadOS and macOS when items don't fit). Avoid layouts that overflow by default. `[toolbars]`
- **Use the standard Back and Close buttons** (circular, symbol only), not a capsule with "Back" text. `[toolbars]`
- **Bar buttons use the label colour by default.** To colour only the symbol set a tint; to tint the background use the prominent style. `[talk: Build a UIKit app with the new design, 2025]`
- **Large titles** now sit at the top of the scroll content and scroll under the bar; the iOS large title shrinks on scroll. A subtitle rendered under the title is available in iOS 26. `[talk: Build a UIKit app with the new design, 2025]` `[toolbars]`
- **Hiding the toolbar for focus is fine if people can reliably restore it.** `[toolbars]`
- **macOS:** toolbar items have no bezel; every toolbar item must also be a menu bar command. `[toolbars]`
- **2026:** set item priorities so important actions stay visible when space runs out; put infrequent ones in an explicit overflow container; pin an item to the trailing edge; the navigation bar can minimize on scroll. See [What changed in 2026](#what-changed-in-2026-ios-27).

### Search presentation
Placement rules are in `search-fields`; the glass-side facts:
- **iPhone: search lives in the toolbar at the bottom when there's room** (field or button, depending on space). Place it at the top when covering bottom content would hurt a primary function (Wallet's pass stack). `[search-fields]`
- **iPad and Mac: search field at the trailing side of the toolbar,** on its own glass surface; or at the top of the sidebar; or as a sidebar/tab-bar item for discovery. `[search-fields]` `[talk: Build a SwiftUI app with the new design, 2025]`
- **When a search tab is selected the search field takes the tab bar's place** (iPhone); on iPad and Mac it is centred above browse suggestions. `[talk: Build a SwiftUI app with the new design, 2025]`

### Sidebars and background extension
- **Sidebars float in the Liquid Glass layer (iOS, iPadOS, macOS), are inset, and content flows behind them.** Larger glass surfaces such as sidebars look more opaque to keep complex backgrounds legible. `[sidebars]` `[color]` `[talk: Get to know the new design system, 2025]`
- **Extend visually rich content beneath the sidebar** by letting it scroll horizontally behind it, or by applying a background extension effect, which mirrors and blurs adjacent content so a hero image appears to stretch under the sidebar. `[sidebars]`
- **Use the extension for hero images, tinted backgrounds or other surfaces meant to feel expansive.** Layer text and controls above it as siblings, never inside the extended view, or they distort. Don't extend ordinary scrolling sections (an episode list already scrolls under). `[talk: Get to know the new design system, 2025]` `[talk: Build a UIKit app with the new design, 2025]`
- **Scroll views extend beneath the sidebar by default** so carousels glide through. `[talk: Get to know the new design system, 2025]`
- **Sidebar icon colours need a clear purpose.** Default is the accent colour; on macOS respect the system accent colour; use fixed colours sparingly (Mail's yellow VIP star). `[sidebars]`
- **2026:** in macOS 27 sidebars extend to the window edges, selection uses semi-bold text, and bordered toolbar items over the sidebar adopt glass. Also pointer hover on glass controls shows a glass highlight that bends the elements beneath (iPadOS 26). `[talk: Modernize your AppKit app, 2026]` `[talk: Elevate the design of your iPad app, 2025]`

### Sheets and presentations
- **Partial-height sheets are inset with a glass background and nest into the display's curved edges; at full height the glass becomes opaque and anchors to the screen edge.** `[talk: Build a SwiftUI app with the new design, 2025]` `[talk: Get to know the new design system, 2025]`
- **Remove custom sheet backgrounds** (SwiftUI `presentationBackground`; custom UIKit backgrounds) so the new material shows. `[talk: Build a SwiftUI app with the new design, 2025]` `[talk: Build a UIKit app with the new design, 2025]`
- **Pair glass with a dimming layer when a task interrupts the main flow** (modal). When it runs in parallel, glass alone separates it. Dragging a sheet up makes glass recede: more opaque, slightly larger, signalling deeper engagement. `[talk: Get to know the new design system, 2025]`
- **Cancel on the leading edge, Done on the trailing edge for single-view sheets** (iOS, iPadOS); don't show Cancel, Done and Back together. `[sheets]`
- **Grabber on resizable sheets; medium detent for progressive disclosure.** `[sheets]`
- **Menus, popovers, alerts and action sheets spring from the glass control that opened them.** Always set a source item/view on action sheets so they anchor to it; one without a source is centred with a Cancel button. `[talk: Build a UIKit app with the new design, 2025]` `[talk: Get to know the new design system, 2025]`
- **Zoom transition from a toolbar button into a sheet** gives continuity: make the toolbar item the source and the sheet content the destination. `[talk: Build a SwiftUI app with the new design, 2025]`

### Standard controls
- Switch and segmented-control thumbs, slider thumbs: glass appearance during interaction. Sliders in iOS 26 get tick marks (via a step) and a neutral value to anchor the fill; thumbless style for non-interactive progress-like sliders. `[talk: Build a SwiftUI app with the new design, 2025]` `[talk: Build a UIKit app with the new design, 2025]`
- **Check layouts after recompiling:** control sizes changed slightly (UISwitch, many macOS controls are taller). `[talk: Build a UIKit app with the new design, 2025]` `[talk: Build a SwiftUI app with the new design, 2025]`
- **Menus:** icons on the leading edge, now also on macOS. In iOS 27 they are not always shown (see 2026). `[talk: Build a SwiftUI app with the new design, 2025]`

## Liquid Glass colour

- **Glass has no inherent colour;** it takes on the colours of the content directly behind it. Colour can be applied like stained glass, mainly for a primary action. `[color]`
- **Default: monochrome.** On small elements (toolbars, tab bars) symbols and text become darker over light content and lighter over dark. `[color]`
- **Apply colour sparingly,** for what truly benefits from emphasis: status indicators or primary actions. `[color]`
- **Emphasise a primary action by colouring the background, not the symbol or text.** The system does this with the accent colour in the prominent button style (the Done button). `[color]`
- **Don't colour the background of several controls in one bar.** Only the Done button gets blue, not every button. `[color]`
- **Tint with the glass tint, not a solid fill.** A solid opaque fill breaks the material; tinting maps a range of tones to the brightness behind the element, stays transparent and stays legible. Use it for primary elements and actions only. `[talk: Meet Liquid Glass, 2025]`
- **Don't tint everything; put colour in the content layer instead.** "When every element is tinted, nothing stands out." `[talk: Meet Liquid Glass, 2025]`
- **Avoid label colours close to the content behind them;** prefer the default monochrome over bright, colourful content. `[buttons]` `[toolbars]` `[tab-bars]`
- **Provide light, dark and increased-contrast variants for every custom colour, even if the app ships in one appearance,** so glass can adapt. In increased contrast the yellow Done button turns darker and its label turns black. `[color]`
- **Brand colour goes into the content layer** where it scrolls beneath glass controls and is picked up dynamically (see Brand). `[branding]`

Tint usage cheat sheet:

| Do | Don't |
|---|---|
| One tinted primary action ("View Bag", Done) | Tint every toolbar button |
| Accent on the selected tab | Brand-coloured bar backgrounds |
| Tint to mean something (call to action, next step) | Tint for decoration |
| Status indicators, unread badges | Same colour for label and background |

## System settings and accessibility

- **Effects adapt automatically when you use the system material; check custom views.** Reduced Transparency makes glass frostier and obscures more content behind; Increased Contrast makes elements mostly black or white with a contrasting border; Reduced Motion lowers the intensity of some effects and disables elastic behaviour. `[talk: Meet Liquid Glass, 2025]`
- **People can choose a preferred Liquid Glass look in device settings,** and accessibility options reduce transparency or increase contrast; the regular and clear variants can look different in response. Never rely on a specific rendered look. `[materials]`
- **iOS 27 adds a Liquid Glass slider that adjusts tint** (as described in the SwiftUI talk); the talk gives no further detail, so don't assume a fixed tint look. `[talk: What's new in SwiftUI, 2026]`
- **Inactive windows recede** on Mac and iPad: icons and text dim. Custom elements can read `appearsActive` and reduce opacity. `[talk: Meet Liquid Glass, 2025]` `[talk: What's new in SwiftUI, 2026]`
- **Test every custom colour on glass in light, dark, increased contrast and reduced transparency.** More: `accessibility-inclusion.md`. `[color]` `[judgment]`

## Brand identity within the system

- **Brand lives in the content layer: imagery, video, colour, words, motion.** Navigation stays familiar. `[talk: Communicate your brand identity on iOS, 2026]` `[branding]`
- **Move colour out of the toolbar and tab bar into the scroll view.** Solid-coloured top bars and tab bars were common before iOS 26; now glass controls pick up the brand colour from content underneath. `[talk: Communicate your brand identity on iOS, 2026]` `[branding]`
- **Spend accent on meaning:** primary actions, unread badges, new-message creation, the selected tab. `[talk: Communicate your brand identity on iOS, 2026]` `[branding]`
- **Customise components only where it adds value;** standard ones (context menus, grids, grouped tables) for functional work. Keep size, placement and behaviour familiar when you do customise. Custom components need refinement. `[talk: Communicate your brand identity on iOS, 2026]` `[branding]`
- **Apps may look distinct and still belong:** Gentler Streak keeps native bars with playful content; Slack's custom toolbar keeps iOS sizes and tint; Moonlitt's custom calendar uses a glass backing, a primary dismiss action and concentric sheet corners. `[talk: Communicate your brand identity on iOS, 2026]`
- **Custom fonts must support Dynamic Type** and be tested; consider custom for headlines and system fonts for body. `[branding]` `[talk: Communicate your brand identity on iOS, 2026]`
- **Custom iconography is fine if recognisable, consistent and legible small;** SF Symbols otherwise. Keep share-type icons true to platform patterns. `[talk: Communicate your brand identity on iOS, 2026]`
- **Show the logo only where it helps, and let it fade on scroll** (NYT Cooking shows it on Home only). No logo in every screen; no launch-screen branding. `[branding]` `[talk: Communicate your brand identity on iOS, 2026]`
- **Support Dark Mode.** `[talk: Communicate your brand identity on iOS, 2026]`
- **Branding always defers to content.** `[branding]`

Tension and resolution: Meet with Apple #270 says keep bars native; the 2026 talk allows custom components. Keep structure and behaviour native; customise content, purposeful components and the accent. `[talk: Communicate your brand identity on iOS, 2026]` `[talk: Design with SwiftUI, Meet with Apple #270]`

## App icons

App icons for iOS, iPadOS, macOS and watchOS are layered (background plus foreground layers) and take on glass attributes (specular highlights, refraction, translucency) from the system; build them in Icon Composer with default, dark, clear and tinted appearances, and keep core features consistent across them. A flat bitmap is segmented by the system into two layers. Details and sizes: `icons-symbols-imagery.md`. `[app-icons]`

## What changed in 2026 (iOS 27)

All from the WWDC26 talks unless tagged otherwise. Recompiling picks up most of it. `whats-new.md` has the dated list.

- **Refreshed Liquid Glass look arrives with no code changes** on the 2027 releases (iOS 27, macOS 27 as named in the talks); a Liquid Glass slider lets people adjust tint. Exact rendering differs from iOS 26: check screenshots, don't hard-code values. `[talk: What's new in SwiftUI, 2026]`
- **Scroll edge effects have updated visuals; UIKit `.automatic` no longer switches between soft and hard.** Re-evaluate overrides, especially `.soft`. macOS automatic goes hard with free-floating title text. `[talk: Modernize your UIKit app, 2026]` `[talk: Modernize your AppKit app, 2026]`
- **Toolbar overflow is a design decision.** High visibility priority keeps key actions on screen; an overflow container holds the rest; a pinned trailing placement keeps Share always visible; the navigation bar can minimize on scroll. `[talk: What's new in SwiftUI, 2026]`
- **Navigation bar minimization in UIKit:** set `navigationItem.navigationBarMinimization` (a `UIBarMinimization`): its `minimizationBehavior` is `.automatic`, `.never`, `.onScrollDown` or `.onScrollUp`, and its `safeAreaAdjustment` can be turned off if you manage insets yourself. (The talk says `.always`; Apple's documentation has no such case.) `[talk: Modernize your UIKit app, 2026]` `[apple-docs]`
- **Prominent tab** stays visible when the tab bar collapses. `[talk: Modernize your UIKit app, 2026]`
- **iPhone apps may opt into a sidebar** (an app choice with no toggle in UI; the system decides based on space, e.g. regular width). `[talk: Modernize your UIKit app, 2026]`
- **Menu images may be hidden by default** in contexts like iPadOS and macOS menu bars. Menu bars have a minimal set of icons, reserved for key actions. Override per item when an icon carries meaning. `[talk: What's new in SwiftUI, 2026]` `[talk: Modernize your UIKit app, 2026]`
- **macOS 27:** glass can subtly bounce on click, for controls and buttons or containers of interactive controls only ("a little goes a long way"); sidebars extend to window edges with semi-bold selection; new concentricity API. `[talk: Modernize your AppKit app, 2026]`
- **Custom glass on macOS can be interactive** for pointer clicks. `[talk: What's new in SwiftUI, 2026]`
- **Inactive windows dim** icons and text on iPad too. `[talk: What's new in SwiftUI, 2026]`
- **Design principles page reintroduced (8 Jun 2026).** See `principles.md`. `[design-principles]`
- **Touch input on Mac (28 Oct 2026):** larger tap targets and controls that expand on touch, while control size and density stay as they are for keyboard and pointing devices. `[designing-for-macos]`
- **HIG updates June 2026:** tab bar terminology, search as a tab in iOS, sidebar icon colours and adaptable sidebar, scroll edge effects, app-icon guidance; branding colour guidance (9 Sep 2026). `[tab-bars]` `[search-fields]` `[sidebars]` `[scroll-views]` `[app-icons]` `[branding]`
- **Principles from 2025 not contradicted by 2026 talks:** glass for the functional layer, no glass on glass, sparing tint, clear only in the three conditions. `[judgment]`

## Adoption checklist for an existing app

1. Rebuild with the current SDK (Xcode 26 SDKs for the iOS 26 look) and review every screen. `[talk: Build a SwiftUI app with the new design, 2025]`
2. Delete custom bar backgrounds, `UIBarAppearance` overrides, tinted bar fills, border lines and dark gradients behind bar items. `[talk: Build a UIKit app with the new design, 2025]`
3. Remove `presentationBackground` and custom sheet backgrounds. `[talk: Build a SwiftUI app with the new design, 2025]`
4. Move brand colour from bars to the scroll content; keep only one tinted primary action per bar. `[talk: Communicate your brand identity on iOS, 2026]`
5. Fix toolbar grouping: related image buttons together, text buttons on their own, one prominent trailing action, at most three groups, secondary actions in More. `[toolbars]`
6. Replace custom glass or blur "cards" in the content layer with standard materials or plain surfaces. `[materials]`
7. Audit custom glass: only floating top-level controls; wrap neighbours in one container; no glass on glass; interactive only on controls. `[talk: Build a SwiftUI app with the new design, 2025]`
8. Add scroll edge effects only where floating UI overlaps scroll content; one per view; check any soft/hard overrides against iOS 27. `[scroll-views]`
9. Make nested shapes concentric (capsule on phone with margin, concentric on iPad/Mac, fallback radius for dual-use components). `[talk: Get to know the new design system, 2025]`
10. Let hero artwork extend behind sidebars (background extension); keep text outside the extended view. `[sidebars]`
11. Tab bar: consider minimize on scroll and a bottom accessory for persistent features; search as a tab if search is central. `[tab-bars]`
12. Check clear glass: three conditions, 35% dimming when bright. `[materials]`
13. Test with Reduced Transparency, Increased Contrast, Reduced Motion, Dark Mode and the user's Liquid Glass look. `[talk: Meet Liquid Glass, 2025]` `[materials]`
14. Re-check control sizes (switches, macOS controls), menu icons and toolbar overflow at narrow widths. `[talk: Build a UIKit app with the new design, 2025]` `[talk: What's new in SwiftUI, 2026]`
15. Rebuild the app icon in Icon Composer with dark, clear and tinted variants. `[app-icons]`

## API names by framework

Names come from the HIG pages and WWDC transcripts above and were checked against Apple's documentation index on 19 Nov 2026 (`python3 scripts/apple_api.py check <name>`). Names marked *spoken* were said in a talk but aren't in the index under that spelling.

| Job | SwiftUI | UIKit | AppKit |
|---|---|---|---|
| Custom glass | `glassEffect` (`glassEffect(_:in:)`, capsule default, shape parameter, tint); variants `glass/regular`, `glass/clear` (SwiftUI `Glass`) | `UIVisualEffectView` + `UIGlassEffect` (set `effect` in an animation block; `nil` to remove; `isInteractive`; `tintColor`) | Glass bounce effect on controls (macOS 27, name not given in the talk) |
| Group / merge glass | `GlassEffectContainer`; morph with `glassEffectID` + a namespace; `glassEffectTransition` (`.matchedGeometry`, `.materialize`, `.identity`) | `UIGlassContainerEffect` with `spacing` | n/a in inputs |
| Interactive glass | `Glass.interactive(_:)`, e.g. `.glassEffect(.regular.interactive())` | `isInteractive` | interactive (macOS, *spoken*) |
| Button styles | `.buttonStyle(.glass)`, `.buttonStyle(.glassProminent)` | `UIButton.Configuration` `.glass()`, `.prominentGlass()` | Large capsule, X-Large size (*spoken*) |
| Control size and shape | `controlSize` (incl. `.extraLarge`); `buttonBorderShape(_:)` | — | — |
| Concentric corners | `ConcentricRectangle`, `Edge.Corner.Style.concentric(minimum:)`, `containerShape(_:)` | `cornerConfiguration`, `UICornerRadius.containerConcentric(minimum:)` | `cornerConfiguration` → `NSViewCornerConfiguration?`, `NSViewCornerRadius` `.containerConcentric`, `uniformCorners` |
| Scroll edge | `scrollEdgeEffectStyle`; type `ScrollEdgeEffectStyle` (`automatic`) | `UIScrollEdgeEffect.Style` (`.hard`, `.automatic`); `UIScrollEdgeElementContainerInteraction` | `NSScrollEdgeEffectStyle` |
| Background extension | `backgroundExtensionEffect()` | `UIBackgroundExtensionView` (`contentView`, `automaticallyPlacesContentView`) | — |
| Tab bar | `TabView`, `sidebarAdaptable`, `tabBarOnly`, `tabBarMinimizeBehavior` (`onScrollDown`), `tabViewBottomAccessory`, `tabViewBottomAccessoryPlacement`, `TabViewCustomization`; `Tab(role: .search)`; `TabRole.prominent` (2026); `searchToolbarBehavior` | `UITabBarController`, `tabBarMinimizeBehavior` (`.onScrollDown`), `UITabAccessory` + `bottomAccessory`, `tabAccessoryEnvironment`, `UITab`, `UITabGroup`, `automaticallyActivatesSearch`; 2026: `sidebar.preferredPlacement`, `sidebar.isAvailable`, `prominentTabIdentifier` | — |
| Toolbar | `ToolbarSpacer`, `sharedBackgroundVisibility`, `badge`; 2026: `toolbarMinimizationBehavior(_:for:)`, `visibilityPriority`, `ToolbarOverflowMenu`, `topBarPinnedTrailing` | `rightBarButtonItems`, `fixedSpace`, `flexibleSpace`, `hidesSharedBackground`, style prominent; 2026: `navigationBarMinimization` (`UIBarMinimization`: `minimizationBehavior`, `safeAreaAdjustment`) | `NSToolbar` |
| Search | `searchable`, `searchToolbarBehavior` | `searchBarPlacementBarButtonItem`, `searchBarPlacementAllowsExternalIntegration`, `integratedCentered` | `NSSearchField` |
| Sidebar | `NavigationSplitView`, `sidebarAdaptable` | `UISplitViewController`, `UICollectionLayoutListConfiguration.Appearance.sidebar` | `NSSplitViewController` |
| Sheets | `presentationBackground` (remove), `matchedTransitionSource(id:in:)` + `navigationTransition(.zoom(sourceID:in:))` | `UISheetPresentationController`, `detents`, `prefersGrabberVisible`, zoom transition | `presentAsSheet(_:)` |
| Standard materials | `Material` (ultraThin, thin, regular, thick) | `UIVisualEffectView`, `UIVibrancyEffectStyle` | `NSVisualEffectView` (+ `BlendingMode`) |
| Sliders | `Slider(value:in:step:neutralValue:…)` (ticks via `step`) | `UISlider.TrackConfiguration` (`trackConfiguration`), `allowsTickValuesOnly` | — |
| Menus (2026) | `labelStyle` `titleAndIcon` | `preferredImageVisibility` | — |
| Inactive window | `appearsActive` | — | — |

## Mistakes

- Glass on cards, list rows or page backgrounds ("glassmorphism" everywhere). Glass is the control layer. `[materials]`
- A frosted blur panel with white border drawn by hand and called "Liquid Glass". Use the system glass; on the web see `web.md`. `[judgment]`
- Stacking glass on glass: a glass button inside a glass bar, glass chips on a glass sheet. `[talk: Meet Liquid Glass, 2025]`
- Mixing regular and clear in one screen; clear over plain or busy text with no dimming. `[talk: Meet Liquid Glass, 2025]`
- Opaque brand-colour toolbar or tab bar kept from pre-iOS 26. `[talk: Communicate your brand identity on iOS, 2026]`
- Tinting every control; colouring labels over colourful content. `[color]`
- Hand-drawn dividers under bars instead of a scroll edge effect; two stacked edge effects; edge effect with nothing floating above. `[scroll-views]`
- Fixed corner radii everywhere so nested shapes look pinched. `[talk: Get to know the new design system, 2025]`
- Quarter-circle corners (CSS `border-radius` alone, `layer.cornerRadius` without `cornerCurve`, SwiftUI `.cornerRadius()`), or `corner-shape: squircle` at the same radius (too square). See `shape.md`. `[app-icons]` `[judgment]`
- Glass drawn with a uniform white border. Real glass has a lit edge: bright top and bottom rim, dim sides, a dark outer hairline in dark mode. `[judgment] (measured)`
- Backdrop blur on content cards to get the "glass pill" look. Use an opaque lit surface (fill + lit edge), as `shape.md` §4 shows. `[materials]`
- Four-or-five tabs "because HIG says so": the current HIG gives no fixed tab count. `[tab-bars]`
- Screen-specific actions (checkout) in the tab bar accessory. `[talk: Get to know the new design system, 2025]`
- Grouping a text-labelled toolbar button with an icon button in one glass group. `[toolbars]`
- Relying on pre-2025 system colours (#007AFF); see `color.md`. `[judgment]`
