# Designing for Mac

> **Sources:** HIG `designing-for-macos`, `the-menu-bar`, `windows`, `pointing-devices`, `mac-catalyst`, plus the macOS subsections of `toolbars`, `sidebars`, `split-views`, `settings`, `buttons`, `toggles`, `sliders`, `sheets`, `popovers`, `lists-and-tables`, `search-fields`, `gestures`, `layout`, `typography`, `color`, `going-full-screen`, `file-management`, `drag-and-drop`, `offering-help` (snapshot 19 Nov 2026) · Talks: Modernize your AppKit app (2026), Adopt the new look of macOS (2020), Build a SwiftUI app with the new design (2025), Get to know the new design system (2025) ·
> **Live check:** `python3 scripts/hig.py get designing-for-macos` (also `the-menu-bar`, `windows`, `pointing-devices`)

Use this file to decide how an interface should behave on Mac: windows, the menu bar as the home of every command, toolbars and sidebars, keyboard and pointer, density, and the touch-on-Mac guidance added 28 Oct 2026.

## Character of the platform

- **Stationary, at a desk, large display, often several displays (including iPad via Sidecar).** Spend the space on more content in fewer nested levels, with less modality, while keeping a comfortable density. `[designing-for-macos]`
- **Primary inputs are keyboard and pointing device.** Gestures on trackpad or a touch display, Siri, Voice Control and game controllers are additional. `[designing-for-macos]`
- **Sessions range from minutes to hours of deep work; people keep many apps open** and expect smooth active/inactive transitions as they switch. `[designing-for-macos]`
- **On a Mac with a touch display people reach forward,** so touch is for brief, intentional interactions, not sustained work. `[designing-for-macos]`
- **Users own the window layout:** resize, hide, show and move windows; support full screen; allow personalization (customizable toolbars, window configurations, colors and fonts). `[designing-for-macos]`

## Defining conventions

- **Every command lives in the menu bar.** It teaches what the app does and enables shortcuts and Full Keyboard Access. `[the-menu-bar]`
- **Keyboard shortcuts for frequent actions; support keyboard-only work styles.** `[designing-for-macos]`
- **Support high-precision input** for pixel-level selection and editing. `[designing-for-macos]`
- **Use system windows, system toolbars, sidebars and split views;** custom window frames or controls "feel broken". `[windows]`
- **macOS has no Dynamic Type;** body text is 13 pt, with text styles centered on it. `[typography]` `[talk: Adopt the new look of macOS, 2020]`
- **Today's look is Liquid Glass (macOS 26, refined in 27);** the 2020 Big Sur materials and toolbar looks are superseded, the structure rules still hold. See `liquid-glass.md`. `[talk: Adopt the new look of macOS, 2020]`

## Windows

**Use when** content needs its own persistent space. **Avoid** opening new windows as default behavior. `[windows]`

- **Anatomy:** a frame (window controls, toolbar; rarely a bottom bar) plus a body area; drag the frame to move, edges to resize. `[windows]`
- **Three states:** main (frontmost, only one per app), key (accepts input, one onscreen; a floating panel can be key), inactive. Key windows show color in the close/minimize/zoom controls; inactive and non-key main windows show gray; inactive windows have no vibrancy. `[windows]`
- **Make sure custom windows use the system-defined state appearances;** standard components do it automatically. `[windows]`
- **Open a new window at the right moment** (Mail opens Compose in a window to keep the message visible); offer "open in new window" in a context menu or the File menu (`OpenWindowAction`). `[windows]`
- **Avoid critical information or actions in a bottom bar,** because people move windows so the bottom edge goes offscreen; keep it to small details (Finder's item count), and use an inspector on the trailing side for more. `[windows]` `[layout]`
- **Avoid controls or critical information at the bottom of a window or sidebar** for the same reason. `[layout]` `[sidebars]`
- **Avoid content behind the camera housing at the top edge** (`NSPrefersDisplaySafeAreaCompatibilityMode`); system full screen handles it. `[layout]` `[going-full-screen]`
- **Say "window"** in user-facing text, not "scene". `[windows]`
- **Primary vs auxiliary:** a primary window has main navigation and content; an auxiliary window serves one task, with no navigation elsewhere and a way to close it. `[windows]`
- **Restore windows exactly on relaunch:** autosave names for main and preferences windows only, restorable windows, encode only UI state (not document data) and invalidate when it changes. Always call the restoration completion handler. `[talk: Modernize your AppKit app, 2026]`
- **Block quit only when genuinely needed:** sheets that don't need intervention should set `preventsApplicationTerminationWhenModal` to false. `[talk: Modernize your AppKit app, 2026]`

## The menu bar (command home)

Order left to right: Apple menu (system, fixed), YourAppName, File, Edit, Format, View, app-specific menus, Window, Help; menu bar extras on the trailing side. `[the-menu-bar]`

**Rules**
- **Support the standard menus and their order;** the system implements many items (Edit > Copy for selected text). `[the-menu-bar]`
- **Always show the same items; disable, don't hide.** `[the-menu-bar]`
- **Use standard shortcuts for standard items** (Copy, Cut, Paste, Save, Print); define custom shortcuts only when necessary. `[the-menu-bar]`
- **Prefer short, one-word menu titles** (title-style capitalization if more). `[the-menu-bar]`
- **Use system icons for common actions** (Copy, Share, Delete) wherever they appear. Menu icons are hidden by default on iPadOS and macOS in the 2027 cycle (SwiftUI `labelStyle` titleAndIcon restores them), so keep meaning in the label. `[the-menu-bar]` `[talk: What's new in SwiftUI, 2026]`
- **Add app-specific menus between View and Window** for custom commands; mirror your app's hierarchy (Mail: Mailbox, Message, Format) and order them from general to specific. List commands even if they exist elsewhere. `[the-menu-bar]`
- **Make every toolbar item a menu command;** not every menu command needs a toolbar item. `[toolbars]`

| Menu | Key items and notes |
|---|---|
| App | About (first, alone in its group; short name ≤16 characters, no version number), Settings…, custom config items, Services, Hide, Hide Others, Show All, Quit (Option turns it into Quit and Keep Windows). Settings = app-level only; document-level settings go in File. `[the-menu-bar]` |
| File | New *Item*, Open, Open Recent (names, not paths, newest first), Close (Option = Close All; Close Tab in tab windows), Save (autosave regularly), Duplicate (prefer over Save As/Export), Rename…, Move To…, Export As… (only for formats you don't normally handle), Revert To, Page Setup…, Print…. `[the-menu-bar]` |
| Edit | Undo/Redo (name the target: "Undo Typing"), Cut, Copy, Paste, Paste and Match Style, Delete (not Clear/Erase), Select All, Find submenu, Spelling and Grammar, Substitutions, Transformations, Speech, plus system-added Start Dictation and Emoji & Symbols. `[the-menu-bar]` |
| Format | Font and Text submenus; omit if no formatted text. `[the-menu-bar]` |
| View | Show/Hide Tab Bar, Show All Tabs, Show/Hide Toolbar, Customize Toolbar, Show/Hide Sidebar, Enter/Exit Full Screen. Provide it even for a subset. Titles reflect the current state (Show vs Hide). `[the-menu-bar]` |
| Window | Minimize (Option = Minimize All), Zoom (not for full screen), tab commands, Merge All Windows, Bring All to Front, then open windows alphabetically (no panels). Provide it even with one window. `[the-menu-bar]` |
| Help | Send *App* Feedback to Apple, *App* Help; keep extra items few, separated. `[the-menu-bar]` |

- **Dynamic menu items (Option, Shift, Control, Command alternates):** never the only route to a task, mainly in the menu bar, one modifier only. API: `isAlternate`. `[the-menu-bar]`
- **Menu bar extras:** use a symbol, show a menu (not a popover) unless too complex, let people decide whether it appears (offer it in setup), never rely on it being visible, and also expose features via a Dock menu. The menu bar is 24 pt tall. API: `MenuBarExtra`, `NSStatusBar`. `[the-menu-bar]`
- **Status items that trigger actions** should fire on Return during keyboard navigation (set a target and action on the item's button). `[talk: Modernize your AppKit app, 2026]`
- **Menu bar is hidden in full screen until the pointer reaches the top.** `[the-menu-bar]`
- API: `CommandMenu` (SwiftUI). `[the-menu-bar]`

## Toolbars

- **The toolbar lives in the window frame, below or integrated with the title bar;** titles can sit inline and items have no bezel. `[toolbars]` `[windows]`
- **Keep it for frequent commands;** let people customize or hide it, so it can't be the only home. `[toolbars]`
- **Keep square, help and image buttons, and switches, checkboxes and radio buttons, in the window body, not in the toolbar or status bar;** use toolbar items in the toolbar. `[buttons]` `[toggles]`
- **Avoid settings buttons in the toolbar.** `[settings]`
- **Search goes at the trailing side of the toolbar** in many split-view apps; the field collapses to a button in narrow windows. API: `NSSearchToolbarItem` (set `searchField`, not `view`). `[search-fields]` `[talk: Adopt the new look of macOS, 2020]`
- **Align toolbar sections with split-view dividers** using `NSTrackingSeparatorToolbarItem`; navigation items sit at the title-leading edge; let AppKit measure items. `[talk: Adopt the new look of macOS, 2020]`
- **Styles** via `toolbarStyle`: unified (standard), unified compact, preference, expanded, automatic. The unified toolbar has large controls (symbols at 13 pt, medium weight, large scale). The 2020 look is pre-glass; use it for structure. `[talk: Adopt the new look of macOS, 2020]`
- **Control sizes:** mini, small and medium keep rounded rectangles, large uses capsules, plus an extra-large size for prominent actions. Tint the primary action (a prominent text button). `[talk: Get to know the new design system, 2025]`
- **Hard scroll edge effects are mostly used on macOS; AppKit's automatic style resolves to hard when free-floating text such as the title is present (macOS 27).** One effect per view. `[talk: Get to know the new design system, 2025]` `[talk: Modernize your AppKit app, 2026]`
- **Remove custom bar backgrounds and borders** (see `liquid-glass.md`). `[talk: Get to know the new design system, 2025]`

## Sidebars and split views

- **Sidebar row height, text and glyph size scale with the user's small/medium/large sidebar icon size setting** (System Settings > General). `[sidebars]`
- **Consider auto-collapsing a sidebar when the window narrows** (Mail). Provide a toolbar button and a menu command with shortcut to restore any hidden pane. `[sidebars]` `[split-views]`
- **Sidebar icons take the accent color by default;** choose monochrome, a preferred color (follows accent) or a fixed color for meaning (Mail's yellow VIP star). Custom accent applies only when the user picks multicolor, so use named system colors. API: `NSTintConfiguration`. `[color]` `[talk: Adopt the new look of macOS, 2020]`
- **Build with `NSSplitViewController`;** full-height, inset sidebars; content flows behind them. macOS 27 sidebar selection uses semi-bold text. `[talk: Adopt the new look of macOS, 2020]` `[talk: Modernize your AppKit app, 2026]`
- **Split view panes arrange vertically, horizontally or both;** set sensible minimum and maximum sizes so the divider stays visible; allow hiding panes (Keynote navigator); prefer the thin divider (1 pt). API: `VSplitView`, `HSplitView`, `NSSplitView.DividerStyle`. `[split-views]`
- **Use an inspector (trailing side) rather than a popover for properties,** and consider a split view with a sidebar instead of a tab bar. `[mac-catalyst]`
- **Tables and lists:** sort by clicking headers (click again to reverse), resizable columns, optional alternating rows in wide tables, outline view for hierarchy. Table styles: automatic, fullWidth, inset, sourceList; sidebars always use sourceList. `[lists-and-tables]` `[talk: Adopt the new look of macOS, 2020]`

## Settings window

- **Settings… sits in the App menu (Command–Comma);** the window has a noncustomizable toolbar of pane buttons that always shows the active pane. `[settings]`
- **Dim minimize and zoom,** update the title to the current pane (or "App Name Settings" for one pane), restore the last pane. `[settings]`
- **Put one help button per window, in a lower corner opposite the dismissal buttons or in a lower corner of the settings pane,** not in the toolbar. `[buttons]`
- Document-level settings go in File; the toolbar style `preference` centers the pane icons. `[settings]` `[talk: Adopt the new look of macOS, 2020]`

## Keyboard
- **Standard shortcuts:** Command–Z / Shift–Command–Z (undo/redo, top of Edit), Command–Comma (Settings), Control–Command–F (full screen). `[undo-and-redo]` `[settings]` `[going-full-screen]`
- **Full Keyboard Access:** commands in the menu bar are reachable; Tab and Shift–Tab cycle controls; set `autorecalculatesKeyViewLoop` on the window to keep the key view loop correct. `[the-menu-bar]` `[talk: Modernize your AppKit app, 2026]`
- **Use control events, view APIs and gesture recognizers instead of `mouseDown` tracking loops** (context menu via `defaultMenu`, `menu` or `menu(for:)`; `NSTextSelectionManager` for text selection outside `NSTextView`). Overlapping sibling views block events; override `hitTest` to return nil for overlays. `[talk: Modernize your AppKit app, 2026]`
- **Touch-only features need keyboard and pointer equivalents** (see Touch). `[gestures]`

## Pointer and hover
- **Be consistent with mouse and trackpad gestures** and don't redefine system gestures (Mission Control, Dock, swipe between full-screen apps); users can customize them. `[pointing-devices]`
- **Offer the same result with modifier keys regardless of input** (Option-drag duplicates). `[pointing-devices]`
- **Reveal and hide auto-hiding controls with the pointer** and give the same experience across gestures, eyes, pointer and keyboard. `[pointing-devices]`
- **Standard pointers communicate state:** arrow, pointing hand (link), I-beam (text), open/closed hand (drag content), crosshair (rect select), resize cursors, zoom in/out, drag copy (Option), drag link (Option–Command), disappearing item, operation not allowed, context menu (Control). API: `NSCursor` (e.g. `pointingHand`, `iBeam`, `frameResize(position:directions:)`, `columnResize`, `rowResize`); SwiftUI `pointerStyle` (`link`, `horizontalText`, `grabIdle`, `grabActive`, `zoomIn`, `zoomOut`, `rectSelection`). `[pointing-devices]`
- **Click/gesture set people expect:** primary and secondary click, scroll, smart zoom, swipe between pages, Mission Control, tap to click, force click, pinch, rotate, Notification Center, App Exposé. Trackpad-only: lookup, tap to click, force click, pinch, rotate, edge swipe. `[pointing-devices]`
- **Tooltips:** describe the single control, start with a verb, don't repeat the name, sentence case, 60 to 75 characters at most, consider state-specific text. Tooltips (static information) need no touch reveal path. API: `help(_:)`. `[offering-help]` `[pointing-devices]`
- **Expansion tooltips** show clipped text in small fields. `[entering-data]`
- **Image buttons need about 10 px padding inside their edges; show the label below.** `[buttons]`
- **Spring loading** (drag over a button or segment and force click) is worth supporting with a Magic Trackpad. `[buttons]` `[segmented-controls]`
- **Haptics (Magic Trackpad):** alignment, level change, generic patterns on drag or force click (`NSHapticFeedbackPerformer`). `[playing-haptics]`

## Touch on Mac (added 28 Oct 2026)
- **Touch is secondary.** Keep layout, size and density the same for touch; do not inflate controls. `[gestures]` `[designing-for-macos]`
- **Enlarge tap targets, not controls;** framework controls already do. `[gestures]`
- **Consider a temporary expanded variant for small or dense controls,** shown on tap, held long enough after lift; system steppers, sliders and dials do this. `[gestures]`
- **Don't make touch the only route;** conversely give touch equivalents for pointer-only actions (modifier drags, hover menus). `[gestures]`
- **Reuse gestures from iPhone/iPad/trackpad,** test for conflicts with system gestures, make custom gestures work for both direct and indirect touch (use modifier keys when needed). `[gestures]`
- **Hidden hover controls need a touch path:** decide which are essential; skip static ones (tooltips) and ones already doable with touch (carousel arrows when swipe works); don't keep hidden controls permanently visible just for touch. `[pointing-devices]`
- **Reveal on tap in the general location,** only the relevant controls, hide after a few seconds or when done; keep the current selection through the reveal and the following tap. `[pointing-devices]`
- **Make essential hidden controls available in a short context menu** (opened by touch and hold). `[pointing-devices]`
- **Sidebar:** tapping a section header or row does what a click does and reveals only that item's hidden controls (disclosure button); a tap on a hidden control's area reveals without activating it; they stay until touch leaves the sidebar or a pointing device is used. `[pointing-devices]`
- **Tabbed window:** tap anywhere to reveal the selected tab's close button; after closing, show it on the new selection. `[pointing-devices]`
- Details also in `inputs.md`.

## Density and controls
- **Body text 13 pt default, 10 pt minimum on macOS;** SF Pro is the system font; NY is available for Mac Catalyst apps. Use dynamic system font variants (control content, label, menu, menu bar, message, palette, title, tool tips, user, user fixed pitch) to match controls. `[typography]`
- **Push button is the standard,** can be default and tinted; flexible-height only for tall content; add an ellipsis if it opens another window, view or app. Square (gradient) buttons carry symbols, live in a view next to what they affect, not in a toolbar. `[buttons]`
- **Help button:** system round "?" button, one per window, context-aware topic, no intro text. `[buttons]`
- **Toggles:** checkbox for single on/off and hierarchies (mixed state allowed); radio buttons for 2 to 5 exclusive options (more than about five: pop-up button); switch for emphasized or grouped settings; mini switch in a grouped form row. Don't swap existing checkboxes for switches. `[toggles]`
- **Sliders:** tick marks add precision, optional labels (often just min and max), live feedback where possible, circular for repeating values; tooltip with the value. `[sliders]`
- **Stepper:** Shift-click for larger jumps on big ranges. `[steppers]`
- **Segmented control: in toolbars and inspectors;** use a tab view for main-area view switching. `[segmented-controls]`
- **Sheets:** a card floating over its parent (dimmed); default size appropriate for content; allow interacting with other app windows; use a panel for repeated input with results (find and replace). `[sheets]`
- **Popovers can be detachable** into panels; keep the look the same. `[popovers]`
- **Alerts show the app icon;** support suppression of repeats, accessory views and a help button; use the caution symbol sparingly. `[alerts]`
- **Spinners for background work or small spaces,** unlabeled. `[progress-indicators]`
- **Scroll bars:** if space is tight, small or mini in panels, same size throughout. `[scroll-views]`
- **Date pickers:** textual (compact, specific entries) or graphical (calendar, ranges, clock). API: `NSDatePicker`. `[pickers]`
- **Level indicators:** capacity (continuous for large ranges, discrete segments), relevance, rating. `[gauges]`
- **Symbols scale with text;** use `NSImageView` for SF Symbols and avoid setting an `NSImage` as layer contents. `[talk: Adopt the new look of macOS, 2020]`

## Color and materials
- **System colors are dynamic AppKit colors** (labelColor, controlAccentColor, windowBackgroundColor, selectedContentBackgroundColor, separatorColor and so on); use them rather than hard-coded values. `[color]` Exact RGB values are in `color.md`.
- **Accent color:** user's choice in System Settings; your accent applies only for multicolor; use named system colors elsewhere. `[color]`
- **Graphite accent tints window backgrounds from the desktop picture (desktop tinting);** give neutral custom backgrounds some transparency, but not colored ones. `[dark-mode]`
- **Materials and vibrancy:** `NSVisualEffectView.Material` purposes, behind-window or within-window blending; test vibrancy in context. `[materials]`
- **Concentric corners in macOS 27:** override `cornerConfiguration` returning `NSViewCornerConfiguration?`, use `containerConcentric` radius with a minimum, and `uniformCorners`. `[talk: Modernize your AppKit app, 2026]`
- **Glass bounce (macOS 27) for interactive glass controls only;** "a little goes a long way". `[talk: Modernize your AppKit app, 2026]`

## Files, full screen, drag and drop
- **Use the system file browser unless you have an important reason;** customize Open button title ("Insert"), add accessory views to Save. Provide Open Recent; name "Untitled" until saved. `[file-management]`
- **Autosave on;** when off, show an unsaved dot on the close button and Window menu item and append "Edited"; save prompt on close, quit, logout or restart. `[file-management]`
- **Full screen is the user's choice:** use the system full screen, via the green button, View menu or Control–Command–F; in games, don't change display mode. API: `toggleFullScreen(_:)`. `[going-full-screen]`
- **Drag and drop:** let people drag to the Finder in a reopenable format (`.ics`, clipping); drag from inactive windows without activating; badge multi-item drags; single-motion select and drag. `[drag-and-drop]`
- **Printing:** custom print panel category named after your app; optional Page Setup; store settings with the document. `[printing]`
- **Privacy:** sandbox, sign with Developer ID if distributing outside the store; don't assume who is signed in. `[privacy]`

## Mac Catalyst
- **Start from the iPad idiom ("Scale Interface to Match iPad"):** views scale to 77%, so 17 pt text becomes 13 pt. Move to the Mac idiom for sharper text and Mac-like controls, but audit layouts; use text styles, no fixed sizes, a separate asset catalog. `[mac-catalyst]`
- **Don't ship a bare iPad layout in a window:** go multicolumn, use regular size classes, inspectors instead of popovers, controls into the toolbar, top-down flow, move buttons off side and bottom edges. `[mac-catalyst]`
- **Replace tab bars with a sidebar split view (or a segmented control for flat navigation) and list top-level items in the View menu.** Offer Next/Previous buttons for pages. `[mac-catalyst]`
- **Give every object a context menu;** menus, pop-up buttons and context menus convert automatically; add a Mac app icon in the lifelike style. `[mac-catalyst]`
- **Gesture mapping:** tap = click, touch and hold = click and hold, pan = click and drag; pinch and rotate go to the view under the pointer. `[mac-catalyst]`
- **Not suitable if essential features need gyroscope, rear camera, HealthKit, ARKit, or are marking/handwriting/navigation.** `[mac-catalyst]`

## Key numbers

| Value | Slug |
|---|---|
| Body 13 pt, minimum 10 pt (macOS) | `typography` |
| Menu bar height 24 pt | `the-menu-bar` |
| Thin split divider 1 pt | `split-views` |
| About name ≤16 characters | `the-menu-bar` |
| Tooltip ≤60 to 75 characters | `offering-help` |
| Image button inner padding ≈10 px | `buttons` |
| Radio group 2 to 5 options | `toggles` |
| Mac Catalyst iPad idiom 77% (17 pt to 13 pt) | `mac-catalyst` |
| Document icon sizes 16, 32, 128, 256, 512 px at @1x/@2x | `icons` |

## What's new in 26 and 27
- **macOS 26:** Liquid Glass; capsule large controls, X-Large size; scroll edge effects; sidebars inset with content behind them. `[talk: Get to know the new design system, 2025]`
- **macOS 27:** hard auto scroll edge with free text; semi-bold sidebar selection; bordered toolbar items over the sidebar adopt glass; glass bounce; concentricity API; `NSTextSelectionManager`; menu icons hidden by default. `[talk: Modernize your AppKit app, 2026]`
- **28 Oct 2026:** touch input guidance in `designing-for-macos`, `gestures`, `pointing-devices`. `[designing-for-macos]`
- **9 June 2025:** iPadOS menu bar aligned with the Mac structure. `[the-menu-bar]`

## Port to this platform checklist
1. Build the menu bar first: all commands, standard order, disabled not hidden, shortcuts. `[the-menu-bar]`
2. Use a sidebar/detail split view and a toolbar for frequent actions; trailing search. `[search-fields]`
3. Replace bottom bars, side-edge buttons and tab bars with toolbar, sidebar, inspector. `[mac-catalyst]`
4. Add hover, pointer styles, context menus on every object and tooltips. `[pointing-devices]`
5. Make windows resizable with sensible minimums; remember state and restore it. `[windows]`
6. Use 13 pt body and standard control sizes; no touch-sized inflation. `[typography]` `[gestures]`
7. Provide keyboard route to everything; Settings via Command–Comma. `[settings]`
8. Touch pass: bigger tap targets, reveal-on-tap for hover controls, context-menu fallback. `[pointing-devices]`
9. Check inactive window, graphite tinting, increased contrast. `[windows]` `[dark-mode]`

## Mistakes
- Mobile-style bottom tab bars, full-width stacked layouts, 17 pt body text and 44 pt buttons everywhere. `[typography]` `[gestures]`
- Commands that exist only in a toolbar or on hover. `[toolbars]` `[the-menu-bar]`
- Popovers for settings, extras that open popovers instead of menus, settings buttons in the toolbar. `[the-menu-bar]` `[settings]`
- Custom traffic lights or title bars. `[windows]`
- Hiding menu items instead of disabling them; skipping View or Window menus. `[the-menu-bar]`
- Hover-only controls with no touch or keyboard path. `[pointing-devices]` `[gestures]`
