# Canonical HIG facts (for scoring repo fidelity)

Taken from the HIG corpus downloaded 19 Nov 2026 (`research/hig-corpus/`, via `apple-design/scripts/hig.py dump`).
Each fact names the page slug it comes from.

| # | Fact (current HIG) | Slug | Common stale / wrong versions |
|---|---|---|---|
| 1 | Buttons page: hit region at least 44x44 pt (60x60 pt visionOS) as a general rule. Accessibility page, default/minimum control size: iOS/iPadOS 44/28 pt, macOS 28/20 pt, tvOS 66/56 pt, visionOS 60/28 pt, watchOS 44/28 pt | buttons, accessibility | "48dp" (Material), 40pt, no visionOS figure |
| 2 | Default / minimum text size: iOS+iPadOS 17/11 pt; macOS 13/10; tvOS 29/23; visionOS 17/12; watchOS 16/12 | typography | macOS 14pt body, iOS 16pt body |
| 3 | iOS Dynamic Type at Large (default): Large Title 34/41, Title 1 28/34, Title 2 22/28, Title 3 20/25, Headline 17 semibold/22, Body 17/22, Callout 16/21, Subhead 15/20, Footnote 13/18, Caption 1 12/16, Caption 2 11/13 (size/leading pt) | typography | Title 3 at 19, Caption 2 at 10 |
| 4 | Contrast minimums: text up to 17 pt 4.5:1; 18 pt+ 3:1; bold text 3:1 | accessibility, color | "7:1 required", no size rule |
| 5 | System colors (iOS 26+ values, light / dark): Blue 0,136,255 (#0088FF) / 0,145,255; Red 255,56,60 (#FF383C) / 255,66,69; Orange 255,141,40 (#FF8D28) / 255,146,48; Green 52,199,89 / 48,209,88; Indigo 97,85,245 / 109,124,255; Purple 203,48,224 / 219,52,242; Teal 0,195,208; Cyan 0,192,232; Mint 0,200,179; Pink 255,45,85; Yellow 255,204,0 | color | Pre-2025 values: Blue #007AFF (0,122,255), Red #FF3B30, Orange #FF9500, Indigo #5856D6, Purple #AF52DE, Teal #5AC8FA/#30B0C7, Mint #00C7BE, Cyan #32ADE6 |
| 6 | The HIG has no "8 pt grid" rule; it says "use consistent spacing" and gives platform margins (e.g. tvOS safe area 60 pt top/bottom, 80 pt sides) | layout | "Apple uses an 8pt grid" stated as HIG |
| 7 | No fixed tab-bar count in the current HIG: "use the appropriate number of tabs", avoid overflow (More tab); tab bars can minimize on scroll with an accessory; search can be a tab. (The separate macOS *tab view* control: "avoid more than six tabs".) | tab-bars, search-fields, tab-views | "3–5 tabs max" stated as current HIG |
| 8 | Liquid Glass: don't use it in the content layer; use effects sparingly; clear glass only over visually rich backgrounds; it's for the navigation/control layer floating above content | materials | Glass everywhere (cards, backgrounds); "glassmorphism" = Liquid Glass |
| 9 | Prominent button style for the most likely action; at most one or two prominent buttons per view; use style, not size, to mark the preferred choice; destructive buttons never get the primary role | buttons | — |
| 10 | Avoid putting an accent color on button labels when content-layer backgrounds are already colorful; prefer monochrome labels on glass | buttons, color | — |
| 11 | SF Symbols 7 is the current version named in the HIG (WWDC25); symbols have rendering modes (monochrome, hierarchical, palette, multicolor) and animations | sf-symbols | SF Symbols 4/5 as latest |
| 12 | Design principles page was reintroduced 8 Jun 2026 (WWDC26) | design-principles | — |
| 13 | iPhone Duo (new page 9 Sep 2026): device poses, dynamic layouts across dual displays, toolbars/tab bars on the vertical axis | designing-for-iphone-duo | absent |
| 14 | Touch input on Mac (28 Oct 2026): guidance added to designing-for-macos, gestures, pointing-devices | designing-for-macos | absent |
| 15 | Search as a tab in iOS; scroll edge effects; sidebar icon colours and adaptable sidebar (all updated 8 Jun 2026) | search-fields, scroll-views, sidebars | — |
| 16 | App icons: layered Liquid Glass icons made in Icon Composer; light, dark, clear and tinted appearances | app-icons | single flat 1024 PNG only |

## Mechanical stale-value markers used in the scan

- Stale blue: `007AFF`, `0, 122, 255` / `0,122,255`
- Stale red: `FF3B30`; stale orange: `FF9500`; stale indigo `5856D6`; stale purple `AF52DE`
- Current blue: `0088FF`, `0, 136, 255`
- Invented grid: `8pt grid`, `8-point grid`, `8 pt grid`, `8px grid`
- Current-era markers: `Liquid Glass`, `glassEffect`, `iOS 26`, `iOS 27`, `iPhone Duo`, `Icon Composer`, `SF Symbols 7`, `scroll edge`
