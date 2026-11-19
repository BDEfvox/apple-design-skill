# Designing for iPhone Duo

> **Sources:** HIG `designing-for-iphone-duo` (new page 9 Sep 2026; snapshot 19 Nov 2026), `layout`, `split-views` ·
> Talks: Design for iPhone Duo (Tech Talks, 2026), Strike a pose with adaptive layouts on iPhone Duo (Tech Talks, 2026) ·
> **Live check:** `python3 scripts/hig.py get designing-for-iphone-duo`

Helps decide how an iOS app should behave on the folding iPhone: two displays, poses, controls on the vertical axis, the fold and cameras. These facts are new (iOS 27 era); only what Apple's page and talks say is recorded. Where a talk was ambiguous, it is flagged.

## Contents

- Mental model · Displays and anatomy · Poses · Best practices · Reserved regions · Displacement · Adapt layouts (split views, arrangement views) · Vertical controls · What adapts automatically vs. what you handle · Games · Testing · Mistakes · Build quick reference

## Mental model

- iPhone Duo has **two displays**, each with its own front-facing camera, joined by a centre hinge. It is still an iPhone: Designing-for-iOS patterns still apply. `[designing-for-iphone-duo]`
- Closed it is compact and familiar; open it is the largest display on an iPhone. `[talk: Design for iPhone Duo, 2026]`
- If you use standard system components and support resizing, the app adapts to the poses with little adjustment. `[designing-for-iphone-duo]`
- **Design for size classes, not poses.** Outer display = compact width; inner display = regular width. These two give the fundamentals for every pose. `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]`
- **Do not reinvent the app when it resizes**; let the existing layout expand into the available space. `[designing-for-iphone-duo]`
- **Do not tie functionality to a specific pose.** People open and close the device often mid-use, so behaviour must stay predictable inside and out. `[talk: Design for iPhone Duo, 2026]`

## Displays and anatomy

| Part | Behaviour | Source |
|---|---|---|
| Outer display | Used when closed. Wider and shorter than a traditional iPhone. | `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]` |
| Inner display | Used open; the larger canvas. | `[designing-for-iphone-duo]` |
| Hinge (centre) | Supports many holding positions; reduces usable space as the device folds. | `[designing-for-iphone-duo]` |
| Outer front-facing camera | In the corner, always visible, vertically aligned with the controls on the side. Expands into the Dynamic Island for Live Activities. | `[designing-for-iphone-duo]` |
| Inner front-facing camera | Behind the display; hidden until the camera is active. | `[designing-for-iphone-duo]` |

When the outer display is in use, the system places toolbars and tab bars on the side to maximise the vertical space for content; they stay on the side when the device opens in landscape so the experience is consistent across displays. `[designing-for-iphone-duo]`

## Poses

People hold iPhone Duo and set it down several ways: partially folded like a book, placed on a surface, or standing on its edges. The HIG illustrates six poses. `[designing-for-iphone-duo]`

Talk wording (not a naming scheme): partially folded "like a book"; "seated on a table like a laptop with the inner display facing you"; "standing on its own, resting on its edges". The adaptive-layouts talk says "propped up on a table" for the table pose. `[talk: Design for iPhone Duo, 2026; talk: Strike a pose…, 2026]`

**Rules**
- **Do not design a custom layout per pose.** Use size classes so the app adapts as it changes size. `[designing-for-iphone-duo]`
- **A pose-specific layout is optional.** Example from the talk: a hands-free table pose with media on top and tappable controls on a stable base below. If you build one, it needs the same controls and general hierarchy as the other poses. `[talk: Design for iPhone Duo, 2026]`
- **Poses give regions different jobs.** Propped on a table: the top region suits content seen at a distance (an alert can move there); the bottom region suits tappable controls such as media controls. `[talk: Strike a pose…, 2026]`
- **Partially folded, interactive elements move to the bottom half in portrait**, easier to reach and stable on the surface. `[talk: Design for iPhone Duo, 2026]`

## Best practices

- **Build the app to resize.** The app may appear at many sizes (two displays, many poses, Split View multitasking). Use size classes, layout margins and safe-area insets; avoid fixed widths and display-specific dependencies. Talk adds: avoid breakpoints and metrics tied to a specific screen. `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]`
- **Keep a consistent experience across displays.** Same functionality and element state on both. Keep the information hierarchy, but show an additional level on the larger inner display if it fits the content. Mail: closed shows either the list or one email; open shows both side by side. `[designing-for-iphone-duo]`
- **Same functionality in every pose.** Controls may overflow and content may move or resize, but all controls and content stay reachable. `[designing-for-iphone-duo]`
- **Follow the system's vertical layout** for toolbars, tab bars and navigation controls. Standard components get it for free; refine only if the app needs it. `[designing-for-iphone-duo]`
- **Do not stretch an iPhone layout** onto the inner display. `[talk: Design for iPhone Duo, 2026]`

## Reserved regions

Available space is shaped by safe areas **plus** reserved regions: areas content avoids covering or components adapt around. They are like iPad window controls. `[designing-for-iphone-duo, talk: Strike a pose…, 2026]`

| Region | When present | Kind (talk) | Source |
|---|---|---|---|
| Outer front-facing camera | Always. Expands into the Dynamic Island for Live Activities. The system arranges side controls around it automatically. | – | `[designing-for-iphone-duo]` |
| Inner front-facing camera | Only while the camera is active. When it activates, the UI moves aside. | Occlusion region: occludes an area; active while the camera is on. | `[designing-for-iphone-duo, talk: Strike a pose…, 2026]` |
| Folding region | Conditional on how the device is used. When partially open it divides the inner display into usable regions and excludes the centre as the display curves. | Division region: active only when folded; inactive and zero width when flat. | `[designing-for-iphone-duo, talk: Strike a pose…, 2026]` |

**Rules**
- **Keep interactive elements out of the fold.** Buttons are hard to tap in the curve. Text and images that span it become harder to read (the book-spread analogy). `[talk: Design for iPhone Duo, 2026; talk: Strike a pose…, 2026]`
- **Scrollable content does not need to avoid the fold.** `[talk: Design for iPhone Duo, 2026]`
- **If the inner camera view is central to the experience, keep important content and controls clear of that region.** `[talk: Strike a pose…, 2026]`
- **Use `ReservedRegion` to reposition custom content when the system does not.** `[designing-for-iphone-duo]`
- **Use inactive regions for high-level decisions.** Example: in a grid, prefer an even number of columns whenever a division region exists, whether or not it is currently active. `[designing-for-iphone-duo, talk: Strike a pose…, 2026]`

**Build** — SwiftUI: `ReservedRegion`; query via the geometry proxy from `GeometryReader` or `onGeometryChange` with its `reservedRegions(kind:options:layoutDirectionBehavior:)` method. UIKit: `UIView.ReservedRegion`; `reservedRegions(kind:options:)` on `UIView`, read each region's `frame`. By default only active regions are returned; pass the `includeInactive` query option for inactive ones; pass the occlusion kind to query occlusion regions. `[designing-for-iphone-duo, talk: Strike a pose…, 2026]`

## Displacement (dynamic layout across the fold)

Displacement = adjusting the frame of existing elements to the region that fits their purpose after the device folds. It moves, resizes or reorganises what is already there; it never removes function. `[talk: Strike a pose…, 2026]`

**Rules**
- **Adapt the layout when the device folds.** Prefer a container that adapts automatically, such as the Notes split view that rebalances pane widths as the device folds. In a grid, prefer an even number of columns. `[designing-for-iphone-duo]`
- **Avoid extreme layout changes while folding.** Move only what is needed to stay visible and tappable; small adjustments beat rearrangement, because vanishing or shifting controls are hard to find. `[designing-for-iphone-duo]`
- **Choose scope to match the content.** Move an element alone if it adapts independently; move related elements together to keep their relationship. Photos example: selecting a photo moves the photo and its context menu together, aligned around the fold, rather than centring the menu in the trailing region. `[talk: Strike a pose…, 2026]`
- **Do not move an element far from its source**; distance weakens the visual relationship. `[talk: Strike a pose…, 2026]`
- **Do not displace continuous scrolling content** (articles, feeds, documents, lists); scrolling already adapts it and moving it breaks continuity. `[talk: Strike a pose…, 2026]`
- **Let purpose pick the destination.** Partially folded like a book, alerts move to the trailing side, nearer where they appear as the device closes onto the outer display. `[talk: Strike a pose…, 2026]`
- **When several regions are suitable, stay contextual.** Focused search stays over the keyboard, widens with the extra space when open, and adapts width and position to stay over the view it searches. `[talk: Strike a pose…, 2026]`
- **Other properties can adapt too**, not only position and size. Lightweight overlays (action sheets, alerts, menus, popovers) just need to stay fully visible; the system repositions them. `[talk: Strike a pose…, 2026]`
- **Grids:** keep outer margins and widen spacing around the hinge so each item stays inside its region and interactive (Fitness example). `[talk: Strike a pose…, 2026]`
- **Sheets, alerts, menus, toolbar buttons nudge aside** when partially folded; sheets slide to avoid resting in the fold. `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]`
- **Audit centred layouts first.** Ask whether they could be a two-column layout or what displacement fits; then find the highest-priority hand-placed controls and adopt `ReservedRegion` for them. `[talk: Strike a pose…, 2026]`

## Adaptive layouts on the inner display

Options for the wide inner display, all keeping the same hierarchy: `[talk: Design for iPhone Duo, 2026]`
1. **Split view**: shows several hierarchy levels at once. A split view expands on the inner display and collapses to one pane on the outer display, as it does between regular and compact elsewhere. System split views adapt column width and margins to the fold's symmetry (Notes: panes become equal width when partially folded; Reminders settles on an even 50/50). `[designing-for-iphone-duo, talk: Strike a pose…, 2026]`
2. **Stacked layout that becomes two columns** when there is more width (Music). `[talk: Design for iPhone Duo, 2026]`
3. **Tab bar presented as a sidebar** on the inner display. Not for every app; it suits information-dense apps (Health). `[talk: Design for iPhone Duo, 2026]`

**Build** — `NavigationSplitView` (SwiftUI), `UISplitViewController` (UIKit). `[designing-for-iphone-duo]` See `navigation-structure.md`.

### Arrangement views

An arrangement view is a layout container (between navigation containers and content containers) that holds a **primary** and a **secondary** view and decides how to show them from size classes, aspect ratio and active division regions. Output: whether each view shows, and its frame. `[designing-for-iphone-duo, talk: Strike a pose…, 2026]`

| Type | Behaviour | Choose when |
|---|---|---|
| Split (default style) | Divides the area between the two views; splits horizontally when wider than tall, vertically when taller than wide. Can be limited to given axes. If it cannot split along the primary axis, it shows only one view. | Main-detail relationship; neither view should be obscured (Podcasts: Now Playing + transcript). Existing `HStack` / `VStack` layout maps to it. |
| Overlay | Layers views, preferring above/below placement. When partially folded the views move to occupy each side; otherwise the primary view sits atop the secondary. The overlay z-index can be queried to switch a collapsed/expanded presentation. | Clear foreground/background relationship; background may scroll under the foreground (Accessibility Reader: controls over text). Existing `ZStack` layout maps to it. |
| (Option) Collapse | Collapse the secondary view in an overlay when it should not appear. | – |

`[designing-for-iphone-duo, talk: Strike a pose…, 2026]`

**Rules**
- **Consider an arrangement view when the layout already resembles one**: stack of two side-by-side/above-below views → split; layered views → overlay. `[designing-for-iphone-duo]`
- **Keep navigation outside the arrangement view.** It lays out content but does not navigate; wrap it in navigation or tab containers, and do not put a `NavigationSplitView` inside it. `[designing-for-iphone-duo, talk: Strike a pose…, 2026]`
- **Do not put an arrangement view inside a scrollable container** such as `List` or `ScrollView`. `[talk: Strike a pose…, 2026]`
- Podcasts example: Now Playing stays in the left region (not centred) so its controls are reachable; in portrait the transcript is inline, not split. `[talk: Strike a pose…, 2026]`

**Build** — `ArrangementView` (SwiftUI), `UIArrangementViewController` (UIKit); `arrangementViewStyle` modifier (default `split`); `axes` method on the split style; `overlayArrangementZIndex` environment property; UIKit `UISplitArrangement` configured through the controller's update-arrangement method. The talk says system-provided arrangements are usable in your own apps "in iOS 27.1" (as spoken). `[talk: Strike a pose…, 2026]`

## Vertical controls

On iPhone Duo, toolbars, tab bars and navigation controls that usually sit at the top and bottom move to the side, saving vertical space and staying in thumb reach. In the talk, they move to the right side for the right thumb. Exception: **the inner display in portrait keeps standard horizontal bars.** `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]`

The side column is shared by system and app elements, top to bottom (HIG diagram, outer display): Dynamic Island, status bar, toolbar, tab bar. The Dynamic Island expands vertically as Live Activities arrive. Items that do not fit collapse into an overflow menu. `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]`

- **Controls follow the hardware, not text direction.** They hold the same position relative to the outer camera and stay on the same side in right-to-left languages. `[designing-for-iphone-duo]`
- **Split View multitasking on the inner display** (drag an app to the side for a 50/50 split of two independent halves): each app puts controls along its outer edge; the left app has controls on the left. `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]`
- **Picture in Picture** can pin to the top of the screen; the current app resizes vertically to fit, and the video fills half the screen when partially folded. `[talk: Design for iPhone Duo, 2026]`

**Rules**
- **Account for asymmetry.** Space for content is lopsided; use safe areas so controls do not cover content, including controls on the opposite edge when two apps share the inner display. `[designing-for-iphone-duo]`
- **Aligning to horizontal safe-area insets offsets content automatically.** Do not centre content on the full display by default. `[talk: Design for iPhone Duo, 2026]`
- **Full-width interfaces are fine when bars are unnecessary**: visual, immersive, non-scrolling screens (Calculator uses the whole width and goes from four columns of five on iPhone 16 to five columns of four on Duo), as long as nothing conflicts with the Dynamic Island or status bar and no interactive element is under side controls. `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]`
- **Mixed approach:** a full-width background or header with inset scrollable content; keep every interactive element inside the scrollable area. `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]`
- **Keep controls consistent across poses** so relative positions stay similar and people do not relearn where actions live. `[designing-for-iphone-duo]`
- **Standard toolbar order:** primary navigation (Back, Close) at the top of the vertical axis, then prominent actions (Done); keep remaining items in their groupings; the system adds a vertical gap between top-bar and bottom-bar items. `[designing-for-iphone-duo]`
- **Prioritise frequently used items.** Items overflow bottom to top by default. Set visibility priority on whole groups first, then on single items. Keep frequent actions (Compose in Mail, New Note in Notes) and status items (badges) visible longest. `[designing-for-iphone-duo]`
- **Mapping:** top toolbar buttons go to the top of the vertical space, bottom ones to the bottom; a tab bar stays bottom-aligned within the column. Items too wide for the side (text buttons, segmented controls) stay in the navigation bar. `[talk: Design for iPhone Duo, 2026]`
- **In general, do not override default bar placement.** It is a core pattern of the device. `[designing-for-iphone-duo]`
- **Group related toolbar items** with the group API; do not add fixed spacing. `[designing-for-iphone-duo]`
- **Keep controls near the content they affect.** Controls for the list in Mail stay above the leading pane; controls for the open email sit on the trailing edge. `[designing-for-iphone-duo]`
- **Provide a title and a symbol for each non-text toolbar item.** The system uses the title in overflow and expanded forms. `[designing-for-iphone-duo]`
- **Keep text-only buttons to a minimum**; they stay in a horizontal bar, so prefer a symbol. `[designing-for-iphone-duo]`
- **When space is tight, choose what to preserve.** Navigation-focused experience: toolbar items go to the overflow menu so tab bar and primary destinations stay (default). Task-oriented experience: minimise the tab bar to keep toolbar actions central to the task (like the minimised tab bar on other iPhones). `[designing-for-iphone-duo]`
- **Use the system overflow menu**: move custom overflow actions into it; reserve the ellipsis symbol for overflow and give other menus a different symbol. `[designing-for-iphone-duo]`
- **Sheets:** on the outer display controls move to the side by default; disabling the sheet's vertical bar keeps them horizontal, which suits a sheet with one toolbar button (then the sheet stops short of the front camera and the status bar repositions). On the inner display sheets use standard horizontal bars in both orientations. `[talk: Design for iPhone Duo, 2026]`

**Build** — `ToolbarItemVisibilityPriority` / `UIBarButtonItemVisibilityPriority`; `ToolbarItemGroup` / `UIBarButtonItemGroup`; `Label` / `UIBarButtonItem`; `ToolbarVerticalCompressionBehavior` / `UIVerticalBarCompressionBehavior`; `ToolbarOverflowMenu` / `additionalOverflowItems` (UIKit navigation item). `[designing-for-iphone-duo]` See `navigation-structure.md` for toolbars and tab bars in general.

## System components vs. custom UI

| Adapts automatically (standard components) | Custom UI must handle |
|---|---|
| Toolbars, tab bars and navigation controls move to the vertical axis; overflow when crowded `[designing-for-iphone-duo]` | Hand-positioned controls near the fold: use `ReservedRegion` `[designing-for-iphone-duo]` |
| Alerts, context menus, sheets, menus, toolbar buttons move away from the fold `[designing-for-iphone-duo, talk: Design for iPhone Duo, 2026]` | Custom overflow menus: move into the system overflow `[designing-for-iphone-duo]` |
| Split views adapt column widths and margins to the inner display's symmetry; collapse to one pane on the outer display `[designing-for-iphone-duo]` | Custom horizontal split or overlay layouts: consider `ArrangementView` `[talk: Strike a pose…, 2026]` |
| Side controls account for the outer camera / Dynamic Island `[designing-for-iphone-duo]` | Content offset: align to horizontal safe-area insets, not the full display `[talk: Design for iPhone Duo, 2026]` |
| Layouts built on layout margins, safe-area insets and size classes adapt `[designing-for-iphone-duo]` | Fixed widths, breakpoints, screen-specific metrics: remove `[talk: Design for iPhone Duo, 2026]` |

## Games

- **Make the game playable in every pose.** Lock to portrait or landscape if you wish, but fill the screen as the pose changes; keep text and control sizes as consistent as possible while resizing. `[designing-for-iphone-duo]`
- **Prefer changing the aspect ratio over letterboxing or pillarboxing.** If unavoidable, add artwork in the padding so it feels full screen. `[designing-for-iphone-duo]`

## Testing

- Preview and test every pose with Device Hub in Xcode. `[designing-for-iphone-duo]`
- Test both size classes (outer compact width, inner regular width) and Split View multitasking on the inner display, including the opposite-edge controls. `[designing-for-iphone-duo]`
- Test partially folded states for interactive elements near the fold, and with the inner camera active. `[talk: Strike a pose…, 2026]`
- Talks not read for this file (no transcript supplied): "Raise the bar with iPhone Duo" (vertical bars) and "Leverage multiple displays and scenes on iPhone Duo" (fold-state API). Check them before relying on details. `[designing-for-iphone-duo]`

## Mistakes

- Branching on pose or screen model instead of size class. `[designing-for-iphone-duo]`
- A stretched iPhone layout on the inner display. `[talk: Design for iPhone Duo, 2026]`
- Removing features on the outer display or in one pose. `[designing-for-iphone-duo]`
- Centring content on the full outer display, so side controls cover it. `[talk: Design for iPhone Duo, 2026]`
- Interactive elements resting on the fold; or moving a scrolling feed around it. `[talk: Strike a pose…, 2026]`
- Custom bars or manual toolbar spacing instead of system placement and groups. `[designing-for-iphone-duo]`
- Navigation containers inside an arrangement view; arrangement views inside lists. `[talk: Strike a pose…, 2026]`
- Large element jumps as the device folds. `[designing-for-iphone-duo]`

## Build quick reference

| Need | Name | Source |
|---|---|---|
| Reserved regions | `ReservedRegion`, `UIView.ReservedRegion`, `reservedRegions(kind:…)`, `.includeInactive` | `[designing-for-iphone-duo, talk: Strike a pose…, 2026]` |
| Arrangements | `ArrangementView`, `UIArrangementViewController`, `arrangementViewStyle`, `overlayArrangementZIndex` | `[designing-for-iphone-duo, talk: Strike a pose…, 2026]` |
| Split view | `NavigationSplitView`, `UISplitViewController` | `[designing-for-iphone-duo]` |
| Toolbar priority / groups | `ToolbarItemVisibilityPriority`, `ToolbarItemGroup` (UIKit: `UIBarButtonItemVisibilityPriority`, `UIBarButtonItemGroup`) | `[designing-for-iphone-duo]` |
| Bar compression / overflow | `ToolbarVerticalCompressionBehavior`, `UIVerticalBarCompressionBehavior`, `ToolbarOverflowMenu`, `additionalOverflowItems` | `[designing-for-iphone-duo]` |
| Safe area | `safeAreaInsets` | `[designing-for-iphone-duo]` |

Related: `layout.md`, `navigation-structure.md`, `platforms/ios-ipados.md`, `accessibility-inclusion.md`.
