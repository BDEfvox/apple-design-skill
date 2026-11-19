# Inputs: gestures, pointing, keyboards, focus, Pencil, controllers, sensors, visionOS, Crown, remotes, hardware buttons

> **Sources:** HIG `gestures`, `pointing-devices`, `keyboards`, `focus-and-selection`, `apple-pencil-and-scribble`, `game-controls`, `gyro-and-accelerometer`, `eyes`, `digital-crown`, `remotes`, `action-button`, `camera-control`, `nearby-interactions` (snapshot 19 Nov 2026) · Talks: Design for spatial input, Design for spatial user interfaces, Design considerations for vision and motion (2023); Design great visionOS apps (2024) · **Live check:** `python3 scripts/hig.py get <slug>`

Decide which inputs a screen must support, what the standard inputs already mean, and what a custom input must not break. Visual feedback and timing: `motion-haptics.md`. Accessibility fallbacks: `accessibility-inclusion.md`. Focus and selection colors: `color.md`.

## Contents
- Cross-input principles
- Standard gestures and platform gestures
- Touch on Mac (28 Oct 2026)
- Pointing devices and hover
- Keyboards and shortcuts
- Focus and selection
- Apple Pencil and Scribble (iPadOS)
- Game controls
- Motion sensors
- visionOS: eyes, hands and spatial input
- Digital Crown
- Siri Remote
- Action button
- Camera Control
- Nearby interactions

## Cross-input principles
**Use when** choosing which inputs a screen supports, or defining a custom gesture, key or control.

**Rules**
- **Support more than one input for every task.** Don't assume a given gesture, key or device will be used. `[gestures]`
- **Keep standard gestures standard.** Tap activates or selects, swipe scrolls or reveals, drag moves. Don't give a familiar gesture an app-specific meaning, or invent a gesture for a standard action such as activating a button or scrolling. `[gestures]`
- **Treat shortcut gestures as supplements.** Keep the visible path (such as a Back button) and add the gesture beside it. `[gestures]`
- **Add a custom gesture only for frequent, specialized tasks.** It must be discoverable, easy, distinct, and never the only way to do an important action. `[gestures]`
- **Show when an input is unavailable.** A locked object or disabled button must look different, or people assume the app has frozen. `[gestures]`
- **Keep modifier-based actions the same across inputs,** and don't redefine systemwide trackpad gestures such as Dock or Mission Control. `[pointing-devices]`

## Standard gestures and platform gestures
**Use when** deciding what a tap, swipe, drag or press should do on a given platform.

**Specs**

| Gesture | Supported in | Common action |
|---|---|---|
| Tap | iOS, iPadOS, macOS, tvOS, visionOS, watchOS | Activate a control; select an item. `[gestures]` |
| Swipe | iOS, iPadOS, macOS, tvOS, visionOS, watchOS | Reveal actions and controls; dismiss views; scroll. `[gestures]` |
| Drag | iOS, iPadOS, macOS, tvOS, visionOS, watchOS | Move a UI element. `[gestures]` |
| Touch (or pinch) and hold | iOS, iPadOS, macOS, tvOS, visionOS, watchOS | Reveal additional controls or functionality. `[gestures]` |
| Double tap | iOS, iPadOS, macOS, tvOS, visionOS, watchOS | Zoom in; zoom out if already zoomed in; open an item on a Mac with a touch display; perform a primary action on Apple Watch Series 9 and later and Apple Watch Ultra 2 and later. `[gestures]` |
| Zoom | iOS, iPadOS, macOS, tvOS, visionOS | Zoom a view; magnify content. `[gestures]` |
| Rotate | iOS, iPadOS, macOS, tvOS, visionOS | Rotate a selected item. `[gestures]` |

**Platforms**
- **iOS, iPadOS:** three-finger swipe left is undo, right is redo; three-finger pinch in copies selected text, pinch out pastes; shake does undo or redo; four-finger swipe switches apps (iPadOS only). `[gestures]`
- **macOS with touch display or Sidecar:** Select = tap; Open = double tap; Scroll = one finger; Context menu = touch and hold; Drag = touch and hold, then drag. Trackpad equivalents are primary click, double click, two fingers, secondary click, and click and drag. `[gestures]`
- **visionOS, indirect (default):** look at the target, then pinch. Works at any distance and changes focus quickly. `[gestures]`
- **visionOS, direct:** touch and hold opens a contextual menu; touch and drag moves an object; double touch previews an object or selects a word; swipe reveals, dismisses or scrolls; two-hand pinch-and-drag zooms or rotates (apart or together; circular for rotate). `[gestures]`
- **watchOS 11+:** double tap scrolls lists and advances vertical tabs; on a view with a primary action it highlights and runs that action. `[gestures]`

**Mistakes** — a custom swipe on a button that should activate; a gesture as the only Back route; a primary double-tap action on a list on Apple Watch (the HIG says avoid it); direct touch as the default for visionOS buttons.

## Touch on Mac (28 Oct 2026)
**Use when** a Mac has a touch display, or an iPad is connected with Sidecar. Touch is secondary; keyboard and pointer come first.

**Rules**
- **Keep layout and size the same whether people touch or point.** People switch inputs often, so the interface must stay stable. `[gestures]`
- **Enlarge tap targets, not controls.** Let a touch start slightly outside the visible bounds. Standard framework controls set this automatically. `[gestures]`
- **Offer expandable controls for small, dense controls.** A touch-sized variant appears on tap, stays while the finger is down, and briefly after lift. Steppers, sliders and dials do this automatically. `[gestures]`
- **Never make touch the only route to a function.** Every function must work with keyboard and pointer, and pointer-only actions (Shift-drag, hover menus) need a touch equivalent. `[gestures]`
- **Keep gestures people already know** from iPhone, iPad or trackpad; test them against macOS system gestures. Make custom gestures work for both direct touch and trackpad, using modifier keys where needed. `[gestures]`
- **Reveal a hidden pointer-only control when someone taps its general location.** Reveal only controls relevant to the current content; hide the control when the person finishes or after a few seconds. Keep the current selection while revealing and when tapping it. `[pointing-devices]`
- **Put essential hidden controls in a short context menu** (touch and hold). Don't add touch support for static information such as tooltips, or for features touch already reaches (swiping a carousel). `[pointing-devices]`
- **In a sidebar, a tap on a section header or row reveals that item's controls** and performs the normal action; a tap on a hidden control's area reveals it without activating it. In a tabbed window, a tap anywhere reveals the selected tab's close button until a pointing device is used again. `[pointing-devices]`

**Mistakes** — keeping hidden controls always visible to suit touch; resizing controls on touch; making a control reachable only by hover.

## Pointing devices and hover
**Use when** designing for the iPadOS pointer, macOS mouse and trackpad, or visionOS with an attached pointing device.

**Rules**
- **Use system pointer effects for standard elements.** Highlight for controls grouped in a Liquid Glass container; lift for a standalone Liquid Glass control or a small element with an opaque background; hover for large elements, with custom scale, tint and shadow. Highlight draws a Liquid Glass shape between pointer and control. `[pointing-devices]`
- **Make custom elements behave like standard ones.** Custom toolbar buttons without the highlight look broken. Use one pointer treatment for every drawing or canvas area. `[pointing-devices]`
- **Scale only what can grow into free space.** Table rows can't scale without overlapping neighbors; where space is tight, use tint without scale or shadow. Shadow without scale doesn't read as elevation. `[pointing-devices]`
- **Avoid gratuitous pointer or content effects,** and never put instructional text in the pointer. Keep custom shapes simple and tied to the action; annotations (such as width and height while resizing) can add useful information. `[pointing-devices]`
- **Make bar-button hit regions contiguous.** Gaps make the highlight flicker between buttons. `[pointing-devices]`
- **Support band (drag) selection in custom iPadOS views** with `UIBandSelectionInteraction`; standard nonlist collection views get it by default. `[pointing-devices]`
- **Use resize pointers that match what the element allows.** A one-direction resize pointer shows when only that edge can move, such as at a minimum or maximum width. `[pointing-devices]`
- **Let the pointer reveal auto-hiding controls,** such as the minimized Safari toolbar or full-screen video controls. `[pointing-devices]`
- **On visionOS, the pointer follows the eyes.** The system focuses whatever the person looks at; the app does nothing extra. `[pointing-devices]`

**Specs**

| Element | Hit-region padding | Slug |
|---|---|---|
| Element with a bezel | About 12 points around the element | `pointing-devices` |
| Element without a bezel | About 24 points around the visible edges | `pointing-devices` |

| Pointer (macOS) | Meaning | AppKit | SwiftUI `PointerStyle` |
|---|---|---|---|
| Arrow | Default for selecting and interacting | `arrow` | `default` |
| Horizontal I beam | Text selection, horizontal layout | `iBeam` | `horizontalText` |
| Vertical I beam | Text selection, vertical layout | `iBeamCursorForVerticalLayout` | `verticalText` |
| Pointing hand | Content is a link | `pointingHand` | `link` |
| Open hand / Closed hand | Drag to reposition within a view | `openHand` / `closedHand` | `grabIdle` / `grabActive` |
| Cross | Precise rectangular selection | `crosshair` | `rectSelection` |
| Zoom in / Zoom out | Magnify or reduce a canvas or object | `zoomIn` / `zoomOut` | `zoomIn` / `zoomOut` |
| Operation not allowed | Item can't be dropped here | `operationNotAllowed` | — |

All rows `[pointing-devices]`.

**Platforms**
- **iPadOS:** the pointer adapts to context and doesn't replace touch. Distinguish pointer from touch only where it adds value, such as a scrubber where the pointer can click a precise seek point. `[pointing-devices]`

**Build** — `UIFocusHaloEffect`, `UIPointerAccessory`, `UIBandSelectionInteraction`; UIKit "Pointer interactions"; AppKit "Mouse, Keyboard, and Trackpad".

**Mistakes** — decorative hover effects; scaling table rows; hover as the only route to a control on iPad or Mac touch; pointer shapes that need a legend.

## Keyboards and shortcuts
**Use when** adding keyboard navigation, menu shortcuts or custom key commands on iPadOS, macOS or visionOS.

**Rules**
- **Support Full Keyboard Access.** Available in iOS, iPadOS, macOS and visionOS; test it in the Accessibility area of Settings. `[keyboards]`
- **On iPadOS, leave controls to Full Keyboard Access.** Build keyboard navigation for text fields, text views, sidebars and collection or custom views, not for buttons, segmented controls or switches. `[keyboards]`
- **Respect standard shortcuts.** Repurpose one only when its standard action makes no sense in your app. `[keyboards]`
- **Define custom shortcuts only for the most frequent app-specific commands.** Too many make the app hard to learn. `[keyboards]`
- **Use modifiers by role.** Command is the main modifier; Shift complements a related shortcut; Option is for less common commands or power features; avoid Control, which the system uses for focus and screenshots. `[keyboards]`
- **List modifiers in this order: Control, Option, Shift, Command.** `[keyboards]`
- **Don't add Shift to a shortcut that uses the upper character of a two-character key.** Write Command-Question mark, not Shift-Command-Slash. `[keyboards]`
- **Don't attach a modifier to an existing shortcut for an unrelated command.** Shift-Command-Z must stay tied to redo. `[keyboards]`
- **Let the system localize and mirror shortcuts,** and use extra modifiers only with alphabetic keys, since some keyboards lack other characters. `[keyboards]`

**Specs** — standard shortcuts, copied exactly from the HIG table; a subset (full table: live check). `[keyboards]`

| Keyboard shortcut | Action |
|---|---|
| Shift-Tab | Navigate through controls in a reverse direction. |
| Command-Tab | Move forward to the next most recently used app in a list of open apps. |
| Control-Tab | Move focus to the next group of controls in a dialog or the next table (when Tab moves to the next cell). |
| Esc | Cancel the current action or process. |
| Control-F1 | Toggle full keyboard access on or off. |
| Command-A | Select every item in a document or window, or all characters in a text field. |
| Command-C | Copy the selection to the Clipboard. |
| Command-Comma | Open the app's settings window. |
| Command-F | Open a Find window. |
| Control-Command-F | Enter full screen. |
| Command-H | Hide the windows of the currently running app. |
| Command-M | Minimize the active window to the Dock. |
| Command-Period | Cancel an operation. |
| Command-Question mark | Open the app's Help menu. |
| Command-Q | Quit the app. |
| Command-S | Save a new document or save a version of a document. |
| Shift-Command-S | Duplicate the active document or initiate a Save As. |
| Command-V | Paste the Clipboard contents at the insertion point. |
| Command-W | Close the active window. |
| Command-X | Remove the selection and store on the Clipboard. |
| Command-Z | Undo the previous operation. |
| Shift-Command-Z | Redo (when Undo and Redo are separate commands rather than toggled using Command-Z). |

**Platforms**
- **visionOS:** holding Command on a connected keyboard shows the shortcut interface, grouped in categories such as File, Edit and View. Only commands with shortcuts appear, and submenu titles aren't shown, so each shortcut needs a descriptive title. `[keyboards]`
- **Not supported on watchOS.** No additional considerations for iOS, iPadOS, macOS or tvOS. `[keyboards]`

**Build** — SwiftUI `KeyboardShortcut`; UIKit `UIKeyCommand` with `discoverabilityTitle`; UIKit "Handling key presses made on a physical keyboard".

**Mistakes** — repurposing Command-Q or Command-W for other actions; shortcuts with no menu entry; visionOS shortcut titles that depend on a submenu.

## Focus and selection
**Use when** building keyboard, remote or game-controller navigation, or a custom focus effect. Not supported on iOS or watchOS.

**Rules**
- **Rely on system focus effects.** Build a custom one only when the system effect can't do the job. `[focus-and-selection]`
- **Don't move focus without the person's action.** Exception: with a keyboard, remote or controller, if the focused item disappears, move focus to one of the few nearby remaining items. Otherwise hide the focus indicator. `[focus-and-selection]`
- **Match the platform's focus model.** On iPadOS and macOS, support focus for content (list items, text and search fields), not for buttons, sliders and toggles. On tvOS, every element must be reachable. `[focus-and-selection]`
- **Use a focus ring for text and search fields; use a highlight for lists and collections.** `[focus-and-selection]`
- **Make focus move sensibly through custom views.** Group a vertical stack as one focus group, and raise an item's priority to make it the primary item. `[focus-and-selection]`
- **In full-screen tvOS, gestures act on content, not focus,** and don't show a pointer; people expect a fixed set of items. `[focus-and-selection]`
- **On visionOS, hover is not focus.** Looking at an object shows hover; keyboard or controller focus is a separate system. `[focus-and-selection]`
- **On tvOS, focusing an item doesn't select it;** selection needs a separate gesture because selecting opens the item. `[focus-and-selection]`

**Specs** — tvOS focusable states, all `[focus-and-selection]`

| State | Appearance |
|---|---|
| Unfocused | Less prominent than focused; high-contrast text |
| Focused | Stands out through elevation, illumination and animation |
| Highlighted (chosen) | Instant feedback, such as a brief color inversion and animation |
| Selected | Chosen or activated state, such as a filled heart |
| Unavailable | Can't be focused or chosen; inactive, low-contrast text, no drop shadow |

**Platforms**
- **iPadOS:** Tab moves between focus groups (sidebars, grids, app areas); arrow keys move within a group. Focus shows as a halo (focus ring) or the highlighted appearance. `[focus-and-selection]`
- **tvOS:** directional focus; the same swipe or arrow key reaches every element. **visionOS:** the same focus system as iPadOS and tvOS, driven by keyboard or game controller. `[focus-and-selection]`

**Build** — `focusGroupIdentifier`; `UIFocusGroupPriority`; `UIFocusHaloEffect`; `UICollectionView`; `NSTableView`; UIKit "Focus-based navigation".

**Mistakes** — focus rings on buttons on iPad; moving focus when nothing was pressed; a pointer on tvOS; treating visionOS hover as focus.

## Apple Pencil and Scribble (iPadOS only)
**Use when** adding Apple Pencil marking, hover previews or handwriting on iPad. Not supported on iOS, macOS, tvOS, visionOS or watchOS.

**Rules**
- **Let a mark appear the moment the Pencil touches the screen,** with no button or mode first. Let people switch between Pencil and finger freely; controls must respond to the Pencil too. `[apple-pencil-and-scribble]`
- **Respond to tilt, force, orientation and barrel roll.** Vary continuous properties such as opacity or brush size with pressure, keeping the response simple. `[apple-pencil-and-scribble]`
- **Use hover to preview the mark, not to act.** Don't keep changing the preview with height, and show a middle-range value. Avoid hover-triggered actions, especially destructive ones. Prefer hover previews for Pencil, not for the pointer. `[apple-pencil-and-scribble]`
- **Respect the double-tap setting.** The default toggles the current tool and the eraser. Don't use double tap to modify content, especially destructively. `[apple-pencil-and-scribble]`
- **Squeeze (Apple Pencil Pro) is a single, quick, discrete action,** nondestructive and easy to undo. If it reveals UI, show that near the Pencil tip. Use barrel roll only to change the mark, never for navigation. `[apple-pencil-and-scribble]`
- **Make Scribble work everywhere text is accepted** except password fields; don't make people tap a custom field before writing. `[apple-pencil-and-scribble]`
- **Keep the field still while people write.** Don't move it, scroll it, show autocomplete, or let the placeholder overlap. Delay needed layout changes until they pause, and give writing room before it starts. `[apple-pencil-and-scribble]`
- **Stop dynamic colors when people draw on existing content** such as a PDF or photo, so the markup stays visible. `[apple-pencil-and-scribble]`
- **In a compact layout, show undo and redo buttons yourself;** the tool picker shows them only in a regular environment. `[apple-pencil-and-scribble]`

**Build** — PencilKit; PaperKit; `UIScribbleInteraction`; `UIIndirectScribbleInteraction`; "Adopting hover support for Apple Pencil".

**Mistakes** — a signature field too narrow to write in; autocomplete over handwriting; a hover that performs an action; a destructive double-tap action.

## Game controls
**Use when** designing touch controls, controller support or key bindings for a game.

**Rules**
- **Support the platform's default input as a fallback,** because not every player has a controller. `[game-controls]`
- **Use on-screen controls where a game has many actions or needs movement control;** otherwise consider letting players tap objects. `[game-controls]`
- **Place frequent buttons near the thumb,** away from movement and camera regions; put secondary controls such as menus at the top. Keep buttons clear of the Home indicator and Dynamic Island. `[game-controls]`
- **Give every button a visible and tactile press state,** such as a glow, with sound and haptics. `[game-controls]`
- **Use symbols that show the action,** such as a weapon for attack; avoid abstract shapes and labels such as A, X or R1. `[game-controls]`
- **Show and hide controls by context,** such as movement controls until a touch. `[game-controls]`
- **Combine functions into one control** with gestures, such as touch and hold for a powered-up attack, or one control for walk and sprint. `[game-controls]`
- **Map movement to the left side and camera to the right.** For movement, show a thumbstick where the thumb lands; for camera, use direct touch to pan. `[game-controls]`
- **Detect a paired controller automatically.** In tvOS and visionOS, check for a required controller and prompt gracefully when it's missing. `[game-controls]`
- **Use the connected controller's labels and symbols,** and show the active player's controller in multiplayer. `[game-controls]`
- **Keyboard: prioritize single-key commands,** test bindings on an Apple keyboard (Command sits beside Space), group related actions on nearby keys, and let players customize bindings. `[game-controls]`

**Specs**

| Control | Minimum size | Slug |
|---|---|---|
| Frequently used virtual control | 44x44 pt | `game-controls` |
| Less important control, such as a menu | 28x28 pt | `game-controls` |

| Controller button | Expected UI behavior outside gameplay | Slug |
|---|---|---|
| A | Activates a control | `game-controls` |
| B | Cancels an action or returns to the previous screen | `game-controls` |
| Left / right shoulder | Navigates to a different screen or section | `game-controls` |
| Thumbstick; directional pad | Moves selection | `game-controls` |
| Menu | Opens game settings or pauses gameplay | `game-controls` |
| Home / logo | Reserved for system controls | `game-controls` |

**Platforms**
- **visionOS:** a spatial controller (such as PlayStation VR2 Sense) should work like hand input: look and press the trigger to interact indirectly, or reach out and press to interact directly. `[game-controls]`
- **Only tvOS and visionOS can require a controller;** the App Store then shows a "Game Controller Required" badge. `[game-controls]`

**Build** — Touch Controller framework; Game Controller framework; `GCControllerElement`; `GCRequiresControllerUserInteraction` (Info.plist key); SF Symbols "Gaming" category.

**Mistakes** — letter-labeled buttons; movement on the right; a thumbstick for camera where direct touch works; ignoring the Home/logo button.

## Motion sensors
**Use when** a game or fitness feature reads the accelerometer or gyroscope. tvOS apps can read gyroscope data from the Siri Remote.

**Rules**
- **Use motion data only to give people a tangible benefit.** Don't collect it just to have it. `[gyro-and-accelerometer]`
- **Explain why you need motion data.** Your copy appears in the permission request, and the HIG marks it as important. `[gyro-and-accelerometer]`
- **Outside active gameplay, don't use motion to manipulate the interface directly.** Some gestures are hard to repeat precisely, hard for some people, and cost battery. `[gyro-and-accelerometer]`

**Platforms** — iOS, iPadOS, watchOS, tvOS (Siri Remote). No further considerations for macOS, visionOS. `[gyro-and-accelerometer]`

**Build** — Core Motion; "Getting processed device-motion data".

## visionOS: eyes, hands and spatial input
**Use when** designing for Apple Vision Pro input: looking, pinching, or custom hand gestures.

**Rules**
- **Eyes target; hands select.** Look at an element, then pinch. Direct touch works within reach and is best for infrequent use. `[gestures]`
- **Offer indirect and direct input where possible.** Prefer indirect for buttons and common components; reserve direct for objects that invite close-up use. Don't require specific body positions without an alternative. `[gestures]`
- **Custom gestures need a Full Space and permission** to read hand data. Keep them comfortable, avoid complex multi-finger or two-hand gestures without a lighter alternative, and don't require a specific hand. `[gestures]`
- **Keep the palm and wrist area free.** Don't anchor content to hands or wrists, and use caution with rolling motions of hand, wrist or forearm, which open system overlays. In a Full Space, `persistentSystemOverlays(_:)` can require a tap before the Home indicator appears. `[gestures]`
- **Give every interactive element a hover effect** for eye feedback. Prefer standard components, whose feedback people already know. Reserve custom hover effects for special moments. `[talk: Design for spatial input, 2023]` `[eyes]`
- **Choose the hover delay deliberately:** no delay (default, for subtle or inviting effects), short delay (tab-bar expansion), or long delay (tooltips). Aim to keep one primary view unchanged through the effect. `[eyes]`
- **visionOS doesn't reveal where people look before they tap;** system components report taps to you. `[eyes]`
- **Space targets out.** Leave a margin of at least 16 points around each item, or keep item centers at least 60 points apart. Use rounded shapes, and one containing shape for multi-part components. `[eyes]`
- **Keep content at a comfortable distance.** Aim for at least one meter for content people use over time; place extended reading farther than arm's length. `[eyes]` `[talk: Design considerations for vision and motion, 2023]`
- **Keep primary content centered and interactive content at one depth;** put secondary actions at the edges, since looking at edges is tiring. Use dynamic scale for custom UI, since fixed scale shrinks targets with distance. `[talk: Design for spatial input, 2023]`
- **Prefer world-locked content to head-locked.** Avoid oscillation around 0.2 Hz (one cycle every 5 seconds); always offer a Reduce Motion path. `[talk: Design considerations for vision and motion, 2023]`
- **Test custom gestures for false positives and fatigue,** and always provide a UI fallback. `[talk: Design great visionOS apps, 2024]`
- **Don't build your own reset control.** Press and hold the Digital Crown to recenter content. `[talk: Design for spatial user interfaces, 2023]`

**Specs**

| Element | Value | Source |
|---|---|---|
| Interactive target area | At least 60 points (size and spacing together; the visible control can be smaller) | `[talk: Design for spatial input, 2023]` |
| Margin around each interactive item | At least 16 points | `[eyes]` |
| Center-to-center spacing | At least 60 points | `[eyes]` |
| Comfortable reading distance | At least one meter | `[eyes]` |
| Standard button | 44 points, with at least 8 points of empty space around it | `[talk: Design for spatial user interfaces, 2023]` |
| Mini button | 28 points | `[talk: Design for spatial user interfaces, 2023]` |
| Stacked standard buttons | At least 16 points apart | `[talk: Design for spatial user interfaces, 2023]` |
| Corner radius | Inner radius plus padding equals outer radius; use continuous corners | `[talk: Design for spatial user interfaces, 2023]` |

**Build** — `persistentSystemOverlays(_:)`; "Setting up access to ARKit data"; RealityKit entities for custom hover effects.

**Mistakes** — hover feedback too small to land on; content anchored to the hands; a custom gesture as the only route; repeating textures filling the view; solid opaque windows that block the view.

## Digital Crown
**Use when** designing Apple Watch navigation, or the Vision Pro Digital Crown (system-level only).

**Rules**
- **On Apple Watch, anchor navigation to the Digital Crown.** It moves through vertical lists, paginated tabs and the Home Screen; back each interaction with a touch equivalent. `[digital-crown]`
- **Use the Crown to inspect data where navigation isn't needed,** as World Clock does when it advances time at a location. `[digital-crown]`
- **Give visible feedback for every turn.** Without it, people assume the Crown does nothing. Match updates to turn speed so people can still select values. `[digital-crown]`
- **Keep the default haptic detents when they suit the content.** Turn them off if they clash with your animation; tables can use linear detents instead of row-based ones. `[digital-crown]`
- **Don't handle Crown presses in apps;** watchOS reserves them. `[digital-crown]`
- **On Apple Vision Pro, the Crown does system jobs only:** volume, immersion, recentering, Accessibility settings, and exiting to Home View. visionOS apps don't receive direct information from it. `[digital-crown]`

**Build** — `WKCrownDelegate`.

## Siri Remote (tvOS)
**Use when** designing tvOS navigation for a Siri Remote or compatible remote.

**Rules**
- **Use standard gestures for standard actions;** redefine them only during gameplay. `[remotes]`
- **Move focus in the direction of the gesture,** and show what a gesture does (such as a resting thumb revealing where to swipe down). `[remotes]`
- **Use press for intentional actions and tap for navigation or information.** Avoid responding to taps during video playback, when people brush the remote by accident. Use positional taps only if they're intuitive and discoverable. `[remotes]`
- **On Back, open the parent of the current screen,** which isn't always the previous screen. In a game, Back opens a pause menu instead of leaving. `[remotes]`
- **For EPG and channel buttons,** open your guide when a guide button is pressed; during playback, page up or down changes the channel. `[remotes]`

**Specs**

| Control | In an app | In a game |
|---|---|---|
| Touch surface, swipe | Navigates; changes focus | Directional pad behavior |
| Touch surface, press | Activates a control or item; navigates deeper | Primary button behavior |
| Back | Returns to the previous screen; exits to Apple TV Home Screen | Pauses or resumes gameplay; returns to previous screen, exits to main game menu, or exits to Apple TV Home Screen |
| Play/Pause | Activates, pauses or resumes media playback | Secondary button behavior; skips intro video |

All rows `[remotes]`. Press and hold Back goes to the Home Screen from any location. `[remotes]`

**Build** — UIKit "About focus interactions for Apple TV"; UIKit "Focus-based navigation".

**Mistakes** — repurposing Back or Play/Pause in a non-game app; responding to inadvertent taps during playback.

## Action button (iPhone and Apple Watch)
**Use when** choosing App Shortcuts for the Action button. Not supported on iPadOS, macOS, tvOS or visionOS.

**Rules**
- **Offer a few essential functions as App Shortcuts.** Don't offer one that only opens the app; the system does that already. `[action-button]`
- **Write short labels:** title-style capitalization, starting with a verb, present tense, no articles or prepositions, three words at most. "Start Race", not "Started Race" or "Start the Race". `[action-button]`
- **Don't repeat what Settings already explains** about the Action button. `[action-button]`
- **On iPhone, let people act without leaving their context,** with Live Activities or custom snippets. "Set Timer" asks for a duration and runs a countdown Live Activity without opening Clock. `[action-button]`
- **On Apple Watch, make any second press follow from the first.** Use later presses to add functionality, not to stop a task (offer stopping in your interface). Pressing the side button and Action together pauses the current function, except in a dive app. `[action-button]`

**Build** — App Shortcuts; Live Activities.

## Camera Control (iPhone 16 and iPhone 16 Pro)
**Use when** adding camera controls to an iPhone camera experience. Not supported on iPadOS, macOS, watchOS, tvOS or visionOS.

**Rules**
- **Use a slider for a range of values and a picker for discrete options.** `[camera-control]`
- **Use SF Symbols only,** and pick a symbol that shows the control's behavior. Symbols don't show current state, and custom symbols aren't supported. `[camera-control]`
- **Keep names short** (labels follow Dynamic Type), and show units or symbols with slider values, such as EV or %. `[camera-control]`
- **Define prominent values** for sliders: values people choose most often, or evenly spaced major increments. `[camera-control]`
- **Keep your UI out of the overlay area** and don't duplicate sliders or toggles in the viewfinder when the overlay shows them. `[camera-control]`
- **Enable or disable controls by camera mode.** You can't add or remove controls at runtime. Put commonly used controls in the middle; the system remembers the last one used. `[camera-control]`
- **Let people launch the camera from a locked device** with a locked camera capture extension. `[camera-control]`

**Build** — `AVCaptureControl`; `localizedValueFormat`; `prominentValues`; `LockedCameraCapture`.

## Nearby interactions (iPhone, Apple Watch)
**Use when** an interaction depends on the distance or direction of another device (Ultra Wideband). Not supported on macOS, tvOS or visionOS; iPadOS has no additional considerations.

**Rules**
- **Require permission and Ultra Wideband devices.** The Nearby Interaction framework uses random identifiers that last only for the session. `[nearby-interactions]`
- **Start from the physical task.** The HIG's example is bringing an iPhone close to a HomePod mini to move audio. `[nearby-interactions]`
- **Give continuous feedback that changes with proximity,** such as a directional arrow that becomes a pulsing circle as the device gets closer. `[nearby-interactions]`
- **Use several feedback types:** visual while people look at the screen, audible and haptic while they move around. `[nearby-interactions]`
- **Never make it the only way to finish a task.** `[nearby-interactions]`
- **Prefer implicit visual cues for portrait orientation.** Landscape reduces accuracy. Design for the sensor's field of view: outside it, the app gets distance but not direction. `[nearby-interactions]`
- **Warn people that people, animals or large objects between devices reduce accuracy,** in onboarding or tutorial content. `[nearby-interactions]`

**Platforms** — iOS: distance and direction. watchOS: distance only, and every participating app must be in the foreground. `[nearby-interactions]`

**Build** — Nearby Interaction framework.
