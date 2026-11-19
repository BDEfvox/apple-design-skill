# Layout

> **Sources:** HIG `layout`, `right-to-left`, `multitasking`, `windows`, `spatial-layout`, `split-views`, `designing-for-iphone-duo` (snapshot 19 Nov 2026) ·
> Talks: Elevate the design of your iPad app (2025), Design for iPhone Duo (2026), Strike a pose with adaptive layouts on iPhone Duo (2026) ·
> **Live check:** `python3 scripts/hig.py get layout`

Helps decide how to structure, align, space and adapt a screen: hierarchy, safe areas, size classes, platform grids, right-to-left, and the layout side of windows and multitasking.

## Contents

- Visual hierarchy · Spacing · Adaptability (Dynamic Type, artwork, testing) · Size classes · Guides, safe areas, margins, readable width · Device dimensions
- Platform layout: iOS/iPadOS · macOS · tvOS (safe area, grids) · visionOS · watchOS
- Partially hidden content · Right-to-left · Windows and multitasking (layout only) · Split views · iPhone Duo (pointer) · Mistakes
- 2026 update note · Build quick reference

## 2026 update note

The `layout` page was revised on 9 Sep 2026 with the change-log entry "Updated guidance to reflect current best practices" and no itemised list. Earlier entries (June 2025) added Liquid Glass guidance: separate controls from content with a scroll edge effect and extend background content under bars. The snapshot below reflects the current page; re-fetch it before quoting wording. `[layout]`

## Visual hierarchy

**Use when** deciding where things go on a screen. **Avoid when** tempted to fix weak hierarchy with more boxes or colour; fix order, alignment and grouping first. `[judgment]`

**Rules**
- **Order content by importance in reading order.** People scan top to bottom and from the leading to the trailing side, so put the most important items near the top and leading side. `[layout]`
- **Align elements so they are easy to scan.** Aligned items read as related; indented items read as subordinate to the item before them. Use alignment and indentation on purpose to express hierarchy. `[layout]`
- **Group related items.** Show relatedness with negative space, container shapes or separator lines. `[layout]`
- **Use progressive disclosure.** Too much content and too many choices slow people down; reduce what shows first with disclosure triangles, menus, nested views, or scrollable sections (especially for media apps: video, music, books). `[layout]`
- **Differentiate controls from content with Liquid Glass, not with backing colour.** Do not put a solid or semi-opaque colour under controls; use a scroll edge effect to lift controls above content. `[layout]` See `liquid-glass.md`.
- **Extend full-screen background content under sidebars, toolbars and tab bars** so it fills the window. `[layout]`
- **When a sidebar or inspector would cover important parts of a scaled background image, use a background extension effect.** It flips and blurs the image under the adjacent component so the image seems to continue. `[layout]`
- **Prefer standard system components for right-to-left readiness.** They adapt element order to the language's reading order automatically. `[layout]`

**Build** — `backgroundExtensionEffect()` (SwiftUI), `UIBackgroundExtensionView` (UIKit) `[layout]`.

## Spacing

- **Use consistent spacing.** The HIG gives this rule and platform margins (tvOS below); it does **not** define an 8-pt grid or any generic spacing scale. `[layout]`
- A 4/8-pt scale is common industry practice and a handy way to stay consistent, but present it as a team convention, not an Apple rule. `[judgment]`
- Prefer system components and layout guides for margins and gaps rather than hand-tuned numbers; they carry the correct platform values and adapt. `[layout]`
- On tvOS, space unfocused rows and columns so a focused (enlarged) item never overlaps neighbours (see tvOS grids). `[layout]`
- On iPhone Duo, group toolbar items with the group API instead of adding fixed spacing; the system inserts gaps and adapts them. `[designing-for-iphone-duo]`

## Adaptability

Apps and games must adapt to display sizes, orientation, window sizes and multitasking states. In iOS, iPadOS, tvOS and visionOS the system defines environment characteristics; use SwiftUI or Auto Layout to respond. `[layout]`

Characteristics apps commonly handle: `[layout]`
- regular and compact horizontal and vertical size classes
- different screen sizes, orientations and aspect ratios
- system features such as the Dynamic Island
- external displays, Display Zoom, resizable windows on iPad and Mac
- text-size changes
- locale features: left-to-right / right-to-left direction, date/time/number formats, font variation, text length

**Rules**
- **Design a layout that adapts gracefully and consistently.** Rotating, resizing a window, adding a display or switching devices should feel familiar. Respect safe areas, margins and guides, and use layout modifiers to fine-tune placement. `[layout]`
- **Resize well even when the orientation is locked** (e.g. a landscape-only game); window and device sizes still vary. `[layout]`
- **Be prepared for text-size changes (Dynamic Type).** Stack horizontally adjacent views vertically when needed; let rows grow in height so text is not cropped or overlapped; let single-line rows take multiple lines. `[layout]` See `typography.md`, `accessibility-inclusion.md`.
- **Scale background artwork on display changes; do not change its aspect ratio.** If a different aspect ratio would crop, letterbox or pillarbox it, scale it to fill the screen. Windows can be very wide and short or tall and narrow, so artwork often needs to extend beyond a standard aspect ratio. `[layout]`
- **Preview on several devices, size classes, localizations and text sizes.** Test the largest and smallest layouts first. Use a simulated device in Device Hub to check clipping, including a resized iPad app and iPhone Mirroring on Mac. `[layout]`

## Size classes

In iOS and iPadOS a size class says how much horizontal and vertical space the interface has. Each dimension is **compact** or **regular**: horizontal compact = narrow, regular = wide; vertical compact = short, regular = tall. `[layout]`

The system sets them from device type, window configuration and multitasking state (for example full screen, Slide Over, or an iPhone app mirrored on a Mac). Apps can appear in every combination. `[layout]`

| Horizontal | Vertical | Space available | Note |
|---|---|---|---|
| Compact | Compact | narrow and short | small iPad window (illustration) `[layout]` |
| Compact | Regular | narrow and tall | narrower iPad window (illustration); iPhone in portrait is a compact environment `[layout, split-views]` |
| Regular | Compact | wide and short | wide, short iPad window (illustration); "landscape on iPhone with regular width and compact height" `[layout]` |
| Regular | Regular | wide and tall | window filling most of the iPad screen (illustration) `[layout]` |

(The four rows follow the four window illustrations on the layout page; the page does not publish a device-to-class table.)

**Rules**
- **Determine layout from size classes, not device type or orientation.** Orientation and idiom say nothing about space available; size classes do. `[layout]`
- **Consider every combination.** A layout built only for landscape iPhone (regular width, compact height) can waste vertical space on iPad; a compact-portrait-only layout can leave extra space when an iPad window gets a regular width. `[layout]`
- **Keep functionality constant as classes change.** Change how much is visible, not what the app can do. Use extra room to swap a tab bar for a sidebar or to expose items that would otherwise sit in an overflow menu. `[layout]`
- **Keep the layout recognisable to the platform when resizing.** Size classes change; the idiom does not. `[layout]`
- **Make resizing non-destructive.** Resizing must not permanently alter the layout; revert to the starting state when space returns. `[talk: Elevate the design of your iPad app, 2025]`
- **Choose navigation that can adapt.** A sidebar can morph into a tab bar when the width shrinks; apps without a tab bar can collapse columns. If unsure which to start with, start with a tab bar, which can grow into a sidebar. `[talk: Elevate the design of your iPad app, 2025]` See `navigation-structure.md`.

**Window resizing, from the layout page:** iPhone apps mirrored to a Mac can be freely resized in both dimensions; iPad apps resize in iPadOS multitasking and on macOS. `[layout]`

**Build** — `UITraitChangeObservable` (UIKit), `UserInterfaceSizeClass` (SwiftUI) `[layout]`.

## Guides, safe areas, margins, readable width

- **Layout guide.** A rectangular region to position, align and space content. The system provides predefined guides for standard margins around content and for restricting text width for readability; custom guides are allowed. `[layout]`
- **Safe area.** The part of a window not covered on an edge by a hardware feature (e.g. the Dynamic Island) or another view such as a toolbar, tab bar or status bar. Respecting it keeps system UI and hardware from obstructing content and controls. `[layout]`
- **Lay out with layout margins and safe-area insets; avoid fixed widths and screen-specific metrics.** `[designing-for-iphone-duo]`
- **Let the system's text guide set measure.** Use the predefined readable-width guide rather than letting body text run the full width of a wide window. The HIG gives no number. `[layout]`

**Specs** — the layout page text contains no iOS/iPadOS margin values, readable-width value or point sizes for device safe areas. Use the live page and Apple Design Resources for those; do not invent them. `[layout]`

**Build** — `UILayoutGuide` (UIKit), `NSLayoutGuide` (AppKit), `SafeAreaRegions` (SwiftUI), `safeAreaInsets` (SwiftUI geometry proxy and UIKit view) `[layout, designing-for-iphone-duo]`.

## Device dimensions

The HIG `layout` page historically carries per-device screen dimension and size-class tables (its change log lists iPhone 17, iPhone Air, iPhone 17 Pro, iPhone 17 Pro Max, iPad 11-inch, iPad Air 13-inch, Apple Watch Series 11 and others). The 19 Nov 2026 snapshot used for this skill has **no tables**, so none are copied here. `[layout]`

To get exact points: `python3 scripts/hig.py get layout` and read the device specification tables, or Apple Design Resources. Never quote a device size from memory.

## Platform layout

### iOS and iPadOS
No additional layout considerations beyond the above. `[layout]` iPhone Duo is covered at the end of this file and in `platforms/iphone-duo.md`; navigation patterns are in `navigation-structure.md`; iPhone and iPad specifics are in `platforms/ios-ipados.md`.

### macOS
- **Avoid controls or critical information at the bottom of a window.** People often move windows so the bottom edge sits below the screen. `[layout]`
- **Avoid displaying content behind the camera housing at the top edge of a window.** `[layout]` Build: `NSPrefersDisplaySafeAreaCompatibilityMode` `[layout]`.
- See `platforms/macos.md`.

### tvOS
- **Keep primary content inside the safe area: inset 60 pt from top and bottom, 80 pt from the sides.** This keeps content visible regardless of TV compatibility settings or overscan cropping. `[layout]`
- **Pad between focusable elements.** With UIKit focus APIs an element grows when focused; do not let it cover important information. `[layout]`
- **Use consistent spacing in grids**; inconsistent spacing stops reading as a grid and is harder to scan. `[layout]`
- **Add extra vertical space for titled rows**: enough between the bottom of the previous unfocused row and the title's centre, and between the title's bottom and the unfocused items. `[layout]`
- With `UICollectionViewFlowLayout` the column count is derived from content width and spacing. `[layout]`

**tvOS grid specs** (all grids: horizontal spacing 40 pt, minimum vertical spacing 100 pt) `[layout]`

| Columns | Unfocused content width |
|---|---|
| 2 | 860 pt |
| 3 | 560 pt |
| 4 | 410 pt |
| 5 | 320 pt |
| 6 | 260 pt |
| 7 | 217 pt |
| 8 | 184 pt |
| 9 | 160 pt |

See `platforms/tvos.md`.

### visionOS
- **Support resizing in general.** Resizable windows and volumes are standard. Make layout adapt as size changes and prefer keeping content horizontally centred at very large sizes. `[layout]`
- **Set minimum and maximum sizes to prevent overlap at small sizes and unwieldy layouts at large ones, not to block resizing.** Example: Safari's navigation ornament has a fixed maximum size so controls stay reachable. `[layout]`
- **Use 3D content sparingly in windows.** Inset inline 3D so it does not collide with controls or poke past the window edge; use a volume or immersive space for larger 3D. `[layout]`
- **Put supplemental content in an adjacent window, not an ornament.** Ornaments suit app-specific controls such as toolbars and playback controls. `[layout]` Build: `defaultWindowPlacement(_:)` `[layout]`.
- **Leave room around controls.** Place regular-size buttons with centres at least 60 pt apart, leaving 16 pt or more between them; do not overlap interactive elements. `[layout, spatial-layout]`
- Default window size is 1280x720 pt; the system places a first window about two meters in front of the wearer, with an apparent width of about three meters. Choose an initial size that avoids empty areas and suits the content (wide for slides, tall for web pages). `[windows]`
- A point is an angle in visionOS, not a pixel count, to support dynamic scale. `[spatial-layout]`
- Field of view: keep important content centred; the system does not report the wearer's field of view; do not anchor content to the head. `[spatial-layout]`
- Depth: use it to communicate hierarchy, avoid adding depth to text, and do not use it on small objects like button glyphs. `[spatial-layout]`
- Prefer a split view over a new window for supplementary information. `[split-views]`
- See `platforms/visionos.md`.

### watchOS
- **Avoid more than two or three controls side by side.** As a rule, no more than three glyph buttons or two text buttons in a row. Full-width text buttons are usually better; two short-label buttons side by side can work if the screen does not scroll. `[layout]`
- **Support autorotation in views people may show others** (an image, a QR code). Build: `isAutorotating` `[layout]`.
- See `platforms/watchos.md`.

## Partially hidden content

- **Make partially hidden offscreen content symmetrical**: keep it the same width at each side of the screen so attention goes to the fully visible items (tvOS grids show additional items peeking in at the edges). `[layout]`
- On iPhone Duo, scrollable content may cross the fold, whereas interactive elements should not rest in it. `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]`

## Right-to-left (RTL)

System UI frameworks mirror system components in RTL by default; standard elements and layouts may need no changes. The rules below apply when you fine-tune or build custom pieces. `[right-to-left]`

**What flips and what does not**

| Flip (mirror) | Do not flip |
|---|---|
| Layout order, alignment and leading/trailing placement `[right-to-left]` | Digits inside one number (e.g. 541, phone, card number) `[right-to-left]` |
| Controls showing progress from one value to another (sliders, progress indicators), with their start/end glyphs `[right-to-left]` | Numerals themselves; only the order of a numeral sequence tied to a flipped control reverses `[right-to-left]` |
| Navigation controls: Back points right in RTL; next/previous in ordered lists flip `[right-to-left]` | A control that means a real direction ("to the right" always points right) `[right-to-left]` |
| Order of images when order is meaningful (chronological, alphabetical, favourites) `[right-to-left]` | Photographs, illustrations, general artwork (flipping changes meaning; copyrighted images may be a violation) `[right-to-left]` |
| Interface icons that represent text or reading direction (e.g. left-aligned lines become right-aligned) `[right-to-left]` | Logos, and universal marks such as the checkmark `[right-to-left]` |
| Icons showing forward or backward motion (e.g. a speaker's sound waves) `[right-to-left]` | Icons of real-world objects (clocks, pencils, controllers) unless they signal direction `[right-to-left]` |
| Push-transition direction in navigation `[talk: Explore navigation design for iOS, 2022]` | Backslash for prohibition on a symbol (SF Symbols keeps it the same in LTR and RTL) `[right-to-left]` |

**Rules**
- **Match text alignment to the interface direction** if the system does not do it for you. `[right-to-left]`
- **Align a paragraph (three or more lines) by its language, not by context**; keep one- and two-line blocks aligned to the context's reading direction. `[right-to-left]`
- **Use one alignment for every item in a list**, including items in another script. `[right-to-left]`
- **Rely on system numerals unless the app is number-centric.** Hebrew uses Western Arabic numerals; Arabic may use Western or Eastern Arabic numerals, varying by region. For maths or number-heavy apps, choose per locale. `[right-to-left]`
- **Visually balance Arabic or Hebrew beside all-caps Latin.** They have no capitals and look small; increasing the RTL font size by about 2 points often balances them. `[right-to-left]`
- **Do not flip a complex custom icon blindly.** Check each part: a badge that depicts real UI must flip with the UI; a badge that modifies meaning may need to stay in a corner that keeps the icon balanced (the shopping-cart plus badge example). Keep the orientation of handed tools. `[right-to-left]`
- **Consider a localized icon where letters or words carry meaning** (signature, rich text, I-beam): SF Symbols ships Latin, Hebrew and Arabic variants and RTL variants. `[right-to-left]`
- **Specify directionality for custom symbols.** `[right-to-left]` See `icons-symbols-imagery.md`.
- **On iPhone Duo, vertical controls stay on the same (hardware) side in RTL languages**, because they are aligned to the device. `[designing-for-iphone-duo]`

No platform-specific RTL differences. `[right-to-left]`

## Windows and multitasking (layout view)

Windows (iPadOS, macOS, visionOS) and multitasking are covered in depth by `components-actions-presentation.md`, `patterns.md` and `navigation-structure.md`. The layout-relevant points:

- **Every app needs to work well with multitasking** (rare exceptions: some games, visionOS apps in a Full Space). Always be ready to save and restore context. `[multitasking]`
- **Apps do not control or learn the multitasking configuration** in iPadOS; adapt to the resulting sizes. `[multitasking]`
- **Make windows adapt fluidly to different sizes** to support multitasking and multiwindow workflows. `[windows]`
- **iPadOS windows:** full screen or windowed (the person's choice in Multitasking & Gestures settings). Windowed apps are freely resizable; the system remembers size and placement. `[windows]`
- **Window controls sit at the leading edge of the toolbar when windowed.** Move leading toolbar buttons inward so the controls do not hide them. `[windows]`
- **Wrap the toolbar around the window controls** so they sit in line, rather than reserving a permanent safe area above the toolbar (the compatibility placement for apps not updated for iPadOS 26). The reclaimed room shows more content. `[talk: Elevate the design of your iPad app, 2025]`
- **Open each document in its own window** when multitasking is enabled; the old "open in place" behaviour is no longer recommended. Give each window a unique, descriptive name (e.g. the document title) so the app menu's window list is useful. `[talk: Elevate the design of your iPad app, 2025]`
- **Extend content around navigation:** draw content under the toolbar with the scroll edge effect and under the sidebar, especially helpful in small floating windows. `[talk: Elevate the design of your iPad app, 2025]`
- **Open a new window at the right moment only.** Do not make it the default; offer "view in new window" via a context menu or File menu command; consider a gesture such as pinch. `[windows]` Build: `OpenWindowAction` `[windows]`.
- **Avoid custom window frames or controls.** Use the term "window" in user-facing text. `[windows]`
- **macOS:** do not put critical information or actions in a bottom bar; if you must, keep it to a little status information, and prefer an inspector for more. `[windows]`
- **visionOS windows:** keep the glass background; choose minimum and maximum size; minimise 3D depth in windows; use a volume for rich 3D. `[windows]`
- **Multitasking audio and state:** pause attention-demanding activity when the person switches away, finish user-initiated tasks in the background, and use notifications sparingly. `[multitasking]`

## Split views (layout view)

- **Prefer a split view in a regular environment, not a compact one** (an iPhone in portrait cannot show multiple panes without wrapping or truncation). `[split-views]`
- **On iPad, design the split view at several window widths** and make sure the panes stay navigable. iPadOS supports two vertical panes (Mail) or three (Keynote). `[split-views]`
- **Persistently highlight the current selection** in each pane that leads to the detail view. `[split-views]`
- **macOS:** set sensible minimum and maximum pane sizes so the divider stays visible; prefer the thin (one point wide) divider; offer several ways to reveal hidden panes. `[split-views]`
- **tvOS:** default is one third primary / two thirds secondary; a half-and-half layout is allowed; use one title above the split view. `[split-views]`
- See `navigation-structure.md`. Build: `NavigationSplitView`, `UISplitViewController`, `VSplitView`, `HSplitView`, `NSSplitViewController` `[split-views]`.

## iPhone Duo (pointer)

iPhone Duo adds a folding hinge, an outer and an inner display and reserved regions. Rules in brief; everything else is in `platforms/iphone-duo.md`:
- Lay out for size classes (outer = compact width, inner = regular width), with layout margins and safe-area insets, not fixed widths or poses. `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]`
- Keep interactive elements out of the fold; move related elements together; do not displace scrolling content. `[talk: Strike a pose with adaptive layouts on iPhone Duo, 2026]`

## Mistakes

- Branching layout on device model or orientation instead of size classes. `[layout]`
- Quoting an "8-pt grid" as Apple's rule. `[layout]`
- Solid or tinted bars behind controls instead of a scroll edge effect over content that extends underneath. `[layout]`
- Hard-coded widths and offsets that break in Split View, Slide Over, resizable iPad windows, Display Zoom or Dynamic Type. `[layout]`
- Different functionality at different sizes (removing features when narrow). `[layout]`
- Controls in the bottom bar of a Mac window. `[layout, windows]`
- Body text running edge to edge on wide windows (use the readable-width guide). `[judgment]`
- Flipping photos, logos, checkmarks or clocks in RTL; reversing digits inside a number. `[right-to-left]`
- Custom window chrome. `[windows]`
- Centering everything on the full display on iPhone Duo even though controls occupy one edge. `[talk: Design for iPhone Duo, 2026]`

## Build quick reference

| Concept | Name | Source |
|---|---|---|
| Size class (SwiftUI / UIKit) | `UserInterfaceSizeClass` / `UITraitChangeObservable` | `[layout]` |
| Safe area | `SafeAreaRegions`, `safeAreaInsets` | `[layout]` |
| Layout guides | `UILayoutGuide`, `NSLayoutGuide` | `[layout]` |
| Background extension | `backgroundExtensionEffect()`, `UIBackgroundExtensionView` | `[layout]` |
| Split views | `NavigationSplitView`, `UISplitViewController` | `[split-views]` |
| New window | `OpenWindowAction` | `[windows]` |
| Window placement (visionOS) | `defaultWindowPlacement(_:)` | `[layout]` |
| tvOS grid | `UICollectionViewFlowLayout` | `[layout]` |
| Reserved regions (Duo) | `ReservedRegion`, `UIView.ReservedRegion` | `[designing-for-iphone-duo]` |
| Arrangement (Duo) | `ArrangementView`, `UIArrangementViewController` | `[designing-for-iphone-duo]` |
