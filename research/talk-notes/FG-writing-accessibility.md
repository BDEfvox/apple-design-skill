# Writing, inclusion and accessibility — notes from Apple design talks

## Writing

### Writing Great Alerts (WWDC, 2017)
URL: https://developer.apple.com/videos/play/wwdc2017/813/
- **Core ideas**
  - Alerts are disruptive by design, so use them only for correcting errors, requesting access to personal data, or announcing major updates.
  - Before writing anything, ask whether the content needs an alert at all, and whether people need it now.
  - Alerts are lightweight. They are not settings screens, multiple-choice quizzes or diagnostic tools.
  - Don't use alerts to fix problems you could have prevented. State rules on the main screen and block invalid input.
  - The structure does the work: a title that states the point, a message with the cause or reason, and actions that are easy to understand.
  - A good alert answers three questions: what happened, why you are seeing it, and how to proceed.
  - Even with the guidelines, read the finished alert for ambiguity. Good parts can still add up to a confusing alert.
- **Concrete guidance**
  - Title: state the main point in one sentence or less.
  - If the alert fills most of the supported view port, cut content or move the task to a larger element.
  - Do not expose error codes or technical data.
  - Take people to the place where the problem is fixed. Don't leave them to find the Back button.
  - Use correct formatting, spelling and punctuation. Avoid platitudes, jargon and filler.
  - Name the specific file or item in the title when several could be involved.
- **Examples Apple used** — none named. The talk uses generic illustrative alerts (a file that won't open, a download cancel, password rules).
- **One short quote** — "Alerts are disruptive by design."
- **Still current** — The structure (title, message, actions) and the "don't" rules hold. The sample alerts and their button wording are older, so check alert layout and button placement against the current HIG.

### Writing for Interfaces (WWDC, 2022)
URL: https://developer.apple.com/videos/play/wwdc2022/10037/
- **Core ideas**
  - Writing is part of design. UX writers "design through the lens of language", so bring writing in early rather than filling in copy later.
  - Use the four PACE ideas: Purpose, Anticipation, Context, Empathy.
  - Purpose: know the most important thing on each screen, put it first, and cut what doesn't serve it. Define the purpose of a whole flow as well as each screen.
  - Anticipation: treat the app's words as a conversation and answer "What comes next?"
  - Context: think about what else people are doing (driving, cooking, walking, in a noisy room) and give them only as much reading as their attention allows.
  - Empathy: plain language, no idioms, text that survives translation and larger text sizes, and descriptive labels for VoiceOver.
  - Develop the app's voice first, then vary the tone by situation.
- **Concrete guidance**
  - Label destructive alert buttons with the action ("Cancel Subscription" / "Keep Subscription") rather than Yes and No.
  - In the talk's destructive alert, "Remove" is red and on the left, and "Cancel" is on the right.
  - Use exclamation points and interjections such as "oops", "sorry" and "please" sparingly.
  - Let text grow: Thai and Dutch strings ran longer, Hebrew reads right to left, Catalan weekday abbreviations are two letters, and Arabic weekdays are not abbreviated at all.
  - Empty states should say what will appear there and how.
  - Read your writing out loud.
- **Examples Apple used** —
  - Apple Music: album versus playlist, and browsing.
  - Clock: "Change Next Alarm Only" for a weekend alarm; alarm set for 8:30 AM.
  - Lock screen: "Sleep Well" with Sleep Focus on.
  - Apple Watch: "It looks like you've taken a hard fall" and "I'm okay".
  - Activity: a Move streak of 35 days.
  - Breathe: "Now inhale…" with haptic timing.
  - Maps: "8 minutes to Home" commute notice.
  - Weather: location permission shown when the app opens.
  - Apple Podcasts: "No Saved Episodes".
- **One short quote** — "Writing for interfaces begins with curiosity for who's on the other side of the screen."
- **Still current** — PACE and the purpose, anticipation, context and empathy principles still hold. The specific screen layouts and button placements shown predate Liquid Glass, so re-check them against the current HIG.

### Add personality to your app through UX writing (WWDC, 2024)
URL: https://developer.apple.com/videos/play/wwdc2024/10140/
- **Core ideas**
  - Personality comes through words, color, type and animation. In writing it appears as voice and tone.
  - Voice is what stays constant. Tone is how voice adapts to the moment.
  - Apple's voice is built on clarity, simplicity, friendliness and helpfulness. Each can be turned up or down depending on the situation.
  - To define your voice, imagine the app as a person, list adjectives, group them into themes, and keep the key attributes.
  - A welcome screen is one of the best places to show voice.
  - Some qualities, such as smartness, stay on all the time. Don't give up usefulness for personality.
  - Read your writing aloud, avoid jargon, and write inclusively.
- **Concrete guidance**
  - Exercise steps: pick four qualities that describe your voice, place them on a spectrum, decide the balance a situation needs, then write with that tone.
  - Use exclamation marks only where the moment earns them ("Don't stop now!" after a 100th workout).
  - In a health alert, give the data: the heart rate figure, time, and duration in one sentence.
  - Headline style: when the message is about a problem, be direct ("Cellular Data is Turned Off"), then give the single action in plain words.
- **Examples Apple used** —
  - Fitness+ celebration after a 100th workout.
  - Apple Watch high heart rate alert.
  - Stocks welcome screen.
  - A pairing screen for Apple Watch with "Start Pairing".
  - Work Focus introduction.
  - Duolingo is cited as an app with strong personality.
- **One short quote** — "Just like a person, every app has a personality."
- **Still current** — The voice and tone framework holds. The specific screens and their visual treatment predate Liquid Glass, so the examples are dated even though the method is not.

### Make a big impact with small writing changes (WWDC, 2025)
URL: https://developer.apple.com/videos/play/wwdc2025/404/
- **Core ideas**
  - Simplifying is the most common advice for app writing, and filler is the most common pitfall.
  - Remove filler: adverbs and adjectives that add nothing, interjections, and pleasantries. Words like "simply" and "quickly" can be wrong for the person's situation.
  - Avoid repetition: say each thing once.
  - Lead with the why: "to do or get one thing, first do another thing."
  - Keep a word list so one thing has one name everywhere.
  - Write with the new design system in mind. This talk is from the Liquid Glass era.
- **Concrete guidance**
  - Rewrite "Simply enter your license plate number to quickly pay for parking" as "Enter your license plate number to pay for parking."
  - Combine "We're running late" and "10 short minutes" into "Delivery delayed 10 minutes."
  - Turn "Enter your phone number to get reservation updates" into "To get reservation updates, enter your phone number."
  - Use the same button name for the same action, such as "Next".
  - Word list: a table with the term you use, the terms you avoid, and a short definition. Example: "alias", avoid "Handle", "User Name" and "Title".
  - Check the Apple Style Guide when you are unsure of terms.
- **Examples Apple used** —
  - Apple News+ Puzzles notification: "Keep your streak going by solving today's crossword."
  - AirPods Pro hearing test: "Test Your Hearing", "Find a quiet place where you can focus and take the test."
- **One short quote** — "Fortunately, your app doesn't have a minimum word count."
- **Still current** — Fully in the Liquid Glass era. The four rules (filler, repetition, why first, word list) are not visual and still hold. The talk's own sample copy is only illustrative.

### Craft clear names for features and labels in your app (WWDC, 2026)
URL: https://developer.apple.com/videos/play/wwdc2026/290/
- **Core ideas**
  - Names shape how people understand and navigate the app. Every menu, tab, setting and feature name adds up to how the app feels.
  - Three criteria: a name should **belong** (fit at every level), set **expectations** (clarity and trust), and **work everywhere** (across languages, markets and platforms).
  - The criteria are a guide, not a rulebook. Trademarks and regulation may override them.
  - Payment and money contexts need clarity and trust before brand.
  - Name for the person, not the technology. Use a think, feel, do exercise to find the audience's themes.
  - Test a candidate by putting it into a natural sentence and saying it aloud.
- **Concrete guidance**
  - Prefer a verb for something the person does: "Enhance Dialogue" rather than "Enhance Playback", which puts the feature ahead of the person.
  - A name should show what is being changed and for whom before the person taps.
  - An invented compound is fine if its parts explain it ("AutoMix": Auto plus Mix).
  - Reuse the terms the interface already uses ("places").
  - Keep the same name for the same feature across Apple products.
- **Examples Apple used** —
  - Apple Cash: "Balance", rejecting "Spending Power" (judgment, ambiguous) and "Current Funds" (sounds like a spreadsheet).
  - Apple Maps: "Visited Places".
  - Photos: "Memories".
  - Apple Podcasts: "Enhance Dialogue", rejecting "Isolate Vocals", "Clarify Speech" and "Enhance Playback"; the same name appears on Apple TV.
  - Apple Music: "AutoMix".
- **One short quote** — "The best names don't just describe what something does."
- **Still current** — 2026 talk, post-Liquid Glass. The naming criteria and the think, feel, do method are not visual and hold without qualification.

## Accessibility and inclusion

### Visual Design and Accessibility (WWDC, 2019)
URL: https://developer.apple.com/videos/play/wwdc2019/244/
- **Core ideas**
  - Visual accessibility covers text size, motion and color perception. Design so that people can change these without losing function.
  - If text can grow, let it grow. Don't truncate it as it grows.
  - Motion sensitivity is common. Respect the system Reduce Motion setting and give users control over autoplaying video.
  - Don't use color as the only way to convey meaning. Add a shape or symbol.
  - When your app has its own setting for a system preference, mirror the system setting as the default and let people override it in-app.
- **Concrete guidance**
  - Four Dynamic Type principles: make as much text dynamic as possible; use as much of the screen width as possible; don't truncate; scale glyphs next to text.
  - iOS has 11 Dynamic Type text styles. Map one custom font and size to each one, scale it with UI font metrics, and fall back to the preferred system font.
  - One in three people has some form of motion sensitivity.
  - Auto-play video previews: Settings, Accessibility, Motion, Auto-Play Video Previews (as spoken). Your app must provide play and pause when it is off.
  - Replace color-only status circles with a green check, a yellow question mark and a red X when Differentiate Without Color is on.
  - Prefer Cross-fade Transitions (as spoken) replaces lateral slides with dissolves; UIKit standard navigation gets this for free.
- **Examples Apple used** —
  - App Store featured trailers that autoplay.
  - The Settings app's slide transitions.
  - The Causality game's colorblind mode with symbolic flags above players.
  - A peanut-butter tracker demo app (the team's sample, not a shipping app).
- **One short quote** — "If the text can grow, it should grow."
- **Still current** — The Dynamic Type and Reduce Motion principles hold. Superseded: the iOS 13 settings paths, the 11-style count as stated for that release, and the Settings and App Store visuals. Check current API names and settings locations before using them.

### Make your app visually accessible (WWDC, 2020)
URL: https://developer.apple.com/videos/play/wwdc2020/10020/
- **Core ideas**
  - Vision loss is a continuum, and there are other visual needs too: color blindness, light sensitivity and motion sensitivity.
  - Use color and shapes together. SF Symbols scale with text size and weight, which helps.
  - Contrast matters. System colors adapt to Increase Contrast. Custom colors need a high-contrast alternative.
  - Let text wrap, not truncate, and scale non-text elements with text size.
  - Honor Bold Text, Reduce Motion and Reduce Transparency.
  - Keep Smart Invert Colors in mind, and flag photos, videos and icons so they are not inverted.
- **Concrete guidance**
  - Contrast: 4.5-to-1 is "generally the lowest acceptable ratio for most cases". The talk's high-contrast example reached 7.5-to-1.
  - As a general rule, colors should get darker in Light Mode and lighter in Dark Mode.
  - Over 1,500 SF Symbols.
  - Accessibility Inspector in Xcode has a Color Contrast Calculator.
  - In the asset catalog, the Appearances setting has a High Contrast checkbox.
  - Set a label's line count to zero so it wraps.
  - Check for button shapes with button-Shapes-Enabled (as spoken; iOS 14).
  - Check is-Reduce-Motion-Enabled (as spoken) before dramatic animation, and observe the reduce-Motion status change notification.
  - In code, compare content size categories (default versus accessibility sizes), then flip the stack axis and choose leading alignment.
- **Examples Apple used** —
  - App Store buttons with system blue and a shape.
  - Apple Arcade's Sneaky Sasquatch listing.
  - Tab bars with the Button Shapes setting on.
  - Home Screen parallax.
  - The Settings app's cross-fade transitions.
- **One short quote** — "Vision loss is best described as a broad continuum."
- **Still current** — The principles hold: no color-only meaning, contrast, wrapping text and respecting motion settings. Superseded: the Button Shapes look and the tab and navigation bar appearances. Liquid Glass changes translucency and blur, so the Reduced Transparency guidance needs re-checking against the new materials. The iOS 14 API names are as spoken; verify them.

### The practice of inclusive design (WWDC, 2021)
URL: https://developer.apple.com/videos/play/wwdc2021/10275/
- **Core ideas**
  - Inclusive design means usable by different people and welcoming to people with different backgrounds. Identity sits on several "diversity axes", such as culture, language, age, gender and ability.
  - Six practices: tell diverse stories, avoid stereotypes, adopt accessibility, localize for culture, use color mindfully, and encourage self-expression.
  - "Content" means the words, images, audio, video and marketing. It is how you address people and how they represent themselves.
  - Avoid stereotypes about gender and ability in language and in the feature's structure: a family may not be two parents.
  - Accessibility helps more people than you think, including people who need it only temporarily.
  - Localization goes beyond translation to idioms, cultural meaning and color associations.
- **Concrete guidance**
  - Use "they" when a person's gender is not known, and "everyone" instead of "guys".
  - Replace "insanely fast" with "ridiculously fast".
  - Replace the idiom "from A to Z" with "from beginning to end".
  - Aim for a minimum of 4.5:1 contrast in interfaces when Increase Contrast is on.
  - Color blindness affects almost 5% of the world's population. Swap a color-only dot for a glyph.
  - Accept hyphens, accents, long and short names. Prefer one full-name field and ask for a preferred name.
  - Use the label "family member" and let the account holder add members.
- **Examples Apple used** —
  - Stocks: green for gains and red for losses, but red for gains in Mainland China.
  - SF Symbols' gender-neutral glyphs.
  - The QuickPath Swipe Keyboard, which was built for people with limited manual dexterity and became popular with everyone.
  - Apple Style Guide's "Writing Inclusively" and the HIG's "Inclusion" section.
  - Third-party examples: Bumble's gender options; the game Say No! More.
- **One short quote** — "Inclusive design is welcoming and respectful, and inclusive design is great for everyone."
- **Still current** — Pre-Liquid Glass. The content principles hold fully. The specific glyph and screen examples are dated, and the Style Guide and HIG sections have been updated since, so check the current versions.

### Principles of inclusive app design (WWDC, 2025)
URL: https://developer.apple.com/videos/play/wwdc2025/316/
- **Core ideas**
  - Disability depends a lot on the environment. Limitations often appear where the body's abilities and what society expects don't match: the "inclusion gap".
  - Think of five areas: vision, hearing, motor, speech and cognitive. Treat each as a spectrum.
  - Closing the gap makes things better for everyone. Microphones, glasses and curb cuts all came from this.
  - "Nothing about us without us": involve people with disabilities in the design.
  - Four practices: support multiple senses, provide customization, adopt Accessibility APIs, and track inclusion debt.
  - Let the app adapt to the person rather than making the person adapt to the app.
- **Concrete guidance**
  - About one in seven people has a disability.
  - Larger Text makes text up to three times larger, with layout adjustments.
  - Accessibility Reader customizes text size, colors, the "high-legibility" characters in the San Francisco font, other fonts, and read-along highlighting.
  - Switch Control: one switch moves to the next item and another selects; a square outline moves across the screen.
  - The VoiceOver API also enables Switch Control and Voice Control.
  - Blackbox's VoiceOver labels read like "Clue. 360 dashes in a circle".
- **Examples Apple used** —
  - Accessibility Reader.
  - Switch Control.
  - Third-party apps: Crouton (import from image, camera or text; a Hands Free mode); Carrot Weather (customizable charts and visuals); Blackbox (sensor-based puzzle game with VoiceOver support).
- **One short quote** — "Remember, disability is just as much about the environment as it is about the body."
- **Still current** — Liquid Glass era. The principles hold. The talk notes that the App Store accessibility nutrition labels were new that year, and that Accessibility Reader's feature set may keep changing.

### Refine accessibility for custom controls (WWDC, 2026)
URL: https://developer.apple.com/videos/play/wwdc2026/220/
- **Core ideas**
  - Every custom control should make four things available to assistive technology: its purpose, its value, its actions, and its feedback.
  - Standard controls give cues through shape and position that screen-reader users don't get. Put that information into the code.
  - Use the adjustable trait for single-axis controls. Use custom actions when a control has more than one axis.
  - The passthrough gesture gives precise control. Start it at the current value.
  - Direct touch suits gesture-heavy controls. Still offer custom actions, because not everyone can use direct touch.
  - Throttle announcements so VoiceOver isn't noisy.
- **Concrete guidance**
  - Coffee dispenser example: accessibilityLabel "Coffee Dispenser", accessibilityValue for the current fill level, the .adjustable trait, and accessibilityAdjustableAction with .increment and .decrement.
  - Announce a value only if it has changed and at least .3 seconds have passed (as spoken).
  - Set accessibilityActivationPoint to match the current fill level.
  - Equalizer pad: four accessibilityAction entries (move up, right, down, left), each moving one axis a fixed step, clamped to -100 to 100.
  - Direct touch: the allowsDirectInteraction trait with the .accessibilityDirectTouch modifier. Options: .requiresActivation (the control responds only after a double tap) and .silentOnTouch (VoiceOver stays silent).
- **Examples Apple used** —
  - SwiftUI's standard slider, as a model of the implicit visual cues.
  - Background Sounds' two-dimensional equalizer pad in Accessibility Settings.
  - The coffee dispenser and VirtualCat are developer examples in the talk.
- **One short quote** — "Make your own custom interactive controls accessible to everyone."
- **Still current** — Current. Use these modifier names as they appear in the talk.

## Synthesis for a designer agent
- Writing and accessibility overlap. A VoiceOver label, a translation and a worried reader all read the same words, so write labels as carefully as headlines.
- Cut filler and repetition everywhere: alerts, empty states and onboarding. Put purpose first, and say the why before the instruction.
- Keep one term for one thing, and reuse the same button label for the same action. A short word list does this.
- Name what the person does. Verbs suit controls, and a name should tell the person what they get before they tap.
- Use clarity over brand when money, health or a risky action is involved. Brand and playfulness are allowed where the name still explains itself.
- Never rely on color alone. Pair color with a shape, symbol or word, and honor the system settings for Differentiate Without Color, Increase Contrast and Smart Invert.
- Default to system settings: Dynamic Type, Bold Text, Reduce Motion, Reduce Transparency and cross-fade transitions. Mirror system settings as the default for in-app options.
- Aim for at least 4.5:1 contrast when high contrast is on, and make custom colors darker in Light Mode and lighter in Dark Mode.
- Let text wrap and grow. Designs that work only at the default size will fail the first time someone changes it.
- For custom controls, expose purpose, value, actions and feedback. Use the adjustable trait for one axis, custom actions for more than one, and direct touch only with other ways to act.
- Throttle announcements. Speak a value change only when it has changed and enough time has passed.
- Write inclusively: "they" and "everyone" over gendered terms, no ableist words, plain language that survives translation, and culturally aware colors and idioms.
- Let people state their own name, pronouns and identity, and do not enforce narrow formats or lengths.
- Treat tensions openly. Playfulness and clarity pull against each other; decoration and accessibility can conflict; a 2019 talk drops decoration, while a 2020 talk says shapes add branding. Resolve each case by asking what the person needs at that moment.
- An AI should do this differently: check every control for accessibility purpose and feedback before calling it done; write VoiceOver labels and value text from the start; cut filler, then move the benefit to the front; and test with settings on (grayscale, no sound, large text).
- Involve people with disabilities and track inclusion debt as an ongoing list, not a one-off checklist.

### Facts that need care
- "11 text styles" (Dynamic Type, iOS, 2019 talk) and "one in three" motion sensitivity are 2019 figures.
- "4.5-to-1" is the minimum the 2020 talk gives; "7.5-to-1" was a worked example, not a target.
- "Over 1,500" SF Symbols (2020) and "up to three times larger" Larger Text (2025) are as stated then.
- "About one in seven people has a disability" (2025) and "almost 5%" color blindness (2021) are as stated in those talks.
- "500 million visitors per week" and "175 regions" and "40 languages" are App Store figures from 2021.
- "35 days", "8:30 AM", "June 21, 2022", "120 BPM", "9:59 AM" and "10 minutes" are illustrative examples from the talks, not guidance.
- ".3 seconds" throttle is as spoken; the talk says "at least .3 seconds".
- The coffee example runs from 6 ounces to 9.5 ounces; the equalizer clamp is -100 to 100.
- Speech-to-text: "drug up" and "drug down" in the 2026 talk mean drag. Camel-case names such as button-Shapes-Enabled, is-Reduce-Motion-Enabled, accessibility-Ignores-Invert-Colors and "adjust font for content size categories flag" are spoken forms; check the real API names before using them.
- Names used in the talks that are easy to mix up: "Differentiate Without Color" (the setting and the API family), "Prefer Cross-fade Transitions" (spoken; the setting is called Prefer Cross-Fade Transitions in 2020), "Button Shapes" (setting), "SF Symbols" (spoken as "SFSymbols" in 2021).
- "Increase Contrast" and "Smart Invert Colors" are system settings, not in-app options.
