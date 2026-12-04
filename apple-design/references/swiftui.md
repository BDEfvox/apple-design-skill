# SwiftUI, UIKit and AppKit implementation

> **Sources:** HIG `materials`, `buttons`, `toolbars`, `tab-bars`, `sidebars`, `search-fields`, `sheets`, `scroll-views`, `typography`, `color`, `accessibility`, `motion`, `sf-symbols`, `designing-for-iphone-duo`, `layout`, `lists-and-tables` (snapshot 19 Nov 2026) ·
> Talks: Build a SwiftUI app with the new design (2025), Build a UIKit app with the new design (2025), What's new in SwiftUI (2026), Modernize your UIKit app (2026), Modernize your AppKit app (2026), Animate with springs (2023), Animate symbols in your app (2023), Strike a pose with adaptive layouts on iPhone Duo (2026), Refine accessibility for custom controls (2026) ·
> Community (untrusted, MIT): twostraws SwiftUI-Agent-Skill, AvdLee SwiftUI-Agent-Skill, haider-nawaz liquid-glass-skill, Dimillian Skills, ehmo platform-design-skills (rule anatomy only) ·
> **Live check:** `python3 scripts/hig.py get toolbars` (also `tab-bars`, `materials`, `designing-for-iphone-duo`)

Use this file to turn a design decision into current code and to catch the usual generated-code mistakes in review. The decision itself lives in the sibling files; this file maps it to API names.

## Contents
- Operating rules
- HIG concept → API map (structure, presentation, menus and lists, controls and text, colour, glass, symbols, motion, accessibility, adaptivity)
- Correct vs incorrect pairs
- Adopting iOS 26 (Liquid Glass) in code
- iOS 27 changes in code
- Resizing and iPhone Duo checklist
- Review output contract
- Verify

## Operating rules

- **Prefer system containers and controls.** Standard `TabView`, `NavigationSplitView`, toolbars, sheets, menus, `Button`, `Toggle` pick up Liquid Glass, Dynamic Type, Dark Mode and accessibility settings with a rebuild; the new APIs only refine. `[talk: Build a SwiftUI app with the new design, 2025]`
- **Keep structure and behaviour native; customise content.** Customising the tab bar or toolbar loses built-in animation and accessibility. `[talk: Design with SwiftUI, Meet with Apple #270]`
- **Check the project's deployment target before using 26/27-only APIs.** Gate them with `#available` and ship a non-glass fallback (`Material` background, plain bar). Do not raise the deployment target to get an API. APIs tied to a newer Xcode also need that toolchain; a runtime check cannot make an older SDK recognise a declaration. `[apple-docs]` `[apple-docs]` `[judgment]`
- **Don't invent modifiers.** Every name below comes from Apple: the HIG's developer-documentation links, a WWDC talk, or Apple's documentation index (`[apple-docs]`, checked 19 Nov 2026). The few names still tagged `[community: …]` come from a maintained community skill. Before writing any API you're not certain of, run `python3 scripts/apple_api.py check <name>`; for availability (iOS 26.0+ etc.) run `apple_api.py info <doc path>`.
- **API names in `liquid-glass.md` are canonical** for glass; this file adds the surrounding SwiftUI. See `liquid-glass.md` § API names by framework.
- **Version-note convention:** *26* = iOS/iPadOS/macOS 26 (Xcode 26 SDKs); *27* = the 2027 releases in the WWDC26 talks; *27.1* = the iPhone Duo release (Tech Talk, HIG Duo page). `[talk: What's new in SwiftUI, 2026]`

## HIG concept → API map

Columns: SwiftUI | UIKit | AppKit | notes. "—" means no name in the inputs.

### App structure and navigation

| Concept | SwiftUI | UIKit | AppKit | Notes |
|---|---|---|---|---|
| Top-level sections | `TabView` with `Tab` `[apple-docs]` (replaces `tabItem()`) | `UITabBarController`, `UITab`, `UITabGroup` | — | Floating glass tab bar on iPhone. `[tab-bars]` `[talk: Build a UIKit app with the new design, 2025]` |
| Tab bar ↔ sidebar | `.tabViewStyle(.sidebarAdaptable)`; fixed bar: `tabBarOnly`; `TabViewCustomization` | `UITabBarController` + `UITab`/`UITabGroup` | `NSSplitViewController` | iPad can morph; iPhone shows one representation unless opted in (27). `[tab-bars]` |
| iPhone sidebar (27) | `defaultTabBarPlacement(.sidebar)` `[apple-docs]` | `sidebar.preferredPlacement = .sidebar`; test `sidebar.isAvailable` | — | App choice; no UI toggle; system decides on width. `[talk: Modernize your UIKit app, 2026]` |
| Minimise tab bar | `tabBarMinimizeBehavior(.onScrollDown)` | `tabBarMinimizeBehavior` (`.onScrollDown`) | — | `[talk: Build a SwiftUI app with the new design, 2025]` |
| Persistent accessory | `tabViewBottomAccessory`; read `tabViewBottomAccessoryPlacement` from environment | `UITabAccessory`, `bottomAccessory`, `tabAccessoryEnvironment` | — | Persistent content only (mini player), not a checkout button. `[talk: Build a UIKit app with the new design, 2025]` |
| Search tab | `Tab(role: .search)` + `searchable` on the `TabView` | `automaticallyActivatesSearch` on the `UISearchTab` | — | Search field replaces the tab bar when selected. `[talk: Build a SwiftUI app with the new design, 2025]` |
| Prominent tab (27) | `TabRole.prominent` | `prominentTabIdentifier` | — | Stays visible when the bar collapses; reserve for one destination. `[talk: What's new in SwiftUI, 2026]` |
| Hierarchy push | `NavigationStack`; `navigationDestination(for:)` `[apple-docs]` | `UINavigationController` `[judgment]` | — | Not `NavigationView`. |
| Multi-column | `NavigationSplitView` | `UISplitViewController` | `NSSplitViewController` | Searchable attaches to the split view. `[sidebars]` |
| Search | `searchable(text:)` `[search-fields]`; `searchToolbarBehavior` to opt into the minimised form; `ContentUnavailableView.search` `[apple-docs]` | `UISearchController`, `UISearchBar`; `searchBarPlacementAllowsExternalIntegration`, `integratedCentered` | `NSSearchField` | iPhone: bottom; iPad/Mac: top trailing. `[talk: Build a SwiftUI app with the new design, 2025]` |
| Window active state | `appearsActive` environment value | — | — | Dim custom elements in inactive windows. `[talk: What's new in SwiftUI, 2026]` |

### Toolbars

| Concept | SwiftUI | UIKit | AppKit | Notes |
|---|---|---|---|---|
| Declare items | `toolbar { ToolbarItem … }`, `ToolbarItemGroup`; placements `topBarLeading`, `topBarTrailing`, `primaryAction`, `bottomBar` `[toolbars]` | `UIBarButtonItem` on `rightBarButtonItems`; `UIToolbar` | `NSToolbar` | Items auto-group; one glass background per group. |
| Role placements | `.cancellationAction`, `.confirmationAction` `[apple-docs]` | — | — | Prefer purpose over side; also correct for iPhone Duo's vertical bar. |
| Split or join groups | `ToolbarSpacer` (fixed, flexible); `sharedBackgroundVisibility` | `fixedSpace`, `flexibleSpace`; `hidesSharedBackground` | — | Don't group a text button with a symbol button. `[toolbars]` |
| Badge | `badge` on the item content | — | — | `[talk: Build a SwiftUI app with the new design, 2025]` |
| Prominent action | `.buttonStyle(.glassProminent)` (or `.borderedProminent`) | `UIBarButtonItem` style prominent | — | One per bar, trailing. `[toolbars]` |
| Tint symbol only | `tint` modifier | `tintColor` | — | Colour conveys meaning only. |
| Visibility priority (27) | `visibilityPriority(.high)` | `UIBarButtonItemVisibilityPriority` (HIG link) | — | Whole groups first, then items. `[designing-for-iphone-duo]` `[talk: What's new in SwiftUI, 2026]` |
| Explicit overflow (27) | `ToolbarOverflowMenu` | `additionalOverflowItems` on `UINavigationItem` (HIG link) | — | Replaces a hand-built ellipsis menu. `[designing-for-iphone-duo]` |
| Pinned item (27) | `topBarPinnedTrailing` | — | — | At most one indispensable action (Share). `[talk: What's new in SwiftUI, 2026]` |
| Minimise nav bar (27) | `.toolbarMinimizationBehavior(.onScrollDown, for: .navigationBar)`; `toolbarMinimizationSafeAreaAdjustment(_:for:)`; `toolbarMinimizationRestoration(_:for:)` (the talk says "toolbarMinimizeBehavior"; Apple's docs spell it as here) | `navigationItem.navigationBarMinimization` (`UIBarMinimization`: `minimizationBehavior` `.automatic`/`.never`/`.onScrollDown`/`.onScrollUp`, `safeAreaAdjustment`) | — | `[talk: What's new in SwiftUI, 2026]` `[talk: Modernize your UIKit app, 2026]` |

### Presentation

| Concept | SwiftUI | UIKit | AppKit | Notes |
|---|---|---|---|---|
| Sheet | `sheet(item:)` (HIG link); `sheet(isPresented:)` | `UISheetPresentationController` | `presentAsSheet(_:)` | Prefer `item:` for optional data. `[sheets]` |
| Detents, grabber | `presentationDetents` `[apple-docs]` | `detents`, `prefersGrabberVisible` | — | Medium detent for progressive disclosure. `[sheets]` |
| Sheet background | remove `presentationBackground` | remove custom backgrounds | — | Lets the glass sheet show. `[talk: Build a SwiftUI app with the new design, 2025]` |
| Full screen / inspector | `fullScreenCover` `[apple-docs]`; `inspector(isPresented:content:)` `[apple-docs]` | `UIModalPresentationStyle.fullScreen` (HIG link) | — | Inspector: trailing column at regular width, sheet at compact; inspectors get more glass in 26. `[talk: Build a SwiftUI app with the new design, 2025]` |
| Popover, menu, alert | `popover`, `confirmationDialog`, `alert` | set a source on action sheets | — | Attach to the triggering control so glass morphs from it. `[talk: Build a SwiftUI app with the new design, 2025]` |

### Menus, lists and forms

| Concept | SwiftUI | UIKit | AppKit | Notes |
|---|---|---|---|---|
| Menu | `Menu("Options", systemImage: …)`, `contextMenu` `[apple-docs]` | — | `NSView` `defaultMenu`, `menu(for:)` | Menu icons leading; hidden by default in some 27 contexts. |
| Show a hidden menu icon (27) | `labelStyle(.titleAndIcon)` | `preferredImageVisibility` | — | `[talk: What's new in SwiftUI, 2026]` `[talk: Modernize your UIKit app, 2026]` |
| List | `List`, `listStyle` (HIG link `liststyle/sidebar`), `Section` | `UITableView`; `UICollectionLayoutListConfiguration` (`appearance` `.sidebar`); `UIListContentConfiguration` | `NSTableView` | Inset grouped to separate categories. `[lists-and-tables]` `[talk: Design with SwiftUI, Meet with Apple #270]` |
| Form | `Form`, `LabeledContent` `[apple-docs]` | — | — | Wrap sliders in `LabeledContent`. |
| Swipe actions | `swipeActions`; any view: `swipeActionsContainer` (27) | — | — | `[talk: What's new in SwiftUI, 2026]` |
| Reorder (27) | `.reorderable()` on `ForEach`, `reorderContainer(for:…)` on the container | — | — | `[talk: What's new in SwiftUI, 2026]` |
| Icon + text row | `Label` | — | — | Prefer over `HStack`. `[apple-docs]` |

### Controls and text

| Concept | SwiftUI | UIKit | AppKit | Notes |
|---|---|---|---|---|
| Button | `Button("Title", systemImage:, action:)` | `UIButton.Configuration`; `UIButton` | `NSButton` | Capsule by default in 26. `[buttons]` |
| Button shape / size | `buttonBorderShape(_:)` (`.capsule`, `.roundedRectangle`, `.circle`); `controlSize` (incl. `.extraLarge`) | — | X-Large size, Large capsule (*spoken*) | Mini, small, medium on macOS keep rounded rectangles. `[talk: Build a SwiftUI app with the new design, 2025]` |
| Slider (26) | `step` for ticks; `ticks` closure; `neutralValue` | `UISlider.TrackConfiguration`, `allowsTickValuesOnly` | — | `[talk: Build a SwiftUI app with the new design, 2025]` |
| Text styles | `.font(.body)`, `.headline`, `.title3` … | — | — | Sizes per platform: `typography.md`. `[apple-docs]` |
| Custom font scaling | `Font.custom(_:size:relativeTo:)`; `@ScaledMetric(relativeTo:)` | — | — | `.font(.body.scaled(by:))` on 26+. `[apple-docs]` |
| Dynamic Type size | `@Environment(\.dynamicTypeSize)`, `isAccessibilitySize` | `UIContentSizeCategory` `isAccessibilityCategory` (HIG link) | `NSFont` text styles (HIG `fonts`) | Choose a layout for accessibility sizes. `[typography]` `[apple-docs]` |

### Colour, materials and glass

| Concept | SwiftUI | UIKit | AppKit | Notes |
|---|---|---|---|---|
| Semantic colours | `foregroundStyle` with `.primary`, `.secondary`, `.tertiary` `[apple-docs]` | `UIColor.label`, `.secondaryLabel`, `.tertiaryLabel`, `.systemBackground`, `.secondarySystemGroupedBackground` | `NSColor.labelColor`, `.windowBackgroundColor`, `.controlAccentColor` | Values: `color.md`. `[color]` |
| Tint / accent | `tint`; asset-catalog accent colour `[apple-docs]` | `tintColor` | `NSColor.controlAccentColor` | Replaces `accentColor()`. |
| Dark and contrast variants | colour set with light/dark/high-contrast values (words, not API) | same | same | Required even for one-appearance apps. `[color]` |
| Standard materials | `Material` (`.ultraThin`, `.thin`, `.regular`, `.thick`) | `UIVisualEffectView`, `UIVibrancyEffect`, `UIVibrancyEffectStyle` | `NSVisualEffectView` (`material`, `BlendingMode`) | Content layer. `[materials]` |
| Custom glass | `glassEffect(_:in:)` with `Glass.regular`/`.clear` | `UIVisualEffectView` + `UIGlassEffect` (`isInteractive`, `tintColor`) | glass bounce (27, name not given) | Order: layout modifiers first, `glassEffect` last `[apple-docs]`. |
| Group glass | `GlassEffectContainer`; morph with `glassEffectID(_:in:)` + a namespace (`@Namespace` `[apple-docs]`) | `UIGlassContainerEffect` (`spacing`) | — | Glass cannot sample glass. `[talk: Build a SwiftUI app with the new design, 2025]` |
| Glass buttons | `.buttonStyle(.glass)`, `.buttonStyle(.glassProminent)` `[apple-docs]` | `UIButton.Configuration` `.glass()`, `.prominentGlass()` | — | |
| Disable glass conditionally | the `.identity` glass style `[apple-docs]` | set `effect` to `nil` | — | Prefer `nil` over alpha in UIKit. `[talk: Build a UIKit app with the new design, 2025]` |
| Scroll edge | `scrollEdgeEffectStyle`; `ScrollEdgeEffectStyle.automatic` | `UIScrollEdgeEffect.Style`; `UIScrollEdgeElementContainerInteraction` | `NSScrollEdgeEffectStyle` | One per view; only when floating UI overlaps scrolling content. `[scroll-views]` |
| Background extension | `backgroundExtensionEffect()` | `UIBackgroundExtensionView` | — | Hero images; text as a sibling, not inside. `[sidebars]` `[layout]` |
| Continuous corners | `RoundedRectangle(cornerRadius:)`, `.rect(cornerRadius:)`, `Capsule()` (all `.continuous` by default); `.clipShape(.rect(cornerRadius:))` (`.cornerRadius(_:)` deprecated 27.3) `[apple-docs]` | `layer.cornerCurve = .continuous` (default circular); `cornerConfiguration` | `cornerConfiguration` | Never pass `style: .circular`. `shape.md` |
| Concentric corners | `ConcentricRectangle(corners: .concentric(minimum: .fixed(12)), isUniform: true)`, `containerShape(_:)`, `ContainerRelativeShape` `[apple-docs]` | `cornerConfiguration = .corners(radius: .containerConcentric(minimum:))` (the talk's "containerRelative" is SwiftUI-only) | `cornerConfiguration` → `NSViewCornerConfiguration?`; `.containerConcentric`; `uniformCorners` | `[talk: Build a UIKit app with the new design, 2025]` `[talk: Modernize your AppKit app, 2026]` `[apple-docs]` |

### SF Symbols and motion

| Concept | SwiftUI | UIKit/AppKit | Notes |
|---|---|---|---|
| Symbol image | `Image(systemName:)` `[apple-docs]` | `NSImage.SymbolConfiguration`, `UIImage.SymbolScale` (HIG links) | `imageScale`, `renderingMode` appear as HIG links; render modes: `icons-symbols-imagery.md`. |
| Rendering mode | `symbolRenderingMode` `[apple-docs]`; `symbolVariant` `[apple-docs]` | — | Verify. `[sf-symbols]` |
| Symbol effects | `symbolEffect(_:options:isActive:)`; discrete: `symbolEffect(_:value:)` | `addSymbolEffect`, `removeSymbolEffect` (`animated:`), `setSymbolImage` | Effects: bounce, pulse, variableColor (`.iterative.reversing`), scale, appear, disappear, replace. `[talk: Animate symbols in your app, 2023]` |
| Variable value | a symbol's variable value driven by state (e.g. signal strength); no API name in the inputs, see the talk | automatic symbol content transition animates across variable values | Describe, don't guess a name. `[talk: Animate symbols in your app, 2023]` |
| Replace symbol in a toggle | `contentTransition(.symbolEffect(.replace))` | `setSymbolImage` | `[talk: Animate symbols in your app, 2023]` |
| Appear/disappear | `transition(.symbolEffect(.disappear))`; `symbolEffectsRemoved` blocks inheritance | `addSymbolEffect(.disappear)` | `[talk: Animate symbols in your app, 2023]` |
| Zoom transition | toolbar item as `matchedTransitionSource(id:in:)` `[apple-docs]`, sheet content as `navigationTransition(.zoom(sourceID:in:))` `[apple-docs]` | zoom transition | Talk names a navigation zoom transition with source and destination. `[talk: Build a SwiftUI app with the new design, 2025]` |
| Spring | `withAnimation` default is a spring; tune `duration` and `bounce`; presets as starting points | — | `bounce` 0 = smooth, > 0 overshoots, < 0 flattened. `duration` is perceptual, not settling time. `[talk: Animate with springs, 2023]` |
| Preset names | `.smooth`, `.snappy`, `.bouncy` `[apple-docs]` | — | Also `smooth(duration:extraBounce:)` etc. The 2023 talk shows presets without naming them; names confirmed in Apple's docs. |
| Haptics | `sensoryFeedback` `[apple-docs]` | — | Prefer over older UIKit feedback generators. See `motion-haptics.md`. |

### Accessibility and adaptivity

| Concept | SwiftUI | UIKit | Notes |
|---|---|---|---|
| Label, value | `accessibilityLabel`, `accessibilityValue` | `UIAccessibility` | `[talk: Refine accessibility for custom controls, 2026]` |
| Adjustable control | `.adjustable` trait + `accessibilityAdjustableAction` (`.increment`/`.decrement`) | — | Single axis. `[talk: Refine accessibility for custom controls, 2026]` |
| Multi-axis control | repeated `accessibilityAction` with named actions | — | e.g. move up/right/down/left. `[talk: Refine accessibility for custom controls, 2026]` |
| Passthrough start | `accessibilityActivationPoint` | — | Announce changes at most every 0.3 s. `[talk: Refine accessibility for custom controls, 2026]` |
| Direct touch | `accessibilityDirectTouch` (`.requiresActivation`, `.silentOnTouch`), `allowsDirectInteraction` trait | — | Also expose custom actions. `[talk: Refine accessibility for custom controls, 2026]` |
| Hint | `accessibilityHint` `[apple-docs]`: how to act, not what it is. VoiceOver's own slider hint is "Swipe up or down with one finger to adjust the value" | — | Adjustable and custom actions generate their own. `[talk: Refine accessibility for custom controls, 2026]` |
| Traits, grouping, hide | `accessibilityAddTraits`, `accessibilityHidden`, `Image(decorative:)`, `accessibilityElement(children:)` | — | `[apple-docs]` `[apple-docs]` |
| Settings as environment | `accessibilityReduceMotion`, `accessibilityReduceTransparency` `[apple-docs]`; `accessibilityDifferentiateWithoutColor` `[apple-docs]` | — | Contrast and legibility-weight values: not in inputs, omit. |
| Size classes | `horizontalSizeClass`, `verticalSizeClass` (HIG link `userinterfacesizeclass`) | `traitCollection` | Test `== .regular`; optional values. `[apple-docs]` |
| Available space | `containerRelativeFrame` `[apple-docs]`, `ViewThatFits` `[apple-docs]`, `onGeometryChange`, `GeometryReader` | superview/view-controller size; `windowScene:didUpdateEffectiveGeometry:` | `[apple-docs]` `[talk: Modernize your UIKit app, 2026]` |
| Display scale | `@Environment(\.displayScale)` `[apple-docs]` | `traitCollection.displayScale` | `[talk: Modernize your UIKit app, 2026]` |
| Trait observation | — | `registerForTraitChanges` | Where automatic tracking doesn't apply. `[talk: Modernize your UIKit app, 2026]` |
| Safe areas | `safeAreaInset`, `safeAreaBar` (26), `safeAreaPadding` | `safeAreaInsets` (HIG link) | `safeAreaBar` reserves space and gives the scroll edge effect. `[apple-docs]` |
| iPhone Duo | `ArrangementView` (`arrangementViewStyle` `.split`/`.overlay`), `reservedRegions(kind:options:layoutDirectionBehavior:)` on `GeometryProxy`, `ToolbarOverflowMenu`, `ToolbarItemVisibilityPriority`, `toolbarVerticalCompressionBehavior` | `UIArrangementViewController`, `UIView.reservedRegions(kind:options:)`, `UIBarButtonItemGroup` | 27.1. `[designing-for-iphone-duo]` `[talk: Strike a pose with adaptive layouts on iPhone Duo, 2026]` |

## Correct vs incorrect pairs

Format: **Impact** · Incorrect · Correct · Why · `[source]`. Impact is `[judgment]` unless the source says otherwise. Everyday SwiftUI types inside snippets (`Spacer`, `lineLimit`, `onAppear`, `.easeInOut`, `AnyLayout`, `VStackLayout`, `HStackLayout`, `ignoresSafeArea`) appear in no Apple input, only in community repos: verify before copying.

### 1. Fixed font sizes
**Impact: HIGH**
```swift
// Incorrect
Text("Inbox").font(.system(size: 17))
// Correct
Text("Inbox").font(.body)                       // or .headline, .title3 …
Text("Brand").font(.custom("Face", size: 28, relativeTo: .title2)) // custom fonts scale with a text style
```
Fixed sizes ignore Dynamic Type; custom fonts must support it. `[typography]` `[community: twostraws]` `[community: AvdLee]`

### 2. `foregroundColor` and manual opacity
**Impact: MEDIUM**
```swift
// Incorrect
Text("Subtitle").foregroundColor(.gray)
Text("Hint").foregroundColor(.black.opacity(0.4))
// Correct
Text("Subtitle").foregroundStyle(.secondary)
Text("Hint").foregroundStyle(.tertiary)
```
Hierarchical styles adapt to context, Dark Mode and glass. `[color]` `[community: twostraws]`

### 3. Icon-only button without a label
**Impact: HIGH**
```swift
// Incorrect
Button(action: add) { Image(systemName: "plus") }
// Correct
Button("Add", systemImage: "plus", action: add)
Button("Add", systemImage: "plus", action: add).labelStyle(.iconOnly) // keep it icon-only visually
```
VoiceOver, Voice Control and the iPhone Duo overflow menu all need a title; hit target stays at least 44x44 pt. `[buttons]` `[accessibility]` `[community: twostraws]`

### 4. `onTapGesture` instead of `Button`
**Impact: HIGH**
```swift
// Incorrect
Text("Delete").onTapGesture { delete() }
// Correct
Button("Delete", role: .destructive, action: delete)
```
Buttons carry traits, focus, pointer and glass behaviour. Use a gesture only for tap location or count; then add the button trait. `[community: twostraws]` `[community: AvdLee]`

### 5. Custom bar backgrounds
**Impact: HIGH**
```swift
// Incorrect
.toolbarBackground(.indigo, for: .navigationBar)
.toolbarBackground(.visible, for: .tabBar)
// Correct
// Remove them. Put brand colour in the scroll content; let the scroll edge effect separate the bar.
```
Opaque or tinted bars fight the glass. UIKit: don't set `UIBarAppearance` or `backgroundColor` on bars. `[talk: Build a UIKit app with the new design, 2025]` `[talk: Communicate your brand identity on iOS, 2026]` `[toolbars]` (`toolbarBackground` is `[apple-docs]`.)

### 6. Glass on list rows, cards, backgrounds
**Impact: HIGH**
```swift
// Incorrect
ForEach(items) { RowView($0).glassEffect(.regular, in: .rect(cornerRadius: 12)) }
// Correct
ForEach(items) { RowView($0).padding().background(.regularMaterial, in: .rect(cornerRadius: 12)) }
```
Glass is the control layer; content uses standard materials or plain colour. `[materials]` `[talk: Meet Liquid Glass, 2025]` (`.regularMaterial` is `[apple-docs]`; Apple's names are `Material` `.regular` etc.; verify.)

### 7. Glass on glass, or loose glass neighbours
**Impact: MEDIUM**
```swift
// Incorrect
HStack { Chip("A").glassEffect(); Chip("B").glassEffect() }   // separate samplers
Button("Go") {}.glassEffect()   // placed inside a view that already has .glassEffect(): glass on glass
// Correct
GlassEffectContainer(spacing: 24) {
    HStack { Chip("A").glassEffect(); Chip("B").glassEffect() }
}
// Inside a glass bar use fills or vibrancy, not another glass layer.
```
Glass cannot sample other glass; a container shares the sampling region. `[talk: Build a SwiftUI app with the new design, 2025]` `[talk: Meet Liquid Glass, 2025]`

### 8. Idiom or orientation checks for layout
**Impact: HIGH**
```swift
// Incorrect
if UIDevice.current.userInterfaceIdiom == .pad { SidebarLayout() } else { StackLayout() }
if UIDevice.current.orientation.isLandscape { … }
// Correct
@Environment(\.horizontalSizeClass) private var hSize
if hSize == .regular { SidebarLayout() } else { StackLayout() }
```
iPhone apps are resizable in 27 and still report the phone idiom; orientation preferences are ignored in resizable environments. Use `== .regular`, not `!= .compact`. `[talk: Modernize your UIKit app, 2026]` `[community: twostraws]`

### 9. Main-screen references
**Impact: HIGH**
```swift
// Incorrect (UIKit and SwiftUI)
let w = UIScreen.main.bounds.width
// Correct
.containerRelativeFrame(.horizontal) { w, _ in w * 0.8 }   // SwiftUI
@Environment(\.displayScale) var scale
// UIKit: view.bounds, windowScene effective geometry, traitCollection.displayScale
```
The screen changes under iPhone Mirroring, external displays and iPhone Duo. `[talk: Modernize your UIKit app, 2026]` `[community: twostraws]`

### 10. Forcing a colour scheme
**Impact: MEDIUM**
```swift
// Incorrect
ContentView().preferredColorScheme(.dark)
// Correct
ContentView()                      // follow the system
// Previews/tests: .environment(\.colorScheme, .dark) scoped to the subtree
```
Support both appearances and the user's choice. `[color]` `[talk: Communicate your brand identity on iOS, 2026]` `[community: twostraws]`

### 11. Hard-coded hex colours with no variants
**Impact: HIGH**
```swift
// Incorrect
Color(red: 0.0, green: 0.48, blue: 1.0)      // a stale #007AFF
// Correct
Color("Brand")   // colour set with light, dark and increased-contrast values; or .tint for the accent
```
System colours changed in 26; custom colours need light, dark and increased-contrast values, even for one-appearance apps. `[color]` `color.md`

### 12. Motion with no Reduce Motion path
**Impact: MEDIUM**
```swift
// Incorrect
.animation(.bouncy, value: open).offset(y: open ? 0 : 400)
// Correct
@Environment(\.accessibilityReduceMotion) private var reduceMotion
.animation(reduceMotion ? .easeInOut(duration: 0.2) : .smooth, value: open)
.transition(reduceMotion ? .opacity : .move(edge: .bottom))
```
Replace large movement with opacity. System glass already lowers effect intensity; custom effects don't. `[accessibility]` `[talk: Meet Liquid Glass, 2025]` `[community: twostraws]` (`.smooth` is `[community: AvdLee]`; verify.)

### 13. Glass APIs with no availability fallback
**Impact: HIGH**
```swift
// Incorrect
Label("Pin", systemImage: "pin").padding().glassEffect()
// Correct
if #available(iOS 26, *) {
    Label("Pin", systemImage: "pin").padding().glassEffect(.regular.interactive())
} else {
    Label("Pin", systemImage: "pin").padding().background(.ultraThinMaterial, in: .capsule)
}
```
An unguarded call fails to compile when the deployment target is below 26; the fallback keeps the layout. `[judgment]` `[community: Dimillian]` `[community: haider-nawaz]`

### 14. `NavigationView` and `NavigationLink(destination:)`
**Impact: MEDIUM**
```swift
// Incorrect
NavigationView { List(items) { NavigationLink(destination: Detail($0)) { Text($0.name) } } }
// Correct
NavigationStack {
    List(items) { NavigationLink($0.name, value: $0) }
        .navigationDestination(for: Item.self) { Detail(item: $0) }
}
```
Don't mix both link styles in one hierarchy. Wide layouts: `NavigationSplitView`. `[apple-docs]`

### 15. Tabs that perform actions
**Impact: MEDIUM**
```swift
// Incorrect
Tab("Compose", systemImage: "square.and.pencil") { Color.clear.onAppear { showComposer = true } }
// Correct
.toolbar { ToolbarItem(placement: .primaryAction) { Button("Compose", systemImage: "square.and.pencil") { showComposer = true } } }
```
Tabs navigate between sections; actions belong in a toolbar or a button. Search may be a tab. `[tab-bars]` `[search-fields]`

### 16. Alerts for routine feedback
**Impact: MEDIUM**
```swift
// Incorrect
.alert("Saved!", isPresented: $saved) { Button("OK") {} }
// Correct
// Show state in place (a checkmark, a status line, an undo affordance).
// Reserve alert for critical information; confirmationDialog for a choice about a destructive action.
.confirmationDialog("Delete 3 items?", isPresented: $confirm) { Button("Delete", role: .destructive) { … } }
```
Attach dialogs to the triggering control so glass morphs from it. Wording: `writing.md`; patterns: `patterns.md`. `[talk: Build a SwiftUI app with the new design, 2025]` `[community: twostraws]`

### 17. Text truncated at large Dynamic Type sizes
**Impact: HIGH**
```swift
// Incorrect
HStack { Text(title).lineLimit(1); Spacer(); Text(price) }.frame(height: 44)
// Correct
@Environment(\.dynamicTypeSize) private var type
let layout = type.isAccessibilitySize ? AnyLayout(VStackLayout(alignment: .leading)) : AnyLayout(HStackLayout())
layout { Text(title); Spacer(); Text(price) }          // or ViewThatFits { row; column }
```
Let text wrap; switch to a vertical arrangement at accessibility sizes; use `@ScaledMetric` for icon and spacing sizes. `[typography]` `[community: twostraws]` `[community: AvdLee]`

### 18. Custom sheet background
**Impact: MEDIUM**
```swift
// Incorrect
.sheet(isPresented: $show) { Form { … }.presentationBackground(.black.opacity(0.9)) }
// Correct
.sheet(isPresented: $show) { Form { … } .presentationDetents([.medium, .large]) }
```
Remove `presentationBackground`; partial sheets get glass and go opaque at full height. Never assemble sheets from `ZStack` plus a drag gesture. `[talk: Build a SwiftUI app with the new design, 2025]` `[apple-docs]`

## Adopting iOS 26 (Liquid Glass) in code

Order matters: later steps assume the earlier ones. `[community: haider-nawaz]` `[talk: Build a SwiftUI app with the new design, 2025]`

1. **Rebuild with the Xcode 26 SDK and look at every screen.** Standard components adopt the design with no code changes. Re-check control sizes (switches; many macOS controls are slightly taller).
2. **Remove custom backgrounds.** `toolbarBackground` `[apple-docs]`, `UIBarAppearance`, bar `backgroundColor`, `presentationBackground`, gradients and scrims behind bar items. They interfere with glass and the scroll edge effect.
3. **Group toolbar items.** `ToolbarItemGroup`, `ToolbarSpacer(.fixed)` between related and unrelated groups, `sharedBackgroundVisibility` for an avatar-style item, one prominent trailing action, at most three groups. `[toolbars]`
4. **Adopt structure containers.** `TabView` with `tabBarMinimizeBehavior(.onScrollDown)` and `tabViewBottomAccessory` for persistent content; `searchable` on `NavigationSplitView`, or a search-role tab; `backgroundExtensionEffect()` on hero images.
5. **Adopt glass containers for custom controls only.** Floating, top-level controls: `glassEffect`, grouped in one `GlassEffectContainer`, `glassEffectID` with a namespace (`@Namespace` `[apple-docs]`) for morphs, `.interactive` for tappable custom controls. No glass in the content layer.
6. **Fix shapes.** Continuous corners everywhere (`layer.cornerCurve = .continuous` in UIKit; replace `.cornerRadius()` with `.clipShape(.rect(cornerRadius:))`); concentric corners for nested shapes; capsule on phone layouts with extra margin; fallback radius for dual-use components. `[talk: Get to know the new design system, 2025]` `[apple-docs]`
7. **Replace icon-colouring habits.** Icons are monochrome in toolbars; `tint` only for meaning.
8. **Add fallbacks** with `#available` for every glass API if the target is below 26.
9. **Test accessibility settings:** Reduce Transparency, Increase Contrast, Reduce Motion, Dark Mode, largest Dynamic Type, VoiceOver (see Verify). `[talk: Meet Liquid Glass, 2025]`

Review checklist for custom glass `[apple-docs]`: availability check with fallback · several glass views share one container · `glassEffect` is the last modifier after layout and appearance modifiers · `interactive` only where the user can touch · shapes and tints consistent across related elements · `glassEffectID` only when the hierarchy actually animates · hit-testing on the whole glass area may need `contentShape` `[apple-docs]`.

## iOS 27 changes in code

From the WWDC26 talks. Recompiling picks up the refreshed glass look and the new Liquid Glass tint slider with no code; do not hard-code values. `[talk: What's new in SwiftUI, 2026]`

Names for toolbar priorities, overflow, pinned item, minimise, prominent tab, iPhone sidebar and menu icons are in the map above. Not repeated there:

- **Scroll edge `.automatic` has its own look.** Re-check `.soft` overrides; AppKit automatic goes hard with free-floating title text. `[talk: Modernize your UIKit app, 2026]` `[talk: Modernize your AppKit app, 2026]`
- **Resizable iPhone apps:** size classes, resize handles in Xcode 27 Live Previews; UIKit `registerForTraitChanges`, no main-screen references, `UIRequiresFullscreen` now means discrete resizing. `[talk: Modernize your UIKit app, 2026]`
- **`@State` of reference types** is initialised once; an error appears if a default value is also assigned in `init` (remove the default). `[talk: What's new in SwiftUI, 2026]`

- **Scene lifecycle is required in UIKit.** Without it the app no longer launches. `[talk: Modernize your UIKit app, 2026]`

## Resizing and iPhone Duo checklist

Treat window size as changeable for the life of a scene. iPhone apps resize in 27 (iPhone Mirroring, iPhone-only apps on iPad); iPhone Duo is a folding iPhone with an outer and an inner display. `[talk: Modernize your UIKit app, 2026]` `[designing-for-iphone-duo]`

**Layout decisions**
- [ ] Layout depends on size classes or the view's own size, never on idiom, orientation, a fixed breakpoint or a global screen. A portrait-only policy does not guarantee a narrow window on Duo's inner display. `[talk: Modernize your UIKit app, 2026]` `[community: twostraws]`
- [ ] `== .regular` for the expanded layout; no forced size-class overrides. `[community: twostraws]`
- [ ] Every feature stays available at every size: more width exposes more of the hierarchy, never different functionality. `[designing-for-iphone-duo]`
- [ ] Selections and navigation paths live above any size-class branch, so state survives a fold. `[community: twostraws]`
- [ ] Screens that assume everything fits (setup, purchase, intro) scroll or use a fallback layout; the outer display is wide and short. `[community: twostraws]`

**Chrome**
- [ ] System `TabView`, toolbars, sheets, popovers, alerts: they move vertical and clear the cameras on Duo; custom bars don't. `[designing-for-iphone-duo]` `[apple-docs]`
- [ ] Set visibility priorities (whole groups first) and use the system overflow. Don't override default bar placement. `[designing-for-iphone-duo]`
- [ ] Choose which to preserve when space is short: navigation-focused → toolbar overflows (default); task-focused → minimise the tab bar via `toolbarVerticalCompressionBehavior`. `[designing-for-iphone-duo]`

**Safe areas and geometry**
- [ ] No padding imitating a safe-area inset; `ignoresSafeArea` for backgrounds only; `safeAreaInset`/`safeAreaBar` for pinned bars. `[apple-docs]`
- [ ] `backgroundExtensionEffect()` for imagery behind sidebars and vertical bars. `[sidebars]`
- [ ] Fixed corner radii don't match Duo's outer display (its four corners differ): use concentric shapes next to screen or sheet edges. `[community: twostraws]`

**Fold and cameras (27.1)**
- [ ] Choose the technique by screen structure: rows that push screens → `NavigationSplitView`; cards or feeds → two-column reflow with the gutter over a vertical fold; two peer regions → `ArrangementView`; custom edge-to-edge chrome → `reservedRegions`. `[apple-docs]` `[talk: Strike a pose with adaptive layouts on iPhone Duo, 2026]`
- [ ] `ArrangementView`: `.split` for a main/detail pair (neither obscured); `.overlay` for foreground over background. Keep navigation containers outside it; never put it inside `List` or `ScrollView`. `[talk: Strike a pose with adaptive layouts on iPhone Duo, 2026]`
- [ ] Continuously scrolling content (articles, feeds, lists) doesn't displace around the fold. `[talk: Strike a pose with adaptive layouts on iPhone Duo, 2026]`
- [ ] Read reserved regions via `GeometryReader` or `onGeometryChange`; check whether a region is active; keep controls clear of active camera (occlusion) regions. `[talk: Strike a pose with adaptive layouts on iPhone Duo, 2026]`
- [ ] Inner-display bars: `toolbarVerticalEdge`, `axisBehavior`, `toolbarVerticalBehavior(.disabled)` are `[apple-docs]`: verify; the opt-out is for few cases (a dial pad, a full-screen player).
- [ ] Test every screen, sheet and popover on both displays in all rotations, with Split View and a right-to-left language. `[community: twostraws]`

## Review output contract

Adapted from twostraws. `[community: twostraws]`

- **Report only genuine problems.** No nitpicks, no invented issues. Include deprecated API as findings.
- **Suggest unrelated modernisation separately.** During feature work, finish the requested change and list modernisation afterwards; don't apply it unasked.
- **Check the deployment target first**; don't recommend an API the target can't run unless the fix includes an availability branch.
- **Group findings by file; skip clean files.** For each finding give: file and line · the rule (named, e.g. "Use `Button` instead of `onTapGesture`") · before/after code · the source tag.
- **End with a prioritised summary,** highest impact first, each line tagged by area (accessibility, glass, structure, deprecated API, adaptivity).

```
### ProfileView.swift
**Line 24: Give the icon-only button a text label so VoiceOver can read it.** [buttons]
// Before
Button(action: add) { Image(systemName: "plus") }
// After
Button("Add", systemImage: "plus", action: add)

### Summary
1. Accessibility (high): the add button has no label (line 24).
2. Glass (high): cards use glassEffect in the content layer (line 58).
3. Deprecated API (medium): foregroundColor (line 31).
```

For the overall design review (severity scale, report template) use `review.md`; for look-and-feel mistakes use `anti-patterns.md`.

## Verify

1. **Previews:** light and dark, and at the largest Dynamic Type size (accessibility sizes), for every screen. Xcode 27 Live Previews have resize handles for interactive resizing. `[talk: What's new in SwiftUI, 2026]`
2. **Accessibility Inspector** (HIG link `accessibility-inspector`) on custom controls: label, value, traits, actions. `[accessibility]`
3. **VoiceOver pass:** each custom control announces purpose, value, available action and feedback; Voice Control and Switch Control reach the same actions via custom actions. `[talk: Refine accessibility for custom controls, 2026]`
4. **Settings sweep:** Reduce Motion, Reduce Transparency, Increase Contrast, Differentiate Without Color, the user's Liquid Glass look. `[materials]` `[talk: Meet Liquid Glass, 2025]`
5. **Resizing:** iPad window resizing and Split View; iPhone resize mode in Device Hub or Previews; iPhone Mirroring and iPhone-on-iPad on real devices; Duo poses where available. `[talk: Modernize your UIKit app, 2026]`
6. **Tap targets:** at least 44x44 pt on iOS (60x60 pt in visionOS). `[buttons]` `[accessibility]`
7. **Run the audit script:** `python3 scripts/audit.py <path>` and read the findings against this file's pairs.
8. **State what you could not test** (for example fold and rotation poses on Duo, which need manual device or simulator interaction). `[community: twostraws]`
