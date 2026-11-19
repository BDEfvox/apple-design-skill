# System Experiences

> **Sources:** HIG `widgets`, `live-activities`, `notifications`, `managing-notifications`, `controls`, `app-shortcuts`, `snippets`, `status-bars`, `complications`, `watch-faces`, `top-shelf`, `siri`, `generative-ai`, `machine-learning` (snapshot 19 Nov 2026) · Talks: Designing Notifications (2018), Designing Great ML Experiences (2019), Design great widgets (2020), Design dynamic Live Activities (2023), Design interactive snippets (2025), Meet Liquid Glass (2025)
> **Live check:** `python3 scripts/hig.py get <slug>`

Use this file when a feature shows up outside the app's own windows: Home and Lock Screen widgets, Live Activities and the Dynamic Island, notifications, Control Center and Action button controls, App Shortcuts and snippets, watch complications, tvOS Top Shelf, and the Siri and generative AI features built on them. Tags: `[slug]` is a HIG page, `[talk: …]` is a WWDC talk, `[judgment]` is reasoning, not an Apple rule; the **Mistakes** lines are judgment summaries of the rules above.

## Contents

- [Choosing the surface](#choosing-the-surface)
- [Widgets](#widgets)
- [Live Activities and the Dynamic Island](#live-activities-and-the-dynamic-island)
- [Notifications and managing them](#notifications-and-managing-them)
- [Controls](#controls)
- [App Shortcuts and app schemas](#app-shortcuts-and-app-schemas)
- [Snippets](#snippets)
- [Status bars](#status-bars)
- [Complications and watch faces](#complications-and-watch-faces)
- [Top Shelf (tvOS)](#top-shelf-tvos)
- [Siri](#siri)
- [Generative AI](#generative-ai)
- [Machine learning UX](#machine-learning-ux)
- [Facts to verify](#facts-to-verify)

## Choosing the surface

**Use when** deciding where a piece of information or action should live. `[judgment]`

| The person needs… | Use | Why |
|---|---|---|
| Information they glance at over the day, which changes slowly | Widget | Refreshes periodically, not in real time `[widgets]` |
| To track something live for a bounded time (up to eight hours) | Live Activity | Frequent updates in the Dynamic Island, Lock Screen, Smart Stack `[live-activities]` |
| To be told about something now | Notification | Only if it's timely and valuable; use an alert for errors `[notifications]` |
| To change a device state or trigger an action without opening the app | Control | Control Center, Lock Screen or Action button `[controls]` |
| To ask Siri or Spotlight for something | App Shortcut or app schema | `[app-shortcuts]` |
| A result or a confirmation after a Siri or shortcut action | Snippet | Compact overlay `[snippets]` |

## Widgets

**Use when** showing timely, glanceable content from the app on Home Screen, Lock Screen, StandBy, Mac desktop, Notification Center, Vision Pro, the Watch Smart Stack or Apple HomeView. `[widgets]`
**Avoid when** content changes second by second. Widgets don't show real-time information; use a Live Activity. `[widgets]`

### Sizes and contexts

| Widget size | iPhone | iPad | Mac | Apple Vision Pro | Slug |
|---|---|---|---|---|---|
| System small | Home Screen, Today View, StandBy, CarPlay, and Apple HomeView | Home Screen, Today View, and Lock Screen | Desktop and Notification Center | Horizontal and vertical surfaces | `widgets` |
| System medium | Home Screen and Today View | Home Screen and Today View | Desktop and Notification Center | Horizontal and vertical surfaces | `widgets` |
| System large | Home Screen and Today View | Home Screen and Today View | Desktop and Notification Center | Horizontal and vertical surfaces | `widgets` |
| System extra large | Not supported | Home Screen and Today View | Desktop and Notification Center | Horizontal and vertical surfaces | `widgets` |
| System extra large portrait | Not supported | Not supported | Not supported | Horizontal and vertical surfaces | `widgets` |

| Widget size | iPhone | iPad | Apple Watch | Slug |
|---|---|---|---|---|
| Accessory circular | Lock Screen | Lock Screen | Watch complications and in the Smart Stack | `widgets` |
| Accessory corner | Not supported | Not supported | Watch complications | `widgets` |
| Accessory inline | Lock Screen | Lock Screen | Watch complications | `widgets` |
| Accessory rectangular | Lock Screen | Lock Screen | Watch complications and in the Smart Stack | `widgets` |

### Rendering modes and appearances

| Platform | Full-color | Accented | Vibrant | Slug |
|---|---|---|---|---|
| iPhone | Home Screen, Today view, StandBy and CarPlay (with the background removed) | Home Screen and Today view | Lock Screen, StandBy in Night Mode | `widgets` |
| iPad | Home Screen and Today view | Home Screen and Today view | Lock Screen | `widgets` |
| Apple Watch | Smart Stack, complications | Smart Stack, complications | Not supported | `widgets` |
| Mac | Desktop and Notification Center | Not supported | Desktop | `widgets` |
| Apple Vision Pro | Horizontal and vertical surfaces | Horizontal and vertical surfaces | Not supported | `widgets` |
| Apple HomeView | Home Screen, Modular face (with the background removed) | Home Screen, Modular face (with the background removed) | Modular face in Night Mode | `widgets` |

- **Full-color: support light and dark, with light backgrounds for light and dark backgrounds for dark.** Use semantic system colors for text and backgrounds, or asset-catalog color variants. Full-color leaves your view colors unchanged. `[widgets]`
- **Accented: split the view into an accent group and a primary group.** The system tints the primary group white on iPhone, iPad and Mac, and fills each group with one solid color; on Apple Watch the accent group takes the watch face color. Mark accent views with `widgetAccentable(_:)`. `[widgets]`
- **Vibrant: draw assets for grayscale.** Use full-opacity white or light gray for the most important content and darker grays for secondary content. Use opaque grays, not white at reduced opacity. Transparent pixels show the Lock Screen material through. `[widgets]`
- **Appearances: clear and tinted are system treatments, so design for them.** Clear desaturates the widget and adds translucency, highlights and the Liquid Glass material. Tinted desaturates it and applies the person's tint. `[widgets]` For glass rules, see `liquid-glass.md`.
- **Use full-color images only for media content, and keep them smaller than the widget.** Tinted and clear appearances desaturate them by default, and full-color images in those appearances can look out of place. `[widgets]`
- **Don't use color alone to convey meaning.** Monochrome and tinted appearances remove it. Pair color with text or an icon. `[widgets]`

### Content and layout

- **Build around one useful idea tied to the app's main purpose.** Show what people come to the app for; a Weather widget leads with current conditions and the high and low. `[widgets]`
- **Offer several sizes only where each adds value, and design each size on its own.** Don't scale a small widget's content up to fill a larger one. `[widgets]` `[talk: Design great widgets, 2020]`
- **Prefer content that changes during the day, and let the system refresh dates and times.** Use system date and time display to save update budget. Show "last updated" text when people check more often than the data changes. `[widgets]`
- **Animate data changes within two seconds to signal that new information arrived.** `[widgets]`
- **Use standard margins of 16 pt, and 11 pt only for tighter graphic groupings.** Margins are smaller on the Mac desktop and on the Lock Screen, including StandBy. `[widgets]` Match inner corner radii with `ContainerRelativeShape`. `[widgets]`
- **Use the system font, text styles and SF Symbols; use custom fonts sparingly.** Keep text at 11 pt or larger. Don't rasterize text, because it stops scaling and VoiceOver can't read it. On iOS, iPadOS and visionOS, widgets support Dynamic Type from Large to AX5 when you use `Font` or `custom(_:size:)`. `[widgets]`
- **Don't brand with the app name or icon, and don't mirror the widget inside the app as a look-alike.** Replicating the icon adds little value, and a look-alike that doesn't behave like the widget confuses people. `[widgets]` `[talk: Design great widgets, 2020]`
- **Write the gallery description as an action verb, in sentence case, once for all sizes.** Skip "This widget shows…". Color the Add button with the brand color. `[widgets]`
- **Show a realistic preview and placeholders made of semi-opaque shapes.** Rectangles stand in for text lines, circles or squares for glyphs and images. `[widgets]`
- **Tell people when sign-in unlocks widget content.** `[widgets]`

### Interactivity

- **Use buttons and toggles only for simple actions directly related to the content.** Tapping anywhere else opens the app, so deep-link to the exact item. `[widgets]`
- **Keep interactive targets few and well spaced.** Inline accessory widgets have only one tap target. Avoid app-like layouts inside a widget. `[widgets]`

### StandBy, CarPlay and Apple HomeView

- **Make the small widget work in StandBy and CarPlay: scale up, remove the background, and mark the background removable.** Limit rich images and color; scale and rearrange text so it reads from a distance. In low light, StandBy shows a red monochrome render. `[widgets]`
- **On Apple HomeView, use small family widgets; the Modular face holds up to four.** Widgets can come from different household members' iPhones. Each enrolled member has a personal Home Screen. `[widgets]`

### Vision Pro and watchOS

- **On Vision Pro, use the elevated mounting style by default; use recessed only on vertical surfaces.** Elevated suits reminders, media and glanceable data; recessed suits ambient content like weather. `[widgets]`
- **Choose the paper or glass treatment by what should adapt to light.** Paper blends the whole widget into the room. Glass keeps foreground elements full color and crisp. `[widgets]`
- **Design two levels of detail for Vision Pro.** At distance, show a simplified version with larger type and no buttons or toggles; nearby, show more detail. Keep shared elements across both. People can scale 75–125%. `[widgets]`
- **Test elevated layouts at every system frame width and every tint palette.** You can't change the layout per frame width. `[widgets]`
- **On watchOS, use a background color that carries meaning.** The default Smart Stack background is black; Stocks uses red for falling values and green for rising. Use RelevanceKit to raise the widget when it matters. `[widgets]`

### Specs

| Screen size (portrait, pt) | Small (pt) | Medium (pt) | Large (pt) | Circular (pt) | Rectangular (pt) | Inline (pt) | Slug |
|---|---|---|---|---|---|---|---|
| 430×932 | 170x170 | 364x170 | 364x382 | 76x76 | 172x76 | 257x26 | `widgets` |
| 428x926 | 170x170 | 364x170 | 364x382 | 76x76 | 172x76 | 257x26 | `widgets` |
| 414x896 | 169x169 | 360x169 | 360x379 | 76x76 | 160x72 | 248x26 | `widgets` |
| 414x736 | 159x159 | 348x157 | 348x357 | 76x76 | 170x76 | 248x26 | `widgets` |
| 393x852 | 158x158 | 338x158 | 338x354 | 72x72 | 160x72 | 234x26 | `widgets` |
| 390x844 | 158x158 | 338x158 | 338x354 | 72x72 | 160x72 | 234x26 | `widgets` |
| 375x812 | 155x155 | 329x155 | 329x345 | 72x72 | 157x72 | 225x26 | `widgets` |
| 375x667 | 148x148 | 321x148 | 321x324 | 68x68 | 153x68 | 225x26 | `widgets` |
| 360x780 | 155x155 | 329x155 | 329x345 | 72x72 | 157x72 | 225x26 | `widgets` |
| 320x568 | 141x141 | 292x141 | 292x311 | N/A | N/A | N/A | `widgets` |

| Screen size (portrait, pt) | Target | Small (pt) | Medium (pt) | Large (pt) | Extra large (pt) | Slug |
|---|---|---|---|---|---|---|
| 768x1024 | Canvas | 141x141 | 305.5x141 | 305.5x305.5 | 634.5x305.5 | `widgets` |
|  | Device | 120x120 | 260x120 | 260x260 | 540x260 | `widgets` |
| 744x1133 | Canvas | 141x141 | 305.5x141 | 305.5x305.5 | 634.5x305.5 | `widgets` |
|  | Device | 120x120 | 260x120 | 260x260 | 540x260 | `widgets` |
| 810x1080 | Canvas | 146x146 | 320.5x146 | 320.5x320.5 | 669x320.5 | `widgets` |
|  | Device | 124x124 | 272x124 | 272x272 | 568x272 | `widgets` |
| 820x1180 | Canvas | 155x155 | 342x155 | 342x342 | 715.5x342 | `widgets` |
|  | Device | 136x136 | 300x136 | 300x300 | 628x300 | `widgets` |
| 834x1112 | Canvas | 150x150 | 327.5x150 | 327.5x327.5 | 682x327.5 | `widgets` |
|  | Device | 132x132 | 288x132 | 288x288 | 600x288 | `widgets` |
| 834x1194 | Canvas | 155x155 | 342x155 | 342x342 | 715.5x342 | `widgets` |
|  | Device | 136x136 | 300x136 | 300x300 | 628x300 | `widgets` |
| 954x1373 * | Canvas | 162x162 | 350x162 | 350x350 | 726x350 | `widgets` |
|  | Device | 162x162 | 350x162 | 350x350 | 726x350 | `widgets` |
| 970x1389 * | Canvas | 162x162 | 350x162 | 350x350 | 726x350 | `widgets` |
|  | Device | 162x162 | 350x162 | 350x350 | 726x350 | `widgets` |
| 1024x1366 | Canvas | 170x170 | 378.5x170 | 378.5x378.5 | 795x378.5 | `widgets` |
|  | Device | 160x160 | 356x160 | 356x356 | 748x356 | `widgets` |
| 1192x1590 * | Canvas | 188x188 | 412x188 | 412x412 | 860x412 | `widgets` |
|  | Device | 188x188 | 412x188 | 412x412 | 860x412 | `widgets` |

\* When Display Zoom is set to More Space.

| Widget | Size in pt | Size in mm (scaled to 100%) | Slug |
|---|---|---|---|
| Small | 158x158 | 268x268 | `widgets` |
| Medium | 338x158 | 574x268 | `widgets` |
| Large | 338x354 | 574x600 | `widgets` |
| Extra large | 450x338 | 763x574 | `widgets` |
| Extra large portrait | 338x450 | 574x763 | `widgets` |

| Apple Watch size | Size of a widget in the Smart Stack (pt) | Slug |
|---|---|---|
| 40mm | 152x69.5 | `widgets` |
| 41mm | 165x72.5 | `widgets` |
| 42mm | 176x72.5 | `widgets` |
| 44mm | 173x76.5 | `widgets` |
| 45mm | 184x80.5 | `widgets` |
| 46mm | 194x80.5 | `widgets` |
| 49mm (Ultra 3, 4) | 198x81.5 | `widgets` |
| 49mm (Ultra 1, 2) | 191x81.5 | `widgets` |

**Build** — WidgetKit; `WidgetRenderingMode` (full-color, accented, vibrant); `widgetAccentable(_:)`; `ContainerRelativeShape`; `padding(_:_:)`; `Font` and `custom(_:size:)`; `supportedMountingStyles(_:)` with `WidgetMountingStyle`, `WidgetTexture` and `LevelOfDetail`; `WidgetFamily.accessoryRectangular`; RelevanceKit for Smart Stack relevance.

**Mistakes** — Scaling a small widget's content up to fill a large size · a static widget with no reason to look again · fixed text under 11 pt or rasterized text · full-color photos in clear or tinted appearance · color-only status · an app-icon-only widget · a widget copy inside the app.

## Live Activities and the Dynamic Island

**Use when** a task or event has a clear start and end, lasts up to eight hours, and benefits from frequent updates people track at a glance: a delivery, a ride, a match, a timer, a workout. `[live-activities]`
**Avoid when** the content is ads or promotions, or when the update is a one-off that suits a notification. `[live-activities]`

| Presentation | Where it appears | Design rule | Slug |
|---|---|---|---|
| Compact | Dynamic Island with one active activity: one element on each side of the TrueDepth camera | Snug against the camera, balanced widths, tap opens the app | `live-activities` |
| Minimal | Dynamic Island with several activities: up to three, one attached and others detached | Show updated information, not just a logo | `live-activities` |
| Expanded | Touch and hold a compact or minimal presentation | An enlarged version; keep relative placement of elements | `live-activities` |
| Lock Screen | Banner at the bottom of the Lock Screen; banner on Home Screen for devices without the Dynamic Island | Don't copy notification layouts; 14 pt margins | `live-activities` |
| StandBy | Minimal presentation; tapping it shows the Lock Screen presentation scaled 2x | Use the default background color; check Night Mode | `live-activities` |

Where a Live Activity appears: iPhone and iPad Lock Screen, Home Screen, Dynamic Island and StandBy; Mac menu bar; Apple Watch Smart Stack; CarPlay Dashboard. `[live-activities]`

### Rules

- **End the activity as soon as the task ends, and set a custom dismissal time, usually 15 to 30 minutes.** On the Lock Screen, Mac menu bar and Smart Stack, an ended activity stays for up to four hours. `[live-activities]`
- **Alert only for updates that need attention, and don't send a push notification for the same update.** Alerts light the screen, play the sound and show the expanded presentation. `[live-activities]`
- **Update only when the content changes; keep animations to two seconds or less.** Animate layout changes by moving existing elements, not by removing and reinserting them. `[live-activities]`
- **Make compact and minimal views fit a 28 pt circle for limited-width layouts.** On iPhone in landscape, use an abbreviation or graphic instead of a full string. If the trailing view doesn't work at limited width, use a leading view only; the system hides the trailing view. Test with `isDynamicIslandLimitedInWidth`. `[live-activities]` (added 13 Oct 2026)
- **Keep compact content snug around the TrueDepth camera, with no extra padding and balanced widths.** Use shortened units or less precise values to keep the two sides similar in width. `[live-activities]`
- **Use concentric margins; match corners with `ContainerRelativeShape`.** Don't draw content to the edge of the Dynamic Island. To separate a block, use an inset rounded container or a thick line. `[live-activities]`
- **Use heavy text, medium weight or above; keep small text to a minimum.** `[live-activities]`
- **Show a logo mark without a container, never the whole app icon.** Don't draw UI elsewhere that points at the Dynamic Island. `[live-activities]`
- **Check the dismiss button's generated color, and override it with `activitySystemActionForegroundColor(_:)` if it doesn't match.** `[live-activities]`
- **Use a custom Lock Screen background sparingly and test contrast in Dark Mode and on the Always-On display.** Compact, minimal and expanded presentations can't take custom backgrounds. `[live-activities]`
- **Limit interactivity to one essential control, for activities people start, stop or pause.** Music playback, workouts and live audio recording qualify. Buttons take space that information needs. `[live-activities]`
- **Make tapping open the app at the relevant screen, and link both compact sides to the same screen.** `[live-activities]`
- **Offer an App Shortcut that starts the activity, such as one for the Action button.** `[live-activities]`
- **Let people turn off Live Activities from the app view they relate to.** If people can't control them, they may turn Live Activities off in Settings entirely. `[live-activities]`
- **Use one Live Activity that rotates through several events rather than one per event.** `[live-activities]`
- **In CarPlay, deactivate buttons and toggles. For a larger CarPlay layout, declare the `ActivityFamily.small` supplemental family.** Prefer timely content over controls for activities people might start or observe while driving. `[live-activities]`
- **On Apple Watch, the Smart Stack shows the compact leading and trailing elements by default; build a custom layout for more information.** Don't add buttons to a custom watch layout if it also shows in CarPlay. `[live-activities]`

### Specs (points)

| Screen dimensions (portrait) | Compact (leading and trailing) | Minimal (width given as a range) | Expanded (height given as a range) | Lock Screen (height given as a range) | Limited width | Slug |
|---|---|---|---|---|---|---|
| 430x932 | 62.33x36.67 | 36.67–45x36.67 | 408x84–160 | 408x84–160 | 28x28 | `live-activities` |
| 393x852 | 52.33x36.67 | 36.67–45x36.67 | 371x84–160 | 371x84–160 | 28x28 | `live-activities` |

| Screen dimensions (portrait) | Lock Screen (height given as a range) | Slug |
|---|---|---|
| 1366x1024 | 500x84–160 | `live-activities` |
| 1194x834 | 425x84–160 | `live-activities` |
| 1012x834 | 425x84–160 | `live-activities` |
| 1080x810 | 425x84–160 | `live-activities` |
| 1024x768 | 425x84–160 | `live-activities` |

CarPlay sizes (pt): 240x78, 240x100, 170x78. `[live-activities]` Smart Stack on Apple Watch uses the widget dimensions above. Lock Screen standard margin: 14 pt. macOS uses the iOS dimensions. `[live-activities]`

**Build** — ActivityKit; WidgetKit; SwiftUI `isDynamicIslandLimitedInWidth`, `activitySystemActionForegroundColor(_:)`, `ContainerRelativeShape`, `padding(_:_:)`; `ActivityFamily.small`; `LiveActivityIntent` for App Shortcut-started activities.

**Mistakes** — Text that is small or light in the Dynamic Island · padding around the camera that makes the compact view too wide · a single unbalanced compact side · a Lock Screen layout copied from a notification · a push notification duplicating each update · a 3-hour activity with no end · a whole app icon as the logo.

## Notifications and managing them

**Use when** the information is timely and valuable, and the person would want it now. `[notifications]`
**Avoid when** the message is an error (use an alert), a marketing message without explicit opt-in, or a repeat of something already sent. `[notifications]`

### Content and delivery

- **Send one notification per event, and don't resend while people haven't responded.** Repeats fill Notification Center and can get all notifications from the app turned off. `[notifications]`
- **Keep the title short: use title capitalization, no end punctuation, and only when it adds context.** For a generic title like "New Document", let the system show the app name instead. `[notifications]`
- **Write the body in sentence case and let the system truncate it; don't include the app name or icon.** The system shows a large app icon, or the sender's avatar in communication notifications. `[notifications]`
- **Write the hidden-preview body for when previews are off.** Use a short, non-revealing line such as "Friend request", "New comment" or "Reminder". Build: `hiddenPreviewsBodyPlaceholder`. `[notifications]`
- **Keep sensitive information out of notifications.** Anyone nearby may see them. `[notifications]`
- **Use sound to add attention, but never rely on it for essential information.** Make custom sounds short, distinctive and professional. You can't add vibration. `[notifications]`
- **Use notification actions for quick, beneficial tasks, and never an action that only opens the app.** Give up to four buttons with short, title-case labels and a recognizable SF Symbol. Prefer nondestructive actions; the system styles destructive ones distinctly. `[notifications]`
- **Use an alert, not a notification, for an error message.** `[notifications]`
- **When the app is in front, update the content in place and don't notify.** Increment a badge or insert new data into the current view. `[notifications]`
- **Ask for permission in context, after people see the value, and route passive content quietly.** `[talk: Designing Notifications, 2018]`
- **Group notifications by app by default; add threads only for meaningfully different content, such as conversations.** `[talk: Designing Notifications, 2018]`

### Badges

- **Use the badge only for the unread-notification count, keep it current, and never imitate it with a custom element.** Don't show weather, dates, prices or scores on it. Setting it to zero removes related notifications from Notification Center. `[notifications]`
- **Don't rely on the badge alone for essential information; people can turn it off.** `[notifications]`

### Interruption levels

| Interruption level | Overrides scheduled delivery | Breaks through Focus | Overrides Ring/Silent switch on iPhone and iPad | Slug |
|---|---|---|---|---|
| Passive | No | No | No | `managing-notifications` |
| Active | No | No | No | `managing-notifications` |
| Time Sensitive | Yes | Yes | No | `managing-notifications` |
| Critical | Yes | Yes | Yes | `managing-notifications` |

- **Pick the level for the real urgency: Passive for a restaurant recommendation, Active (default) for a score update, Time Sensitive for a security issue or a package delivery.** `[managing-notifications]`
- **Use Time Sensitive only for things that are happening now or within the hour.** `[managing-notifications]`
- **Never send a marketing notification as Time Sensitive, and never let one break through a Focus or scheduled delivery.** `[managing-notifications]`
- **Send marketing content only after explicit opt-in, and offer a settings screen in the app to change it.** `[managing-notifications]`
- **Use communication notifications, built on SiriKit intents, for direct communication such as messages and calls.** Build: `INSendMessageIntent`, `UNNotificationContentProviding`. `[managing-notifications]`
- **Use Critical only with the entitlement, and only for urgent health and safety information.** `[managing-notifications]`

### Apple Watch

- **Treat the short look as a glance, not the only channel for critical information, and keep its title discreet.** `[notifications]`
- **Provide a static long-look interface; add a dynamic one too.** The system falls back to static when the iPhone companion is unreachable. `[notifications]`
- **Offer up to four custom actions, and put the most-used first.** A double tap runs the first nondestructive action. Dismiss is always added at the bottom. `[notifications]`
- **Style the sash and content area deliberately.** The sash shows the app icon and name, in a custom color or blurred. The content background is transparent by default; white at 18% opacity matches system notifications. `[notifications]`

**Build** — User Notifications: `UNNotificationInterruptionLevel`, `UNNotificationSound`, `hiddenPreviewsBodyPlaceholder`, `INSendMessageIntent`, `UNNotificationContentProviding`.

**Mistakes** — Notifications for errors · a notification that only says "open the app" · a notification for every step of a long task · an action that opens the app · Time Sensitive for marketing · a badge showing a non-notification number · a long title with the app name repeated.

## Controls

**Use when** a single action or on/off state is worth reaching from Control Center, the Lock Screen or the Action button without launching the app. `[controls]`
**Avoid when** completing the action needs the full app. `[judgment]`

Surfaces: Control Center shows the symbol, and at larger sizes the title and value. The Lock Screen shows the symbol. On iPhone, pressing and holding a control assigned to the Action button shows its symbol and value in the Dynamic Island. `[controls]`

- **Use a descriptive SF Symbol; for toggles, supply an on and an off symbol.** For example, `door.garage.open` and `door.garage.closed`. `[controls]`
- **Update the control when someone uses it, when an action completes, and when a push notification changes its state.** Show when an action is still running. `[controls]`
- **Tint the on state with your brand color, and check that the tint works in the Dynamic Island.** `[controls]`
- **Animate toggles between on and off, and animate button actions with a duration until they finish.** Build: `SymbolEffect`. `[controls]`
- **Use placeholder text for a title or value that varies.** It shows in the controls gallery and before assignment to the Action button. `[controls]`
- **Prompt for configuration the first time the control is added.** Build: `promptsForUserConfiguration()`. `[controls]`
- **Write Action button hint text as a verb phrase, such as "Hold for Silent".** Build: `controlWidgetActionHint(_:)`. `[controls]`
- **Redact the title and value on a locked device, and say whether the symbol state is redacted too.** Redacted toggles show the symbol in its off state. `[controls]`
- **Require authentication for actions that affect security, such as locking doors or starting a car.** Build: `IntentAuthenticationPolicy`. `[controls]`
- **For a camera control on a locked device (iOS 18 and later), use the same camera UI as the app and explain how to add the control.** Anything beyond capture needs unlock. Build: `LockedCameraCapture`. `[controls]`

**Mistakes** — A symbol that doesn't say what the control does · a toggle without an off symbol · controls that don't update after a remote change · unredacted personal data on the locked screen.

## App Shortcuts and app schemas

**Use when** a few common, self-contained tasks should run from Siri, Spotlight, the Shortcuts app or the Action button. `[app-shortcuts]`
**Adopt app schemas first** for common domains such as email, music or photos. Use App Shortcuts for what the schemas don't cover. `[app-shortcuts]` `[siri]`

- **Adopt an app schema for common domains; on supported devices, Siri and other system experiences then surface features without individual shortcuts.** Added June 2026. `[app-shortcuts]`
- **Offer up to 10 App Shortcuts per app, the most generally useful first.** The order sets the first appearance in Spotlight and the Shortcuts app on iOS and iPadOS; the system then ranks by use. `[app-shortcuts]`
- **Keep activation phrases brief and natural, include the app name, and define natural variants.** `[app-shortcuts]`
- **Allow at most one optional parameter, with predictable values people can recall.** For a missing value, ask a follow-up and default to the most likely option. `[app-shortcuts]`
- **Put all critical information in the full dialogue text, because AirPods and HomePod respond audibly.** `[app-shortcuts]`
- **Use snippets for static or interactive views, and Live Activities for timers and countdowns.** `[app-shortcuts]`
- **Make shortcuts discoverable with occasional tips in the app at the moment a shortcut is relevant.** Build: `SiriTipUIView`. `[app-shortcuts]`
- **Write "App Shortcuts" and "Shortcuts" in title case, with "Shortcuts" plural; write individual shortcuts in lowercase.** `[app-shortcuts]`
Build: App Intents; `AppShortcutPhrase`; `IntentDialog(full:supporting:systemImageName:)`; `LiveActivityIntent`; SiriKit for legacy intents. On Mac, App Shortcuts aren't supported, but App Intents actions still appear in the Shortcuts app. `[app-shortcuts]`

## Snippets

**Use when** a Siri or App Shortcut action should show an outcome or ask for confirmation in a compact overlay. `[snippets]`
**Avoid when** the content needs more than a glance; deep-link to the app instead. `[snippets]`

- **Pick the type by intent: a result shows an outcome; a confirmation asks the person to act.** A confirmation has a secondary Cancel and a primary button; the default label is Continue. Name the primary button for the action, such as Order, not OK. A result has only a Done button. `[snippets]`
- **Keep the custom view no taller than 400 pt.** The dialogue sits above it and the buttons below. `[snippets]` (The 2025 talk said 340 pt; see Facts to verify.)
- **Omit the dialogue from the visual layout; the snippet must make sense without it.** Spoken dialogue is for audio-only use. `[snippets]` `[talk: Design interactive snippets, 2025]`
- **Check contrast of the custom content against the system background in light and dark appearances.** A vibrant background is fine if it holds up at a distance. `[snippets]` `[talk: Design interactive snippets, 2025]`
- **Deep-link to the app for more detail rather than crowding the snippet.** `[snippets]`

Platforms: iOS, iPadOS and macOS. Not on tvOS, visionOS or watchOS. `[snippets]`

Build: App Intents; "Displaying static and interactive snippets" (developer doc); `ConfirmationActionName` for system button labels.

## Status bars

**Use when** the status bar sits over content on iPhone or iPad. Not supported on macOS, tvOS, visionOS or watchOS. `[status-bars]`

- **Keep the status bar readable over scrolling content: place a scroll edge effect behind it, not a transparent bar over controls.** Don't let content under the bar look interactive when it isn't. `[status-bars]` Build: `ScrollEdgeEffectStyle`, `UIScrollEdgeEffect`.
- **Hide the status bar temporarily for full-screen media, and show it again with a simple gesture.** Photos shows it again with one tap. `[status-bars]`
- **Never hide the status bar permanently.** Without it, people leave the app to check the time or Wi-Fi. `[status-bars]`
- **Set the style with `preferredStatusBarStyle` using `UIStatusBarStyle`.** `[status-bars]`

## Complications and watch faces

**Use when** a watch app has essential, dynamic information that people check at a glance on the watch face. `[complications]`

- **Show dynamic content that stays up to date, not a static icon.** A static complication is less likely to keep a prominent place. `[complications]`
- **Support every complication family you can; if a family has no useful data, show an image that still launches the app.** `[complications]`
- **Offer several complications per family, each deep-linked to a different area of the app.** Shareable watch faces let people use a curated set. `[complications]` `[watch-faces]`
- **Choose the gauge style by the data:** closed for a percentage of a whole, open for arbitrary ranges, segmented for rapid changes within a range. `[complications]`
- **Make tinted mode work: no color-only meaning, and a tinted image version if the full-color image looks poor desaturated.** `[complications]`
- **Use line widths of 2 pt or more.** Thin lines are hard to see in motion. `[complications]`
- **Provide static placeholder images for each family, and choose update times by when the data matters; the timeline and update count are limited.** `[complications]`
- **For watchOS 9 and later, build complications with WidgetKit; keep ClockKit only for older watchOS support.** Build: WidgetKit; `CLKComplicationDataSource` (legacy). `[complications]`
- **Make shareable watch faces include a preview and a graceful fallback.** If someone picks a face the device doesn't support, offer an alternative configuration instead of an error. `[watch-faces]`

Regular circular image size (pt):

| Image | 40mm | 41mm | 44mm | 45mm/49mm | Slug |
|---|---|---|---|---|---|
| Image | 42x42 pt (84x84 px @2x) | 44.5x44.5 pt (89x89 px @2x) | 47x47 pt (94x94 px @2x) | 50x50 pt (100x100 px @2x) | `complications` |
| Closed gauge | 27x27 pt (54x54 px @2x) | 28.5x28.5 pt (57x57 px @2x) | 31x31 pt (62x62 px @2x) | 32x32 pt (64x64 px @2x) | `complications` |
| Open gauge | 11x11 pt (22x22 px @2x) | 11.5x11.5 pt (23x23 px @2x) | 12x12 pt (24x24 px @2x) | 13x13 pt (26x26 px @2x) | `complications` |
| Stack (not text) | 28x14 pt (56x28 px @2x) | 29.5x15 pt (59X30 px @2x) | 31x16 pt (62x32px @ 2x) | 33.5x16.5 pt (67x33 px @2x) | `complications` |

Corner image size (pt):

| Image | 40mm | 41mm | 44mm | 45mm/49mm | Slug |
|---|---|---|---|---|---|
| Circular | 32x32 pt (64x64 px @2x) | 34x34 pt (68x68 px @2x) | 36x36 pt (72x72 px @2x) | 38x38 pt (76x76 px @2x ) | `complications` |
| Gauge | 20x20 pt (40x40 px @2x) | 21x21 pt (42x42 px @2x) | 22x22 pt (44x44 px @2x) | 24x24 pt (48x48 px @2x) | `complications` |
| Text | 20x20 pt (40x40 px @2x) | 21x21 pt (42x42 px @2x) | 22x22 pt (44x44 px @2x) | 24x24 pt (48x48 px @2x) | `complications` |

Rectangular image size (pt):

| Content | 40mm | 41mm | 44mm | 45mm/49mm | Slug |
|---|---|---|---|---|---|
| Large image with title * | 150x47 pt (300x94 px @2x) | 159x50 pt (318x100 px @2x) | 171x54 pt (342x108 px @2x) | 178.5x56 pt (357x112 px @2x) | `complications` |
| Large image without title * | 162x69 pt (324x138 px @2x) | 171.5x73 pt (343x146 px @2x) | 184x78 pt (368x156 px @2x) | 193x82 pt (386x164 px @2x) | `complications` |
| Standard body | 12x12 pt (24x24 px @2x) | 12.5x12.5 pt (25x25 px @2x) | 13.5x13.5 pt (27x27 px @2x) | 14.5x14.5 pt (29x29 px @2x) | `complications` |
| Text gauge | 12x12 pt (24x24 px @2x) | 12.5x12.5 pt (25x25 px @2x) | 13.5x13.5 pt (27x27 px @2x) | 14.5x14.5 pt (29x29 px @2x) | `complications` |

\* Both large-image layouts include a four-point corner radius automatically. `[complications]`

Default SwiftUI text for a regular circular complication: Rounded style, Medium weight, 12 pt (40mm), 12.5 pt (41mm), 13 pt (44mm), 14.5 pt (45mm/49mm). `[complications]` For inline, modular, legacy template and extra-large sizes, read `python3 scripts/hig.py get complications`.

**Mistakes** — A static icon in place of live data · the same deep link for every complication · color-only status that disappears in tinted mode · lines thinner than 2 pt · no placeholders · a face shared without a fallback for older watches.

## Top Shelf (tvOS)

**Use when** the app wants full-screen featured content when people select it in the Dock on Apple TV. `[top-shelf]`

- **Feature new releases or episodes; don't show content people already bought or watched.** `[top-shelf]`
- **Avoid ads, and show prices only when people show interest.** `[top-shelf]`
- **Give the carousel a title, and use the two system buttons: a primary playback button and More Info.** `[top-shelf]`
- **Always supply a static fallback image, sized 2320x720 pt, and don't make it look interactive.** `[top-shelf]`
- **For a scrolling inset banner, provide three to eight images, and put all text inside the image and in its accessibility label.** `[top-shelf]`
- **For a sectioned content row, load enough images to fill the full width, and include at least one label.** `[top-shelf]`

| Aspect | Image size (pt) | Slug |
|---|---|---|
| Static fallback (tvOS flips and blurs it to fit 16:9 at 1920 px width) | 2320x720 pt (2320x720 px @1x, 4640x1440 px @2x) | `top-shelf` |
| Scrolling inset banner, actual | 1940x692 pt (1940x692 px @1x, 3880x1384 px @2x) | `top-shelf` |
| Scrolling inset banner, focused/safe zone | 1740x620 pt (1740x620 px @1x, 3480x1240 px @2x) | `top-shelf` |
| Scrolling inset banner, unfocused | 1740x560 pt (1740x560 px @1x, 3480x1120 px @2x) | `top-shelf` |

Sectioned rows use poster (2:3), square (1:1) and 16:9 images; read the Top Shelf page for their sizes. `[top-shelf]`

## Siri

**Use when** exposing an app's actions and content to Siri, Spotlight, the Shortcuts app and Apple Intelligence. `[siri]`

- **Adopt App Intents, and an app schema where your domain has one; annotate onscreen content with app entities so Siri can resolve "this" and "that".** Donate entities to the on-device Spotlight index, and donate actions people take often. `[siri]`
- **Write dialogue that is clear, short and able to stand alone when it's spoken.** Avoid jokes and filler; they repeat each time someone hears them. `[siri]`
- **Use specific error messages, such as "Sorry, we're out of chicken noodle soup".** `[siri]`
- **Keep responses device-independent, omit the app name, and avoid pronouns where they aren't needed.** Ask "Who should I send it to?" rather than a question that presumes who the recipient is. `[siri]`
- **Use a custom response only when built-in responses fall short, and never advertise in Siri responses.** `[siri]`
- **Refer to Siri by name, not as "she" or "him"; never impersonate Siri or use reserved phrases such as "Call 911" or "Hey Siri".** `[siri]`
- **In a localized context, translate only the word "Hey" in "Hey Siri"; Siri is never translated.** `[siri]`

Build: App Intents; "App schema domains" and "Apple Intelligence and Siri AI" (developer docs).

## Generative AI

**Use when** the feature generates or transforms text, images or other content, and gives clear value: time saved, better communication or more creativity. `[generative-ai]`
**Avoid when** the output could mislead someone about facts, or could cause harm if it's wrong. `[generative-ai]`

- **Keep people in control and say where AI is used: they can dismiss, revert or retry content, and must never be led to think AI output is human-written.** `[generative-ai]`
- **Make sure the app works without the AI feature, or offer a non-AI fallback where possible.** `[generative-ai]`
- **Set expectations up front: a short tutorial, curated starting suggestions, and known limits.** `[generative-ai]`
- **Choose the model type by need: on-device for privacy, speed and offline use; server-based for more processing or a larger context.** Before sending data to a server, say so, show what's shared, and say what's stored or used for training. `[generative-ai]`
- **Ask permission before using personal data, use the minimum, and offer an opt-out.** `[generative-ai]`
- **Scope generation tightly, and say that AI content may contain errors.** Don't request facts the model can't verify. `[generative-ai]`
- **Ask for confirmation before irreversible or significant actions, such as deleting or purchasing.** `[generative-ai]`
- **Let people refine or revert results: put Edit, Undo, Retry or Adjust near the output, and show that a correction took effect.** Added June 2026. `[generative-ai]`
- **Give specific progress messages during generation.** "Summarizing key themes from your notes" beats "Processing…". If something fails, say what happened and the next step. Added June 2026. `[generative-ai]`
- **Offer alternate results when the request is ambiguous, and make them meaningfully different.** `[generative-ai]`
- **When a request is blocked, coach people with example requests that work.** `[generative-ai]`
- **Make feedback voluntary and easy (thumbs up and down in a clear place that doesn't interrupt), and separate the model from the experience so you can swap models later.** `[generative-ai]`

The Foundation Models framework needs a compatible device with Apple Intelligence turned on, so plan the fallback. `[generative-ai]`

**Mistakes** — A "Processing…" spinner for minutes · AI output applied with no way to undo · no disclosure · no fallback when the device can't run the model · facts presented without a source or a caveat.

## Machine learning UX

**Use when** a feature learns from data to suggest, rank, predict or recognize. Classify the feature first; the classification sets the design. `[machine-learning]`

| Dimension | Question | Design consequence | Slug |
|---|---|---|---|
| Critical or complementary | Can the app work without it? | Critical features need reliable results; complementary ones can be more forgiving | `machine-learning` |
| Private or public | How sensitive is the data? | Sensitive data raises the bar for accuracy; always protect privacy | `machine-learning` |
| Proactive or reactive | Did people ask for the result? | Proactive results face less tolerance, so raise the threshold before showing them | `machine-learning` |
| Visible or invisible | Do people see and choose the results? | Invisible features need another channel for feedback | `machine-learning` |
| Dynamic or static | Does the model learn while in use? | Dynamic features often need calibration and feedback | `machine-learning` |

- **Anticipate mistakes, and give people a way to recover that matches the consequence.** A wrong keyboard suggestion is minor; a wrong route that makes someone miss a flight is serious. `[machine-learning]`
- **Set limitations up front, show how to get good results, and explain poor results when they happen.** `[machine-learning]`
- **Make corrections familiar and immediate, and persist them.** Prefer guided corrections (a list of alternatives) over freeform ones when you can. `[machine-learning]`
- **Show several meaningfully different options when intent is ambiguous, with the most likely first.** Avoid long lists; a few options on one screen. `[machine-learning]`
- **Show confidence only once you've verified it tracks result quality, and translate it into actions or categories.** "This is a good time to buy" beats "97% match". `[machine-learning]`
- **For proactive features, don't show results below a confidence threshold.** `[machine-learning]`
- **Write attributions that state the factual basis, such as "Because you listen to pop music".** Avoid "Because you love…" and jargon; explain results with objective facts, not guesses about taste. `[machine-learning]` `[talk: Designing Great ML Experiences, 2019]`
- **Ask for explicit feedback only when needed, make it voluntary, and say what each option does.** "Suggest less pop music" describes the consequence; "Dislike" doesn't. `[machine-learning]`
- **Favor negative feedback, act on it immediately and persistently, and prefer implicit signals from several sources, weighting recent behavior.** Don't let the feedback loop narrow the options people see. `[talk: Designing Great ML Experiences, 2019]` `[machine-learning]`
- **Calibrate only when the feature can't run without it, early, once, and let people edit or remove the data.** `[machine-learning]`
- **Withhold sensitive suggestions on shared devices, and tell people how the app uses their information.** `[machine-learning]`

**Mistakes** — A bare percentage as a confidence signal · attributions that profile the person · a feedback control with no effect · calibration asked for again and again · proactive results with no threshold.

## Facts to verify

- **Snippet height:** the HIG page (June 2026) gives a 400 pt maximum for the custom view. The WWDC25 snippets talk said to avoid content over 340 pt. This file uses 400 pt; re-check if the 340 pt limit reappears in current documentation.
- **Live Activity StandBy scale:** the HIG page says "scaled up by 2x"; the 2023 talk says 200%. Same value.
- **Limited-width layout (28 pt):** added to the HIG on 13 Oct 2026. The talk notes don't cover it.
- **Spoken names:** "numeric content transition" (2023 talk) and "SwiftUI container" (2020 talk) aren't confirmed in the HIG pages, so they're left out here.
