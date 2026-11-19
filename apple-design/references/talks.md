# Apple design talks: index and takeaways

> **Sources:** WWDC and Apple talk transcripts, 2016–2026 (no HIG pages; snapshot 19 Nov 2026) · Talks: 65 covered by the notes, grouped by theme ·
> **Live check:** open the talk URL; for current HIG rules use `python3 scripts/hig.py get <slug>`

Index of the Apple design talks behind this skill. Use it to find the talk behind a rule, or for a quick takeaway. Rules live in the topic files; this file says where they came from and what each talk adds. Talk takeaways are Apple's words paraphrased. Where a talk's visuals predate Liquid Glass, the entry says so.

## If you only read five talks

1. **Meet Liquid Glass** (2025) — the glass layer rules: functional layer only, no glass on glass, tint only for primary actions.
2. **Get to know the new design system** (2025) — concentric shapes, capsule and fixed radii, one scroll edge effect per view.
3. **Principles of great design** (2026) — the eight principles, and agency: undo, confirm destructive actions, interrupt only before a big mistake.
4. **Communicate your brand identity on iOS** (2026) — brand lives in the content layer; the bars stay native.
5. **Animate with Springs** (2023) — duration sets pacing, bounce sets character; start at bounce 0.

## Recurring ideas across Apple's talks

- **Glass belongs to the control layer, not the content.** Bars, toolbars and floating controls take glass; lists, tables and cards stay un-glassed. Never stack glass on glass. (Meet Liquid Glass 2025; Get to know the new design system 2025)
- **Nested shapes are concentric.** Use a capsule for standalone controls and a concentric shape or `containerConcentric` for nested ones. (Get to know the new design system 2025; Modernize AppKit 2026)
- **Remove custom bar backgrounds; express hierarchy with layout, grouping and one tinted primary action.** (Build a UIKit app 2025; Get to know the new design system 2025)
- **Start from system components and customise only where the component is central to the brand or function.** (Communicate your brand identity 2026; Build a SwiftUI app 2025)
- **Design for any size, not the screen.** Use size classes, keep resizing non-destructive, and read reserved regions instead of hard-coding them. (Elevate the design of your iPad app 2025; Modernize your UIKit app 2026; Design for iPhone Duo 2026)
- **Keep primary features visible.** Don't hide features in a hamburger menu or an unlabelled icon; menus are static, ordered by frequency, and never hide their items. (Discoverable Design 2021; Elevate the design of your iPad app 2025)
- **Tabs reflect the top level of the hierarchy.** Label them concretely, keep the count low, avoid a catch-all Home tab, and never switch tabs automatically. (Explore navigation design for iOS 2022; Design intuitive search experiences 2026)
- **Every action gets feedback in three phases:** affordance before the touch, instant highlight on touch-down, confirmation on lift. Dragging out cancels. (The Life of a Button 2018; Designing Fluid Interfaces 2018)
- **Motion stays continuous and interruptible.** Retarget with the current velocity, project momentum before choosing a snap point, and keep spatial paths symmetric. (Designing Fluid Interfaces 2018; Enhance Your UI Animations 2024)
- **Say what a control does.** Label actions and feedback controls with their consequence ("Suggest" over "like"); name tabs and buttons with the action. (Discoverable Design 2021; Writing for Interfaces 2022)
- **Give people agency.** Offer undo, confirm destructive actions, let people rearrange or hide controls and correct personalised content. (Principles of great design 2026)
- **Never rely on colour alone.** Pair colour with a shape, symbol or word; honour the system accessibility settings and mirror them as the defaults in-app. (Visual Design and Accessibility 2019; Make your app visually accessible 2020)
- **Attention is scarce.** Notifications, widgets, Live Activities, snippets and tips each have to earn their place, and each surface gets one job. (Designing Notifications 2018; Design interactive snippets 2025)
- **Design for the environment, and let the app adapt to the person.** (Principles of inclusive app design 2025; Design considerations for vision and motion 2023)

---

## Principles and process

**Iterative UI Design** · 2016 · https://developer.apple.com/videos/play/wwdc2016/805/
- Define the app before its screens: keep only the features that serve the audience's goals and the app's goals. Business goals are not design goals.
- Generate many alternatives (layout, density, spacing, type, imagery, navigation) and judge them against explicit criteria, not taste. Superseded: the 375 by 667 point artboard, flat 1-point rows and the shopping-cart flow are iPhone-era specifics.

**Essential Design Principles** · 2017 · https://developer.apple.com/videos/play/wwdc2017/802/
- Each screen is a wayfinding system: where am I, where can I go, what is there, how do I get out. Every action needs some confirmation.
- Progressive disclosure hides the less-used options; the 80/20 split is a rule of thumb, not a threshold. Superseded: the hamburger look, flat toolbars and older tab bar and navigation bar styles.

**Love at First Launch** · 2017 · https://developer.apple.com/videos/play/wwdc2017/816/
- Lead with content, not registration. Ask for permissions only when a feature needs them, and after the user sees the value.
- Teach by doing rather than with upfront instruction. The talk gives no visual specifics; its third-party screens are dated.

**The Qualities of Great Design** · 2018 · https://developer.apple.com/videos/play/wwdc2018/801/
- Quality is earned through time, care and testing with real people in context. Prototyping beats assumptions, and designing for many people means knowing your blind spots.
- Four aspirations: simple, stunning, timeless, and a positive impact on people's lives. Nothing visual is specified.

**Intentional Design** · 2018 · https://developer.apple.com/videos/play/wwdc2018/802/
- Intent is a focus on the person you serve, not a style. Dig past the surface need to the real problem, and question why things must be the way they are.
- Name tabs as directly as possible; a vague "Home" hides what the app does. Superseded: the tab bar look and Home icon shown.

**Discoverable Design** · 2021 · https://developer.apple.com/videos/play/wwdc2021/10126/
- A screen should show what it can do before anyone touches it. Hidden menus lower discoverability: testers did not know what a hamburger menu held.
- Explicit feedback controls must state their consequence: "Suggest" is clearer than "like". Superseded: the tab bar and navigation bar looks.

**Design foundations from idea to interface** · 2025 · https://developer.apple.com/videos/play/wwdc2025/359/
- Write down everything the app does, then remove and rename until the purpose is clear. Tabs are for navigation; actions belong near the content or in a toolbar.
- Build hierarchy with system text styles, semantic colours and one accent colour, used on buttons, controls and selection. Superseded: the tab bar and toolbar pictures predate the Liquid Glass look.

**Create UI prototypes using agents in Xcode** · 2026 · https://developer.apple.com/videos/play/wwdc2026/227/
- Agents are collaborators, not designers. Ask for many named variations, recombine the best, and specify features, mood and edge cases such as empty states and unbounded lists.
- Tune motion in a tuning panel with spring parameters (stiffness, damping, mass), one phase at a time, instead of guessing values.

**Principles of great design** · 2026 · https://developer.apple.com/videos/play/wwdc2026/250/
- Eight principles: purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, delight. No formula combines them, and leaning on one can cost another.
- Simplicity is not minimalism: hiding everything in one place is not simple. Ask personal data only at the right moment, with context.

## Liquid Glass and the 2025–2026 system

**Elevate the design of your iPad app** · 2025 · https://developer.apple.com/videos/play/wwdc2025/208/
- Start with a tab bar if unsure: it can morph into a sidebar and back. Resizing must not permanently change the layout; give every window a unique, descriptive name.
- Order menu items by frequency, group them, and dim inactive items rather than hiding them. The iPadOS 26 window handle and controls are not revisited in 2026.

**Meet Liquid Glass** · 2025 · https://developer.apple.com/videos/play/wwdc2025/219/
- Liquid Glass belongs to the functional layer above content, not the content. No glass on glass; tint only the primary action.
- Two variants, Regular (default, works anywhere) and Clear, never mixed. Use Clear only over media-rich content, where a dimming layer will not hurt the content and the content above is bold and bright.

**Build a UIKit app with the new design** · 2025 · https://developer.apple.com/videos/play/wwdc2025/284/
- Recompile with the Xcode 26 SDK and much of the look arrives free. Setting `UIBarAppearance` or a bar `backgroundColor` interferes with the glass; remove it.
- Build custom glass only for special cases: a `UIVisualEffectView` with a `UIGlassEffect`, grouped in a `UIGlassContainerEffect`. Remove glass by setting the effect to nil, not by changing alpha.

**Build a SwiftUI app with the new design** · 2025 · https://developer.apple.com/videos/play/wwdc2025/323/
- Most of the gain is automatic; the APIs refine it. Group related glass in a container so it samples consistently, and use spacers to split toolbar items by meaning.
- Icons go monochrome, and tint means meaning, not decoration. Bordered buttons are capsule-shaped by default; macOS mini, small and medium controls keep rounded rectangles.

**Get to know the new design system** · 2025 · https://developer.apple.com/videos/play/wwdc2025/356/
- Three shape types: fixed radius, capsule (radius is half the container height), and concentric (parent radius minus padding). Use a capsule with extra margin near phone edges.
- One scroll edge effect per view: soft by default on iOS and iPadOS, hard mostly on macOS. Refined since: the UIKit `.automatic` edge style no longer switches soft and hard (2026 UIKit talk).

**Design with SwiftUI** · Meet with Apple #270 · year not stated (after June 2025, by its Liquid Glass references) · https://developer.apple.com/videos/play/meet-with-apple/270/
- Plan structure before visuals: group into sections, keep the top-level sections few, then pick navigation. Keep the tab bar and toolbar native; customising them removes built-in animation and accessibility.
- Toolbar: the primary action on the trailing side, back navigation, few visible actions, and the rest in the more menu. Use the prominent style for one action per screen. Superseded: the flat top-bar description and the solid-background advice (WWDC26 251 reverses it).

**Communicate your brand identity on iOS** · 2026 · https://developer.apple.com/videos/play/wwdc2026/251/
- Two layers: the UI layer (navigation and actions, floating) and the content layer, where brand belongs. Colour sits in the content, used sparingly for meaning; move it into the scroll view rather than a solid toolbar.
- Keep system fonts (SF Pro, SF Compact, SF Mono, New York). Custom fonts must be built and tested for Dynamic Type. Superseded: any solid-colour toolbar approach from before iOS 26.

**What's new in SwiftUI** · 2026 · https://developer.apple.com/videos/play/wwdc2026/269/
- Recompiled apps gain the iOS 27 Liquid Glass look with no code change. Set toolbar priorities so important items stay visible when resizing; move the rest to an overflow menu.
- Menus hide icons by default on iPadOS and macOS; use `labelStyle` with titleAndIcon where an icon matters. Superseded: the 2025 guidance on menu icons. `toolbarMinimizationBehavior` set to onScrollDown minimises the navigation bar (the talk says "toolbarMinimizeBehavior"; the documented name is `toolbarMinimizationBehavior(_:for:)`).

**Modernize your UIKit app** · 2026 · https://developer.apple.com/videos/play/wwdc2026/278/
- Layout follows the available size. Stop checking the user interface idiom for layout, use size classes instead of orientation checks, and assume iPhone apps can be resized in iOS 27.
- The scene lifecycle is required to launch. Superseded: main-screen references, idiom and orientation layout checks, and the belief that `UIRequiresFullscreen` opts out of resizing (it enables discrete resizing).

**Modernize your AppKit app** · 2026 · https://developer.apple.com/videos/play/wwdc2026/289/
- Prioritise user intent over tracking loops: observe selection and use control events and gesture recognisers instead of overriding `mouseDown`. Keyboard navigation is a first-class path.
- For concentric corners, use `cornerConfiguration` with `containerConcentric`, and `uniformCorners` for equal radii. Superseded: the macOS 26 defaults. Automatic scroll edge style now resolves to hard with free-floating text, and sidebar selection uses semi-bold.

## Motion, interaction and haptics

**Designing Fluid Interfaces** · 2018 · https://developer.apple.com/videos/play/wwdc2018/803/
- Remove latency everywhere, including taps and presses. Keep interfaces redirectable and interruptible, one-to-one with the touch, and track touch history so motion carries into content on release.
- Project momentum with the scroll deceleration rate to find the endpoint before snapping. Superseded: the iPhone X gesture visuals and the 2018 damping parameter names; use the duration and bounce terms instead.

**The Life of a Button** · 2018 · https://developer.apple.com/videos/play/wwdc2018/804/
- Give three-phase feedback: a perceived affordance before touch, feedforward during it, feedback after lift. Highlight a tapped button instantly on touch-down; animate only continuous responses such as 3D Touch.
- The hit area can be larger than the visual size, which matters most for small controls. Two clicks (press and lift) sounded more satisfying than one. Superseded: the button shapes and colours shown.

**Practice Audio Haptic Design** · 2021 · https://developer.apple.com/videos/play/wwdc2021/10278/
- Design audio and haptics with visuals under three principles: causality (feedback is obviously tied to its cause), harmony (it feels and sounds like what it shows), utility (reserve it for significant moments).
- Haptics need a physical iPhone 8 or newer; the simulator produces none. Core Haptics has four elements (engine, player, pattern, event); loop a pattern with `CHHapticAdvancedPatternPlayer`.

**Animate with Springs** · 2023 · https://developer.apple.com/videos/play/wwdc2023/10158/
- Configure springs with duration (pacing) and bounce (character), not mass, stiffness and damping. Choose duration first, then add bounce. Bounce 0 is the general-purpose default.
- Code bounce runs from -1.0 to 1.0 (shown as -100% to 100%). Bounce around 15% is a little brisker; 30% is noticeably bouncy; be cautious above around 0.4 for UI. Retargeting keeps velocity.

**Animate Symbols in Your App** · 2023 · https://developer.apple.com/videos/play/wwdc2023/10258/
- Symbol effects fall into four behaviours: discrete (one-off), indefinite (until removed), transition (adds or removes from the hierarchy) and content transition (symbol to symbol). Indefinite effects change rendering only; transitions change layout.
- In SwiftUI, `symbolEffect` takes `isActive` for indefinite effects and `value` for discrete ones. Superseded: the SF Symbols 5-era specifics; check SF Symbols 7 (2025).

**Enhance Your UI Animations and Transitions** · 2024 · https://developer.apple.com/videos/play/wwdc2024/10145/
- Zoom transitions are continuously interactive. Handle a transition starting at any time (a push during a pop is normal) and keep velocity through retargeting. Use stable identifiers, such as the model object, for zoom sources.
- The iOS 18 zoom uses `navigationTransition(.zoom(sourceID:in:))` with `matchedTransitionSource`. The demo was slowed to half speed: do not copy its timing. Superseded: the demo's visuals and timing.

## Typography, symbols and icons

**How to Pick a Custom Font** · 2017 · https://developer.apple.com/videos/play/wwdc2017/815/
- Choose a face by its intended use and the impression wanted. Text faces stay readable when small (lower contrast, sturdier strokes, looser spacing); display faces take high contrast and tight spacing.
- Pair fonts by typographic contrast and start with two typefaces. Avoid extremes of weight or style in text.

**Introducing SF Symbols** · 2019 · https://developer.apple.com/videos/play/wwdc2019/206/
- Size symbols by typographic point size, not by frame. A symbol at 28 points is not 28 × 28 points. Let it take its natural size; centre-align by default and baseline-align two-line labels.
- Symbols have no intrinsic colour: they render in the tint colour. Avoid caching or rasterising them. Superseded: the 2019 symbol count and the iOS 13 look; later releases, including SF Symbols 7, replace them.

**What's New in iOS Design** · 2019 · https://developer.apple.com/videos/play/wwdc2019/808/
- Support Dark Mode by dimming the lights, not inverting everything. Use semantic colours and label levels (primary to quaternary); use vibrancy over materials, not solid colours.
- Dynamic tint variants need a contrast ratio of 4.5 to 1 or higher between Light and Dark. A modal is for switching modes; every object gets a contextual menu. Superseded: the flat four-material set, the large-title bar with no background, and card-style sheets.

**The details of UI typography** · 2020 · https://developer.apple.com/videos/play/wwdc2020/10175/
- Use text styles for hierarchy and Dynamic Type; override them only in exceptional cases. Leading comes from text styles, not hand-set values. Tracking is added space between glyphs, not kerning, and is size-specific.
- SF Pro moves from Text to Display between 17 and 28 points. Leading: tight is minus two points, loose is plus two points on iOS and macOS. Superseded: the old hard 20-point Text/Display break and pre-talk tracking values.

**Meet the expanded San Francisco font family** · 2022 · https://developer.apple.com/videos/play/wwdc2022/110381/
- Width is an SF Pro axis alongside weight and optical size. Contrast in both width and weight makes a stronger hierarchy than either alone.
- Narrow widths save room in headlines, but Compressed can be too tight for long text. SF Pro covers Latin, Greek and Cyrillic; plan a fallback for other scripts.

**Say hello to the new look of app icons** · 2025 · https://developer.apple.com/videos/play/wwdc2025/220/
- Keep foregrounds flat and frontal. Remove baked-in drop shadows, bevels and static effects; the material supplies light and depth. Avoid realistic 3D perspectives that compete with it.
- Use softer light-to-dark and colour backgrounds, and the System Light and System Dark gradients instead of pure white or black. Avoid sharp edges and thin lines; use bolder strokes for layers that receive the material.

**What's new in SF Symbols 7** · 2025 · https://developer.apple.com/videos/play/wwdc2025/337/
- Draw animates a symbol along its paths, like handwriting; variable draw shows progress. A symbol uses variable colour or variable draw at render time, not both. Use these for progress and state, not decoration.
- Custom symbols need guide points: at least two per path (open circle at the start, closed circle at the end). Annotate the regular weight; the system interpolates the rest. Adaptive end caps work only on single-direction symbols.

**Create icons with Icon Composer** · 2025 · https://developer.apple.com/videos/play/wwdc2025/361/
- Export flat, opaque layers and add shadow, blur, specular and translucency inside Icon Composer. Layer by Z-depth: the bottom is the background. Put each colour in its own layer so variants are one fill change away.
- Canvas: 1024 pixels for iPhone, iPad and Mac; 1088 pixels for Watch. Never export the rounded-rectangle or circle mask. Groups: one by default, up to four. Appearance names changed during the talk (six named, later default, dark and mono); check the tool.

## Navigation and platforms

**Adopt the new look of macOS** · 2020 · https://developer.apple.com/videos/play/wwdc2020/10104/
- Build structure first: a split view controller for a full-height sidebar, content under the title bar, then toolbar and controls. Draw with named system colours; a custom accent shows only when the user picks multicolour.
- Use `toolbarStyle` deliberately; set `NSSearchToolbarItem`'s `searchField` property, not `view`. Superseded: Big Sur toolbar materials, bordered controls and sidebar icon styling.

**Design with iOS pickers, menus and actions** · 2020 · https://developer.apple.com/videos/play/wwdc2020/10205/
- Menus suit non-destructive choices and serve four jobs: disambiguation, navigation, selection (with checkmarks) and secondary actions. Keep primary actions visible; hiding every action behind "more" is discouraged.
- Destructive actions need friction: confirm in an action sheet, with the confirm button away from the delete action. A menu on any button needs no cancel item. Superseded: the 2020 menu and wheel-picker looks.

**Designed for iPad** · 2020 · https://developer.apple.com/videos/play/wwdc2020/10206/
- iPad is its own platform. Flatten navigation, use empty space for content or a sidebar, and support every input: touch, keyboard shortcuts, pointer and Scribble.
- Sidebar only in regular width; use a tab bar or table rows in compact width. Mirror the top-level sidebar destinations on the tab bar, and never mix sidebar and tab bar in one view. Superseded: the iPadOS 14 sidebar and toolbar placements.

**Explore navigation design for iOS** · 2022 · https://developer.apple.com/videos/play/wwdc2022/10001/
- Tabs reflect the top level of the hierarchy. Balance features across tabs, avoid a catch-all "Home" tab, and never switch tabs automatically.
- Push for drilling into hierarchy and frequent switching; use a modal for a self-contained task; limit modals over modals. Put Cancel on the left and a bold, concise preferred action on the right, inactive until required fields are filled. Superseded: the bottom-anchored tab and navigation bar looks.

**Design and build apps for watchOS 10** · 2023 · https://developer.apple.com/videos/play/wwdc2023/10138/
- Design for a few seconds of attention, starting from the information most relevant when the wearer raises their wrist. The Digital Crown is the way into and through apps; anchor interactions to it and back them with touch.
- Choose one navigation structure: `NavigationSplitView` for source list and detail, `TabView` for a few vertical pages, `NavigationStack` for a hierarchy. Dial views allow up to four corner controls. Superseded: the 2023 materials, gradients and blur transitions.

**Elevate your tab and sidebar experience in iPadOS** · 2024 · https://developer.apple.com/videos/play/wwdc2024/10147/
- Tabs are the top-level sections; a sidebar can surface more sections of the same hierarchy. Let people show, hide and reorder tabs; customisation persists. Keep tabs consistent between iPhone and iPad.
- Tab bars prefer filled glyphs and sidebars outlined glyphs. Superseded: the iPadOS 18 layout visuals; check the current tab bar look.

**Strike a pose with adaptive layouts on iPhone Duo** · Tech Talks · 2026 · https://developer.apple.com/videos/play/tech-talks/111463/
- Adapt by reserved regions, not by pose. The hinge and cameras are reserved regions, queried with `reservedRegions(kind:…)`; by default only active regions return. Treat them like window controls on iPadOS.
- Pick the arrangement by pose and size: split for main-detail, overlay for foreground and background. Continuous content (articles, feeds, lists) adapts by scrolling rather than displacing. Verify against Duo documentation before shipping.

**Design for iPhone Duo** · Tech Talks · 2026 · https://developer.apple.com/videos/play/tech-talks/111466/
- Design for size classes, not poses: the outer display is compact width, the inner display regular width. Do not tie functionality to a pose; a tabletop layout needs the same controls and hierarchy.
- Build with layout margins and horizontal safe area insets; avoid fixed widths, breakpoints and screen-specific metrics. Sheets, alerts, menus and toolbar buttons avoid the fold automatically, so use the system components.

**Design intuitive search experiences** · 2026 · https://developer.apple.com/videos/play/wwdc2026/292/
- Put search in the bottom toolbar when it is a primary action; it rises over the keyboard for reach. Use a dedicated Search tab for global search in tabbed apps.
- Show recent searches inline when focused on iOS, and let people remove them. Use a scope bar for light filtering and tokens for narrowing, paired with visible filters. Empty results use a content unavailable view that shows the current search text.

## Writing

**Writing Great Alerts** · 2017 · https://developer.apple.com/videos/play/wwdc2017/813/
- Alerts are disruptive: use them to correct errors, request access to personal data or announce major updates. Prevent problems instead, by stating rules on the main screen and blocking invalid input.
- Structure: a title stating the point in one sentence or less, a message with the cause, and actions that are easy to understand. Never expose error codes. Superseded: the sample alerts and their button wording.

**Writing for Interfaces** · 2022 · https://developer.apple.com/videos/play/wwdc2022/10037/
- Bring writing in early, and use PACE: Purpose, Anticipation, Context, Empathy. Put the most important thing on each screen first, and cut what does not serve it.
- Label destructive alert buttons with the action ("Cancel Subscription" / "Keep Subscription") rather than Yes and No. Empty states say what will appear there and how. Let text grow. Superseded: screen layouts and button placements that predate Liquid Glass.

**Add personality to your app through UX writing** · 2024 · https://developer.apple.com/videos/play/wwdc2024/10140/
- Voice stays constant; tone adapts to the moment. Define voice by imagining the app as a person, listing adjectives, grouping them, and keeping the key attributes.
- Use exclamation marks only where the moment earns them. In a health alert, give the data (value, time, duration) in one sentence. For problems, be direct, then give the single action in plain words.

**Make a big impact with small writing changes** · 2025 · https://developer.apple.com/videos/play/wwdc2025/404/
- Remove filler: adverbs and adjectives that add nothing, interjections and pleasantries. "Simply" and "quickly" can be wrong for the person's situation. Say each thing once.
- Lead with the reason, then the instruction. Keep a word list so one thing has one name, and use the same button name for the same action, such as "Next".

**Craft clear names for features and labels** · 2026 · https://developer.apple.com/videos/play/wwdc2026/290/
- A name should belong at every level, set expectations, and work across languages, markets and platforms. Trademarks and regulation can override these; payment contexts need clarity before brand.
- Prefer a verb for something the person does: "Enhance Dialogue" over "Enhance Playback". Test a candidate by putting it in a natural sentence and saying it aloud.

## Accessibility and inclusion

**Visual Design and Accessibility** · 2019 · https://developer.apple.com/videos/play/wwdc2019/244/
- If text can grow, let it grow; do not truncate it. Make as much text dynamic as possible, use as much width as possible, and scale glyphs next to text.
- Never use colour as the only signal: add a shape or symbol. Respect Reduce Motion and let people control autoplaying video. Superseded: the iOS 13 settings paths, the eleven-style count for that release, and the Settings and App Store visuals.

**Make your app visually accessible** · 2020 · https://developer.apple.com/videos/play/wwdc2020/10020/
- Use colour and shape together. Contrast: 4.5 to 1 is generally the lowest acceptable ratio for most cases. System colours adapt to Increase Contrast; custom colours need a high-contrast alternative.
- Set a label's line count to zero so it wraps. Honour Bold Text, Reduce Motion and Reduce Transparency. Superseded: the Button Shapes look and the tab and navigation bar appearances. Reduce Transparency guidance must be rechecked against Liquid Glass materials.

**The practice of inclusive design** · 2021 · https://developer.apple.com/videos/play/wwdc2021/10275/
- Use "they" when a person's gender is unknown and "everyone" rather than "guys". Avoid stereotypes in language and feature structure: a family may not be two parents.
- Aim for at least 4.5:1 contrast when Increase Contrast is on. Swap colour-only dots for a glyph, since colour blindness affects almost 5% of people. Reverse colour meanings where the culture requires it. Superseded: the pre-Liquid Glass glyph and screen examples.

**Principles of inclusive app design** · 2025 · https://developer.apple.com/videos/play/wwdc2025/316/
- Disability depends a lot on the environment: the "inclusion gap" is where abilities and expectations do not match. Think in five areas (vision, hearing, motor, speech, cognitive), each a spectrum.
- Four practices: support multiple senses, provide customisation, adopt Accessibility APIs, and track inclusion debt. Larger Text makes text up to three times larger, with layout adjustments.

**Refine accessibility for custom controls** · 2026 · https://developer.apple.com/videos/play/wwdc2026/220/
- Every custom control exposes four things to assistive technology: purpose, value, actions and feedback. Standard controls convey cues by shape and position; put that information into the code.
- Use the adjustable trait for single-axis controls and custom actions for more than one axis. Announce a value only when it has changed and at least .3 seconds have passed (as spoken). Offer custom actions alongside direct touch.

## Spatial design (visionOS)

**Principles of spatial design** · 2023 · https://developer.apple.com/videos/play/wwdc2023/10072/
- Design with points, and windows stay legible at any distance. Put the most important content in the centre of the field of view, and prefer landscape layouts.
- Start in a window in the Shared Space; move to a Full Space only when the experience needs the room. Use depth and scale for hierarchy, and keep text flat. Pre-Liquid Glass window-bar and material visuals: verify.

**Design for spatial input** · 2023 · https://developer.apple.com/videos/play/wwdc2023/10073/
- Eyes are the primary targeting mechanism; hands select, typically with a pinch and a relaxed arm. Keep main content in the centre of the field of view, and edges for secondary actions. Keep interactive content at one depth.
- The minimum target area is 60 points ("the minimum area that your element needs for eye target is 60 points"); size and spacing can add up to it. Give every interactive element a hover effect. Holding hands in the air causes fatigue.

**Design for spatial user interfaces** · 2023 · https://developer.apple.com/videos/play/wwdc2023/10076/
- Use the system components. Glass is the window material: avoid solid opaque windows, and use vibrancy and system colours because the backdrop keeps changing.
- Standard button 44 points, with at least 8 points of empty space; stacked standard buttons at least 16 points apart; mini button 28 points. Corner rule: inner radius plus padding equals outer radius, with continuous corners. Ornaments overlap the window's bottom edge by 20 points. Pre-Liquid Glass styling: verify.

**Design considerations for vision and motion** · 2023 · https://developer.apple.com/videos/play/wwdc2023/10078/
- Depth cues must agree; conflicting cues cause double vision and fatigue. Prefer world-locked content. Use head-locked views only when necessary: small, near the centre of the line of sight and farther away.
- Avoid sustained oscillation, especially around 0.2 Hz (one oscillation every 5 seconds). If unavoidable, keep amplitude low and content semitransparent, and always offer an oscillation-free alternative through Reduce Motion.

**Design great visionOS apps** · 2024 · https://developer.apple.com/videos/play/wwdc2024/10086/
- Find the app's key moment: one feature that only works spatially. Prototype early; a 2D idea may need to become 3D to feel right.
- Interactive elements need at least 60 points of space for tap targets. Give every interactive element with a detail view a hover effect; data meant to be read does not get one. Use glass rather than solid backgrounds, and brand colour in small moments.

## Charts, system experiences and AI

**Designing Notifications** · 2018 · https://developer.apple.com/videos/play/wwdc2018/806/
- Each notification needs a specific purpose. Choose the route by content: passive content goes quietly to Notification Center; timely or urgent content earns the lock-screen prompt once the person sees the value.
- Group by app by default; add threads only for meaningfully different content. Rich notifications should finish a task without launching the app, and Apple Watch versions need design too. Superseded: the iOS 12 quick-tuning card, 3D Touch previews, and the WatchOS 5 interactive layouts.

**Designing Great ML Experiences** · 2019 · https://developer.apple.com/videos/play/wwdc2019/803/
- An ML feature needs two designs: how the model works (data, metrics) and how it looks and behaves. Data is a design decision: test for bias and be wary of off-the-shelf benchmark datasets.
- Show Dislike, not Love and Dislike, and act on it at once. Express confidence as a range for times or an action for decisions. Show several options when intent is ambiguous. Superseded: the 19-source Siri watch face, the heart icons and the launch-era numbers.

**Design great widgets** · 2020 · https://developer.apple.com/videos/play/wwdc2020/10103/
- Design each size on its own; never scale a small widget up. A small widget has a single tap target and at most four pieces of information. Let people configure by adding several widgets, not by building one that does everything.
- Default layout margins are 16 points at all sizes; graphical shapes and inset platters use 11-point margins. No app name or icon; logos only for aggregators, top right. Superseded: the iOS 14 backgrounds, tints and gradients. Re-check the margin numbers against the current HIG.

**Design app experiences with charts** · 2022 · https://developer.apple.com/videos/play/wwdc2022/110342/
- Chart only the most important information that supports the app's core goals. Pair every chart with a description that reads well alone; reveal complexity gradually: static preview, interactive chart, expanded view.
- Tappable summary rows under a chart can update it. Horizontal bars suit a single-value comparison; a time series suits a line or column. Build with Swift Charts. Superseded: the Health and Stocks layouts, which date.

**Design an effective chart** · 2022 · https://developer.apple.com/videos/play/wwdc2022/110340/
- Start from the two or three insights the chart must show. Bars suit totals with zeros; lines suit rates. Every visual value needs a non-visual equivalent: VoiceOver navigation and audio graphs.
- Keep bar baselines fixed at 0, with about four horizontal grid lines at intuitive values. Title with the takeaway ("Total Sales: 1,234 Pancakes"). Never make colour the only signal; test with colour-blindness filters.

**Design dynamic Live Activities** · 2023 · https://developer.apple.com/videos/play/wwdc2023/10194/
- Live Activities track ongoing information for minutes to a couple of hours; do not copy notification layouts. Design per surface: Lock Screen, StandBy and Dynamic Island each have their own constraints.
- Lock Screen margins are 14 points on each edge; StandBy scales the layout up 200%. The Dynamic Island has compact, expanded and minimal views: fit content to the shape, concentrically. Alert only when an update needs attention. Verify these numbers before relying on them.

**Make features discoverable with TipKit** · 2023 · https://developer.apple.com/videos/play/wwdc2023/10229/
- Tips must be educational: not promotional, not error messages, not cosmetic changes that need no action. A tip's title is a direct action; its message gives the benefit or the instruction.
- Gate tips with rules (for example, three visits in the past five days), control how often they show, and dismiss them once the action is done. Test with the built-in show, hide and reset controls before shipping.

**Design interactive snippets** · 2025 · https://developer.apple.com/videos/play/wwdc2025/281/
- Snippets are glanceable views from App Intents that must make sense without the Siri dialog. Choose the type by intent: a result shows an outcome, a confirmation asks for action. Keep interaction light: a few buttons that support the main task.
- Keep content under 340 points tall to avoid scrolling; result snippets have only a Done button; confirmation buttons take an action verb such as "Order". Link to the app for more. Re-verify the 340-point limit against current documentation.
