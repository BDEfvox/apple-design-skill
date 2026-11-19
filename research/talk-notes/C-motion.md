# Motion, interaction and haptics — notes from Apple design talks

## Designing Fluid Interfaces (WWDC 2018)
URL: https://developer.apple.com/videos/play/wwdc2018/803/
- **Core ideas**
  - Fluidity is felt more than measured: frame rate alone does not make motion feel right, because what is in each frame matters.
  - Latency is the first thing to remove. Look for delays in every interaction, including taps and presses, not only swipes.
  - Interfaces must be redirectable and interruptible. A user should be able to change course mid-gesture or mid-animation.
  - Hint the gesture's direction during the transition, and keep spatial paths symmetric when things leave and re-enter.
  - Behaviour should behave like a conversation between the user and the object, not a prescribed animation curve.
  - Project momentum to find an endpoint, rather than using only the nearest position.
- **Concrete guidance**
  - Taps: highlight on touch-down; confirm the tap on touch-up; add an extra margin around the tap area; dragging out and lifting cancels.
  - Swipes: the drag is recognised after a hysteresis distance, "usually 10 points in iOS". Touch and content track one-to-one.
  - Track the touch history, not just the last position, so motion transfers into the content on release.
  - Avoid `UISwipeGestureRecognizer` for continuous feedback, because it only fires at the end; use touches or recognisers that give position, velocity and pressure.
  - Detect all possible gestures from the start, then cancel the others once intent is clear.
  - Start springs at 100% damping (no overshoot). Use 80% damping only when the gesture has momentum, e.g. a swipe-to-dismiss.
  - Projection: use `UIScrollView.DecelerationRate` with the release velocity to compute the endpoint.
  - Double-tap recognition delays normal taps by "about half a second".
  - Do not use the word "duration" for elastic behaviour: the speaker says it reinforces constant change.
- **Examples Apple used**
  - iPhone X gestures: home swipe, app switching, multitasking pause detection, app-launch icon stretch.
  - Control Center modules growing towards the finger.
  - iOS navigation push and pop, with symmetric paths.
  - Safari closing a tab with a slide.
  - Photos and app switching, with different "mass" for the two.
  - FaceTime picture-in-picture, thrown to a corner using projection.
  - Apple TV focus engine.
  - Music app mini-player: tap versus swipe-dismiss.
- **One short quote** — "It's not that our interfaces should be fluid, it's that we're fluid, and our interfaces need to be able to respond to that."
- **Still current?** Predates Liquid Glass (iOS 26). Superseded: the specific iPhone X gesture visuals, Control Center and Safari examples, and the 2018 damping/response parameter names. Still holds: low latency, redirectable and interruptible gestures, one-to-one tracking, highlight-on-touch-down and confirm-on-lift, projected momentum.

## The Life of a Button (WWDC 2018)
URL: https://developer.apple.com/videos/play/wwdc2018/804/
- **Core ideas**
  - Feedback has three phases: before the touch (perceived affordance), during it (feedforward), and after lift (feedback).
  - A button is an indirect controller: the action happens elsewhere, so label and state must make the result clear.
  - Keep the touch undecided until release: drag-out cancels and drag-back re-arms.
  - Use a fast, instant response for taps. Animate only when the response is continuous, such as 3D Touch.
  - Sound, haptics and visuals must form one experience, and details matter even on a simple button.
  - Try the options on a device; the only way to know whether an animation is right is to test it.
- **Concrete guidance**
  - Highlight a tapped button instantly on touch-down; if you animate it, do it very quickly.
  - Hit area can be larger than the visual size; this matters most for small controls.
  - Use a label for what will happen and a standard iOS button shape when users are unfamiliar with the app.
  - Sound: two clicks, one on press and one on lift, was judged more satisfying than one.
  - Sound building blocks: timbre, frequency (pitch suggests object size), duration (short for frequent actions), loudness (keep UI sounds subtle).
  - Timer sound while processing: "fades in and out every half a minute or so". Notify only at the important moment.
- **Examples Apple used**
  - The talk's toaster app is a fictional sample. Apple's own references are an iPhone X volume-button recording and a Keynote mock-up on device.
- **One short quote** — "Details are designed even if they seem obvious, even if they're as simple as a button."
- **Still current?** Predates Liquid Glass. Superseded: the specific button shapes and colours shown (the red stop button was judged "a little bit too much"). Still holds: feedback across three phases, drag-out cancellation, instant highlight, testing on device, and sound as a system of building blocks.

## Practice Audio Haptic Design (WWDC 2021)
URL: https://developer.apple.com/videos/play/wwdc2021/10278/
- **Core ideas**
  - Design audio and haptics together with visuals, using three principles: causality, harmony and utility.
  - Causality: feedback must be obviously tied to its cause (e.g. a ball hitting a wall).
  - Harmony: haptic, sound and visual should feel and sound like what they show; a small ball should feel small.
  - Utility: do not add feedback just because you can; reserve it for significant moments.
  - Core Haptics has four elements: engine, player, pattern and event. Events are transient or continuous.
  - Test on a real device: the simulator does not produce haptics.
- **Concrete guidance**
  - The example shield animation is "500 milliseconds in duration".
  - Haptic requirement: "physical iPhone 8 or newer".
  - Use `CHHapticAdvancedPatternPlayer` to loop a pattern. The texture `.ahap` file had "only 2 seconds of haptic content", so a basic player stopped; the advanced player's looping fixed this.
  - Use `EventType AudioCustom` in an `.ahap` file to play audio with haptics; adjust volume with `ParameterValue`.
  - The texture pattern is "nearly 100 entries over 2 seconds". The denser "Fine" background image was chosen to match it.
- **Examples Apple used**
  - iOS Flashlight button, for combined visual, sound and haptic feedback.
  - The session's own HapticRicochet sample app (based on HapticBounce).
- **One short quote** — "For feedback to be useful, it must be obvious what caused it."
- **Still current?** Predates Liquid Glass. The Core Haptics concepts and the three principles still hold. The demo assets and the sound-for-haptic conversion are specific to this sample.

## Animate with Springs (WWDC 2023)
URL: https://developer.apple.com/videos/play/wwdc2023/10158/
- **Core ideas**
  - Springs keep position and velocity continuous, including when a gesture hands off with velocity. Ease-in-out and linear curves cannot do this.
  - Different properties can settle at different times, as they would for physical objects.
  - Configure a spring with duration (pacing) and bounce (character), not with mass, stiffness and damping.
  - Retargeting mid-animation keeps the current velocity, so interruptions feel natural.
  - Use the perceptual `duration`, not the spring's settling duration, when timing UI changes.
- **Concrete guidance**
  - Bounce range: "-1.0 to 1.0" in code, shown as -100% to 100%.
  - Bounce 0 is the default when none is specified and is "a great general purpose spring".
  - Bounce "around 15%": a little brisker tail, not very bouncy. "30%": noticeable bounciness.
  - "Be cautious about using values higher than around 0.4" for UI elements.
  - Choose duration first for pacing, then add bounce for character.
  - Presets (`withAnimation` default is a spring): use a preset as is, change its duration, or add relative extra bounce.
  - Custom spring: `.spring` with duration and bounce.
  - Spring model type: `value` and `velocity` methods evaluate the spring at a time.
- **Examples Apple used**
  - A simple toggle knob.
  - A knob dragged on iPad, thrown with velocity.
  - App launch on iOS, where several springs with different start and end times combine.
- **One short quote** — "A spring doesn't need to bounce to make a great animation."
- **Still current?** Predates Liquid Glass. Still holds: duration plus bounce, bounce 0 as default, velocity-preserving retargeting, and the caution about high bounce. The visual examples are the older iOS looks.

## Animate Symbols in Your App (WWDC 2023)
URL: https://developer.apple.com/videos/play/wwdc2023/10258/
- **Core ideas**
  - Symbol effects are a set of universal animations for any symbol, including custom symbols.
  - Each effect has one of four behaviours: discrete (one-off), indefinite (until removed), transition (add or remove from the hierarchy), or content transition (symbol to symbol).
  - Indefinite effects change rendering only; transition effects change the layout.
  - Use the built-in variable value crossfade rather than a custom animation.
  - Use the effect vocabulary for discoverability and consistency across the app.
- **Concrete guidance**
  - Effects: Bounce, Pulse, Variable Color, Scale, Appear, Disappear, Replace.
  - SwiftUI: `.symbolEffect` modifier with `isActive` for indefinite effects; a `value` parameter for discrete ones.
  - UIKit/AppKit: `addSymbolEffect`, `removeSymbolEffect`, `setSymbolImage`. The `animated` parameter applies an effect without animation.
  - Repeat count goes in the `options` parameter (the bounce example bounces twice).
  - Variable Color configuration: `.variableColor.iterative.reversing`; add `scale.up` to combine effects.
  - Disable inheritance with `symbolEffectsRemoved`; `UIControl` and `UIBarButtonItem` have `isSymbolAnimationEnabled`.
  - Transitions: a `symbolEffect` transition type with `.disappear` (as spoken); the talk also names an "Automatic" transition effect.
- **Examples Apple used**
  - Wi-Fi symbol with signal-strength variable value.
  - Play/pause toggle with Replace.
  - Moon hidden/shown with Disappear.
  - UISlider thumb bouncing at track ends.
- **One short quote** — "The effect names are real Swift code."
- **Still current?** Predates Liquid Glass; the SF Symbols 5-era specifics may have changed. Check the SF Symbols 7 talk in the D group. Still holds: four behaviours, indefinite versus transition distinction, and the API naming pattern.

## Enhance Your UI Animations and Transitions (WWDC 2024)
URL: https://developer.apple.com/videos/play/wwdc2024/10145/
- **Core ideas**
  - A zoom transition keeps the same UI elements on screen across navigation, which gives continuity.
  - Zoom transitions are continuously interactive: a user can grab and drag from the start or during the transition.
  - Code must handle a transition starting at any time. Push during a pop, and vice versa, are normal.
  - SwiftUI animations can animate UIKit and AppKit views, and keep continuous velocity through gestures.
  - Maintain velocity: retarget interactive springs, then hand off to a final spring.
- **Concrete guidance**
  - iOS 18 zoom: `navigationTransitionStyle` with the zoom style on the presented view, linked to a source view with the same identifier and namespace.
  - UIKit: specify zoom on the pushed controller and provide the source view. The zoom closure runs on zoom in and out, so capture a stable identifier such as the model object.
  - Callbacks: `viewWillAppear`, `isAppearing`, `didAppear`; an interrupted push becomes a pop; reset temporary transition state in `viewDidAppear` or `viewDidDisappear`.
  - Animate UIKit with a SwiftUI animation (`.interactiveSpring`); `UIView.animate` accepts it.
  - Representables: the `animate` method on the context bridges the SwiftUI transaction's animation to `UIView` changes.
  - The demo was slowed to "half speed". Do not copy its timing.
- **Examples Apple used**
  - A sample friendship-bracelet planner app (Apple-made demo, not a shipping app). Zoom from bracelet preview to editor.
- **One short quote** — "Zoom transitions are continuously interactive, so ensure your code is ready to handle a transition starting at any time!"
- **Still current?** Predates Liquid Glass. Still holds: continuous interactivity, stable identifiers, any-time transition handling, and velocity-preserving retargeting. The zoom demo's visuals and timing are dated.

## Synthesis for a designer agent
- Motion should be continuous in both position and velocity. For anything a user drags or flings, default to a spring so the motion picks up the gesture's velocity.
- Start with no bounce (bounce 0). Add bounce only when the gesture has momentum or the app is meant to feel playful, and keep it consistent across the app.
- Choose duration for pacing first, then bounce for character. Do not describe springs with the old damping and response vocabulary; use the current duration and bounce terms.
- Every animation must accept retargeting: a new touch or tap during a transition should continue from the current velocity, not wait or restart.
- Give every control a three-phase response: an affordance before touch, an instant highlight on touch-down, and a confirmation on lift. Drag-out must cancel.
- Keep touch and content one-to-one during drags, and read continuous data (position, velocity, pressure) rather than only the end-of-gesture result.
- Detect competing gestures in parallel from the first touch. Cancel the losers once intent is clear. Never add timers or delays to taps.
- Predict the endpoint by projecting momentum with the deceleration rate before choosing a snap target, rather than picking the nearest position.
- Keep spatial paths symmetric: an element that leaves one way should return the same way.
- Tie feedback to causes (causality). Pair haptics and sound with a visible change, and reserve them for significant moments (utility).
- Sound is optional. If used, pick timbre, pitch, duration and loudness to match the object and the frequency of the action; keep frequent sounds short and quiet.
- Use SF Symbols effects from their named vocabulary (discrete, indefinite, transition, content transition) instead of hand-made symbol animations.
- Teach gestures by behaviour: show a static animation that matches the gesture, use visual affordances (clipped content, paging dots, grabbers), and explain only gestures used repeatedly.

## Facts that need care
- Hysteresis for a swipe: "usually 10 points in iOS" (2018).
- Spring bounce: code range -1.0 to 1.0, shown as -100% to 100%. Values around 0.4 and above are cautioned against; 15% and 30% are the spoken examples.
- The 2018 damping values (100% for taps, 80% for Music app swipe-dismiss) use the older damping scale, not the 2023 bounce scale. Do not swap them.
- Double-tap delay: "about half a second" (2018).
- Sample haptic animation: "500 milliseconds in duration" (2021). Texture pattern: "only 2 seconds of haptic content" (2021).
- Haptics require "physical iPhone 8 or newer" (2021); the simulator does not produce haptics.
- Loop a haptic pattern with `CHHapticAdvancedPatternPlayer` (2021).
- Symbol effect names: `.variableColor.iterative.reversing`, `scale.up`, `symbolEffectsRemoved`, `isSymbolAnimationEnabled`, `setSymbolImage` (2023).
- Spring default: `withAnimation` is a spring with bounce 0 (2023).
- Zoom transition: `navigationTransitionStyle`, iOS 18 (2024).
- Demo animations in the 2024 talk are "slowed down to half speed"; do not copy their timing.
- Frame rate alone does not make motion smooth; 30 versus 60 fps is a comparison of strobing, not a rule (2018).
