# Recipe App: Browse → Recipe Detail, iPhone / iPad / Mac

Status: draft for design and engineering review
Scope: navigation, search, actions, toolbar/sidebar, detail adaptation, design-language adoption.
Out of scope: Shopping List internals, recipe authoring, sync.

## 0. Read this first: confidence and assumptions

- **Verified in my knowledge (iOS/iPadOS/macOS 26, shipped fall 2025):** Liquid Glass material, the new floating tab bar, tab-bar minimize on scroll, the dedicated search tab role, the floating Mac sidebar, grouped toolbars with scroll-edge effects, menu bar on iPad, new windowing on iPad.
- **Not verified: anything specific to the "27" release.** My knowledge ends before I can describe iOS/macOS 27 reliably. Section 7 therefore lists what to adopt from 26 (which is the baseline 27 builds on) and a short checklist to run against the 27 beta release notes and HIG diff before locking this spec. Do not treat any "27" claim here as fact.
- Assumption: minimum deployment target is the 26 SDK generation, built in SwiftUI with one shared codebase (iPhone, iPad, Mac native, not Catalyst). If you are on UIKit/AppKit or Catalyst, the structure below still holds; API names in section 8 differ.
- Assumption: "Saved" means the user's saved recipes; "Discover" is the browse feed (categories, collections, recommended).

## 1. Principles

1. One information architecture, three presentations. Same destinations on every device; only the container changes (tab bar → sidebar-adaptable tab bar → sidebar).
2. Content first. Chrome is Liquid Glass and floats over content; recipe photography runs edge to edge beneath it.
3. Use system containers and system toolbar items. Avoid custom bars, custom blur, or custom back buttons; the system gives us glass, scroll-edge treatment, Mac menu-bar integration and accessibility for free.
4. Every action reachable by touch, pointer and keyboard. On Mac and iPad every command also lives in the menu bar.

## 2. Navigation structure

Top-level destinations (identical on all devices):

| Destination | Role |
|---|---|
| Discover | Browse feed: collections, categories, "for you" |
| Saved | User's saved recipes, with folders/collections |
| Shopping List | Aggregated ingredients, checkable |
| Search | Dedicated search role (see section 3) |

### iPhone: `TabView` (compact)
- Bottom floating tab bar: Discover, Saved, Shopping List, plus Search as the separated trailing search tab.
- Each tab owns a `NavigationStack`. Discover → category/collection → Recipe Detail is a push.
- Tab bar minimizes on scroll down in Discover and Saved lists, re-expands on scroll up. Do **not** minimize inside Recipe Detail's cooking/steps view if a persistent control lives there (see section 5).
- Shopping List badge shows count of unchecked items.

### iPad: `TabView` with sidebar-adaptable style
- Regular width: top tab bar that can convert to a sidebar (user toggles; state is remembered). Compact width (Split View, Slide Over, narrow Stage Manager window): falls back to the iPhone layout automatically.
- Inside Discover and Saved, use a **two- or three-column `NavigationSplitView`**:
  - Sidebar: tab/section list (when the system sidebar is on, our tab content is the first column; categories/collections become a nested section, not a second sidebar).
  - Content column: recipe grid or list.
  - Detail column: Recipe Detail.
- Landscape: three columns visible (sections | grid | detail). Portrait: sections collapse, grid + detail. Empty detail state shows a branded placeholder ("Select a recipe"), not blank.
- iPad windows are resizable; layout must be driven by size classes and container width, not device idiom.

### Mac: native macOS app, `NavigationSplitView`
- Sidebar (floating glass inset): Discover, Saved, Shopping List, then user's collections/folders as a collapsible "Collections" section, then optionally tags. Search is in the toolbar, not the sidebar.
- Content column: recipe grid (adaptive columns, min cell ~220 pt) or list, user toggle.
- Detail column: Recipe Detail. Double-click a recipe opens it in its own window (see section 5).
- Standard Mac behaviours required: multiple windows, window restoration, full menu bar, keyboard navigation, drag and drop of recipes into collections and the shopping list, Quick Look-style space-bar preview is optional.

### Deep linking and state
- One route model (`Route` enum: `.discover`, `.collection(id)`, `.recipe(id)`, `.search(query)`, ...) shared by all platforms; navigation state serializable for state restoration and Handoff between iPhone, iPad and Mac.
- Universal links for recipe URLs open Recipe Detail in the right container on every device.

## 3. Search

- **iPhone:** Search is its own tab (search role), at the trailing end of the floating tab bar, visually separated. Tapping it moves the search field to the bottom near the thumb and opens the keyboard. This replaces the current dedicated search screen; keep its content (recent searches, suggestions, filters) as search suggestions + results.
- **iPad:** Search appears in the top bar/toolbar trailing area as a field. In sidebar mode, search sits at the top of the sidebar/toolbar per system default. Do not build a custom field.
- **Mac:** Search field in the trailing toolbar, ⌘F focuses it. Searching scopes to the current section by default, with scope control (This collection / All recipes) as search scopes.
- **Shared behaviour:** search tokens for ingredient, cuisine, diet, time; recent searches; results grid reuses the Discover recipe card; selecting a result pushes/shows Recipe Detail via the same route. Voice/dictation is the system's.
- Filters (diet, time, difficulty): a filter button in the toolbar opens a popover (iPad/Mac) or a sheet with detents (iPhone). Active filter count shown on the button.

## 4. Toolbar and sidebar: what they look like now

### Material
- Toolbars, tab bars and sidebars are Liquid Glass. Do not set toolbar backgrounds, do not stack our own blur or tint behind them. Remove any custom `toolbarBackground` and opaque navigation-bar styling from the current iPhone app; it fights the system.
- Content scrolls under the bars. The system applies a scroll-edge effect (soft or hard) for legibility. Use the default; choose hard edge only where dense text sits under a bar.

### Toolbar items
- Group related items; each group is a single glass capsule. System spaces groups apart; use a fixed spacer between unrelated groups.
- Icons are monochrome SF Symbols by default. Use tint only for the single primary action or status (e.g. filled heart when saved).
- Text labels only where icon meaning is weak ("Done", "Add"); prefer icons plus accessibility labels.
- Back/close/confirm use system placements. Do not recreate them.

### Proposed toolbars

**iPhone, Discover/Saved lists**
- Leading: none (large title).
- Trailing: Filter. Search lives in the tab bar.

**iPhone, Recipe Detail**
- Leading: system back.
- Trailing group: Save (heart), Share. Overflow "…" menu: Add all to Shopping List, Add to Collection, Print/Export, Report.
- Primary action "Start cooking" is in-content (button under the title), not in the toolbar.

**iPad, Recipe Detail column**
- Leading: sidebar toggle (system).
- Trailing group 1: Save, Add to Shopping List. Group 2: Share, "…" menu.
- Principal/title: recipe name collapses into toolbar on scroll.

**Mac**
- Leading: sidebar toggle, back/forward navigation.
- Center/title: current section or recipe title.
- Trailing: view-mode toggle (grid/list), Sort menu, Filter, Share, Save, Search field.
- Items must be customizable (right-click → Customize Toolbar) where the system supports it.

### Sidebar (iPad sidebar mode, Mac)
- Floating glass sidebar inset from the window edge; content may extend beneath it (use the background-extension effect on hero images so imagery continues behind the sidebar instead of showing a hard edge).
- Sections: Library (Discover, Saved, Shopping List) and Collections (user-created, with counts, drag target). Use `List` with `.sidebar` style; selection by system highlight, no custom row backgrounds.
- Collapsible sections remember state per window.
- Minimum sidebar width follows system default; do not fix a width.

## 5. Recipe Detail: how it adapts

### Content model (all devices)
Hero photo → title, rating, time, servings, dietary tags → primary actions → ingredients → method steps → notes/nutrition → related recipes.

### iPhone (compact)
- Single scrolling column. Hero image full bleed, extends under the status bar and top toolbar (use background-extension / safe-area-ignoring image; toolbar glass sits over it).
- Order: hero, title block, actions row (Save, Add to List, Share), "Start cooking" button, servings stepper, ingredients, steps, nutrition, related.
- Ingredients use a checklist with "Add all to Shopping List" at the section header.
- Sticky servings stepper is optional; avoid sticky bars that collide with the floating tab bar. Tab bar stays visible in detail (system default) unless cooking mode.
- **Cooking mode:** full-screen cover, one step per page, large type (minimum 20 pt, scales with Dynamic Type), screen kept awake, bars hidden. Exit via a clear close control.

### iPad (regular)
- Detail column shows two-pane layout when column width ≥ ~680 pt: left = hero + ingredients (sticky while steps scroll), right = steps and notes. Below that width, use the iPhone single column.
- Hero is a wide banner (16:9 or 3:2) rather than square crop.
- Cooking mode: full-screen, ingredients pinned in a side panel, steps large. Supports landscape on a kitchen stand.
- Popovers for filters, share, collection picker; sheets only for flows (add to list with quantity edits).
- Pointer: hover effects on cards and buttons, context menus (long press / right click) on recipe cards: Save, Add to List, Share, Open in New Window.
- Multitasking: Open in New Window via scene support.

### Mac
- Detail column as in iPad two-pane layout, with fluid resize. Ingredients pane can collapse.
- **Inspector** (trailing) is an option for metadata (nutrition, notes, tags) toggled with ⌘⌥I, so the main pane stays about reading the method.
- Open in separate window (double-click or ⌘O); each window independent, remembers size and scroll.
- Text selection enabled on ingredients and steps; copy ingredients as plain list.
- No cooking-mode full screen by default; offer "Cooking View" as a simplified large-type window with keep-awake (Mac power assertion) and a Handoff to iPad.
- Drag ingredients or the whole recipe to Shopping List, Notes, Reminders (provide `Transferable` representations: text, URL, image).

### Shared interaction rules
- Save toggles with haptic on iOS and an animated symbol effect; state is synced instantly and reflected in Saved.
- Add to Shopping List: merges duplicates, shows undo in a transient banner (not a modal alert).
- Everything that opens is dismissible by the system gesture (swipe back, Esc on Mac).

## 6. Menu bar, keyboard and pointer (Mac, and iPad with keyboard)

The menu bar is shared with iPad (iPadOS 26 has one). Define commands once.

| Command | Shortcut |
|---|---|
| Find Recipes | ⌘F |
| Save / Unsave Recipe | ⌘D |
| Add to Shopping List | ⌘⇧L |
| Share | ⌘⇧S (system share where available) |
| Start Cooking | ⌘⏎ |
| Toggle Sidebar | ⌃⌘S |
| Show/Hide Inspector | ⌘⌥I |
| Open in New Window | ⌘O |
| Next / Previous Recipe | ⌘] / ⌘[ |
| Go to Discover / Saved / Shopping List | ⌘1 / ⌘2 / ⌘3 |

Check each against system and common conflicts before finalizing. Full Keyboard Access and focus rings must work in the grid.

## 7. Apple design language: what to adopt

Baseline: the 26-generation changes. For the 27 cycle, **verify against the 27 beta HIG and release notes before finalizing** (checklist at the end of this section).

1. **Liquid Glass everywhere system-provided.** Rebuild with the current SDK first, so standard bars, sheets, menus and controls pick it up. Then remove custom backgrounds that interfere. Reserve custom glass for a small number of floating controls over imagery (e.g. a floating Start Cooking button), and never layer glass on glass.
2. **Floating tab bar with minimize-on-scroll and a search role.** Adopt on iPhone; sidebar-adaptable on iPad.
3. **Concentric shapes.** Corner radii of cards, buttons and sheets should nest concentrically with the device/window corners and with each other. Use the system concentric shape support rather than hand-set radii. Audit current fixed corner radii.
4. **Scroll-edge effects and background extension** for hero imagery under bars and the sidebar.
5. **Toolbar grouping and monochrome icons.** Rework the toolbar per section 4. Remove coloured toolbar icons.
6. **Updated controls.** Sliders, toggles, segmented controls and buttons use new glass-style forms; use the system glass button styles for secondary actions, prominent glass for the primary one.
7. **Icons.** Rebuild the app icon in the layered format (Icon Composer) with light, dark, tinted and clear variants; provide the same icon family for Mac. Check legibility in clear/tinted modes with the food photography colours.
8. **Typography and layout.** Keep Dynamic Type; left-align content, generous padding; large titles continue. Use system fonts or SF-based type for chrome.
9. **Accessibility.** Test Reduce Transparency, Increase Contrast, Reduce Motion: glass must degrade to legible solid surfaces. Text over hero images needs its own scrim or sits below the image, not directly on photo under glass.
10. **iPad and Mac parity.** Menu bar on iPad, resizable windows, Mac-native sidebar and toolbar. No iPhone-stretched layouts.

**27-cycle checklist (to be completed by whoever has beta access):**
- [ ] Diff the 27 HIG pages: Tab bars, Sidebars, Toolbars, Search fields, Materials, Windows, Layout.
- [ ] Read What's New in SwiftUI / AppKit / UIKit for 27; flag deprecations in the APIs listed in section 8.
- [ ] Check whether Liquid Glass gets new user-facing options (intensity, tint) that affect our imagery-heavy screens.
- [ ] Re-test icon in any new icon appearance modes.
- [ ] Update this section and the `[verify-27]` markers below.

## 8. Engineering notes (SwiftUI; names to verify against the SDK in use)

- Root: `TabView` with `Tab(...)` entries and a `Tab(role: .search)`; `.tabViewStyle(.sidebarAdaptable)` on iPad; `.tabBarMinimizeBehavior(.onScrollDown)` on iPhone. `[verify-27]`
- Lists/grids: `NavigationSplitView` for iPad/Mac; `NavigationStack` per tab on iPhone. Shared `Route` enum with `navigationDestination`.
- Search: `.searchable` + `.searchScopes` + `.searchSuggestions`; search toolbar behaviour on iPhone via the system search placement. `[verify-27]`
- Toolbar: `ToolbarItemGroup`, `ToolbarSpacer`, `.sharedBackgroundVisibility` to detach an item from a group's glass. `[verify-27]`
- Hero: `.backgroundExtensionEffect()` and `.scrollEdgeEffectStyle(_:for:)`. `[verify-27]`
- Detail adaptivity: `ViewThatFits` / container-width via `onGeometryChange` or `containerRelativeFrame`, not `UIDevice.idiom`.
- Mac: `WindowGroup(for: Recipe.ID.self)` for per-recipe windows; `.commands { }` for the menu bar; `.inspector(isPresented:)` for metadata.
- Cards: `ConcentricRectangle` / container-concentric corner configuration.
- Drag and drop: `Transferable` on `Recipe`; `draggable`/`dropDestination`.
- Testing: previews for compact, regular, and Mac; Dynamic Type XXL; RTL; Reduce Transparency.

## 9. Delivery plan (suggested)

1. Rebuild iPhone with latest SDK; strip custom bar styling; adopt search tab and minimize-on-scroll. (Week 1–2)
2. Shared route model + adaptive Discover/Saved split view for iPad. (Week 2–4)
3. Recipe Detail two-pane + cooking mode on iPad. (Week 4–6)
4. Mac target: sidebar, toolbar, menu bar, windows, inspector. (Week 5–9)
5. Icon, accessibility pass, 27-beta diff and spec update. (Week 9–11)

## 10. Open decisions (defaults chosen)

| Question | Default chosen |
|---|---|
| Mac: native vs Catalyst | Native SwiftUI Mac target |
| Search on Mac: scope default | Current section, switchable to All |
| Cooking mode on Mac | Separate simplified window, not full screen |
| Saved collections in sidebar | Yes, as a Collections section |
| Inspector on Mac | Yes, for nutrition/notes/tags, off by default |
| Minimum OS | The 26 generation, to be moved to 27 at release if desired |
