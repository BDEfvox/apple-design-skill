# Navigation, structure and platforms — notes from Apple design talks

Not covered: "Design for touch on Mac" (Tech Talks 111456) — transcript not available.

Talks are in chronological order. The two Tech Talks on iPhone Duo carry no date in their transcripts; they are placed after the 2026 WWDC search talk because they describe iOS 27-era features, and their relative order follows the talk numbers.

## Adopt the new look of macOS (WWDC, 2020)
URL: https://developer.apple.com/videos/play/wwdc2020/10104/

- **Core ideas**
  - Big Sur's window structure is built from full-height sidebars, an inline-title toolbar and inset lists. Much of it arrives automatically once the app builds against the new SDK, and the speakers say that is the first stage of adoption.
  - Structure comes first: sidebar from a split view controller, content laid out under the title bar, then toolbar and controls.
  - Toolbar style is a deliberate choice, and the unified style is the standard look.
  - Colour: sidebar icons take the accent colour by default and can be set to monochrome, preferred or fixed colours. Custom accent colour applies only when the user picks multicolor, so drawing should use named system colours.
  - Icons are symbol images, which scale with the text they sit beside.
- **Concrete guidance**
  - Sidebar: `NSSplitViewController` with `NSSplitViewItem` configured with the sidebar behavior. A new `NSSplitViewItem` property opts out of the full-height sidebar (name not spoken).
  - `fullSizeContentView` window mask (spoken "fullsizeContentView") lets content sit under the title bar; use the safe area layout guide.
  - `toolbarStyle` on `NSWindow`: unified (standard, large controls), unified compact, preference, expanded, automatic.
  - Remove `min` and `max` sizes on toolbar items; AppKit measures them.
  - `NSSearchToolbarItem`: change the item's class, then set its `searchField` property instead of `view`.
  - `NSTrackingSeparatorToolbarItem` aligns toolbar items with split-view dividers, in one line.
  - Sidebar tint: `NSOutlineViewDelegate` returns an `NSTintConfiguration`.
  - Table `style`: automatic, fullWidth, inset, sourceList. Sidebars always use sourceList.
  - Body text is 13 points. Text styles are not Dynamic Type; there is no system-wide slider.
  - "over 2,500" built-in symbol images. Use `NSImageView`; never set an `NSImage` directly as layer contents.
  - Symbol alignment rect spans baseline to cap height.
- **Examples Apple used**
  - Mail: full-height sidebar, tracking separators over content sections, teal folders beside a fixed yellow VIP star.
  - Interface Builder's object library: preconfigured sidebar and search item.
- **One short quote** — "The great news is that many of these design changes happen automatically."
- **Still current?** The big-sur toolbar materials, bordered controls and sidebar icon styling are superseded by Liquid Glass. The principles still hold: use split view and toolbar containers, system symbols and text styles, and named system colours.

## Design with iOS pickers, menus and actions (WWDC, 2020)
URL: https://developer.apple.com/videos/play/wwdc2020/10205/

- **Core ideas**
  - Menus replace action sheets on iPhone and popovers on iPad for non-destructive choices. They open next to the tapped button and do not dim the background.
  - Menus serve four jobs: disambiguation, navigation, selection (with checkmarks) and secondary actions.
  - Keep primary actions visible; hiding every action behind a "more" button is discouraged.
  - Destructive actions still need friction. Confirm in an action sheet or popover, with the confirm button away from the delete action.
  - Date pickers are inline calendars with typing for time. Compact mode shows a button that opens a modal picker when inline is not possible.
  - The colour picker offers four ways to choose a colour and a palette shared across apps.
- **Concrete guidance**
  - A menu can hang from any button. Tapping outside dismisses it with no change, so no cancel item is needed.
  - Menus can have a title, separators, and an icon per item (SF Symbol or custom).
  - Compact pickers: the button shows the date in the key colour on a light platter; tap outside to confirm.
  - Colour picker: grid, spectrum, RGB value, or a screen pipette in the top-left.
  - Components adhere to Accessibility settings (VoiceOver, Increase Contrast, Reduced Motion, Larger Text).
- **Examples Apple used**
  - Music: Sort menu with selection checkmarks.
  - Safari: tap-and-hold Back for history; tap-and-hold the tabs button for tab actions.
  - Photos: Add asks what to add; Done in video editing asks how to save.
  - Reminders: delete list uses an action sheet to confirm.
  - Mail: cancelling a draft asks save or delete in a sheet.
  - Contacts: compact date picker for a birthday.
- **One short quote** — "Hiding all actions in a menu is definitely not an approach we encourage."
- **Still current?** The 2020 menu and wheel-picker looks are superseded by Liquid Glass. The rules still hold: menus for choice, keep primary actions visible, and confirm destructive actions outside the menu.

## Designed for iPad (WWDC, 2020)
URL: https://developer.apple.com/videos/play/wwdc2020/10206/

- **Core ideas**
  - iPad is its own platform, not a halfway point between Mac and iPhone. Design for what is special about it.
  - Flatten navigation: avoid full-screen transitions, and use the empty space for content or a sidebar.
  - Show more content: denser grids work when text stays readable.
  - Add context: keep rename, popovers and sheets in place so the rest of the screen stays useful.
  - Go deep on one piece of content with an immersive layout when that suits the task.
  - Support every input: touch first, then keyboard shortcuts, pointer and Scribble. Combine modifier keys with touch.
  - Stay responsive: a menu can be scrubbed while it animates, and scrolling outside a menu dismisses it and scrolls.
- **Concrete guidance**
  - Sidebar only in regular width. Use a tab bar or table rows in compact width, including on iPhone.
  - Put the top-level destinations at the top of the sidebar, mirroring the tab bar. Do not mix sidebar and tab bar in one view.
  - Use outlined glyphs in the sidebar and filled glyphs in the tab bar.
  - Nest user content under collapsible headers, with add buttons at the bottom of each configurable section. Support edit mode and drag and drop.
  - Three-column layouts are available on all iPads by swiping in from the left edge.
  - Toolbar buttons go at the top on iPadOS; in compact width they move to the bottom.
  - Files now shows "almost 300%" as many icons as before, from 12 at a time.
- **Examples Apple used**
  - Photos: sidebar replaces a full-screen push.
  - Files: smaller icons, inline rename.
  - Calendar: Calendars control moved so the popover points at useful content.
  - Home: sidebar replaces a cramped tab bar popover.
  - Music: sidebar for library navigation. Mail: three-column layout.
  - Loom: Pencil plus touch for fast frame drawing.
- **One short quote** — "You need to design your app specifically for the iPad."
- **Still current?** The iPadOS 14 sidebar and toolbar placements are superseded by later iPadOS and Liquid Glass visuals. The principles still hold: sidebar for regular width, mirror the top-level items, support all inputs, and keep content in view.

## Explore navigation design for iOS (WWDC, 2022)
URL: https://developer.apple.com/videos/play/wwdc2022/10001/

- **Core ideas**
  - Tabs reflect the top level of the information hierarchy. Labels should be meaningful and descriptive, so the tab bar tells the story of the app.
  - Balance features across tabs. Do not load the first tab with everything.
  - Avoid a "Home" catch-all tab that duplicates actions from other tabs. Never switch tabs automatically.
  - Keep the tab bar persistent so people can move between hierarchies without losing context.
  - Push for drilling into hierarchy and for frequent switching. Modal for a self-contained task.
  - Limit modals over modals.
- **Concrete guidance**
  - Push transitions follow disclosure chevrons. In right-to-left languages the push direction flips.
  - The back button shows the title of the screen you came from.
  - Modals present from the bottom of the screen and cover the tab bar.
  - Put the preferred action on the right in a bolder weight, as a concise affirmative verb. Keep it inactive until required fields are filled.
  - Put Cancel on the left. If data has been entered, confirm with an alert or action sheet before discarding.
  - Use a close (X) symbol only for content with minimal interaction and no text input.
- **Examples Apple used**
  - Music: Listen Now, Radio, Library and Albums tab names.
  - Slopes (Apple Design Award, Interaction): launches on the Logbook tab, with specific tab labels.
  - Messages: conversations push so people can move between chats.
  - Reminders: creating a reminder is a modal.
  - Wallet: adding a transit card is a multi-step modal.
  - Fitness: starting a workout is a full-screen modal.
  - App Store Today: an article in a modal with an X.
- **One short quote** — "Think of tabs as a control to reflect your information hierarchy."
- **Still current?** The 2022 bottom-anchored tab bar and navigation bar looks predate Liquid Glass, so check the Liquid Glass talks for current bar appearance. The rules on hierarchy, push versus modal, and cancel and preferred actions still hold.

## Design and build apps for watchOS 10 (WWDC, 2023)
URL: https://developer.apple.com/videos/play/wwdc2023/10138/

- **Core ideas**
  - Start from the most relevant information for the moment the wearer raises their wrist: an "Apple Watch Moment". Design for a few seconds of attention.
  - The Digital Crown is the way into and through apps for navigation, scrolling and precise adjustment. Anchor interactions to it, and back them with touch.
  - Choose one of three navigation structures: `NavigationSplitView` for a source list and detail, `TabView` for a few vertical pages, `NavigationStack` for a hierarchy.
  - Three foundational layouts (dial-based, infographic, lists), on grids derived from the display curvature.
  - Full-screen colour and materials give people a sense of place in the hierarchy. Vibrant text and fills keep foreground content legible.
- **Concrete guidance**
  - `NavigationSplitView`: always initialise the selection, so the app opens on the detail view. The source list needs no title and no close button.
  - `TabView`: the "vertical page" style; a single tab can expand to fit scrolling content. Animate with selection and a `matched geometry effect` to move the rings into the toolbar.
  - `NavigationStack`: large title on the first view only, not on subviews with a back button.
  - Dial views allow up to four corner controls. Use `scene padding` for dial insets.
  - Toolbar placements: "top bar leading", "top bar trailing" and the bottom bar. Use the `control size` modifier to enlarge a control such as pause.
  - Four full-screen background materials (Ultra Thin, Thin, Regular, Thick); full-screen gradient from the `container background` modifier.
  - Vibrant text prominence: Primary, Secondary, Tertiary, Quaternary.
  - Presentations use a full-screen thin material.
- **Examples Apple used**
  - Weather: today first, then the week; city list one tap away.
  - News: five top stories.
  - Activity: a tab per ring detail, with a blur transition and rings moving into the toolbar.
  - Timers: black when counting, orange when done. World Clock: solar gradients.
  - Noise: a chart on a green gradient background.
- **One short quote** — "Watch experiences should be highly specialized for brief interactions."
- **Still current?** The 2023 materials, gradients and blur transitions predate Liquid Glass and may be superseded. The Apple Watch Moment, crown-anchored navigation and the three navigation structures still hold.

## Elevate your tab and sidebar experience in iPadOS (WWDC, 2024)
URL: https://developer.apple.com/videos/play/wwdc2024/10147/

- **Core ideas**
  - iPadOS 18 moves the tab bar to the top of the app, sharing space with the top bar, so more content is visible.
  - A tab bar can optionally show as a sidebar. Hiding the sidebar animates it back into the tab bar.
  - Tabs are the top-level sections; the sidebar can surface more sections of the same hierarchy. Suits content-rich apps.
  - Let people personalise: show, hide and reorder tabs, and add favourites by dragging. Customisation persists.
  - Keep tabs consistent between iPhone and iPad, and avoid too many tabs.
- **Concrete guidance**
  - Tab bars prefer filled glyphs and sidebars prefer outlined glyphs; use the outline variant of symbols.
  - SwiftUI: a `Tab` with title, image and content; `tabViewStyle` set to `sidebarAdaptable`; `TabSection` for groups. A search role tab (`UISearchTab` in UIKit) has pinned placement at the trailing edge.
  - UIKit: `UITab` objects assigned to `tabs`; set the tab bar controller's mode to `tabSidebar`; `UITabGroup` for groups.
  - Placements: fixed, customizable and pinned sections; `sidebarOnly` keeps a tab out of the tab bar.
  - SwiftUI customisation: `TabViewCustomization` with `AppStorage`; `customizationID` per tab; `customizationBehavior` and `defaultVisibility` modifiers.
  - UIKit customisation: `allowsHiding`, `isHidden`, `preferredPlacement`, `allowsReordering`, `displayOrderIdentifiers`.
  - Tabs are drop destinations: `dropDestination` in SwiftUI; `operationForAcceptingItemsFromDropSession` and `acceptItemsFromDropSession` in UIKit.
  - Four clock-style tabs (World Clock, Alarms, Stopwatch, Timers) show how a small tab set reads at a glance.
- **Examples Apple used**
  - Clock: four tabs.
  - Music: Browse tab with an outlined symbol that shows filled in the tab bar.
  - Podcasts: an action on a sidebar section to create a new station.
- **One short quote** — "Tabs should be consistent between iPhone and iPad to allow people to navigate easily no matter what device they are using."
- **Still current?** The iPadOS 18 layout and its visual details predate Liquid Glass, so check the current tab bar look. The API shape and the rules on consistency, sections and customisation still hold.

## Strike a pose with adaptive layouts on iPhone Duo (Tech Talks, 2026)
URL: https://developer.apple.com/videos/play/tech-talks/111463/

- **Core ideas**
  - iPhone Duo has multiple displays, each with its own size class. The hinge, the outer camera and the inner FaceTime camera are "reserved regions". Treat them like window controls on iPadOS.
  - Displacement moves an element from where it sat on the open screen to the region that suits its purpose after folding. Move related elements together, and do not move anything far from its source.
  - Continuous scrolling content (articles, feeds, documents, lists) does not displace; it adapts by scrolling.
  - Choose the region by pose. When folded like a book, alerts move to the trailing side. When propped on a table, the top region suits content viewed at a distance and the bottom region suits tappable controls.
  - Arrangements map inputs (size classes, aspect ratio, active division regions) to outputs (whether a view shows, and its frame). Use split for main-detail and overlay for foreground/background.
- **Concrete guidance**
  - SwiftUI: `reservedRegion` on the geometry proxy from `GeometryReader` or `onGeometryChange`. UIKit: `reservedRegion` on `UIView`, reading its `frame`.
  - By default only active regions return. The `includeInactive` query option returns inactive ones.
  - Division regions (the fold) are active only when folded; when flat, width is zero. Use inactive regions for high-level choices, such as an even column count when a division region exists.
  - Occlusion regions (the FaceTime camera) are queried by passing the occlusion kind to `reservedRegion`. Active while the camera is active.
  - `ArrangementView` (SwiftUI) or `UIArrangementViewController` (UIKit); the `arrangementViewStyle` modifier; default style `split`. The `axes` method limits split to an axis.
  - Split horizontally when wider than tall, vertically when taller. Overlay prefers stacked content and uses `overlayArrangementZIndex` to change when folded.
  - Audit centred layouts for two-column options first. Ask whether an `HStack` or `VStack` already exists (split) or a `ZStack` (overlay).
  - "in iOS 27.1, you can use system-provided arrangements" (as spoken).
- **Examples Apple used**
  - Podcasts: Now Playing stays in the left region with the transcript on the right; transcript goes inline when the device is portrait.
  - Accessibility Reader: controls in foreground, text in background, so overlay.
  - Reminders: split view columns settle at an even 50/50 split.
  - Photos album: selecting a photo moves the photo and its context menu together, aligned around the fold, rather than centring the menu in the trailing region.
  - Fitness: grid keeps margins and widens spacing around the hinge.
- **One short quote** — "Great design for iPhone Duo hinges on knowing when to adapt."
- **Still current?** Yes, as of 2026. Verify with the Duo documentation before shipping, since this is new.

## Design for iPhone Duo (Tech Talks, 2026)
URL: https://developer.apple.com/videos/play/tech-talks/111466/

- **Core ideas**
  - Closed, Duo is compact; open, it is the largest iPhone display. In most poses controls move to the side, which frees vertical space for content.
  - Content and interactive elements move away from the fold curve. Scrollable content does not need to avoid it.
  - Design for size classes, not poses. The outer display is compact width and the inner display is regular width.
  - Do not tie functionality to a pose. A tabletop layout can be optional, but it needs the same controls and hierarchy as other poses.
  - Inner display options: split views, a stacked layout that becomes two columns, or a tab bar shown as a sidebar.
  - Sheets, alerts, menus and toolbar buttons avoid the fold automatically. Use the system components to get that.
- **Concrete guidance**
  - Build with layout margins and horizontal safe area insets; avoid fixed widths, breakpoints and screen-specific metrics.
  - Outer display: top toolbar buttons go to the top of the vertical space; bottom ones to the bottom. Text buttons and segmented controls stay in the nav bar.
  - Inner display in portrait keeps horizontal bars, since there is vertical room for content.
  - Sheets: by default, controls move to the side on the outer display. Disabling the vertical bar keeps them horizontal, and that suits a single toolbar button.
  - Split view: drag an app to the side to make a 50/50 split with controls on the outer edge of each half.
  - Picture-in-picture can pin to the top of the screen; the current app resizes vertically to fit.
  - Full-width background with inset scrollable foreground: keep every interactive element inside the scroll area.
- **Examples Apple used**
  - Music: stacked layout rearranges into two columns when there is more width.
  - Health: tab bar presented as a sidebar on the inner display.
  - Sheets and toolbars: system behaviour around the fold.
- **One short quote** — "You don't want to tie functionality to a specific pose."
- **Still current?** Yes, as of 2026. Check the speakers' claim that the tab bar stays bottom-aligned on the outer display against the other Duo talk before quoting it.

## Design intuitive search experiences (WWDC, 2026)
URL: https://developer.apple.com/videos/play/wwdc2026/292/

- **Core ideas**
  - Search is one of the most important tools in an app. Keep the core field elements: leading icon, placeholder, clear button and, on iOS, Cancel while focused.
  - Placement decides where the field goes when active. A bottom toolbar field rises over the keyboard for reach. An inline top field stays at the top.
  - Ask two questions: how people navigate, and what the scope of search is.
  - Use a dedicated Search tab for global search in tabbed apps. Choose a standard tab for exploration, or a prominent button-style tab when people know what they want.
  - Scope search to a section with an inline field under the title when location matters.
  - Keep iPad and Mac search as closely aligned as possible.
- **Concrete guidance**
  - Bottom toolbar is preferred. Width adapts to neighbouring items. With more than two other toolbar items, search can start as a button and animate into a field.
  - On iOS, recent searches appear inline when the field is focused. On iPad and Mac, in a menu when the field sits in the toolbar or sidebar.
  - Let people remove recent searches: swipe on an item, or a clear button in the section header.
  - Predictive suggestions visually distinct from typed text; limit how many appear.
  - Start broad, then narrow. Use a scope bar for light filtering and tokens for more natural narrowing, paired with visible filters and not replacing them.
  - Empty results: a content unavailable view configured for search, with a search symbol, title and subtitle. Show the current search text.
- **Examples Apple used**
  - Mail: bottom toolbar; scope bar switching all mailboxes or the current one.
  - Stocks: top toolbar, because a sheet occupies the bottom.
  - Apple TV: standard Search tab with genres and categories. Phone: prominent Search tab.
  - Apple Music library: inline field under the title.
  - Freeform: toolbar search filters the boards. Notes and Files: trailing toolbar search in split views.
  - Settings: search in the sidebar. Maps: filters for location types. Photos: tokens such as a place and year.
- **One short quote** — "Search is one of the most important tools for helping people find, navigate, and discover content."
- **Still current?** Yes, as of 2026; the talk references Liquid Glass. Apply its placement rules directly.

## Synthesis for a designer agent

- Adapt by size class and by the regions a device reserves, not by pose or screen size. Move, resize or reorganise what exists, and keep every function in every pose: applies to iPad, iPhone Duo and watch.
- Prefer system containers (`NavigationSplitView`, `TabView`, `NavigationStack`, `NSSplitViewController`, `ArrangementView`, sidebar-adaptable tab views). They carry the adaptive behaviour for free.
- Choose the navigation structure from the information hierarchy. Tabs are balanced, labelled, top-level sections that stay visible. Sidebars surface shortcuts on regular width only.
- Never mix a sidebar and a tab bar in one view. Mirror the top-level items in both, so the app feels the same in each size class.
- Use push for drilling into content and for frequent switching. Use modal only for a self-contained task, presented from the bottom with Cancel and preferred actions.
- Do not add a catch-all Home tab that repeats features. Do not switch tabs automatically.
- Keep primary actions visible. Put secondary actions in menus. Menus are for choosing, not for confirming a deletion.
- Confirm destructive actions with a sheet or alert placed away from the delete control.
- Position controls by reach. Bottom toolbars and bottom-anchored tab bars suit thumbs; on iPadOS toolbars go to the top when there is room, and on Duo the controls move to the side. Choose by the device and pose rules, not one fixed rule.
- Lay out with layout margins and safe area insets, not fixed widths or breakpoints. Read reserved regions from the system instead of hard-coding the fold.
- Keep interactive elements out of the fold. Scrollable content may cross it.
- Search: place the field in the bottom toolbar when it is a primary action. Show recent searches, let people remove them, distinguish suggestions, use a scope bar, and show an empty state with the query.
- Give tabs concrete, descriptive labels. Use outlined symbols in sidebars and filled symbols in tab bars.
- Use the system's Digital Crown and tab style patterns on watch; keep each screen to one moment of attention.

### Facts that need care

- Duo poses: folded like a book (partially folded) and propped on a table appear in both Duo talks. Standing on its edges appears only in the "Design for iPhone Duo" talk, where it is described as resting on its edges. The tabletop wording differs: "seated on a table like a laptop with the inner display facing you" (111466) versus "propped up on a table" (111463).
- Duo size classes: compact width on the outer display, regular width on the inner display.
- Duo tab bar on the outer display: the strategy talk says system toolbars and tab bars lay out vertically; the other says a tab bar stays bottom-aligned. Verify before stating.
- Duo division region: active only when folded; zero width when flat. Occlusion region: the FaceTime camera; active only while the camera is on.
- Duo reserved-region API: `reservedRegion` on the geometry proxy (SwiftUI) and on `UIView` (UIKit); `includeInactive` query option.
- Duo arrangements: default style `split`; `arrangementViewStyle` modifier; `overlayArrangementZIndex`. "iOS 27.1" is as spoken.
- Duo split view: 50/50 in the Reminders example; picture-in-picture pins to the top.
- Duo sheets: disabling the vertical bar keeps controls horizontal (spoken as "disabling the vertical bar in the sheet").
- macOS 2020: `fullSizeContentView` (spoken "fullsizeContentView"); `NSSearchToolbarItem` uses the `searchField` property, not `view`.
- macOS 2020: body text 13 points; text styles are not Dynamic Type.
- watchOS 10: four background materials (Ultra Thin, Thin, Regular, Thick); dial views allow up to four corner controls.
- iPadOS 2020: "almost 300%" more icons in Files, from 12 at a time.
- Search talk: a bottom toolbar search is preferred; the scope bar and tokens serve different needs.
