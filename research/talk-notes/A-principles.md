# Design principles and process — notes from Apple design talks

## Iterative UI Design (WWDC, 2016)
URL: https://developer.apple.com/videos/play/wwdc2016/805/
- **Core ideas**
  - Design is hard mainly because of the questions you must answer: what are we making, who is it for, does it work.
  - Define the app first: list every feature, then keep only those that serve the audience's goals and the app's goals.
  - Business goals (profit, ROI) are not design goals; app goals describe the experience you want people to have.
  - Start with what you already know (the core screen), then build the workflow around it.
  - One design proves nothing. Generate many alternatives by changing layout, density, spacing, type, imagery, and navigation, then judge them against goals and an explicit list of criteria.
  - Judge with your ego set aside, as a third-party critic would. Keep eliminating options until the team agrees on one.
- **Concrete guidance**
  - Mock up screens at device size: the speaker set a 375 by 667 point artboard "because this is the resolution of an iPhone 6" (as spoken).
  - Draw dividers at 1 point (as spoken: "1 point").
  - Use the accessibility zoom to check pixel alignment.
  - Match text to the reference screenshot: system font "San Francisco" (as spoken), "semi-bold" for titles.
  - Use real content and real photos so the mock feels believable.
  - Screenshot a region with "command, control, shift 4" (as spoken) to paste UI elements.
  - Build a workflow with the fewest steps: the speaker's final flow kept ordering on the menu screen, with a bottom tray for the cart and confirmation.
- **Examples Apple used**
  - Messages app: used as a reference for text and spacing.
  - Caffé Macs ordering app (fictional, built for the talk): menu, detail, cart, and tray screens.
- **One short quote**: "Designing for yourself distracts you from what matters most to everyone else."
- **Still current?** The method (define, start, iterate, critique) holds. The flat 1-point rows, the shopping-cart pattern and the 375 by 667 artboard are old iPhone-era specifics; check current sizes in the HIG.

## Essential Design Principles (WWDC, 2017)
URL: https://developer.apple.com/videos/play/wwdc2017/802/
- **Core ideas**
  - Design serves human needs: safety and predictability, understanding, achieving goals, and beauty.
  - Principles say why to do something, not how; they apply across all design fields.
  - Each screen is a wayfinding system: it should answer where am I, where can I go, what is there, and how do I get out.
  - Feedback (status, completion, warning, error) is a conversation with the user; every action needs some confirmation.
  - Visibility matters, but density has a cost; weigh it against decision speed.
  - Consistency means similar things look and behave the same, and follow platform conventions.
  - Mental models and affordances: a control should suggest what it does. Mapping and proximity make the link between control and object obvious.
  - Progressive disclosure hides the less-used 80% of functions; too much of it buries useful options.
  - Symmetry gives balance and order.
- **Concrete guidance**
  - Show status in lists (unread indicators) and surface it at the top level, not only inside each item.
  - Inline form validation shows accepted values as the user types.
  - Use the share glyph the platform uses ("sharrow" as spoken), not a website icon.
  - Arrange controls near the object they affect; group related controls.
  - Map controls to what they change: horizontal slider for horizontal property, dial for rotation.
  - Give progressive disclosure to complex options; the 80/20 rule is cited as a rule of thumb, not a fixed threshold.
  - Test with someone new to the app and listen to what they say.
- **Examples Apple used**
  - Mail: unread badges.
  - Clock: navigation visible, not in a hamburger menu.
  - Camera: red dot, incrementing timecode and record-button state for recording.
  - Weather: balanced layout and a sliding content area as an affordance cue.
  - Apple Pay: animation and sound on success.
  - Keynote and Sketch: proximity and grouping of controls.
  - Calendar: status showing whether someone can make a meeting.
- **One short quote**: "Designing an interface is fundamentally about serving other human beings."
- **Still current?** The principles all hold. Specific visuals are dated: the old hamburger look, flat toolbars and older tab bar and navigation bar looks have changed. Verify all icon and bar appearance against the current HIG.

## Love at First Launch (WWDC, 2017)
URL: https://developer.apple.com/videos/play/wwdc2017/816/
- **Core ideas**
  - The first launch is a first impression; if it asks for too much, people delete the app.
  - Lead with content, not registration or sign-in.
  - Avoid upfront instruction; if teaching is needed, make it interactive so people learn by doing.
  - Ask for permissions only when the feature needs them, and only after the user sees the value.
  - Once permission is granted, show the benefit straight away.
- **Concrete guidance**
  - none (no numbers or API names in this talk). Named practices: content-first first run, interactive teaching, in-context permission requests, value before ask.
- **Examples Apple used**
  - Apple Union Square store: open front that invites people in (used as a model of frictionless entry).
  - Phone app: no tutorial needed because it is obvious.
- **One short quote**: "Ideally no upfront instruction is needed at all."
- **Still current?** All principles hold. The talk does not describe any visual specifics, so nothing is superseded by Liquid Glass. The Streaks and Strava screens it shows are third-party and dated.

## The Qualities of Great Design (WWDC, 2018)
URL: https://developer.apple.com/videos/play/wwdc2018/801/
- **Core ideas**
  - Quality is considered and crafted: it results from time, effort and care, and it shows.
  - Quality is felt by the user; intentions come through. Quality has to be earned, not claimed through labels.
  - Four aspirations: simple, stunning, timeless, and a positive impact on people's lives.
  - Learning rules through active discovery is more memorable than being told them.
  - Test designs in context with real people; prototyping beats assumptions.
  - Be open to feedback and know that you have blind spots; designing for many people means knowing you don't know.
  - Set expectations and communication norms at the start of a team project.
- **Concrete guidance**
  - none (no numbers or API names). Named techniques: draw exaggerated caricatures of a shape to explain it; sketch a screen and test it with museum visitors (drawn in Microsoft Paint, as spoken); ask "will this work for someone in a wheelchair?" and similar questions; state how you work at the start of a project.
- **Examples Apple used**
  - App Store description and screenshots, cited as part of the overall quality impression.
  - iPhone ringtone, cited as an example of designing to stay good for years.
- **One short quote**: "Quality is nothing else than what we agree upon is good."
- **Still current?** The four aspirations and techniques are not tied to any visual style and still hold. Nothing visual is specified in this talk.

## Intentional Design (WWDC, 2018)
URL: https://developer.apple.com/videos/play/wwdc2018/802/
- **Core ideas**
  - Intent is a focus on the person you want to serve, not a visual style.
  - Five elements: radical simplification, deep understanding, extreme focus, personal character, and direct communication.
  - Dig past superficial needs to find the real problem to solve.
  - Familiar patterns speed up work but stop you noticing new problems; question why something has to be the way it is.
  - Use metaphors well and extend them with purpose; a metaphor that adds no value is decoration.
  - Name tab bar items as directly as possible; vague labels like "Home" hide what the app does.
- **Concrete guidance**
  - none (no numbers or API names). Named practices: remove UI elements to reduce friction; use an extreme use case to find a simpler design; name tabs directly; tab bar icons and labels should be "as direct as possible".
  - Numbers that appear are historical or illustrative only: a 1989 patent date and a market share stated as "0.1% of 1%" (as spoken).
- **Examples Apple used**
  - WWDC app tab bar: used to show why "Home" is a weak tab label.
  - Finder and desktop-browser Home: contrasted as metaphors.
  - Digital Crown (as spoken "digital crown") in Rosarium-style haptic clicks: an example of carrying a real-world feel into software.
- **One short quote**: "Intentionally designed apps feel personal. They create a personal connection."
- **Still current?** The principles hold. Visual specifics in the examples (the tab bar's look, the Home icon, the card and metaphor screens) predate Liquid Glass and may have changed, so check the current tab bar and navigation appearance.

## Discoverable design (WWDC, 2021)
URL: https://developer.apple.com/videos/play/wwdc2021/10126/
- **Core ideas**
  - A screen should show what it can do before anyone touches it.
  - Onboarding tutorials are skipped; make the interface stand on its own and teach by doing.
  - Five fundamentals: prioritise features, use familiar words and symbols, hint at gestures, organise by behaviour, and convey a sense of control.
  - Put the most important features where they are visible and reachable.
  - Hidden menus lower discoverability. Testing showed a hamburger menu left people unsure what was inside.
  - Explicit feedback controls must state their consequence; "Suggest" is clearer than "like" for recommendation systems.
  - Disclose why content was recommended, and let people correct it.
- **Concrete guidance**
  - Tab bar for the most important sections; too many tabs shrink tap targets (no number given).
  - Pair thumbs up and thumbs down for recommendation feedback (iOS guideline, as spoken).
  - Use standard gestures: Tap, Swipe, Long Press, Pan, Pinch, Rotate. Make any custom gesture a shortcut, with a visible primary control.
  - Use animation to hint at gestures and to match the direction of a transition to the gesture.
  - Use a green text button with a descriptive label ("Edit suggestion") rather than a hidden "More Options" menu.
- **Examples Apple used**
  - Scribble with Apple Pencil: scratch-out to delete.
  - Photos: pinch to show more, swipe down to return to the grid.
  - Maps: double tap to zoom.
  - iOS back chevron at top left: recognised without extra cues.
  - Recommendation controls in a Toasty recipe example (a fictional app).
- **One short quote**: "learning by doing is a lot more fun and effective than reading a list of instructions."
- **Still current?** The principles (visible features, labelled actions, standard gestures, user control) still hold. The hamburger finding and the thumbs icons are still valid as principles, but the tab bar and navigation bar looks have changed in Liquid Glass, so check current placement.

## Design foundations from idea to interface (WWDC, 2025)
URL: https://developer.apple.com/videos/play/wwdc2025/359/
- **Core ideas**
  - Start with structure: write down everything the app does, then remove and rename until the purpose is clear.
  - Answer three questions on every screen: where am I, what can I do, where can I go.
  - Tabs are for navigation; actions belong near the content or in a toolbar.
  - Use a toolbar for the screen title and screen-specific actions.
  - Group content by time, progress or pattern, and reveal more with progressive disclosure.
  - Build hierarchy with system text styles, semantic colours and one accent colour; lean on the system before inventing custom styling.
- **Concrete guidance**
  - Use SF Symbols for tab and toolbar icons, with explicit labels.
  - Use a list template from Apple Design Resources for structured content; a grid took too much space for two items.
  - Use system text styles so type scales with Dynamic Type.
  - Use semantic colours named by purpose, e.g. "label" and "secondarySystemBackground" (as spoken), and an accent colour only on buttons, controls and selection.
  - Put a gradient or blur behind text that sits on images.
  - Four colours and a few retro shapes were chosen for the sample app's custom palette (as spoken: "I choose four colors").
- **Examples Apple used**
  - Tab bar, toolbar and disclosure control as components.
  - Apple Design Resources list template.
  - SF Symbols.
  - The sample app is fictional (a vinyl collection app), so no Apple app screens are shown.
- **One short quote**: "tabs are for navigation, not for taking action."
- **Still current?** The structure, hierarchy and semantic-colour principles still hold. The talk's tab bar and toolbar pictures predate the Liquid Glass look; check current bar materials and placement. The talk does not mention Liquid Glass.

## Create UI prototypes using agents in Xcode (WWDC, 2026)
URL: https://developer.apple.com/videos/play/wwdc2026/227/
- **Core ideas**
  - Prototyping is more important than ever because it is easy to make an app; design with intent to stand out.
  - Agents are collaborators, not designers; the designer keeps judgment and final say.
  - Vague prompts produce arbitrary layouts and invented features; be specific about features, mood and cues.
  - Go wide, remix, repeat: ask for many variations, each in its own named preview, then recombine the ones you like.
  - Make the sample content lived-in, and test edge cases such as empty states and unbounded lists.
  - For animation, build a tuning panel so parameters can be adjusted without context switching.
- **Concrete guidance**
  - Ask for multiple variations, each with its own named Swift preview (the speaker's own rule).
  - Open the Xcode canvas with the "show canvas" button.
  - Parameters for spring animation: stiffness, damping, mass.
  - Animation styles named: ease and spring; a "bouncy preset" (as spoken).
  - Break complex animations into phases and tune each phase in isolation.
  - Ask for a resize control so the tuning panel can sit beside the UI on a larger canvas.
  - Specify edge cases: long meeting descriptions, many members, empty states.
- **Examples Apple used**
  - Wallet: Apple Cash card with a parallax effect from device motion.
  - Find My: haptics to show how close the object is.
  - Music: a sheet with perceived weight on dismiss.
- **One short quote**: "Do not delegate critical thinking to these tools."
- **Still current?** This talk is post-Liquid Glass. Its advice on tuning and prototyping does not depend on visual style. The example screens are from the speaker's own sample app.

## Principles of great design (WWDC, 2026)
URL: https://developer.apple.com/videos/play/wwdc2026/250/
- **Core ideas**
  - Design is making something with intention, focused on what matters most to people.
  - Every feature asks for time, attention and trust, so choosing what to build often means choosing what not to include.
  - Eight principles: purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, delight. There is no formula for combining them, and leaning on one can cost another.
  - Agency: let people do things their way; offer undo; confirm destructive actions; interrupt only when someone is about to make a big mistake.
  - Responsibility: ask for personal data at the right moment, only what's needed, with context.
  - Simplicity is not minimalism; hiding everything in one place is not simple.
  - Delight comes from getting the other principles right, not from decoration.
- **Concrete guidance**
  - none (no numbers or API names). Named practices: undo for forgiveness; confirmation before destructive actions; let people rearrange or hide controls; use metaphors that match what the object does (trash for delete only); keep actions in the same place across screens; consider removing a feature if its risk to safety outweighs its value.
- **Examples Apple used**
  - Mac: close a window from the top-left corner, always in the same place.
  - Video play/pause control that shows time remaining.
  - Music across speakers, AirPods and a watch, and hands-free while driving (described generically, no product-specific screen shown).
  - Trash icon: delete only.
- **One short quote**: "Every feature you add to your product, asks something of the person using it."
- **Still current?** All eight principles hold. The talk does not specify visuals, so nothing is superseded; the Mac window examples are stable.

## Synthesis for a designer agent
- Define the app before designing it: write down the audience's goals and the app's goals, then keep only the features that serve them. Do not start with a screen layout.
- Start with the core screen you already know, then design outwards from it.
- Generate several divergent options (layout, density, imagery, navigation) for every key screen, then judge them against the stated goals. Do not stop at the first one.
- Show status and confirm every action: a feedback response for each tap, state change, warning and error.
- Keep primary features visible. Do not bury them in a hamburger menu or hide them behind an unlabelled icon.
- Use platform-standard symbols, gestures and placements. Break convention only with a strong reason, and test it.
- Make every gesture also reachable through a visible control, and use animation to hint at it.
- Use progressive disclosure for the less-used options, but check that people can still find the rest.
- Teach through the interface itself, not with tutorials. Ask for permissions in context and show the benefit first.
- Give people agency: provide undo, confirm destructive actions and let them correct personalised content.
- Label every action and every feedback control with its consequence (e.g. "Suggest" rather than "like").
- Ask for personal data only when a feature needs it, and only with a reason shown.
- Use AI agents to generate many named variations and lived-in content, but make the design decisions yourself and state the edge cases you want covered.
- Tune motion with parameters in a tuning panel, one phase at a time, instead of guessing values.

Tensions to keep in view: consistency against innovation (the 2017 talk says change only with a clear win, the 2018 talk says break familiar patterns to solve new problems); visibility against density; minimalism against simplicity.

## Facts that need care
- "375 by 667 points" is the iPhone 6 size the 2016 talk used as an example, not a current device size.
- "1 point" line width, "semi-bold" and "San Francisco" are as spoken in the 2016 talk; check current type and line specs in the HIG.
- "command, control, shift 4" is as spoken, the keyboard shortcut for a screenshot region.
- "80/20 rule" is a rule of thumb, not a required threshold.
- "sharrow" is the talk's nickname for the share glyph.
- "Eleven alternatives" (2016) and "10 different solutions" (2026) are examples, not targets.
- "Ten main features" and "six tab buttons" (2021) are example counts.
- "13 people" and "15 hours" of interview footage (2018) describe the research, not guidance.
- "stiffness, damping, mass" are the spring parameters named in the 2026 talk; "bouncy preset" is as spoken.
- "secondarySystemBackground" and "label" are semantic colour names as spoken in the 2025 talk.
- Labels like "Suggest toast like this" and "Edit suggestion" are copy examples from a fictional app, not required wording.
- The 2018 talk's interview answers (e.g. favourite colours, "Pantone 347", "System blue") are not design guidance.
- "0.1% of 1%" and "1989" come from the Rollaboard example; they are illustrations.
- The Carrot Weather personality default "Homicidal" is as spoken and is an example of personality, not a recommended setting.
- The 2025 and 2026 talks do not mention Liquid Glass; pre-2025 visual specifics are superseded but the principles are not.
