# Build brief W17: `scripts/audit.py` — a static HIG lint for SwiftUI/UIKit and web code

Start no subagents. Python 3.8+ standard library only. Write only these files:
- `apple-design/scripts/audit.py`
- `tests/test_audit.py`
- `tests/fixtures/` (sample files: at least `bad.swift`, `good.swift`, `bad.css`, `good.css`, `bad.html`, `bad.tsx`)

## Context
This script belongs to a Claude skill that designs and reviews UI "the Apple way" using Apple's Human Interface
Guidelines (HIG). An AI agent runs it on a project to find likely HIG problems quickly, then reads each hit before
reporting it. Findings are **leads, not verdicts**: favour precision over recall, avoid noisy rules, and print the
fix with each finding. A sibling script, `apple-design/scripts/contrast.py`, already exists: import its `parse()` and
`ratio()` functions (add the scripts dir to `sys.path`) for the contrast rule — do not modify contrast.py.

## CLI
```
audit.py <path> [<path>...] [--json] [--min-severity low|medium|high] [--rules SW001,WB003] [--strict]
```
- Walk directories; skip `.git`, `node_modules`, `build`, `dist`, `.next`, `Pods`, `DerivedData`, `.build`, `vendor`,
  minified files (`*.min.*`), and files over 1 MB.
- Languages by extension: Swift (`.swift`); web (`.css .scss .sass .less .html .htm .jsx .tsx .js .ts .vue .svelte`).
- Text output: group by file; each finding as `path:line  [SEVERITY] RULE  message` then an indented `fix:` line and
  `hig:` slug(s). End with counts by severity and rule, and the reminder line:
  "Heuristic findings — open each location and confirm before reporting it."
- `--json` prints a list of objects `{file, line, rule, severity, message, fix, hig}`.
- Exit code 0, unless `--strict` and at least one high finding (then 1).
- `--list-rules` prints the rule table.

## Rules (implement all; each has id, severity, message, fix, hig slug)
Swift:
| id | sev | detect | fix | hig |
|---|---|---|---|---|
| SW001 | medium | hard-coded colours: `Color(red:`, `Color(hex:`, `UIColor(red:`, `NSColor(red:`, `#colorLiteral` | semantic system colours or asset-catalog colours with dark and increased-contrast variants | color, dark-mode |
| SW002 | high | fixed font sizes: `.font(.system(size:` without `relativeTo:` on the same line; `UIFont.systemFont(ofSize:` / `UIFont(name:` in a file with no `UIFontMetrics` | text styles (`.body`, `.headline`…) or `@ScaledMetric` / `UIFontMetrics` so Dynamic Type works | typography |
| SW003 | low | `.foregroundColor(` | `.foregroundStyle(` | color |
| SW004 | medium | `.frame(width: N, height: M)` with N or M < 44 within 4 lines after `Button` or `.onTapGesture` | keep the hit region at least 44x44 pt (60x60 pt in visionOS); use `.contentShape` or padding | buttons, accessibility |
| SW005 | high | icon-only `Button` whose label is only `Image(systemName:` (within 4 lines) with no `Text(`, no `Label(` and no `.accessibilityLabel` within 6 lines | `Button("Add Item", systemImage: "plus", action:)` or add `.accessibilityLabel` | accessibility |
| SW006 | low | `.ignoresSafeArea(` or `.edgesIgnoringSafeArea(` | let only backgrounds extend under bars; keep controls and text inside the safe area | layout |
| SW007 | medium | `UIScreen.main` | read size from the view/scene (geometry, trait collection `displayScale`); iPhone apps are resizable in iOS 27 | layout |
| SW008 | medium | `userInterfaceIdiom` used near layout code (`==` or `switch`) | lay out by size class / available width, not device idiom or orientation | layout |
| SW009 | medium | `.glassEffect(` inside a `ForEach` or `List` block, or more than 4 `.glassEffect(` in one file | Liquid Glass is for the functional layer (controls, bars), not content rows or cards; use standard materials or plain surfaces | materials |
| SW010 | medium | custom bar backgrounds: `.toolbarBackground(` with a colour, `UINavigationBarAppearance` / `UITabBarAppearance` setting `backgroundColor` | remove bar backgrounds; put colour in the content layer and let the system glass handle bars | toolbars, tab-bars |
| SW011 | medium | `.repeatForever` or long custom animations in a file with no `accessibilityReduceMotion` | respect Reduce Motion: read `@Environment(\.accessibilityReduceMotion)` and swap motion for a fade or nothing | motion, accessibility |
| SW012 | medium | `.onTapGesture` attached to `Text(` / `Image(` / `HStack` | use `Button` so it gets accessibility traits, focus and press states | buttons, accessibility |
| SW013 | low | pre-2025 system blue/red/orange hex (`007AFF`, `FF3B30`, `FF9500`) | use system colours (`Color.blue`/`.tint`) — 2025 values changed | color |
| SW014 | medium | `.preferredColorScheme(.light` or `.dark` on a root view, `overrideUserInterfaceStyle` | support both appearances; don't force one app-wide | dark-mode |
| SW015 | low | `NavigationView` | `NavigationStack` or `NavigationSplitView` | navigation (layout) |
| SW016 | low | symbol `line.3.horizontal` used in a `Button` (hamburger) | prefer a tab bar or sidebar for top-level navigation | tab-bars, sidebars |

Web:
| id | sev | detect | fix | hig |
|---|---|---|---|---|
| WB001 | high | `font-size` below 11px (px, or rem/em × 16 below 11) | 11 pt is the iOS minimum and 17 pt the default body size; use ≥ 11px and body ≈ 17px | typography |
| WB002 | high | viewport meta with `user-scalable=no` or `maximum-scale=1` | allow zoom | accessibility |
| WB003 | high | `outline: none` / `outline: 0` in a file that has no `:focus-visible` | keep a visible focus ring (`:focus-visible`) | accessibility, keyboards |
| WB004 | medium | `backdrop-filter` without `-webkit-backdrop-filter` in the same rule block | add the `-webkit-` prefix for Safari | materials |
| WB005 | medium | `backdrop-filter` in a file with no `prefers-reduced-transparency` and no `@supports not (backdrop-filter` | provide an opaque fallback for Reduce Transparency and unsupported browsers | materials, accessibility |
| WB006 | medium | `animation:`/`@keyframes`/`transition:` (non-zero duration) in a file with no `prefers-reduced-motion` | add a `prefers-reduced-motion: reduce` block | motion |
| WB007 | medium | per stylesheet set: no `prefers-color-scheme` and no `color-scheme` anywhere in the scanned web files (report once, on the first stylesheet) | support Dark Mode with tokens | dark-mode |
| WB008 | low | pre-2025 Apple hexes (`#007AFF`, `#FF3B30`, `#FF9500`, `#5856D6`, `#AF52DE`, case-insensitive) | 2025 values: blue `#0088FF`, red `#FF383C`, orange `#FF8D28`, indigo `#6155F5`, purple `#CB30E0` — and use increased-contrast variants for small text | color |
| WB009 | medium | in a rule whose selector mentions `button`, `.btn`, `[role=button]`, `a.` or `.icon-button`: `height:`/`min-height:`/`width:` below 44px | hit target ≥ 44×44 px (pad the target if the visual is smaller) | buttons, accessibility |
| WB010 | high | `@font-face` whose `src` loads SF Pro / SF Compact / New York font files (`SF-Pro`, `SFPro`, `SF Pro`, `NewYork`) | don't ship Apple's fonts on the web; use `system-ui, -apple-system, BlinkMacSystemFont` stacks | typography (licensing) |
| WB011 | high | the Apple logo character U+F8FF, or file names/strings like `apple-logo` | never use the Apple logo in your UI | branding |
| WB012 | medium | `viewport-fit=cover` in a file set with no `env(safe-area-inset` | pad with `env(safe-area-inset-*)` | layout |
| WB013 | medium | `opacity: 0` (or `visibility: hidden`) revealed only by `:hover` (a `:hover` rule setting opacity 1) in a file with no `:focus-within`/`:focus-visible` | reveal on focus too, and keep it reachable by touch (iPad and touch Macs) | pointing-devices |
| WB014 | high | within one rule block having both `color:` and `background(-color):` as hex/rgb values: contrast below 4.5:1 (3:1 if the block has `font-size` ≥ 18px or `font-weight` ≥ 600) | raise contrast; check with `scripts/contrast.py` | accessibility, color |

CSS parsing can be simple (regex over rule blocks `selector { … }`, tolerate nesting by not crashing); JSX/TSX
style objects (`fontSize: 10`, `outline: 'none'`) should be caught for WB001/WB003 where easy. Never crash on odd
input: wrap per-file processing and report unreadable files as a note.

## Tests (`python3 -m unittest discover -s tests`)
- Each rule fires on its bad fixture line and not on the good fixtures (good.swift / good.css should produce zero
  findings at medium and above).
- JSON output parses; `--min-severity high` filters; `--rules` filters; `--strict` sets exit code.
- Contrast rule: `color: #999; background: #fff` fires; `color: #1d1d1f; background: #fff` doesn't.

## Done means
`python3 -m unittest discover -s tests -v` passes from the project root
(the project root), and `python3 apple-design/scripts/audit.py tests/fixtures`
prints sensible grouped output. Reply with: files written, test results (paste the summary line), and any rule you
had to simplify.
