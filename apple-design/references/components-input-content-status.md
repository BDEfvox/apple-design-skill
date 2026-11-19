# Components: input, content and status

> **Sources:** HIG `pickers`, `segmented-controls`, `sliders`, `steppers`, `text-fields`, `toggles`, `color-wells`, `image-wells`, `combo-boxes`, `token-fields`, `virtual-keyboards`, `digit-entry-views`, `lists-and-tables`, `collections`, `boxes`, `disclosure-controls`, `labels`, `outline-views`, `column-views`, `tab-views`, `lockups`, `charts`, `image-views`, `text-views`, `web-views`, `progress-indicators`, `gauges`, `rating-indicators`, `activity-rings` (snapshot 19 Nov 2026) · Talks: Design an effective chart (2022), Design app experiences with charts (2022) ·
> **Live check:** `python3 scripts/hig.py get <slug>`

Use this file to pick the right control for a value, a content container, or a status display, and to get the platform-specific rules right. Buttons, menus, sheets and popovers are in `components-actions-presentation.md`; tab bars, sidebars and search are in `navigation-structure.md`; data-entry flows are in `patterns.md`.

## Contents

- Choosing an input control (decision table)
- Text fields · Text views · Labels
- Virtual keyboards · Digit entry views
- Toggles (switch, checkbox, radio)
- Segmented controls
- Pickers (value and date pickers)
- Sliders · Steppers
- Color wells, image wells, combo boxes, token fields (macOS)
- Lists and tables · Outline views · Column views
- Collections · Lockups (tvOS)
- Boxes · Disclosure controls · Tab views
- Image views · Web views
- Charts
- Progress indicators · Gauges · Rating indicators · Activity rings

## Choosing an input control

| The person must… | Use | Not |
|---|---|---|
| Flip one setting on/off | Switch in a list row (iOS/iPadOS); checkbox or switch (macOS) | Segmented control with On/Off |
| Pick one of 2–5 mutually exclusive options | Segmented control (switch a view or choose a state); radio buttons (macOS, two to five) | A picker wheel |
| Pick one from a short list | Pull-down or pop-up button | A picker (too heavy for a short list) |
| Pick one from a medium-to-long list | Picker | A very long picker; use a list/table |
| Pick from a very large set | List or table (can add an index) | A picker |
| Type a short value | Text field | Text view |
| Type or edit long/styled text | Text view | Text field |
| Type a value or choose a preset (macOS) | Combo box | Text field + separate menu |
| Adjust a value in a range, imprecisely | Slider | Stepper |
| Nudge a value by a fixed increment | Stepper beside a value field | Slider |
| Pick a color | Color well + system color picker | Custom swatch grid (unless needed) |

---

## Text fields
**Use when** you need a small piece of text: a name, an email address. **Avoid when** the input is long or styled: use a text view. `[text-fields]`

**Rules**
- **Show placeholder text as a hint, and keep a separate label.** Placeholder text ("Email", "Password") vanishes once typing starts, so it can't be the only description of the field's purpose. `[text-fields]`
- **Use a secure text field for sensitive data such as passwords.** "Always" per the HIG. `[text-fields]`
- **Size the field to the expected quantity of text.** Width tells people how much to enter. `[text-fields]`
- **Space multiple fields evenly, stack them vertically where you can, and use consistent widths** (first/last name one width, address/city another). `[text-fields]`
- **Keep tab order logical.** The system usually does it for you; customise rarely. `[text-fields]`
- **Validate at the right moment.** Email: when focus moves to another field. User name or password: before focus moves away. If only digits are legal, alert on other characters. `[text-fields]`
- **Use a number formatter for numeric data** (decimal places, percent, currency). Don't assume how a number is presented; formatting varies by locale. `[text-fields]`
- **Choose line-break behaviour on purpose.** Default is clipping; alternatives are wrap by character or word, or truncate with an ellipsis at start, middle or end. Consider an expansion tooltip for clipped text (macOS/visionOS tooltips). `[text-fields]`
- **Show the right keyboard type on iOS, iPadOS, tvOS and visionOS.** See Virtual keyboards. `[text-fields]`
- **Minimise typing on tvOS and watchOS.** Prefer buttons or lists; on watchOS present a text field only when necessary. `[text-fields]`

**Platforms**
| Platform | Detail |
|---|---|
| iOS · iPadOS | Show a Clear button at the trailing end. Use images or system buttons in either end: leading end says what the field is for, trailing end offers extra features (e.g. Bookmarks). `[text-fields]` |
| macOS | Consider a combo box to pair text input with preset choices. `[text-fields]` |
| tvOS · watchOS | Keep entry minimal. `[text-fields]` |

**Build** — SwiftUI `TextField`, `SecureField`; UIKit `UITextField`; AppKit `NSTextField`. Web: `<input>` with a visible `<label>`, correct `type`/`inputmode`/`autocomplete`, `type="password"` for secrets. `[judgment]`

**Mistakes** — placeholder as the only label; password shown in plain text; one generic keyboard for every field; validating an email on every keystroke instead of on leaving the field; fields of identical full width regardless of content.

## Text views
**Use when** text is long, editable, or specially formatted. Use a label for a little read-only text, a text field for a little editable text. `[text-views]`

- **Keep text legible.** Adopt Dynamic Type and test with accessibility options such as bold text. Multiple fonts, colors and alignments are allowed if readability holds. `[text-views]`
- **Make useful text selectable** (error message, serial number, IP address). `[text-views]`
- **Default is leading-aligned, system label color, scrolls when content overflows.** On iOS, iPadOS and visionOS an editable text view raises the keyboard; pick the appropriate keyboard type. `[text-views]`
- **tvOS:** a text view only displays text; editable text uses text fields. `[text-views]`

Build: `Text` (SwiftUI, per the HIG link), `UITextView`, `NSTextView`.

## Labels
A label is static text people can read and often copy, never edit. `[labels]`

**Rules**
- **Use a label for a small amount of non-editable text.** Editable small text: text field. Large text: text view. `[labels]`
- **Prefer system fonts.** Labels support Dynamic Type by default where available; if you restyle or use a custom font, keep it legible. `[labels]`
- **Use the four system label colors for hierarchy.** `[labels]`

| Level | Use | UIKit / AppKit |
|---|---|---|
| Label | Primary information | `label` / `labelColor` |
| Secondary label | Subheading, supplemental text | `secondaryLabel` / `secondaryLabelColor` |
| Tertiary label | Text for an unavailable item or behaviour | `tertiaryLabel` / `tertiaryLabelColor` |
| Quaternary label | Watermark text | `quaternaryLabel` / `quaternaryLabelColor` |

- **Make useful label text selectable** (error text, a location, an IP address). `[labels]`
- **macOS:** an uneditable text field is the label (`isEditable` on `NSTextField`). **watchOS:** use the system date and timer text components; they adapt to available space and update on their own, and suit complications. `[labels]`
- Introductory labels for controls: combo box labels use title-style capitalization with a colon; slider labels use sentence-style capitalization with a colon. `[combo-boxes]` `[sliders]` Writing rules: see `writing.md`. Colors: see `color.md`.

Build: SwiftUI `Label` (icon + title) and `Text`; UIKit `UILabel`.

---

## Virtual keyboards
Not supported in macOS. A virtual keyboard has no keyboard shortcuts. `[virtual-keyboards]`

**Rules**
- **Match the keyboard to the content.** Declaring semantic meaning lets the system supply the right keyboard and refine corrections. `[virtual-keyboards]`
- **Consider customising the Return key type** to clarify the action: for a search field, use the search Return key so it matches other search entry points. `[virtual-keyboards]`
- **Custom input view** (replaces the system keyboard in your app, e.g. Numbers' numeric entry): make sure it clearly helps, or people wonder why they can't get the system keyboard back. Play the standard keyboard sound (`playInputClick()`). `[virtual-keyboards]`
- **Custom keyboard extension** (iOS, iPadOS, tvOS; works systemwide except secure text fields and phone number fields): give an obvious way to switch keyboards (people expect the Globe key behaviour), don't duplicate the system Emoji/Globe and Dictation keys, consider an in-app tutorial, and don't put help content inside the keyboard. If it's only for your app, use a custom input view instead. `[virtual-keyboards]`

**Keyboard types named in the HIG** (pick by input): ASCII capable · ASCII capable number pad · Decimal pad · Default · Email address · Name phone pad · Number pad · Numbers and punctuation · Phone pad · Twitter · URL · Web search. `[virtual-keyboards]`

| Platform | Detail |
|---|---|
| iOS · iPadOS | Use the keyboard layout guide so the keyboard feels part of the interface and key content stays visible (`UIKeyboardLayoutGuide`). Custom controls above the keyboard (input accessory view; `inputAccessoryView`, or `ToolbarItemPlacement` in SwiftUI): keep them relevant to the task. If other views use Liquid Glass, or yours looks out of place, apply Liquid Glass to the container; a standard toolbar adopts it automatically. Use standard padding and the layout guide. `[virtual-keyboards]` |
| tvOS | Linear keyboard with the Siri Remote; a grid keyboard screen appears for other devices and content adapts. A digit entry view shows a digit keyboard. `[virtual-keyboards]` |
| visionOS | System keyboard supports direct and indirect gestures and sits in a separate, movable window; don't plan layouts around its position. `[virtual-keyboards]` |
| watchOS | Keyboard appears if the screen is large enough, otherwise dictation or Scribble; paired iPhone can enter text. You can't change the keyboard type, but set the content type so the system can help. `[virtual-keyboards]` |

**Build** — SwiftUI `keyboardType(_:)`, `textContentType(_:)`, `submitLabel(_:)`; UIKit `UIKeyboardType`, `UITextContentType`, `UIReturnKeyType`. Web: `inputmode`, `type`, `enterkeyhint`, `autocomplete`. `[judgment]`

**Mistakes** — default keyboard on a phone-number or numeric field; a "Go" return key on a search field; content hidden behind the keyboard.

## Digit entry views (tvOS)
Full-screen PIN-style entry with a digit keyboard; only on tvOS. `[digit-entry-views]`
- **Use secure digit fields** (show asterisks) for sensitive data. `[digit-entry-views]`
- **State the purpose** with a title and prompt. `[digit-entry-views]`
- Build: `TVDigitEntryViewController`.

---

## Toggles
A toggle chooses between two opposing states. Use it to manage the state of content or a view; for other choices (such as picking from a list) use another component, e.g. a pop-up button. `[toggles]`

**Rules (all platforms)**
- **Identify what the toggle affects.** Context usually suffices; macOS often adds a label. `[toggles]`
- **Make state differences obvious** (fill, shape, checkmark or dot) and **don't rely on color alone.** `[toggles]`

**Which style, per platform**
| Platform | Style rules |
|---|---|
| iOS · iPadOS | **Switch only in a list row**, with no extra label (the row supplies context). Default switch color is green; change it only if necessary (e.g. app accent) and keep enough contrast with the off state. **Outside a list, use a button that behaves like a toggle** (e.g. the filter button in Phone gets a blue highlight when active). Don't label such a button; the icon plus background change explains it (`changesSelectionAsPrimaryAction`). `[toggles]` |
| macOS | Switch, checkbox and radio buttons exist. **Use them in the window body, not the window frame**: avoid toolbars and status bars. `[toggles]` |
| tvOS · visionOS · watchOS | No additional guidance beyond the shared rules. `[toggles]` |

**macOS: switch vs checkbox vs radio**
- **Prefer a switch for settings you want to emphasise** or that control a group of settings; it has more visual weight. A mini switch suits a single row in a grouped form (row height matches other controls); use a regular switch for a primary setting and mini switches for subordinate ones. **Don't replace existing checkboxes with switches.** `[toggles]`
- **Use a checkbox to present a hierarchy of settings.** Align on the leading edge and indent to show dependency. A checkbox is a small square: empty (off), checkmark (on), dash (mixed). Mixed state appears when a parent checkbox governs children in different states (`allowsMixedState`). The title sits on the trailing side. Introduce a group with a label if the relationship is unclear (baseline aligned with the first checkbox). `[toggles]`
- **Use radio buttons for more than two mutually exclusive options.** Typically two to five in a set; for more than about five, use a pop-up button. Radio buttons are selected (filled circle) or deselected; avoid mixed (use a checkbox for that). If several options can be chosen, use checkboxes. Space horizontal radio buttons by the longest label. `[toggles]`
- **A single on/off setting: prefer a checkbox.** Rarely, a pair of labelled radio buttons clarifies opposing states. `[toggles]`

**Build** — SwiftUI `Toggle` with `ToggleStyle` (`switch`); UIKit `UISwitch`; AppKit `NSSwitch`, `NSButton.ButtonType.toggle`, `GroupedFormStyle` and `ControlSize` for mini switches. Web: native `<input type="checkbox">` or `role="switch"`; use a switch only for instant-effect settings in a list row. `[judgment]`

**Mistakes** — a switch used as a floating control outside a list on iOS; a switch plus a "Save" step (switches apply immediately) `[judgment]`; green-only/red-only state; switches in macOS toolbars.

---

## Segmented controls
Two or more segments, each acting as a button, usually equal width. Offers a single choice (macOS: single or multiple), or can act as a set of momentary action buttons. Not supported in watchOS. `[segmented-controls]`

**Use when** closely related choices affect an object, state or view; when grouping and clear selection state matter (the grouping persists regardless of size or location). `[segmented-controls]`
**Avoid when** switching completely separate sections of an app (use a tab bar on iOS/iPadOS), or for main-window view switching on macOS (use a tab view). `[segmented-controls]`

**Rules**
- **Keep control types consistent in one control.** Don't put actions in a selection control, or selection state in an action control. `[segmented-controls]`
- **Limit segments: about five to seven in a wide interface, no more than about five on iPhone.** `[segmented-controls]`
- **Keep segment sizes consistent** (equal width; similar content width). `[segmented-controls]`
- **Prefer text or images, not a mix.** Use content of similar size. `[segmented-controls]`
- **Use nouns or noun phrases in title-style capitalization**; text segments need no introductory label. `[segmented-controls]`
- **macOS:** consider introductory text; with symbols, consider labels under segments; give each segment a tooltip. Use a tab view in the main window, a segmented control in a toolbar or inspector. Consider spring loading on a Mac with a Magic Trackpad. `[segmented-controls]`
- **tvOS:** consider a split view for content filtering. Segments select on focus, not click, so keep other focusable elements away. `[segmented-controls]`
- **visionOS:** looking at an icon segment shows a tooltip with the text you provide. `[segmented-controls]`

**Build** — SwiftUI `segmented` picker style; UIKit `UISegmentedControl` (`isMomentary` for action mode); AppKit `NSSegmentedControl` (`NSSegmentedControl.SwitchTracking.momentary`). Web: radio group styled as segments, or `role="tablist"` only for true tabs. `[judgment]`

**Mistakes** — eight-segment controls on a phone; mixed icon and text segments; using it as primary navigation; adding a toggle-style selection to action buttons.

---

## Pickers
Show one or more scrollable lists of distinct values; the system supplies styles with different value types and appearances. Order and values depend on device language. `[pickers]`

**Rules**
- **Use a picker for medium-to-long lists.** Short list: pull-down button (a picker adds too much visual weight). Very large set: list or table (adjustable height, optional index). `[pickers]`
- **Use predictable, logically ordered values** (e.g. alphabetised countries) so hidden values can be anticipated. `[pickers]`
- **Avoid switching views to show a picker.** Show it in context, below or near the field being edited: at the bottom of a window or in a popover. `[pickers]`
- **Consider coarser minutes in a date picker.** Default is 60 minute values (0–59); an interval must divide evenly into 60 (quarter-hour: 0, 15, 30, 45). `[pickers]`

**Date pickers**
| Platform | Styles / modes |
|---|---|
| iOS · iPadOS | Styles: **Compact** (a button showing the value in the accent color; opens a modal editor, confirmed by tapping outside), **Inline** (time only: button with wheels; date and time: inline calendar), **Wheels** (scrolling wheels, also supports keyboard entry), **Automatic** (system choice). Modes: **Date**, **Time**, **Date and time**, **Countdown timer** (hours and minutes up to 23 hours 59 minutes; not available in inline or compact styles). Use compact when space is constrained. `[pickers]` |
| macOS | **Textual** (limited space, specific selections) or **graphical** (browse days, select ranges, clock face). `[pickers]` |
| watchOS | Wheels style, driven by the Digital Crown; can show outline, caption, scrolling indicator. For longer lists the navigation link style shows a button that opens the list; the crown can scrub without tapping. `[pickers]` |
| tvOS | SwiftUI `Picker` available. visionOS: no additional guidance. `[pickers]` |

**Build** — SwiftUI `Picker`, `DatePicker`, `navigationLink` picker style; UIKit `UIDatePicker`, `UIPickerView`; AppKit `NSDatePicker`. Web: native `<select>` for short lists, `<input type="date">` for dates. `[judgment]`

**Mistakes** — wheel picker for four options; full-screen push to pick a date; 60 minute rows when 15-minute steps would do.

---

## Sliders
A horizontal track with a thumb between minimum and maximum; the track between minimum and the thumb fills with color; optional icons at the ends. Not supported in tvOS. `[sliders]`

**Rules**
- **Customise appearance only if it adds value** (track color, thumb image and tint, end icons). `[sliders]`
- **Keep familiar directions.** Minimum leading, maximum trailing (horizontal); minimum bottom, maximum top (vertical). `[sliders]`
- **Consider adding a text field and stepper** for wide ranges so people can see and type exact values. `[sliders]`
- **iOS · iPadOS:** don't use a slider for audio volume; use the volume view (see Playing audio). `[sliders]`
- **macOS:** linear sliders (thumb is a narrow lozenge) with or without tick marks; circular sliders (small circular thumb, tick marks as dots) for values that repeat or continue, e.g. 0–360° rotation, or 1440° for four spins. Use a horizontal slider between fixed start and end points (e.g. opacity 0–100%). Consider live feedback as the value changes; use tick marks for clarity; label min and max, labelling every tick only if needed (periodic labels for nonlinear scales); consider a tooltip with the thumb value on hover; introduce with a label (sentence-style capitalization, ending in a colon). `[sliders]`
- **visionOS:** prefer horizontal sliders; side-to-side gestures are easier than up-down. `[sliders]`
- **watchOS:** a horizontal track, discrete steps or continuous bar, with side buttons that change the value by a set amount; plus and minus by default, custom glyphs if needed. `[sliders]`

**Build** — SwiftUI `Slider`; UIKit `UISlider`; AppKit `NSSlider`. Web: `<input type="range">` with a visible value. `[judgment]`

## Steppers
A two-segment control that increments or decrements a value; it **doesn't display the value itself**, so it sits next to a field that does. `[steppers]`

- **Make the affected value obvious.** `[steppers]`
- **Consider pairing with a text field** when large changes are likely (e.g. print copies). `[steppers]`
- **macOS:** for large ranges, consider Shift-click to change by more than the default, for example 10 times. `[steppers]`
- Not supported in watchOS or tvOS; no extra guidance for iOS, iPadOS, visionOS. `[steppers]`
- Build: UIKit `UIStepper`; AppKit `NSStepper`. The HIG page names no SwiftUI stepper API; see `swiftui.md`.

---

## macOS-only entry controls
| Control | Rules | Build |
|---|---|---|
| **Color well** | Opens a color picker on click (the well highlights while active) and updates to the chosen color. Consider the system picker for familiarity: it lets people save colors available in any app. Supports drag and drop between wells and from the picker. Also available in iOS/iPadOS/visionOS; not tvOS/watchOS. `[color-wells]` | `UIColorWell`, `UIColorPickerViewController`, `NSColorWell` |
| **Image well** | An editable image view: select to copy/paste/delete; drag a new image in. Revert to a default image if the content is cleared and an image is required. Keep standard copy/paste menu items and shortcuts. `[image-wells]` | `NSImageView` |
| **Combo box** | Text field plus pull-down. Custom typed values are **not** added to the list. Populate with a meaningful default from the list (not necessarily first); label with title-style capitalization and a colon; offer relevant choices; keep items no wider than the field. `[combo-boxes]` | `NSComboBox` |
| **Token field** | Converts typed text to selectable, draggable tokens (comma creates a token by default; consider Return too). Add a context menu per token. Suggestions appear immediately by default; consider a delay. Tokens can represent search terms (see search fields). `[token-fields]` | `NSTokenField` |

---

## Lists and tables
Rows of data in one or more columns; support selecting, adding, deleting, reordering, grouping and hierarchy. `[lists-and-tables]`

**Use when** the content is text to scan (row format suits text); sortable multi-attribute data (multicolumn tables, macOS). **Avoid when** items vary widely in size or you show many images: use a collection. `[lists-and-tables]`

**Rules**
- **Let people edit when it makes sense.** Reordering is welcome even without add/remove. On iOS and iPadOS people must enter edit mode before selecting table items. `[lists-and-tables]`
- **Give selection feedback that fits the job.** Navigation table: persistently highlight the selected row to show the path. Options table: brief highlight, then a mark such as a checkmark. `[lists-and-tables]`
- **Keep row text succinct.** For long content list titles only and open a detail view. Preserve readability of clipped text; a middle ellipsis keeps start and end. `[lists-and-tables]`
- **Use descriptive column headings** (nouns or short noun phrases, title-style capitalization, no ending punctuation). A single-column table without a heading needs a label or header for context. `[lists-and-tables]`
- **Pick a list/table style that fits data and platform.** iOS/iPadOS **grouped** style uses headers, footers and extra space to separate groups; watchOS **elliptical** makes rows appear to roll off a rounded surface; macOS **bordered** uses alternating row backgrounds. `[lists-and-tables]` The HIG page does not define plain vs inset-grouped, swipe actions or a row-height table; check the live page and see `swiftui.md` before stating those as rules.
- **Pick a row style for the content** (e.g. small leading image + label). `UIListContentConfiguration` lays out rows, headers and footers in iOS, iPadOS and tvOS. `[lists-and-tables]`

| Platform | Rules |
|---|---|
| iOS · iPadOS · visionOS | **Info button** (detail disclosure button) only reveals more about the row's content; to drill into a hierarchy use the disclosure indicator accessory (`UITableViewCell.AccessoryType.disclosureIndicator`). **Avoid an index** (alphabet at the trailing side) when rows carry trailing controls such as disclosure indicators; they collide. `[lists-and-tables]` |
| macOS | Click a column heading to sort (click again reverses); let people resize columns; consider alternating row colors in wide multicolumn tables; use an **outline view**, not a table, for hierarchical data. `[lists-and-tables]` |
| tvOS | Focused rows highlight, scale up slightly and may get rounded corners; check adjacent images and **don't add your own corner masks.** `[lists-and-tables]` |
| watchOS | Limit rows where possible; show the most relevant and a way to see more. Keep detail views short if you want vertical page-based navigation between details (scrolling detail views break it). `[lists-and-tables]` |

**Build** — SwiftUI `List` with `ListStyle`, `Tables`; UIKit `UITableView`; AppKit `NSTableView`. Web: semantic `<ul>`/`<table>` with `<th scope>`; 44 pt min hit targets on touch (see `layout.md`). `[judgment]`

**Mistakes** — a card grid for plain text records; dense full-width rows with no leading alignment; custom chevrons where a disclosure indicator belongs; an info button used for navigation.

## Outline views (macOS)
Hierarchical data in a scrolling grid of rows/columns; at least one column holds the hierarchy; parents have disclosure triangles. Often in the leading side of a split view. `[outline-views]`
- **Use a table, not an outline, for non-hierarchical data.** Expose hierarchy in the first column only. `[outline-views]`
- **Always give column headings in a multi-column outline;** nouns/short noun phrases, title-style, no trailing colon. Single-column: add a label or other context. `[outline-views]`
- **Let people sort by headings** (primary-column sort applies at each level) and **resize columns.** `[outline-views]`
- **Make expand/collapse easy:** clicking a triangle expands that item; Option-click expands all subfolders. **Retain people's expansion state.** `[outline-views]`
- **Editing:** single-click a cell to edit; a double-click may open the item. Consider a middle-ellipsis for truncation, alternating row colors, and a toolbar search field for long outlines. `[outline-views]`
- Build: SwiftUI `OutlineGroup`; AppKit `NSOutlineView`.

## Column views (macOS)
A "browser": one column per hierarchy level; parents show a triangle; selecting a parent fills the next column. Not on iOS/iPadOS/tvOS/visionOS/watchOS (use a split view on iPadOS and visionOS). `[column-views]`
- **Use for deep hierarchies** where people move between levels often and don't need table sorting. Root level in the first column. `[column-views]`
- **Show info about the selected leaf** (Finder: preview, dates, type, size). **Let people resize columns.** `[column-views]`
- Build: `NSBrowser`.

---

## Collections
An ordered set of content in a customisable, highly visual layout; ideal for image-based content. Not supported in watchOS. `[collections]`
- **Use the standard row or grid layout** whenever possible; custom layouts can confuse. `[collections]`
- **Use a table for text** (simpler to scan). `[collections]`
- **Make items easy to choose:** adequate padding so focus/hover effects are visible and don't overlap. `[collections]`
- **Defaults:** tap to select, touch and hold to edit, swipe to scroll. Add gestures only when needed. Consider animations for insert, delete and reorder. `[collections]`
- **iOS · iPadOS:** be cautious with dynamic layout changes; avoid changing layout mid-interaction unless the person asked for it. `[collections]`
- Build: `UICollectionView`, `NSCollectionView`. Web: CSS grid `[judgment]`.

## Lockups (tvOS)
A lockup merges a content view, header and footer into one focusable unit; all three expand together on focus. tvOS only. `[lockups]`
- **Leave space between lockups** (a focused one grows) and **use consistent sizes within a row or group.** `[lockups]`
- **Types:** *card* (header, footer, content for ratings and reviews of media); *caption button* (image or text button with title and subtitle; tilts with the swipe: vertical rows up/down, horizontal left/right, grids both); *monogram* (circular picture and name, e.g. cast and crew; initials if no image; prefer images over initials); *poster* (image with optional title and subtitle shown only on focus; any size suited to content). `[lockups]`
- Build: `TVLockupView`, `TVLockupHeaderFooterView`, `TVCardView`, `TVCaptionButtonView`, `TVMonogramContentView`, `TVPosterView`. See `platforms/tvos.md`.

---

## Boxes
Groups related content with a border or background, optional title. Not supported in tvOS or watchOS. `[boxes]`
- **Keep a box small relative to its container.** A box near window size stops separating and crowds content. `[boxes]`
- **Group inside a box with padding and alignment, not nested boxes** (they feel busy and constrained). `[boxes]`
- **Title (optional):** brief phrase, sentence-style capitalization, no ending punctuation (a colon in settings panes). A title also helps VoiceOver users anticipate contents. `[boxes]`
- iOS/iPadOS default fill uses secondary and tertiary background colors; macOS shows the title above the box. `[boxes]`
- Build: `GroupBox`, `NSBox`.

## Disclosure controls
Reveal and hide related information or functionality. Put the most-used controls at the top, always visible, with advanced ones hidden. Not supported in tvOS or watchOS. `[disclosure-controls]`

| Control | Behaviour | Rules |
|---|---|---|
| **Disclosure triangle** | Points inward from the leading edge when collapsed, down when expanded. | Give a descriptive label saying what's hidden ("Advanced Options"). `NSButton.BezelStyle.disclosure` `[disclosure-controls]` |
| **Disclosure button** | Points down when collapsed, up when expanded. | Place it near the content it reveals; **no more than one per view.** `NSButton.BezelStyle.pushDisclosure` `[disclosure-controls]` |

iOS, iPadOS, visionOS: use SwiftUI `DisclosureGroup`. `[disclosure-controls]`

## Tab views (macOS, watchOS)
Mutually exclusive panes in the same area, switched by a tabbed control on the top edge. Not on iOS/iPadOS/tvOS/visionOS (for iOS use a segmented control; for app-level sections use a tab bar, see `navigation-structure.md`). `[tab-views]`
- **Group closely related content;** controls in a pane affect only that pane. `[tab-views]`
- **Label tabs with nouns or short noun phrases** in title-style capitalization (a verb phrase may fit). `[tab-views]`
- **Avoid a pop-up button for switching tabs** (two clicks, hides choices), except when there are too many panes. **Avoid more than six tabs;** past that, rethink or use a pop-up menu. `[tab-views]`
- **Inset the tab view** with window-body margin on all sides; full-bleed is unusual. The tabbed control can be hidden if you switch panes in code (then border can be none, bezel or line). `[tab-views]`
- watchOS shows tab views as page controls. Build: `TabView`, `NSTabView`.

---

## Image views
Display one image (or an animated sequence) on a transparent or opaque background; typically not interactive. `[image-views]`
- **Use for display; for an interactive image use a system button** (macOS: image button). **For icons, prefer a symbol or interface icon** (see `icons-symbols-imagery.md`). `[image-views]`
- **Text over images:** ensure contrast; add a shadow or background layer if needed. `[image-views]`
- **Animated sequences:** use one consistent image size (prescale) for performance. watchOS: prefer SwiftUI animation (`WKImageAnimatable` is the WatchKit route). `[image-views]`
- **macOS:** editable image → image well. **tvOS:** layered images with transparency for depth. **visionOS:** 2D, stereoscopic and spatial photos. `[image-views]`
- Build: `Image`, `UIImageView`, `NSImageView`.

## Web views
Show rich web content (HTML, sites) in your app. Not on tvOS or watchOS. `[web-views]`
- **Provide forward/back navigation and controls** when people may visit multiple pages; it isn't on by default. `[web-views]`
- **Don't build a web browser;** Safari is the browsing app. Brief in-context access is fine. `[web-views]`
- Build: `WKWebView`.

---

## Charts
Use a chart to highlight a few key facts and support decisions. `[charts]` For charting-data patterns see `patterns.md`.

**Anatomy.** *Marks* represent data values (bar, line, point); scales map values to position/color/height; *axes* give a frame of reference; *ticks* mark key values; *grid lines* extend ticks across the plot area; *labels* and *accessibility labels* name items; titles, subtitles and annotations add context; a *legend* explains non-positional encodings (color, shape). `[charts]`

**Choosing a mark**
| Mark | Best for |
|---|---|
| **Bar** | Comparing categories or parts of a whole; time series where each value is a sum (daily steps). `[charts]` Totals with zeros; bar lower bound at 0. `[talk: Design an effective chart, 2022]` |
| **Line** | Change over time and trend (slope shows magnitude of change); rates. `[charts]` `[talk: Design an effective chart, 2022]` |
| **Point** | Relationships between two properties; individual values, outliers, clusters. `[charts]` |
| **Combined** | Line + points to show trend and individual values. `[charts]` |
| **Horizontal bars** | A single-value comparison across categories (e.g. most popular style); also separates it visually from a time-series chart. `[talk: Design app experiences with charts, 2022]` |

Start from familiar forms: bar and line are widely understood; a scatter plot may need extra guidance. A novel form should be central to the app and introduced clearly (Activity onboarding splits the rings into Move, Exercise and Stand). `[talk: Design app experiences with charts, 2022]`

**Axes**
- **Pick fixed vs dynamic range by meaning.** Fixed when min and max are meaningful (battery 0–100%); dynamic when data varies widely (Health steps). `[charts]`
- **Set the lower bound by mark and use.** Zero suits bars (height comparison); zero can hide meaningful differences elsewhere (heart rate). `[charts]` Talk example: dynamic upper bound with lower bound fixed at 0 for bars. `[talk: Design an effective chart, 2022]`
- **Use familiar tick sequences** (0, 5, 10), not 1, 6, 11. `[charts]`
- **Tune grid lines to the use.** Too many overwhelm, too few hinder estimates; with direct inspection, use fewer grid lines and lighter labels. The talk's example: around four horizontal grid lines at intuitive values such as multiples of 20 (seven felt overwhelming); 30-day axes in seven-day steps give five lines. Some charts (Health trend platter) need none. `[charts]` `[talk: Design an effective chart, 2022]`

**Descriptive content**
- **Write a title/description that explains purpose before viewing and summarises the main message.** Make it informative read alone: "Sales in the past 30 days totaled 1,234 pancakes"; an interpreted version adds meaning ("up 12%"). Look at macro (total, average), mid-scale (subsets) and micro (single points) views. `[charts]` `[talk: Design app experiences with charts, 2022]`

**Best practices**
- **Make the data the most prominent layer;** axes and descriptions support it. `[charts]`
- **In compact space, maximise plot width:** short vertical-axis labels, units in the title, longer category labels inside the plot if nothing is obscured. `[charts]`
- **Let people interact, but never require interaction for critical information.** Enlarge hit targets, e.g. the whole plot area to scrub; the talk makes touch targets the full chart height, including space above bars. `[charts]` `[talk: Design an effective chart, 2022]`
- **Support keyboard, Switch Control and Voice Control** for every touch interaction; make focus indicators large; custom order with accessibility APIs (e.g. `accessibilityRespondsToUserInteraction(_:)`) or let people move focus among subsets in large datasets. `[charts]` `[talk: Design an effective chart, 2022]`
- **Make changes noticeable** (animate, and also announce via accessibility notifications `UIAccessibility.Notification` / `NSAccessibility.Notification`) so animation-off and VoiceOver users know. `[charts]`
- **Align the chart with surrounding views;** consider trailing-side grid labels or a trailing Y axis to keep a clean leading edge. `[charts]`
- **Progressive complexity:** small static chart (no grid lines, labels or interaction; preview of a bigger chart) → interactive chart at full view width but not full height, with axis lines and labels → expanded view for deep exploration. Keep shape, numbers and state consistent when a person moves between versions. `[talk: Design app experiences with charts, 2022]`
- **Make differences between charts meaningful:** a changed time scope, metric or subject should show up as changed description and, where needed, color or mark styling. `[talk: Design app experiences with charts, 2022]`
- **watchOS:** avoid complex chart interaction; show glanceable info and put detail on iPhone. `[charts]`

**Color**
- **Never rely on color alone.** Add shapes or patterns (Health uses two point shapes for blood pressure); add separators between contiguous colored areas such as stacked bars. `[charts]`
- Talk: add symbols to lines, then a legend, with color layered on top (relevant to Differentiate Without Color); choose colors easy to tell apart by name; balance visual weight so one category doesn't look more important; check with color-blindness filters; support Light, Dark and Increase Contrast. `[talk: Design an effective chart, 2022]`

**Accessibility**
- **Every chart must be accessible.** Provide accessibility labels for components, and use Audio Graphs (VoiceOver builds tones for values and trend, plus text summaries). Swift Charts gives a default Audio Graphs implementation and a default element per mark or group; customise it with a title and descriptive summary. Without Audio Graphs, give an overview: chart type, what each axis represents, and bounds. `[charts]`
- **Label per important element,** not one label for the whole chart, unless the chart is a small preview inside a button. Choose per-mark (Health Steps) vs summarised sections (Maps elevation: "From 3.6 miles to 4.4 miles: Climb 100 feet, descend 5 feet"). `[charts]` `[talk: Design an effective chart, 2022]`
- **Write labels well:** include context (date, location) before the value ("June 1, 36 pancakes"); don't repeat axis names Audio Graphs already gives; avoid subjective words (rapidly, gradually); avoid ambiguous formats ("June 6" over "6/6"; spell out "60 minutes"); describe meaning, not color; refer to axes consistently. `[charts]` `[talk: Design an effective chart, 2022]`
- **Hide visible axis/tick label text from assistive tech** (values come via labels and Audio Graphs). `[charts]`

**Build** — Swift Charts framework (the HIG links it; talks say charts are built with it). Web: SVG/canvas charts need text alternatives, a data table fallback and non-color encodings. `[judgment]`

**Mistakes** — rainbow palettes with no legend or symbols; truncated bar baselines; every chart given a full grid; chart with no title or takeaway; hover-only tooltips for key values; unlabeled colored lines.

---

## Progress indicators
Show the app isn't stalled during loading or lengthy work; always transient. `[progress-indicators]`

| Type | Use | Appearance |
|---|---|---|
| **Determinate** | Task with a well-defined duration (file conversion) | Bar fills leading → trailing; circular fills clockwise |
| **Indeterminate** (activity indicator, spinner) | Unquantifiable tasks (loading, syncing) | Spinning image on all platforms; macOS also has an indeterminate bar |

**Rules**
- **Prefer determinate when possible.** It lets people decide to wait, retry, or abandon. `[progress-indicators]`
- **Report progress accurately and evenly.** 90% in five seconds then the last 10% in five minutes feels deceptive. `[progress-indicators]`
- **Keep it moving;** a stationary indicator reads as frozen. If it stalls, say why and what people can do. `[progress-indicators]`
- **Switch indeterminate → determinate bar once duration is known.** **Never switch from spinner to bar** (different shape and size). `[progress-indicators]`
- **Add a short, accurate description if it helps;** avoid vague words such as "loading" or "authenticating." `[progress-indicators]`
- **Use a consistent location.** `[progress-indicators]`
- **Let people halt when feasible:** Cancel; add Pause when stopping loses work (e.g. a download). If cancelling loses progress, use an alert to confirm or resume. `[progress-indicators]`

| Platform | Detail |
|---|---|
| iOS · iPadOS | **Refresh control:** a hidden activity indicator revealed by pulling down a view (e.g. Mail inbox). Also refresh automatically on a regular basis. Add a title only if valuable (Podcasts: time of last update); don't use it to explain how to refresh. `UIRefreshControl` `[progress-indicators]` |
| macOS | Prefer a spinner for background operations or tight spaces (inside a text field, beside a button); don't label a spinner. `[progress-indicators]` |
| watchOS | White over the scene background by default; change via tint color. `[progress-indicators]` |

Build: SwiftUI `ProgressView`; UIKit `UIProgressView`, `UIActivityIndicatorView`, `UIRefreshControl`; AppKit `NSProgressIndicator`. Loading patterns: see `patterns.md`.

**Mistakes** — an endless spinner on a task with a known length; a bar that jumps to 95% then stalls; a "Loading…" caption on everything; no Cancel on a long operation.

## Gauges
Show a value within a range; circular or linear path. `[gauges]`
- **Anatomy:** a standard gauge has an indicator at the value; the **capacity** style shows a fill up to the value. An **accessory** variant (circular/linear, standard/capacity) echoes watchOS complications and suits iOS Lock Screen widgets. Not supported in tvOS. `[gauges]`
- **Write short labels for the current value and both endpoints;** VoiceOver reads visible labels. `[gauges]`
- **Consider a gradient** on the path to convey purpose (red-to-blue for hot-to-cold). `[gauges]`
- **macOS level indicator** (`NSLevelIndicator`): capacity (continuous = translucent track with solid bar; discrete = separate equal segments that fill fully, never partially), rating, and rarely relevance (shaded bar, e.g. search results). Prefer continuous for large ranges; consider changing fill from the default green at meaningful levels, or use tiered colors. `[gauges]`
- Build: SwiftUI `Gauge`.

## Rating indicators (macOS)
A row of symbols (stars by default) that shows a ranking level; shows whole symbols only (value rounds) at fixed spacing. macOS only. `[rating-indicators]`
- **Make rank changes easy,** inline, without a separate editing screen. **A custom symbol must clearly mean rating;** the star is the recognised symbol. `[rating-indicators]`
- Build: `NSLevelIndicator.Style.rating`. Collecting App Store ratings: see `patterns.md`.

## Activity rings (Apple-only; do not imitate)
Show a person's daily Move, Exercise and Stand progress. watchOS always shows three rings; iOS shows Move only (an approximation) or all three when a watch is paired (`HKActivityRingView`). Not on macOS, tvOS or visionOS. `[activity-rings]`

**Rules**
- **Use only for Move, Exercise and Stand,** for one person, with whose progress it is made clear. **Never** show other data, mimic the rings, or show those metrics in another ring-like element. `[activity-rings]`
- **Keep appearance identical everywhere:** don't change ring colors (no filters, no opacity changes); always on a black background, preferably enclosed in a circle via corner radius, not a mask; keep black visible around the outer ring (thin black stroke if needed; no gradient, shadow or effect); scale appropriately; adapt the surrounding UI to the rings, not the reverse. `[activity-rings]`
- **Matching label/value colors (RGB):** Move 250, 17, 79; Exercise 166, 255, 0; Stand 0, 255, 246. `[activity-rings]`
- **Keep a minimum outer margin** no smaller than the gap between rings, with nothing cropping it. Separate other ring-like elements with padding, lines or labels. `[activity-rings]`
- **Don't** repeat Activity-app notifications, show rings in notifications, use rings as decoration or in labels/backgrounds, or use them for branding, app icons or marketing. `[activity-rings]`

For your own progress rings, use gauges or a custom design visibly distinct from Activity rings. `[judgment]`

**Mistakes** — a three-ring "goals" graphic in a non-fitness app; tinting Activity rings to match a brand; rings on a light background.
