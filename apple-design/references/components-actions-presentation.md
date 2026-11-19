# Components: Actions and Presentation

> **Sources:** HIG `buttons`, `menus`, `context-menus`, `edit-menus`, `pull-down-buttons`, `pop-up-buttons`, `the-menu-bar`, `dock-menus`, `home-screen-quick-actions`, `activity-views`, `ornaments`, `sheets`, `alerts`, `action-sheets`, `popovers`, `panels`, `windows`, `page-controls`, `scroll-views` (snapshot 19 Nov 2026) ·
> Talks: Design with iOS pickers, menus and actions (2020), Elevate the design of your iPad app (2025), Build a SwiftUI app with the new design (2025), Get to know the new design system (2025), Meet Liquid Glass (2025), What's new in SwiftUI (2026), Modernize your UIKit app (2026), Modernize your AppKit app (2026), Explore navigation design for iOS (2022), Design with SwiftUI (Meet with Apple 270) ·
> Web equivalents named in this file are `[judgment]` (common practice, not Apple rules) ·
> **Live check:** `python3 scripts/hig.py get <slug>`

Use this file to pick the right control for an action, the right surface for a choice or a task, and to apply the rules and numbers for each. Glass materials, bars and edge-effect styling live in `liquid-glass.md`; navigation containers (tab bars, sidebars, toolbars) live in `navigation-structure.md`.

## Contents

- Choosing the component (decision table)
- Buttons: styles, roles, specs, platforms
- Menus (general rules, icons, layouts)
- Pull-down and pop-up buttons
- Context menus and edit menus
- macOS menu bar (standard menus, shortcuts, extras) and Dock menus
- Home Screen quick actions
- Activity views (share sheet)
- Sheets
- Alerts
- Action sheets
- Popovers
- Panels (macOS)
- Windows
- Ornaments (visionOS)
- Page controls
- Scroll views and scroll edge effects
- Cross-cutting mistakes

## Choosing the component

| You need to… | Use | Not |
|---|---|---|
| Trigger one instant action | Button | Menu with one item |
| Offer 3+ commands tied to one button's purpose | Pull-down button (menu) | A row of small buttons |
| Pick one option from a flat, mutually exclusive list | Pop-up button | Pull-down button |
| Offer commands for a selected item, hidden by default | Context menu | The only place the command lives |
| Edit/copy/select text or content | System edit menu | Custom copy of the same commands |
| Ask a question after an intentional action (save or discard?) | Action sheet (`confirmationDialog`) | Alert or menu |
| Tell people about a problem or confirm an uncommon irreversible action | Alert | Popover, banner on launch |
| Run a scoped task related to the current context | Sheet | A stack of sheets |
| Show a little transient info or a few controls near a control | Popover (regular width) | Popover in compact width; popover for warnings |
| Persistent supplementary tools for a document (macOS) | Panel / inspector | Sheet |
| Share, copy, print, act on content | System share sheet (activity view) | A second custom share button |
| Page through an ordered, flat list | Page control | Page control for hierarchy |

## Buttons

**Use when** an action happens instantly. **Avoid** using a button for state (see toggles), for a choice list (pop-up button) or for navigation that needs a drill-down. Web: `<button>`; links for navigation. `[buttons]`

**Rules**
- **Give every button three clear attributes: style, content, role.** Style is size/colour/shape, content is symbol and/or text, role is system semantics (normal, primary, cancel, destructive). `[buttons]`
- **Use the prominent style for the most likely action in a view, and keep prominent buttons to one or two per view.** The system applies the accent colour to the background; more than two raises cognitive load. `[buttons]`
- **Mark the preferred choice with style, not size.** Same-sized buttons read as one coherent set; mixed sizes look inconsistent. Give the preferred option the more prominent style and the rest a less prominent one. `[buttons]`
- **Assign the primary role to the button people are most likely to choose.** In a sheet, editable view or alert, the primary role also lets Return confirm and close. `[buttons]`
- **Never give the primary role to a destructive action, even when it is the most likely choice.** People pick prominent buttons without reading; destructive buttons use system red instead. `[buttons]`
- **Always give a custom button a press state.** Without one it feels unresponsive. `[buttons]`
- **Keep the hit region at least 44x44 pt (60x60 pt in visionOS).** This holds for finger, pointer, eyes or remote; leave space around the button so it reads as separate. `[buttons]`
- **Avoid accent-coloured button labels over colourful content.** If the content layer is already bright, keep the default monochrome label on glass. `[buttons]` See `color.md`, `liquid-glass.md`.
- **Prefer familiar icons for familiar actions** (e.g. `square.and.arrow.up` for share); use text when a short label is clearer. Labels: title-style capitalisation, start with a verb ("Add to Cart"). `[buttons]`
- **Reserve one prominent button for one action per screen in toolbars.** "If everything is important, nothing is important." `[talk: Design with SwiftUI (Meet with Apple 270)]`
- **Don't group a symbol button with a text button** (e.g. Select beside a share icon) in a glass toolbar group. `[talk: Get to know the new design system, 2025]`

**Roles**

| Role | Meaning | Appearance |
|---|---|---|
| Normal | No special meaning | Standard |
| Primary | Default button, most likely choice | App accent colour |
| Cancel | Cancels the current action | Standard |
| Destructive | May destroy data | System red |

**Specs** `[buttons]`

| Item | Value | Platform |
|---|---|---|
| Hit region (general rule) | 44x44 pt; 60x60 pt in visionOS | Buttons page; per-platform default/minimum control sizes (macOS 28/20 pt, tvOS 66/56 pt) in `accessibility-inclusion.md` |
| Minimum hit region | 60x60 pt | visionOS |
| visionOS sizes | Mini 28, Small 32, Regular 44, Large 52, Extra large 64 pt | visionOS |
| visionOS circular sizes | all five; capsule text-only: Small–Large; capsule text+icon: Regular, Large; rounded rectangle: Small–Large | visionOS |
| visionOS spacing | Centres at least 60 pt apart; add 4 pt padding around buttons 60 pt or larger | visionOS |
| macOS image button padding | About 10 pixels between image and button edge | macOS |

**Platforms**
- **iOS/iPadOS:** a button can show an activity indicator for slow actions; change the label too ("Checkout" → "Checking out…"). `[buttons]`
- **macOS:** push buttons are standard and can be the default button; add a trailing ellipsis when the button opens another window, view or app; consider spring loading. Use flexible-height push buttons only for two-line or tall content. Square buttons carry symbols (not text), sit inside or under their view, never in the toolbar or status bar. Help buttons: one per window, circular question mark, no introducing text, lower corner (opposite the dismissal buttons in a dialog; lower-left or lower-right in a settings pane); open the topic for the current context. Image buttons live in views, not the window frame; label below the image. `[buttons]`
- **visionOS:** prefer buttons with a visible background; use the thin material over a glass window and glass material when floating in space. Avoid a custom white fill with black content (reserved for the toggled state). Prefer circle or capsule; rounded rectangle in vertical stacks, capsule in horizontal rows. Standard controls give the audible feedback; visionOS has no haptics. Custom hover effects are not supported on buttons. `[buttons]`
- **watchOS:** inline buttons are capsules; use a toolbar for corner buttons; prefer full-width buttons for primary actions; give stacked one- and two-line buttons the same height. `[buttons]`

**Build** SwiftUI `Button`, `ButtonBorderShape` (`circle`, `roundedRectangle`, `capsule`); UIKit `UIButton`, `UIButton.Configuration` with `.glass()` and `.prominentGlass()`; AppKit `NSButton` (`NSButton.BezelStyle.flexiblePush`, `.smallSquare`, `isBordered`). `[buttons]` `[talk: Build a UIKit app with the new design, 2025]`
Web: native `<button>`, capsule radius, a filled accent button for the single primary action, a visible `:active` state.

**Mistakes** Three equally filled "primary" buttons; a red filled "Delete" as the default; a tiny 28 pt tap target; a big and a small button side by side to rank them; icon-only buttons with no accessible name.

## Menus (general rules)

**Use when** you need a space-efficient list of commands, options or states. Web: `<menu>`/ARIA `menu` for command lists; `<select>` only for pop-up-style choice. `[menus]`

**Rules**
- **Write each label as a clear, short verb or verb phrase** (View, Close, Select). Use title-style capitalisation and drop articles ("View Settings", not "View the Settings"). `[menus]`
- **Show unavailable items dimmed; keep a menu available even when all items are unavailable.** Context menus differ (see below). `[menus]`
- **Append an ellipsis (…) when the action needs more input** before it completes. `[menus]`
- **List important or frequent items first, group related items with separators, and keep logically related commands together** even when their importance differs (Paste and Match Style stays with Paste). `[menus]`
- **Keep menus short.** Split into more menus or use a submenu; long scrolling menus are fine only for user-generated content such as History or Bookmarks. `[menus]`
- **Use submenus sparingly, one level deep, about five items or fewer.** Consider a submenu when a term repeats in more than two items of a group ("Sort by"). A submenu stays available when its items are unavailable. Prefer a submenu to indentation. `[menus]`
- **For toggles, prefer one changeable label (Show Map / Hide Map), add a verb if unclear (Turn HDR On), or show both items; use a checkmark for attributes in effect; offer a "Plain"-style item to clear many attributes.** `[menus]`
- **Order custom menus by frequency, not alphabetically; group, add symbols and shortcuts to common actions.** Never hide menu items or whole menus; dim inactive ones. `[talk: Elevate the design of your iPad app, 2025]`
- **Menus are for choosing, not for hiding every action.** Keep primary actions visible; use menus for disambiguation, navigation, selection and secondary actions. Tapping outside dismisses a menu, so no Cancel item is needed. `[talk: Design with iOS pickers, menus and actions, 2020]`

**Icons (updated 8 Jun 2026; icon guidance first added 28 Jul 2025)** `[menus]`
- **Use menu-item icons sparingly and with purpose.** Good uses: the most common actions and key features, file-system locations, connected devices, visual concepts (rotate, flip), user content (folders, documents). Skip the icon if none clearly fits.
- **Apply one treatment per group: icons on every item in the group, or on none.** Different groups in one menu may differ.
- **Use the system's standard icons for common actions (Share, Print, Search, Copy, Delete) wherever they appear.** See `icons-symbols-imagery.md`.
- **Expect menu icons to be hidden by default in some iOS 27 contexts** (menu bars on iPadOS/macOS). Opt in with SwiftUI `labelStyle` `titleAndIcon` or UIKit `preferredImageVisibility`; check any layout that depends on icons. `[talk: What's new in SwiftUI, 2026]` `[talk: Modernize your UIKit app, 2026]`
- The June 2026 changelog line names the icon update but does not say what changed; treat the talks above as the observable behaviour and re-fetch `menus` for exact wording. `[menus]`

**Platforms**
- **iOS/iPadOS layouts:** Small = row of four icon-only items above the list (only for closely related actions such as Bold, Italic, Underline, Strikethrough); Medium = row of three items with icon above short label (Notes: Scan, Lock, Pin); Large (default) = a plain list. `[menus]`
- **visionOS:** small and large layouts; show a menu near the content it controls; prefer the subtle breakthrough effect (`automatic` resolves to `subtle`); `prominent` can cause discomfort; `none` can hide the menu behind 3D content. `[menus]`
- **Games:** use the platform's default navigation method; keep tap targets and text readable when scaling. Keyboard hints are rare in game menus. `[menus]`

**Build** SwiftUI `Menu`; UIKit `UIMenu` with `preferredElementSize`; "Menus and shortcuts" (UIKit); AppKit "Menus". `[menus]`

## Pull-down and pop-up buttons

| | Pull-down button | Pop-up button |
|---|---|---|
| Menu contains | Commands/items tied to the button's action | Flat list of mutually exclusive options |
| After choosing | Menu closes, action runs | Menu closes, button label shows the choice |
| Multiple selection / submenu | Allowed | Not allowed |
| Web | Disclosure/menu button | `<select>` |

**Pull-down rules** `[pull-down-buttons]`
- **Use a pull-down button for commands directly related to the button** (Add → what to add, Sort → attribute, Back → pick a place to revisit).
- **Don't put all of a view's actions in one pull-down.** Primary actions must stay discoverable.
- **List at least three items** so the interaction is worth it; use buttons or toggles for one or two. Don't make the list so long it slows people down.
- **Add a menu title only if it adds meaning.**
- **Flag destructive items (red text) and ask for confirmation.** Choosing one shows an action sheet (iOS) or popover (iPadOS) with confirm and cancel.
- **Add an icon only when it clarifies**; use SF Symbols.
- **iOS/iPadOS:** a More (ellipsis) pull-down suits items without a prominent spot, but hurts discoverability; weigh convenience against that. Touch and hold on a button can also reveal a menu (Safari Tabs).

**Pop-up rules** `[pop-up-buttons]`
- **Use a pop-up button for a flat list of mutually exclusive options or states** that affect content or the surrounding view. Switch to a pull-down for actions, multiple selection or a submenu.
- **Provide a useful default selection.** Make options predictable before opening (introductory label or descriptive button label).
- **Consider one when space is tight.** Add a "Custom" option for occasional extras, with explanatory text under the list if needed.
- **iPadOS:** in a popover or modal view, consider a pop-up button instead of a disclosure indicator for a small, well-defined set of options.

**Build** Pull-down: SwiftUI `MenuPickerStyle` (shared), UIKit `showsMenuAsPrimaryAction`, AppKit `pullsDown` on `NSPopUpButton`. Pop-up: SwiftUI `MenuPickerStyle`, UIKit `changesSelectionAsPrimaryAction`, AppKit `NSPopUpButton`. `[pull-down-buttons]` `[pop-up-buttons]`

## Context menus

**Use when** people select or long-press an item and need its most relevant commands. **Avoid** as the only place a command appears. Web: custom `contextmenu` handler only where the platform pattern fits; never replace the browser menu for text. `[context-menus]`

**Rules** `[context-menus]`
- **Prioritise relevance; aim for a small number of items.** No advanced or rarely used commands (Mail's message menu has Reply and Move, not mailbox management).
- **Support context menus consistently across the app** or people won't know where they exist.
- **Always mirror context-menu commands in the main interface** (iOS toolbar, macOS menu bar).
- **Keep submenus to one level**, with an intuitive title.
- **Hide unavailable items; don't dim them.** macOS exception: Cut, Copy and Paste may appear unavailable.
- **Put the most frequent items where people meet them first**, which may mean reversing order when the menu opens upward.
- **Keep keyboard shortcuts in the main menus, not in context menus.**
- **Use no more than about three separator groups.**
- **List destructive items last and mark them destructive (red) in iOS, iPadOS, visionOS.**
- **Give a menu a title only if it clarifies the effect** (e.g. count of selected messages). Use familiar system icons.

**Platforms**
- **iOS/iPadOS:** provide either a context menu or an edit menu for an item, not both. A context menu can show a preview; prefer a graphical preview of the real target and match the clipping path to its shape so corners don't change while animating. iPadOS: a long press or secondary click in empty space can create new objects (Files, new folder).
- **macOS:** called a "contextual" menu; opened by Control-click or secondary click.
- **visionOS:** consider a context menu over a panel or inspector window for frequent functions; avoid a menu taller than the window (it can cover window controls and the Share menu).
- Not in watchOS. tvOS: no extra guidance.

**Build** SwiftUI `contextMenu(menuItems:)`; UIKit `UIContextMenuInteraction`, `UIContextMenuInteractionDelegate`, `UIMenuElement` destructive attribute; AppKit `popUpContextMenu(_:with:for:)` (also `defaultMenu` and `menu(for:)` on `NSView`). `[context-menus]` `[talk: Modernize your AppKit app, 2026]`

## Edit menus

**Use when** content is selected (text, images, files, contacts, map locations). **Rule of thumb:** use the system menu. `[edit-menus]`

**Rules** `[edit-menus]`
- **Prefer the system edit menu and the system gestures that reveal it** (touch and hold, pinch and hold in visionOS, secondary click). Don't invent a custom reveal.
- **Offer only commands relevant to the context**; remove or dim the rest (no Copy with no selection, no Paste with nothing to paste).
- **Put custom commands next to related system ones**, keep them few, and use short verb labels.
- **Let people select and copy non-editable content text, but not control labels.**
- **Support undo and redo.** Edit menus don't ask for confirmation.
- **Avoid separate controls that duplicate edit-menu commands.**
- **Distinguish deletion commands** (Delete vs Cut, which also copies to the pasteboard).

**Platforms**
- **iOS:** compact horizontal list on touch, with a trailing chevron to expand into a context menu. **iPadOS:** compact style for touch, context-menu style for keyboard/pointer — support both. **macOS:** context menu plus the Edit menu in the menu bar. **visionOS:** horizontal bar via pinch and hold, or context menu. Not in tvOS or watchOS.
- **iOS/iPadOS placement:** default is above or below the selection with a pointer; you can move the menu, not change its shape.

**Build** UIKit `UIEditMenuInteraction`, `UIResponderStandardEditActions`; AppKit `NSMenu`. `[edit-menus]`

## The macOS menu bar

**Use when** building a Mac or iPad app that exposes all commands. Web: for a web app that imitates a desktop app, a top menu strip; otherwise skip. `[the-menu-bar]`

**Anatomy, in order:** Apple menu (macOS only, leading, can't change) · *YourAppName* · File · Edit · Format · View · app-specific menus · Window · Help · menu bar extras (macOS only, trailing). `[the-menu-bar]`

**Rules** `[the-menu-bar]`
- **Support the default system menus and their order.** The system implements many standard items for you.
- **Always show the same set of items; disable unavailable ones instead of hiding them.**
- **Support the standard keyboard shortcuts for the standard items** (Copy, Cut, Paste, Save, Print); define custom shortcuts only when necessary (see `inputs.md`).
- **Prefer short, one-word menu titles;** title-style capitalisation if more than one word.
- **Provide app-specific menus for custom commands,** even when they exist elsewhere. This helps discovery, shortcuts and Full Keyboard Access. Reflect the app's hierarchy (Mail: Mailbox, Message, Format) and order menus from most to least general.
- **Show/hide titles reflect the current state** (Show Toolbar / Hide Toolbar).
- **Keep dynamic (modifier-key) items as shortcuts to advanced actions only:** never the only way to do something, mostly in menu bar menus, one modifier key to reveal.

**Standard menus and items (in order)** `[the-menu-bar]`

| Menu | Typical items |
|---|---|
| App | About *App* (first, own group, name ≤16 characters, no version number) · Settings… (app-level only; document-level settings go in File) · custom config items · Services (macOS) · Hide *App* / Hide Others / Show All (macOS) · Quit *App* (Option → Quit and Keep Windows) |
| File | New *Item* · Open · Open Recent (most recent first; names, not paths; Clear Menu) · Close (Option → Close All; Close Tab in tabbed windows) · Close Tab · Close File · Save (autosave; Save sheet offers a format pop-up) · Save All · Duplicate (Option → Save As) · Rename… · Move To… · Export As… · Revert To · Page Setup… · Print… |
| Edit | Undo / Redo (name the target: "Undo Typing") · Cut · Copy · Paste · Paste and Match Style · Delete (not Erase/Clear) · Select All · Find · Spelling and Grammar · Substitutions · Transformations · Speech · Start Dictation and Emoji & Symbols (system adds at bottom) |
| Format | Font (Show Fonts, Bold, Italic, Underline, Bigger, Smaller, Show Colors, Copy Style, Paste Style) · Text (alignment, Writing Direction, Show Ruler, Copy/Paste Ruler). Omit if no formatted text. |
| View | Show/Hide Tab Bar · Show All Tabs / Exit Tab Overview · Show/Hide Toolbar · Customize Toolbar · Show/Hide Sidebar · Enter/Exit Full Screen. Provide it even if only Full Screen applies. |
| Window | Minimize (Option → Minimize All) · Zoom (not for full screen) · Show Previous/Next Tab · Move Tab to New Window · Merge All Windows · Enter/Exit Full Screen (only if no View menu) · Bring All to Front (Option → Arrange in Front) · open windows (alphabetical; no panels). Provide even with one window. |
| Help | Send *App* Feedback to Apple · *App* Help · few additional items after a separator |

- **Prefer Duplicate to Save As / Export / Copy To / Save To**, which don't explain the relationship between original and copy. **Reserve Export As** for formats the app doesn't normally handle. `[the-menu-bar]`
- **Find** may belong in File if the app searches for files or objects. `[the-menu-bar]`
- **View menu vs Window menu:** View customises appearance; Window navigates and manages windows. Neither closes windows; File > Close does. `[the-menu-bar]`

**Platforms**
- **iPadOS:** same menu order and shortcut patterns as macOS; the bar is hidden until revealed (pointer to top edge or swipe down), centred, with no menu bar extras, no Apple menu, no About/Services/app-visibility items; window controls appear in it when full screen. Make every function reachable through UI too; keep dynamic items reachable another way (they need a hardware keyboard). Settings should open the app's page in iPadOS Settings; link an in-app preferences area in a separate item beneath. For tab-based apps, consider listing each tab in the View menu with shortcuts. Use submenus more often (rows are taller). `[the-menu-bar]` `[talk: Elevate the design of your iPad app, 2025]`
- **macOS:** menu bar is visible by default, hides in full screen until the pointer reaches the top. Height 24 pt. `[the-menu-bar]`
- **Menu bar extras (macOS):** use a symbol; click shows a **menu, not a popover**, unless the function is too complex; let people choose whether the extra appears (offer it at setup); don't rely on it being visible; offer the functions elsewhere (Dock menu). `[the-menu-bar]`

**Build** SwiftUI `CommandMenu`, `MenuBarExtra`; UIKit "Adding menus and shortcuts to the menu bar and user interface"; AppKit `NSStatusBar`, `NSHelpManager`, `NSMenuItem` `isAlternate` for dynamic items. `[the-menu-bar]`

## Dock menus (macOS)

- **Make every custom Dock menu item available elsewhere** (menu bar or interface); not everyone uses the Dock menu. `[dock-menus]`
- **Prefer high-value items:** a list of open or recent windows, plus a few actions useful when the app isn't frontmost (Mail: Get New Mail, Compose). Label succinctly, group logically (see Menus). `[dock-menus]`
- **Avoid dynamic items in Dock menus;** they are even harder to discover. `[the-menu-bar]`
- Build: AppKit `applicationDockMenu(_:)`. iOS/iPadOS have no Dock menu; see quick actions. `[dock-menus]`

## Home Screen quick actions (iOS, iPadOS)

**Use when** one to four high-value tasks can start from the app icon. Not in macOS, tvOS, visionOS, watchOS. `[home-screen-quick-actions]`

- **Create quick actions for compelling, high-value tasks.** Most apps should offer at least one; the maximum is four. `[home-screen-quick-actions]`
- **Keep dynamic updates predictable** (recent conversations, location, time of day). `[home-screen-quick-actions]`
- **Write a succinct title that states the result** ("Directions Home", "New Message"); add a subtitle only for context (unread counts). Don't include the app name, keep text short for truncation and localisation. `[home-screen-quick-actions]`
- **Use a familiar SF Symbol or interface icon; never an emoji.** Quick-action icons are monochrome and adapt to Dark Mode. The Quick Action Icon Template is in the iOS/iPadOS design resources. `[home-screen-quick-actions]`
- The system also adds items for removing the app and editing the Home Screen. Icon sits left or right depending on icon position; title and subtitle stay left-aligned in left-to-right languages. `[home-screen-quick-actions]`
- Build: UIKit "Add Home Screen quick actions". `[home-screen-quick-actions]`

## Activity views (share sheet)

**Use when** people share, copy, print or act on content (iOS, iPadOS, visionOS). Not in macOS, where share/action extensions appear via the toolbar Share button, context menu or Finder. Web: `navigator.share()` where supported. `[activity-views]`

**Rules** `[activity-views]`
- **Open it from the system Share button;** don't add another way to the same thing.
- **Don't duplicate common system actions (Print, Copy).** If yours differs, name it specifically ("Print Transaction").
- **Show only activities that make sense;** you can exclude system tasks (you cannot reorder them) and choose which custom tasks appear.
- **Name custom actions with a single verb or short verb phrase;** no company or product name. A share activity shows its title (often a company name) under its icon.
- **Prefer an SF Symbol for custom activities;** a custom icon is centred in about 70x70 pixels.
- **Extensions:** prefer the system compose view for share extensions; keep interaction to a few steps; avoid stacking another modal over an extension (an alert is acceptable); for lengthy work, continue in the background and show progress in the main app; don't notify just because it completed.

**Build** UIKit `UIActivityViewController`, `UIActivity`; Foundation "App Extension Support". `[activity-views]` Web: Web Share API `[judgment]`.

## Sheets

**Use when** a scoped task is closely tied to the current context: collecting information, attaching a file, choosing a save location. **Avoid** for complex or prolonged flows. Web: `<dialog>` modal or bottom drawer; keep focus trapped and return focus on close. `[sheets]`

**Rules** `[sheets]`
- **Use an alternative for complex or long flows:** a full-screen modal (`UIModalPresentationStyle.fullScreen`) for media or multistep editing on iOS/iPadOS; a new window or full screen on macOS; a Full Space in visionOS.
- **Show one sheet at a time from the main interface.** If a sheet opens another, close the first (reopen it after if needed).
- **Use a nonmodal view for supplementary items:** nonmodal sheet (iOS/iPadOS; Notes' format sheet), panel (macOS), split view (visionOS).
- **If you provide Done, pair it with Cancel or Back.** Don't show all three of Cancel, Done and Back together.
- **Button meanings:** Cancel/Close dismisses without saving; Done dismisses after completing or saving; Back goes to a previous step or parent view and never dismisses the sheet.

**Button placement (updated 24 Mar 2026)** `[sheets]`

| Context | Placement |
|---|---|
| Single-view sheet, iOS/iPadOS | Cancel on the leading edge of the top toolbar; Done on the trailing edge |
| Multi-step: first step | Cancel leading, Done trailing (inactive until valid) |
| Multi-step: later step | Back leading, Done trailing (inactive) |
| Multi-step: final step | Back leading, Done active trailing |

The changelog line only says "button placement" changed; the table is what the current page shows. Preferred action sits trailing in bolder weight with a concise affirmative verb, inactive until required fields are filled; Cancel leading; if data was entered, confirm discard with an alert or action sheet. `[talk: Explore navigation design for iOS, 2022]`

**Detents and gestures (iOS/iPadOS)** `[sheets]`
- Two system detents: **large** = fully expanded, **medium** = about half of the fully expanded height. Large is automatic; adding medium lets the sheet rest at both; medium only stops expansion to full.
- **Consider medium for progressive disclosure** (share sheet). Skip it when full height is more useful (Mail and Messages compose open at full height only). Custom detents are allowed.
- **Include a grabber in a resizable sheet.** Dragging or tapping it cycles detents; it also lets VoiceOver users resize.
- **Support swipe-to-dismiss.** If there are unsaved changes, confirm with an action sheet.
- **iPadOS:** prefer the page or form sheet presentation styles (centred, dimmed background).

**Platforms**
- **macOS:** cardlike view floating on the parent window, parent dimmed. Use a sensible default size; allow resizing where useful. Bring the parent forward, but let people use other app windows. Use a panel instead when people input repeatedly and watch results (Find and Replace).
- **visionOS:** floats in front of the parent, dimming it. Don't emerge from the bottom edge; centre in the field of view; avoid covering most of the window; allow resizing.
- **watchOS:** full-screen over content with a blurring material. Use only for a modal task needing custom title or content (otherwise alert or action sheet); keep it brief; if you change the default label prefer an SF Symbol and avoid page-title-like text. 
- **Modal-ness:** always modal in macOS, tvOS, visionOS, watchOS.

**Build** SwiftUI `sheet(item:onDismiss:content:)` (remove `presentationBackground` customisation to get the glass look, `[talk: Build a SwiftUI app with the new design, 2025]`); UIKit `UISheetPresentationController` with `detents` and `prefersGrabberVisible`, `UIModalPresentationStyle`; AppKit `presentAsSheet(_:)`. `[sheets]`

**Mistakes** Stacked sheets; a lone Done button; swipe-dismissal that silently drops edits; custom opaque sheet backgrounds that fight the glass; bottom sheets in visionOS.

## Alerts

**Use when** people need critical information right now: a problem, a data-destroying action, or confirmation of an uncommon important action they initiated. **Avoid** for plain information, for common undoable actions, and at launch. Web: `<dialog role="alertdialog">`. `[alerts]`

**Rules** `[alerts]`
- **Use alerts sparingly;** each one interrupts. Offer only essential information and useful actions.
- **Don't use an alert merely to inform.** Put non-actionable info in context (Mail shows an indicator for an unavailable server).
- **Don't alert for common, undoable destructive actions** (deleting an email). Do alert for uncommon, irreversible ones.
- **Don't show an alert on launch.** Make the info discoverable instead; for a startup problem show cached or placeholder data plus a quiet label.
- **Be direct, neutral and approachable** in the copy; never oblique, accusatory, or masking severity.
- **Title: say what happened, where, and why, in no more than two lines.** Avoid "Error" or "Error 329347 occurred". Complete sentence → sentence-style capitalisation and ending punctuation; fragment → title-style, no ending punctuation.
- **Add informative text only if it adds value;** complete sentences, as short as possible. Don't explain the buttons; if you must, say "choose" and quote the exact button title.
- **Add a text field only if input is needed** (e.g. a secure field for a password).
- **Button titles: one or two words, verb-led, tied to the alert text** ("View All", "Reply", "Ignore"); title-style, no ending punctuation. Always "Cancel" for cancelling.
- **Avoid "OK" as the default button unless the alert is purely informational,** and avoid Yes/No. Prefer "Erase", "Convert", "Clear", "Delete".
- **Place buttons by expectation:** default/most likely button on the trailing side of a row or top of a stack; Cancel on the leading side of a row or bottom of a stack.
- **Use the destructive style for a destructive action people did not deliberately choose.** When they chose it themselves (Empty Trash), don't mark the confirm button destructive so Return stays convenient.
- **With a destructive action, include a Cancel button, and never make Cancel the default.** If no safe default exists, make no button default. A single default button should be "Done", not "Cancel".
- **Provide alternate ways to cancel:** Escape or Command-Period on a keyboard (iOS, iPadOS, macOS, visionOS), Home Screen exit (iOS, iPadOS), Menu on the tvOS remote.

**Specs** `[alerts]`

| Item | Value |
|---|---|
| Buttons per alert | Up to three |
| Title length | Avoid wrapping beyond two lines |
| visionOS accessory view | Max height 154 pt, corner radius 16 pt |
| Text field | iOS, iPadOS, macOS, visionOS |
| Icon and accessory view | macOS, visionOS |
| Suppression checkbox, Help button | macOS |

**Platforms**
- **iOS/iPadOS:** avoid a scrolling alert (short title, brief message). Use an action sheet for choices related to an intentional action.
- **macOS:** shows the app icon (replaceable); supports suppressing repeats, an accessory view, a Help button. Use a caution symbol (`exclamationmark.triangle`) sparingly, only where extra attention is needed (unexpected data loss), not for save or empty-trash tasks.
- **visionOS:** shown in front of the window in the Shared Space and stays anchored if the window moves; centred in the field of view in a Full Space.

**Build** SwiftUI `alert(_:isPresented:actions:)`; UIKit `UIAlertController`; AppKit `NSAlert` (`accessoryView`). `[alerts]`

## Action sheets

**Use when** an intentional action needs clarifying choices (cancel an email draft: delete or save). **Avoid** for unexpected problems (alert) and for choices people expect to reveal themselves (menu). Web: a bottom action list in a modal `<dialog>`. `[action-sheets]`

**Rules** `[action-sheets]`
- **Use an action sheet, not an alert, for choices tied to an intentional action;** use it, not a menu, on iOS/iPadOS for choices related to an action.
- **Use sparingly;** they interrupt.
- **Keep the title to one line;** provide a message only if necessary.
- **Provide Cancel to reject a data-destroying action,** at the bottom of the sheet (upper-left in watchOS). SwiftUI `confirmationDialog` includes Cancel by default.
- **Make destructive choices prominent:** destructive style, at the top.
- **iOS/iPadOS: avoid a scrolling action sheet.**
- **watchOS:** title, optional message, Cancel plus buttons; styles Default, Destructive, Cancel; no more than four buttons including Cancel (so at most three extras).
- Not supported in visionOS. Menus that trigger a destructive item lead to an action sheet (iOS) or popover (iPadOS). `[pull-down-buttons]`

**Build** SwiftUI `confirmationDialog(_:isPresented:titleVisibility:actions:)` (works on all platforms), `ButtonRole.destructive`; UIKit `UIAlertController.Style.actionSheet`, `UIAlertAction.Style.destructive`. `[action-sheets]`

## Popovers

**Use when** a small amount of information or a few related tasks should appear transiently beside a control (calendar event popover). **Avoid** in compact iOS/iPadOS views, for warnings, and as a menu bar extra's default. Web: anchored popover (`popover` attribute / non-modal dialog) with an arrow; a bottom sheet on narrow screens. `[popovers]`

**Rules** `[popovers]`
- **Keep content to a few related tasks.** Consider a popover instead of a sidebar or panel when content is needed only briefly.
- **Point the arrow directly at the revealing element; don't cover it or essential content.**
- **Use a Close button (Cancel, Done) only for clarity,** e.g. exit with or without saving. Otherwise it closes on outside click/tap or item selection; keep it open for multiple selection until dismissed.
- **Always save work when a nonmodal popover closes automatically;** discard only on explicit Cancel.
- **Show one popover at a time, never a cascade,** and nothing on top except an alert. Let people switch from one popover to another with one click or tap.
- **Size to fit;** animate any size change so it doesn't look like a replacement.
- **Don't use a popover for warnings** (use an alert). Don't say "popover" in help text.

**Platforms**
- **iOS/iPadOS:** avoid popovers in compact size classes; use a sheet there.
- **macOS:** consider letting people detach a popover into a panel; keep the look nearly the same.
- Not in tvOS or watchOS; visionOS has no extra rules.

**Build** SwiftUI `popover(isPresented:attachmentAnchor:arrowEdge:content:)`; UIKit `UIPopoverPresentationController`; AppKit `NSPopover`. `[popovers]`

## Panels (macOS)

**Use when** a floating tool should stay available beside content: fonts, colours, an inspector. Other platforms use a modal view. `[panels]`

**Rules** `[panels]`
- **Give quick access to controls or information for the current content;** an inspector updates with the selection, while an Info window keeps fixed content (use a regular window for Info). A split view pane is another option for an inspector.
- **Prefer simple adjustment controls** (sliders, steppers) over typing or item selection.
- **Title it with a short noun or noun phrase** in title-style capitalisation; a title bar is needed so people can move it. Refer to it by title in menus ("Show Fonts") and add "window" in help text if needed.
- **Bring panels forward when the app activates; hide them when it is inactive.**
- **Keep panels out of the Window menu's document list;** show/hide commands are fine.
- **Avoid a minimize button.**

**HUD panels** (darker, translucent) `[panels]`
- **Prefer standard panels.** Use a HUD only in media-oriented apps, when a standard panel would obscure essential content, and when you need no controls (apart from the disclosure triangle).
- Keep one style across modes; use colour sparingly; keep HUDs small and out of the way of the content they adjust.

**Build** AppKit `NSPanel`; `hudWindow` style mask. `[panels]`

## Windows

**Use when** apps open content in iPadOS, macOS or visionOS. Web: browser tabs/windows; don't fake window chrome. `[windows]`

**Rules** `[windows]`
- **Adapt windows fluidly to any size** for multitasking and multiwindow use (see `layout.md`). Resizing should not permanently change the layout. `[talk: Elevate the design of your iPad app, 2025]`
- **Open a new window only when it helps** (Mail Compose keeps the message visible). Avoid it as default behaviour; offer "open in new window" in a context or File menu.
- **Don't build custom window frames or controls.** Near-matches feel broken.
- **Say "window" in user-facing copy,** not "scene". Give every window a unique, descriptive name (e.g. the document title). `[talk: Elevate the design of your iPad app, 2025]`
- **Primary window** = main navigation and content; **auxiliary window** = one task, no navigation to other areas, with a close button.

**Platforms**
- **iPadOS:** windows are full screen or freely resizable (user's choice); the system remembers size and position. Windowed apps show window controls at the toolbar's leading edge: don't let leading toolbar buttons collide with them. Consider a gesture (pinch) to open content in a new window; presenting one file with `QLPreviewSceneActivationConfiguration` requires multiwindow support.
- **macOS:** a window is a frame (title bar, controls, toolbar, rare bottom bar) plus a body. States: **main** (frontmost, one per app), **key** (accepts input, one at a time), **inactive** (gray controls, no vibrancy). Custom windows must follow the system appearances. Avoid critical information in a bottom bar (windows get moved off-screen); use it only for small, directly related info (Finder's status bar) and use an inspector for more. Some panels become key only when their title bar or a text field is clicked.
- **visionOS:** default window = upright glass plane (default size **1280x720 pt**, placed about two metres in front, apparent width about three metres); also volume and plain styles. Keep the glass background; choose an initial size that minimises empty space and shape that suits the content; set minimum and maximum sizes; keep 3D depth small in a window (the system clips it) and use a volume for deeper content. Volumes: prefer for rich 3D, use dynamic scaling in general (fixed scaling is the default and suits real-world objects), keep the default baseplate glow unless content is full bleed, offer at most one extra ornament (not on the same edge as the toolbar or tab bar), and choose floor-parallel or tilting alignment based on interaction.
- Not supported in iOS, tvOS, watchOS.

**Build** SwiftUI `WindowGroup`, `OpenWindowAction`, `DefaultWindowStyle`, `PlainWindowStyle`, `VolumetricWindowStyle`; UIKit `UIWindow`; AppKit `NSWindow`. `[windows]`

## Ornaments (visionOS)

**Use when** a window needs frequently used controls or info in a fixed spot without cluttering content. Toolbars and tab bars already appear as ornaments; use `ornament` only for custom components. `[ornaments]`

**Rules** `[ornaments]`
- **Keep an ornament visible** (hide only when diving into content, e.g. video).
- **With several ornaments, prioritise the window's visual balance;** limit the count; move elements back into the window if removing one.
- **Don't make an ornament wider than its window,** or it may collide with side tab bars.
- **Consider borderless buttons** on the default glass; they get the hover effect automatically.
- **Use system toolbars and tab bars** unless you need a custom component.
- Build: SwiftUI `ornament(visibility:attachmentAnchor:contentAlignment:ornament:)`. `[ornaments]`

## Page controls

**Use when** people move through an ordered, flat list of pages (Weather locations). **Avoid** for hierarchy or non-sequential relations (use a sidebar or split view). Not in macOS. Web: carousel dots only with proper `aria` and real buttons. `[page-controls]`

**Rules** `[page-controls]`
- **Centre the control horizontally near the bottom of the view or window.**
- **Don't show too many dots;** more than about 10 are hard to count at a glance, so switch to a grid or similar for more peers.
- **Customise the default dot only when it adds meaning** (`bookmark.fill` for bookmark pages). Keep custom images simple: no negative space, text or inner lines.
- **Use at most two indicator image types** (e.g. a location symbol plus dots). Don't colour indicators; the system colouring keeps the current page distinct.
- **iOS/iPadOS:** dots shrink at the sides when there are more pages than fit; tap the leading or trailing side of the current dot for next/previous, or scrub; iPadOS pointer can target one dot. **Don't animate page transitions during scrubbing,** only for tapping.
- **Background styles:** Automatic (shows on interaction; when it isn't the primary navigation), Prominent (always; only when it is the primary control), Minimal (never; **don't enable scrubbing with it**).
- **tvOS:** use on collections of full-screen peer pages and avoid extra controls (focus). **visionOS:** indicates only, not interactive. **watchOS:** bottom for horizontal paging, beside the Digital Crown for vertical tab views; prefer vertical pagination with one screen height per page.

**Build** SwiftUI `PageTabViewStyle`; UIKit `UIPageControl` (`preferredIndicatorImage`, `setIndicatorImage(_:forPage:)`, `backgroundStyle`, `UIPageControl.InteractionState`). `[page-controls]`

## Scroll views

**Use when** content exceeds its bounds. The scroll view itself has no appearance; the indicator is translucent and platform specific (macOS calls it a scroll bar). Web: native overflow scrolling. `[scroll-views]`

**Rules** `[scroll-views]`
- **Keep default scrolling gestures and shortcuts.** Custom scrolling needs elastic indicators.
- **Make scrollability apparent** (show partial content at the edge).
- **Don't nest scroll views with the same orientation;** crossing orientations is fine.
- **Consider page-by-page scrolling** when it suits content; subtract a small overlap (a line, a row) from the page size to keep context.
- **Scroll automatically only as far as needed** to reveal a new selection, the insertion point, or a drag selection.
- **If you support zoom, set sensible minimum and maximum scale.**
- **iOS/iPadOS:** with page-by-page scrolling consider a page control, and hide the scroll indicator on the same axis.
- **macOS:** use small or mini scroll bars in panels, and one size for all controls there.
- **tvOS:** no scroll indicators; focus drives scrolling. **watchOS:** prefer vertical scrolling with the Digital Crown; tab views give paged scrolling.
- **visionOS:** a small fixed-size indicator at the trailing edge (vertical) or bottom edge (horizontal), with jog-bar dragging; widen tight margins so it doesn't overlap content. **Look to Scroll** (24 Mar 2026): opt in per scroll view for reading or browsing views, not for dense or precise UI; keep it consistent across similar views; make scroll areas full width or height or clearly bounded; remove parallax-style scroll effects first.

**Scroll edge effects (iOS, iPadOS, macOS)** `[scroll-views]`
- **Use a scroll edge effect only when a scroll view sits behind floating UI** such as toolbars. It separates controls from content; it doesn't dim or decorate.
- **Prefer the automatic style.** It gives a more opaque separation for crowded top toolbars, text outside glass controls, and pinned table headers. If you pick the soft style, test legibility widely.
- **Apply one effect per view.** In split views each pane may have one; keep heights consistent.
- Talks: soft is the default on iOS/iPadOS, hard is mostly used on macOS. `[talk: Get to know the new design system, 2025]` The 2026 UIKit talk says `.automatic` no longer switches between soft and hard, and AppKit's automatic style resolves to hard when free-floating text such as the window title is present, so recheck overrides. `[talk: Modernize your UIKit app, 2026]` See `liquid-glass.md`.

**Build** SwiftUI `ScrollView`, `PagingScrollTargetBehavior`, `ScrollEdgeEffectStyle`, `ScrollInputKind` (`look`); UIKit `UIScrollView`, `UIScrollEdgeEffect.Style`; AppKit `NSScrollView`, `NSScrollEdgeEffectStyle`. `[scroll-views]`

## Cross-cutting mistakes

- Hiding all primary actions in a More menu; removing the command from the main UI because it is in a context menu. `[pull-down-buttons]` `[context-menus]`
- Using an alert where an action sheet, inline message or undo would do; alerts on launch. `[alerts]` `[action-sheets]`
- Warnings in popovers; popovers in compact width; popovers over popovers. `[popovers]`
- Inconsistent menu icons (some items in a group, not others); icons on rarely used items. `[menus]`
- Modal on modal (sheet on sheet). `[sheets]`
- Dimming unavailable items in context menus, or hiding them in the macOS menu bar. `[context-menus]` `[the-menu-bar]`
- Treating glass edge effects as decoration. `[scroll-views]`
