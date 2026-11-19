# Typography

> **Sources:** HIG `typography`, `accessibility` (snapshot 19 Nov 2026) ·
> Talks: The details of UI typography (2020), Meet the expanded San Francisco font family (2022), How to pick a custom font (2017) ·
> **Live check:** `python3 scripts/hig.py get typography`

Use this file to choose a typeface, pick a text style and size, scale for Dynamic Type, and set tracking and leading. Color of text is in `color.md`; symbols that sit beside text are in `icons-symbols-imagery.md`.

## Contents

- Rules in one screen
- System fonts
- Optical sizes, tracking, leading
- Default and minimum sizes
- Text styles: iOS/iPadOS, macOS, tvOS, watchOS, visionOS
- Emphasized weights
- Custom fonts and scaling
- Hierarchy
- Dynamic Type, truncation, large sizes
- Numbers
- Platforms
- Mistakes

## Rules in one screen

- **Use the system font and built-in text styles.** They give Dynamic Type, Bold Text and larger-accessibility-size support for free. `[typography]`
- **Follow the default/minimum size per platform, for custom and system fonts.** iOS/iPadOS 17/11 pt, macOS 13/10, tvOS 29/23, visionOS 17/12, watchOS 16/12. `[typography]`
- **Avoid Ultralight, Thin and Light.** Prefer Regular, Medium, Semibold or Bold. `[typography]`
- **Make hierarchy with weight, size and color**, and keep the relative hierarchy when text size changes. `[typography]`
- **Use as few typefaces as possible**, even in a heavily customized UI. `[typography]`
- **Let the system handle tracking and optical size** in running code; override only in exceptional cases. `[talk: The details of UI typography, 2020]`
- **Don't embed system fonts.** Reach them through `Font.Design` constants (`Font.Design.default` for the system font, `Font.Design.serif` for New York). `[typography]`

## System fonts

| Family | Use when | Source |
|---|---|---|
| **SF Pro** | System font in iOS, iPadOS, macOS, tvOS, visionOS. Default for UI text | `typography` |
| **SF Pro Rounded** (and SF Compact Rounded, SF Arabic Rounded) | Soft or rounded UI, or an alternative voice; Books and Reminders use it | `typography`, `talk: 2020` |
| **SF Compact** | System font in watchOS; optimized for narrow columns and small sizes. Complications use SF Compact Rounded | `typography`, `talk: 2022` |
| **SF Mono** | Monospaced text, code (Xcode, Swift Playgrounds) | `talk: 2022` |
| **New York (NY)** | Serif for editorial or long reading, alone or with SF. Available on iOS/iPadOS, tvOS, watchOS, and (via Mac Catalyst) macOS. In visionOS you must specify the type styles | `typography` |
| SF Arabic, SF Armenian, SF Georgian, SF Hebrew | Native-script UI text; SF Arabic and SF Arabic Rounded have nine weights and Arabic-specific optical sizes | `typography`, `talk: 2022` |

- SF Pro covers Latin, Greek and Cyrillic. For other scripts, have a **fallback plan** for consistency. `[talk: Meet the expanded SF font family, 2022]`
- Weights run Ultralight to Black; SF Pro also has Condensed, Compressed and Expanded widths. `[typography]` `[talk: 2022]`
- Fonts are variable and download from developer.apple.com/fonts. `[typography]`
- **Web:** CSS names `system-ui`, `ui-rounded`, `ui-serif`, `ui-monospace` map to the system families on Apple platforms. `[talk: The details of UI typography, 2020]` See `web.md`.

### Widths (SF Pro)

Width changes horizontal proportions only; vertical proportions and stem thickness stay consistent, so mixing is predictable. `[talk: 2022]`

| Width | Character | Use |
|---|---|---|
| Regular | Standard, most versatile | Default; use it when others aren't needed |
| Condensed | Narrower but comfortable | Fit more text without being overly present (News headline: 4 lines vs 5) |
| Compressed | Densest, flat-sided, graphic | Display and large headlines (News: 3 lines); too tight for long passages |
| Expanded | Wide, open | Display, small labels, captions, bylines; Maps uses it with loose tracking for large areas |

- **Styles near the center of the style map are neutral; extreme weight or width is expressive.** Use expressive ones for attention-getting places, not body copy. `[talk: 2022]`
- **Contrast in both width and weight** (for example Compressed + Expanded) makes stronger hierarchy than either alone; two or three styles are usually enough. `[talk: 2022]`
- **Always check legibility when leaving Regular width.** `[talk: 2022]`

## Optical sizes, tracking, leading

- **Optical size is automatic.** System fonts use dynamic optical sizes that merge Text and Display designs into one continuous design; you don't pick discrete Text or Display unless a design tool lacks variable-font support. `[typography]`
- **Text-to-Display transition:** SF Pro moves between **17 and 28 pt** (no hard break at 20 pt any more). In design comps, use the updated tracking values in that range; the old SF Text (<20 pt) / SF Display (20 pt+) split is superseded. `[talk: The details of UI typography, 2020]`
- **Smaller text gets more space between letters**, sturdier thin strokes and open apertures, which is why tracking is size-specific. `[talk: 2020, 2022]`
- **Mockups:** the running system adjusts tracking at every point size; in design tools you may need to apply it yourself from the table below. `[typography]`
- **Tracking ≠ kerning.** Use the tracking API (not kerning) when adjusting spacing in code: it can disable ligatures that clash. To fit a truncated string, prefer the system's tight tracking so size-specific tracking is applied, within a legibility-safe range. If custom tracking is unavoidable it must be size-specific. `[talk: 2020]`
- **Leading:** line height includes leading. Text styles bundle weight, size and leading; change leading with the style's tight/loose variants, not by hand. Tight reduces line height by 2 pt and loose adds 2 pt on iOS and macOS (1 pt on watchOS). Body at 22 pt line height becomes 20 (tight) or 24 (loose). `[talk: 2020]`
  - Loose leading helps wide columns or long passages; tight helps constrained heights such as list rows. **With three or more lines, avoid tight leading** even when height is limited. `[typography]` Build: `leading(_:)`.

### Tracking values (SF Pro; iOS, iPadOS, visionOS)

Tracking in 1/1000 em, and in points. Selected rows copied from the HIG; the full table (sizes 6–96) is in HIG `typography`. `[typography]`

| Size (pt) | Tracking (1/1000 em) | Tracking (pt) |
|---|---|---|
| 11 | +6 | +0.06 |
| 12 | 0 | 0.0 |
| 13 | -6 | -0.08 |
| 15 | -16 | -0.23 |
| 16 | -20 | -0.31 |
| 17 | -26 | -0.43 |
| 20 | -23 | -0.45 |
| 22 | -12 | -0.26 |
| 24 | +3 | +0.07 |
| 28 | +14 | +0.38 |
| 34 | +12 | +0.40 |
| 48 | +8 | +0.35 |
| 72 | +2 | +0.14 |
| 80 and up | 0 | 0 |

- Same SF Pro values apply to macOS and tvOS tables (small rounding differences appear between 52–53 pt). SF Pro Rounded, New York and watchOS SF Compact have their own tables in the HIG. `[typography]`
- Example for New York: 17 pt = -4 (-0.07 pt); 28 pt = -12 (-0.33 pt). SF Compact (watchOS): 16 pt = 0; 17 pt = -4 (-0.07 pt). `[typography]`
- Web equivalent: apply as `letter-spacing` in em (value/1000), size-specific. `[judgment]`

## Default and minimum sizes

| Platform | Default | Minimum |
|---|---|---|
| iOS, iPadOS | 17 pt | 11 pt |
| macOS | 13 pt | 10 pt |
| tvOS | 29 pt | 23 pt |
| visionOS | 17 pt | 12 pt |
| watchOS | 16 pt | 12 pt |

`[typography, accessibility]` Thin weights need larger-than-recommended sizes. `[typography]`

## Text styles: iOS, iPadOS

Dynamic Type table at **Large (default)**. Columns: size / leading in points; emphasized weight is what the bold trait produces. Point sizes assume 144 ppi at @2x and 216 ppi at @3x. `[typography]`

| Style | Weight | Size | Leading | Emphasized |
|---|---|---|---|---|
| Large Title | Regular | 34 | 41 | Bold |
| Title 1 | Regular | 28 | 34 | Bold |
| Title 2 | Regular | 22 | 28 | Bold |
| Title 3 | Regular | 20 | 25 | Semibold |
| Headline | Semibold | 17 | 22 | Semibold |
| Body | Regular | 17 | 22 | Semibold |
| Callout | Regular | 16 | 21 | Semibold |
| Subhead | Regular | 15 | 20 | Semibold |
| Footnote | Regular | 13 | 18 | Semibold |
| Caption 1 | Regular | 12 | 16 | Semibold |
| Caption 2 | Regular | 11 | 13 | Semibold |

### Other sizes (size / leading, pt)

All styles keep the same weights and emphasized weights as above. `[typography]`

| Style | xSmall | Small | Medium | **Large** | xLarge | xxLarge | xxxLarge |
|---|---|---|---|---|---|---|---|
| Large Title | 31/38 | 32/39 | 33/40 | **34/41** | 36/43 | 38/46 | 40/48 |
| Title 1 | 25/31 | 26/32 | 27/33 | **28/34** | 30/37 | 32/39 | 34/41 |
| Title 2 | 19/24 | 20/25 | 21/26 | **22/28** | 24/30 | 26/32 | 28/34 |
| Title 3 | 17/22 | 18/23 | 19/24 | **20/25** | 22/28 | 24/30 | 26/32 |
| Headline | 14/19 | 15/20 | 16/21 | **17/22** | 19/24 | 21/26 | 23/29 |
| Body | 14/19 | 15/20 | 16/21 | **17/22** | 19/24 | 21/26 | 23/29 |
| Callout | 13/18 | 14/19 | 15/20 | **16/21** | 18/23 | 20/25 | 22/28 |
| Subhead | 12/16 | 13/18 | 14/19 | **15/20** | 17/22 | 19/24 | 21/28 |
| Footnote | 12/16 | 12/16 | 12/16 | **13/18** | 15/20 | 17/22 | 19/24 |
| Caption 1 | 11/13 | 11/13 | 11/13 | **12/16** | 14/19 | 16/21 | 18/23 |
| Caption 2 | 11/13 | 11/13 | 11/13 | **11/13** | 13/18 | 15/20 | 17/22 |

### Larger accessibility sizes (size / leading, pt)

| Style | AX1 | AX2 | AX3 | AX4 | AX5 |
|---|---|---|---|---|---|
| Large Title | 44/52 | 48/57 | 52/61 | 56/66 | 60/70 |
| Title 1 | 38/46 | 43/51 | 48/57 | 53/62 | 58/68 |
| Title 2 | 34/41 | 39/47 | 44/52 | 50/59 | 56/66 |
| Title 3 | 31/38 | 37/44 | 43/51 | 49/58 | 55/65 |
| Headline | 28/34 | 33/40 | 40/48 | 47/56 | 53/62 |
| Body | 28/34 | 33/40 | 40/48 | 47/56 | 53/62 |
| Callout | 26/32 | 32/39 | 38/46 | 44/52 | 51/60 |
| Subhead | 25/31 | 30/37 | 36/43 | 42/50 | 49/58 |
| Footnote | 23/29 | 27/33 | 33/40 | 38/46 | 44/52 |
| Caption 1 | 22/28 | 26/32 | 32/39 | 37/44 | 43/51 |
| Caption 2 | 20/25 | 24/30 | 29/35 | 34/41 | 40/48 |

`[typography]` Headline is Semibold and the rest Regular at every size; emphasized weights match the Large table.

## Text styles: macOS

Point size at 144 ppi for @2x. macOS doesn't support Dynamic Type. `[typography]`

| Style | Weight | Size | Line height | Emphasized |
|---|---|---|---|---|
| Large Title | Regular | 26 | 32 | Bold |
| Title 1 | Regular | 22 | 26 | Bold |
| Title 2 | Regular | 17 | 22 | Bold |
| Title 3 | Regular | 15 | 20 | Semibold |
| Headline | Bold | 13 | 16 | Heavy |
| Body | Regular | 13 | 16 | Semibold |
| Callout | Regular | 12 | 15 | Semibold |
| Subheadline | Regular | 11 | 14 | Semibold |
| Footnote | Regular | 10 | 13 | Semibold |
| Caption 1 | Regular | 10 | 13 | Medium |
| Caption 2 | Medium | 10 | 13 | Semibold |

- **Match standard controls with the dynamic font variants** when necessary: control content (`controlContentFont(ofSize:)`), label (`labelFont(ofSize:)`), menu (`menuFont(ofSize:)`), menu bar (`menuBarFont(ofSize:)`), message (`messageFont(ofSize:)`), palette (`paletteFont(ofSize:)`), title (`titleBarFont(ofSize:)`), tool tips (`toolTipsFont(ofSize:)`), document text (`userFont(ofSize:)`), monospaced document text (`userFixedPitchFont(ofSize:)`), plus `systemFont(ofSize:)` and `boldSystemFont(ofSize:)`. `[typography]`
- Mac Catalyst: "Scale Interface to Match iPad" uses iOS sizes at 77%; "Optimize Interface for Mac" gives Mac-specific sizes. `[talk: 2020]`

## Text styles: tvOS

Point size at 72 ppi for @1x and 144 ppi for @2x. `[typography]`

| Style | Weight | Size | Leading | Emphasized |
|---|---|---|---|---|
| Title 1 | Medium | 76 | 96 | Bold |
| Title 2 | Medium | 57 | 66 | Bold |
| Title 3 | Medium | 48 | 56 | Bold |
| Headline | Medium | 38 | 46 | Bold |
| Subtitle 1 | Regular | 38 | 46 | Medium |
| Callout | Medium | 31 | 38 | Bold |
| Body | Medium | 29 | 36 | Bold |
| Caption 1 | Medium | 25 | 32 | Bold |
| Caption 2 | Medium | 23 | 30 | Bold |

## Text styles: watchOS

SF Compact. The HIG tables give size/leading in points; Large is the default for 40/41/42 mm; Small is the default for 38 mm; xLarge for 44/45/49 mm. There is no Callout or Subhead; Footnote 1 and Footnote 2 are the smallest styles. `[typography]`

**Large (default 40 mm/41 mm/42 mm)**

| Style | Weight | Size | Leading | Emphasized |
|---|---|---|---|---|
| Large Title | Regular | 36 | 38.5 | Bold |
| Title 1 | Regular | 34 | 36.5 | Semibold |
| Title 2 | Regular | 28 | 30.5 | Semibold |
| Title 3 | Regular | 19 | 21.5 | Semibold |
| Headline | Semibold | 16 | 18.5 | Semibold |
| Body | Regular | 16 | 18.5 | Semibold |
| Caption 1 | Regular | 15 | 17.5 | Semibold |
| Caption 2 | Regular | 14 | 16.5 | Semibold |
| Footnote 1 | Regular | 13 | 15.5 | Semibold |
| Footnote 2 | Regular | 12 | 14.5 | Semibold |

Body size/leading by Dynamic Type setting: xSmall 14/16.5 · Small (38 mm) 15/17.5 · Large 16/18.5 · xLarge (44/45/49 mm) 17/19.5 · xxLarge 18/20.5 · xxxLarge 19/21.5 · AX1 21/23.5 · AX2 22/24.5 · AX3 23/25.5. `[typography]` Other styles per size are in HIG `typography`.

## Text styles: visionOS

- SF Pro is the system font. visionOS uses **bolder versions of the Dynamic Type body and title styles** and adds **Extra Large Title 1 and Extra Large Title 2** for wide, editorial layouts. `[typography]`
- The HIG snapshot has **no size table for visionOS**; take sizes from the Apple Design Resources or the live page, and use the 17 pt default / 12 pt minimum above. Tracking uses the same table as iOS/iPadOS. `[typography]`

## Emphasized weights

Emphasized text styles keep the style's size and change the weight. In SwiftUI use `bold()`; in UIKit apply `traitBold` through `UIFontDescriptor`. Despite the trait's name, the actual weight is medium, semibold, bold or heavy depending on the style (see the Emphasized columns). `[typography]` `[talk: 2020]` The 2020 example: `title1` + bold trait gives SF Pro Bold; Calendar's month header and Mail's large title use emphasized styles. `[talk: 2020]`

## Custom fonts and scaling

- **Pick for the job and the impression.** Text faces need lower contrast, sturdier strokes and looser spacing at small sizes; display faces can take high contrast, extreme weights and tight spacing. Pair by clear contrast (size, weight or style), and start with two typefaces. `[talk: How to pick a custom font, 2017]`
- **Match scale across candidates by eye**, not by point size, since equal point sizes can look different. `[talk: 2017]`
- **A custom font must be legible and follow the size guidance.** Use larger sizes for thin weights. `[typography]`
- **A custom font must implement what system fonts do for free:** Dynamic Type and Bold Text. `[typography]`
- **Scale custom fonts to a text style.** UIKit: `UIFontMetrics` with the text style, then `scaledFont`, which also scales constants such as spacing. SwiftUI: `font(.custom` with the `relativeTo` parameter (defaults to body since iOS 14), `fixedSize` for a font that must not scale, and `ScaledMetric` for padding and other constants. `[talk: 2020]`
- **Different styles scale differently** (body, title 1 and footnote do not scale by the same amount); scale relative to the right style. `[talk: 2020]`
- **Third-party tracking:** since 2020, font vendors can embed tracking tables that the system applies if the font also has a STAT table. `[talk: 2020]`
- **Apply system design variants with the font descriptor** (`fontDescriptor withDesign` for UIKit and AppKit) to keep text style size, weight and line height while switching to rounded, serif or monospaced design; in SwiftUI, pass the design when constructing the font. `[talk: 2020]`
- **Unity games:** use Apple's Unity plug-ins for Dynamic Type, or offer another way to change text size. `[typography]`

## Hierarchy

- **Use text styles as the hierarchy.** Example: Mail uses large title for "Inbox", title for sender, subtitle for subject, body for preview. `[typography]`
- **Weight, size, color and (in SF Pro) width are the tools.** Prefer a regular-weight body with a semibold or bold emphasized step, rather than introducing a second family. `[judgment]`
- **Headlines usually look better tightly spaced** (display faces). `[talk: How to pick a custom font, 2017]`
- **Prioritize which text grows.** When someone increases text size, they want their content bigger, not every word: tab titles shouldn't grow when reading a tabbed window; game dialog matters more than transient hit-damage numbers. `[typography]`
- **Keep a consistent hierarchy at every size**: primary items stay near the top even at very large sizes. `[typography]`
- **Use SF Symbols beside text.** Symbols use the same weights as the system fonts, so they match adjacent text at any size or weight. `[typography]` See `icons-symbols-imagery.md`.

## Dynamic Type, truncation, large sizes

Dynamic Type is a system feature in iOS, iPadOS, tvOS, visionOS and watchOS. macOS doesn't support it. `[typography]`

- **Support at least 200 percent enlargement (140 percent in watchOS).** Dynamic Type or custom UI. `[accessibility]`
- **Test with Larger Accessibility Text Sizes** (Settings > Accessibility > Display & Text Size > Larger Text on iPhone/iPad). `[typography]`
- **Show as much useful text at the largest accessibility size as at the largest standard size.** Let labels use as many lines as needed (`numberOfLines` in UIKit) and don't truncate in scrollable regions unless a separate view shows the rest. `[typography]`
- **Re-lay out at large sizes.** Stack text above secondary items such as glyphs and timestamps, and reduce the number of columns as size grows; `isAccessibilityCategory` identifies the larger accessibility sizes. `[typography]`
- **Grow meaningful icons with the text.** SF Symbols scale automatically. `[typography]`
- **At AX sizes the table compresses the gap between styles** (AX5: Large Title 60 vs Body 53; Large: 34 vs 17), so keep hierarchy via weight and position as well as size. `[judgment]`
- **Line length:** the inputs give no character-count rule. Width styles let you fit more characters in narrow columns, and wide columns or long text benefit from loose leading. `[talk: 2022]` `[typography]`
- Web equivalent: express sizes in rem or with relative units and respect user font-size settings; test at 200%. `[judgment]` See `web.md`.

## Numbers

The input corpus does not specify tabular or proportional figures. Two points it does support: SF Mono is the monospaced face for code; and Apple's number-heavy UI (time, counters) should keep a stable width so digits don't jitter as values change. `[judgment]` Use a monospaced-digit setting in your toolkit for changing numerals; verify the API against the live HIG and Apple docs before citing a name. Arabic locales render numerals in the locale's script (Voice Memos uses Arabic numerals in the Arabic locale). `[talk: Introducing SF Symbols, 2019]`

## Platforms

| Platform | System font | Notes | Source |
|---|---|---|---|
| iOS, iPadOS | SF Pro (NY allowed) | Dynamic Type: seven standard sizes (xSmall–xxxLarge) plus AX1–AX5 | `typography` |
| macOS | SF Pro (NY via Mac Catalyst) | No Dynamic Type; dynamic font variants match controls | `typography` |
| tvOS | SF Pro (NY allowed) | 29 pt default, 23 pt minimum; Medium-weight styles | `typography` |
| visionOS | SF Pro | Bolder body and titles, Extra Large Titles; prefer 2D text; default white text for contrast; bold text if not on a background and avoid shadows; keep text facing the wearer (billboarding) | `typography` |
| watchOS | SF Compact (NY allowed); complications use SF Compact Rounded | 16 pt default, 12 pt minimum, 140% enlargement target | `typography`, `accessibility` |

## Mistakes

- Using 16 pt as iOS body (it is 17 pt) or 14 pt as macOS body (13 pt); Title 3 at 19 or Caption 2 at 10 on iOS Large.
- Light or Thin weights for small text.
- Fixed pixel font sizes that ignore Dynamic Type; custom fonts that don't scale.
- Mixing three or four families; using Compressed width for paragraphs.
- Hand-set letter-spacing that ignores size-specific tracking (loose at small sizes is correct; tight at large sizes is correct; a single value is wrong).
- Tight leading on three or more lines.
- Truncating at large accessibility sizes instead of re-flowing.
- Text color alone as hierarchy while sizes and weights stay identical.
