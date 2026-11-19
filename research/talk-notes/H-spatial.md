# Spatial design (visionOS) — notes from Apple design talks

## Principles of spatial design (WWDC 2023)
URL: https://developer.apple.com/videos/play/wwdc2023/10072/
- **Core ideas**
  - Stay familiar: use recognisable elements (sidebars, tabs, search fields) so people find things as they would on other platforms.
  - Windows are placed in the person's space, and they can be moved, resized and closed by the system. Keep them smaller when possible so they don't block too much of the view.
  - Design with points: windows scale larger as they move away and smaller as they move closer, so layouts stay legible at any distance.
  - Put the most important content in the centre of the field of view, and prefer landscape layouts because the field of view is wide.
  - Place content relative to the person's head and the direction they face, not anchored to their view. Avoid placing content behind them or very high or low.
  - Use depth and scale for hierarchy, with subtle depth and cast shadows. Keep text flat when it is an interface element.
  - Immersion is a spectrum. Start in a window in the Shared Space; move to a Full Space only when the experience needs the room.
- **Concrete guidance**
  - Place content "a bit further than arm's reach" for most content, to encourage interaction at a distance.
  - Windows are placed along a natural line of sight by default.
  - Press and hold the Digital Crown to recenter content; apps don't need their own reset control.
  - Tab bars and toolbars can push outside the window, layered above it; keep it to one window where possible.
  - Dimming (passthrough darkened) maximises space for a movie or slideshow.
  - Avoid large, fast movement of immersive content; fade content out while it moves and back in once settled.
  - Provide a clear way in and out of immersive experiences, with short labels and expand/collapse arrows.
- **Examples Apple used**
  - Safari: tall window for web pages; navigation bar set apart; window grows when the sidebar opens.
  - Keynote: wide window for full-size slides; presenter display in a smaller window nearby during playback.
  - TV app: window moved through a room; dimming for a movie; immersive cinema with small, nearby playback controls.
  - Music app: tab bar and toolbar layered outside the main window.
  - Mindfulness: a flower in a Full Space that expands for deeper reflection.
  - Photos: a photo grows large and dims the surroundings; panoramas as a key moment.
  - Freeform: a large creative canvas.
- **One short quote**: "Design your interface with points and it will work at any distance."
- **Still current?** The principles hold: points, field of view, ergonomics, Shared Space versus Full Space. Pre-Liquid Glass visuals to verify against the 2025 notes: the glass-material window look and window-bar details shown here.

## Design for spatial input (WWDC 2023)
URL: https://developer.apple.com/videos/play/wwdc2023/10073/
- **Core ideas**
  - Eyes are the primary targeting mechanism; hands perform the selection, typically a pinch with the arm relaxed.
  - Keep main content in the centre of the field of view. Edges are for secondary actions, since looking at edges is tiring.
  - Keep interactive content at one depth. Changing focus depth often causes eye strain; a modal should sit at the original distance while the main view pushes back.
  - Use round shapes (circles, pills, rounded rectangles), flat shapes and generous padding so the eye lands on the centre of an element.
  - Use dynamic scale so targets keep their size wherever a window sits.
  - Give every interactive element a hover effect as eye feedback. Long gaze can reveal more information (tooltips, expanding tab bars).
  - Hand gestures follow Multi-Touch logic; direct touch needs extra feedback because there is no tactile response.
  - Prefer system gestures; define a custom gesture only when the standard set can't express the behaviour, and keep a UI fallback.
- **Concrete guidance**
  - "The minimum area that your element needs for eye target is 60 points." The element itself can be smaller if size and spacing add up to 60 points.
  - Use generous spacing between elements.
  - Fixed scale makes the UI shrink with distance and "makes the target areas too small"; custom UI should use dynamic scale.
  - Custom windows should always face the viewer.
  - Holding hands in the air causes fatigue; direct touch belongs where it is core to the experience.
  - Gestures named: pinch (equivalent of a tap), pinch and drag to scroll, two-handed zoom and rotate.
- **Examples Apple used**
  - Safari: bring the page close and scroll it directly.
  - Markup: brush driven by hand; looking to another part of the canvas and tapping jumps the cursor there.
  - Photos: favourite photos with hover feedback.
  - Virtual keyboard: raised keys with a proximity highlight and matching spatial sound on contact.
  - System search field: focusing the microphone glyph triggers "Speak to Search".
  - Tab bar: expands to show labels when focused.
  - Image zoom gesture (app not named): zoom origin follows the eye position.
- **One short quote**: "Eyes are the primary targeting mechanism for spatial experiences."
- **Still current?** The 60-point target, eye-first targeting and hand-gesture vocabulary hold on the evidence here. Pre-Liquid Glass visuals to verify against the 2025 notes: the hover-effect styling and the expanding tab bar and search field looks shown here.

## Design for spatial user interfaces (WWDC 2023)
URL: https://developer.apple.com/videos/play/wwdc2023/10076/
- **Core ideas**
  - Use the system components: they already have spatial behaviour, vibrancy and input support for eyes, hands and voice.
  - Glass is the window material. Avoid solid opaque windows, which feel heavy and block the view; the platform has no light/dark appearance, and glass and UI adapt to the backdrop.
  - Use vibrancy and system colours for legibility, because the background keeps changing.
  - Build layouts that respect the neck's range: turning left and right is easier than up and down.
  - Keep hierarchy with depth: ornaments and sheets sit in Z, and nested views use push navigation.
  - Make nested shapes concentric so corners feel like they belong together.
- **Concrete guidance**
  - App icons: up to three layers (one background, up to two foreground), each 1024 by 1024 pixels; foreground layers have transparent backgrounds; keep graphics centred.
  - Tab bar: vertical, floating on the left of the window; avoid more than six items.
  - Ornaments overlap the bottom edge of the window by 20 points.
  - Lists and menus: four points of padding between items is recommended.
  - Standard button 44 points, with at least 8 points of empty space around it; stacked standard buttons need at least 16 points between them.
  - Mini button 28 points, for example in a section header; large and extra large buttons need less surrounding space.
  - Corner radius: inner radius plus padding equals outer radius; set corners to continuous.
  - Typography: body uses medium (regular on iOS); titles use bold (semibold on iOS); tracking increased slightly.
  - Vibrancy levels: primary (standard text), secondary (descriptions, footnotes, subtitles).
  - Selected buttons show black labels on a white background; avoid white-background buttons otherwise.
  - Close buttons go top-left; secondary views in a sheet show a back button.
- **Examples Apple used**
  - Music: glass window with lighter buttons; Now Playing controls as an ornament.
  - Freeform: canvas extends horizontally, not vertically.
  - Photos: Spatial Captures as a new way to relive moments.
  - Arcade: new Extra Large Title 1 style.
- **One short quote**: "Make sure to use the system components when possible."
- **Still current?** The 60-point target, the 44/28-point button sizes, vibrancy hierarchy and concentric-corner rule are the parts most likely to carry over. Pre-Liquid Glass visuals to verify against the 2025 notes: the glass-material appearance, the ornament placement and the font weight changes.

## Design considerations for vision and motion (WWDC 2023)
URL: https://developer.apple.com/videos/play/wwdc2023/10078/
- **Core ideas**
  - Depth cues must agree. Missing, conflicting or misleading cues cause double vision and eye fatigue.
  - Keep eye effort low: content in the lower area, or to left and right, is most comfortable; upward and diagonal positions are most tiring.
  - Motion must read as the world staying still. Visual motion that conflicts with the inner ear's sense of motion causes dizziness.
  - Prefer world-locked content. Use head-locked views only when necessary, and then keep them small, near the centre of the line of sight and farther away.
  - Camera motion: keep the horizon aligned, keep the focus of expansion in view, and avoid fast turns and pure rotation.
  - Avoid sustained oscillation, and always offer an oscillation-free alternative.
  - Design natural break points so people can rest their eyes.
- **Concrete guidance**
  - Content for extended reading should be placed "farther than arm's-length distance", towards the centre and slightly below the line of sight.
  - Let people adjust content depth.
  - Avoid oscillations, especially "frequencies around 0.2 Hz. That is one oscillation per 5 seconds." If unavoidable, keep amplitude low and content semitransparent.
  - When a large part of the view is dark, slow the transition to a bright scene.
  - Keep objects small and at a larger distance; avoid large objects passing close by.
  - Use plain, low-luminance-contrast textures for moving content.
  - Repeating patterns: use smaller portions or break them up to avoid double vision.
  - Provide an oscillation-free alternative through the Reduce Motion setting.
- **Examples Apple used**: none named.
- **One short quote**: "Well-designed content enables the brain to perceive the world as stationary."
- **Still current?** Mostly general: these are human-perception limits, not visual styling, so they hold. The only dated element is the visionOS 1 framing of windows.

## Design great visionOS apps (WWDC 2024)
URL: https://developer.apple.com/videos/play/wwdc2024/10086/
- **Core ideas**
  - Find the app's "key moment": one feature that only works spatially.
  - Prototype early and iterate; a 2D idea may need to become 3D to feel right.
  - Pick a deliberate strategy: make new things possible, build something complementary, or go fully immersive.
  - Integrate with the person's surroundings when that adds to the experience, and don't assume a custom environment is needed.
  - Keep content and UI in a window; navigation controls may sit outside it but stay anchored to the window.
  - Use glass rather than solid backgrounds; brand colour works best in small moments, such as images loading.
  - Keep interactive content close to people, and minimise required physical movement.
  - Use spatial audio to guide and reward, not just as background music.
- **Concrete guidance**
  - Interactive elements need "at least 60 points of space" for tap targets.
  - Every interactive element with a detail view gets a hover effect; data meant to be read (such as dawn and dusk times) doesn't.
  - Hover effects that are too small make people feel they must be precise, which is frustrating.
  - Custom gestures must be tested for false positives; DJay's hand-to-ear preview gesture needed user testing.
  - Abstract away complexity when that helps (DJay automates tempo matching).
  - Resources: Human Interface Guidelines; Figma and Sketch kits with native components.
- **Examples Apple used** (apps shown in the talk)
  - Mindfulness: the flower's pulse and expansion.
  - JigSpace: 3D asset viewing with detail and animation.
  - Loona: 2D sketches became 3D puzzle scenes.
  - Lowe's Style Studio: a complementary app for a 3D kitchen.
  - Sky Guide (Fifth Star Labs): full immersion planetarium.
  - Super Fruit Ninja (Halfbrick): mixed reality, with juice on the real walls.
  - Blackbox (Shapes and Stories): sound-led puzzles.
  - PGA Tour: window plus course volume.
  - Red Bull TV: glass background with brand colour in loading moments.
  - Carrot Weather: hover effects on interactive detail.
  - DJay (Algoriddim): turntables placed within arm's reach.
- **One short quote**: "Minimizing movement is about keeping people safe and understanding that there are variables in peoples physical space that you can't control."
- **Still current?** The key-moment method, the 60-point target and minimal-movement guidance hold on the evidence here. Pre-Liquid Glass visuals to verify against the 2025 notes: the glass look and branding treatments shown.

## Synthesis for a designer agent
- Design for gaze plus pinch first: every control must be a target the eye can land on, and every interactive element needs visible hover feedback.
- Make interactive areas at least 60 points, achieved with size and padding; a visible control can be smaller (44-point standard button, 28-point mini button).
- Lay out with points and dynamic scale; never shrink custom UI with distance.
- Put primary content in the centre of the field of view, use landscape layouts, and keep secondary actions at the edges.
- Keep interactive content at one consistent depth; use depth only subtly for hierarchy, and keep text flat.
- Tension: reading and passive content sits a bit beyond arm's reach, while interactive or direct-touch content sits within arm's reach. Choose by task, and let people reposition.
- Keep UI inside windows; navigation may sit outside, anchored to the window. Prefer one window to several.
- Avoid solid opaque window backgrounds: use the glass material with vibrancy and system colours; brand colour appears in small moments.
- Avoid head-locked content; use world-locked placement, or lazy-follow motion when something must move.
- Fade content during moves and let it settle before it fades back in; avoid oscillation near 0.2 Hz and always offer a Reduce Motion path.
- Start an experience in a window and move into a Full Space only for a key moment; give a clear way in and out.
- Use system components and standard gestures; add a custom gesture only when needed, test it for false positives and fatigue, and give a UI fallback.
- Use direct touch only at the core of the experience, and add hover, proximity and spatial sound feedback to compensate for missing touch.
- For generated UI: compute nested corner radii (inner radius plus padding), keep 16-point gaps between stacked standard buttons, and centre text in controls.

### Facts that need care
- 60 points is the minimum interactive target area, not the size of the visible control. The standard button is 44 points, and the mini button is 28 points.
- Standard button needs at least 8 points of empty space around it; stacked standard buttons need at least 16 points between them; lists and menus use 4 points of padding (recommended).
- Ornaments overlap the bottom edge of the window by 20 points.
- App icons: up to three layers (one background, up to two foreground), each 1024 by 1024 pixels.
- Tab bars: avoid more than six items.
- Font weights on the platform: body medium (regular on iOS), titles bold (semibold on iOS); tracking increased slightly.
- Oscillation to avoid: around 0.2 Hz, which is one oscillation per 5 seconds.
- Corner rule: inner radius plus padding equals outer radius; corners should be continuous.
- Named system features in these talks: Digital Crown (press and hold to recenter), Reduce Motion, Shared Space, Full Space, ornaments, Dwell Control, Speak to Search, hover effect. The talks name no specific SwiftUI or RealityKit modifiers, so don't add any from memory.
