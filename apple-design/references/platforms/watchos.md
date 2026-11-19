# Designing for Apple Watch (watchOS)

> **Sources:** HIG `designing-for-watchos`, `digital-crown`, `complications`, `watch-faces`, `action-button`, `gestures`, `notifications`, `managing-notifications`, `buttons`, `toolbars`, `layout`, `pickers`, `sliders`, `text-fields`, `sheets`, `action-sheets`, `split-views`, `tab-views`, `scroll-views`, `page-controls`, `lists-and-tables`, `live-activities`, `widgets`, `maps`, `materials`, `color`, `typography`, `playing-audio`, `playing-video`, `playing-haptics`, `loading`, `feedback`, `images`, `wallet`, `settings`, `progress-indicators`, `game-center`, `virtual-keyboards`, `labels`, `motion`, `apple-in-app-purchase` (snapshot 19 Nov 2026) · Talks: Design and build apps for watchOS 10 (2023)
> **Live check:** `python3 scripts/hig.py get designing-for-watchos`

Use this file for any Apple Watch screen, complication, notification or Smart Stack widget. It sets the rules for a glance: one moment of attention, navigated with the Digital Crown.

## Character

- **A glance, not a session.** People check the watch many times a day for under a minute each. [designing-for-watchos]
- **The Digital Crown is the way in and through.** Navigation, scrolling and precise adjustment go through it, always backed by touch. [digital-crown; talk: Design and build apps for watchOS 10, 2023]

## Defining conventions

- **Start at the most relevant information** the moment the wrist rises ("Apple Watch Moment"). [talk: Design and build apps for watchOS 10, 2023]
- **Keep hierarchy shallow and navigation vertical.** [designing-for-watchos]
- **Design for the always-on display.** Content must still be useful when the wrist drops. [designing-for-watchos]
- **Use full-screen colour and materials for a sense of place.** [talk: Design and build apps for watchOS 10, 2023; materials]

## Navigation structure

**Use when** choosing the app's top-level structure. Pick one of three.

| Structure | Use for | Rules |
|---|---|---|
| `NavigationSplitView` | Source list plus detail | Open on the detail; no title or close button on the list |
| `TabView` (vertical pages) | A few top-level pages | Scroll with the Crown; a tab can grow to fit scrolling content |
| `NavigationStack` | A hierarchy | Large title on the first view only |

**Rules**
- **Always initialise the split-view selection,** so the app opens on the detail. [talk: Design and build apps for watchOS 10, 2023]
- **Pick the detail to open by location, recency or frequency,** clear enough to need no title. [split-views]
- **Keep each vertical page to one screen height.** Variable-height pages come after fixed ones. [tab-views, page-controls, scroll-views]
- **Use sheets only for a modal task needing custom title or content,** briefly; never for navigation. [sheets]

**Build** — `NavigationSplitView`, `TabView`, `NavigationStack`, `ShareLink` (system share sheet). [split-views, tab-views, collaboration-and-sharing]
**Mistakes** — deep stacks under one page; a split view that opens on the list; large titles on every pushed view; a sheet as navigation.

## Digital Crown and Action button

- **Anchor scrolling and navigation to the Crown, and back it with touch.** [digital-crown]
- **Give visual feedback on every turn,** and keep update speed matched to the turn speed. [digital-crown]
- **Use the default detents unless they clash with your animation;** use linear detents for tables with uneven rows. [digital-crown]
- **Don't handle Crown presses;** watchOS reserves them. [digital-crown]
- **Make the first Action-button press the essential action,** such as a waypoint, dive or workout start. [action-button]
- **Offer one secondary function, and use later presses to advance rather than stop.** [action-button]
- **Let Action plus Side pause the current function,** except where pausing is dangerous, as in a dive. [action-button]

**Build** — `WKCrownDelegate` for turn data.

## Gestures

- **Set a primary action only in views that don't scroll.** Double tap then performs it; in lists, scroll views and vertical tabs it scrolls instead. [gestures]
- **Make the most-used button the primary action,** such as play/pause in media controls. [gestures]
- **Order notification actions by frequency.** Double tap runs the first non-destructive action. [notifications]

**Build** — `handGestureShortcut(_:isEnabled:)` with `primaryAction`. [gestures]

## Buttons, toolbars and layout

- **Put secondary buttons in toolbar corners,** and let the system move time and title. Toolbar buttons take the system Liquid Glass look. [toolbars, buttons]
- **Make primary actions full-width;** if two share a row, give them equal heights and short text or glyphs. [buttons]
- **Keep no more than three glyph buttons, or two text buttons, in a row.** [layout]
- **Keep action sheets to four buttons, Cancel included.** [action-sheets]
- **Put a scrolling toolbar button only for an important action that isn't the app's primary function.** [toolbars]
- **Keep controls inside the scroll area** when content is taller than the screen. [scroll-views]
- **Don't add custom settings to the Settings app;** offer essential options on the main view or in a More menu. [settings]
- **Support autorotation in views people show to others,** such as a QR code. [layout]

**Build** — toolbar placements `topBarLeading`, `topBarTrailing`, `bottomBar`, `primaryAction`; `scene padding` for dial insets; `control size` to enlarge a control such as pause. [toolbars; talk: Design and build apps for watchOS 10, 2023]
**Mistakes** — symbols swapped for text labels in corners; competing primary buttons; text buttons in threes.

## Text, pickers and input

- **Show a text field only when a list of options won't do.** [text-fields]
- **Use the Crown for pickers,** and the navigation-link style for long lists. [pickers]
- **Set a text field's content type;** you can't choose the keyboard type on watchOS. Dictation, Scribble and a nearby iPhone help. [virtual-keyboards]
- **Keep date and timer text as system components;** the system fits them to space. [labels]
- **Give sliders custom glyphs when plus and minus aren't clear.** [sliders]

**Build** — `Picker`, `DatePicker`, `Text`, `textContentType(_:)`. [pickers, labels, virtual-keyboards]

## Typography, images and lists

- **Use SF Compact;** complications use SF Compact Rounded. Apps may use New York. [typography]
- **Design images at 2x for the 40 mm and 42 mm screens and use autoscaling PDFs.** [images]
- **Avoid transparency in images** except template and complication images; the system uses alpha to tint. [images]
- **Limit rows in long lists and give a way to see the rest.** [lists-and-tables]

**Specs**

| Item | Value | Slug |
|---|---|---|
| Default / minimum text size | 16 pt / 12 pt | typography |
| Autoscale image scale, 38/40/41/42/44/45/49 mm | 90%, 100%, 106%, 100%, 110%, 119%, 119% | images |
| Regular circular image, 40/41/44/45-49 mm | 42, 44.5, 47, 50 pt square | complications |
| Regular circular default text | 12, 12.5, 13, 14.5 pt | complications |

## Notifications

- **Don't rely on a short look alone** for critical information; it shows briefly. [notifications]
- **Keep sensitive text out of the title;** short looks are discreet. [notifications]
- **Provide a static long look, and a dynamic one where you can.** The system falls back to static when the iPhone is unreachable. [notifications]
- **Use a content background of white at 18% opacity** to match system notifications, or a brand colour. [notifications]
- **Offer no more than four custom actions;** the system always adds Dismiss. [notifications]
- **Expect swipe-left options** such as Mute 1 Hour and Turn off Time Sensitive. [managing-notifications]

## Haptics and motion

- **Match the haptic to its meaning.** Notification, Up, Down, Success, Failure, Retry, Start, Stop and Click; pair Start with Stop for timers. [playing-haptics]
- **Use Click sparingly;** overuse blurs it. [playing-haptics]
- **Avoid indeterminate spinners.** Say a notification will arrive, or show a loading indicator only for a one- or two-second wait. [feedback, loading]
- **Use SwiftUI animation;** system easing can't be turned off. [motion]

**Build** — `WKHapticType`; `WKInterfaceImage` and `WKImageAnimatable` for legacy image animation. [playing-haptics, image-views]

## Complications and watch faces

- **Show dynamic, glanceable data,** not a launcher. Static faces lose their place. [complications]
- **Support every family you can;** if you can't show data, show your app icon so it still launches. [complications]
- **Offer several complications, each with its own deep link.** [complications]
- **Design for tinted mode:** don't rely on colour alone, and draw lines two points or wider. [complications]
- **Plan timeline updates within the daily limit,** and keep complication content private on the always-on display. [complications]
- **Share watch faces with complications,** offer a Series 3-and-earlier alternative, and respond gracefully to an incompatible face. [watch-faces]

**Build** — WidgetKit for watchOS 9 and later (`WidgetRenderingMode`, `placeholder(in:)`, `WidgetFamily.accessoryRectangular`); ClockKit for legacy only. [complications]

## Widgets, Smart Stack and Live Activities

- **Give a Smart Stack widget a meaningful background.** Widgets default to black. [widgets]
- **Earn a Smart Stack slot with relevance,** from location or an ongoing system action. [widgets, complications]
- **Build a custom Live Activity layout for watch:** progress, a control or a significant update. [live-activities]
- **Leave buttons and toggles out if people drive;** CarPlay disables them. [live-activities]

**Build** — `RelevanceKit`; WidgetKit; `ActivityKit` custom views for Live Activities. [widgets, live-activities]

## Maps, media and audio

- **Maps are static snapshots.** Show the smallest region holding the points, fit the element to the screen, and use up to five annotations. [maps]
- **Keep video clips to 30 seconds or less,** encoded H.264 High Profile at 160 kbps up to 30 fps; full-screen portrait 208x260 px, 16:9 320x180 px. Audio is 64 kbps HE-AAC. [playing-video, playing-audio]
- **Don't scale video, and don't make a poster look like a control.** [playing-video]
- **Offer a Now Playing view** so people can control audio without leaving the app. [playing-audio]

**Build** — `VideoPlayer`; `WKInterfaceMap`. [playing-video, maps]

## Colour and materials

- **Use background colour to convey information,** not decoration; avoid full-screen colour on screens that stay on, such as workouts. [color]
- **Use the four full-screen background materials** (Ultra Thin, Thin, Regular, Thick) and the `container background` modifier for gradients. [materials; talk: Design and build apps for watchOS 10, 2023]
- **Rank text with vibrant prominence:** primary, secondary, tertiary, quaternary. [materials]
- **Keep the default modal material** on sheets. [materials, sheets]

## Other system surfaces

- **Keep Wallet pass fields legible in each style;** watchOS crops the strip image. [wallet]
- **Expect no Game Center UI on watch;** content appears on the paired iPhone. [game-center]
- **Keep the sign-up screen consistent with iPhone,** with a modal sheet and its Close button. [apple-in-app-purchase]

## What's new

- **watchOS 10 (2023):** full redesign: Crown-anchored navigation, the three navigation structures, vertical-page tabs, full-screen materials and the grid system. [talk: Design and build apps for watchOS 10, 2023]
- **watchOS 11 and later:** double tap scrolls lists and moves between vertical tabs. [gestures]
- **Liquid Glass:** toolbar buttons take the system glass look. [toolbars]
- **watchOS 26:** the "What's new in watchOS 26" talk is linked from `designing-for-watchos`; its content is not in these inputs. [designing-for-watchos]

## Port checklist (iPhone app to Apple Watch)

- [ ] Choose the one moment the watch serves; cut the rest. [talk: Design and build apps for watchOS 10, 2023]
- [ ] Pick one of the three navigation structures; open on the detail. [split-views, tab-views]
- [ ] Turn scrolling detail pages into fixed pages, one screen high. [page-controls]
- [ ] Replace text entry with options wherever possible. [text-fields]
- [ ] Remove spinners. [loading, feedback]
- [ ] Reduce Settings to a few essential options on the main view. [settings]
- [ ] Add a complication per family, each with a deep link. [complications]
- [ ] Check every screen from 38 mm to 49 mm against the image scale table. [images]

**Mistakes (generated UI)** — iPhone-style bottom tab bars; rows of buttons; spinners; full-screen colour on long-lived screens; a scroll-linked primary double-tap action; text fields where a picker fits.
