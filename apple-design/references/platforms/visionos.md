# Designing for Apple Vision Pro (visionOS)

> **Sources:** HIG `designing-for-visionos`, `spatial-layout`, `immersive-experiences`, `eyes`, `ornaments`, `digital-crown`, `windows`, `buttons`, `alerts`, `tab-bars`, `toolbars`, `sidebars`, `sheets`, `split-views`, `motion`, `gestures`, `widgets`, `materials`, `typography`, `color`, `scroll-views`, `shareplay`, `privacy`, `voiceover`, `playing-audio`, `offering-help`, `images`, `app-icons` (snapshot 19 Nov 2026) · Talks: Principles of spatial design (2023); Design for spatial user interfaces (2023); Design for spatial input (2023); Design considerations for vision and motion (2023); Design great visionOS apps (2024)
> **Live check:** `python3 scripts/hig.py get designing-for-visionos`

Use this file to decide where content sits in space, how big targets must be for eyes and hands, how immersive a moment should be, and what keeps the wearer comfortable. Read it before placing any window, volume, ornament or 3D object.

## Character

- **An infinite canvas worn on the head.** The wearer sees only passthrough plus your content, so visual comfort outranks visual richness. [designing-for-visionos]
- **Eyes target, hands select.** Every control must be a target the eye can land on, and every target needs visible hover feedback. [eyes, gestures]
- **Immersion is a dial, not a mode.** Start in a window in the Shared Space and go fully immersive only for a key moment. [immersive-experiences, talk: Principles of spatial design, 2023]

## Defining conventions

- **Glass is the window material.** Windows use the system glass, which adapts to light behind it. visionOS has no light/dark appearance. [materials, talk: Design for spatial user interfaces, 2023]
- **Points are angles.** Dynamic scale keeps a window the same apparent size at any distance; fixed scale shrinks content as it recedes. [spatial-layout]
- **Two spaces.** An app launches in the Shared Space (other apps run alongside); a Full Space hides other apps. [immersive-experiences]
- **System chrome sits around the window.** Tab bars, toolbars and ornaments float outside the content, anchored to it. [tab-bars, toolbars, ornaments]

## Placement and field of view

**Use when** placing windows, volumes, sheets, ornaments or 3D content.
**Avoid when** the content must sit at the edge of the view or behind the wearer.

**Rules**
- **Center primary content in the field of view.** Use the edges for secondary actions, because looking at edges tires the eyes. [spatial-layout, talk: Design for spatial input, 2023]
- **Keep content inside the field of view without head turns.** Position relative to the head, not to the room. [designing-for-visionos]
- **Place most content a bit farther than arm's reach.** This invites interaction at a distance. [talk: Principles of spatial design, 2023]
- **Place reading content farther than arm's length.** Put it toward the center and slightly below the line of sight. [talk: Design considerations for vision and motion, 2023]
- **Keep content at least one meter away when people read or work with it over time.** Close content suits only brief moments or direct touch. [eyes]
- **Prefer wide, landscape layouts.** The field of view is wide and the neck turns more easily side to side than up and down. [talk: Design for spatial user interfaces, 2023]
- **Don't anchor content to the head.** Anchor it in the space around the wearer so they can look around. [spatial-layout, motion]
- **Keep interactive content at one depth.** Changing focus depth often causes eye strain; a sheet should sit at the depth of the window it covers. [talk: Design for spatial input, 2023]
- **Use depth to show hierarchy, sparingly.** Subtle depth and cast shadows help; keep text flat. [spatial-layout, talk: Principles of spatial design, 2023]
- **Keep to one window where you can.** Several windows make the wearer manage space; use split views for supplementary content. [spatial-layout; talk: Design great visionOS apps, 2024; split-views]
- **Don't rely on your own reset control.** Pressing and holding the Digital Crown recenter content; the app needn't add one. [digital-crown, talk: Principles of spatial design, 2023]

**Specs**

| Item | Value | Slug |
|---|---|---|
| Default window size | 1280x720 pt | windows |
| Initial distance | about 2 m in front; apparent width about 3 m | windows |
| Ornament overlap onto window bottom edge | 20 pt | talk: Design for spatial user interfaces, 2023 |
| Tab bar items | avoid more than six | talk: Design for spatial user interfaces, 2023 |
| Alert accessory view | max height 154 pt, 16-pt corner radius | alerts |
| Widget scale the wearer can set | 75% to 125% | widgets |
| Immersion boundary | about 1.5 m from the initial head position | immersive-experiences |

**Platforms** — visionOS only. Other platforms have no spatial layout.
**Build** — SwiftUI: `defaultWindowPlacement(_:)` to open a supplementary window beside the current one; `persistentSystemOverlays(_:)` to defer the Home indicator; `DefaultWindowStyle`, `VolumetricWindowStyle`, `PlainWindowStyle`. [spatial-layout, windows, gestures]
**Mistakes** — windows far larger than their content; opaque panels; content hung on the head; a sheet rising from the bottom edge.

## Windows, volumes and ornaments

**Use when** choosing a container for content.

**Rules**
- **Use a window for familiar, UI-centric tasks.** Reserve volumes for bounded 3D content such as a model or game board. [windows, designing-for-visionos]
- **Keep the glass background.** Removing it makes text less legible and detaches it from the surroundings; an opaque background makes the window feel heavy. [windows]
- **Choose an initial shape that fits the content.** A tall window suits web pages; a wide one suits slides. [windows, talk: Principles of spatial design, 2023]
- **Keep 3D depth inside a window shallow.** The system clips 3D content that extends too far from the window surface. [windows]
- **Use a volume for rich 3D; place 2D content so it reads from several angles.** Pin 2D content to 3D areas with attachments. [windows]
- **Use ornaments for frequent controls in a fixed spot.** Keep them visible in most cases; keep their width at or under the window's width. [ornaments]
- **Put supplemental content in an adjacent window, not an ornament.** [layout]
- **Use borderless buttons in ornaments.** The glass background shows the button; hover is automatic. [ornaments]
- **Prefer a split view to a new window for supplementary information.** Use a sheet for a small, self-contained task. [split-views, sheets]
- **Center sheets in the field of view and don't let them cover the whole window.** The parent window pushes back and dims. [sheets, talk: Design for spatial user interfaces, 2023]
- **Keep the tab bar vertical and on the leading side.** Show a symbol and a short label for each tab; add a sidebar inside a tab for deep hierarchies, and don't let sidebar taps change the open tab. [tab-bars, sidebars]
- **Use the system toolbar,** at the bottom edge; avoid vertical toolbars and pull-down menus in it, and stop the window shrinking below its width. [toolbars]
- **Put close buttons top-left; use back in pushed views inside a sheet.** [talk: Design for spatial user interfaces, 2023]

**Specs** — see Placement table for window and ornament numbers.
**Platforms** — tab bars and toolbars are always vertical or bottom-edge in visionOS; on iPadOS they are top or leading. Don't port the top toolbar unchanged.
**Build** — SwiftUI: `ornament(visibility:attachmentAnchor:contentAlignment:ornament:)`; `DisclosureGroup` for disclosure; `GlassBackgroundEffect` for the feathered glass behind text over spatial photos. [ornaments, images]
**Mistakes** — a window per feature; ornaments wider than the window; vertical toolbars; opaque sheet backgrounds.

## Targets, buttons and hover

**Use when** sizing any control.
**Avoid when** a custom control has no visible hover state.

**Rules**
- **Make every interactive target at least 60 pt.** The visible element can be smaller if size plus spacing reach 60 pt. [talk: Design for spatial input, 2023; talk: Design great visionOS apps, 2024; eyes]
- **Space targets so their centers are at least 60 pt apart, or leave a 16-pt margin around each.** [eyes, buttons]
- **Give a standard 44-pt button at least 8 pt of empty space; leave 16 pt between stacked standard buttons.** Use a 28-pt mini button only where the 60-pt area is clear, such as a section header. [talk: Design for spatial user interfaces, 2023]
- **Add 4 pt of padding around 60-pt-or-larger buttons** so the hover effect doesn't overlap. [buttons]
- **Prefer circular or capsule shapes for buttons.** Eyes are drawn to corners, so rounded shapes are easier to hold. Use a rounded rectangle for stacked text buttons, a capsule for rows. [buttons, eyes]
- **Keep a visible background shape and fill on buttons,** and use system sounds for feedback, since visionOS plays no haptics. [buttons, playing-audio]
- **Don't build a white-filled button with black text.** That style means "selected" in visionOS. [buttons, talk: Design for spatial user interfaces, 2023]
- **Give interactive elements a hover effect, and none for read-only data.** Standard hover is the default; a custom one runs outside your process, so it can't perform the action, and needs one primary view unchanged. [eyes, talk: Design great visionOS apps, 2024]
- **Don't respond to where the eye rests.** visionOS sends no gaze data before a tap. [eyes, privacy]

**Specs**

| Button shape | Mini 28 pt | Small 32 pt | Regular 44 pt | Large 52 pt | Extra large 64 pt |
|---|---|---|---|---|---|
| Circular | yes | yes | yes | yes | yes |
| Capsule, text only | no | yes | yes | yes | no |
| Capsule, text and icon | no | no | yes | yes | no |
| Rounded rectangle | no | yes | yes | yes | no |

Source: `buttons`. Centers at least 60 pt apart: `buttons`, `eyes`.

**Platforms** — visionOS only: the 60-pt eye target and hover effect have no iOS equivalent (iOS targets are 44x44 pt per `buttons`).
**Build** — SwiftUI `help(_:)` for tooltips; `ButtonBorderShape` is the shape family (circle, roundedRectangle, capsule).
**Mistakes** — generated 32-pt icon buttons packed in a row; targets sized only by the glyph; white-filled buttons; hover on read-only text.

## Eyes, hands and input

**Use when** deciding how people will act on content.

**Rules**
- **Make indirect gestures the default.** A pinch while the eyes look at the target is the tap; the arm can rest in the lap. [gestures, designing-for-visionos]
- **Reserve direct touch for the core of the experience.** Holding hands up tires people, and touch has no tactile response, so add hover brightness and sound on contact. [talk: Design for spatial input, 2023]
- **Support the standard gesture set in its direct and indirect forms.** Pinch and drag to scroll; two-handed pinch-zoom and rotate. [gestures, talk: Design for spatial input, 2023]
- **Add a custom gesture only when no standard gesture expresses the behaviour.** Keep it easy to explain, avoid conflicts with everyday movements, and test for false positives. [talk: Design for spatial input, 2023; talk: Design great visionOS apps, 2024]
- **Give a custom gesture a UI fallback and avoid one-hand-only designs.** [gestures]
- **Avoid a rolling wrist-and-forearm motion.** It is reserved for system overlays. [gestures]
- **Keep the palm area clear.** Looking at the palm opens Home and Control Center; don't anchor content to hands or wrists. [gestures]
- **Use eye intent for precision where the system offers it.** Zoom origin follows the gaze; look away and tap to move a cursor. [talk: Design for spatial input, 2023]
- **Use Look to Scroll for reading views only.** Add it to each similar view, keep it off dense controls, and remove custom scroll-linked effects first. [scroll-views]

**Specs** — gesture set per `gestures`; hand-visibility numbers: none in inputs.
**Build** — `ScrollInputKind` with `look` to enable Look to Scroll; `persistentSystemOverlays(_:)` to require a tap before the Home indicator shows; `SceneReconstructionProvider` (ARKit) for scene data, after the wearer's permission. [scroll-views, gestures, immersive-experiences]
**Mistakes** — gestures that repeat a wrist roll; pinch-only actions with no button; targets that need a precise tap.

## Immersion

**Use when** choosing between a window and a fully immersive moment.

**Rules**
- **Launch in the Shared Space, or in `mixed` immersion.** The wearer keeps control over how far to go. [immersive-experiences]
- **Reserve immersion for meaningful moments.** Browse in a window, and enter a Full Space to examine one item. [immersive-experiences, talk: Design great visionOS apps, 2024]
- **Give a clear enter and exit control, and say what it does.** Say whether it returns to a less immersive view or quits. [immersive-experiences, talk: Principles of spatial design, 2023]
- **Transition smoothly and never jolt.** Fade content while it moves and fade it back when it settles. [immersive-experiences, talk: Principles of spatial design, 2023]
- **Use dimmed passthrough to focus attention without leaving the Shared Space.** `SurroundingsEffect` applies a tint; keep the tint subtle. [immersive-experiences]
- **Choose the style by how far people will move.** Avoid `progressive` and `full` if people might move beyond the 1.5 m boundary; use `mixed` and keep it from obscuring passthrough. [immersive-experiences]
- **Let people choose when to enter immersion, especially mid-task.** Offer a prompt to shared participants instead of forcing the change. [shareplay]
- **Use a ground plane, subtle motion and Spatial Audio in custom environments.** Avoid a flat 360-degree image as the only environment. [immersive-experiences]
- **Make virtual hands match the wearer's hands,** and fade back to real hands when tracking drops out. [immersive-experiences]

**Specs**

| Style | Where | Boundary | Notes |
|---|---|---|---|
| Shared Space window | Shared Space | none | Other apps stay visible |
| `mixed` | Full Space | none | Nearby content goes semi-opaque near physical objects |
| `progressive` | Full Space | about 1.5 m | Crown adjusts immersion; default range 120 to 360 degrees |
| `full` | Full Space | about 1.5 m | 360-degree environment replaces passthrough |

Source: `immersive-experiences`.

**Build** — SwiftUI `ImmersionStyle` values `automatic`, `mixed`, `progressive`, `full`; `SurroundingsEffect` for tinted passthrough.
**Mistakes** — launching straight into `full`; a stuck environment with no exit; a bright object shown against a black background.

## Comfort and motion

**Use when** any motion, camera move, oscillation or stacked depth is in the design.

**Rules**
- **Keep depth cues consistent.** Missing, conflicting or misleading cues cause double vision and fatigue; a repeating pattern across the whole field of view causes it too. [talk: Design considerations for vision and motion, 2023, eyes]
- **Make moving large objects translucent or lower-contrast.** When one fills much of the view, its motion can read as the wearer moving. [motion, talk: Design considerations for vision and motion, 2023]
- **Fade an object out before you relocate it, and fade it back in.** [motion]
- **Avoid rotating a virtual world.** Use an instant change during a quick fade. [motion]
- **Give people a stationary frame of reference.** Keep moving things inside an area that stays still. [motion]
- **Keep motion away from the periphery.** Make peripheral objects match the brightness of visible content. [motion]
- **Avoid sustained oscillation around 0.2 Hz, one cycle every 5 seconds.** If you can't, keep the amplitude low and the content translucent. Always offer a Reduce Motion alternative. [motion, talk: Design considerations for vision and motion, 2023]
- **Keep camera motion gentle.** Keep the horizon level, keep the focus of expansion in view, and avoid fast turns. [talk: Design considerations for vision and motion, 2023]
- **Keep large objects small and distant when they pass close by.** [talk: Design considerations for vision and motion, 2023]
- **Slow the transition to a bright scene from a dark one.** [talk: Design considerations for vision and motion, 2023]
- **Avoid making people move;** let them bring objects closer. [immersive-experiences, talk: Design great visionOS apps, 2024]
- **Place extended-reading content where eyes rest easily.** Down, left and right are easy; up and diagonal are tiring. Offer natural break points. [talk: Design considerations for vision and motion, 2023]
- **Keep essential information out of sound alone.** Pair audio with visual cues. [playing-audio]

**Platforms** — visionOS only: the 0.2 Hz and peripheral-motion limits apply to all spatial content; they have no iOS counterpart.
**Build** — no API named in the inputs; honour the Reduce Motion setting in words, as the 0.2 Hz rule requires. [motion]
**Mistakes** — HUD pinned to the head; spinning scenes; looping bobbing at 0.2 Hz; a large dark panel that flashes bright.

## Typography and vibrancy

**Rules**
- **Prefer flat 2D text, and don't shadow it.** Depth makes text harder to read; billboard labels on 3D objects so they face the wearer. [typography, spatial-layout]
- **Use bolder body and title text than on iOS.** Body is medium and titles are bold on visionOS, against regular and semibold on iOS. [talk: Design for spatial user interfaces, 2023]
- **Use the Extra Large Title 1 and Title 2 styles for wide editorial layouts.** [typography]
- **Use vibrancy levels to rank text.** Primary for standard text, secondary for descriptions, tertiary only for inactive items. [materials]
- **Default to white text on glass.** Use colour for text only where it reads on the glass. [talk: Design for spatial user interfaces, 2023]
- **Use system colours.** They keep hue and contrast on glass. [talk: Design for spatial user interfaces, 2023]
- **Use colour sparingly on glass.** Keep it to bold text and large areas. [color]

**Specs**

| Item | Value | Slug |
|---|---|---|
| Default text size | 17 pt | typography |
| Minimum text size | 12 pt | typography |

**Build** — `UIVibrancyEffectStyle` `label`, `secondaryLabel`, `tertiaryLabel` (UIKit); SwiftUI `Material` `thin`, `regular`, `thick` for component backgrounds.

## Widgets

**Use when** designing a widget that will live in the room.

**Rules**
- **Design for the room, not the screen.** Pick the family that fits where it will be mounted: a small one for a desk, an extra large one for a wall. [widgets]
- **Choose the mounting style on purpose.** `elevated` works on horizontal and vertical surfaces; `recessed` works only on vertical surfaces. [widgets]
- **Choose the treatment on purpose.** `paper` looks like a print that darkens or lightens with the room; `glass` keeps foreground elements full colour and legible. [widgets]
- **Design two levels of detail.** The simplified version shows fewer details, a larger type size and no buttons when viewed at a distance; the default level shows more detail when near. Keep shared elements. [widgets]
- **Test every system tint palette, lighting condition and elevated frame width.** Layouts can't change with the frame width the wearer picks. [widgets]

**Build** — `supportedMountingStyles(_:)` on the widget configuration; `WidgetMountingStyle` (`elevated`, `recessed`); `WidgetTexture` (`paper`, `glass`); `LevelOfDetail` (`simplified`, `default`).

## Shared activities (SharePlay)

**Rules**
- **Start from a window, so people can share it with the Share button.** Make an immersive-only activity start with custom UI. [shareplay]
- **Pick a spatial template per stage.** Side-by-side for watching, surround for tabletop, conversational for background tasks. Change templates on a person's explicit action. [shareplay]
- **Support the spatial Persona and the non-Persona participant alike.** Offer a non-facial alternative to gestures. [shareplay]
- **Place seats at least a meter apart, up to five.** Fill seats in a defined order, and keep roles independent of seats. [shareplay]

**Build** — `SpatialTemplatePreference`, `SystemCoordinator`, `isSpatial`, `isNearbyWithLocalParticipant` (GroupActivities).

## Accessibility and privacy

- **Support the system accessibility features.** Head and hand Pointer Control, Zoom, VoiceOver, Switch Control, Dwell Control, Guided Access. [designing-for-visionos, accessibility, eyes]
- **Expect custom gestures to be off under VoiceOver.** Apps don't receive hand input by default; Direct Gesture mode changes that. [voiceover]
- **Handle camera features on port.** The back camera gives blank input; remove a camera feature or let people import content. [privacy]
- **Keep ARKit data behind permission.** Plane estimation, scene reconstruction, image anchoring and hand tracking all need permission. [privacy]

## What's new

The inputs date few visionOS changes; read the live page for the rest.

- **visionOS 2 and later:** the palm gesture opens system overlays; volumes can take an ornament and a default baseplate glow; passthrough can be tinted. [gestures, windows, immersive-experiences]
- **9 June 2025 (change log):** the immersion page clarifies `progressive` immersion and notes portrait orientation. [immersive-experiences]
- **2026 and widgets:** a WWDC26 talk on immersive environments is linked from `immersive-experiences` but its content isn't in these inputs; widget mounting and treatment styles are undated here. Check the live pages. [immersive-experiences, widgets]

## Port checklist (iOS or web app to visionOS)

- [ ] Find the key moment that only works spatially. [talk: Design great visionOS apps, 2024]
- [ ] Start in a window in the Shared Space; drop to `mixed` or a Full Space only for that moment. [immersive-experiences]
- [ ] Re-size every control to a 60-pt target area; check centers are 60 pt apart. [eyes, buttons]
- [ ] Replace fixed-scale custom UI with dynamic scale. [spatial-layout]
- [ ] Replace opaque backgrounds with glass and system materials. [windows, materials]
- [ ] Move the tab bar to the vertical, leading-side layout; remove any top toolbar. [tab-bars]
- [ ] Remove head-locked elements; anchor content in the room. [spatial-layout]
- [ ] Add hover feedback to interactive elements; none on read-only data. [eyes]
- [ ] Remove or replace camera features. [privacy]
- [ ] Remove any oscillation near 0.2 Hz; add a Reduce Motion path. [motion]
- [ ] Verify with VoiceOver and Look to Scroll on reading views. [voiceover, scroll-views]

**Mistakes (generated UI)** — hover targets too small; solid panels; the head-locked HUD; fixed-scale UI; tabs laid out horizontally; text with depth; several windows where one would do; sheets rising from the bottom edge.
