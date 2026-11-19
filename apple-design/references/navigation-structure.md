# Navigation and Structure

> **Sources:** HIG `tab-bars`, `sidebars`, `split-views`, `toolbars`, `path-controls`, `search-fields`, `searching`, `modality`, `tab-views`, `designing-for-ios`, `designing-for-ipados`, `designing-for-macos` (snapshot 19 Nov 2026) ·
> Talks: Explore navigation design for iOS (2022), Elevate your tab and sidebar experience in iPadOS (2024), Design intuitive search experiences (2026), Designed for iPad (2020), Design with iOS pickers, menus and actions (2020) ·
> **Live check:** `python3 scripts/hig.py get tab-bars` (or any slug above)

Use this file to decide how an app's information architecture maps to navigation containers, where actions and search go, and when to interrupt with a modal. Visual glass details live in `liquid-glass.md`; component anatomy for sheets, menus and the menu bar lives in `components-actions-presentation.md`.

## Contents
1. Map the information architecture
2. Decision table: which container
3. Three common structures (ASCII)
4. Tab bars
5. Sidebars
6. Split views
7. Hierarchical navigation (push)
8. Toolbars: where actions go
9. Search
10. Modality
11. macOS specifics
12. Mistakes

## 1. Map the information architecture

Work from content to container, not the other way round.

1. **List what people do and what they browse.** Group into a few top-level areas that stand on their own. Each area should be self-contained: nothing in it should only make sense in another area. [talk: Explore navigation, 2022]
2. **Tabs mirror the top of the hierarchy.** A tab bar represents the app's top-level content; its labels should describe each area so the bar "tells the story" of the app. [talk: Explore navigation, 2022]
3. **Balance the tabs.** The first tab tends to get overloaded with features; spread functionality across tabs instead of cramming one. [talk: Explore navigation, 2022]
4. **Don't build a "Home" catch-all that repeats actions from other tabs.** Duplicated content across tabs is fine (songs, photos organised differently); duplicated *functionality* creates confusion about where things belong. [talk: Explore navigation, 2022]
5. **Go deeper by pushing; take detours by presenting.** Drilling into detail is a push. A self-contained task is a modal. [talk: Explore navigation, 2022]
6. **Ask whether the hierarchy is complex.** If a tab bar would need many tabs, use a sidebar or a tab bar that adapts to a sidebar. [tab-bars]
7. **Use the screen you have.** Large displays let you show more content in fewer nested levels and with less modality (Mac); on iPad, minimise modal interfaces and full-screen transitions. [designing-for-macos] [designing-for-ipados]
8. **Keep one set of destinations across devices.** Tabs should be consistent between iPhone and iPad so people navigate the same way on each. [talk: Elevate tab and sidebar, 2024]

## 2. Decision table: which container

| Situation | Use | Why / notes |
|---|---|---|
| Few, equal, top-level sections on iPhone (or iPad) | **Tab bar** | Navigation only; preserves state per section. [tab-bars] |
| Many sections, or content-rich app with collections (playlists, folders) on iPad/Mac | **Sidebar**, or a **tab bar that converts to a sidebar** (iPadOS) | A sidebar needs a lot of space; prefer the adaptable tab bar when the app also runs compact. [sidebars] [tab-bars] |
| Browse a list, see the selected item's content alongside it (regular width) | **Split view** (2 or 3 panes) | Not for compact widths such as iPhone portrait. [split-views] |
| Drill from a list into an item's detail, one level at a time | **Hierarchical push** (navigation stack + back button) | Matches the data hierarchy; use wherever a disclosure chevron appears. [talk: Explore navigation, 2022] |
| Frequent back-and-forth between items (e.g., chats) | **Push**, not modal | A modal forces dismissing each time. [talk: Explore navigation, 2022] |
| Self-contained task: create/edit, multi-step flow, full-screen media | **Modal** (sheet, full-screen cover, popover on iPad/Mac) | Isolates focus; always give an exit. [modality] [talk: Explore navigation, 2022] |
| Critical information needing acknowledgement | **Alert** | One at a time. [modality] |
| Choose among related options without leaving context | **Menu** (iOS); popover (iPad/Mac) | Menus open next to the button and don't dim the background. [talk: pickers menus actions, 2020] |
| Closely related panes inside one Mac window area, switched by a tabbed control | **Tab view** (macOS only) | Panes are mutually exclusive; avoid more than six. [tab-views] |
| Two to few peer views on iOS/iPadOS, in-place switching | **Segmented control** | Tab views are not supported on iOS/iPadOS; the HIG points to segmented controls. [tab-views] |
| One linear flow or a small utility with no top-level areas | **Single view / flat or page-based** | [judgment] No container needed; avoid inventing tabs for one area. |
| Apple Watch: source list + detail, a few pages, or a hierarchy | **split view**, **tab view (vertical pages)**, **navigation stack** | [talk: watchOS 10 design, 2023] — see `platforms/watchos.md`. |

## 3. Three common structures

### A. Tabbed iPhone app (flat top level, push inside each tab)
```
┌──────────────────────┐   Top bar: title, back (inside a tab), actions
│  Library    [+] [⋯]  │   Content layer scrolls beneath floating bars
│                      │
│  Album ›             │   › = disclosure chevron → push
│  Album ›             │   Modal (sheet) rises from bottom, covers the tab bar
│  Album ›             │
│                      │
│ (Listen)(Radio)      │   Floating tab bar; search tab trailing (optional)
│ [ Library ]       🔍 │
└──────────────────────┘
```
Rules: tab bar persistent while pushing; each tab keeps its own navigation state. [tab-bars] [talk: Explore navigation, 2022]

### B. Sidebar + split view (iPad regular width / Mac)
```
┌────────────┬───────────────┬───────────────────────────┐
│ ◧ Sidebar  │  Content list │  Detail          [🔍][⋯]  │  Toolbar: leading =
│ ▸ Inbox    │  ▸ Item  ◀sel │                           │  sidebar toggle/title;
│ ▸ Drafts   │    Item       │                           │  trailing = actions,
│ ▾ Folders  │    Item       │                           │  search
│   Work     │               │                           │
│   Home     │               │                           │  Selection highlighted
└────────────┴───────────────┴───────────────────────────┘  in every pane [split-views]
```
Two levels max in the sidebar; a deeper hierarchy gets the middle content-list column. [sidebars] On iPadOS this may be a tab bar that converts to a sidebar instead. [tab-bars]

### C. Hierarchical push with a modal task
```
 List ──push──► Detail ──push──► Sub-detail      Back button shows previous title
   │                                              Swipe back from the leading edge
   └──present (from bottom)──► [Cancel] New Item [Add]   Modal: Cancel left,
                                  fields…                  preferred action right
```
Use for apps with one dominant hierarchy (Settings-like, document lists). [talk: Explore navigation, 2022] [toolbars]

## 4. Tab bars

**Use when** the app has distinct top-level sections people switch between often. **Avoid when** you need to offer actions on the current content (use a toolbar) or have many sections (sidebar / adaptable). [tab-bars]

**Rules**
- **Tabs navigate; they never act.** A tab bar moves between sections; controls that act on the current view belong in a toolbar. [tab-bars]
- **Keep the tab bar visible as people move through the app.** Hiding it makes people forget where they are. The exception is a modal covering it, since a modal is temporary and self-contained. [tab-bars] [talk: Explore navigation, 2022]
- **Use the appropriate number of tabs.** There is no fixed count in the current HIG; weigh the cost of extra tabs against how often people need each section; fewer is easier. [tab-bars]
- **Avoid overflow tabs.** When horizontal space limits visible tabs, the trailing tab becomes a "More" tab in iOS/iPadOS that is harder to reach and notice; limit situations where it appears. [tab-bars]
- **Don't disable or hide tab bar buttons, even when content is unavailable.** A changing set of tabs makes the interface feel unstable; if a section is empty, explain why. [tab-bars]
- **Never force a tab switch automatically.** Jumping people to another tab from within a view is jarring. [talk: Explore navigation, 2022]
- **Label every tab, in single words where possible.** Labels sit beneath the icon (compact) or beside it (regular). [tab-bars]
- **Use SF Symbols and prefer filled symbols in tab bars.** Pass the outline variant and the system picks the filled one in the tab bar; sidebars prefer outlined. [tab-bars] [talk: Elevate tab and sidebar, 2024] See `icons-symbols-imagery.md`.
- **Use a badge only for critical information.** A badge is a red oval with white text and a number or exclamation point; reserve it so it keeps its meaning. [tab-bars]
- **Avoid a tab label colour or accent similar to colourful content-layer backgrounds.** Prefer a monochrome tab bar there. [tab-bars] See `color.md`.
- **Give tabs concrete, descriptive names** such as Listen Now, Radio, Library (not generic nouns). [talk: Explore navigation, 2022]

**Platforms**
- **iOS** — Floating bar at the bottom on Liquid Glass. With an attached accessory (e.g. Music's MiniPlayer) the tab bar can minimise when scrolling down and the accessory moves inline; tapping a tab or scrolling to the top exits the minimised state. A search tab can sit at the trailing end. [tab-bars] Build: `TabBarMinimizeBehavior`, `UITabBarController.MinimizeBehavior`, `TabViewBottomAccessoryPlacement`. [tab-bars]
- **iPadOS** — The system shows the tab bar near the top. Choose a fixed tab bar (`tabBarOnly`) or one with a button that converts it to a sidebar (`sidebarAdaptable`). Prefer a tab bar for navigation; offer the sidebar conversion for more complex apps. [tab-bars]
- **iPadOS customization** — Let people pick frequently used items for the tab bar (Music lets people favourite a playlist into the bar). If customizable, aim for a default list of five or fewer to keep compact and regular consistent. Build: `TabViewCustomization`, `UITab.Placement`. [tab-bars]
- **macOS** — No additional considerations. **watchOS** — not supported. [tab-bars]
- **tvOS** — Highly customisable; translucent, only the selected tab opaque. Height 68 points, top edge 46 points from the top of the screen; neither can change. Live-viewing apps order tabs: live content, then cloud DVR/recorded, then other. [tab-bars]
- **visionOS** — Always vertical, floating fixed relative to the window's leading side; expands when looked at. Supply a symbol and a short label for each tab. A sidebar inside a tab may serve secondary navigation, but sidebar selection must not change the open tab. [tab-bars]

### Sidebar-adaptable tab bar (iPadOS 18+)
- **One control, two looks.** The tab bar can show as a sidebar; hiding the sidebar animates back into the tab bar. Tabs are the top-level sections; the sidebar can surface more sections of the same hierarchy. [talk: Elevate tab and sidebar, 2024]
- **Do not show a separate sidebar and tab bar side by side in one view; mirror the same top-level items in both.** [talk: Designed for iPad, 2020] (The adaptable style swaps one for the other rather than stacking them. [talk: Elevate tab and sidebar, 2024])
- **Build:** SwiftUI `Tab`, `tabViewStyle` set to `sidebarAdaptable`, `TabSection` for sidebar groups; UIKit `UITab`, `UITabGroup`, tab bar controller mode `tabSidebar`. Tabs appear in declared order in the tab bar; in the sidebar, sections sort after individual tabs. [talk: Elevate tab and sidebar, 2024]
- **Search tab:** SwiftUI search-role `Tab` or UIKit `UISearchTab` gets a default title, image and pinned placement at the trailing edge. [talk: Elevate tab and sidebar, 2024]
- **Customization sections:** fixed (important destinations, not customizable), customizable (rearrangeable, can take items dragged from the sidebar), pinned (e.g. search, always trailing). `sidebarOnly` keeps a tab out of the tab bar. [talk: Elevate tab and sidebar, 2024]
- **Persist customization:** SwiftUI `TabViewCustomization` with `AppStorage`, `customizationID` per tab, `customizationBehavior` and `defaultVisibility` modifiers; UIKit `allowsHiding`, `isHidden`, `preferredPlacement`, `allowsReordering`, `displayOrderIdentifiers`. [talk: Elevate tab and sidebar, 2024]
- **Tabs can be drop destinations** (add a photo to a collection by dropping on a sidebar item): `dropDestination` in SwiftUI. [talk: Elevate tab and sidebar, 2024]

## 5. Sidebars

**Use when** the app has a rich hierarchy or top-level collections (folders, playlists) and plenty of horizontal space. **Avoid when** space is limited or content should dominate: use a tab bar, or the adaptable style that offers both. [sidebars]

**Rules**
- **Show no more than two levels of hierarchy in a sidebar.** If the data is deeper, add a content list between the sidebar and the detail view (a 3-pane split view). Use succinct, descriptive group titles when you have two levels. [sidebars]
- **Group a long hierarchy with disclosure controls** to keep vertical space manageable. [sidebars]
- **Let people customize the contents when possible**, so they can order the areas that matter to them. [sidebars]
- **Consider letting people hide the sidebar** using the platform interaction they know (iPadOS edge swipe; macOS show/hide button or Show Sidebar / Hide Sidebar in the View menu). Avoid hiding it by default so it stays discoverable. [sidebars]
- **Consider familiar SF Symbols for items;** prefer a custom symbol over a bitmap if you need a custom icon. [sidebars]
- **Use sidebar icon colour deliberately.** Icons default to the app accent colour; on Mac people can change the system accent colour and expect sidebar icons to follow it. Fixed colours work sparingly to flag something (Mail's yellow VIP icon). [sidebars]
- **Extend rich content beneath the sidebar** (horizontal scroll, or a background extension effect that mirrors adjacent content under it) so the floating glass sidebar reads as a separate layer. Build: `backgroundExtensionEffect()`. [sidebars] See `liquid-glass.md`.
- **Sidebar for regular width only; in compact width use a tab bar or rows.** Put top-level destinations at the top of the sidebar, nest user content under collapsible headers, and put add buttons at the bottom of configurable sections. [talk: Designed for iPad, 2020]

**Platforms**
- **iOS/iPadOS** — Consider a tab bar first (more room for content). `sidebarAdaptable` lets you choose which appears at launch; both include a button to switch and respond to rotation and resizing. For a sidebar only, use `NavigationSplitView` or `UISplitViewController`. Outside SwiftUI use `UICollectionLayoutListConfiguration.Appearance.sidebar`. [sidebars]
- **macOS** — Row height, text and glyph size depend on the sidebar size (small, medium, large), set in code or by the person in General settings. Consider auto-hiding when the window narrows (Mail). Avoid critical information or actions at the bottom, since windows are often moved so the bottom edge is hidden. Build: `NSSplitViewController`. [sidebars]
- **visionOS** — Windows usually grow to fit a sidebar, so hiding is rarely needed; inside a tab, it handles secondary navigation. [sidebars]
- **tvOS** — no additional considerations. **watchOS** — not supported. [sidebars]

## 6. Split views

**Use when** the app shows multiple hierarchy levels at once and selecting in one pane fills the next. The usual case is a sidebar leading pane with optional secondary and tertiary panes. Rarely, panes hold supplementary tools around a canvas (Keynote's navigator, notes, inspector). [split-views]

**Rules**
- **Persistently highlight the current selection in every pane that leads to the detail view.** It keeps people oriented. [split-views]
- **Consider drag and drop between panes.** [split-views]
- **Prefer a split view in regular, not compact, environments.** In compact (iPhone portrait) panes wrap or truncate. [split-views]

**Platforms**
- **iPadOS** — Two vertical panes (Mail) or three (Keynote). Account for narrow, compact and intermediate window widths since windows resize fluidly; make navigation between panes logical at each width. Build: `NavigationSplitView`, `UISplitViewController`. [split-views]
- **macOS** — Panes can be arranged vertically, horizontally or both, with draggable dividers. Set sensible minimum and maximum pane sizes so the divider stays visible. Consider letting people hide a pane, and provide several ways to reveal it (toolbar button, menu command with a shortcut). Prefer the 1 pt thin divider style; use thicker only for a specific need. Build: `VSplitView`, `HSplitView`, `NSSplitView.DividerStyle`, `NSSplitViewController`. [split-views]
- **tvOS** — Good for filtering: category in primary pane, results in secondary. Default one third / two thirds; half-and-half is possible. Use one title above the whole split view. [split-views]
- **visionOS** — For supplementary information, prefer a split view over a new window. [split-views]
- **watchOS** — Shows either the list or a detail as a full-screen view. Show the most relevant detail on launch; multiple detail pages go in a vertical tab view. [split-views]

## 7. Hierarchical navigation (push)

- **Push to move between levels of the hierarchy.** Content gets more specific and options fewer as people drill in. [talk: Explore navigation, 2022]
- **Keep the tab bar anchored while pushing,** so people can switch hierarchies and keep per-tab state. [talk: Explore navigation, 2022]
- **Use a push wherever a disclosure chevron appears;** a chevron that triggers another transition breaks the mental model. In right-to-left languages the push direction flips. [talk: Explore navigation, 2022]
- **The back button shows the title of the screen you came from.** Use the standard Back (and Close) button with its standard symbol; don't use a text label saying *Back* or *Close*. A custom version must look and behave as people expect and be used consistently. [talk: Explore navigation, 2022] [toolbars]
- **Swipe-to-go-back and reachable controls matter on iPhone;** controls in the middle or bottom of the display are easier to reach. [designing-for-ios]
- **Titles.** Give each window or view a useful title; skip it where redundant (Notes doesn't title the open note). Don't title with the app name. Keep titles concise, under 15 characters. [toolbars]
- **Large titles (iOS).** Use a large title to stay oriented while scrolling; it shrinks to a standard title as people scroll and returns at the top. Build: `prefersLargeTitles`. [toolbars] (watchOS: large title on the first view only. [talk: watchOS 10 design, 2023])

## 8. Toolbars: where actions go

Toolbars hold the title, navigation controls and search, and actions on the current content. On iOS the navigation-specific toolbar is sometimes called a navigation bar. [toolbars] For glass appearance, grouping surfaces and scroll edge effects see `liquid-glass.md`.

**Placement map**

| Zone | Put here | Notes |
|---|---|---|
| Leading edge | Back / previous document, show-hide sidebar, then the view title; optionally a document menu (Duplicate, Rename, Move, Export) | Not customizable, so always available. [toolbars] |
| Center area | Common, useful controls; the title if not leading | Customizable on iPadOS/macOS; collapses into the system overflow menu. [toolbars] |
| Trailing edge | Important items that must stay visible, buttons that open inspectors, optional search field, the More menu, and the primary action (Done) | Remains visible at all sizes. [toolbars] |

**Rules**
- **Choose items deliberately; avoid overcrowding.** Define what moves to overflow as the toolbar narrows; the system adds the overflow menu on macOS/iPadOS, so don't add one manually and avoid layouts that overflow by default. [toolbars]
- **Add a More menu only for genuinely extra actions,** least important first; include all actions in the toolbar if possible. [toolbars]
- **Provide actions for the main tasks** (most frequent, or those on the most important objects). Prefer recognisable symbols to text, except for actions like *edit* that symbols don't represent well. [toolbars]
- **Prefer system symbols without borders;** the group container already shows the boundary. [toolbars]
- **Mark the key action (Done, Submit) with the `.prominent` style, and specify only one primary action, on the trailing side.** [toolbars]
- **Group by function and frequency, and aim for at most three groups.** Put navigation controls and critical actions (Done, Close, Save) in their own familiar, visually distinct sections. [toolbars]
- **Keep text-labelled actions separate from symbol actions** (insert fixed space; UIKit `UIBarButtonItem.SystemItem.fixedSpace`) so they don't read as one control. [toolbars]
- **Keep groupings and placement consistent across platforms.** [toolbars]
- **Reduce custom toolbar backgrounds and tints;** let the content layer inform colour, and use a scroll edge effect (`ScrollEdgeEffectStyle`) if the bar needs separating. Prefer standard components (corner radii concentric with the bar). [toolbars]
- **Consider hiding toolbars temporarily for a distraction-free mode,** with a reliable way to restore. [toolbars]
- **Keep primary actions visible; don't bury all actions in a menu.** Menus suit secondary actions, disambiguation, selection and navigation. [talk: pickers menus actions, 2020]

**Platforms**
- **iOS** — Only the most important items in the main bar; the rest in a More menu. [toolbars]
- **iPadOS** — A toolbar and a tab bar can share the top; toolbar items go to overflow if there is no room. Consider customization for apps with many or advanced items. [toolbars] [talk: Elevate tab and sidebar, 2024] In compact width toolbar buttons move to the bottom. [talk: Designed for iPad, 2020]
- **macOS** — see section 11. **visionOS** — System toolbar at the bottom of the window; avoid vertical toolbars (tab bars are vertical), avoid pull-down menus in it, and keep windows from shrinking below toolbar width. [toolbars]
- **watchOS** — Toolbar buttons in the top corners or bottom; a primary action placed in the scrolling content is revealed by scrolling up (`primaryAction`). Build: `topBarLeading`, `topBarTrailing`, `bottomBar`. [toolbars]

## 9. Search

Give search a primary position if it matters. Aim for one clearly identified place to search the whole app; add local search only where sections are distinct (Music's library filter). [searching]

**Where search lives**

| Platform / context | Placement | Choose when |
|---|---|---|
| iOS, tabbed app, global search | **Search tab** — *standard tab* (landing page with suggestions, categories) or *button appearance* (taps straight into the keyboard, returns to previous tab on exit) | Standard: exploratory content (Apple TV genres). Button: people know what they want (Phone). [search-fields] [talk: search, 2026] |
| iOS, search is a priority | **Bottom toolbar** (expanded field, or a button that animates into a field above the keyboard) | Preferred; most reachable. Needs a bottom toolbar with room. [search-fields] [talk: search, 2026] |
| iOS, bottom is taken or must defer to content | **Top toolbar** (button that animates into a field) | Wallet-style stacks, or a sheet at the bottom (Stocks). [search-fields] [talk: search, 2026] |
| iOS, scoped to one view | **Inline field** under the title/above the list; consider pinning it to the top toolbar on scroll | Location must clarify scope; several search fields (Music library). [search-fields] |
| iPadOS/macOS, split-view app | **Trailing side of the toolbar** | Search across columns while the selection stays visible (Mail, Notes, Voice Memos); results shown in the detail (Freeform). [search-fields] |
| iPadOS/macOS, filter navigation | **Top of the sidebar** | Filtering sidebar content, rich detail view (Settings). [search-fields] |
| iPadOS/macOS, discovery area | **Search item in sidebar/tab bar** | Browsing and search together (Music, TV). Focus the field on arrival, except iPad with only a virtual keyboard. [search-fields] |
| tvOS | Search screen: keyboard, scope bar, results grid | Provide popular/context suggestions, recents. [search-fields] |
| watchOS | Tap field → full-screen text input | [search-fields] |

**Rules**
- **Keep the field's core parts:** leading search icon, placeholder text, clear button, and on iOS a Cancel button while focused. Custom icons must closely resemble the symbols they replace. [talk: search, 2026]
- **Use placeholder text to say what can be searched** and reinforce scope; clearly show the current scope with placeholder, scope bar or title (Mail always names the mailbox). [search-fields] [searching]
- **Search as people type when possible,** so results refine continuously. [search-fields]
- **Show suggestions.** Recent searches before typing, predictive suggestions while typing. On iOS recents appear inline when the field is focused; on iPad/Mac in a menu when the field is in a toolbar or sidebar, or alongside content on a search tab. [search-fields] [talk: search, 2026]
- **Let people remove recents** (swipe on an item, clear button in the section header) and think about privacy before showing history. [talk: search, 2026] [searching]
- **Make predictive text visually distinct from typed text, and limit how many suggestions show,** so results stay front and centre. [talk: search, 2026]
- **Simplify results:** most relevant first; categorise if useful. [search-fields]
- **Start broad, then narrow.** Default to a broader scope; a *scope bar* filters clearly defined categories (all mailboxes vs current); *tokens* represent selectable, editable search terms or filters. Pair tokens with suggestions and visible filter UI, since they are less discoverable. [search-fields] [talk: search, 2026]
- **No-results state:** a content-unavailable view configured for search (symbol, title, subtitle) that echoes the query so typos are obvious; never a blank screen. [talk: search, 2026]
- **Keep iPad and Mac search as aligned as possible.** On iPad, fields resize fluidly with the window; in compact views place search where it's contextually useful (Notes and Mail put it above the content list). [search-fields]
- **Index content for Spotlight** with descriptive metadata, and prefer system open/save views, which include search. [searching]

**Build:** `searchable(text:placement:prompt:)`, `searchSuggestions(_:)` (SwiftUI); `UISearchBar`, `UISearchTextField`, `UISearchController` (UIKit); `NSSearchField` (AppKit). [search-fields] [searching]

**June 2026 terminology updates (snapshot).** The `tab-bars`, `search-fields` and `searching` pages were revised on 8 Jun 2026 ("updated terminology", plus refined guidance for search as a tab). In the current text, use: *search tab* with two styles, **standard tab** and **button appearance**; **scope bar** and **token**; **toolbar** (a navigation bar is "a navigation-specific toolbar"); **content layer**. The snapshot does not show what the earlier wording was, so treat these names as the current vocabulary; fetch the live page to check for further changes. [search-fields] [searching] [tab-bars]

**WWDC26 "Design intuitive search experiences" in short.** Ask two questions before placing search: how do people navigate, and what is the scope? Bottom toolbar is preferred on iOS; placement sets where the field animates when active; Search tab for global search in tabbed apps; inline field for section-scoped search; with more than two other toolbar items, search can begin as a button; the field adopts glass in a toolbar and standard styling in the scroll region. [talk: search, 2026]

## 10. Modality

Modality is a separate mode that blocks the parent view and needs an explicit dismissal. [modality]

**Use for:** critical information, confirming or changing a recent action, a narrowly scoped task that shouldn't lose context, immersive or concentrated work. **Avoid for:** content people will move in and out of frequently (push instead). [modality] [talk: Explore navigation, 2022]

| Need | Pattern |
|---|---|
| Critical info or a decision | **Alert**; never more than one at a time (it may overlay other modals). [modality] |
| Confirm a destructive action | Action sheet / confirmation, placed away from the delete control. [talk: pickers menus actions, 2020] |
| Non-destructive choice | Menu (no cancel item needed; tapping outside dismisses). [talk: pickers menus actions, 2020] |
| Distinct, simple task (create event, compose) | **Sheet**; **popover** on iPad/Mac; a separate window is also possible on iPadOS/macOS/visionOS. [modality] |
| Multi-step or in-depth task, media, camera | **Full-screen modal**. [modality] [talk: Explore navigation, 2022] |
| Temporary immersive viewing | Full-screen modal, or `going-full-screen` for non-modal full screen. [modality] |

**Rules**
- **Present modally only for a clear benefit** and keep the task simple, short and streamlined. [modality]
- **Don't build an app within the app.** Avoid hierarchies in a modal task; if subviews are needed, give a single path and no buttons that look like the dismiss button. [modality]
- **Always give an obvious exit,** following convention: iOS/iPadOS/watchOS: a button in the top toolbar or swipe down; macOS/tvOS: a button in the main content view. [modality]
- **Name the task** with a title (e.g. "New Itinerary"). [modality] [talk: Explore navigation, 2022]
- **Cancel on the left, preferred action on the right** in a bolder weight with a concise affirmative verb; keep it inactive until required fields are filled. If data was entered, confirm discarding with an alert or action sheet; if nothing was entered, Cancel just dismisses. [talk: Explore navigation, 2022] [modality]
- **Use a Close (X) only when there's minimal interaction and no text input,** e.g. reading an article; with input it's unclear whether changes apply. [talk: Explore navigation, 2022] [toolbars]
- **Confirm before closing if user-created content would be lost,** whether by gesture or button. [modality]
- **Dismiss one modal before presenting another;** limit modals over modals. [modality] [talk: Explore navigation, 2022]
- **iOS modals present from the bottom** and cover the tab bar. [talk: Explore navigation, 2022]
- **iPad: minimise modal interfaces and full-screen transitions;** keep rename, popovers and sheets in context. [designing-for-ipados] [talk: Designed for iPad, 2020]

## 11. macOS specifics

- **Menu bar is the command home.** Give access to all commands through it; every toolbar item must also be a menu command, because the toolbar can be customised or hidden. Not every menu command needs a toolbar item. [designing-for-macos] [toolbars] See `components-actions-presentation.md`.
- **Support shortcuts and keyboard-only work.** [designing-for-macos]
- **Window toolbar** sits in the window frame, below or integrated with the title bar; window titles can be inline with controls and items have no bezel. Let people customise it. [toolbars] [designing-for-macos]
- **Windows:** let people resize, hide, show and move; support full screen. Prefer more content in fewer nested levels, less modality. [designing-for-macos]
- **Touch on Mac (Oct 2026):** use larger tap targets and controls that expand on touch, while keeping control size and density the same so keyboard/pointer remain optimised. [designing-for-macos]
- **Path controls** show a file path (Finder's View > Show Path Bar). Two styles: *standard* (root disk, parents, selected item; hides middle names when too long) and *pop up* (like a pop-up button; menu lists root, parents, selection, plus Choose when editable). Place it in the window body, not in a toolbar or status bar. macOS only. Build: `NSPathControl`. [path-controls]
- **Tab views (`NSTabView`)**: tabbed control at the top of the content area, can be hidden if panes switch programmatically; inset it from window edges; use nouns in title-style capitalisation; avoid a pop-up button as the switcher (two clicks) and avoid more than six tabs. [tab-views]
- **Sidebar** sizes small/medium/large; avoid critical items at its bottom (section 5). [sidebars]

## 12. Mistakes

- A tab bar containing actions (Add, Share, Compose) instead of destinations. [tab-bars]
- Hiding the tab bar on push, or disabling tabs when empty, or auto-jumping tabs. [tab-bars] [talk: Explore navigation, 2022]
- A "Home" tab that duplicates features from other tabs; a first tab overloaded with everything. [talk: Explore navigation, 2022]
- Opaque or custom-tinted bars that fight Liquid Glass; see `liquid-glass.md`. [toolbars]
- A sidebar more than two levels deep; a sidebar shown in compact width. [sidebars] [talk: Designed for iPad, 2020]
- A split view on iPhone portrait; no selection highlight in the panes. [split-views]
- Text "Back" / "Close" labels, bordered symbol buttons, more than one prominent action, more than about three toolbar groups. [toolbars]
- Search hidden in a place whose position implies a different scope; blank no-results screens; no way to clear recents. [talk: search, 2026] [searching]
- Modal-in-modal-in-modal; X button on a form; missing Cancel; unconfirmed discard of typed data. [modality] [talk: Explore navigation, 2022]
- Mac app with commands only in the toolbar and none in the menu bar. [toolbars]
- Web ports that fake all of this with a hamburger menu and bottom action buttons: choose the container from section 2 instead. [judgment]
