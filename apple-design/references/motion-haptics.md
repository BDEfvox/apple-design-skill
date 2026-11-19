# Motion, Springs, Haptics and Sound

> **Sources:** HIG `motion`, `playing-haptics`, `playing-audio`, `feedback`, `accessibility` (snapshot 19 Nov 2026) ·
> Talks: Designing Fluid Interfaces (2018), The Life of a Button (2018), Practice Audio Haptic Design (2021),
> Animate with Springs (2023), Animate Symbols in Your App (2023), Enhance Your UI Animations and Transitions (2024) ·
> **Live check:** `python3 scripts/hig.py get motion` (also `playing-haptics`, `playing-audio`, `feedback`)

Use this file to decide whether to animate, how an animation should move (spring, velocity, interruption), what replaces motion
for Reduce Motion, and when to add haptics or sound. Web/CSS translation: see `web.md`. Symbol animation detail: see `icons-symbols-imagery.md`.

## Contents
Principles · Fluid interfaces · Springs · Life of a button · Transitions · Symbol animations · Reduce Motion ·
Haptics · Audio-haptic pairing · Sound · Feedback in general · visionOS and watchOS motion · Web translation · Mistakes

## Motion principles

Apple's current stance: motion is for conveying status, feedback and instruction, and it should never overshadow the content. System
components already animate, and adapt to input: Liquid Glass reacts with more emphasis to direct touch and more subtly to a trackpad. `[motion]`

**Rules**
- **Add motion purposefully.** Gratuitous or excessive animation distracts and can make people feel disconnected or physically uncomfortable. `[motion]`
- **Make motion optional.** Never use it as the only way to communicate important information; back it with haptics and audio. `[motion]`
- **Make feedback motion realistic and consistent with the gesture.** If a view slides down to reveal, people don't expect to slide it sideways to dismiss. `[motion]`
- **Keep feedback animation brief and precise.** Brief, exact animation reads as lightweight and often conveys more than a prominent one. `[motion]`
- **In apps, generally avoid motion on frequent UI interactions.** The system already animates standard elements subtly; a custom element that animates every time costs people time. `[motion]`
- **Let people cancel motion.** Don't make them wait for an animation to finish before acting, especially when they see it repeatedly. `[motion]`
- **Prefer system components and their built-in motion** over custom motion where one exists. `[motion]`
- **Treat motion as behavior, not a prescribed curve.** Think of it as a conversation between the person and the object. `[talk: Fluid Interfaces, 2018]`
- **Prototype and test on a device.** The only way to know whether an animation is right is to try it and find what is too little and too much. `[talk: Life of a Button, 2018]`
- Games: aim for a consistent 30 to 60 fps by default on each platform, and let people trade visuals for performance or battery (for example power modes). `[motion]`

## Fluid interfaces (2018 talk; principles still hold, visuals predate Liquid Glass)

| Principle | What to do |
|---|---|
| Response | Remove latency everywhere, not just swipes: taps and presses too. Hunt for timers and delays. |
| Redirect and interrupt | Any gesture or animation can change course mid-flight; thought and gesture run in parallel. Don't make people wait for a transition to end. |
| Spatial consistency | Elements leave and return along symmetric paths (push slides in from the right, back returns right). |
| Hint the direction | Grow the object from its initial toward its final state along the gesture path (Control Center modules grow toward the finger). |
| Lightweight in, amplified out | A short input produces a larger result by transferring the gesture's momentum (scrolling, swipe to Home). |
| Rubber-banding | Soften boundaries and hand-offs: content tracks the finger past the edge with resistance so it never feels frozen; hand-offs between two things use smooth curves, not a hard stop. |
| Smooth frames | Frame rate is not enough; strobing comes from too much change between frames. Motion blur or motion stretching encodes extra movement information. |
| Behavior over animation | Use continuously running behaviors (springs, deceleration), not one-shot timed curves. |

**Rules**
- **Highlight on touch-down; confirm on touch-up.** Add margin around the tap area; dragging out and lifting cancels, dragging back re-arms. `[talk: Fluid Interfaces, 2018]`
- **Recognize a swipe after a small hysteresis distance, "usually 10 points in iOS".** After that, touch and content move one-to-one and keep their relative offset (never snap the drag point to the content's center). `[talk: Fluid Interfaces, 2018]`
- **Track touch history, not the last position,** so velocity transfers into the content on release. `[talk: Fluid Interfaces, 2018]`
- **Use recognizers that report continuous position, velocity and pressure.** Avoid ones that fire only at the end, such as `UISwipeGestureRecognizer`, when you want continuous feedback. `[talk: Fluid Interfaces, 2018]`
- **Detect all candidate gestures from the first touch,** then cancel the losers once intent is clear. Never add timers to taps; a double-tap recognizer delays single taps "about half a second". `[talk: Fluid Interfaces, 2018]`
- **Project momentum to choose the endpoint, not the nearest position.** Take the release velocity and a deceleration rate (`UIScrollView.DecelerationRate`) to compute a hypothetical resting position, pick the endpoint nearest that, then retarget the animation there. Works for position, scale and rotation. `[talk: Fluid Interfaces, 2018]`
- **Detect a pause by acceleration, not a timer** (the iPhone X multitasking pause), because timers feel slow. `[talk: Fluid Interfaces, 2018]`
- **Teach gestures by behavior:** clipped content, paging dots, grabber handles, raising a draggable knob to its own plane, and a discrete animation that matches the gesture (Safari tab slides left on close). Explain in words only a gesture used repeatedly. `[talk: Fluid Interfaces, 2018]`
- **Design interaction and visuals together, and build interactive demos.** `[talk: Fluid Interfaces, 2018]`

## Springs

Springs are Apple's default animation: they keep position and velocity continuous, accept an initial velocity from a gesture, and keep
the current velocity when retargeted mid-flight. Ease-in-out is continuous only from rest and cannot represent an initial velocity;
linear has velocity jumps at both ends, so reserve it for things like a repeating spinner. `[talk: Springs, 2023]`

**Rules**
- **Default to a spring.** In SwiftUI `withAnimation` already starts one. `[talk: Springs, 2023]`
- **Configure with duration and bounce, not mass/stiffness/damping.** Apple adopts these two across its frameworks, including UIKit and Core Animation. `[talk: Springs, 2023]`
- **Pick duration first (pacing), then bounce (character).** `[talk: Springs, 2023]`
- **Use the perceptual `duration`; don't wait for the settling duration** to time user-facing changes (a spring technically never stops). Use SwiftUI's completion handler, which is based on the perceptual duration. `[talk: Springs, 2023]`
- **Let properties settle at different times,** like physical objects; the iOS app-launch animation combines several springs with different start and end times. `[talk: Springs, 2023]`
- **Start with no overshoot.** Add bounce only if the gesture has momentum or the app is meant to feel playful. `[talk: Springs, 2023]` `[talk: Fluid Interfaces, 2018]`
- **Be consistent.** Choose a spring character that matches the app (serious or playful, relaxed or fast) and reuse it. `[talk: Springs, 2023]`

**Specs: bounce (2023 scale)**

| Bounce | Feel and use | Slug |
|---|---|---|
| Range -1.0 to 1.0 in code (shown as -100% to 100%) | Above 0 overshoots (underdamped); 0 is smooth (critically damped); below 0 is "flattened" (overdamped, long flat tail) | Springs, 2023 |
| 0 (default if unspecified) | Smooth, gradual change; "a great general purpose spring" and the most versatile | Springs, 2023 |
| around 15% | Barely bouncy but the tail is a little brisker | Springs, 2023 |
| 30% | Noticeable bounciness | Springs, 2023 |
| above around 0.4 | "Be cautious": likely too exaggerated for a UI element | Springs, 2023 |
| 100% | An undamped cosine that never settles; `duration` equals one period of the oscillation | Springs, 2023 |
| negative | Flatter than bounce 0; suits decaying velocity such as a scroll view | Springs, 2023 |

**How the two vocabularies relate** (the talk gives the relationship, not a conversion table)
- 2018 vocabulary: **damping** (100% = no overshoot, 0% = oscillates forever) and **response** (how quickly the value reaches the target; damping ratio and frequency response are the technical terms). 2023 vocabulary: **bounce** and **duration**. Bounce 0 corresponds to the no-overshoot case. `[talk: Fluid Interfaces, 2018]` `[talk: Springs, 2023]`
- **Do not swap the numbers between scales.** The 2018 values (100% damping for a tap to present Now Playing in Music, 80% damping for a swipe-to-dismiss that carries momentum) are on the damping scale, not bounce. `[talk: Fluid Interfaces, 2018]`
- The 2018 talk avoids the word "duration" for elastic behavior; the 2023 `duration` is a perceptual pacing value, not a fixed end time. `[talk: Fluid Interfaces, 2018]` `[talk: Springs, 2023]`
- Use the 2023 terms in new work. If you must convert, SwiftUI has a `Spring` model type that converts between bounce/duration and mass/stiffness/damping, with `value` and `velocity` methods to evaluate it at a time. `[talk: Springs, 2023]`

**Presets and customization.** The 2023 talk says SwiftUI ships spring presets based on values used in iOS, usable as is, with a changed
duration, or with extra relative bounce. It does not list preset names or numbers in the transcript; check the SwiftUI documentation
for names before writing them. A fully custom spring uses `.spring` with duration and bounce. `[talk: Springs, 2023]`

**Build**
- SwiftUI: `withAnimation` (spring by default); `.spring` with duration and bounce; `.interactiveSpring` for per-event gesture updates. `[talk: Springs, 2023]` `[talk: Zoom, 2024]`
- Gestures: SwiftUI tracks velocity automatically whenever a gesture changes properties, so the release animation inherits it. `[talk: Springs, 2023]`
- Animate UIKit and AppKit views with a SwiftUI animation (iOS 18): `UIView.animate` accepts it, and a representable context has an `animate` method that bridges the transaction's animation. If the transaction isn't animated, the changes run immediately inline. `[talk: Zoom, 2024]`
- Velocity-preserving drag pattern: one `.interactiveSpring` per gesture-change event (each retargets the last), then a final non-interactive spring on release that picks up their velocity. `[talk: Zoom, 2024]`

**Mistakes**
- A fixed `cubic-bezier` ease on a draggable thing, so release jerks to a halt.
- Bounce everywhere, or above about 0.4, on ordinary UI.
- Timing UI off the spring's settling time.
- Disabling interaction while an animation plays.

## The life of a button (2018 talk; shapes are dated, the model holds)

Feedback has three phases. A button is an indirect controller: the result happens elsewhere, so label and state must make the result clear. `[talk: Life of a Button, 2018]`

| Phase | Name | What to do |
|---|---|---|
| Before touch | Perceived affordance | Label says what will happen (a verb phrase such as "make toast", not an ambiguous noun). Use standard iOS button shapes when users will meet the app rarely. Proximity and grouping show what it relates to. |
| During touch | Feedforward | Highlight instantly on touch-down. If you animate, do it very quickly: slow fades or grows feel unresponsive. Hit area may exceed the visual size, mainly for small controls. Keep the touch undecided until lift: drag out cancels, drag back re-arms. |
| After lift | Feedback | Unhighlight at once or with a delay short enough that fast taps are still seen. Show the result on the button and on the thing it controls, and tell as well as show (text plus a state change) so a missed animation isn't a missed message. Offer an exit if the action can be cancelled, as a visually distinct control rather than the same button relabeled. |

**Rules**
- **Reserve animation for continuous responses** such as pressure or 3D Touch; use instant response for taps. `[talk: Life of a Button, 2018]`
- **Don't add a delay to a tap because a double-tap might follow** unless the app truly needs double-tap. `[talk: Life of a Button, 2018]`
- **Sound, haptic and visual should read as one experience.** `[talk: Life of a Button, 2018]`
- Default hit region: 44x44 pt on iOS, iPadOS and watchOS; 60x60 pt in visionOS (other platforms differ); see `accessibility-inclusion.md`. `[accessibility]`

## Transitions

**Zoom (iOS 18).** The tapped cell morphs into the incoming view, keeping the same UI elements on screen across the transition for
continuity. Use it when transitioning from a large cell, not a small row. It is continuously interactive: people can grab and drag from
the start or during the transition. It also works with `fullScreenCover` and sheet presentation, in SwiftUI and UIKit. `[talk: Zoom, 2024]`

**Build**
- SwiftUI: `navigationTransition(.zoom(sourceID:in:))` on the presented view plus `matchedTransitionSource(id:in:)` on the source view; use the same identifier and namespace in both places. `[talk: Zoom, 2024]`
- UIKit: set zoom on the pushed controller and supply the source view. The closure runs on zoom in and out, so capture a stable identifier (the model object), not a view; the source may be reused in a collection view, and the current item can change if the editor allows swiping between items. `[talk: Zoom, 2024]`

**Rules**
- **Be ready for a push or pop to start at any time.** Don't skip `push` because a transition is running; just call it. `[talk: Zoom, 2024]`
- **An interrupted push is never cancelled; it becomes a pop.** The pushed controller always reaches the appeared state, so the full callback cycle runs (`viewWillAppear`, `viewIsAppearing`, `viewDidAppear`). A cancelled pop completes its animation then moves to appearing and appeared. `[talk: Zoom, 2024]`
- **Keep temporary transition state minimal, and reset it in `viewDidAppear` or `viewDidDisappear`,** which are guaranteed at the end. The same holds for the navigation controller delegate methods will/didShow. `[talk: Zoom, 2024]`
- **Prefer SwiftUI for continuously changing UI;** it is better equipped for it than imperative code. `[talk: Zoom, 2024]`
- **Keep navigation paths symmetric** (what slid in from the right goes back out right). `[talk: Fluid Interfaces, 2018]`
- The 2024 demo animations are slowed to half speed: do not copy their timing. `[talk: Zoom, 2024]`
- Matched-geometry-style continuity beyond the zoom API is not covered by these inputs; check developer documentation before relying on it.

## Symbol animations

Detail and rendering modes: see `icons-symbols-imagery.md` (HIG `sf-symbols`, Animations). Consider animated symbols where they make
sense; they need SF Symbols 5 or later. `[motion]`

| Behavior | Effects | Notes |
|---|---|---|
| Discrete (one-off) | Bounce; also Pulse and Variable Color | SwiftUI re-fires when the bound `value` changes |
| Indefinite (until removed) | Pulse, Variable Color, Scale, Appear, Disappear | Change rendering only, never layout |
| Transition | Appear, Disappear | With the SwiftUI `transition` modifier; changes layout; a unique "Automatic" transition picks the most appropriate one |
| Content transition | Replace | Symbol to symbol, such as play/pause; variable value crossfades automatically |

All from `[talk: Symbols, 2023]`.

**Build**
- SwiftUI: `.symbolEffect` modifier (`isActive:` for indefinite effects, `value:` for discrete); `contentTransition` with the `symbolEffect` type for Replace; `transition` with `symbolEffect` for layout-changing appear/disappear. `[talk: Symbols, 2023]`
- UIKit/AppKit: `addSymbolEffect`, `removeSymbolEffect`, `setSymbolImage`; `animated` parameter to apply without animation; repeat count in `options` (the example bounces twice). `[talk: Symbols, 2023]`
- Chaining: `variableColor.iterative.reversing`; combine with `scale.up`. `[talk: Symbols, 2023]`
- Opt out: `symbolEffectsRemoved` (SwiftUI inheritance); `isSymbolAnimationEnabled` on `UIControl` and `UIBarButtonItem`. `UISlider` bounces its images at the track ends by default. `[talk: Symbols, 2023]`
- Use the named effect vocabulary rather than hand-made symbol animation, for consistency.  `[talk: Symbols, 2023]`

## Reduce Motion: what to replace motion with

People prone to dizziness or seizures turn on Reduce Motion. When it is on, reduce automatic and repetitive animation, including
zooming, scaling and peripheral motion. `[accessibility]`

| Instead of | Do this | Slug |
|---|---|---|
| Bouncy springs | Tighten the spring to reduce bounce | accessibility |
| Free-running animation | Track animation directly to the person's gesture | accessibility |
| Z-axis depth changes | Avoid animating depth in z-axis layers | accessibility |
| Slides in x, y or z | Replace the transition with a fade | accessibility |
| Animating into and out of blur | Avoid it | accessibility |
| Fast or blinking effects | Avoid in excess (distraction, dizziness, epileptic episodes) | accessibility |

**Rules**
- **Never let motion carry the only message.** Pair it with text, color, sound and haptics so people can receive feedback however suits them. `[feedback]` `[motion]`
- **Respect autoplay.** Don't autoplay audio or video without controls; consider a global opt-out. `[accessibility]`
- **Respond to the Dim Flashing Lights setting** in video playback. `[accessibility]`
- **Test with Reduce Motion on.** The API name for reading the setting isn't in these inputs; look it up in developer documentation. `[judgment]`

## Haptics

**Use when** a haptic reinforces a discrete cause-and-effect event. **Avoid when** it would play frequently, run long in a normal app, or
carry meaning the visual doesn't. `[playing-haptics]`

**Rules**
- **Use system haptic patterns for their documented meanings.** If the documented meaning doesn't fit, use a generic pattern or build a custom one. `[playing-haptics]`
- **Use haptics consistently:** one pattern, one meaning. The same pattern for failure and for success is confusing. `[playing-haptics]`
- **Complement other feedback.** Match the haptic's intensity and sharpness to the intensity and sharpness of the animation it accompanies; sound can be synchronized too. `[playing-haptics]`
- **Don't overuse them.** The best haptic experience is often one people don't notice but miss when it is off. User-test for balance. `[playing-haptics]`
- **Prefer short haptics for discrete events in apps.** Long haptics dilute meaning (and on Apple Pencil Pro make holding it less pleasant). Long ones suit gameplay flow. `[playing-haptics]`
- **Make haptics optional;** the app must work without them. `[playing-haptics]`
- **Don't disrupt camera, gyroscope or microphone use** with vibration. `[playing-haptics]`
- Standard toggles, sliders and pickers already play haptics on supported iPhone models; prefer them to rebuilding. `[playing-haptics]`

**Platforms: system feedback types**

| Platform | Types | Meaning | Developer entry |
|---|---|---|---|
| iOS | **Notification:** success, warning, error | Outcome of a task (depositing a check, unlocking a vehicle). Success and warning are two pulses, error is four. | `UIFeedbackGenerator` |
| iOS | **Impact:** light, medium, heavy, rigid, soft | Physical metaphor: a tap as a view snaps into place, a thud as heavy objects collide | `UIFeedbackGenerator` |
| iOS | **Selection** | Values of a UI element changing | `UIFeedbackGenerator` |
| macOS (Force Touch trackpad) | **Alignment** | Dragged item aligns (shape to shape, scale to fit, preferred position, scrubber min/max) | `NSHapticFeedbackPerformer` |
| macOS | **Level change** | Movement between discrete pressure levels (fast-forward speed) | `NSHapticFeedbackPerformer` |
| macOS | **Generic** | General feedback when the others don't apply | `NSHapticFeedbackPerformer` |
| watchOS | Notification, Up, Down, Success, Failure, Retry, Start, Stop, Click | Notification: something significant needs attention (same haptic as an arriving notification). Up/Down: an important value crossed a threshold. Retry: failed but retryable. Start/Stop: a user-controlled activity, stop usually follows start. Click: dial-like progress at set increments; overusing it blurs when clicks overlap. | `WKHapticType` |

All from `[playing-haptics]`. watchOS (Series 4 and later) also plays linear haptic detents on the Digital Crown; table views add detents as items scroll in. `[playing-haptics]`

**Custom haptics (Core Haptics).** Two building blocks: **transient** (brief taps, such as the Flashlight button) and **continuous**
(sustained, such as the lasers message effect). Each has **sharpness** (soft, rounded, organic through crisp, precise, mechanical) and
**intensity** (strength). Combine them, and optionally audio, for varied experiences. Games use them most; apps can for richer delight. `[playing-haptics]`

## Audio-haptic pairing (2021 talk)

Three principles for multimodal feedback `[talk: Audio Haptic Design, 2021]`:
1. **Causality.** It must be obvious what caused the feedback (ball hits wall; texture haptic plays only while the textured background shows).
2. **Harmony.** Senses should agree: a small ball feels and sounds small, a large one feels and sounds heavier. A transient-only haptic with a continuous progressive sound felt mismatched until the sound and haptic character were aligned.
3. **Utility.** Reserve feedback for significant moments; adding it "because you can" turns unpleasant.

**Build and facts**
- Core Haptics has four elements: engine (link to the actuator), player (start/stop/pause), pattern (events over time), event (transient or continuous). Patterns are `.ahap` files (Apple Haptic Audio Pattern, JSON). `[talk: Audio Haptic Design, 2021]`
- To play audio with a haptic, use an `.ahap` event of type `AudioCustom` naming the file; adjust volume with `ParameterValue` (AHAP file keys; in Swift, `CHHapticEvent.EventType.audioCustom`). `[talk: Audio Haptic Design, 2021]`
- To loop a pattern (the example texture had only 2 seconds of haptic content), use `CHHapticAdvancedPatternPlayer`; the rest of the code stays the same. Update intensity per frame from speed (ball speed in the example). `[talk: Audio Haptic Design, 2021]`
- Make the visual match the haptic density: a dense haptic pattern (nearly 100 entries over 2 seconds) paired with a finer visual texture. `[talk: Audio Haptic Design, 2021]`
- The sample shield animation is 500 milliseconds long. Treat it as an example, not a standard duration. `[talk: Audio Haptic Design, 2021]`
- **Test on a physical iPhone 8 or newer; the Simulator produces no haptics.** Check the phone isn't silenced and the volume is up. `[talk: Audio Haptic Design, 2021]`
- Pair audio cues with matching haptics for people who can't hear them or have audio off; iOS and iPadOS also offer Music Haptics and Audio graphs. `[accessibility]`

## Sound

**Rules (HIG)**
- **Respect silent mode.** Silenced devices should play only audio people explicitly start (media, alarms, audio/video messaging); drop keyboard clicks, effects, game soundtracks and other audible feedback. `[playing-audio]`
- **Let system volume govern.** Adjust relative levels in your own mix, never the overall volume. Use the system volume view (`MPVolumeView`) with its output-routing control. `[playing-audio]`
- **Allow rerouting** (AirPlay, Bluetooth, car) unless there is a compelling reason not to. `[playing-audio]`
- **Pick the audio category to fit the sound:** `[playing-audio]`

| Category | Use for | Silence switch | Mixes | Background |
|---|---|---|---|---|
| Solo ambient | Non-essential, silences others (game soundtrack) | Responds | No | No |
| Ambient | Non-essential, doesn't silence others | Responds | Yes | No |
| Playback | Essential (audiobook, language learning) | Ignores | Maybe | Yes |
| Record | Recording (voice notes) | Ignores | No | Records |
| Play and record | Messaging, video calls | Ignores | Maybe | Both |

- **Headphones:** audio reroutes without interruption on connect; playback pauses immediately on disconnect. `[playing-audio]`
- **Don't hijack others' audio or controls.** Respond to Control Center and headphone controls only when playing or in a clear audio context; don't repurpose their meaning; custom player controls only for commands the system lacks (custom skip increments). `[playing-audio]`
- **Signal when temporary audio ends** with `notifyOthersOnDeactivation`. Decide per interruption whether to resume (`shouldResume`): resumable (a phone call) versus nonresumable (a new playlist); a media app checks, a game can resume automatically. `[playing-audio]`
- Platform notes: macOS notification sounds mix by default; tvOS plays audio only when people start it (none for alerts or notifications); watchOS uses 64 kbps HE-AAC and a Now Playing view; iOS/iPadOS short sounds go through system sound services (Audio Services). `[playing-audio]`
- **Never communicate important information by sound alone,** on any platform. Provide captions, transcripts and visual cues. `[playing-audio]` `[accessibility]`

**visionOS** `[playing-audio]`
- Prefer playing sound; an app without it, especially in an immersive moment, can feel lifeless or broken.
- Give custom UI elements custom sounds; system elements already sound to help people find them.
- Use Spatial Audio: ambient audio (pervasive) plus audio sources (from a specific object). Window audio stays with the window as it moves. Tracked sound follows an object; fixed sound is as if pointed at the wearer (Mindfulness uses fixed).
- Vary repeated sounds by randomizing pitch and volume in playback instead of authoring more files (as the system keyboard does).

**Designing UI sounds (2018 talk)** `[talk: Life of a Button, 2018]`
- Sound is optional; often the right answer is none. Decide from the app category, the user's expectations and the context.
- Real-world analogs give meaning but need not be copied one to one.
- A press-and-lift pair of clicks was judged more satisfying than a single click.
- Four building blocks: **timbre** (friendly, not harsh or metallic), **frequency** (pitch suggests object size), **duration** (short and subtle for frequent actions; longer is acceptable for rare ones), **loudness** (keep UI sound subtle; reserve loud for ringtones and alarms).
- Don't loop a continuous sound for a long process; notify only at the important moment (a quiet timer that fades in and out about every half minute was the alternative considered). Listen to all the app's sounds together as one voice.

## Feedback in general

Match the delivery to the significance: passive status near the item it describes, alerts only for critical and ideally actionable
information, a warning before unexpected and irreversible data loss (not before expected loss such as Finder trash), confirmation only
for significant tasks (Apple Pay), and an explanation when a command can't be carried out. `[feedback]`
In watchOS, avoid an indeterminate progress indicator; reassure people they'll be notified when the work finishes. `[feedback]`

## Platform motion notes

- **visionOS:** avoid motion at the edges of the field of view; for large moving objects raise translucency or lower contrast; fade out and back in to relocate rather than slide; avoid rotating a virtual world (use instantaneous direction changes during a quick fade-out); give a stationary frame of reference; avoid sustained oscillation, and especially around 0.2 Hz; keep a moved window fairly small. Motion plus depth gives essential feedback when looking at interactive elements. `[motion]`
- **watchOS:** SwiftUI is the way to animate; layout and appearance animations include built-in easing at start and end that you cannot turn off or customize. `[motion]`
- **iOS, iPadOS, macOS, tvOS:** no extra motion rules beyond the above. `[motion]`

## Web translation

Springs have no direct CSS equivalent. Approximate with the `linear()` easing function or a small JS spring, keep gestures
interruptible and velocity-preserving, honor `prefers-reduced-motion` with fades, and treat navigator vibration as optional.
Concrete tokens and code live in `web.md`. `[judgment]`

## Common mistakes in generated UIs
- Fixed-duration ease curves on everything; no interruption; no velocity hand-off.
- Bounce and parallax as decoration; motion on every hover and every list reflow.
- No Reduce Motion path, or one that only shortens the same movement instead of fading.
- Haptics or sound on every tap; the same haptic for success and error; sound as the only signal.
- Tap feedback after lift-off or after an animation, instead of highlighting at touch-down.
- Elements that leave one way and return another; hard stops at scroll edges instead of rubber-banding.
