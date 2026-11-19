# Designing for Apple TV (tvOS)

> **Sources:** HIG `designing-for-tvos`, `remotes`, `focus-and-selection`, `layout`, `images`, `top-shelf`, `tab-bars`, `split-views`, `segmented-controls`, `lists-and-tables`, `page-controls`, `materials`, `color`, `typography`, `search-fields`, `virtual-keyboards`, `text-fields`, `playing-video`, `playing-audio`, `launching`, `managing-accounts`, `multitasking`, `pickers`, `game-center`, `app-icons` (snapshot 19 Nov 2026) · Talks: none in inputs
> **Live check:** `python3 scripts/hig.py get designing-for-tvos`

Use this file for any tvOS screen, focus state, Top Shelf artwork or remote interaction. The remote moves focus, the focus system does the emphasis, and the screen is read from across the room.

## Character

- **Read from across the room, used for hours.** People often sit 8 feet or more away and stay in one app for long sessions. [designing-for-tvos]
- **Focus is the interface.** Every element must be reachable by directional focus, and focus carries all state. [focus-and-selection, remotes]

## Defining conventions

- **The Siri Remote is the input.** Clickpad and touch surface give swipe, press and tap; Back and Play/Pause have fixed roles. [remotes]
- **Directional focus, not a pointer.** Focus steps one item at a time. [focus-and-selection]
- **Parallax and elevation signal focus.** A focused item lifts, scales and catches light. [focus-and-selection, images]

## Safe area and layout

**Use when** placing any primary content.

**Rules**
- **Keep primary content inside the safe area.** It stays visible under overscan and TV compatibility settings. [layout]
- **Leave room for focus growth.** A focused item enlarges; keep it clear of neighbours and information. [layout, focus-and-selection]
- **Use consistent spacing between rows and columns, and extra space above titled rows.** Consistent spacing reads as a grid. [layout]
- **Keep partly hidden content the same width on each side.** [layout]
- **Don't mask the corners of images in a table.** A focused row rounds its own corners. [lists-and-tables]

**Specs**

| Item | Value | Slug |
|---|---|---|
| Safe area, top and bottom | 60 pt | layout |
| Safe area, sides | 80 pt | layout |
| Unfocused content width, 2 to 9 columns | 860, 560, 410, 320, 260, 217, 184, 160 pt | layout |
| Column spacing, all grids | 40 pt horizontal; 100 pt minimum vertical | layout |
| Default / minimum text size | 29 pt / 23 pt | typography |

**Platforms** — tvOS only: the 60/80-pt safe area and the grids replace iOS margins.
**Build** — `UICollectionViewFlowLayout` sets column count from width and spacing (UIKit). [layout]
**Mistakes** — content at the edge; focus growth that overlaps neighbours; uneven row gaps; grids without the 40-pt spacing.

## Focus and selection

**Use when** designing any focusable element.

**Rules**
- **Make every element reachable by focus.** Directional gestures or arrow keys must reach every onscreen item. [focus-and-selection]
- **Let gestures act on full-screen content, not focus.** A full-screen item shows no focus, so a swipe acts on the item. [focus-and-selection]
- **Don't add a pointer.** People expect a fixed set of targets, not a tiny pointer across a large screen. [focus-and-selection]
- **Design for up to five focus states.** Unfocused, focused, highlighted, selected and unavailable each look different; supply artwork at the focused size. [focus-and-selection]
- **Don't rely on colour alone to show focus.** Use scale and responsive animation. [color]
- **Make an unavailable item look inactive.** No shadow, low-contrast text. [focus-and-selection]

**Build** — `FocusState` (SwiftUI); "Adding user-focusable elements to a tvOS app" (UIKit). [focus-and-selection]

## Layered images

**Use when** making the app icon, Top Shelf art or any focusable artwork.

**Rules**
- **Make the app icon layered.** Other focusable images are strongly encouraged to be layered too. [images]
- **Use 2 to 5 layers with an opaque background.** The system errors on a transparent background layer. [images]
- **Keep text on the foreground layer and keep layering subtle.** Parallax should be nearly unnoticeable. [images]
- **Keep essential foreground content in a safe zone.** Foreground layers are cropped more than background ones. [images, app-icons]
- **Preview on Xcode, Parallax Previewer and a real TV.** [images]

**Build** — standard focusable views (for example `FocusState`) get parallax automatically; Parallax Previewer and `layerutil` build layered assets; runtime `.lcr` files are downloaded, not embedded. [images]

## Top Shelf

**Use when** designing what appears when people select the app in the Dock.

**Rules**
- **Feature new content, and skip what people already bought or watched.** [top-shelf]
- **Give the carousel a primary button and a More Info button.** [top-shelf]
- **Avoid ads; show prices only on interest.** [top-shelf]
- **Supply a static fallback, and don't make it look interactive.** The system flips and blurs it to fit 1920 px width at 16:9. [top-shelf]
- **Give a scrolling banner three to eight images, with text baked into the image.** [top-shelf]

**Specs**

| Item | Value | Slug |
|---|---|---|
| Static Top Shelf image | 2320x720 pt (4640x1440 px @2x) | top-shelf |
| Scrolling banner | 1940x692 pt actual; 1740x620 focused; 1740x560 unfocused | top-shelf |
| Poster 2:3 | 404x608 actual; 380x570 focused; 333x570 unfocused | top-shelf |
| Square 1:1 | 608x608 actual; 570x570 focused; 500x500 unfocused | top-shelf |
| 16:9 | 908x512 actual; 852x479 focused; 782x440 unfocused | top-shelf |
| Game Center dashboard image | 600x180 pt (1200x360 px @2x), sRGB or P3 | game-center |

Mixed sizes in one row scale up to the tallest; a 16:9 image in a poster row becomes 500 px high. [top-shelf]

## Tab bar and navigation

**Rules**
- **Keep the tab bar fixed.** 68 pt high, top edge 46 pt from the top; neither changes. [tab-bars]
- **Let the tab bar scroll away on single-view tabs; pin it over split views.** [tab-bars]
- **Return focus to the tab bar on Menu,** whatever the tab holds. [tab-bars]
- **Order live-viewing tabs: live, recorded, other.** [tab-bars]
- **Use Back to open the parent screen,** which is the Home Screen at the top level. [remotes]
- **Use a split view for filtering,** one-third and two-thirds by default, with one title above it. [split-views]
- **Keep segmented controls clear of other focusable items.** Segments select on focus; prefer a split view for filters. [segmented-controls]
- **Use page controls only for collections of full-screen pages.** [page-controls]

## Remote and input

**Rules**
- **Use standard gestures for standard actions,** and move focus in the gesture's direction. [remotes]
- **Use press to select and tap for navigation or extra information.** Avoid responding to taps during live playback, because resting thumbs cause them. [remotes]
- **In a game, let Back open a pause menu.** [remotes]
- **Keep text entry minimal.** Ask for the least information; let people sign in on another device. [managing-accounts, text-fields]

**Build** — text fields for editable text; text views for display only. [text-fields]

## Video, audio and launch

- **Keep logos and overlays small, short and translucent in SDR.** Some displays suffer image retention. [playing-video]
- **Pause at least 0.5 seconds before showing an interactive overlay,** and give a clear way to dismiss it and resume. [playing-video]
- **Play audio only when people start it.** tvOS plays no alert or notification sounds. [playing-audio]
- **Keep the launch screen static;** parallax belongs to screens after launch. [launching, images]
- **Support Picture in Picture where the platform allows it.** [multitasking]

## Materials and colour

- **Use standard materials to structure the content layer.** Ultra Thin for full-screen light views; Thin for light overlays; Regular for overlays; Thick for dark overlays. [materials]
- **Keep the palette limited and coordinated with the logo.** [color]

**Build** — SwiftUI `Material` `ultraThin`, `thin`, `regular`, `thick`. [materials]

## Search, keyboards and sign-in

**Rules**
- **Offer suggestions and recent searches.** People type little. [search-fields]
- **Show results beneath the keyboard on a search screen.** [search-fields]
- **Expect the linear keyboard on the Siri Remote and the grid keyboard elsewhere.** Use a digit keyboard for digit entry. [virtual-keyboards]
- **Let people sign in on another device** via associated domains and Sign in with Apple. [managing-accounts]
- **Share sign-in across household users.** Don't ask each person to choose a profile every time. [managing-accounts]

**Build** — `UISearchController` (UIKit); `kSecUseUserIndependentKeychain` for shared sign-in (tvOS 16 and later). [search-fields, managing-accounts]

## Materials in the system

- **Liquid Glass (current HIG)** appears in navigation, Top Shelf and Control Center, and on focused buttons and image views. [materials]
- **Use `Picker` for choosing from a list.** [pickers]

## Port checklist (iPad or web app to Apple TV)

- [ ] Make every item reachable by directional focus; remove hover and pointer logic. [focus-and-selection]
- [ ] Rebuild layouts on the tvOS grids; keep content inside 60/80 pt. [layout]
- [ ] Layer the app icon and Top Shelf art; keep foreground content in the safe zone. [images, top-shelf]
- [ ] Design every focus state at focused size. [focus-and-selection]
- [ ] Fix the tab bar's height and position. [tab-bars]
- [ ] Add a Back path to the parent screen. [remotes]
- [ ] Replace typed sign-in with another-device sign-in. [managing-accounts]
- [ ] Add the 0.5-second overlay delay; preview on a real TV. [playing-video, images]

**Mistakes (generated UI)** — hover-only states; pointer-driven menus; content in the 60-pt margin; text below the 23-pt minimum; no layered art; icons with no focused size; typed lists a grid could show.
