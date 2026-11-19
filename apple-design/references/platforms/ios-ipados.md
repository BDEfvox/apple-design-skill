# Designing for iPhone and iPad

> **Sources:** HIG `designing-for-ios`, `designing-for-ipados`, `the-menu-bar`, `windows`, `pointing-devices`, `mac-catalyst`, plus the iOS/iPadOS platform subsections of `sheets`, `tab-bars`, `sidebars`, `split-views`, `search-fields`, `toolbars`, `menus`, `alerts`, `action-sheets`, `popovers`, `toggles`, `multitasking`, `focus-and-selection`, `gestures` (snapshot 19 Nov 2026) · Talks: Elevate the design of your iPad app (2025), Build a UIKit app with the new design (2025), Build a SwiftUI app with the new design (2025), Communicate your brand identity on iOS (2026), What's new in SwiftUI (2026), Modernize your UIKit app (2026), Design intuitive search experiences (2026), Explore navigation design for iOS (2022), Elevate your tab and sidebar experience in iPadOS (2024), Designed for iPad (2020) ·
> **Live check:** `python3 scripts/hig.py get designing-for-ios` (also `designing-for-ipados`, `windows`, `the-menu-bar`)

Use this file to decide how an interface should behave on iPhone and iPad: where controls go, which container to pick, how it adapts, which inputs to honor. Component detail lives in the sibling files linked below.

## Character of the platform

| | iPhone | iPad |
|---|---|---|
| Display | Medium-size, high-resolution `[designing-for-ios]` | Large, high-resolution `[designing-for-ipados]` |
| Holding | One or both hands, portrait and landscape; viewing distance a foot or two at most `[designing-for-ios]` | Held, on a surface or on a stand; typically within about 3 feet `[designing-for-ipados]` |
| Input | Multi-Touch, virtual keyboard, voice; personal data, gyroscope/accelerometer `[designing-for-ios]` | Touch plus attached keyboard or pointing device, Apple Pencil, voice; people combine modes `[designing-for-ipados]` |
| Sessions | A minute or two (updates, messages, tracking) up to an hour or more (web, games, media); many apps open, frequent switching `[designing-for-ios]` | A few quick actions up to hours of content creation or productivity; side-by-side apps, drag and drop `[designing-for-ipados]` |
| Design for | Few controls, secondary actions discoverable with minimal interaction `[designing-for-ios]` | Elevating content, fewer modals and full-screen transitions, density chosen by distance and input mode `[designing-for-ipados]` |

- **Treat iPad as its own platform, not a stretched iPhone and not a small Mac.** Flatten navigation, show more content, keep context visible, support every input. `[talk: Designed for iPad, 2020]`
- **Adapt to appearance changes, not device models.** Orientation, Dark Mode and Dynamic Type on iPhone; add multitasking modes on iPad (and running on Mac). `[designing-for-ios]` `[designing-for-ipados]`
- **Lay out for available width and height rather than for a screen or idiom.** iPhone apps are resizable in iOS 27 (iPhone Mirroring, iPad); stop checking the idiom or orientation for layout and use size classes. `[talk: Modernize your UIKit app, 2026]`

## Defining conventions

- **Tab bar first for top-level navigation.** If unsure which navigation fits, start with a tab bar: it can convert to a sidebar and back. `[sidebars]` `[talk: Elevate the design of your iPad app, 2025]`
- **Limit onscreen controls; make secondary actions reachable in one step** (More menu, swipe, context menu). `[designing-for-ios]` `[toolbars]`
- **Put reachable controls in the middle or bottom of the display on iPhone**, and let people swipe to go back or act on a list row. `[designing-for-ios]`
- **Use system containers and let Liquid Glass bars float over content.** Recompiling gives most of the look; custom bar backgrounds fight it (see `liquid-glass.md`). `[talk: Build a UIKit app with the new design, 2025]`
- **Use sheets for self-contained tasks, push for drilling in.** Push follows disclosure; modal comes from the bottom and covers the tab bar. `[talk: Explore navigation design for iOS, 2022]`
- **Ask permission, then use platform data instead of asking people to type it** (payments, biometrics, location). `[designing-for-ios]`
- **Support the system features:** widgets, Home Screen quick actions, Spotlight, Shortcuts, activity views on iPhone; multitasking, widgets, drag and drop on iPad. `[designing-for-ios]` `[designing-for-ipados]`

## Navigation

### Tab bar
**Use when** the app has a few peer top-level sections people switch between often. **Avoid when** hierarchy is deep and lists dominate (then sidebar + split view on iPad, push stack on iPhone).
- **On iPhone the tab bar floats at the bottom on a Liquid Glass background; content shows through.** `[tab-bars]`
- **Don't hard-code a tab count.** The HIG says "use the appropriate number of tabs"; avoid overflow into a More tab. Keep the number low. `[tab-bars]` `[talk: Design with SwiftUI, Meet with Apple 270]`
- **Name tabs concretely and balance features across them.** Tabs mirror the top of the information hierarchy; no catch-all Home tab that repeats other tabs; never switch tabs automatically. `[talk: Explore navigation design for iOS, 2022]`
- **A bottom accessory (e.g. a mini player) lets the tab bar minimize on scroll down and move the accessory inline.** Tapping a tab or scrolling to top restores it. API: `tabBarMinimizeBehavior`, `TabBarMinimizeBehavior`, `UITabBarController.MinimizeBehavior`, `tabViewBottomAccessory`. `[tab-bars]` `[talk: Build a SwiftUI app with the new design, 2025]`
- **A dedicated search tab sits at the trailing end.** See Search below. `[tab-bars]` `[search-fields]`
- **Keep the same tabs on iPhone and iPad** so people move between devices without relearning. `[talk: Elevate your tab and sidebar experience in iPadOS, 2024]`
- **Remove custom tab bar backgrounds and solid toolbar colors.** Put brand color in the content layer so glass picks it up. `[talk: Communicate your brand identity on iOS, 2026]`

### iPad tab bar and sidebar
- **On iPad the tab bar sits near the top of the screen.** Choose fixed (`tabBarOnly`) or a button that converts it to a sidebar (`sidebarAdaptable`). Prefer a tab bar; offer the sidebar when the app is complex. `[tab-bars]`
- **`sidebarAdaptable` lets you choose which to show at launch, adapts to rotation and window width, and includes the switch button.** For a sidebar with no tab-bar option use `NavigationSplitView` or `UISplitViewController`. `[sidebars]`
- **Let people customize the tab bar** (add or remove favorites, e.g. a playlist); if they choose their own tabs, keep the default list to five or fewer to preserve continuity between compact and regular sizes. API: `TabViewCustomization`, `UITab.Placement`. `[tab-bars]`
- **Use outlined symbols in sidebars and filled symbols in tab bars.** `[talk: Designed for iPad, 2020]` `[talk: Elevate your tab and sidebar experience in iPadOS, 2024]`
- **Never mix a sidebar and a tab bar in one view; mirror the top-level items in both.** `[talk: Designed for iPad, 2020]`
- **Show a sidebar only in regular width;** in compact width fall back to a tab bar or list rows, including on iPhone. `[split-views]` `[talk: Designed for iPad, 2020]`
- **On iPad a toolbar and a tab bar can share the top horizontal band.** `[toolbars]`

### Split views
- **iPadOS split views have two or three panes** (Mail two, Keynote three). Design the layout at narrow, compact and intermediate widths and keep panes reachable in a logical order, because windows resize fluidly. `[split-views]`
- **On iPhone prefer split views only in regular environments;** compact portrait cannot show multiple panes without truncation. `[split-views]`
- **Resizing should not permanently change the layout;** revert when room returns. `[talk: Elevate the design of your iPad app, 2025]`

### Toolbars and titles
- **Put only the most important actions in the main toolbar; the rest go in a More menu.** Give important items a visibility priority and send others to the overflow menu: `visibilityPriority`, `ToolbarOverflowMenu`, `topBarPinnedTrailing`. `[toolbars]` `[talk: What's new in SwiftUI, 2026]`
- **Use a large title to orient people;** it collapses to a standard title on scroll and returns at the top. API: `prefersLargeTitles`. `[toolbars]`
- **Mark one action per screen with the prominent style, on the trailing side.** `[talk: Design with SwiftUI, Meet with Apple 270]` (see `components-actions-presentation.md`)
- **On iPhone a bar can minimize on scroll:** `toolbarMinimizationBehavior(_:for:)` (SwiftUI) and `navigationItem.navigationBarMinimization` (UIKit). `[talk: What's new in SwiftUI, 2026]` `[talk: Modernize your UIKit app, 2026]`

## Search

Three entry points (tab bar, toolbar, inline); choose by how people navigate and what the search covers. `[talk: Design intuitive search experiences, 2026]`

| Placement | Use when | Notes |
|---|---|---|
| Search tab, standard | Rich content people explore | Opens a landing page with suggestions and categories `[search-fields]` |
| Search tab, button appearance | People know what they want | Focuses the field and raises the keyboard; returns to the previous tab on exit `[search-fields]` |
| Bottom toolbar | Search is a priority and there is room | Preferred; field rises over the keyboard; can start as a button when more than two other items `[search-fields]` `[talk: Design intuitive search experiences, 2026]` |
| Top toolbar | Content at the bottom matters (Wallet-style stack) or no bottom toolbar | Button animates into a field `[search-fields]` |
| Inline field | Search scoped to one view | Above the list; consider pinning when scrolling `[search-fields]` |

- **Keep the core field parts:** leading icon, placeholder, clear button, and Cancel while focused on iOS. `[talk: Design intuitive search experiences, 2026]`
- **Show recent searches, let people delete them, make suggestions look distinct from typed text, and show a search-specific empty state that echoes the query.** `[talk: Design intuitive search experiences, 2026]`
- **On iPad keep search consistent with Mac:** trailing toolbar field for split views, top of sidebar to filter the sidebar, or a sidebar/tab item for a dedicated discovery area. Leave the field unfocused on arrival when only a virtual keyboard is available. `[search-fields]`

## Modality

| Need | Use | Not |
|---|---|---|
| Extra choices tied to an intentional action | Action sheet `[action-sheets]` `[alerts]` | Alert or menu `[action-sheets]` |
| Confirm a destructive action | Alert, or action sheet when it adds choices `[alerts]` | A menu item |
| Self-contained task | Sheet | Popover in compact width `[popovers]` |
| Wide-view contextual info | Popover (regular width only) `[popovers]` | Popover in compact views |

- **Sheets: Cancel at the leading edge of the top toolbar, Done at the trailing edge** (single-view sheets); multi-step flows may change button placement per step. `[sheets]`
- **Resizable sheets rest at detents:** large (fully expanded) and medium (about half). Sheets always support large; adding medium allows both; medium-only prevents full height. API: `detents`. `[sheets]`
- **Support the medium detent for progressive disclosure on iPhone** (share sheet), but not for full-height creation (Messages, Mail compose). `[sheets]`
- **Include a grabber on a resizable sheet** (drag or tap to cycle detents; works with VoiceOver). API: `prefersGrabberVisible`. `[sheets]`
- **Support swipe-down dismissal; if there are unsaved changes, confirm with an action sheet.** `[sheets]`
- **On iPad prefer the page or form sheet presentation styles** (`UIModalPresentationStyle`). `[sheets]`
- **Remove `presentationBackground` customizations on sheets** so the system material shows. `[talk: Build a SwiftUI app with the new design, 2025]`
- **Keep alert and action sheet content short enough not to scroll.** `[alerts]` `[action-sheets]`
- **Limit modals stacked on modals;** a close (X) is for light content with no text input. `[talk: Explore navigation design for iOS, 2022]`
- **Menus are for choice, not for confirming deletion; keep primary actions visible.** A menu hung from a button doesn't need a Cancel item. `[talk: Design with iOS pickers, menus and actions, 2020]`
- **Menu layouts:** small (row of four symbol-only items, closely related actions such as Bold/Italic/Underline/Strikethrough), medium (row of three with short labels, e.g. Scan/Lock/Pin), large (default list). API: `preferredElementSize`. `[menus]`
- **Menu icons can be hidden by default in iOS 27 in some contexts;** override with `labelStyle` titleAndIcon (SwiftUI) or `preferredImageVisibility` (UIKit) when the icon carries meaning. `[talk: What's new in SwiftUI, 2026]` `[talk: Modernize your UIKit app, 2026]`
- **Give an item a context menu or an edit menu, not both.** Prefer a graphical preview whose clipping path matches the shape. On iPad a context menu can create new objects (Files: new folder). `[context-menus]`
- **Design edit menus for both styles:** compact horizontal for touch, vertical for keyboard or pointer. Move the menu if it covers important content. `[edit-menus]`

## Reach and layout
- **Honor layout margins, safe areas and the keyboard layout guide;** keep key UI visible above the virtual keyboard (`UIKeyboardLayoutGuide`). `[virtual-keyboards]`
- **Custom controls above the keyboard must be relevant to the task;** use Liquid Glass for them if the rest of the app does, or a standard toolbar, which adopts it. Tools: `inputAccessoryView`, `ToolbarItemPlacement`. `[virtual-keyboards]`
- **Launch in the current orientation if both are supported;** a landscape-only app must work for both landscape directions. `[launching]`
- **Keep the default one-swipe exit from a full-screen app;** defer system gestures (`preferredScreenEdgesDeferringSystemGestures`, two swipes) only if accidental exits happen. `[going-full-screen]`
- **Avoid dynamic collection layout changes while people are interacting,** unless the user caused them. `[collections]`
- **Hit regions are at least 44x44 pt** on iOS and iPadOS; 60x60 pt is visionOS only. `[buttons]` `[accessibility]`
- See `layout.md` for margins and size classes, `typography.md` for Dynamic Type (default 17 pt body, 11 pt minimum on iOS/iPadOS `[typography]`).

## Controls and content specifics
- **Switch toggle only in a list row (no label needed);** outside lists use a toggle button, e.g. a filter button that highlights when active, with no explanatory label. Default switch green; change it only if necessary and keep contrast. `[toggles]`
- **Text fields:** Clear button at the trailing end; leading end shows purpose, trailing end extra features. `[text-fields]` Show the keyboard type matching the content. `[text-views]`
- **Date pickers:** compact (button in accent color that opens a modal), inline (calendar), wheels, automatic; modes date, time, date and time, countdown timer (max 23 h 59 min; not in inline or compact). Use compact when space is tight. `[pickers]`
- **Segmented control for closely related subviews;** a tab bar for separate sections. `[segmented-controls]`
- **Don't use a slider for audio volume;** use a volume view. `[sliders]`
- **Lists:** an info (detail disclosure) button reveals more about a row, never navigation; use a disclosure indicator to drill in. Avoid an index on tables with trailing controls. `[lists-and-tables]`
- **Pull-down More button for items without prominent positions;** it can hurt discoverability. `[pull-down-buttons]`
- **Button with a slow action:** show an activity indicator inside the configured button, optionally change the label ("Checkout" to "Checking out…"). `[buttons]`
- **Refresh control: also refresh automatically;** a title only when it adds value (e.g. last updated). API: `UIRefreshControl`. `[progress-indicators]`
- **Page controls:** don't animate transitions while scrubbing; minimal background style shouldn't support scrubbing; don't also show a scroll indicator on the same axis. API: `UIPageControl`. `[page-controls]` `[scroll-views]`
- **Backgrounds:** use system or grouped sets by whether the table is grouped; primary/secondary/tertiary for nesting. In Dark Mode prefer system backgrounds, which move from base to elevated for popovers and sheets. `[color]` `[dark-mode]` (see `color.md`)
- **Content-layer materials:** ultra-thin, thin, regular, thick remain for the content layer; avoid quaternary vibrancy on thin and ultra-thin. `[materials]`
- **Haptics:** standard controls already play them; otherwise notification, impact, selection feedback generators (`UIFeedbackGenerator`). `[playing-haptics]` (see `motion-haptics.md`)
- **Undo:** don't redefine three-finger swipe or shake; describe the operation in a word or two ("Undo Name"). `[undo-and-redo]`
- **Document apps:** system document launcher since iOS 18 (title card with two buttons, background, accessories, file browser sheet); keep background distinct and animation gentle. API: `DocumentGroupLaunchScene`. `[file-management]`

## iPad windows and multitasking
- **Two modes, chosen by the user in Multitasking & Gestures settings:** full screen (switch with the app switcher) or windowed (freely resizable, multiple windows, size and position remembered). `[windows]`
- **Apps get no signal about the multitasking mode;** design every layout to adapt gracefully. `[multitasking]`
- **Treat each document as its own window and give every window a unique, descriptive name** (e.g. the document title). `[talk: Elevate the design of your iPad app, 2025]`
- **Don't let window controls overlap toolbar buttons.** The controls sit at the leading edge of the toolbar when windowed; move leading buttons inward instead of hard-placing them on the edge. (Wrap the toolbar around the controls rather than reserving a safe area above it.) `[windows]` `[talk: Elevate the design of your iPad app, 2025]`
- **Open new windows deliberately,** not by default; offer "open in new window" in a context menu or File menu (`OpenWindowAction`). A pinch can expand an item into a window (`UIWindowScene.ActivationInteraction`); single-file preview can use `QLPreviewSceneActivationConfiguration` (needs multi-window support). `[windows]`
- **Use "window" in user-facing text,** not "scene". `[windows]`
- **Picture in Picture for video and FaceTime works full screen or windowed;** iPhone has it too. `[multitasking]`
- **Scene lifecycle is required with the latest SDKs;** without it the app won't launch. `UIRequiresFullscreen` now means discrete resizing that honors supported orientations. `[talk: Modernize your UIKit app, 2026]`

## iPad menu bar
- **iPadOS has a menu bar, hidden until revealed** (pointer to the top edge or swipe down); it takes the status bar's vertical space and is centered. `[the-menu-bar]`
- **Differences from Mac:** no Apple menu, no menu bar extras, no About/Services/hide items; window controls live in the bar when full screen. `[the-menu-bar]`
- **Use the standard menu order and standard shortcuts** (YourAppName, File, Edit, Format, View, app-specific, Window, Help). `[the-menu-bar]`
- **Every function must also be reachable from the UI,** since the bar is often hidden; give a non-menu route to anything behind a dynamic menu item (only with a hardware keyboard). Don't use the bar as a catch-all. `[the-menu-bar]`
- **Reserve YourAppName > Settings for your page in iPadOS Settings;** an in-app preferences area gets a separate item beneath. `[the-menu-bar]`
- **Add each tab as a View menu item,** ideally with key bindings. `[the-menu-bar]`
- **Group items into submenus more than on Mac;** iPad rows are taller. `[the-menu-bar]`
- **Order custom menu items by frequency, group related actions, add symbols and shortcuts to the common ones; never hide items, dim them.** `[talk: Elevate the design of your iPad app, 2025]`
- API: `UIKeyCommand`, `UIMenuBuilder`, `UICommand`, `CommandMenu`. `[mac-catalyst]` `[the-menu-bar]`

## Keyboard and focus (iPad)
- **Support Tab and arrow-key navigation.** Tab moves between focus groups (sidebar, grid, list); arrows move within a group. `[focus-and-selection]`
- **Show focus with the halo (focus ring) or the highlighted appearance (accent text, not a focus effect).** Customize the halo for custom shapes (`UIFocusHaloEffect`); focus order follows reading order. `[focus-and-selection]`
- **Define stacks as one focus group** (`focusGroupIdentifier`) and set a primary item by raising priority (`UIFocusGroupPriority`). `[focus-and-selection]`
- **Offer shortcuts for common actions;** the Command-hold overlay is where iPad users look for them. `[mac-catalyst]`

## Pointer (iPad)
- **The pointer adds to touch; it doesn't replace it.** The system adapts its shape and effects; the new pointer tracks 1:1 and doesn't magnetize. `[pointing-devices]` `[talk: Elevate the design of your iPad app, 2025]`
- **Match the effect to the element:** highlight (a Liquid Glass shape) for a group of controls in a glass container; lift for a standalone glass control or a small opaque element; hover (custom scale, tint, shadow) for large elements. `[pointing-devices]`
- **Defaults:** highlight on bar buttons, tab bars, segmented controls, edit menus; lift on standalone glass controls, app icons, Control Center buttons. `[pointing-devices]`
- **Add about 12 pt of padding around bezeled elements and about 24 pt around elements without a bezel;** make hit regions contiguous for custom bar buttons. `[pointing-devices]`
- **Prefer system effects for custom elements that act like standard ones;** no decorative effects; keep custom shapes simple; no instructional text; scale only where neighbors aren't crowded (never shadow without scale). `[pointing-devices]`
- **Let the pointer reveal minimized or auto-hiding controls** (collapsed Safari toolbar, video controls). `[pointing-devices]`
- **Support multiple selection by band drag in custom views** (`UIBandSelectionInteraction`); treat pointer and finger the same unless precision adds value (scrubber click). `[pointing-devices]`
- **Pointer accessories** (`UIPointerAccessory`) are small, simple images; transition them to show state changes (plus to circle.slash). `[pointing-devices]`
- Also: keep modifier-key drags the same for touch and pointer. `[pointing-devices]`

## Apple Pencil
- Pencil, touch and keyboard combine; design flows that use more than one (e.g. Pencil plus touch in a drawing app). See `inputs.md` for Apple Pencil and Scribble. `[designing-for-ipados]` `[talk: Designed for iPad, 2020]`

## Gestures
- **Standard extras on iOS/iPadOS:** three-finger swipe (undo left, redo right), three-finger pinch (copy in, paste out), shake (undo/redo), four-finger swipe to switch apps (iPad only). Don't redefine them. `[gestures]` `[undo-and-redo]`
- **Allow simultaneous recognition only when it helps** (games with joystick and buttons). `[gestures]`
- **Reveal list-row actions with swipes** and always offer another route. `[designing-for-ios]` `[judgment]`
- **Drag and drop on iPad:** support adding items to a drag in progress and accept multiple drops. `[drag-and-drop]`

## System features
- **Lock Screen widgets** follow complication rules: useful info, not a launcher; support Always-On (reduced luminance, enough gray contrast). Use Live Activities for real-time updates. `[widgets]`
- **StandBy/CarPlay:** small widget scaled up with the background removable; large glanceable text, little reliance on color; red tint in low light. `[widgets]`
- **App Shortcuts:** order by importance; each uses an SF Symbol or preview image. `[app-shortcuts]`
- See `system-experiences.md`.

## Key numbers

| Value | Platform | Slug |
|---|---|---|
| Hit region at least 44x44 pt | iOS, iPadOS | `buttons`, `accessibility` |
| Body 17 pt default, 11 pt minimum | iOS, iPadOS | `typography` |
| Default tab list when customizable: five or fewer | iPadOS | `tab-bars` |
| Sheet detents: large = full height, medium ≈ half | iPhone | `sheets` |
| Menu small layout: 4 items in top row; medium: 3 | iOS, iPadOS | `menus` |
| Pointer padding ≈12 pt (bezeled), ≈24 pt (no bezel) | iPadOS | `pointing-devices` |
| Countdown picker max 23 h 59 min | iOS, iPadOS | `pickers` |
| Mac Catalyst iPad idiom scale 77% (17 pt becomes 13 pt) | iPadOS to macOS | `mac-catalyst` |

## What's new in 26 and 27
- **iOS/iPadOS 26 (June 2025):** Liquid Glass floating tab bar, toolbars and sheets; tab bar minimize and bottom accessory; search tab and bottom search; iPadOS windowing and menu bar (HIG updated 9 June 2025). `[tab-bars]` `[windows]` `[the-menu-bar]`
- **June 2026:** search as a tab, scroll edge effects, adaptable sidebar guidance updated; design principles reintroduced 8 June 2026. See `whats-new.md`. `[search-fields]` `[sidebars]`
- **iOS 27:** refined glass applies on recompile; menu icons hidden in some contexts; toolbars need overflow design; `prominentTabIdentifier` / prominent tab role puts a tab at the bottom trailing edge; `sidebar.preferredPlacement` opts iPhone into a sidebar; every app must be resizable. `[talk: What's new in SwiftUI, 2026]` `[talk: Modernize your UIKit app, 2026]`
- **iPhone Duo (9 Sep 2026):** two displays, size classes per display, reserved regions; see `iphone-duo.md`. `[designing-for-iphone-duo]`
- **Brand identity:** keep it in the content layer; use tint for primary actions, unread badges, new-message creation and the selected tab. `[talk: Communicate your brand identity on iOS, 2026]`

## Port to this platform checklist
1. Pick the root container: tab bar (default), sidebar-adaptable on iPad, or a push stack; keep the same sections on both devices. `[sidebars]`
2. Strip custom bar backgrounds, borders and solid toolbar fills; move color into content. `[talk: Communicate your brand identity on iOS, 2026]`
3. Put the primary action trailing and prominent; one per screen; overflow the rest. `[toolbars]`
4. Replace popovers with sheets in compact widths; add detents and a grabber. `[popovers]` `[sheets]`
5. Move frequent controls toward the bottom on iPhone; use search at the bottom if it is a priority. `[designing-for-ios]` `[search-fields]`
6. Test at every width, in Split View/windowed iPad and in Dynamic Type extremes; no idiom or orientation checks. `[talk: Modernize your UIKit app, 2026]`
7. On iPad add keyboard shortcuts, menu bar commands, focus groups, pointer effects and drag and drop. `[the-menu-bar]` `[focus-and-selection]`
8. Make every hit region at least 44x44 pt; use real gestures for back and row actions. `[buttons]`
9. Check light, dark, increased contrast and Reduce Transparency. See `accessibility-inclusion.md`. `[judgment]`

## Mistakes
- A bottom tab bar replicated as a custom colored bar, or glass applied to cards and lists (glass is for the navigation layer; see `liquid-glass.md`). `[materials]`
- Popovers on iPhone; alerts used where an action sheet is expected; scrolling alerts. `[popovers]` `[alerts]` `[action-sheets]`
- A sidebar shown in compact width, or a sidebar and tab bar together. `[split-views]` `[talk: Designed for iPad, 2020]`
- iPad apps that are scaled-up iPhone layouts with a centered column and no sidebar, keyboard or pointer support. `[designing-for-ipados]`
- Menu bar commands missing or hidden instead of dimmed; features reachable only from the menu bar. `[the-menu-bar]`
- Fixed widths, breakpoints per device name, orientation checks. `[talk: Modernize your UIKit app, 2026]`
- Using 007AFF blue or an 8-pt grid as "Apple rules" (neither is current HIG; see `color.md`, `layout.md`). `[judgment]`
