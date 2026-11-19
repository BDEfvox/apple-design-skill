# Charts, system experiences and intelligent features — notes from Apple design talks

## Designing Notifications (WWDC 2018)
URL: https://developer.apple.com/videos/play/wwdc2018/806/
- **Core ideas**
  - A notification is an interruption, so each one needs a specific purpose or task. Interrupting people is a privilege.
  - Choose the permission route by content: passive content can go quietly to Notification Center; timely or urgent content justifies the lock-screen prompt, shown once the person understands the value.
  - People must stay in control. Give them a Manage path, a graduated delivery choice, and granular settings inside the app.
  - Group by app by default. Add threads only for meaningfully different content, such as conversations.
  - Rich notifications should be self-contained, with enough context and actions to finish a task without launching the app.
  - Notifications mirror to Apple Watch, so design both places, and add quick interaction where input is lightweight.
- **Concrete guidance**
  - Quiet delivery (iOS 12): content goes straight to Notification Center with no sound, haptic, banner or lock-screen presence.
  - A turn-off action shows a confirmation step, and the app should link to its custom notification settings from there.
  - Grouping uses the thread identifier API. Messages makes one thread per conversation; news makes one per source.
  - Podcasts groups all new episodes into one thread rather than one thread per show.
  - Interactive notifications (WatchOS 5, WatchKit apps): rate-and-pay, parking-time steppers, medication "take all". Use the Digital Crown to adjust values.
  - Watch notifications can add a sash color (as spoken), a background color, icons and inline video.
- **Examples Apple used**
  - Messages: per-conversation groups, with a double-tap tapback UI on bubbles.
  - Photos: shared-stream alert with a large preview and in-line like and comment.
  - Calendar: invitation preview with availability and an accept action.
  - Podcasts: one consolidated rich notification with per-episode play buttons.
  - Settings: redesigned delivery visualization and turn-off confirmation.
  - Wallet: concert ticket on Apple Watch with a full-screen QR code.
  - Third-party examples: Dark Sky, Headspace, CNN, ESPN, The New York Times.
- **One short quote** — "Interrupting people, it's a real privilege. And we need to respect that."
- **Still current?** Superseded: the iOS 12 quick-tuning card, the 3D Touch (as spoken) previews, the lock-screen platter look and the WatchOS 5 interactive layouts. Still holds: purposeful content, graded permission, grouping by app with threads only when needed, self-contained rich content, and user control.

## Designing Great ML Experiences (WWDC 2019)
URL: https://developer.apple.com/videos/play/wwdc2019/803/
- **Core ideas**
  - An ML feature needs two designs: how the model works (data, metrics) and how it looks and behaves (outputs, inputs).
  - Data is a design decision. Collect for the customers and experience you want, test for bias, and be wary of off-the-shelf benchmark datasets.
  - Metrics encode values and act as proxies. Check the actual experience with user studies and demos, and design failure cases as carefully as success.
  - When intent is ambiguous, show several meaningfully different options. Explain results with objective facts, not guesses about taste.
  - Translate confidence into something people can act on. Use ranges for times and actions for decisions.
  - Acknowledge limitations, coach people past them, and suggest alternatives when a feature cannot do something.
  - Prefer implicit feedback and corrections in familiar controls. Where explicit feedback is needed, favour negative feedback.
- **Concrete guidance**
  - Explicit feedback: show Dislike, not Love and Dislike. Use wording such as "suggest less" or "hide the suggestion".
  - Act immediately and persistently on explicit feedback, hiding matching suggestions at once.
  - Photos asks people to confirm more photos before auto-labeling a person with low confidence.
  - Face ID: calibration is a scan done twice. Give a way to edit or remove the data in Settings.
  - Hopper shows a buy-or-wait action rather than a percentage. Lyft gives a pickup and arrival range.
  - Attributions cite data sources and relate to objective facts, not profiling language.
- **Examples Apple used**
  - Photos: search by "dog", suggested categories, and crop or rotation suggestions applied on Done.
  - Face ID: one-in-a-million chance of a random unlock at launch, stated openly.
  - Maps: three distinctly different routes, with toll and highway attributions.
  - App Store: attributions and editorial content against pure engagement metrics.
  - Siri: watch face selection, Search suggestions, and "set a reminder" in place of a Mac timer.
  - Keyboard: touch-area tuning, and "Angie" learned from a retype.
  - Safari: Siri suggestions with a way to suggest less.
  - Memoji: inline coaching when the face is out of view.
- **One short quote** — "You shouldn't optimize for the customers you have. You should optimize for the customers you want."
- **Still current?** The output and input patterns (multiple options, attributions, confidence, limitations, calibration, feedback, corrections) still hold as principles. Superseded: the 19-source Siri watch face, the heart icons, and launch-era numbers.

## Design great widgets (WWDC 2020)
URL: https://developer.apple.com/videos/play/wwdc2020/10103/
- **Core ideas**
  - The widget system is about content. Look for information that is personal, informational and contextual.
  - Glanceable widgets surface the single most useful piece and anticipate need through time, place and the next event.
  - Let people configure widgets by adding several and editing each, rather than building one widget that holds everything.
  - Design each size on its own. Do not scale a small widget up.
  - Placeholders keep the layout still while data loads.
  - Keep branding quiet. Do not repeat the app name or icon.
- **Concrete guidance**
  - Three sizes: small, medium and large. A small widget has a single tap target and carries at most four pieces of information.
  - Default layout margins are sixteen points across all sizes. Graphical shapes and inset platters use eleven-point margins.
  - Shape corners near the edge should be concentric with the widget corner radius. Use a SwiftUI container (as spoken) rather than hard-coded radii.
  - Tap styles: fill (every small widget), cell (contained items), content (uncontained items).
  - Type: SF Pro, or SF Mono and SF Pro Rounded.
  - Logos only for aggregators, always top right. No wordmarks, no app icon, no app name.
  - Avoid "last updated" or "last checked" on chronological information.
- **Examples Apple used**
  - Calendar: next event, holidays, birthdays with a present glyph.
  - Photos: best photos, featured photos, and memories from past years.
  - Weather: editable location and up-to-the-minute precipitation.
  - Maps: parked-car location and ETA.
  - News: a single rich story in small, a list in medium.
  - Screen Time: a larger chart and category detail in large.
  - Notes, Podcasts and Tips: personality taken from the app icon.
- **One short quote** — "The new widget system is all about content."
- **Still current?** Superseded: the iOS 14 backgrounds, tints and gradient looks. Still holds: sizes designed independently, tap-target logic, placeholders, no app name or icon, and concentric corners. Re-check margin numbers against the current HIG.

## Design app experiences with charts (WWDC 2022)
URL: https://developer.apple.com/videos/play/wwdc2022/110342/
- **Core ideas**
  - Use a chart only where it supports the app's core goals. Only the most important information should become a chart.
  - Pair every chart with a description that reads well on its own, and add an interpretive takeaway where it helps.
  - Reveal complexity gradually: a static preview, then an interactive chart, then an expanded view.
  - Carry continuity between versions by keeping the chart's shape, numbers and state.
  - Build a chart system from familiar forms. Make a novel form central to the app and introduce it clearly.
  - Make differences meaningful. A changed style signals a changed subject, range or metric.
- **Concrete guidance**
  - Static charts have no grid lines, labels or interactivity. Interactive charts are the view's width but not full height, with axis lines and labels.
  - Descriptions: "Sales in the past 30 days totaled 1,234 pancakes." Interpreted form: "up 12%".
  - Tappable summary rows under a chart update it (daily average, weekday versus weekend, best day).
  - Horizontal bars separate a single-value comparison from a time series. Charts are built with Swift Charts (as spoken).
- **Examples Apple used**
  - Health: trend platters and interactive charts.
  - Fitness: activity rings, split into Move, Exercise and Stand during onboarding.
  - Weather: charts for planning the day.
  - Stocks: repeating thumbnail charts that preview a larger chart.
  - Watch complications: static small charts.
  - Third-party examples: Strava, Duolingo.
- **One short quote** — "Differences matter, and the variations between charts are a signal that something has changed."
- **Still current?** Chart-system principles (progressive reveal, continuity, familiar forms, descriptions) hold. The specific Health and Stocks layouts date, and Swift Charts is the current framework (as the talk states).

## Design an effective chart (WWDC 2022)
URL: https://developer.apple.com/videos/play/wwdc2022/110340/
- **Core ideas**
  - Start from the chart's goal and pick the two or three insights it must show (here: pattern, range and values).
  - Choose marks for the data: bars for totals with zeros, lines for rates, and test points with realistic data.
  - Every visual value needs a non-visual equivalent, so design VoiceOver navigation and audio graphs.
  - Let the description carry the takeaway. Put context first in labels.
  - Never make color the only signal. Add symbols and a legend, and balance the visual weight of colors.
- **Concrete guidance**
  - Bar charts keep the lower bound at 0, so bar height stays meaningful. The upper bound adapts to the data.
  - Battery uses a fixed 0–100% axis; the Health step chart uses a dynamic one.
  - Use around four horizontal grid lines, at intuitive values such as multiples of 20. Seven-day steps give five lines across 30 days.
  - Make touch targets as tall as the chart, including the white space above bars.
  - Label order: "June 1, 36 pancakes". Spell out words. Omit axis names that audio graphs already describe.
  - Title with a takeaway: "Total Sales: 1,234 Pancakes".
  - Check colors with color-blindness filters, and support Dark Mode, Light Mode and Increase Contrast.
- **Examples Apple used**
  - Settings: battery chart with a fixed range.
  - Health: step count (dynamic range), trend platter (no grid), heart rate minimum and maximum (color removed to draw attention).
  - Weather: precipitation takeaway ("Light Rain Forecasted").
  - Fitness: activity rings and trend charts.
  - Maps: elevation chart with a sectioned VoiceOver label.
  - Stocks: green for gains and red for losses in the US, reversed in China.
- **One short quote** — "Charts are powerful tools for making your apps more engaging and informative."
- **Still current?** Swift Charts, VoiceOver, color-contrast and non-color encoding guidance all hold. Specific visuals (system blue and green, screen examples) date. Check the Differentiate Without Color setting still exists.

## Design dynamic Live Activities (WWDC 2023)
URL: https://developer.apple.com/videos/play/wwdc2023/10194/
- **Core ideas**
  - Live Activities track ongoing information for a few minutes to a couple of hours. Do not copy notification layouts.
  - Design per surface: lock screen, StandBy and Dynamic Island each have their own constraints.
  - Connect to the app's identity through color and icon, and keep the association across light and dark mode.
  - Stay compact, and change height as the information changes.
  - Alert only when an update needs attention, and remove the activity shortly after it ends.
  - On the Dynamic Island, fit content to the shape: concentric, harmonious, no forehead.
- **Concrete guidance**
  - Lock screen: 14-point margins on each edge, shared with notifications.
  - Buttons only for controls essential to the activity.
  - The system generates the dismiss button from the background and foreground colors; check it.
  - Transitions: numeric content transition for counting numbers; content replace transition for graphics and text.
  - StandBy scales the layout up 200%. Background color is extended to fill the screen; avoid edge-drawn graphics.
  - Dynamic Island has compact, expanded and minimal views. Expanded height should not sit on the edge between sizes.
  - Apps should not draw UI that points to the Dynamic Island.
- **Examples Apple used**
  - Timer: name, remaining time, pause and cancel.
  - TV: background and foreground colors matching the app icon.
  - Nearby Friends: animated map pins.
  - Ride-sharing: compact until the ride is accepted, then expands.
  - Sports: play-by-play collapses at halftime.
  - Dynamic Island: the cycling example, where the app "swoops up" into the island.
- **One short quote** — "Graphically rich layouts are one of the key advantages of Live Activities, so it's important to take the time and get this step right."
- **Still current?** Live Activities, StandBy and the Dynamic Island still exist. The compact, expanded and minimal structure and the concentric principle hold. Verify the 14-point margin and 200% scale, and the visual styling.

## Make features discoverable with TipKit (WWDC 2023)
URL: https://developer.apple.com/videos/play/wwdc2023/10229/
- **Core ideas**
  - Tips teach features people need to discover. They must be educational: not promotional, not error messages, not cosmetic changes that need no action.
  - A tip's title is a direct action; its message gives the benefit or instruction.
  - Target the audience with rules rather than showing the tip to everyone.
  - Control cadence so tips do not compete, and dismiss them once the action is done or they are no longer useful.
  - Test with the built-in controls before shipping.
- **Concrete guidance**
  - Tips use a title and message, configured through the TipsCenter (default shared instance).
  - Two views: popover (points at an element) and in-line (adjusts the UI). tvOS uses popover only.
  - Rules: parameter-based (persistent value) and event-based (donated events). Example: three visits in the past five days.
  - Display frequency: .daily, .hourly, a custom TimeInterval, or .immediate. Override per tip with .ignoresDisplayFrequency.
  - Dismissal: invalidate with .userPerformedAction, .maxDisplayCount, or your own .invalidate().
  - Tip status syncs over iCloud.
  - Testing: .showAllTips, .showTips, .hideTips, .hideAllTips, .resetDatastore, plus matching launch arguments.
- **Examples Apple used**
  - Backyard Birds (the talk's sample app): a star-icon tip pointing to the favorite button.
  - The talk contrasts good tips with promotional, error and too-complex examples.
- **One short quote** — "Useful tips have direct action phrases as titles that say what the feature is."
- **Still current?** TipKit and its rule model hold. The indigo text and star icon are example choices, not rules.

## Design interactive snippets (WWDC 2025)
URL: https://developer.apple.com/videos/play/wwdc2025/281/
- **Core ideas**
  - Snippets are glanceable, in-the-moment views from App Intents. They overlay at the top and keep people in context until they confirm, cancel or swipe away.
  - A snippet must make sense on its own, even when Siri's dialog is not seen or heard.
  - Interaction should be light: a few relevant buttons that support the main task.
  - Choose the type by intent: a result shows an outcome, a confirmation asks for action.
  - Vibrant backgrounds are fine if contrast holds at a distance.
  - Link to the app for more, rather than crowding the snippet.
- **Concrete guidance**
  - Text is larger than system defaults, with generous spacing.
  - Avoid content taller than 340 points, which would require scrolling.
  - Use the ContainerRelativeShape API for responsive margins.
  - Result snippets have only a "Done" button.
  - Confirmation buttons take an action verb, such as "Order". Choose from pre-written verbs or write your own.
  - Updated data animates with a scale and blur transition.
  - Snippets appear in Spotlight, Siri and Shortcuts.
- **Examples Apple used**
  - The talk's examples are illustrative intents, not named Apple apps: a water-tracking intent with an add button, an equalizer with presets, a coffee-ordering confirmation, and an order-status result.
- **One short quote** — "The snippet should clearly communicate the purpose of the intent without relying on dialog."
- **Still current?** Yes: this is WWDC 2025, so it is the newer design era, and it does not mention Liquid Glass by name. Re-verify the 340-point limit and the type-size guidance against current documentation.

## Synthesis for a designer agent
- Attention is the scarce resource across all these surfaces: notifications, widgets, Live Activities, snippets and tips each have to earn their place.
- Lead with content, then chrome. Each talk starts from the information people return for, not from the visual container.
- Progressive disclosure is a recurring pattern: a small preview links to depth, and expansion keeps shape, values and state.
- Shapes must fit the system. Concentric corners and margins recur in widgets, Live Activities and the Dynamic Island.
- Accessibility and non-visual access are part of the design, not a later pass: chart values, VoiceOver order and non-color encodings.
- Tension: rich and actionable against glanceable. Buttons and detail compete with 340-point limits, 14- and 16-point margins and four-item caps.
- Tension: personalization against privacy. Siri surfaces and lock-screen content can expose sensitive information, so give people control.
- Tension: consistent system forms against app personality. Charts favour familiar forms; widgets and Live Activities favour brand color.
- Instruction: ask for notification permission in context, after the person sees value, and offer quiet delivery for passive content.
- Instruction: group notifications by app by default. Add threads only for meaningfully different content.
- Instruction: give each surface one job, and cap buttons to essential actions.
- Instruction: for charts, fix bar baselines at zero, use a dynamic upper bound, keep grid lines to about four, and write a takeaway title.
- Instruction: for ML outputs, show multiple options when intent is ambiguous, express confidence as a range or action, and cite sources.
- Instruction: favour negative feedback, use descriptive verbs such as "suggest less", act immediately, and prefer corrections in standard controls.
- Instruction: in widgets, Live Activities and the Dynamic Island, design a layout per surface. Do not brand with the app name or icon.
- Instruction: write tips as action titles, gate them with rules and frequency, and test them with the built-in APIs.
- Instruction: for snippets, choose result or confirmation by intent, and make them readable without dialog.

## Facts that need care
- Snippets: avoid content past 340 points in height; result snippets have only "Done".
- Widgets: 16-point default margins; 11-point margins for graphical shapes; small widgets carry at most four pieces of information.
- Live Activities: 14-point lock-screen margins; StandBy scales the layout up 200%.
- Charts: bar baselines fixed at 0; "around four" horizontal grid lines; 30 days in 7-day steps gives five lines.
- Notifications: quiet delivery is an iOS 12 feature; grouping uses the thread identifier API.
- TipKit: .daily, .hourly, .immediate, .ignoresDisplayFrequency, .userPerformedAction, .maxDisplayCount and .resetDatastore are spelled as in the talk; the example rule is "three times in the past five days".
- ML: the 75%, 85%, 30%, 65% and 72% figures are illustrations, not benchmarks. The one-in-a-million Face ID figure is a launch-era number.
- "SwiftUI container" (widgets), "ContainerRelativeShape API" (snippets) and "numeric content transition" (Live Activities) are the names as spoken, so check them against the current docs.
- Spoken terms to verify: "sash color" (notifications), "3D touch" (notifications).
