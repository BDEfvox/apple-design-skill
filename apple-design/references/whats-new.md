# What's new: HIG changes since June 2025

> **Sources:** every HIG page's change log (`python3 scripts/hig.py changes --since 2025-06-01`), snapshot 19 Nov 2026 ·
> Talks: Meet Liquid Glass (2025), Get to know the new design system (2025), Build a SwiftUI/UIKit app with the new
> design (2025), What's new in SwiftUI (2026), Modernize your UIKit app (2026), Modernize your AppKit app (2026),
> Communicate your brand identity on iOS (2026), Design for iPhone Duo (2026) ·
> **Live check:** `python3 scripts/hig.py changes --since <date>` (run it: Apple keeps updating pages)

Use this file to avoid designing for an outdated Apple. Training data and many public examples show the pre-2025
look; the current system differs in ways that matter.

## The two shifts in one paragraph each

**2025 — Liquid Glass (iOS, iPadOS, macOS, watchOS, tvOS 26).** One design language across platforms. Controls and
navigation became a floating functional layer of Liquid Glass above an edge-to-edge content layer; bars lost their
solid backgrounds; tab bars float and can minimize on scroll; search on iPhone moved into a Search tab or a toolbar (often at the bottom, within reach);
toolbars group items, and only the primary action is tinted; sidebars inset and let content extend beneath them;
scroll edge effects replaced bar backgrounds as the separator between content and controls; corners became
concentric with their containers and standalone controls became capsules; system colours were retuned (blue is now
`#0088FF`, not `#007AFF`); app icons became layered, with dark, clear and tinted appearances made in Icon Composer;
iPad apps gained resizable windows and a menu bar. `[materials; color; tab-bars; toolbars; search-fields;
scroll-views; app-icons; windows; talk: Meet Liquid Glass, 2025; talk: Get to know the new design system, 2025]`

**2026 — refinement and new form factors (iOS, iPadOS, macOS 27; WWDC26 in June; updates through Oct).** Apple
reintroduced eight design principles (`principles.md`); every iPhone app must be fully adaptive because iPhone apps
are resizable in iOS 27 (layout by available size, never by device idiom or orientation; scene lifecycle required);
toolbars must survive resizing (visibility priorities, an overflow menu, pinned trailing items) and navigation bars
can minimize on scroll; a tab can take a prominent role at the bottom trailing edge; menu icons are hidden by default
in some contexts (iPadOS/macOS menu bars), so menus must read well as text alone; iPhone Duo arrived (a folding
iPhone with an outer and an inner display — new page, Sept); touch input came to the Mac (Oct); new pages and
guidance for snippets, Siri AI, app schemas, Apple HomeView widgets and limited-width Live Activities.
`[design-principles; designing-for-iphone-duo; designing-for-macos; tab-bars; menus; snippets; siri; app-shortcuts;
widgets; live-activities; talk: What's new in SwiftUI, 2026; talk: Modernize your UIKit app, 2026]`

## Habits to drop

| Outdated habit (pre-2025 or pre-2026) | Current practice |
|---|---|
| Solid-colour or branded navigation/tab bar backgrounds | No bar backgrounds; colour lives in the content scrolling beneath the glass `[talk: Communicate your brand identity on iOS, 2026]` |
| `#007AFF`, `#FF3B30`, `#FF9500` system colours | 2025 values (`color.md`); better, semantic/system colour names |
| A hairline or opaque bar to separate content from controls | Scroll edge effect (soft on iOS/iPadOS, hard mainly on macOS) — one per view, only under floating UI `[scroll-views]` |
| Arbitrary corner radii on nested elements | Concentric radius (parent radius minus padding); capsules for standalone controls `[talk: Get to know the new design system, 2025]` |
| A search field always pinned under the title on iPhone | A Search tab, or search in a bottom or top toolbar (as a field or a button that expands) `[search-fields]` |
| Glass/blur used as decoration on cards | Liquid Glass only for controls and navigation; standard materials in content `[materials]` |
| Layout switched on iPhone vs iPad or portrait vs landscape | Layout by size class and available size; every app resizable `[layout; talk: Modernize your UIKit app, 2026]` |
| Menus that rely on icons to be understood | Text-first menu items; icons optional and sometimes hidden `[menus; talk: What's new in SwiftUI, 2026]` |
| Single flat app-icon PNG | Layered icon with default, dark, clear and tinted appearances (Icon Composer) `[app-icons]` |
| "Clarity, deference, depth" as Apple's principles | The eight 2026 principles `[design-principles]` |
| Assuming the Mac is pointer-only | Touch input on Mac: reveal hover-only controls by touch too `[pointing-devices; gestures; designing-for-macos]` |

## Dated change log (mechanically extracted, newest first)

| Date | Page | Change |
|---|---|---|
| 2026-10-28 | `pointing-devices` | Added guidance for revealing hidden controls with touch on Mac, and updated guidance and artwork for iPadOS and macOS. |
| 2026-10-28 | `gestures` | Added guidance for gestures and touch input in macOS. |
| 2026-10-28 | `designing-for-macos` | Added guidance for touch input. |
| 2026-10-28 | `app-icons` | Added guidance for app icon format options. |
| 2026-10-13 | `widgets` | Added guidance for Apple HomeView, and updated watchOS specifications. |
| 2026-10-13 | `live-activities` | Added guidance for limited width layouts, and updated supported platforms and specifications. |
| 2026-09-17 | `apple-in-app-purchase` | Rebranded as Apple In-App Purchase and refined guidance to reflect current best practices. |
| 2026-09-09 | `shareplay` | Reorganized best practices, expanded visionOS guidance, and added a section on custom templates. |
| 2026-09-09 | `layout` | Updated guidance to reflect current best practices. |
| 2026-09-09 | `designing-for-iphone-duo` | New page. Introduces the fundamental concepts of designing for iPhone Duo, including device poses, dynamic layouts across dual displays, and toolbars and tab bars on the vertical axis. |
| 2026-09-09 | `branding` | Refined guidance for using brand color. |
| 2026-06-08 | `wallet` | Updated to reflect guidance for iOS 27 and the Pass Designer app. |
| 2026-06-08 | `tab-bars` | Updated terminology and art. |
| 2026-06-08 | `snippets` | New page. |
| 2026-06-08 | `siri` | Revised for Siri AI. |
| 2026-06-08 | `sidebars` | Updated guidance for sidebar icon colors, and clarified guidance for the adaptable sidebar style. |
| 2026-06-08 | `searching` | Updated terminology and refined best practices. |
| 2026-06-08 | `search-fields` | Updated terminology and refined guidance for search as a tab in iOS. |
| 2026-06-08 | `scroll-views` | Updated guidance for scroll edge effects. |
| 2026-06-08 | `menus` | Updated guidance for menu item icons. |
| 2026-06-08 | `machine-learning` | Made minor updates for clarity. |
| 2026-06-08 | `generative-ai` | Added guidance for letting people refine results and providing feedback during content generation, and updated guidance for choosing a model type. |
| 2026-06-08 | `design-principles` | Reintroduced design principles. |
| 2026-06-08 | `apple-pay` | Refined guidance to reflect the latest Apple Pay appearance and capabilities. |
| 2026-06-08 | `app-shortcuts` | Added guidance for adopting app schemas. |
| 2026-06-08 | `app-icons` | Refined guidance for Liquid Glass. |
| 2026-03-24 | `sheets` | Updated guidance for button placement. |
| 2026-03-24 | `scroll-views` | Added guidance for Look to Scroll in visionOS. |
| 2025-12-16 | `writing` | Clarified guidance on language patterns, and added guidance for possessive pronouns. |
| 2025-12-16 | `widgets` | Updated guidance for all platforms, and added guidance for visionOS and CarPlay. |
| 2025-12-16 | `typography` | Added emphasized weights to the Dynamic Type style specifications for each platform. |
| 2025-12-16 | `toolbars` | Updated guidance for Liquid Glass. |
| 2025-12-16 | `tab-bars` | Updated guidance for Liquid Glass. |
| 2025-12-16 | `menus` | Added guidance for presenting menus with breakthrough effects in visionOS. |
| 2025-12-16 | `live-activities` | Updated guidance for all platforms, and added guidance for macOS and CarPlay. |
| 2025-12-16 | `images` | Added guidance for spatial photos and spatial scenes in visionOS. |
| 2025-12-16 | `color` | Updated guidance for Liquid Glass. |
| 2025-12-16 | `buttons` | Updated guidance for Liquid Glass. |
| 2025-12-16 | `apple-pay` | Clarified supported platforms, including web browsers and Apple Vision Pro. |
| 2025-09-09 | `motion` | Added guidance for Liquid Glass. |
| 2025-09-09 | `materials` | Updated guidance for Liquid Glass. |
| 2025-09-09 | `layout` | Added specifications for iPhone 17, iPhone Air, iPhone 17 Pro, iPhone 17 Pro Max, Apple Watch SE 3, Apple Watch Series 11, and Apple Watch Ultra 3. |
| 2025-07-28 | `tab-bars` | Added guidance for Liquid Glass. |
| 2025-07-28 | `sf-symbols` | Updated with guidance for Draw animations and gradient rendering in SF Symbols 7. |
| 2025-07-28 | `scroll-views` | Added guidance for scroll edge effects. |
| 2025-07-28 | `menus` | Added guidance for representing menu items with icons. |
| 2025-06-09 | `windows` | Added best practices, and updated with guidance for resizable windows in iPadOS. |
| 2025-06-09 | `virtual-keyboards` | Added guidance for displaying custom controls above the keyboard, and updated to reflect virtual keyboard availability in watchOS. |
| 2025-06-09 | `toolbars` | Added guidance for grouping bar items, updated guidance for using symbols, and incorporated navigation bar guidance. |
| 2025-06-09 | `the-menu-bar` | Added guidance for the menu bar in iPadOS. |
| 2025-06-09 | `split-views` | Added iOS and iPadOS platform considerations. |
| 2025-06-09 | `sidebars` | Added guidance for extending content beneath the sidebar. |
| 2025-06-09 | `searching` | Updated best practices with general guidance from Search fields, and reorganized guidance for systemwide search. |
| 2025-06-09 | `search-fields` | Updated guidance for search placement in iOS, consolidated iPadOS and macOS platform considerations, and added guidance for tokens. |
| 2025-06-09 | `multitasking` | Reorganized guidance in platform considerations, and added guidance for multitasking with multiple windows in iPadOS. |
| 2025-06-09 | `materials` | Added guidance for Liquid Glass. |
| 2025-06-09 | `loading` | Revised guidance for storing downloads to reflect downloading large assets in the background. |
| 2025-06-09 | `layout` | Added guidance for Liquid Glass. |
| 2025-06-09 | `keyboards` | Moved game-specific key bindings guidance to the Game controls page. |
| 2025-06-09 | `immersive-experiences` | Clarified guidance and noted the availability of portrait-oriented progressive immersion. |
| 2025-06-09 | `icons` | Added a table of SF Symbols that represent common actions. |
| 2025-06-09 | `icloud` | Added guidance for synchronizing game data through iCloud. |
| 2025-06-09 | `going-full-screen` | Updated guidance for hiding toolbars and navigation controls, and deferring Home Screen indicator gestures in full-screen iOS and iPadOS apps and games. |
| 2025-06-09 | `generative-ai` | New page. |
| 2025-06-09 | `game-controls` | Updated touch control best practices, updated game controller mapping for UI, and added guidance for spatial game controller support in visionOS. |
| 2025-06-09 | `game-center` | Added guidance for new challenges and multiplayer activities, and considerations for the Apple Games app and Game Overlay. Updated guidance and specifications for activity preview images. |
| 2025-06-09 | `designing-for-games` | Updated guidance for touch-based controls and Game Center. |
| 2025-06-09 | `color` | Updated system color values, and added guidance for Liquid Glass. |
| 2025-06-09 | `buttons` | Updated guidance for button styles and content. |
| 2025-06-09 | `app-icons` | Updated guidance to reflect layered icons, consistency across platforms, and best practices for Liquid Glass. |
| 2025-06-09 | `app-clips` | Updated guidance to include demo App Clips. |
| 2025-06-09 | `accessibility` | Added guidance and links for Assistive Access, Switch Control, and Accessibility Nutrition Labels. |
