# Accessibility and Inclusion

> **Sources:** HIG `accessibility`, `voiceover`, `inclusion`, `right-to-left`, `typography` (snapshot 19 Nov 2026) ·
> Talks: Refine accessibility for custom controls (2026), Principles of inclusive app design (2025),
> The practice of inclusive design (2021), Make your app visually accessible (2020), Visual design and accessibility (2019),
> Writing for interfaces (2022) ·
> **Live check:** `python3 scripts/hig.py get accessibility` (also `voiceover`, `inclusion`, `right-to-left`)

Use this file to decide sizes, contrast, text scaling, assistive-technology support, motion and transparency fallbacks, and inclusive content.
Type tables live in `typography.md`; colour values and increased-contrast variants in `color.md`; motion rules in `motion-haptics.md`; copy in `writing.md`.

## Contents

1. Numbers to copy (contrast, text sizes, control sizes)
2. Vision: text size, contrast, colour
3. VoiceOver
4. Custom controls (WWDC26)
5. Mobility, speech, switch and keyboard access
6. Hearing and media
7. Cognitive and Assistive Access
8. System display settings and what to do for each
9. visionOS comfort
10. Inclusion: language, people, stereotypes
11. Localization pointers (RTL, text expansion)
12. Accessibility acceptance checklist

## 1. Numbers to copy

**Contrast minimums** (WCAG AA values that Accessibility Inspector uses as guidance) `[accessibility]`

| Text size | Text weight | Minimum contrast ratio |
|---|---|---|
| Up to 17 pts | All | 4.5:1 |
| 18 pts | All | 3:1 |
| All | Bold | 3:1 |

- **Check both light and dark appearances.** Contrast passes in one and fails in the other more often than expected. `[accessibility]`
- **If your colours don't meet the minimum by default, they must at least meet it when Increase Contrast is on.** `[accessibility]`
- WCAG and APCA are both named as acceptable measures; use a standard calculator. `[accessibility]`
- Talk figure, not HIG: 4.5:1 is "generally the lowest acceptable ratio for most cases"; a 7.5:1 high-contrast variant was a worked example, not a target. `[talk: Make your app visually accessible, 2020]`
- Talk figure: aspire to at least 4.5:1 when Increase Contrast is on; the ratio is a rough guide and some passing pairs still read badly in context. `[talk: The practice of inclusive design, 2021]`

**Default and minimum text size** `[accessibility]` `[typography]`

| Platform | Default size | Minimum size |
|---|---|---|
| iOS, iPadOS | 17 pt | 11 pt |
| macOS | 13 pt | 10 pt |
| tvOS | 29 pt | 23 pt |
| visionOS | 17 pt | 12 pt |
| watchOS | 16 pt | 12 pt |

- **Follow these defaults for custom type styles, and go larger for thin weights.** Weight affects legibility as much as size. `[accessibility]`

**Control size** (tap or click target) `[accessibility]`

| Platform | Default control size | Minimum control size |
|---|---|---|
| iOS, iPadOS | 44x44 pt | 28x28 pt |
| macOS | 28x28 pt | 20x20 pt |
| tvOS | 66x66 pt | 56x56 pt |
| visionOS | 60x60 pt | 28x28 pt |
| watchOS | 44x44 pt | 28x28 pt |

- **Aim for the default, not the minimum.** The HIG says to "strive to meet the recommended minimum"; design to the default column and treat the minimum as the floor for dense contexts. `[accessibility]` `[judgment]`
- **Treat spacing as important as size.** Around elements with a bezel, about 12 points of padding works well; around elements without a bezel, about 24 points around the visible edges. `[accessibility]`
- Hit regions: the buttons page's general rule is 44x44 pt (60x60 pt in visionOS); the table above gives each platform's default and minimum — on the Mac, 28x28 pt controls are the default, not a failure. `[buttons]` `[accessibility]`

## 2. Vision

### Text size

**Support enlarging text by at least 200 percent (140 percent in watchOS apps).** Do it with Dynamic Type or with custom UI. `[accessibility]`

**Rules**
- **Use text styles with system or properly scaled custom fonts so Dynamic Type works.** System fonts also respond to Bold Text; custom fonts must implement the same behaviours. `[typography]`
- **Make sure the layout adapts to all sizes, and test the largest accessibility sizes.** On iPhone or iPad, turn on Larger Accessibility Text Sizes in Settings > Accessibility > Display & Text Size > Larger Text. iOS has five accessibility sizes, AX1 to AX5; at AX5 Body is 53 pt on 62 leading and Large Title is 60/70. `[typography]`
- **Keep truncation to a minimum as text grows.** Aim to show as much useful text at the largest accessibility size as at the largest standard size. Avoid truncating in scrollable regions unless a separate view shows the rest. Let labels use as many lines as needed (UIKit: `numberOfLines`). `[typography]`
- **Restack at large sizes.** In a horizontally constrained row, put text above secondary items (glyphs, timestamps) and reduce the number of columns. UIKit: `isAccessibilityCategory` identifies the accessibility sizes. `[typography]`
- **Keep the information hierarchy stable.** Primary elements stay toward the top even at very large sizes. `[typography]`
- **Grow meaningful icons with text.** SF Symbols scale with Dynamic Type automatically. `[typography]`
- **Prioritise what grows.** People enlarging text want the content they care about bigger; tab titles in a tabbed window, or transient hit-damage numbers in a game, need not grow. `[typography]`
- Talk rules (2019): make as much text dynamic as possible, use as much of the screen width as you can, don't truncate, scale glyphs next to text. `[talk: Visual design and accessibility, 2019]`
- Talk recipe (2020): for default sizes keep symbol and label side by side; at accessibility sizes flip the stack to vertical with leading alignment and set line count to zero. `[talk: Make your app visually accessible, 2020]`
- Larger Text can make text up to three times larger; layout adjustments make it look good. `[talk: Principles of inclusive app design, 2025]`
- macOS does not support Dynamic Type. `[typography]`

**Mistakes** — fixed-height rows and single-line labels; icons that stay 17 pt beside 53 pt text; a design only ever reviewed at the default size; hard-coded point sizes on custom fonts.

### Colour and contrast

- **Prefer system colours.** They carry accessible variants that adapt to Increase Contrast and to light/dark. `[accessibility]`
- **Never convey information by colour alone.** Red-green and blue-orange pairs are the usual failures. Add a shape, icon, label or pattern, and consider letting people customise chart colours or game character colours. `[accessibility]`
- **When you use custom colours, supply a higher-contrast variant.** As a rule colours get darker in Light Mode and lighter in Dark Mode when Increase Contrast is on; in an asset catalog the Appearances setting has a High Contrast checkbox. `[talk: Make your app visually accessible, 2020]`
- **When Differentiate Without Color is on, swap colour-only status marks for symbols** (a check, a question mark, an X in place of green, yellow, red dots). Better still, drop colour-only status always. `[talk: Visual design and accessibility, 2019]`
- **Pair colour with shape for emphasis**, e.g. a button shape plus system blue; honour the Button Shapes setting with an alternate appearance if shapes aren't in your default design. `[talk: Make your app visually accessible, 2020]`
- **Colour meaning varies by culture** (red for gains in Mainland China in Stocks; white for grief or purity). Check each locale. `[inclusion]` `[talk: The practice of inclusive design, 2021]`
- Colour blindness affects almost 5% of people (talk figure). `[talk: The practice of inclusive design, 2021]`

## 3. VoiceOver

VoiceOver reads the interface aloud; its API also powers Switch Control and Voice Control, so labelling work pays three times. `[voiceover]` `[talk: Principles of inclusive app design, 2025]`

**Labels**
- **Give every key element an alternative label** that says what it does in your app, not what it looks like. Default labels are generic; a bare symbol reads as its glyph name ("Gear shape two, button"). Write "Account settings, button" or "Remove favorite, button". Keep labels current when the UI changes. `[voiceover]` `[talk: The practice of inclusive design, 2021]`
- **Label custom elements too.** `[voiceover]`
- **Describe meaningful images** with only what the image itself conveys, because nearby captions are read anyway. `[voiceover]`
- **Exclude purely decorative images.** SwiftUI `accessibilityHidden(_:)`; UIKit `isAccessibilityElement`; AppKit `accessibilityElement`. `[voiceover]`
- **Describe intention as well as appearance** where it helps (Memoji sticker: "as if sharing a secret"), and say "person", not "man" or "woman". `[talk: Writing for interfaces, 2022]`
- **Don't put "button", "image" or the action's result in the label by hand**; the trait adds the role. Keep labels short, noun or verb first. `[judgment]`

**Charts and infographics**
- **Give each a concise description of what it conveys, and make any interaction available to VoiceOver.** Use the accessibility APIs to represent custom interactive elements. See `components-input-content-status.md` for charts. `[voiceover]`

**Navigation and order**
- **Give each screen a unique, succinct title and accurate section headings.** The title is the first thing announced. `[voiceover]`
- **Specify grouping, order and links where relationships are only visual.** VoiceOver reads in the reading order of the active language and locale (US English: top to bottom, left to right). Group an image with its caption so they are read together (UIKit `shouldGroupAccessibilityChildren`). `[voiceover]`
- **Fix the order when layout position and importance differ.** A prominent bottom "post" button can be read first. `[talk: The practice of inclusive design, 2021]`
- **Announce visible content or layout changes** so the person's mental map stays correct (`AccessibilityNotification`). `[voiceover]`
- **Support the rotor** for navigating by headings, links and other content types: SwiftUI `AccessibilityRotorEntry`; UIKit `UIAccessibilityCustomRotor`; AppKit `NSAccessibilityCustomRotor`. The rotor can also bring up the braille keyboard. `[voiceover]`

**visionOS** — With VoiceOver on, apps that define custom gestures don't receive hand input by default; people can opt out with Direct Gesture mode. Don't depend on custom gestures alone. `[voiceover]`

**Mistakes** — icon-only buttons with no label; labels that repeat visible text with extras ("Tap to open settings button"); every decorative flourish exposed as an element; reading order following view-hierarchy order rather than visual importance.

## 4. Custom controls (WWDC26)

Standard controls tell sighted people their purpose, value, available action and feedback through shape and position. A custom control must supply all four in code. `[talk: Refine accessibility for custom controls, 2026]`

| Question | Provide | Coffee-dispenser example in the talk |
|---|---|---|
| What is it? | Label | `accessibilityLabel` "Coffee Dispenser" |
| What is it set to? | Value | `accessibilityValue` for the fill level |
| What can I do? | Actions / traits | `.adjustable` trait + `accessibilityAdjustableAction` with `.increment` and `.decrement` |
| What happened? | Feedback | Announce a changed value, throttled |

**Rules**
- **Single-axis control: use the adjustable trait.** Swipe up/down changes the value; VoiceOver adds the "adjustable" cue and hint. `[talk: Refine accessibility for custom controls, 2026]`
- **Two or more axes: use custom actions.** Add one `accessibilityAction` per operation with a descriptive name (the equalizer pad has Move up, Move right, Move down, Move left, each moving one axis by a fixed step, clamped to -100 to 100). Adjustable covers only one direction. `[talk: Refine accessibility for custom controls, 2026]`
- **Support the passthrough gesture for fine control.** The person double-taps and holds; the gesture starts at `accessibilityActivationPoint`, which you set to the current value position (default is centre). `[talk: Refine accessibility for custom controls, 2026]`
- **Throttle announcements.** Speak only when the value changed and at least .3 seconds have passed since the last announcement (as spoken in the talk). `[talk: Refine accessibility for custom controls, 2026]`
- **Gesture-heavy controls: use direct touch**, marked with `.accessibilityDirectTouch` (the allowsDirectInteraction trait) so touches go straight to the control. Options: `.requiresActivation` (responds only after a double tap, so exploring doesn't trigger it; stays active until focus moves) and `.silentOnTouch` (VoiceOver stays quiet when the control makes its own audio). `[talk: Refine accessibility for custom controls, 2026]`
- **Always offer an alternative to direct touch**, such as custom actions, because not everyone can perform the gestures. `[talk: Refine accessibility for custom controls, 2026]`
- **Test by turning VoiceOver on in your own app**, then ask whether purpose, value, actions and feedback are clear. Custom actions also reach Switch Control and Voice Control users. `[talk: Refine accessibility for custom controls, 2026]`

**Mistakes** — a custom image view that VoiceOver calls "Image" with no purpose; announcing every intermediate value during a drag; gesture-only controls with no action fallback.

## 5. Mobility, speech, switch and keyboard access

- **Offer sufficiently sized controls** (section 1) with enough padding between them. `[accessibility]`
- **Use the simplest gesture for frequent actions; avoid custom multifinger and multihand gestures.** `[accessibility]`
- **Offer an alternative to every gesture.** If a swipe dismisses or deletes, also provide a visible button or edit-mode control. `[accessibility]`
- **Voice Control:** people drive the device by speaking commands, so label interface elements appropriately; the VoiceOver labels are what gets spoken. `[accessibility]`
- **Siri and Shortcuts:** integrate so tasks can run by voice or from the Action button, Home Screen shortcuts or Control Center (see `system-experiences.md`). `[accessibility]`
- **Full Keyboard Access:** people navigate with a physical keyboard alone. Make everything reachable by keyboard, and don't override system-defined or accessibility keyboard shortcuts (see `inputs.md`). `[accessibility]`
- **Switch Control:** control by separate hardware, game controllers or sounds such as a click or pop; one switch moves to the next item, another selects, and a square outline moves from item to item. Test navigation order and that actions are reachable. `[accessibility]` `[talk: Principles of inclusive app design, 2025]`
- **Also verify** AssistiveTouch, Pointer Control and VoiceOver; label elements well for all of them, and test with them (Accessibility Inspector helps). `[accessibility]`
- **visionOS:** head and hand Pointer Control and Zoom exist; don't anchor content to the wearer's head (it blocks Pointer Control), minimise large or repetitive gestures. `[accessibility]`

## 6. Hearing and media

Offer text-based ways to get audio and video, and let people customise how text looks. `[accessibility]`

| Format | Use for |
|---|---|
| Captions | Text equivalent of audible information, synced live; cutscenes, clips |
| Subtitles | Onscreen dialogue in the person's language; TV and film |
| Audio descriptions | Narration of important visual-only information, in pauses |
| Transcripts | Full text of audio and visual content; podcasts, audiobooks |

- **Pair sounds with haptics** (success chime, error, game feedback) for people who can't hear or have audio off. iOS and iPadOS also offer Music Haptics and Audio graphs. See `motion-haptics.md`. `[accessibility]`
- **Pair audio cues with visual cues**, especially for games and spatial apps with off-screen action. `[accessibility]`
- Captions for people who can hear but are somewhere quiet is a benefit of the same work. `[talk: Principles of inclusive app design, 2025]`
- **Test with sound off** to see how reliant the app is on audio. `[talk: The practice of inclusive design, 2021]`

## 7. Cognitive and Assistive Access

- **Keep actions simple and consistent; prefer system gestures over custom ones to learn.** `[accessibility]`
- **Minimise auto-dismissing views and controls.** Timers hurt people who need longer and assistive-technology users; prefer an explicit dismiss. `[accessibility]`
- **Don't autoplay audio or video without discoverable start/stop controls**, and consider a global opt-out. UIKit `isVideoAutoplayEnabled` reports the Auto-Play Video Previews setting; when off, still provide play/pause. `[accessibility]` `[talk: Visual design and accessibility, 2019]`
- **Respond to the Dim Flashing Lights setting in video playback.** `[accessibility]`
- **Consider difficulty accommodations in games:** easier success criteria, adjustable reaction time, control assistance. `[accessibility]`
- **Offer customisation.** Let people tailor visuals and density (talk examples: Accessibility Reader; a weather app switching to a minimal layout). `[talk: Principles of inclusive app design, 2025]`

**Assistive Access (iOS, iPadOS)** — a streamlined version of your app for people with cognitive disabilities. When it is on: `[accessibility]`
- Identify the core functionality and consider removing noncritical workflows and UI.
- Break multistep workflows so each screen has a single interaction.
- Ask for confirmation twice for actions that are hard to undo, such as deleting a file.

## 8. System display settings and what to do for each

| Setting | What to do | Source |
|---|---|---|
| Larger Text / Dynamic Type | Text styles, wrap, restack, scale icons (section 2) | `[typography]` |
| Bold Text | System fonts respond automatically; custom fonts need handling; thicken non-text elements that affect legibility (e.g. circles); UIAccessibility has a Bold Text check | `[talk: The practice of inclusive design, 2021]` `[talk: Make your app visually accessible, 2020]` |
| Increase Contrast | System colours adapt; give custom colours a high-contrast variant; aim for 4.5:1 | `[accessibility]` |
| Differentiate Without Color | Replace colour-only meaning with shapes or symbols | `[talk: Visual design and accessibility, 2019]` |
| Reduce Motion | Reduce automatic and repetitive animation (zooming, scaling, peripheral motion); see list below | `[accessibility]` |
| Prefer Cross-Fade Transitions (under Reduce Motion) | Replace slides with dissolves; standard UIKit navigation does this for free; custom slides must check it | `[talk: Make your app visually accessible, 2020]` |
| Reduce Transparency | System blurs and vibrancy become one solid colour; if you draw your own blur, check the preference and give an opaque fallback | `[talk: Make your app visually accessible, 2020]` |
| Smart Invert Colors | System setting, not a mode you opt into; flag photos, videos and app icons so they aren't inverted (a UIView flag; the talk speaks it as "accessibility Ignores Invert Colors", so verify the name) | `[talk: Make your app visually accessible, 2020]` |
| Button Shapes | Provide an alternate appearance with shapes if not in the default design | `[talk: Make your app visually accessible, 2020]` |
| Auto-Play Video Previews / Dim Flashing Lights | See section 7 | `[accessibility]` |

**When Reduce Motion is on** `[accessibility]`
- Tighten springs to reduce bounce.
- Track animations directly to gestures.
- Avoid animating depth changes in z-axis layers.
- Replace x, y and z transitions with fades.
- Avoid animating into and out of blurs.

- **Mirror a system preference as the default for your own in-app setting**, and let people override it. `[talk: Visual design and accessibility, 2019]`
- **Liquid Glass note:** the 2020 Reduce Transparency guidance predates Liquid Glass. Check glass-heavy designs with Reduce Transparency and Increase Contrast on and confirm text stays legible; see `liquid-glass.md`. `[judgment]`
- The setting names are system settings, not in-app options; the code names in the 2019/2020 talks are spoken forms, so verify them before use.

## 9. visionOS comfort

`[accessibility]`
- Keep elements inside the field of view; prefer horizontal layouts to vertical ones that strain the neck; avoid demanding attention in different places in quick succession.
- Reduce the speed and intensity of animated objects, especially in peripheral vision.
- Be gentle with camera and video motion; avoid the feeling that the world moves without the person's control.
- Don't anchor content to the head.
- Minimise large and repetitive gestures.

## 10. Inclusion

**Principle:** an inoffensive app is not necessarily an inclusive one. Design for a range of perspectives (age, gender identity, race, ethnicity, sexuality, physical and cognitive attributes, permanent/temporary/situational disability, language, culture, religion, education, opinion, economic context). `[inclusion]`

### Language
- **Consider the tone from different perspectives.** An academic tone can suggest only the highly educated are welcome. `[inclusion]`
- **Address people as "you" and "your", not "the user" or "the player".** Reserve "we" and "our" for your software or company. `[inclusion]`
- **Define or avoid specialised terms;** plain language also translates better. `[inclusion]`
- **Replace colloquialisms and idioms with plain language;** some have exclusionary origins ("peanut gallery", "grandfathered in"). Examples from talks: "from A to Z" becomes "from beginning to end"; "insanely fast" becomes "ridiculously fast". `[inclusion]` `[talk: The practice of inclusive design, 2021]`
- **Consider humour carefully.** It is subjective, translates badly, and tires people who meet it repeatedly. `[inclusion]`
- **Avoid language that uses a disability as a negative.** Use people-first wording and find out how a specific person or community self-identifies. `[inclusion]`
- Use "they" when gender is unknown and "everyone" instead of "guys". `[talk: The practice of inclusive design, 2021]`

### Gender and identity
- **Avoid unnecessary gender references.** "Subscribers can post recipes to your shared folder" beats "his or her recipes"; it also localises into gendered languages. `[inclusion]`
- **Prefer customisation over fixed gendered avatars or characters.** For a generic person, use a non-gendered figure (SF Symbols has person and figure glyphs). `[inclusion]`
- **If you must collect gender (health, legal), offer options such as nonbinary, self-identify and decline to state,** and consider letting people give pronouns. Most apps don't need it. `[inclusion]`
- **Accept the diversity of names.** Allow hyphens, accents, short and long names; prefer one full-name field; ask for a preferred name. `[talk: The practice of inclusive design, 2021]`

### People, settings, stereotypes
- **Show a range of people, bodies, ages, abilities, activities** (fitness example in the HIG). Avoid stereotyped roles (male doctors, female nurses; villains tied to race or gender). `[inclusion]`
- **Prefer relatable settings;** high affluence can feel out of touch. `[inclusion]`
- **Don't build assumptions into structure.** A "father / mother / child" account model excludes many families; use "family member" and let the account holder add people. `[inclusion]` `[talk: The practice of inclusive design, 2021]`
- **Don't use culture- or capability-specific prompts** (security questions about first car or college subject); use universal ones ("What's your favorite activity?"). `[inclusion]`
- **Don't assume a disability means someone won't want the app.** Each disability is a spectrum; anyone can have temporary or situational ones. `[inclusion]`
- **Diverse examples in screenshots, sample data and marketing** tell people who the app is for. `[talk: The practice of inclusive design, 2021]`
- **Games:** make accessibility settings, subtitles/captions, difficulty accommodations and customisable characters part of the design; see sections 5-7. `[accessibility]` `[inclusion]`

### Process (WWDC25)
- Think in five areas (vision, hearing, motor, speech, cognitive), each a spectrum; about one in seven people has a disability (talk figure). `[talk: Principles of inclusive app design, 2025]`
- **Four practices:** support multiple senses, provide customisation, adopt the Accessibility APIs, track inclusion debt as an ongoing list. Involve people with disabilities ("Nothing about us without us"). `[talk: Principles of inclusive app design, 2025]`
- **Test with settings on:** VoiceOver, Increase Contrast, Reduce Transparency, Reduce Motion, Grayscale; no sound; large text. These can be added to the Accessibility Shortcut and Control Center. `[talk: The practice of inclusive design, 2021]`
- **Audit with Accessibility Inspector,** and declare support with Accessibility Nutrition Labels in App Store Connect. `[accessibility]`

## 11. Localization pointers

- **System frameworks mirror automatically for RTL.** With standard elements and layouts you may need no changes; do the rest below if you fine-tune. `[right-to-left]`
- **Align text to the interface direction; align paragraphs (three or more lines) to their own language.** One- and two-line blocks follow the context direction. Keep every item in a list aligned the same way. `[right-to-left]`
- **Don't reverse digits in a specific number** (541, phone numbers). Do reverse the order of numerals that show progress or counting (ratings, sliders), never the numerals themselves. Hebrew uses Western Arabic numerals; Arabic may use Western or Eastern. `[right-to-left]`
- **Flip progress, slider and back/next controls;** keep controls that mean a real direction ("to the right") pointing that way. Reverse accompanying glyphs for the start and end of a slider. `[right-to-left]`
- **Don't flip photos, illustrations, logos, universal marks (checkmark) or real-world objects (clock);** do flip icons that show text direction or forward/backward motion. Reverse image positions when order is meaningful. `[right-to-left]`
- **SF Symbols supply RTL variants and localized symbols** for Arabic and Hebrew; custom symbols can specify directionality. `[right-to-left]`
- **Visually balance Arabic or Hebrew beside all-caps Latin:** raising the RTL font size by about 2 points often works. `[right-to-left]`
- **Text expansion:** leave room; Thai needs taller lines, Dutch strings run long, Catalan weekday abbreviations are two letters, Arabic weekdays aren't abbreviated. `[talk: Writing for interfaces, 2022]`
- **Use region formats for date, time, money** and keep copy plain, gender-neutral and idiom-free so it translates. `[inclusion]`
- See `layout.md` for layout mirroring and `writing.md` for translatable copy.

## 12. Accessibility acceptance checklist

Run through before calling UI done. Each item is a pass/fail.

1. Text uses text styles (or properly scaled custom type); at the largest accessibility size nothing is clipped, truncated needlessly or overlapping; rows restack. 
2. Body text is not below the platform minimum (iOS 11 pt, macOS 10, tvOS 23, visionOS 12, watchOS 12); defaults are used for primary text.
3. Contrast: text up to 17 pt is at least 4.5:1, 18 pt at least 3:1, bold at least 3:1, in light and dark and with Increase Contrast.
4. No meaning relies on colour alone; status has a shape, icon or word.
5. Every control meets the default size for its platform (iOS/iPadOS/watchOS 44x44 pt, macOS 28x28 pt, tvOS 66x66 pt, visionOS 60x60 pt) or at least the stated minimum in dense contexts, with spacing around it.
6. Every interactive element has a meaningful VoiceOver label; decorative images are hidden; images that matter are described; charts have a summary.
7. Reading order, grouping and headings are right; screen titles are unique; layout changes are announced.
8. Custom controls expose purpose, value, actions and feedback; multi-axis controls have custom actions; direct-touch controls have an alternative.
9. Every gesture has a non-gesture alternative; frequent actions use simple gestures; nothing auto-dismisses on a timer without an explicit alternative.
10. The app works with Voice Control, Switch Control and Full Keyboard Access; system shortcuts aren't overridden.
11. Reduce Motion, Prefer Cross-Fade, Reduce Transparency and Bold Text are honoured; autoplay is controllable; flashing lights respect Dim Flashing Lights.
12. Audio has captions, subtitles, transcripts or audio descriptions as fits; sounds have haptic or visual companions.
13. Copy uses "you", plain language, no idioms or disability-as-insult wording, no needless gender; imagery shows a range of people.
14. RTL and long-string checks pass: mirrored layout, correct numerals, no flipped photos or logos.
15. Tested with accessibility settings on and with sound off and grayscale on.
