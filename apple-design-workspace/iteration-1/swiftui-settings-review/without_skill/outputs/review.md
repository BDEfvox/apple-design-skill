# Settings screen review (iOS 26, SwiftUI)

Reviewed: `SettingsView.swift` (`RootView` + `SettingsView`). Ordered most important first. I read the code only and did not build or run it, so the fixes below are untested.

## Summary

The biggest problems are accessibility and interaction. The navigation rows are not real controls, the sign-out button has no label, and the layout is hard-coded to screen width. After that come design choices that fight iOS 26 (Liquid Glass on content rows, a custom blue nav bar, a forced light mode). The rest is deprecated API and polish.

---

## 1. Navigation rows are `HStack` + `onTapGesture`, not real controls (critical)

```swift
HStack { Text(row) ... Spacer(); Image(systemName: "chevron.right") }
    .onTapGesture { open(row) }
```

- VoiceOver doesn't announce these as buttons, and Switch Control, Full Keyboard Access and Voice Control can't activate them.
- There is no pressed/highlight state.
- Only the text and chevron are tappable. The `Spacer` area is not hit-testable without `.contentShape`.
- The chevron is drawn by hand. It won't mirror in right-to-left languages and won't match the system's.

**Fix:** use `NavigationLink` (or a `Button` for in-place actions) and let `List` draw the disclosure indicator.

```swift
enum SettingsRoute: String, CaseIterable, Hashable { case account, privacy, storage, appearance, about }

ForEach(SettingsRoute.allCases, id: \.self) { route in
    NavigationLink(value: route) {
        Label(route.title, systemImage: route.symbol)
    }
}
.navigationDestination(for: SettingsRoute.self) { DestinationView(route: $0) }
```

## 2. Sign-out button is icon-only, tiny, and badly styled (critical)

```swift
Button(action: signOut) { Image(systemName: "rectangle.portrait.and.arrow.right").frame(width: 30, height: 30) }
    .buttonStyle(.borderedProminent).tint(.red)
```

- It has no text and no accessibility label, so VoiceOver reads only the symbol name.
- The 30×30 frame is below the 44×44 pt minimum touch target.
- A filled red prominent button inside a `List` section looks wrong. Sign out is a secondary, destructive action.
- It has no `.destructive` role and no confirmation. Signing out by accident is easy.

**Fix:** use a full-width text row with a destructive role and confirm it.

```swift
Section {
    Button("Sign Out", role: .destructive) { showSignOutConfirm = true }
}
.confirmationDialog("Sign out of your account?", isPresented: $showSignOutConfirm, titleVisibility: .visible) {
    Button("Sign Out", role: .destructive, action: signOut)
}
```

## 3. `.glassEffect()` applied to list rows (high)

In iOS 26, Liquid Glass belongs to the navigation and controls layer (bars, toolbars, floating buttons). Apple's guidance is not to put it on content. Here it sits on every row inside a `List`, which already supplies its own grouped, inset background. The glass layers on top of that and gives you blurred rows with unclear contrast and no system selection behavior.

**Fix:** remove `.glassEffect()` from the rows. Standard `List`/`Form` styling already adopts the iOS 26 look. Use `.glassEffect()` only on custom floating controls.

## 4. Hard-coded frame breaks adaptive layout (high)

```swift
.frame(width: UIScreen.main.bounds.width)
```

- This breaks iPad, Split View, Slide Over, Stage Manager windows and rotation, and it can overflow or clip the list.
- `UIScreen.main` has been deprecated since iOS 16.

**Fix:** delete it. `List` fills the available space.

## 5. Fixed font size and low-contrast gray text (high)

```swift
.font(.system(size: 15))
.foregroundColor(Color(red: 0.55, green: 0.55, blue: 0.58))
```

- A fixed point size ignores Dynamic Type, so large accessibility text sizes won't apply.
- Row titles are the main content but are drawn in a fixed mid-gray (about 3:1 against white, below the 4.5:1 minimum for body text). That gray is also static, so it doesn't adapt to dark mode.
- `.foregroundColor` is deprecated.

**Fix:** use `Text(row)` with the default body style and primary color. Reserve `.secondary` for detail text or values. If you need a custom size, use `@ScaledMetric` or a text style.

## 6. Forced light mode (medium-high)

```swift
.preferredColorScheme(.light)
```

This overrides the user's system appearance, so dark-mode users get a bright UI. It also contradicts the "Appearance" row in your own settings list.

**Fix:** remove it. If Appearance offers Light/Dark/System, apply `.preferredColorScheme` only when the user picks Light or Dark, and pass `nil` for System.

## 7. Custom blue navigation bar background (medium-high)

```swift
.toolbarBackground(Color(red: 0.1, green: 0.3, blue: 0.9), for: .navigationBar)
.toolbarBackground(.visible, for: .navigationBar)
```

iOS 26 bars are translucent Liquid Glass, and the large title and scroll edge effect depend on that. A solid saturated bar flattens the effect. The default black/primary title text on mid-blue also has poor contrast, and the blue is hard-coded with no dark-mode variant.

**Fix:** remove both modifiers. Express brand color through `.tint(...)` on the app or view instead.

## 8. "Compose" is a tab (medium-high)

```swift
Text("Compose").onTapGesture { NotificationCenter.default.post(name: .init("compose"), object: nil) }
    .tabItem { Label("New", systemImage: "plus.circle.fill") }
```

- A tab is a destination. Composing is an action, and this tab doesn't show any destination: it posts a notification from a text view.
- Tapping the tab switches to an empty screen, then relies on a stringly-typed notification that nothing visible handles.
- The tap gesture is on the placeholder text rather than the tab, so it isn't even fired by the tab tap.
- The app has only two tabs, one of which is Settings.

**Fix:** put compose in a toolbar button on the relevant screen that presents a sheet (`ToolbarItem(placement: .primaryAction)`). If you want it prominent in iOS 26, use a toolbar button with the prominent glass style. Don't use `NotificationCenter` for UI navigation; use state or a router.

## 9. Deprecated and outdated API (medium)

- `NavigationView` is deprecated since iOS 16. Use `NavigationStack`.
- `.tabItem` still works, but the modern `Tab("Settings", systemImage: "gearshape") { ... }` API is preferred on iOS 18+ and adopts the iOS 26 tab bar behavior better.
- `foregroundColor` should become `foregroundStyle`.
- `"gear"` is fine, but `"gearshape"` is the symbol Apple uses for Settings.

## 10. Content and structure polish (low-medium)

- The rows have no leading icons. Settings rows with `Label` and SF Symbols are scannable and match the system Settings app.
- The sections have no headers or footers. A footer on the toggles would explain the behavior, for example "Sync over cellular may use mobile data."
- "Notifications" toggles local state only. If it controls push notifications, link to the system notification settings when permission is denied, via `UIApplication.openSettingsURLString`. The toggle should reflect the real authorization status.
- The `@State` values are not persisted. Use `@AppStorage` or a model so the choices survive relaunch.
- The `rows` strings double as identifiers. An enum (see #1) is safer and localizable.
- Strings are literals. Make sure they are localized (`LocalizedStringKey` is already the default for `Text`, but `open(row)` is called with the raw string).
- Add `.accessibilityIdentifier` values if you plan UI tests.

---

## Suggested rewrite (core structure)

```swift
struct RootView: View {
    var body: some View {
        TabView {
            Tab("Settings", systemImage: "gearshape") {
                NavigationStack { SettingsView() }
            }
        }
    }
}

struct SettingsView: View {
    @AppStorage("notifications") private var notifications = true
    @AppStorage("syncOverCellular") private var syncOverCellular = false
    @State private var showSignOutConfirm = false

    var body: some View {
        List {
            Section {
                ForEach(SettingsRoute.allCases, id: \.self) { route in
                    NavigationLink(value: route) { Label(route.title, systemImage: route.symbol) }
                }
            }
            Section {
                Toggle("Notifications", isOn: $notifications)
                Toggle("Sync over cellular", isOn: $syncOverCellular)
            } footer: {
                Text("Syncing over cellular may use mobile data.")
            }
            Section {
                Button("Sign Out", role: .destructive) { showSignOutConfirm = true }
            }
        }
        .navigationTitle("Settings")
        .navigationDestination(for: SettingsRoute.self) { DestinationView(route: $0) }
        .confirmationDialog("Sign out of your account?", isPresented: $showSignOutConfirm, titleVisibility: .visible) {
            Button("Sign Out", role: .destructive, action: signOut)
        }
    }
    func signOut() {}
}
```

This version drops the glass effect, the custom bar color, the forced scheme, the fixed frame and the fixed fonts. Rows become real links and sign-out becomes an accessible, confirmed destructive action.
