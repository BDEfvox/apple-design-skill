# Design review: SettingsView.swift (iOS 26)

**Summary.** This is a utility screen. It lets someone change a few app preferences, open sub-pages and sign out. **Rating: Critical issues.** Several problems come from fighting the system instead of using it. The rows are hand-built and wrapped in glass. The navigation bar is painted blue. The sign-out button has no label. The screen is also pinned to light mode and to a fixed width. Most of the fixes are deletions. If you use `NavigationLink`, `Label`, semantic colours and a labelled `Button`, you get Liquid Glass, Dynamic Type, Dark Mode and VoiceOver without extra code.

**What I checked.** I read the source and ran the skill's static lint, `audit.py` (13 hits, each confirmed by hand). I computed contrast from the literal colour values. I confirmed that `toolbarBackground` and `glassEffect` exist in Apple's API index. **I could not check** rendering, Dynamic Type reflow, VoiceOver order, or how the screen looks on a device. Those need a build.

Citations use the form `slug › Heading` (HIG page) or `[talk]`. Anything marked *judgment* is my reasoning, not an Apple rule.

---

## Critical (accessibility)

### 1. The sign-out button has no accessible name (`SettingsView.swift:42-47`)
- **What:** The button is a bare `Image(systemName:)` in a 30×30 frame with no title and no `accessibilityLabel`. VoiceOver reads the raw symbol name, and Voice Control has nothing to say. It is also a prominent red button that signs the user out with one tap and no confirmation.
- **Why:** `accessibility`: every control needs an accessible name, icon-only buttons especially. `buttons`: never give the primary role to a destructive action.
- **Fix:** Use a normal list row with a text title and the destructive role.
  ```swift
  Section {
      Button("Sign Out", role: .destructive, action: signOut)   // red text, full-width row
  }
  ```
  - Drop `.borderedProminent` and `.tint(.red)`. The role already makes the text system red.
  - If signing out can lose unsynced data, add a `confirmationDialog`. If it is cheap to undo (the user can just sign back in), skip the dialog. HIG: confirm only destructive, hard-to-reverse actions.

### 2. Row labels fail text contrast (`SettingsView.swift:27-28`)
- **What:** The row text is a hard-coded `Color(red: 0.55, green: 0.55, blue: 0.58)`, about `#8C8C94`, at 15 pt. Computed with `contrast.py`:

  | Background | Ratio | Needed |
  |---|---|---|
  | White | **3.34:1** | 4.5:1 |
  | Grouped list background `#F2F2F7` (what `List` actually uses) | **2.99:1** | 4.5:1 |

  The text is also grey when it should be the primary label. These rows are the screen's main content, not captions. The colour looks like a faded cousin of the old `secondaryLabel`, and it doesn't adapt to Dark Mode or Increased Contrast.
- **Why:** `accessibility`: 4.5:1 for text up to 17 pt. `color`: use semantic colours that adapt.
- **Fix:** Remove the colour, so the text uses the default `.primary` label colour.
  ```swift
  Text(row)    // primary label colour; no .foregroundColor, no .font(.system(size:))
  ```
  Use `.foregroundStyle(.secondary)` only for genuinely secondary text such as a value on the trailing side.

### 3. Fixed font size ignores Dynamic Type (`SettingsView.swift:27`)
- **What:** `.font(.system(size: 15))` does not scale. People who set a larger text size get no change on the main labels. 15 pt is also below the iOS body size of 17 pt.
- **Why:** `typography`: use text styles that scale. iOS body is 17 pt.
- **Fix:** Delete the line. `List` rows already use `.body`. If you need explicit sizing, use `.font(.body)`.

### 4. Tappable rows are not buttons (`SettingsView.swift:25-34`)
- **What:** `HStack` + `.onTapGesture` is not exposed to VoiceOver as a button. It has no focus, pointer or keyboard behaviour. There is no press highlight, so tapping gives no feedback. The tap area may also not cover the whole row (`Spacer` is hit-testable only when a `contentShape` is set).
- **Why:** `buttons`, `accessibility` (and `swiftui.md` pair 4).
- **Fix:** Use `NavigationLink`. It gives the chevron, the highlight, the traits and the full-row hit target for free (see #6).

---

## High

### 5. Liquid Glass applied to list rows (`SettingsView.swift:33`)
- **What:** `.glassEffect()` on each `HStack` puts glass in the content layer. Five glass pills inside an inset-grouped `List` fight the list's own row backgrounds. They also sit inside a scroll view where glass can't sample cleanly. The result looks like "glassmorphism", the exact thing the new design avoids.
- **Why:** `materials`: Liquid Glass belongs to the functional layer (bars, floating controls). Lists, rows and backgrounds use standard materials or plain colour. `[talk: Meet Liquid Glass, 2025]`
- **Fix:** Remove it. A plain `List` row already looks right on iOS 26. The glass you do want here comes for free: the nav bar, the tab bar and the toggle thumb while it is touched.

### 6. Hand-built chevron rows instead of `NavigationLink` (`SettingsView.swift:24-35`)
- **What:** `rows` is a string array. The rows do nothing (`open(row)` is empty), have no destinations, and use a manual `chevron.right` with no weight or colour matching.
- **Fix:** Give each row a real destination and an SF Symbol. `Label` is the system pattern for icon + text.
  ```swift
  Section {
      NavigationLink("Account",    value: SettingsPage.account)
      NavigationLink("Privacy",    value: SettingsPage.privacy)
      NavigationLink("Storage",    value: SettingsPage.storage)
      NavigationLink("Appearance", value: SettingsPage.appearance)
      NavigationLink("About",      value: SettingsPage.about)
  }
  .navigationDestination(for: SettingsPage.self) { SettingsDetail(page: $0) }
  ```
  If you want icons, use `Label("Account", systemImage: "person.crop.circle")`.
- **Why:** `lists-and-tables`; system components first (`branding`, `swiftui.md`).

### 7. Custom blue navigation-bar background (`SettingsView.swift:51-52`)
- **What:** `toolbarBackground(Color(red:0.1, green:0.3, blue:0.9), for: .navigationBar)` plus `.visible` forces an opaque `#1A4DE6` bar. This replaces the glass bar and the scroll-edge effect. The bar also now needs light title text, and the large title and any toolbar buttons will pick up poor contrast. White on this blue is 6.47:1, which passes, but only for text that is set white; system-tinted buttons will not be.
- **Why:** `toolbars`, `materials`. In iOS 26, tinted or opaque bars fight the glass. `[talk: Build a SwiftUI app with the new design, 2025]`
- **Fix:** Delete both modifiers. Put the brand colour in content (a header, the tint, an icon), not in the bar. To brand the whole app, set the accent colour in the asset catalog or use `.tint(...)` at the root.

### 8. `UIScreen.main.bounds.width` pins the layout (`SettingsView.swift:53`)
- **What:** `.frame(width: UIScreen.main.bounds.width)` hard-sets the width to the main screen. That is wrong in iPad windows, Split View, iPhone Mirroring and other resizable environments. `UIScreen.main` is also deprecated. On iPhone it is redundant, because `List` already fills the width.
- **Why:** `layout` and `swiftui.md` pair 9. iPhone apps become resizable in iOS 27, so size must come from the view, not the screen.
- **Fix:** Delete the line. If you need a relative size, use `.containerRelativeFrame(.horizontal)`.

### 9. App forced to light mode (`SettingsView.swift:12`)
- **What:** `.preferredColorScheme(.light)` overrides the user's system setting. In Dark Mode (a common choice, and Auto at night) the app stays white. It also hides the fact that the grey labels would pass in dark (5.10:1 on `#1C1C1E`) but not in light.
- **Why:** `color` / dark-mode: support both appearances. `swiftui.md` pair 10.
- **Fix:** Remove it. Use `.environment(\.colorScheme, .dark)` only in previews.

### 10. "New" is a tab that performs an action (`SettingsView.swift:8-10`)
- **What:** The second tab posts a notification when tapped and otherwise shows `Text("Compose")`. Tabs navigate between sections; they don't run actions. The `onTapGesture` on a `Text` isn't even the tab's content area. The first tab is also "Settings", so a two-tab bar holds one real section and one action.
- **Why:** `tab-bars`: tabs navigate, they don't act.
- **Fix:** Make Compose a toolbar button on whatever screen owns the content (`ToolbarItem(placement: .primaryAction)`), or a real destination tab. Settings usually sits inside a main section or behind a profile button rather than being a tab by itself (*judgment*; a Settings tab is allowed).
  ```swift
  .toolbar {
      ToolbarItem(placement: .primaryAction) {
          Button("New", systemImage: "plus") { showComposer = true }
      }
  }
  ```

---

## Medium

### 11. Deprecated and outdated APIs
| Line | Issue | Fix |
|---|---|---|
| 5-6 | `TabView { … .tabItem { } }` and `NavigationView` | `TabView { Tab("Settings", systemImage: "gearshape") { NavigationStack { SettingsView() } } }`. `Tab` is the current API, and `NavigationView` is deprecated. |
| 28 | `.foregroundColor` | Deleted by #2. In general use `.foregroundStyle`. |
| 7 | `"gear"` symbol | `gearshape` is the standard Settings glyph. *Judgment.* |

### 12. Glass needs a fallback if you deploy below iOS 26
You said the app is iOS 26, so there is no issue once #5 removes the glass. If you later add custom glass, guard it with `#available(iOS 26, *)` and provide a `Material` fallback (`swiftui.md` pair 13).

### 13. Toggles have no explanation
"Sync over cellular" can use data. Add a footer so the user knows the consequence: `Section { … } footer: { Text("Large files may use mobile data.") }`. `writing`, `settings` (*judgment on the exact copy*).

---

## Low

- **Section grouping and headers.** Three unlabelled sections is fine for five rows. If you add more, give them headers ("General", "Account"). *Judgment.*
- **"Appearance" row.** HIG `settings`: don't duplicate systemwide settings. If this only means light/dark, defer to the system. If it controls app-specific themes, keep it.
- **Cut the number of settings.** HIG `settings`: fewer is better, with sensible defaults. Check whether "Storage" and "About" belong as top-level rows.
- **Copy.** "Sync over cellular" is clear. Consider "Use Cellular Data for Sync" so the label says what the toggle does (*judgment*).

---

## Craft notes
This is a deliberately quiet utility screen, which is the right register. It doesn't need a signature moment. The custom blue bar and the glass pills look like attempts at one, and both should go. If you want personality, put it in the accent tint and the icons.

## What works
- `Toggle` rows inside `List` sections are the right components and need no changes.
- Grouping preferences (toggles) apart from navigation and from the account action is the right structure.
- Local `@State` for the toggles is fine for a prototype (persist with `@AppStorage` later).

## Suggested rewrite of `SettingsView`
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

    var body: some View {
        List {
            Section {
                NavigationLink("Account",    value: SettingsPage.account)
                NavigationLink("Privacy",    value: SettingsPage.privacy)
                NavigationLink("Storage",    value: SettingsPage.storage)
                NavigationLink("Appearance", value: SettingsPage.appearance)
                NavigationLink("About",      value: SettingsPage.about)
            }
            Section {
                Toggle("Notifications", isOn: $notifications)
                Toggle("Sync over cellular", isOn: $syncOverCellular)
            }
            Section {
                Button("Sign Out", role: .destructive, action: signOut)
            }
        }
        .navigationTitle("Settings")
        .navigationDestination(for: SettingsPage.self) { SettingsDetail(page: $0) }
    }

    func signOut() {}
}
```
This removes every Critical and High finding above except #10, which depends on what "New" is meant to do.

## Not verified
- Rendering, Dynamic Type reflow at accessibility sizes, VoiceOver reading order, Reduce Transparency, Increase Contrast, and dark-mode appearance. All need a build or previews.
- The real background colour behind the rows. I used the standard grouped background (`#F2F2F7`) and white as the two likely cases.
- Your deployment target. I assumed iOS 26 only, as you said. `Tab` and `glassEffect` need iOS 18 and 26 respectively.
