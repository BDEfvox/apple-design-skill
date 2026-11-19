# Recipe app: Browse → Recipe Detail on iPhone, iPad and Mac — design spec

**Job:** Help someone find a recipe they want to cook, decide it's the one, and then cook from it (often at arm's length, with messy hands). This spec covers *find → decide* on all three devices, plus the entry point into cooking.
**Platforms / stack:** iPhone, iPad, Mac — SwiftUI multiplatform (not Catalyst), iOS / iPadOS / macOS 27 as the target.
**Surface:** utility (quiet chrome; the photography is the content).
**Sources:** Apple HIG snapshot of 19 Nov 2026 (`slug › heading`), WWDC talks as cited, Apple's API docs index for every API name. Anything tagged **[judgment]** is my reasoning, not an Apple rule.

---

## 0. Assumptions (I couldn't ask, so these are my defaults)

| # | Assumption | If wrong |
|---|---|---|
| A1 | SwiftUI multiplatform app. Standard `TabView`, `NavigationStack`, `NavigationSplitView`, toolbars. No Catalyst. | Section 7 gives the UIKit/AppKit equivalents by name where they exist; the structure doesn't change. |
| A2 | Deployment target is iOS/iPadOS/macOS 27 for the new surfaces. APIs marked **27** go behind `#available`, with a 26 fallback described alongside. | Drop the fallbacks. |
| A3 | The current iPhone app has a **separate search screen** (reached from a button or field). It is replaced by a Search tab (§2.2). Existing tabs keep their names: **Discover, Saved, Shopping List** on every device. | If Search is intentionally *not* a destination, use the bottom-toolbar placement in §2.2. |
| A4 | Saved has user-made **collections** (e.g. "Weeknight", "Baking"). If it doesn't, drop the sidebar "Collections" section (§3.1) and Saved becomes a plain list. | — |
| A5 | There is an existing brand accent colour. I don't know its value, so contrast numbers below use Apple's system blue as the stand-in (§8). | Re-run the contrast check with the real value. |
| A6 | A cooking mode exists or is planned. This spec only defines how you enter it and its exit (§5.7). | Hide the Start Cooking button until it exists. |

**Not covered:** Shopping List internals, Settings, onboarding, widgets, Apple Watch, Vision Pro. iPhone Duo is a heads-up only (§9).

---

## 1. Summary of decisions

1. **Same four destinations everywhere:** Discover, Saved, Shopping List, Search. `[tab-bars › Best practices]` and `Elevate your tab and sidebar experience in iPadOS (2024)`: keep the same tabs on iPhone and iPad.
2. **iPhone:** floating tab bar with the three tabs plus a **standard-style search tab** at the trailing end. Browse → detail is a **push** inside the tab; the tab bar stays.
3. **iPad:** the *same* `TabView`, `.sidebarAdaptable`, launching as a **sidebar** (we have collections). Discover is a full-width grid with push to detail. Only **Saved** gets a list + detail split view.
4. **Mac:** `NavigationSplitView` (sidebar → content → detail), a window toolbar with trailing search, and a **menu bar that holds every command**, including a Recipe menu.
5. **One `RecipeDetailView`** used by all three, adapting by *available size* (size class / `ViewThatFits`), never by device idiom. This is mandatory in iOS 27 because iPhone apps become resizable.
6. **Detail toolbar, same everywhere:** Back · Save · Share (pinned) · More. No prominent button in the toolbar; the main action is *Start Cooking*, inline in the content.
7. **Visual:** no custom bar backgrounds, no glass in the content layer, the food photo is the colour, one tint.

---

## 2. Structure

### 2.1 Information architecture

```
App
├─ Discover        browse: shelves + category grid  ─push→ Recipe Detail
├─ Saved           my recipes (+ collections)       ─push→ Recipe Detail   (iPad/Mac: split view)
├─ Shopping List   ingredients to buy
└─ Search          standard search tab               ─push→ Recipe Detail
```

- Tabs are **destinations only**. Nothing that acts (Add, Share, Compose) goes in the tab bar. `[tab-bars › Best practices]`
- Don't disable or hide a tab when it's empty; explain the emptiness instead (§6). `[tab-bars › Best practices]`
- Don't ever switch tabs for the user from within a view. `[talk: Explore navigation design for iOS (2022)]`
- Shopping List must not show a numeric badge for "items on list". Badges are for critical information only. `[tab-bars › Best practices]` **[judgment]** that a shopping count isn't critical.
- Recipes are reachable from three places (Discover, Saved, Search). That's duplicated *content*, which is fine; there is no duplicated *functionality*: Save and Add to Shopping List behave identically wherever the recipe appears. `[talk: Explore navigation design for iOS (2022)]`

### 2.2 Search: where it goes

**Decision:** Search is a **search tab, standard style** on iPhone and iPad (sidebar item on iPad), and the **trailing toolbar search field** on Mac.

| Device | Placement | Why |
|---|---|---|
| iPhone | `Tab(role: .search)` at the trailing end of the tab bar, **standard tab** style | Recipes are exploratory content. The live HIG says choose the standard tab "to provide suggestions, promote discovery, and encourage exploration" and that it opens a landing page with the field at the top, which is the Apple TV genres pattern. `[search-fields › Platform considerations › iOS › Search as a tab]` |
| iPad | Same search-role tab. In sidebar mode it appears as a sidebar item with the same landing page | Keeps iPad = iPhone destinations. `[search-fields › Platform considerations]` (discovery area → search item in sidebar or tab bar) |
| Mac | Trailing toolbar search field (`searchable` on the split view / `NSSearchToolbarItem`), ⌘F focuses it, plus a **Search** sidebar item that opens the same landing page | Mac convention for split-view apps; the sidebar item keeps the destination identical to iPad. `[search-fields › Platform considerations]` **[judgment]** that having both is right here. The field *is* the same query and results; this isn't two features. |

**What replaces the old search screen:** the standard search tab. Its landing page (before typing) shows: *Recent searches* (deletable), *Browse by* (cuisine, diet, time), and *Popular this week*. This is the old screen's job, done by the system container.

Behaviour rules (all tabs/devices):
- Placeholder: **"Recipes, ingredients, cuisines"**. It states what's searchable. `[search-fields › Best practices]`
- Search as people type. `[search-fields › Best practices]`
- Default scope **All Recipes**; a scope bar offers **All Recipes · Saved**. Start broad, then narrow. `[search-fields › Scope bars and tokens]`
- Filters (Diet, Max Time, Has Ingredient) as **tokens**, *paired with* a visible Filters button and suggestions, since tokens are hard to discover. `[search-fields › Scope bars and tokens]`
- Predictive suggestions look different from typed text; show only a few. `[talk: Design intuitive search experiences (2026)]`
- Results use the same recipe card as Discover and push to the same detail view *inside the Search tab*; Back returns to the results with the query intact. **[judgment]**
- Don't add an inline search field to Discover. A field pinned under the Discover title is the pre-2025 pattern. `[search-fields › Platform considerations › iOS]`

> **Alternative if Search shouldn't be a tab (A3):** put it in the *bottom* toolbar of Discover (the preferred non-tab placement on iOS), starting as a button when the toolbar has more than two other items. `[search-fields › Platform considerations]` `[talk: Design intuitive search experiences (2026)]` Not recommended here: it makes search specific to Discover, but users expect to search their Saved recipes too.

### 2.3 The prominent tab question (iOS 27) — decision and open item

iOS 27 lets one tab be **prominent**, staying visible at the bottom trailing edge when the tab bar collapses on scroll (`TabRole.prominent` in SwiftUI). The talk's own example is a shopping-cart tab, which makes *Shopping List* the obvious candidate. `[talk: What's new in SwiftUI (2026)]`

**But the search tab also lives at the trailing end, and I found no Apple guidance on how the two coexist.** So:

- **Decision for v1:** *don't* make Shopping List prominent. Search tab stays trailing. Shopping List is a normal tab.
- **To prototype on an iOS 27 build before committing:** Shopping List as prominent tab. Questions to answer: does it collide with the search tab when the bar collapses? Does it help (shopping while cooking) or just add noise? **[judgment]**; marked as an option, not a recommendation.
- If you do ship it, reserve it for exactly one destination. `[talk: What's new in SwiftUI (2026)]`

### 2.4 Tab bar behaviour on iPhone

- Floating Liquid Glass tab bar, standard. No custom background, tint or border. `[tab-bars › iOS]` `[talk: Communicate your brand identity on iOS (2026)]`
- Minimize on scroll down in Discover, Saved, and Search results (`tabBarMinimizeBehavior(.onScrollDown)`). Tapping a tab or scrolling to the top restores it. `[tab-bars › iOS]` Long lists of photos benefit from the space.
- **Keep the bar visible while pushing to the recipe** (minimized is still visible). The exception is the Cooking Mode modal. `[tab-bars › Best practices]`
- Tab icons: SF Symbols, outline variants passed in (the system fills them in the tab bar). Labels: one word each. `[tab-bars › Best practices]`

| Tab | Label | Symbol (check in the SF Symbols app) |
|---|---|---|
| Discover | Discover | `sparkles` or `fork.knife` **[judgment]** |
| Saved | Saved | `bookmark` |
| Shopping List | Shopping List (two words is acceptable; "List" alone is ambiguous) | `cart` or `checklist` |
| Search | system default | system default for search role |

---

## 3. Per-device navigation

### 3.1 iPhone (compact width)

```
 DISCOVER (compact)                       RECIPE DETAIL (pushed)
┌────────────────────────────┐          ┌────────────────────────────┐
│ ◉  Discover            (   │          │ ‹ Discover   (🔖)(⇪)(⋯)    │  ← back, then Save+Share group, More
│                            │          │ ┌────────────────────────┐ │
│ Tonight                    │          │ │                        │ │  ← hero photo, full-bleed,
│ ┌────────┐ ┌────────┐ ›    │          │ │       HERO PHOTO       │ │    scrolls under the bar
│ │ photo  │ │ photo  │      │          │ │                        │ │
│ │ Title  │ │ Title  │      │          │ └────────────────────────┘ │
│ │ 25 min │ │ 40 min │      │          │ Miso Aubergine Rice Bowl   │  ← title is OUTSIDE the photo
│ └────────┘ └────────┘      │  card    │ ⏱ 25 min · 🍽 4 · Easy      │  ← meta (icon + text, no colour-only)
│                            │  tap ──► │ [   Start Cooking   ]      │  ← the one prominent button
│ Quick weeknight            │          │ Ingredients  (– 4 +)  Add All│
│ …grid…                     │          │  ☐ 2 aubergines            │
│                            │          │  ☐ 3 tbsp white miso       │
│ ┌ Discover·Saved·Shopping List┐│          │ Method                     │
│ └─────────── 🔍 ───────────┘│          │  1  Heat the oven…         │
└────────────────────────────┘          └────────────────────────────┘
   Tab bar floats (glass); search tab trailing          Tab bar still there (minimizes on scroll)
```

- `NavigationStack` per tab (each tab keeps its own stack state). Push on card tap; swipe from the leading edge goes back; Back button shows the title of the previous screen ("Discover"). `[talk: Explore navigation design for iOS (2022)]` `[toolbars › Titles]`
- **Large title** on Discover and Saved ("Discover", "Saved"); inline title on the detail view (the recipe name is the content heading, not a nav title). `[toolbars › Titles]` Keep nav titles short (<15 characters); never the app name.
- Cooking Mode and "Add to Collection…" are the only modals; both present from the bottom and cover the tab bar. `[modality]`

### 3.2 iPad (regular width, resizable window)

Same `TabView` with `.tabViewStyle(.sidebarAdaptable)`. **Launch as a sidebar**, since we have collections and a Collections section is the exact "rich hierarchy" case. People can switch to the top tab bar with the built-in button. `[sidebars › iOS, iPadOS]` `[tab-bars › iPadOS]`

> HIG says to consider a tab bar first on iPad because it gives content more room. We choose a sidebar because of collections (A4). If A4 is false, launch as the tab bar. `[sidebars › iOS, iPadOS]`

```
 SIDEBAR MODE, Discover (regular width, full-width grid)
┌───────────────┬──────────────────────────────────────────────────────┐
│ ◧             │  Discover                              (🔍 in sidebar)│
│ ▸ Discover  ● │  ┌───────────┐ ┌───────────┐ ┌───────────┐ ┌────────┐│
│ ▸ Saved       │  │  photo    │ │  photo    │ │  photo    │ │ photo  ││
│ ▸ Shopping    │  │  Title    │ │  Title    │ │  Title    │ │ Title  ││
│   List        │  └───────────┘ └───────────┘ └───────────┘ └────────┘│
│ ▸ Search      │       …adaptive grid (columns = f(width))…            │
│               │       hero shelf photo extends UNDER the sidebar      │
│ Collections ▾ │                                                       │
│   Weeknight   │  card tap = PUSH (detail replaces grid; Back button)  │
│   Baking      │                                                       │
└───────────────┴──────────────────────────────────────────────────────┘

 SAVED (list + detail split view inside the tab)
┌───────────────┬─────────────────┬──────────────────────────────────┐
│ sidebar       │ Saved   (Weeknight)│  RECIPE DETAIL                 │
│ ▸ Saved    ●  │ ▪ Miso Aubergine ◀ │  toolbar: ‹  …   (🔖)(⇪)(⋯)    │
│ Collections   │   Chicken Pot Pie  │  (regular layout: §5.3)       │
│   Weeknight ● │   Lemon Tart       │                               │
└───────────────┴─────────────────┴──────────────────────────────────┘
   selection highlighted in EVERY pane that leads to the detail
```

Rules:
- **Sidebar content:** top-level destinations first (Discover, Saved, Shopping List, Search), then a collapsible **Collections** header with the user's collections. That is **two levels maximum**. `[sidebars › Best practices]` `[talk: Designed for iPad (2020)]`
  - Let people reorder/hide the sidebar contents: `TabViewCustomization`, collections are `TabSection` items. `[sidebars › Best practices]` `[tab-bars › iPadOS]`
  - Sidebar icons: outline symbols (the tab bar fills them). Icons use the app accent; don't hard-colour them. `[sidebars › Best practices]`
  - Adding a collection: a **+** in the Collections header, plus a menu command (§3.3). Not a floating button, not a tab.
- **Discover is a grid → push, not a split view.** A photo grid squeezed into a middle column wastes the photography; browsing and reading are different tasks here. **[judgment]** Detail uses the full content width (§5.3).
- **Saved is a split view** (list or collection → detail): people compare and hop between a handful of recipes, so persistent list + detail pays for itself. `[split-views]` `[talk: Explore navigation design for iOS (2022)]` (frequent back-and-forth → don't make people dismiss each time)
  - Persistently highlight the selected row. `[split-views › Best practices]`
  - When nothing is selected, the detail pane shows a `ContentUnavailableView`: "Select a Recipe".
- **Width changes must be graceful.** Windows resize fluidly and the app can't know the multitasking mode. `[multitasking]` `[windows]`
  - Wide: sidebar + grid / list + detail.
  - Medium: sidebar auto-collapses (swipe to reveal); Saved shows list + detail.
  - Compact (Slide Over, narrow Stage Manager window): behaves like iPhone: tab bar, `NavigationStack`, push. Saved becomes a list that pushes detail. **A sidebar is only shown in regular width.** `[split-views]` `[talk: Designed for iPad (2020)]`
  - Resizing doesn't permanently change the layout; it reverts when space returns. `[talk: Elevate the design of your iPad app (2025)]`
- **Toolbar position:** at compact width, toolbar items move toward the bottom; on regular width they stay at the top beside the tab bar. Window controls sit at the toolbar's leading edge in windowed mode, so don't hard-place buttons there. `[windows]` `[talk: Elevate the design of your iPad app (2025)]`
- **Menu bar (iPadOS):** same Recipe menu as Mac (§3.3), hidden until revealed. Every command must also be reachable from the UI. `[the-menu-bar › Platform considerations › iPadOS]`
- **Keyboard & pointer:** Tab / arrow-key focus across sidebar, grid and list; pointer highlight on bar buttons, lift on cards. `[focus-and-selection]` `[pointing-devices]`
- **Open in New Window** on the recipe context menu (`OpenWindowAction`): cooks put a recipe in one window and the shopping list in another. `[windows › Best practices]`

### 3.3 Mac

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ ● ● ●  ◧  ‹ ›   Miso Aubergine Rice Bowl      (🔖)(⇪)(＋List)(⋯)  [🔍 Search]│  ← window toolbar
├──────────────┬───────────────────────┬──────────────────────────────────────┤
│ Discover   ● │ Saved · Weeknight     │   HERO (extends under glass sidebar) │
│ Saved        │ ▪ Miso Aubergine ◀    │                                      │
│ Shopping List│   Chicken Pot Pie     │   Miso Aubergine Rice Bowl           │
│ Search       │   Lemon Tart          │   25 min · Serves 4 · Easy           │
│              │                       │   [ Start Cooking ]                  │
│ Collections ▾│                       │   Ingredients │ Method               │
│  Weeknight   │                       │   (sticky)    │ 1 … 2 … 3 …          │
│  Baking      │                       │                                      │
└──────────────┴───────────────────────┴──────────────────────────────────────┘
 Sidebar: 13 pt rows, sizes follow System Settings > General.  Nothing critical at the bottom edge.
```

- **Container:** `NavigationSplitView`. Sidebar (destinations + Collections) → content (recipe list/grid for the selected destination) → detail. Discover shows its grid in the *content* column and detail in the third column; the content column is resizable (min/max set so the divider stays visible) and the user can hide it. `[split-views › macOS]`
  - This differs from iPad's push on Discover on purpose: Mac windows are wide, density is higher, and the persistent list costs nothing. **[judgment]** Keep the recipe card/row component shared.
- **Tab bars become sidebar items** and the top-level tabs are listed in the **View** menu. `[mac-catalyst › Integrate the Mac experience]` (Navigation)
- **Toolbar** (in the window frame, items borderless):

  | Zone | Items |
  |---|---|
  | Leading | Show/Hide Sidebar (system), Back/Forward (system), title |
  | Trailing | Save · Share · Add to Shopping List · More (⋯) · **Search field** |

  Search is last, and collapses to a button in narrow windows. `[search-fields › Platform considerations]` `[toolbars › macOS]`
- **Sidebar:** never put "New Collection" or other key controls at the bottom (windows get moved so the bottom edge hides). Put **+** in the Collections section header. Let the sidebar auto-collapse when the window narrows. `[sidebars › macOS]` `[windows]`
- **Menu bar = the command home.** Every toolbar item is also a menu command. Menu icons are hidden by default on Mac in this cycle, so the *text* must carry the meaning. `[toolbars]` `[the-menu-bar]` `[talk: What's new in SwiftUI (2026)]`

  | Menu | Item | Shortcut | Notes |
  |---|---|---|---|
  | File | New Collection… | ⇧⌘N | Ellipsis because it asks for a name |
  | File | Open Recipe in New Window | ⌥⌘O | Enabled when a recipe is selected |
  | File | Print Recipe… | ⌘P | Standard |
  | Edit | Find… (focuses toolbar search) | ⌘F | Standard Find placement |
  | View | Show/Hide Sidebar · Customize Toolbar… · section items (Discover ⌘1, Saved ⌘2, Shopping List ⌘3, Search ⌘4) | ⌘1–4 | One item per top-level destination `[the-menu-bar]` (View) |
  | **Recipe** (app-specific, between View and Window) | Save Recipe / Remove from Saved | ⌘D | Title reflects state, like Show/Hide. ⌘S is avoided because it means "save the document" **[judgment]** |
  | Recipe | Add Ingredients to Shopping List | ⇧⌘L | |
  | Recipe | Start Cooking | ⌥⌘C | |
  | Recipe | Share… | ⇧⌘E **[judgment]** | |
  | Recipe | Make Text Bigger / Smaller | ⌘+ / ⌘− | macOS has no Dynamic Type; this gives people a way to scale recipe text. **[judgment]** |
  | Window | Standard | | |

  Disable, never hide, items that don't apply. Use standard shortcuts for standard items. `[the-menu-bar]`
- **Density:** body 13 pt, minimum 10 pt; standard control sizes. Do **not** inflate controls for touch. `[typography]` `[designing-for-macos]` `[gestures]`
- **Inspector, not popover:** put *Nutrition* and *My Notes* in a trailing inspector (`inspector(isPresented:content:)`), toggled by an Info toolbar button / menu item. At compact width the same content becomes a sheet automatically. `[mac-catalyst › Integrate the Mac experience]`; `inspector(isPresented:content:)` is in Apple's SwiftUI docs
  - Optional for v1. If you skip it, nutrition and notes stay as inline sections of the detail.
- **Touch on Mac (28 Oct 2026):**
  - Keep layout and sizes the same; enlarge *tap targets*, not controls. `[gestures]` `[designing-for-macos]`
  - **Recipe cards have a hover-revealed Save button?** Then it needs a touch path. Give the same actions (Save, Add to Shopping List, Share, Open in New Window) in the **context menu** (touch-and-hold / right-click) and don't make the hidden button permanently visible just for touch. On tap, reveal only that card's hidden control. `[pointing-devices › Platform considerations › macOS › Touch support for hidden controls]` (28 Oct 2026)
  - The ingredient checkbox and servings stepper must work by touch *and* keyboard (Space toggles, ⌥-arrows adjust). Steppers expand on touch by themselves. `[gestures]`
- **Windows:** resizable with a sensible minimum (sidebar + detail must still fit), restore on relaunch, "window" not "scene" in UI text. Recipe detail can open in its own window (an auxiliary window with a way to close it). `[windows]`

---

## 4. Toolbar: what it contains and how it behaves

### 4.1 Recipe detail toolbar (same groupings on all platforms; different APIs on Mac)

`[toolbars › Best practices]`: "Keep groupings and placement consistent across platforms."

| Slot | Item | Visibility priority | Notes |
|---|---|---|---|
| Leading | **Back** (system; shows previous title) | — | Not customizable, always available. Standard symbol only. |
| Trailing group 1 | **Save** (toggle, `bookmark` / `bookmark.fill`) | High | Accessibility label "Save Recipe" / "Remove from Saved". Symbol only, no border. |
| Trailing group 1 | **Add to Shopping List** (`cart.badge.plus`) | Medium (Mac, iPad regular) | On iPhone it lives in More *and* in the Ingredients header (§5.2) |
| Trailing, **pinned** | **Share** (`ShareLink`) | Pinned | The one indispensable action, placed with `topBarPinnedTrailing` (**27**, iOS/iPadOS only; on Mac see below). It must survive any narrowing. |
| Trailing | **More** (⋯) | Overflow | Add to Collection…, Open in New Window (iPad/Mac), Print…, Report a Problem |

Rules applied:
- **At most three groups; one prominent action.** Here we use *zero* prominent toolbar buttons. The prominent style is intended for the "Done / Submit" kind of action, and a recipe screen has none. The primary action is **Start Cooking**, an inline content button (§5.2). **[judgment]** (HIG: "Mark the key action (Done, Submit) with the `.prominent` style, and specify only one primary action, on the trailing side." `[toolbars › Best practices]`) If testing shows *Add to Shopping List* is the more frequent action, make *that* the single trailing prominent item and keep Start Cooking inline but secondary. **Never both.**
- **Symbols over text** for common actions; no custom bordered buttons. Group borders come from the system. `[toolbars › Best practices]`
- **Overflow is a designed behaviour in 27, not an accident.** iPhone apps resize, so toolbars shrink. Assign `visibilityPriority(.high)` to Save; the rest go to `ToolbarOverflowMenu` in priority order; Share is pinned (iOS/iPadOS). Don't add a manual ellipsis menu and don't design a layout that overflows by default. `[toolbars › Best practices]` `[talk: What's new in SwiftUI (2026)]`
- **Fallback for 26:** `ToolbarItemGroup` with Save + Share visible, everything else in a hand-built More menu.
- **Mac uses different placements for the same layout.** In Apple's docs, `topBarPinnedTrailing` and `ToolbarOverflowMenu` are listed for iOS 27 only (no macOS), while `visibilityPriority(_:)` is listed from macOS 26.1 and `toolbarMinimizationBehavior(_:for:)` from macOS 27. So on Mac: put Save, Add to Shopping List, Share and More in a standard trailing placement (e.g. `ToolbarItemPlacement.primaryAction`), use `visibilityPriority` to say what stays, and let the system add the overflow menu (HIG: on macOS/iPadOS don't add one manually). Menu-bar parity (§3.3) means nothing is lost when an item overflows. `[toolbars › Best practices]`
- **Navigation bar minimization:** *off* on the detail view. Save/Share must stay reachable on a long recipe, and the hero already collapses into the title. **[judgment]** Allowed (`toolbarMinimizationBehavior(.onScrollDown, for: .navigationBar)`, **27**) on the Discover and Saved lists, together with tab-bar minimization, where nothing is lost by hiding the bar.
- **Scroll edge effect:** one per view, only where the bar floats over scrolling content. Use the default soft style on iOS/iPadOS; macOS automatically goes hard when free-floating title text is present. **No hairlines, no bar backgrounds.** `[scroll-views]` `[talk: Modernize your AppKit app (2026)]`
- **Keep bar tint to zero** except the accent on the *selected* state (Saved when on). Don't tint every button. `[toolbars]` `[talk: Meet Liquid Glass (2025)]`

### 4.2 Discover / Saved toolbars

| Screen | Leading | Trailing |
|---|---|---|
| Discover (iPhone) | Large title | *(none required)*: search is a tab. Optional: Filter menu (`line.3.horizontal.decrease`) if Discover has filters |
| Saved (iPhone) | Large title | Sort/Filter menu; Select (when multi-select exists) |
| Saved (iPad/Mac) | Sidebar toggle (system) | Sort menu; search on Mac |

Keep them sparse. Fewer controls is the iPhone default. `[designing-for-ios]`

---

## 5. Recipe detail: components and adaptation

### 5.1 One view, three layouts (by available width, not by device)

| Environment | Layout | Where |
|---|---|---|
| **Narrow** (pane under ~600 pt **[judgment]**) | One column: hero → title/meta → Start Cooking → Ingredients → Method → Nutrition/Notes | iPhone portrait; iPad Slide Over; the detail pane of iPad Saved split view in a small window; a narrow Mac detail column |
| **Wide** (pane ≥ ~600 pt **[judgment]**) | Hero (full width of the detail pane) → title/meta → two columns below: **Ingredients** (leading, sticky) · **Method** (trailing) | iPad Discover push (full width); iPad landscape detail pane; wide Mac detail column |
| **Accessibility text sizes** | Always one column, whatever the width | Any |

**The layout switches on the *detail pane's measured width*, not on the window or the device.** In Saved's split view on iPad and in the three-column Mac window, the detail column is much narrower than the window, so a window-level size class would cram Ingredients | Method into a pane that can't hold them. Measure the pane (`onGeometryChange`) or let `ViewThatFits` choose between the one- and two-column arrangements. The 600 pt threshold is my starting value: set it from real ingredient and step lengths. The names "narrow" and "wide" describe outcomes, not inputs.

- Use available space (`ViewThatFits`, `onGeometryChange`; `horizontalSizeClass` is available on macOS too, but it reports the window, not the pane), **never** `userInterfaceIdiom` or orientation. iPhone apps are resizable in iOS 27. `[layout]` `[talk: Modernize your UIKit app (2026)]` Also: scene lifecycle is mandatory with the latest SDKs. `[talk: Modernize your UIKit app (2026)]`
- Test iPhone landscape and a narrow iPad window as different sizes of the *same* layout, not as different screens. `[layout › Adaptability › Size classes]`

### 5.2 Compact layout (iPhone) — component map

| Region | Component | Notes |
|---|---|---|
| Hero photo | Full-bleed `Image` in the content layer; scrolls beneath the nav bar | **No glass on the image.** Soft scroll edge effect keeps the floating buttons legible over any photo. `[scroll-views › Scroll edge effects]` Aspect 4:3 or 3:2; min height ~ 1/3 of the screen |
| Title | `Text` styled `.title2` (bold); **below** the photo | Not over the photo: contrast over arbitrary photography can't be guaranteed. **[judgment]** |
| Meta row | `Label`s: time, servings, difficulty | Icon *and* text. Never colour-only for "Vegetarian" etc. (§8) |
| **Start Cooking** | Standard button, `.borderedProminent`, full-width capsule | The one prominent control on screen. It's in the content layer, so it uses a tinted fill, **not** glass. `[buttons › Style]` `[materials › Liquid Glass]` |
| Ingredients header | "Ingredients" · servings stepper · **Add All to Shopping List** (text button) | Servings stepper ≥ 44 × 44 pt hit regions |
| Ingredient rows | `Toggle` row (check circle) + quantity + name | Row height ≥ 44 pt. Checking = "I have it" (local only). Per-ingredient add via swipe action **plus** a menu route; never swipe-only. `[designing-for-ios]` |
| Method | Numbered steps; step text `.body` | 17 pt default; scales with Dynamic Type |
| Nutrition / Notes | Collapsible sections (disclosure) | Inspector on iPad/Mac (§3.3) |

**Add to Shopping List feedback:** the button changes in place to "Added to Shopping List ✓" and stays that way; tapping it again removes. Provide Undo (Edit > Undo "Add to Shopping List" on iPad/Mac; shake or the three-finger gesture on iPhone). No alert, no confirmation, because it isn't destructive. `[undo-and-redo › Best practices]` Do not jump to the Shopping List tab.

### 5.3 Regular layout (iPad / Mac)

```
┌───────────────────────── detail pane ─────────────────────────────┐
│ ┌──────────────────────────────────────────────────────────────┐ │
│ │                        HERO PHOTO                            │ │  ← backgroundExtensionEffect():
│ │      (extends beneath the floating sidebar)                  │ │    photo mirrors/blurs under glass
│ └──────────────────────────────────────────────────────────────┘ │
│  Miso Aubergine Rice Bowl                       ← text is a SIBLING,
│  ⏱ 25 min · 🍽 Serves 4 · Easy        [ Start Cooking ]              not inside the extended view
│ ┌ Ingredients (sticky) ┐  ┌ Method ────────────────────────────┐ │
│ │ Serves  – 4 +        │  │ 1  Heat the oven to 220°C…         │ │
│ │ ☐ 2 aubergines       │  │ 2  Whisk the miso…                 │ │
│ │ ☐ 3 tbsp white miso  │  │ 3  …                               │ │
│ │ [Add All to List]    │  │                                    │ │
│ └──────────────────────┘  └────────────────────────────────────┘ │
└───────────────────────────────────────────────────────────────────┘
```

- **Hero** uses `backgroundExtensionEffect()` so the photo appears to continue under the glass sidebar. Title, meta and buttons are laid over/after it as **siblings, not children**, or they distort. Don't extend ordinary scrolling sections. `[sidebars › Best practices]`
- **Ingredients are sticky** (pinned while Method scrolls) so people can check quantities while reading steps. Needs a defined max height; if the ingredient list is taller than the viewport (e.g. 30 items), it scrolls internally. **[judgment]**
- **Column widths:** Method gets the wider column; limit line length for readability (~65–75 characters). **[judgment]**
- **Distance:** an iPad on a kitchen stand is read from 2–3 ft. Recipe text uses `.body` at minimum; offer a "Larger Recipe Text" option in-app (Mac: ⌘+). **[judgment]**
- **Corners:** cards, the hero (when inset) and any grouped sections use **concentric** corners: inner radius = outer radius − padding. Standalone capsule buttons stay capsules. On iPad/Mac the hero's top corners align with the window edge. `[talk: Get to know the new design system (2025)]` Don't invent radii.
- **Mac specifics:** body 13 pt; the context menu on every ingredient (Copy, Add to Shopping List); text selectable (people copy ingredients). `[designing-for-macos]`

### 5.4 Browse card (Discover / Saved / Search) — shared component

| Part | Spec |
|---|---|
| Photo | Fills the card, concentric corners to the card |
| Title | `.headline`, up to 2 lines, truncates at tail |
| Meta | Time · difficulty, `.subheadline`, secondary label colour |
| Saved state | `bookmark.fill` with VoiceOver value "Saved". Never a heart/colour change alone |
| Actions | Context menu: Save / Remove, Add to Shopping List, Share, Open in New Window (iPad/Mac) |
| Hit region | Whole card ≥ 44 × 44 pt (it's far larger); the Save control inside it is also ≥ 44 × 44 pt |

Cards are **content**, so they don't get Liquid Glass. A Save button laid over the photo, if kept, is a *control* and may use a small glass circle; keep it to that one control. `[materials › Liquid Glass]`

### 5.5 Transitions

- Card → detail: hero **zoom transition** (`matchedTransitionSource` on the card, `navigationTransition(.zoom)` on the destination). Interruptible: the user can drag it back mid-flight. Used on iPhone and iPad push. **[judgment]** that the zoom is the right choice here (confirm the exact modifier signatures in Apple's documentation when implementing).
- Reduce Motion: replace the zoom with a cross-fade. `[accessibility]`
- Mac: standard list selection, no custom transition.

### 5.6 Selection and state restoration

- iPhone: each tab keeps its own stack. Switching tabs and back returns to the same recipe.
- iPad/Mac: remember the selected sidebar item, selected recipe and scroll position per window; restore windows on relaunch. `[windows]` `[talk: Modernize your AppKit app (2026)]`

### 5.7 Start Cooking (entry only)

- Opens **Cooking Mode** as a full-screen modal (covers the tab bar). **[judgment]**: step-by-step, large type, screen kept awake.
- Exit: a **Close (X)** at the leading top toolbar. Cooking mode is read-mostly with no text input, so Close is allowed. `[modality]` `[toolbars]` Swipe down also dismisses. No "are you sure" unless a timer is running, in which case the timer keeps running in a Live Activity (out of scope).
- On Mac: opens in its own window, or enters full screen via the green button. Never force full screen. `[going-full-screen]`

---

## 6. States

| State | Where | What it shows |
|---|---|---|
| **Loading (first load)** | Discover, Search results | Redacted placeholder cards (same layout, `redacted(reason: .placeholder)`) so nothing jumps; no spinner-only screens |
| **Loading (detail)** | Recipe Detail | Title and meta first (from the card, instant), hero fades in. Images carry a dominant-colour placeholder. |
| **Empty: Saved** | Saved | `ContentUnavailableView`: symbol `bookmark`; title **"No Saved Recipes"**; description **"Tap the bookmark on any recipe to keep it here."**; button **"Browse Recipes"** (user-initiated, so allowed to switch to Discover) |
| **Empty: Collection** | Saved > collection | **"Nothing in Weeknight Yet"**; "Add recipes from Saved or Discover." |
| **Empty: Shopping List** | Shopping List | **"Your List Is Empty"**; "Add ingredients from any recipe."; button **"Browse Recipes"** |
| **Search: before typing** | Search tab landing | Recent searches (swipe to delete + Clear in header), Browse by…, Popular. If recents are disabled or none exist, omit the section; never show a blank page |
| **Search: no results** | Search | `ContentUnavailableView.search` echoing the query: **"No Results for "aubergne""**, **"Check the spelling or try a different ingredient."** The echo makes typos obvious. `[talk: Design intuitive search experiences (2026)]` |
| **Offline** | Discover, Search | Banner-free: Discover shows cached shelves with a quiet "Offline" status line; images fall back to placeholders; Search says **"You're Offline"** with **"Showing your saved recipes."** and auto-scopes to Saved. Saved and its recipe details always work offline. |
| **Error (load failed)** | Any list | `ContentUnavailableView`: **"Couldn't Load Recipes"**, **"Check your connection and try again."**, button **"Try Again"** |
| **Error (recipe removed)** | Detail opened from Saved | **"Recipe No Longer Available"**; keep the cached copy readable, and offer **"Remove from Saved"** |
| **Very long content** | Detail | 40-ingredient list scrolls; title wraps up to 4 lines before truncation; the sticky ingredient column caps its height |
| **Localized / RTL** | Everywhere | Push direction and layouts mirror; units (g/cups) via `Measurement` formatting; test German-length strings |
| **First run** | Discover | No tour. Discover is itself the introduction. Ask for notification or location permission only at the moment it's needed. `[design-principles › Responsibility]` |

---

## 7. Implementation map

Names marked ✓ were looked up in Apple's documentation index; availability shown for the 27-cycle APIs comes from the same index. Names marked ○ come from the WWDC talks or HIG pages and **must be confirmed in Xcode** before you rely on them (`Tab(role:)`, `UITab`, `UITabGroup`, `NSSplitViewController`, `UIBackgroundExtensionView`, `navigationItem.navigationBarMinimization`, `prominentTabIdentifier`, `preferredImageVisibility`). `(27)` = new in this cycle, gate with `#available`.

Availability, per Apple's docs: `topBarPinnedTrailing` iOS 27 (no macOS); `ToolbarOverflowMenu` iOS 27 (no macOS); `visibilityPriority(_:)` iOS 27 / macOS 26.1; `toolbarMinimizationBehavior(_:for:)` iOS 27 / macOS 27; `TabRole.prominent` iOS 27 / macOS 27; `backgroundExtensionEffect()` iOS 26 / macOS 26; `tabBarMinimizeBehavior(_:)` iOS 26 / macOS 26; `inspector(isPresented:content:)` iOS 17 / macOS 14.

| Need | SwiftUI | UIKit / AppKit equivalent | Note |
|---|---|---|---|
| Tabs ↔ sidebar | `TabView` + `.tabViewStyle(.sidebarAdaptable)`; `TabViewCustomization`; `TabSection` | `UITabBarController` + `UITab` / `UITabGroup`; `NSSplitViewController` on Mac | |
| Search tab | `Tab(role: .search)`; `searchable(text:placement:prompt:)` | `UISearchTab` / `UISearchController`; `NSSearchToolbarItem` | `searchToolbarBehavior(_:)` exists for the minimised form, not needed for the standard tab |
| Tab bar minimize | `tabBarMinimizeBehavior(.onScrollDown)` | `UITabBarController.MinimizeBehavior` | |
| Prominent tab (27, **not adopted v1**) | `TabRole.prominent` | `prominentTabIdentifier` | See §2.3 |
| Browse → detail | `NavigationStack` (iPhone, iPad Discover); `NavigationSplitView` (Saved, Mac) | `UISplitViewController`; `NSSplitViewController` | |
| Toolbar priority (27) | iOS/iPadOS: `visibilityPriority(_:)`, `ToolbarOverflowMenu`, `ToolbarItemPlacement.topBarPinnedTrailing`. **macOS:** `visibilityPriority(_:)` + a standard trailing placement such as `.primaryAction`; system overflow | `UIBarButtonItemVisibilityPriority` ✓; `additionalOverflowItems` ✓ | `topBarPinnedTrailing` and `ToolbarOverflowMenu` are not listed for macOS |
| Nav-bar minimize (27) | `toolbarMinimizationBehavior(_:for:)` | `navigationItem.navigationBarMinimization` | Off on Detail |
| Hero under sidebar | `backgroundExtensionEffect()` | `UIBackgroundExtensionView` | |
| Scroll edge | `scrollEdgeEffectStyle` | `UIScrollEdgeEffect.Style` / `NSScrollEdgeEffectStyle` | Remove any soft/hard overrides, then re-evaluate (§9) |
| Inspector | `inspector(isPresented:content:)` | — | Sheet at compact |
| Empty states | `ContentUnavailableView` (`.search` variant for search) | — | |
| Hero transition | `matchedTransitionSource`, `navigationTransition` | — | Verify signatures at build time |
| Share | `ShareLink` | `UIActivityViewController` | |
| Mac commands | `CommandMenu`, `CommandGroup` | `NSMenu` | |
| Menu icons visible when meaningful (27) | `labelStyle(.titleAndIcon)` | `preferredImageVisibility` | Default is text-first; keep items readable without icons |

Run a static lint of the Swift sources against the HIG rules before review. Don't ship opt-outs from the new design; they delay the work rather than remove it. **[judgment]**

---

## 8. Tokens

### 8.1 Colour

| Role | iOS/iPadOS | macOS | Notes |
|---|---|---|---|
| Background | `systemBackground` / `secondarySystemGroupedBackground` for sections | `windowBackgroundColor`, `controlBackgroundColor` | Semantic only; auto light/dark |
| Text | `label`, `secondaryLabel` | `labelColor`, `secondaryLabelColor` | Hierarchy from size/weight, not colour |
| Tint (interactive) | Brand accent or system tint; **one** tint | `controlAccentColor` for sidebar icons (follows the user's accent) | Don't tint all bar items |
| Signal | `systemGreen`/`systemOrange` for status, **always with an icon and a label** | same | See contrast below |

Contrast ratios (computed with a WCAG contrast calculator using Apple's published system-colour values):

| Pair | Ratio | Verdict |
|---|---|---|
| System blue on white (text) | **3.52 : 1** | **Fails** 4.5 : 1 for text ≤ 17 pt (non-text use is fine) |
| System blue, increased-contrast variant, on white | 4.57 : 1 | Passes |
| System blue on black (dark mode) | 6.49 : 1 | Passes |
| System orange on white | 2.31 : 1 | Fails as text and as a lone icon |
| System green on white | 2.22 : 1 | Fails as text and as a lone icon |

Consequences:
- **Small coloured text** (e.g. "Add All to Shopping List", "Serves") must use the increased-contrast tint or, simpler, `label` colour with an icon. Big/bold button fills (Start Cooking, filled capsule with white text) are checked separately: white on a system-blue fill is 3.52 : 1 and passes only as large/bold (≥ 18 pt or bold, 3 : 1). Keep the title inside it at semibold 17 pt+ and re-check the real brand colour (A5).
- **Dietary badges** (Vegetarian, Gluten-Free): green alone fails contrast and relies on colour. Use a symbol plus the word, text in `label` colour. `[accessibility]`
- Current system blue is `#0088FF` (2025+), not `#007AFF`. Don't hard-code either; use the semantic colour. `[color]`
- **Brand colour lives in the content**: photography, the Start Cooking fill, accent on the selected state. It does **not** live in the bars. `[talk: Communicate your brand identity on iOS (2026)]`

### 8.2 Type

| Role | iOS/iPadOS | macOS (13 pt body) |
|---|---|---|
| Large title (Discover, Saved) | `.largeTitle` | window title |
| Recipe title (detail) | `.title2` bold | `.title2` |
| Section headers (Ingredients, Method) | `.title3` semibold | `.headline` |
| Step text, ingredients | `.body` (17 pt) | `.body` (13 pt) + ⌘+/− |
| Card title | `.headline` | `.headline` |
| Meta | `.subheadline`, secondary | `.subheadline` |
| Minimum | 11 pt | 10 pt |

SF Pro through text styles only; no fixed sizes. `[typography]`

### 8.3 Layout & materials

- Margins: system layout margins; spacing in multiples of 8 as a *convention* **[judgment]** (not an HIG rule), consistent across the three devices.
- Materials: **Liquid Glass only on the floating layer**: tab bar, toolbar, sidebar, search field, and the single overlaid Save circle if kept. Content (cards, sections, ingredient lists) uses standard backgrounds. No glass on glass. `[materials]`
- Corners: capsule for standalone controls, concentric for nested shapes (§5.3).
- Motion: spring-based, interruptible; zoom transition only for card → hero; Reduce Motion fallback.
- Haptics: system defaults only (standard controls play them). Add a light *selection* haptic when ticking an ingredient. `[playing-haptics]` **[judgment]**

---

## 9. What's changed in Apple's design language, and what to adopt

Snapshot: HIG as of **19 Nov 2026**; WWDC26 talks as cited. 🔴 = do this for the 27 release, 🟡 = should, ⚪ = know about it.

| | Change | What we do | Source |
|---|---|---|---|
| 🔴 | **Liquid Glass (2025)**: controls and navigation float in a glass layer above edge-to-edge content | Strip every custom bar background, tinted fill, border and `UIBarAppearance` override. Glass only in the floating layer, never on cards or rows | `materials`, `toolbars` |
| 🔴 | **Brand colour moves into content** | Photos, Start Cooking, selected state: not nav/tab bars | `talk: Communicate your brand identity on iOS (2026)` |
| 🔴 | **Scroll edge effects replace hairlines/opaque bars** | Delete dividers under bars; one effect per view; re-check any `.soft` overrides, because in iOS 27 UIKit `.automatic` no longer switches soft/hard | `scroll-views`, `talk: Modernize your UIKit app (2026)` |
| 🔴 | **Every iPhone app is resizable in iOS 27; layout by available size, never idiom/orientation; scene lifecycle required** | Remove all `userInterfaceIdiom` / orientation branching in browse and detail; use size classes and `ViewThatFits`; confirm scene lifecycle adoption. Also what makes iPad and Mac cheap to add | `layout` (updated 9 Sep 2026), `talk: Modernize your UIKit app (2026)` |
| 🔴 | **Toolbars must survive resizing**: visibility priorities, overflow menu, pinned trailing item | §4.1 | `talk: What's new in SwiftUI (2026)` |
| 🔴 | **Search as a tab** (standard vs button appearance), terminology updated 8 Jun 2026 | §2.2 | `search-fields`, `searching` |
| 🔴 | **Menu icons hidden by default** on iPadOS/macOS menu bars (and in some iOS 27 contexts) | Menu text must read alone; opt back in with `labelStyle(.titleAndIcon)` only where the icon carries meaning | `menus`, `the-menu-bar`, `talk: What's new in SwiftUI (2026)` |
| 🟡 | **Capsule + concentric shapes** | Cards/sections concentric; standalone buttons capsule; no invented radii | `talk: Get to know the new design system (2025)` |
| 🟡 | **Sidebars float, content extends beneath** (2025); macOS 27 semi-bold sidebar selection | `backgroundExtensionEffect()` on the hero | `sidebars`, `talk: Modernize your AppKit app (2026)` |
| 🟡 | **Touch input on Mac (28 Oct 2026)** | Hover → touch path; enlarge tap targets, not controls (§3.3) | `designing-for-macos`, `pointing-devices`, `gestures` |
| 🟡 | **iPadOS windows + menu bar (2025)** | Recipe Open in New Window; Recipe menu; non-menu route for every command | `windows`, `the-menu-bar` |
| 🟡 | **Eight design principles reintroduced (8 Jun 2026)**: Purpose, Agency, Responsibility, Familiarity, Flexibility, Simplicity, Craft, Delight | Use as the review rubric for this flow (§11). Replace any "clarity, deference, depth" language in the team's docs | `design-principles` |
| 🟡 | **System colours retuned (blue `#0088FF`)**; default tints fail 4.5 : 1 as small text | §8.1 | `color` |
| ⚪ | **Tab bar minimize / bottom accessory** | Minimize on scroll yes; no accessory needed | `tab-bars` |
| ⚪ | **Prominent tab (27)** | Considered, not adopted v1 (§2.3) | `talk: What's new in SwiftUI (2026)` |
| ⚪ | **iPhone sidebar opt-in (27)**: `defaultTabBarPlacement` for the SwiftUI sidebar-adaptable style on platforms where one representation shows | Don't. iPhone keeps the tab bar | `talk: Modernize your UIKit app (2026)`; API per Apple's `defaultTabBarPlacement(_:)` docs |
| ⚪ | **macOS 27 glass bounce** for interactive glass controls | Only if we ship custom glass controls; "a little goes a long way". We don't | `talk: Modernize your AppKit app (2026)` |
| ⚪ | **Layered app icon** (Icon Composer: default, dark, clear, tinted); format options added 28 Oct 2026 | Do separately from this flow | `app-icons` |
| ⚪ | **iPhone Duo (new HIG page 9 Sep 2026)**: a two-display iPhone | Not in scope. If browse and detail use size classes (which this spec requires), the outer display = compact, inner = regular, and the push-vs-split rules above are the starting point. A fold must never cut through the hero or the ingredient list | `designing-for-iphone-duo` |

---

## 10. Accessibility

| Area | Spec |
|---|---|
| **Dynamic Type (iOS/iPadOS)** | Test at the largest *accessibility* size. Detail drops to one column; meta row wraps vertically; servings stepper and Start Cooking stay ≥ 44 pt tall and grow; hero keeps its aspect and takes less than one screen. Nothing truncates except card titles (up to 4 lines at AX sizes). Tab bar labels come from the system |
| **Mac** | No Dynamic Type: provide ⌘+/⌘− recipe text size; respect the sidebar size setting |
| **VoiceOver: icon-only controls** | Save: label **"Save Recipe"**, value "Saved"/"Not Saved" (toggle trait). Share: "Share Recipe". Add to Shopping List: "Add Ingredients to Shopping List". More: "More". Card: one element, label "Miso Aubergine Rice Bowl, 25 minutes, Easy, Saved" with actions Save/Share/Add |
| **VoiceOver order** | Detail: Back → title → meta → Start Cooking → Ingredients → Method → Save/Share via rotor/toolbar. Toolbar actions reachable from the toolbar first. Ingredients header controls precede rows |
| **Hit targets** | ≥ 44 × 44 pt on iOS/iPadOS (Save, stepper, ingredient rows, cards); Mac standard control sizes, tap targets enlarged for touch only |
| **Keyboard** | iPad: Tab moves between sidebar / grid / detail, arrows within; every toolbar command has a menu route. Mac: Full Keyboard Access reaches the menu bar and all controls; ⌘F search |
| **Colour** | Never alone: saved state, dietary badges and checked ingredients use a symbol *and* text/value. Contrast §8.1 |
| **Reduce Transparency / Increase Contrast** | Glass bars get a more opaque treatment; never rely on a specific rendered look. Check the Save overlay on the photo with the setting on and **verify with a real device**. A screenshot can't prove this |
| **Reduce Motion** | Replace the zoom transition with a cross-fade; no parallax on the hero |
| **Voice Control / Switch Control** | Visible names match accessibility labels ("Save Recipe") |

---

## 11. Copy

| Where | Text |
|---|---|
| Tabs | Discover · Saved · Shopping List · (Search, system) |
| Search placeholder | Recipes, ingredients, cuisines |
| Search scope | All Recipes · Saved |
| Detail primary | Start Cooking |
| Ingredients header action | Add All to Shopping List |
| Added state | Added to Shopping List |
| Menu items | Save Recipe · Remove from Saved · Add Ingredients to Shopping List · Open in New Window · Share… · Print Recipe… · Add to Collection… |
| Empty / error | §6 |

Rules: buttons and menu items start with a verb and use title-style capitalisation; the same name for a thing everywhere ("Shopping List", never "Cart"/"Basket"/"Grocery list"); "window", not "scene". `[writing]`

---

## 12. Signature

**The photograph drives the interface.** The recipe photo zooms from the card into the hero, extends under the sidebar on iPad and Mac, and is the only large area of colour on screen. The chrome stays neutral glass on top. It belongs to this product because a recipe app is chosen by its pictures; it needs no bespoke widget, and it costs nothing in familiarity. A quiet utility needs one signature, not three. **[judgment]**

---

## 13. Open questions for the team

1. **Is Search meant to be a destination?** (A3.) Decides the search tab vs bottom-toolbar placement.
2. **Do collections exist?** (A4.) Decides sidebar-at-launch on iPad and the Collections section.
3. **Prominent Shopping List tab?** Prototype on iOS 27 beside the search tab (§2.3).
4. **Is *Start Cooking* or *Add to Shopping List* the more frequent action?** Decides the single prominent control (§4.1).
5. **Brand accent hex** to re-run contrast (§8.1).

## 14. Review checklist for this flow (the gate)

Run this before sign-off; unticked items are open work, not findings.

- [ ] Purpose: can each screen's job be said in one sentence? (Discover = find; Saved = return; Detail = decide + cook)
- [ ] Tabs navigate and never act; tab bar visible while pushing; no forced tab switches; same four destinations on every device.
- [ ] Sidebar ≤ 2 levels, shown only in regular width; selection highlighted in every pane.
- [ ] No custom bar backgrounds; glass only in the floating layer; one scroll edge effect per view; no hairlines.
- [ ] Toolbar: ≤ 3 groups; ≤ 1 prominent action; Share pinned; overflow tested by shrinking the window.
- [ ] Every Mac toolbar item has a menu command; disabled, not hidden; shortcuts are standard where standard exists.
- [ ] Layout uses size classes, never idiom/orientation; works in iPhone landscape, iPad Slide Over, narrow Mac window.
- [ ] Largest accessibility text size, Dark Mode, increased contrast, Reduce Transparency, Reduce Motion, VoiceOver, keyboard each checked **on device**.
- [ ] Contrast of every text/background pair computed with the real brand colour (small text ≥ 4.5 : 1; large/bold ≥ 3 : 1).
- [ ] Hit regions ≥ 44 × 44 pt on iOS/iPadOS; hover-only Mac controls have a touch and a context-menu path.
- [ ] All states in §6 built (empty ×3, loading, no-results, offline, error, long content).
- [ ] Words follow §11.

**What this spec could not verify:** how the 27-only toolbar and tab APIs behave on shipping builds (check each against the real SDK and Apple's documentation before implementing); how the prominent tab and search tab coexist; actual rendering of glass over real recipe photography; and VoiceOver order, haptics and Dynamic Type reflow, which need running code.
