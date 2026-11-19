# Interaction Patterns

> **Sources:** HIG `launching`, `onboarding`, `privacy`, `loading`, `feedback`, `modality`, `entering-data`, `settings`, `undo-and-redo`, `managing-accounts`, `searching`, `drag-and-drop`, `file-management`, `offering-help`, `ratings-and-reviews`, `managing-notifications`, `multitasking`, `going-full-screen`, `collaboration-and-sharing`, `playing-audio`, `playing-video`, `printing`, `live-viewing-apps`, `workouts`, `charting-data` (snapshot 19 Nov 2026) · Talks: Love at First Launch 2017, Discoverable design 2021, Designing Notifications 2018, Make features discoverable with TipKit 2023, Design an effective chart 2022 ·
> **Live check:** `python3 scripts/hig.py get <slug>`

How the common app-level flows should behave: first launch, permissions, loading, errors, settings, accounts, files, media and more. Components themselves (alerts, sheets, search fields, charts) live in the sibling files; this file decides *when* and *how* to use them.

## Contents

1. [Launching](#launching) · 2. [Onboarding](#onboarding) · 3. [Privacy and permission requests](#privacy-and-permission-requests) · 4. [Loading](#loading) · 5. [Feedback](#feedback) · 6. [Modality](#modality) · 7. [Entering data](#entering-data) · 8. [Settings](#settings) · 9. [Undo and redo](#undo-and-redo) · 10. [Managing accounts](#managing-accounts) · 11. [Searching](#searching) · 12. [Drag and drop](#drag-and-drop) · 13. [File management](#file-management) · 14. [Offering help (tips, tooltips)](#offering-help) · 15. [Ratings and reviews](#ratings-and-reviews) · 16. [Managing notifications](#managing-notifications) · 17. [Multitasking](#multitasking) · 18. [Going full screen](#going-full-screen) · 19. [Collaboration and sharing](#collaboration-and-sharing) · 20. [Playing audio](#playing-audio) · 21. [Playing video](#playing-video) · 22. [Printing](#printing) · 23. [Live-viewing apps](#live-viewing-apps) · 24. [Workouts](#workouts) · 25. [Charting data](#charting-data) · 26. [Quick checklist](#quick-checklist)

Related files: `navigation-structure.md` (search placement, tab bars, hierarchy), `components-actions-presentation.md` (alerts, sheets, popovers, share sheets), `components-input-content-status.md` (text fields, pickers, progress, charts), `writing.md` (copy for prompts and errors), `system-experiences.md` (notification surfaces, widgets), `accessibility-inclusion.md`, `motion-haptics.md`.

## Launching

**Use when** the app opens, from tap to a usable first screen. **Avoid** treating launch as a branding moment.

**Rules**
- **Launch instantly.** People want to start right away and sometimes will not wait more than a couple of seconds. `[launching]`
- **Provide a launch screen only where the platform needs one.** iOS, iPadOS and tvOS show it the instant the app starts; macOS, visionOS and watchOS do not require one. `[launching]`
- **Make the launch screen nearly identical to the first screen.** Anything that differs causes a visible flash. If the first screen is a solid color, the launch screen is only that color. Match the device's orientation and appearance mode (light/dark). `[launching]`
- **Put no text, logo or ad on the launch screen.** Text is never localized there; it is not a branding opportunity or an "About" window. A logo is fine only if it is a fixed part of the first screen. `[launching]`
- **Restore the previous state.** Return to the last scroll position and reopen windows where they were left, so nobody retraces steps. `[launching]`
- **If you need a splash screen, show it at the start of onboarding** (or right after launch if there is no onboarding), and only briefly. `[launching]` `[onboarding]`
- **Do not make large downloads block first use.** Ship enough media in the app package to start; fetch big assets in the background (Background Assets framework). `[onboarding]` `[loading]`

**Platforms**
- **iOS/iPadOS** — launch in the device's current orientation if both are supported; if only one is supported, launch in it. A landscape-only app must work whichever way the device was rotated. `[launching]`
- **tvOS** — the launch screen is static (unlike layered images). In a live-viewing app, consider starting playback automatically a few seconds after launch. `[launching]`
- **visionOS** — consider launching into the Shared Space even for a fully immersive app, with a control to enter the immersive Full Space. `[launching]`

**Build** — iOS launch screens are set in Xcode; visionOS/macOS/watchOS need none. SwiftUI document apps can use `DocumentGroupLaunchScene` (see [File management](#file-management)). `[launching]` `[file-management]`

## Onboarding

**Use when** the app genuinely needs an introduction. **Avoid** when the interface can explain itself; the ideal is no upfront instruction at all. `[talk: Love at First Launch, 2017]`

Onboarding happens *after* launch finishes; it is not part of launch. Design it to be "fast, fun, and optional". `[onboarding]`

**Rules**
- **Teach through interactivity.** People retain more when they perform the task than when they read about it; let them safely try an action or mechanic. `[onboarding]`
- **Prefer context-specific tips over one big flow.** Show instructions near the thing they describe, while the person is doing the task (TipKit; see [Offering help](#offering-help)). `[onboarding]`
- **If a prerequisite flow is unavoidable, keep it brief and light on memorizing.** Teaching too much overwhelms and gets skipped. `[onboarding]`
- **Make any separate tutorial optional.** If skipped, do not show it again on later launches, but keep it findable (help, account or settings area). `[onboarding]`
- **Teach your app, not the system.** Do not explain how iOS or the device works. `[onboarding]`
- **Lead with content, not registration.** The first launch is a first impression; asking too much early makes people delete the app. `[talk: Love at First Launch, 2017]`
- **Postpone nonessential setup and customization.** Ship sensible defaults so people can start immediately. `[onboarding]`
- **Keep licensing and legal text out of the flow.** The App Store already shows agreements; if you must include them, integrate them without disrupting the experience. `[onboarding]`
- **Let people experience the app before asking for a rating or a purchase.** `[onboarding]`
- **Put permission requests in context** unless the app cannot work without the access (see next section). If you do ask during onboarding, use it to show why and what the benefit is. `[onboarding]` `[privacy]`
- **Show the benefit as soon as a permission is granted.** `[talk: Love at First Launch, 2017]`
- **Make the screen show what it can do before anyone touches it.** Tutorials get skipped; discoverability comes from visible features, familiar words and symbols, hinted gestures and a sense of control. `[talk: Discoverable design, 2021]`

## Privacy and permission requests

**Use when** the app needs personal data or a protected resource. Full page: `python3 scripts/hig.py get privacy`.

**What requires permission** — personal data (location, health, financial, contacts); user-generated content (messages, calendar, photos, audio, video, Apple Music activity, HomeKit data); protected resources (Bluetooth peripherals, home automation, Wi-Fi, local networks); camera and microphone; ARKit data in a visionOS Full Space (hand tracking, plane estimation, image anchoring, world tracking); the advertising identifier used for tracking. `[privacy]`

**Rules**
- **Request only data you actually need**, as specifically as possible. Asking for more, or asking before the person shows interest in the feature, erodes trust. `[privacy]`
- **Ask when the feature is used, not at launch.** Exception: when the need is obvious and required (a navigation app asking for location; a visionOS game that bounces objects off walls needing surroundings). `[privacy]`
- **Write the purpose string as one brief, complete, specific sentence** in sentence case, active voice, ending with a period. The system shows it after the app name and before the buttons. `[privacy]`

| Quality | Example | Why |
|---|---|---|
| Good | "The app records during the night to detect snoring sounds." | Active, says how and why. `[privacy]` |
| Bad | "Microphone access is needed for a better experience." | Passive, vague. `[privacy]` |
| Bad | "Turn on microphone access." | Imperative, no justification. `[privacy]` |

- **A pre-alert custom screen (camera, microphone, location, contacts, calendar, tracking) gets exactly one button**, titled "Continue" or "Next" and clearly leading to the system alert. Never title it "Allow", and never add Close/Cancel/skip actions (legal consent is the only exception). `[privacy]`
- **Never precede the tracking alert with anything misleading.** Incentives, a fake request, an image of the alert, or annotating the screen behind the alert lead to App Review rejection. A legally required consent screen before or after is allowed. `[privacy]`
- **Prefer the location button** (a lightweight one-time grant at the moment a task needs location). You can change its title (e.g. "Current Location"), glyph (filled/outlined), colors and corner radius; nothing else. Low contrast or too much translucency can make the system refuse the location grant on tap; make the text fit at all accessibility sizes and in translation. `[privacy]`
- **Process on device where possible; use system security.** Store secrets in the keychain, never in plain-text files; use passkeys instead of passwords alone (add two-factor if passwords stay); use Face ID/Optic ID/Touch ID to protect logged-in apps; do not invent custom authentication. `[privacy]`
- **Honor Hide My Email and Mail Privacy Protection.** `[privacy]`

**Platforms** — macOS: sign with Developer ID for outside-store distribution, sandbox the app (required for Mac App Store), and do not assume who is signed in (fast user switching). visionOS: ARKit data needs a Full Space plus permission; the back camera gives blank input and the front camera is only for spatial Personas after permission; remove or replace camera features when porting. `[privacy]`

**Build** — `LocationButton` (SwiftUI) / `CLLocationButton`; `SecureField` for passwords; the standard system alert shows your purpose string. `[privacy]` `[entering-data]`

## Loading

**Principle** — "The best content-loading experience finishes before people become aware of it." `[loading]`

**Rules**
- **Show something as soon as possible.** A blank screen reads as a bug. Show placeholder text, graphics or animation and swap in real content as it arrives. `[loading]`
- **Never block the rest of the app.** Load in the background so people can do other things (a game can load the next level while the player reads a menu). `[loading]`
- **For unavoidably long waits, give people something worth viewing** — hints, tips, new features — and estimate the remaining time well so the content is neither skipped nor repeated. `[loading]`
- **Use progress indicators for waits beyond a moment or two.** Determinate when the duration is known, indeterminate when not (see `components-input-content-status.md`). `[loading]`
- **Download big assets in the background** (Background Assets: right after install, during updates, or at other nondisruptive times). `[loading]`
- **Games may use a custom loading view** that fits the game's style. `[loading]`
- **Skeleton/placeholder layouts that mirror the final layout are the common implementation** of "show placeholders" `[judgment]`; keep them static or very subtly animated.

**Platforms**
- **watchOS** — avoid loading indicators where you can; show content immediately. If a second or two is needed, an indicator beats a blank screen. Avoid *indeterminate* indicators entirely; reassure people they will get a notification when it completes. `[loading]` `[feedback]`
- **tvOS video** — avoid loading screens; if loading takes more than two seconds, show a black screen with a centered activity spinner and no surrounding content, only until playback can begin. `[playing-video]`

## Feedback

**Principle** — match the significance of the information to the way it is delivered. Status is passive and glanceable; a warning about data loss interrupts. `[feedback]`

| Situation | Delivery |
|---|---|
| Ongoing status | Integrate near the item it describes (e.g. Mail's last-update text and unread count in the toolbar) `[feedback]` |
| Critical, ideally actionable information | Alert `[feedback]` |
| Unexpected, irreversible data loss about to happen | Warn first `[feedback]` |
| Expected data loss (trashing a file in Finder) | No warning `[feedback]` |
| Significant task completed (e.g. Apple Pay) | Confirm; skip for routine tasks since people expect success `[feedback]` |
| A command cannot be carried out | Say so and explain why (e.g. Maps: same start and end) `[feedback]` |

**Rules**
- **Prefer in-place, integrated feedback over alerts.** Alerts disrupt context, lose impact if overused, and should not carry unimportant information. `[feedback]`
- **Use more than one channel.** Color + text + sound + haptics, so feedback works when silenced, looked away from, or used with VoiceOver. `[feedback]` (see `accessibility-inclusion.md`, `motion-haptics.md`)
- **Keep alerts for critical, actionable information.** `[feedback]`
- **Do not warn when data loss is the expected result.** `[feedback]`
- **watchOS** — never show an indeterminate progress indicator; an animated one makes people keep watching. `[feedback]`

## Modality

**Definition** — a separate dedicated mode that blocks the parent view and needs an explicit action to dismiss. `[modality]`

**Use when** it ensures critical information is received, confirms or modifies a recent action, lets people finish a narrow task without losing context, or gives an immersive or focused experience. **Avoid when** there is no clear benefit. `[modality]`

**Rules**
- **Present modally only for a clear benefit.** It pulls people out of context and demands dismissal. `[modality]`
- **Keep modal tasks simple, short and streamlined.** Complexity makes people lose the task they suspended. `[modality]`
- **Do not build an app within the app.** If a modal task has subviews, give a single path through them and avoid buttons that look like the dismiss button. `[modality]`
- **Always give an obvious way to dismiss.** iOS, iPadOS, watchOS: a button in the top toolbar or swipe down. macOS, tvOS: a button in the main content view. `[modality]`
- **Confirm before discarding user-generated content** when a dismiss (gesture or button) would lose it, e.g. an iOS action sheet with a save option. `[modality]`
- **Title the modal with its task** (or add descriptive text) so people keep their place. `[modality]`
- **Show one modal at a time.** Let people dismiss before presenting another. An alert may appear above anything, but never show more than one alert at once. `[modality]`
- **Consider a full-screen modal style** for in-depth content or complex multistep tasks (video, photos, camera, markup, photo editing). `[modality]`

**Components** — alerts, sheets, popovers, action sheets (confirmation dialogs), activity views, and separate windows on iPadOS/macOS/visionOS: see `components-actions-presentation.md`. SwiftUI presentation modifiers, `UIModalPresentationStyle` (UIKit) and modal windows and panels (AppKit) are the code entry points. `[modality]`

## Entering data

**Principle** — minimize typing; gather what you can from the system and support every input method. `[entering-data]`

**Rules**
- **Get information from the system when possible** (settings, or permissioned data such as location or calendar) instead of asking. `[entering-data]`
- **Be clear what the field needs.** Use a prompt ("username@company.com") or introductory label ("Email"); prefill sensible defaults. `[entering-data]`
- **Offer choices instead of text entry.** A picker, menu or other selection component is usually faster than typing. `[entering-data]`
- **Support drag and drop and paste** as input. `[entering-data]`
- **Validate as people type**, and report problems immediately rather than after a long form. For numbers, use a number formatter (accepts only numerals; can show decimals, percent, currency). `[entering-data]`
- **Make required fields clear.** Enable Next/Continue only after the required data is entered. `[entering-data]`
- **Use a secure field for sensitive input** (`SecureField`; filled circles per character). Never prepopulate a password field; use biometric or keychain authentication. In visionOS the wearer sees secure entry but others (e.g. AirPlay viewers) do not; a tvOS digit entry view can obscure numerals (`isSecureDigitEntry`). `[entering-data]`
- **macOS** — consider an expansion tooltip showing the full text of a clipped field. `[entering-data]`

See `components-input-content-status.md` for text fields, pickers and keyboards; `inputs.md` for keyboards.

## Settings

**Where a setting belongs**

| Kind | Place | Source |
|---|---|---|
| Task-specific (show/hide parts of a view, reorder, filter) | In the screen it affects | `[settings]` |
| General, infrequently changed (window setup, game saving, account options) | App's own settings area | `[settings]` |
| Only the most rarely changed app options; permissions | System Settings app, plus a button that opens it | `[settings]` |
| Global preferences (accessibility, scrolling, authentication) | Never duplicate; follow the system | `[settings]` |

**Rules**
- **Choose defaults that serve the most people** so most never open settings. `[settings]`
- **Minimize the number of settings.** Too many make an app feel less approachable and hard to search. `[settings]`
- **Do not ask for setup you can detect** (connected controller, Dark Mode). `[settings]`
- **Respect systemwide settings and do not add redundant versions.** A custom copy implies the system setting does not apply to your app. `[settings]`
- **Make settings reachable as expected.** Command-Comma (,) with a hardware keyboard; Esc in games. `[settings]`
- **Prefer in-context options** over a settings trip, which forces people to suspend the task and hides the result. Games adjust approach as gameplay. `[settings]`

**Platforms**
- **macOS settings window** — open it from the **Settings** item in the App menu (document-level options go in the File menu); do not add a settings button to a window toolbar. Dim minimize and maximize buttons. Use a noncustomizable toolbar of panes that stays visible and marks the active pane. Update the title to the pane name, or "App Name Settings" if there is one pane. Restore the last viewed pane. `[settings]`
- **watchOS** — apps do not add custom settings to the Settings app; put a few essential options at the bottom of the main view or in a More menu. `[settings]`
- **iOS/iPadOS/tvOS/visionOS** — no additional rules. `[settings]`

**Build** — SwiftUI `Settings`; `UserDefaults` for storage. `[settings]`

## Undo and redo

**Principle** — people try undo repeatedly until something changes, so predict and show what it will do. `[undo-and-redo]`

**Rules**
- **Help people predict the result.** Name the action in the menu item ("Undo Typing", "Redo Bold") or in the shake-to-undo alert. `[undo-and-redo]`
- **Show the result.** If the undone content is off screen, scroll to it so people do not think nothing happened and repeat it. `[undo-and-redo]`
- **Do not cap undo steps without a reason.** People expect to undo everything since opening or saving. `[undo-and-redo]`
- **Consider batch revert** for related adjustments, or "revert to last save/open". `[undo-and-redo]`
- **Add undo/redo buttons only when necessary,** using the standard symbols in a toolbar. Normal routes are the Edit menu, keyboard shortcuts, and shaking an iPhone. `[undo-and-redo]`
- **Do not redefine standard gestures** such as the three-finger swipe or shake. `[undo-and-redo]`
- **Make undo available for destructive actions instead of confirming first** where possible (see also [Drag and drop](#drag-and-drop)). `[judgment]`

**Platforms**
- **iOS/iPadOS** — the alert title gets an automatic "Undo " or "Redo " prefix; supply only a word or two ("Undo Name", "Redo Address Change"). `[undo-and-redo]`
- **macOS** — Undo and Redo at the top of the Edit menu; Command–Z and Shift–Command–Z. `[undo-and-redo]`
- **tvOS/watchOS** — not supported. **visionOS** — no additional considerations. `[undo-and-redo]`

**Build** — Foundation `UndoManager`. `[undo-and-redo]`

## Managing accounts

**Rules**
- **Require an account only if core functionality needs it.** Otherwise let people use the app without one. `[managing-accounts]`
- **Delay sign-in as long as possible** (a shop lets people browse and asks at purchase). `[managing-accounts]`
- **Explain the benefits of an account and how to sign up,** briefly, in the sign-in view. `[managing-accounts]`
- **Prefer Sign in with Apple.** If you do not use it on iOS, iPadOS, macOS or visionOS, prefer **passkeys**; if you keep passwords, add two-factor authentication. `[managing-accounts]`
- **Name the authentication method on the button** ("Sign In with Face ID", not "Sign In"), and mention only methods available on this device (check biometry type with `LABiometryType`). `[managing-accounts]`
- **No in-app opt-in setting for biometrics.** It is enabled at system level. `[managing-accounts]`
- **Do not call account credentials a "passcode".** That is the device unlock code. `[managing-accounts]`

**Account deletion (required)**
- **If people can create an account in the app, they must be able to delete it, not just deactivate it.** Also follow regional law (right to be forgotten). `[managing-accounts]`
- **Start deletion inside the app.** If not possible, give a direct, easy-to-find link to the web page (not buried in the privacy policy or terms). `[managing-accounts]`
- **Keep the in-app and web deletion experiences equally simple.** `[managing-accounts]`
- **Consider scheduled deletion,** and always offer immediate deletion too. `[managing-accounts]`
- **Say when deletion will finish and notify people when it is done.** `[managing-accounts]`
- **Explain billing:** an auto-renewable subscription keeps billing through Apple after the account is deleted until it is cancelled; people must cancel or request a refund. Support deletion even if the subscription was not bought in the app. `[managing-accounts]`
- **If law requires you to keep accounts or data** (e.g. digital health records), describe clearly what is kept and the process. `[managing-accounts]`
- **Sign in with Apple accounts** — revoke the associated tokens on deletion. `[managing-accounts]`

**Platforms**
- **tvOS** — ask for minimal information; prefer sign-in via another device (associated domains); do not make people pick a profile each time on a shared account (tvOS 16+, `kSecUseUserIndependentKeychain`); for large data entry, send people to a website; the email keyboard screen lists recent addresses. TV provider apps: use TV Provider Authentication, do not show sign-out for system-level sign-in (point to Settings > TV Provider), never tell people to sign out via privacy controls. `[managing-accounts]`
- **watchOS** — use iCloud sync so Keychain autofill works. `[managing-accounts]`

## Searching

**Rules**
- **If search matters, give it a primary position.** Examples: a search field in the bottom toolbar (Notes); search as a dedicated tab (Photos, Apple TV). Placement details: `navigation-structure.md` (search fields and tab bars). `[searching]`
- **Offer one clearly identified place to search the whole app.** Local search is still fine in distinct sections, where it acts as a filter on the current view (iOS Music songs/albums). `[searching]`
- **Show the current scope** via descriptive placeholder text, a scope bar or a title (Mail always names the mailbox). `[searching]`
- **Provide suggestions** — recent searches before typing, predictive suggestions while typing (`searchSuggestions(_:)`). `[searching]`
- **Think about privacy before showing search history,** and provide a way to clear it. `[searching]`
- **Personalize with what you know** (recent terms, completions, corrections); offer scope and filters (date, size, type) when useful. `[searching]`

**Systemwide search (Spotlight)**
- Index app content with descriptive metadata so it is findable without opening the app. `[searching]`
- Supply a Spotlight File Importer (`CSImportExtension`) for custom file types and a Quick Look generator for custom documents. `[searching]`
- Prefer the system open and save views, which include a search field. `[searching]`
- Offer a button that starts a Spotlight search from the current selection. `[searching]`

Latest talk: "Design intuitive search experiences" (WWDC 2026) is listed in the HIG page; fetch the page for current terminology. `[searching]`

## Drag and drop

**Model** — source → destination; move within the same container, copy into a different container, always copy between apps. `[drag-and-drop]`

**Rules**
- **Support it throughout the app.** System text fields and text views get it for free. `[drag-and-drop]`
- **Offer alternatives.** Menu commands for copy/move; accessibility drag source and drop point descriptors (`accessibilityDragSourceDescriptors`, `accessibilityDropPointDescriptors`) on iOS/iPadOS. `[drag-and-drop]`
- **Choose move vs copy deliberately,** preferring whichever is least likely to cause frustration or data loss. `[drag-and-drop]`
- **Support multi-item drags** where sensible. iPadOS lets people add items to a drag in progress. `[drag-and-drop]`
- **Prefer undoable drops;** confirm when a drop cannot be undone (Finder, write-only folder), or offer reversal (Photos shared stream). `[drag-and-drop]`
- **Offer several representations, highest fidelity first** (e.g. PDF, then lossless PNG with transparency, then JPEG); as a destination, take the richest you can handle. `[drag-and-drop]`
- **Consider spring loading** (dragging over a button or segmented control activates it, as in Calendar's view switcher). `[drag-and-drop]`

**Feedback**
- Show a **translucent drag image once the drag moves about three points**; keep it until drop. `[drag-and-drop]`
- Modify the drag image only if it helps predict the result; avoid constant, radical changes. Use flocking to group multiple items. `[drag-and-drop]`
- Show whether a destination accepts the content (insertion point or highlight only while hovering and only if acceptable; nothing, or `circle.slash`, otherwise). Highlight one destination at a time. `[drag-and-drop]`
- On an invalid or failed drop, animate back to source or scale up and fade out. `[drag-and-drop]`

**Accepting drops**
- Auto-scroll the destination while dragging over it. `[drag-and-drop]`
- Extract only the relevant part (Mail takes just name and email from a contact). `[drag-and-drop]`
- With a hardware keyboard, check the **Option** key at drop time to force a copy inside the same container. `[drag-and-drop]`
- Show progress or a placeholder for slow transfers; show that a dropped item started a task (e.g. printing). `[drag-and-drop]`
- Keep dropped text's styling when both sides support it; otherwise use the destination's. `[drag-and-drop]`
- After a drop, keep the content selected in the destination; deselect in the source for cross-container moves/copies. `[drag-and-drop]`

**Platforms**
- **iOS/iPadOS** — allow multiple simultaneous drag activities (flocking and multiple drops). `[drag-and-drop]`
- **macOS** — drag to Finder in a format the app can reopen (Calendar `.ics`; text clippings); drag from an inactive window without activating it, preserving its background selection; optional number badge for multi-item drags; change the pointer (copy, drag link, disappearing item, operation not allowed); select and drag in one motion. `[drag-and-drop]`
- **visionOS** — launch a window/scene for content dropped into empty space via `NSUserActivity`. `[drag-and-drop]`
- **tvOS/watchOS** — not supported. `[drag-and-drop]`

## File management

**Rules**
- **Autosave.** Save periodically while editing and on close or app switch; do not make people save explicitly. `[file-management]`
- **Hide file extensions by default,** show them on request, and reflect that in open/save UI. `[file-management]`
- **Provide New/Open via menus and shortcuts** (iPadOS shows them in the Command-hold shortcut list; macOS File menu) **plus an Add (+) button.** `[file-management]`
- **Use the standard file browser unless you have an important reason not to.** If custom, start at a relevant location but let people see the rest of the file system. `[file-management]`
- **Use Quick Look** to preview files your app cannot open; provide a Quick Look generator for custom types. `[file-management]`

**Platforms**
- **iOS/iPadOS 18+** — document launcher (`DocumentGroupLaunchScene`): a title card with the app name plus two buttons, a background image with optional accessories, and a sheet with the file browser. Primary button creates a document (e.g. Numbers: Start Writing); secondary offers options (Choose a Template). Keep the background distinct and simple (solid color, gradient or pattern), keep name and both buttons clearly visible, test across sizes and orientations, animate sparingly (gentle, repeating). `[file-management]`
- **File provider extension (iOS/iPadOS)** — list only context-appropriate documents (a PDF editor lists PDFs), show dates/sizes/local-vs-remote, let people choose an export destination, and do not add your own top toolbar (the modal already has one). `[file-management]`
- **macOS** — support "open recent" and filters in custom open UI; customize the Open button title to the task (e.g. Insert); default new documents to "Untitled"; offer name/format/location in save; consider a custom accessory view in Save; Finder Sync extensions for badges and sync actions. `[file-management]`
- **macOS autosave off** — show unsaved changes with a dot on the close button and in the Window menu entry, and present a save dialog on close, quit, log out or restart. Never show the dot when autosave is on. You may append "Edited" to the title; remove it once saved. `[file-management]`
- **tvOS/visionOS/watchOS** — no additional considerations. `[file-management]`

## Offering help

**Choose by task size.** Inline view for one- or two-step tasks; a tutorial for complex multistep goals. Tie help to what the person is doing now and make it easy to dismiss. `[offering-help]`

**General rules**
- **Match language and imagery to the context** (no game controller on Siri Remote; no "click" on iPhone or "tap" on Mac). `[offering-help]`
- **Do not explain standard components.** Describe what the control does in your app; for a nonstandard input (Siri Remote held rotated 90°), prefer animation or graphics. `[offering-help]`
- **Keep help inclusive.** `[offering-help]`

**Tips (TipKit)** — small transient views for new or less obvious features.
- **Pick the right style.** Popover tip preserves content flow; inline tip keeps surrounding information visible; annotation-style inline tip points at a UI element; hint-style when not tied to one. tvOS uses popover only. `[offering-help]` `[talk: TipKit, 2023]`
- **Tips are for simple features.** More than three actions is too complicated. `[offering-help]`
- **Short, actionable, engaging:** one or two sentences, action-phrase title, benefit or instruction as the message. Not promotional, not an error message, not for cosmetic changes. `[offering-help]` `[talk: TipKit, 2023]`
- **Use rules** so a tip reaches only people who might benefit: parameter-based (persistent value) or event-based (donated events; the talk's example is three visits in the past five days). `[offering-help]` `[talk: TipKit, 2023]`
- **Pace them.** With several tips, set display frequency to a sensible cadence, e.g. once every 24 hours. The talk lists `.daily`, `.hourly`, a custom `TimeInterval` and `.immediate`, with the `IgnoresDisplayFrequency` tip option as a per-tip override. `[offering-help]` `[talk: TipKit, 2023]`
- **Dismiss when done:** the system invalidates a tip for `.actionPerformed`, `.displayCountExceeded`, `.displayDurationExceeded` or `.tipClosed` (set limits with the `MaxDisplayCount` option), or call `invalidate(reason:)` yourself. Tip status syncs over iCloud. `[talk: TipKit, 2023]`
- **Use the feature's symbol, filled variant,** in the tip, but do not repeat the same image the tip points at. `[offering-help]`
- **Add a button** to jump to the setting or a setup flow. `[offering-help]`
- **Test** with `Tips.showAllTipsForTesting()`, `Tips.hideAllTipsForTesting()`, `Tips.resetDatastore()` and launch arguments before shipping. `[talk: TipKit, 2023]`

**Tooltips (macOS, visionOS)** — also on iPhone/iPad apps running on a Mac. Appear on pointer hover (and gaze in visionOS). SwiftUI `help(_:)`.
- Describe only the control hovered, starting with a verb ("Restore default settings"); do not repeat the control name. `[offering-help]`
- **60 to 75 characters maximum;** localization changes length. Fragment, no articles, sentence case; skip ending punctuation unless your style needs it. `[offering-help]`
- Consider state-sensitive text. If a control needs lots of explanation, simplify the design. `[offering-help]`

## Ratings and reviews

**Rules**
- **Ask only after demonstrated engagement** (a completed level or significant task; launch counts, frequency and features explored are signals). Never on first launch or during onboarding. `[ratings-and-reviews]`
- **Ask at natural breaks,** not mid-task or mid-game. `[ratings-and-reviews]`
- **Do not pester.** Allow at least a week or two between requests and re-ask only after more engagement. `[ratings-and-reviews]`
- **Use the system prompt** on iOS, iPadOS and macOS: it checks for prior feedback, takes a rating plus optional review, dismisses with one tap or click, and the user can opt out of all such prompts. The system limits display to **three times per app in a 365-day period.** `[ratings-and-reviews]`
- People can always rate in the App Store. Weigh resetting the summary rating (current-version ratings, but fewer of them) against discouraging downloads. `[ratings-and-reviews]`

**Build** — StoreKit `RequestReviewAction`. `[ratings-and-reviews]`

## Managing notifications

**Rules**
- **Get permission before sending any notification,** and let people change the choice in the system settings; also provide an in-app settings screen to change it. `[managing-notifications]`
- **Ask in context, after the person sees the value.** Passive content can go quietly to Notification Center; timely content justifies the lock-screen prompt. `[talk: Designing Notifications, 2018]`
- **Represent urgency honestly.** People can switch all notifications off, so inflated urgency costs trust. `[managing-notifications]`
- **Each notification needs a specific purpose;** interrupting people is a privilege. `[talk: Designing Notifications, 2018]`
- **Marketing needs explicit opt-in** via an alert, modal or other interface describing what you will send, with a clear way to opt in or out. **Never** mark marketing Time Sensitive. `[managing-notifications]`
- **Use Time Sensitive only for events happening now or within an hour.** The system explains Time Sensitive on first arrival and lets people turn it off. `[managing-notifications]`
- **Do not notify for routine background completion;** let people check when they return. Do notify for important or time-critical tasks. `[multitasking]`
- **Make rich notifications self-contained,** group by app by default, and add threads only for meaningfully different content (the talk: per conversation in Messages). `[talk: Designing Notifications, 2018]`

| Interruption level | Overrides scheduled delivery | Breaks through Focus | Overrides Ring/Silent switch |
|---|---|---|---|
| Passive | No | No | No |
| Active (default) | No | No | No |
| Time Sensitive | Yes | Yes | No |
| Critical | Yes | Yes | Yes |
`[managing-notifications]`

- Passive: read at leisure (restaurant recommendation). Active: a score update. Time Sensitive: account security issue, package delivery. Critical: urgent health and safety, extremely rare, and **needs an entitlement.** `[managing-notifications]`
- **Communication vs noncommunication.** Messages and calls use communication notifications (adopt SiriKit intents, e.g. `INSendMessageIntent`, `UNNotificationContentProviding`); everything else sets a system interruption level (`UNNotificationInterruptionLevel`). Focus and delivery scheduling (summary delivery) are controlled by the person. A Focus can delay the alert, but the notification is available on arrival. `[managing-notifications]`

**Platforms** — watchOS: iPhone notification settings apply by default; people can manage them from the Watch app or swipe left on a notification (e.g. Mute 1 Hour, Turn off Time Sensitive). `[managing-notifications]`

Surfaces and layout: `system-experiences.md`.

## Multitasking

**Rules**
- **Every app must work with multitasking** (rare exceptions: some games, visionOS apps in a Full Space). People think something is broken if it does not. `[multitasking]`
- **Always be ready to save and restore context,** since you cannot know when switching starts. `[multitasking]`
- **Pause attention-demanding activity on switch-away** (games, media viewing) and resume as if they never left. `[multitasking]`
- **Finish user-started tasks in the background** (downloads, video processing) before suspending. `[multitasking]`
- **Audio interruptions:** pause indefinitely for primary audio (music, podcasts, audiobooks); duck or briefly pause for short ones (GPS prompts) and resume afterward. `[multitasking]` (see [Playing audio](#playing-audio))
- **Notify sparingly** (see [Managing notifications](#managing-notifications)). `[multitasking]`

**Platforms**
- **iPhone** — Picture in Picture for FaceTime or video over another app. `[multitasking]`
- **iPadOS** — several apps visible at once; apps can have multiple windows; full-screen or windowed modes; windows are resizable with system controls for tiling, full screen, minimize and close; PiP overlays above anything. Apps do not control or learn the multitasking configuration, so adapt gracefully to any size (see `layout.md`). `[multitasking]`
- **macOS** — multitasking is the default; window states and shadows are drawn by the system. `[multitasking]`
- **tvOS** — PiP while browsing, where supported. `[multitasking]`
- **visionOS** — multiple apps in the Shared Space, one active window at a time; the look-away window recedes and gets a feathered mask. Do not alter window edge appearance; do not pause video when people look away; expect non-Now-Playing audio to duck. Closing the Now Playing app's window pauses audio; resume from Control Center. `[multitasking]`
- **watchOS** — not supported. `[multitasking]`

## Going full screen

Applies to iPhone, iPad and Mac. Apple TV and Apple Watch are always full screen; visionOS uses window expansion and immersion instead (see `platforms/visionos.md`). `[going-full-screen]`

**Rules**
- **Offer it when it helps concentration or immersion** — games, media, slideshows, in-depth tasks. `[going-full-screen]`
- **Adjust layout subtly, do not programmatically resize the window.** Keep essential content prominent, no jarring changes between modes. `[going-full-screen]`
- **Keep essential controls available or easy to reveal** (media playback controls). `[going-full-screen]`
- **Let people reveal the Dock** in iPadOS and macOS full-screen apps (except games, which can defer the initial bottom swipe or hide the Dock). `[going-full-screen]`
- **Resume where people left off** after they switch away (pause games and slideshows automatically). `[going-full-screen]`
- **Let people choose when to exit.** Do not exit automatically when they switch away or finish. `[going-full-screen]`
- **Hide toolbars and navigation to prioritize content,** and let people bring them back with a familiar action: tap, swipe down, or move the cursor to the top. Keep controls visible when essential. `[going-full-screen]`

**Platforms**
- **iOS/iPadOS** — the Home indicator auto-hides and reappears on bottom interaction; keep this. If accidental exits occur, defer system gestures so two swipes are needed (`preferredScreenEdgesDeferringSystemGestures`). `[going-full-screen]`
- **macOS** — use the system full-screen (handles the camera housing notch; `toggleFullScreen(_:)`); let people enter via the Enter Full Screen button, View menu or **Control-Command-F**; no custom window-mode menu; in games, do not change the display mode, and a custom toggle is fine. `[going-full-screen]`
- **tvOS/visionOS/watchOS** — not supported. `[going-full-screen]`

## Collaboration and sharing

**Rules**
- **Put the Share button where it is easy to find,** such as the toolbar. SwiftUI: `ShareLink` opens the system share sheet (also on watchOS). The iOS 16 share sheet and iPadOS 16 / macOS 13 sharing popover let people choose a sharing method and set permissions. `[collaboration-and-sharing]`
- **Customize the share UI to your supported sharing types.** "Send copy" works automatically with CloudKit (pass the file and collaboration object) and iCloud Drive; for custom collaboration include a file or plain-text representation in the collaboration object. Custom back ends need universal links. `[collaboration-and-sharing]`
- **Summarize permissions in a short phrase** ("Only invited people can edit", "Everyone can make changes"); the system uses it as a button revealing the options. `[collaboration-and-sharing]`
- **Keep sharing options few and grouped** (who can access; edit vs read; can they add people). `[collaboration-and-sharing]`
- **Show the Collaboration button as soon as collaboration starts,** next to Share. Its popover has three sections: collaborators with Messages/FaceTime buttons, your custom items (only essentials, e.g. Notes' recent-activity summary), and a manage button ("Manage Shared File" by default; retitle if it helps). CloudKit sharing supplies the management view; otherwise build one. `[collaboration-and-sharing]`
- **Consider posting collaboration events to Messages** (content change, membership change, mention) with a universal link back (`SWHighlightEvent`). `[collaboration-and-sharing]`
- **SharePlay** covers real-time shared activities; see HIG `shareplay`. `[collaboration-and-sharing]`

**Platforms** — visionOS: window sharing streams the Shared Space window; moving to a Full Space pauses the stream for others. tvOS: not available. `[collaboration-and-sharing]`

## Playing audio

**Behaviors people expect**
- **Silence switch:** in silent mode only user-initiated audio plays (media, alarms, audio/video messages); non-essential sounds stop. `[playing-audio]`
- **Volume:** system volume governs everything including in-app effects (ringer volume is separate on iPhone). `[playing-audio]`
- **Headphones:** audio reroutes automatically on connect; playback **pauses immediately** on disconnect. `[playing-audio]`

**Rules**
- **Adjust relative levels only;** never change overall volume. `[playing-audio]`
- **Allow rerouting** (AirPlay, Bluetooth, stereo, car). Use the system volume view (`MPVolumeView`: slider + route control). `[playing-audio]`
- **Pick the right audio category** (`AVAudioSession.Category`) and do not stop other apps' music unless you must: `[playing-audio]`

| Category | Use | Silence switch | Mixes | Background |
|---|---|---|---|---|
| Solo ambient | Non-essential, silences others (game soundtrack) | Respects | No | No |
| Ambient | Non-essential, does not silence others | Respects | Yes | No |
| Playback | Essential (audiobook, language app) | Ignores | May | Yes |
| Record | Recording (voice notes) | Ignores | No | Can record |
| Play and record | Messaging, video calls | Ignores | May | Yes |
`[playing-audio]`

- **Respond to remote controls only when sensible** (actively playing, clear audio context, or connected Bluetooth/AirPlay); do not halt another app's audio otherwise. **Never repurpose** audio controls; ignore the ones you do not support. `[playing-audio]`
- **Custom player controls only for commands the system lacks** (custom skip increments, related content). `[playing-audio]`
- **Tell other apps when temporary audio ends** (`notifyOthersOnDeactivation`). `[playing-audio]`
- **Interruptions:** inspect the type; a media app resumes only for *resumable* ones (a phone call) via `shouldResume`; a game can resume without checking. A VoIP app must not unmute the microphone silently after a Smart Folio reopen. `[playing-audio]`

**Platforms**
- **macOS** — notification sounds mix with other audio. `[playing-audio]`
- **tvOS** — the system plays audio only on user initiation; no alert sounds. `[playing-audio]`
- **visionOS** — prefer playing sound (silence feels broken); design sounds for custom UI; use Spatial Audio with ambient audio plus audio sources; define where sounds originate; vary repetitive sounds (randomize pitch and volume of one file); choose fixed vs tracked sound; Now Playing audio pauses when its window closes, other apps duck. Never convey important information with sound only. `[playing-audio]`
- **watchOS** — system manages playback; short clips in foreground, longer audio can continue in background; encode as **64 kbps HE-AAC**; consider a Now Playing view. `[playing-audio]`
- **iOS/iPadOS** — use Audio Services for short sounds and vibrations. `[playing-audio]`

## Playing video

**Rules**
- **Use the system video player.** If custom, mimic its behavior; small differences frustrate. `[playing-video]`
- **Display video at its original aspect ratio, without embedded letterbox or pillarbox padding,** or it will shrink in full screen and PiP. Default modes: aspect-fill (`resizeAspectFill`) for wide video 2:1 through 2.40:1; aspect-fit (`resizeAspect`) for standard video up to 2:1 and ultrawide above 2.40:1. `[playing-video]`
- **Add metadata** (image, title, description) via `externalMetadata` without covering playback. `[playing-video]`
- **Support expected input** — Space plays/pauses on a connected keyboard on Vision Pro, Mac, iPhone, iPad and Apple TV; Siri Remote gestures on Apple TV. `[playing-video]`
- **Avoid mixed audio** when switching between full-screen, PiP and other audio sources (handle secondary audio, `silenceSecondaryAudioHintNotification`). `[playing-video]`
- **tvOS** — use a transport control for playback actions (e.g. favorite) and custom content tabs for supplementary information, each within a step or two. `[playing-video]`

**TV app integration**
- Show your own black screen immediately (the TV app fades to black, no launch screen) and start content right away: no splash, detail screens or intro animations. Resume automatically, without asking. Use the previous end time on long clips. Switch to the profile the TV app specifies, or ask once if none is given. `[playing-video]`
- Loading: avoid loading screens; beyond **two seconds** show a black screen with a centered spinner, only until playback can start. `[playing-video]`
- Exiting: show a relevant detail view with a resume option (or a content menu or main menu), and be ready for an immediate exit. `[playing-video]`

**Platforms**
- **tvOS** — keep logos/overlays small and brief (retention risk; prefer translucent SDR). For interactive overlays, delay at least **0.5 seconds** before pausing media, and give a clear dismiss/resume. `[playing-video]`
- **visionOS** — let people start playback, use a small resizable window, keep surroundings visible; do not auto-start fully immersive video; keep content from occluding controls in the bottom ornament; do not expand an inline player to fill a window (`AVPlayerViewController`); scrubbing thumbnails are **160 px wide**; use a RealityKit video player for splash or transitional video. `[playing-video]`
- **watchOS** — clips of no more than **30 seconds**; H.264 High Profile, **160 kbps** up to 30 fps, **208x260 px** (full screen portrait) or **320x180 px** (16:9 landscape), audio 64 kbps HE-AAC; do not scale; poster image should reflect content, not look like a control; `VideoPlayer`. `[playing-video]`

## Printing

**Rules**
- **Make it discoverable in the standard place.** macOS: Print in the File menu (optionally an addable toolbar button). iOS/iPadOS: a toolbar button opening an action sheet. `[printing]`
- **Offer it only when possible.** Dim the macOS Print item, or remove the iOS Action sheet entry, if nothing is printable or no printer exists; hide or dim custom buttons. `[printing]`
- **Use the system view for options** such as page range, copies and two-sided. `[printing]`
- **macOS** — add a custom print-panel category named after the app for app-specific options (Keynote: presenter notes, backgrounds, skipped slides); a page setup dialog only for rarely changed document settings (skip what the system already offers); make interdependent options clear; hide advanced options behind a disclosure labeled **Advanced Options**; consider live previews; consider storing modified settings with the document (at minimum until it closes). `[printing]`
- **tvOS/watchOS** — not supported. `[printing]`

## Live-viewing apps

**Rules**
- **Put live content first and one tap away.** A first tab with live content means one tap at most to play. `[live-viewing-apps]`
- **One tap or none to start.** A "Watch Now" button that disappears and goes full screen on tap. `[live-viewing-apps]`
- **Make live look live** at a glance: a row titled "Live", badges, symbols or sashes. Consider a progress indicator of the current broadcast. `[live-viewing-apps]`
- **Keep playback the primary action; list secondary actions in a consistent order** (e.g. Watch, Start Over, Record, Favorite); show other air times for scheduling. `[live-viewing-apps]`
- **Content footer for browsing while watching:** subtle darkening for legibility, a clear marker (badge or tinted progress) for the current item, the same categories as the EPG, and symmetric invoke/dismiss gestures (swipe up opens, swipe down closes). `[live-viewing-apps]`
- **Give instant visual feedback on channel change.** It confirms arrival and buys loading time. `[live-viewing-apps]`
- **Audio follows context:** keep it while browsing within the live area; stop when the user leaves the live tab. `[live-viewing-apps]`
- **Start playback automatically soon after launch on tvOS** if appropriate. `[launching]`

**EPG** — show the current program, channel and time prominently with an easy return to playback; make paging/jumping effortless; offer My Channels or Favorites; group by familiar categories (Movies, TV Shows, Kids, Sports, Popular); allow browsing while content continues in PiP or background. `[live-viewing-apps]`

**Cloud DVR** — start/stop recording from the info panel; record future programs from a details view with "this program only" vs "all future episodes"; fine-grained rules (new episodes only, specific teams); allow play, delete and settings changes inside the DVR area; offer storage management (delete watched or old items, auto-overwrite oldest or watched). `[live-viewing-apps]`

## Workouts

Supported on iOS, iPadOS and watchOS; not macOS, tvOS or visionOS. `[workouts]`

**Rules**
- **watchOS: use workout sessions** and show the data people care about between wrist raises (elapsed or remaining time, calories, distance) with controls such as lap or interval markers. `[workouts]`
- **Cut anything irrelevant during a session** (no workout list, no other app areas). `[workouts]`
- **Make an active workout recognizable** with a distinct, live-updating metrics page and a unique layout. `[workouts]`
- **Make pause, resume and stop easy to find and tap,** with clear feedback when a session starts or stops. `[workouts]`
- **Explain missing sensor data** (e.g. water blocking heart rate in Swimming/Other) using wording close to the Workout app. `[workouts]`
- **End with a summary** screen (consider Activity rings). **Discard extremely brief sessions** automatically or ask whether to record. `[workouts]`
- **Design for motion:** large type, high contrast, key info easy to read. `[workouts]`
- **Use Activity rings only for their documented purpose** (colors and meanings match the Activity app). `[workouts]`

## Charting data

Component specifics (chart marks, axes, accessibility): `components-input-content-status.md`.

**Use when** you want to highlight important information, trends, a changing status, or comparisons. **Avoid when** you just need to provide data: use a scrollable, searchable, sortable list or table. `[charting-data]`

**Rules**
- **Keep it simple;** let people reveal more detail gradually (levels of detail, subsets); consider progressively richer versions to teach an interactive chart. `[charting-data]`
- **Make every chart accessible:** accessibility labels for values and components plus accessibility elements for interaction. A visual summary does not replace labels. `[charting-data]`
- **Prefer common chart types** (bar, line). A novel chart needs teaching (Activity animates its rings one by one). `[charting-data]`
- **Look at the data at several levels** (totals/averages, subsets, individual points) to find details worth showing. `[charting-data]`
- **Add descriptive text** (titles, subtitles, annotations, a headline like Weather's "Chance of light rain in the next hour"). Title with the takeaway. `[charting-data]` `[talk: Design an effective chart, 2022]`
- **Size to function:** big enough for details and interaction; small for glanceable snapshots. `[charting-data]`
- **Be consistent across charts,** deviating only to show real differences; **keep continuity** between small and expanded versions of the same data (Health Trends). `[charting-data]`
- **Talk guidance** — bar charts start at zero; roughly four horizontal grid lines at intuitive values; make touch targets as tall as the chart; order labels as in "June 1, 36 pancakes"; never use color as the only signal; check colorblind filters, Dark Mode and Increase Contrast. `[talk: Design an effective chart, 2022]`

