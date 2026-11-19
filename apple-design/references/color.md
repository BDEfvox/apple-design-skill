# Color

> **Sources:** HIG `color`, `dark-mode`, `materials`, `accessibility` (snapshot 19 Nov 2026) ·
> Talks: What's New in iOS Design (2019) ·
> **Live check:** `python3 scripts/hig.py get color`

Use this file to pick colors (system or custom), build Dark Mode and increased-contrast variants, and check text legibility. Type sizes and weights are in `typography.md`; glass behavior is in `liquid-glass.md`.

## Contents

- Rules in one screen
- System colors (exact values)
- System grays
- Contrast of the default tints (measured)
- Semantic colors by role
- Accent and tint
- Liquid Glass color
- Dark Mode
- Increased contrast
- Inclusive color
- Brand color
- Color management
- Platforms
- Mistakes

## Rules in one screen

- **Use system colors and semantic colors first.** They already carry light, dark and increased-contrast variants. `[color]`
- **Never hard-code a documented system color value.** The tables below are for design-time reference; the actual values "may fluctuate from release to release". Apply them through the color APIs (SwiftUI `Color`). `[color]`
- **Every custom color needs light and dark variants plus an increased-contrast option for each.** Supply both appearances even if the app ships in one, so Liquid Glass can adapt. `[color]`
- **Never use color as the only signal** for state, difference, interactivity or essential information. `[color, accessibility]`
- **Use one color for one meaning.** Don't style non-interactive text in the color you use for tappable borderless buttons. `[color]`
- **Don't redefine semantic roles.** No separator color as text; no secondary label color as a background. `[color]`
- **Apply color to Liquid Glass sparingly**, on the background of the primary action, not on every control. `[color]`

## System colors (exact values)

These are the **2025+ values** (HIG `color` change log: "Updated system color values", 9 Jun 2025). visionOS system colors use the default dark values. `[color]`

| Name | SwiftUI API | Light | Dark | Increased contrast light | Increased contrast dark |
|---|---|---|---|---|---|
| Red | `red` | #FF383C | #FF4245 | #E9152D | #FF6165 |
| Orange | `orange` | #FF8D28 | #FF9230 | #C55300 | #FFA056 |
| Yellow | `yellow` | #FFCC00 | #FFD600 | #A16A00 | #FEDF43 |
| Green | `green` | #34C759 | #30D158 | #008932 | #4AD968 |
| Mint | `mint` | #00C8B3 | #00DAC3 | #008575 | #54DFCB |
| Teal | `teal` | #00C3D0 | #00D2E0 | #008198 | #3BDDEC |
| Cyan | `cyan` | #00C0E8 | #3CD3FE | #007EAE | #6DD9FF |
| Blue | `blue` | #0088FF | #0091FF | #1E6EF4 | #5CB8FF |
| Indigo | `indigo` | #6155F5 | #6D7CFF | #564ADE | #A7AAFF |
| Purple | `purple` | #CB30E0 | #DB34F2 | #B02FC2 | #EA8DFF |
| Pink | `pink` | #FF2D55 | #FF375F | #E7124D | #FF8AC4 |
| Brown | `brown` | #AC7F5E | #B78A66 | #956D51 | #DBA679 |

### Stale pre-2025 values: do not use

If you remember these, they are out of date. The default blue is **#0088FF**, not #007AFF. `[color]`

| Color | Stale hex (pre-2025) | Current light |
|---|---|---|
| Blue | #007AFF (0, 122, 255) | #0088FF |
| Red | #FF3B30 | #FF383C |
| Orange | #FF9500 | #FF8D28 |
| Indigo | #5856D6 | #6155F5 |
| Purple | #AF52DE | #CB30E0 |
| Teal | #5AC8FA / #30B0C7 | #00C3D0 |
| Mint | #00C7BE | #00C8B3 |
| Cyan | #32ADE6 | #00C0E8 |

Green (#34C759), yellow (#FFCC00) and pink (#FF2D55) light values are unchanged. `[color]`

## System grays (iOS, iPadOS)

UIKit names; in SwiftUI the equivalent of `systemGray` is `gray`. `[color]`

| Name | UIKit API | Light | Dark | Increased contrast light | Increased contrast dark |
|---|---|---|---|---|---|
| Gray | `systemGray` | #8E8E93 | #8E8E93 | #6C6C70 | #AEAEB2 |
| Gray (2) | `systemGray2` | #AEAEB2 | #636366 | #8E8E93 | #7C7C80 |
| Gray (3) | `systemGray3` | #C7C7CC | #48484A | #AEAEB2 | #545456 |
| Gray (4) | `systemGray4` | #D1D1D6 | #3A3A3C | #BCBCC0 | #444446 |
| Gray (5) | `systemGray5` | #E5E5EA | #2C2C2E | #D8D8DC | #363638 |
| Gray (6) | `systemGray6` | #F2F2F7 | #1C1C1E | #EBEBF0 | #242426 |

**Use opaque grays where transparency would look wrong**, for example intersecting grid lines, where overlapping semi-transparent colors create distracting optical illusions, or overlapping elements that would otherwise look disabled. The 2019 talk calls out six fully opaque grays for exactly this. `[talk: What's New in iOS Design, 2019]`

## Contrast of the default tints (measured)

**[judgment]** Measured against white with `scripts/contrast.py`, the default (light, normal-contrast) tints split into two groups:

| Tint on white | Default | Increased-contrast variant |
|---|---|---|
| Blue | 3.52:1 | 4.57:1 |
| Red | 3.57:1 | 4.56:1 |
| Green | 2.22:1 | 4.54:1 |
| Orange | 2.31:1 | 4.55:1 |
| Indigo | 5.09:1 | 6.12:1 |

The increased-contrast variants of blue, red, green and orange all land at about 4.54–4.59:1 on white (indigo's is higher, 6.12:1). Consequences:

- **Default tints suit glyphs, fills, and large or bold text.** For 18 pt+ or bold text the bar is 3:1: blue and red clear it; green (2.22:1) and orange (2.31:1) do not. `[judgment]`
- **Small colored text on light backgrounds needs the increased-contrast value or a label color.** The HIG minimum is 4.5:1 for text up to 17 pt. `[judgment]` `[accessibility]`
- **Verify every foreground/background pair** instead of trusting the palette: `python3 scripts/contrast.py <fg> <bg> --size <pt>` (add `--bold`; accepts hex, or system names with suffixes such as `blue/dark`, `blue/ic`, `blue/ic-dark`). `[judgment]`

HIG minimums (Accessibility Inspector uses WCAG AA as guidance): `[accessibility]`

| Text size | Weight | Minimum contrast |
|---|---|---|
| Up to 17 pt | All | 4.5:1 |
| 18 pt | All | 3:1 |
| All | Bold | 3:1 |

Dark Mode guidance is stricter: "no lower than 4.5:1", and for custom foreground/background pairs "strive for" 7:1, especially for small text. `[dark-mode]` If a pair misses the minimum by default, at least supply a higher-contrast scheme when Increase Contrast is on. Check both appearances. `[accessibility]`

## Semantic colors by role

A semantic color names a purpose, not a value, so one name serves both appearances and you don't maintain two palettes. `[talk: What's New in iOS Design, 2019]` Don't remap roles (see rules above). `[color]`

### iOS, iPadOS foreground colors (UIKit)

| Role | Use for | UIKit API |
|---|---|---|
| Label | Text with primary content | `label` |
| Secondary label | Secondary content | `secondaryLabel` |
| Tertiary label | Tertiary content | `tertiaryLabel` |
| Quaternary label | Quaternary content | `quaternaryLabel` |
| Placeholder text | Placeholder text in controls or text views | `placeholderText` |
| Separator | Separator that lets some underlying content show | `separator` |
| Opaque separator | Separator that lets no underlying content show | `opaqueSeparator` |
| Link | Text that functions as a link | `link` |

`[color]` The 2019 talk's shorthand: label for titles, secondary for subtitles, tertiary for placeholder text, quaternary for disabled text. `[talk: What's New in iOS Design, 2019]`

Fills and separators are mostly **semi-transparent** so they adapt to varying backgrounds; all fill colors and one separator are semi-transparent. `[talk: What's New in iOS Design, 2019]`

### iOS, iPadOS backgrounds

Two sets, each with primary, secondary and tertiary variants: `[color]`

| Set | Colors (UIKit) | Use when |
|---|---|---|
| System | `systemBackground`, `secondarySystemBackground`, `tertiarySystemBackground` | Default, ungrouped content |
| Grouped | `systemGroupedBackground`, `secondarySystemGroupedBackground`, `tertiarySystemGroupedBackground` | You have a grouped table view |

Hierarchy within either set: `[color]`

- **Primary:** the overall view.
- **Secondary:** grouping content or elements within the overall view.
- **Tertiary:** grouping content or elements within secondary elements.

The system background is pure white in Light Mode and pure black in Dark Mode (2019 talk). The talk notes this is a pre-Liquid-Glass description; rely on the semantic name, not the value. `[talk: What's New in iOS Design, 2019]`

### macOS dynamic system colors (AppKit)

The most used; full list in HIG `color`. `[color]`

| Role | AppKit API |
|---|---|
| Primary / secondary / tertiary / quaternary label | `labelColor`, `secondaryLabelColor`, `tertiaryLabelColor`, `quaternaryLabelColor` |
| Document text | `textColor`; background behind text `textBackgroundColor` |
| Window background | `windowBackgroundColor` |
| Large control surface (browser, table) | `controlBackgroundColor` |
| Behind a document's content | `underPageBackgroundColor` |
| Control surface / control text | `controlColor`, `controlTextColor`; unavailable `disabledControlTextColor` |
| Selected content (key window / non-key window) | `selectedContentBackgroundColor` / `unemphasizedSelectedContentBackgroundColor` |
| Selected text background / text | `selectedTextBackgroundColor`, `selectedTextColor` |
| Alternating rows or columns | `alternatingContentBackgroundColors` |
| Separator, gridlines | `separatorColor`, `gridColor` |
| Links, placeholder | `linkColor`, `placeholderTextColor` |
| Keyboard focus ring | `keyboardFocusIndicatorColor` |
| Accent color from System Settings | `controlAccentColor` |

Alternate selected control text (`alternateSelectedControlTextColor`) is the text on a selected surface in a list or table. `[color]`

### Colors over materials

Over a material, use **vibrant** label, fill and separator colors, not solid colors; solid colors get muddy and cause legibility problems. Vibrant colors can be used on any material. `[materials]` `[talk: What's New in iOS Design, 2019]`

- Labels have four vibrancy levels (label, secondary, tertiary, quaternary); fills have three (fill, secondary, tertiary); separator has one. `[materials]`
- Avoid the quaternary label level on thin and ultra-thin materials; contrast is too low. `[materials]`
- Choose a material by its semantic purpose, not by the apparent color it gives. `[materials]`

## Accent and tint

- **Use the app accent color for interactive emphasis**, and keep it consistent with its meaning (see rules). The system applies it to the background of prominent buttons such as Done. `[color]`
- **Dynamic tints lighten in Dark Mode and darken in Light Mode.** For a custom tint, pick colors that work in both modes, check them in a contrast calculator, and aim for 4.5:1 or higher between the two variants as the 2019 talk puts it. Each tint also needs a high-contrast variant. `[talk: What's New in iOS Design, 2019]`
- **Colorful content → monochrome chrome.** If backgrounds or content are colorful, prefer a monochromatic toolbar and tab bar (or an accent with sufficient differentiation). With mostly monochrome content, the brand color as accent works well. `[color]`
- **Don't color control labels in colorful screens.** Similar colors in labels over a colorful background hurt legibility. `[color]`

### macOS accent

From macOS 11 you can set an app accent color for buttons, selection highlighting and sidebar icons. It applies only while the user's System Settings accent is **multicolor**; any other choice replaces yours. The exception is a sidebar icon with a **fixed color** you specify; the system doesn't override it. `[color]` Graphite accent turns on desktop tinting in Dark Mode (see Dark Mode > macOS). `[dark-mode]`

## Liquid Glass color

Liquid Glass has no inherent color; it picks up color from the content behind it. You may tint a few elements (stained-glass look) to draw emphasis to a primary action, and glass controls can carry colored symbols or text. Color on glass is sparing: put it on the **background** of the single primary action, not on symbols or text of many controls, and don't tint the background of multiple controls. Smaller elements (toolbars, tab bars) adapt between light and dark with the content beneath, with monochrome symbols and text by default; larger elements such as sidebars look more opaque. Keep colorful content from sitting under controls at its resting state. Full treatment, glass variants and legibility rules are in `liquid-glass.md`. `[color, materials]`

## Dark Mode

Dark Mode is a systemwide appearance (iOS, iPadOS, macOS, tvOS). It isn't supported in visionOS or watchOS. `[dark-mode]`

**Rules**

- **Respect the system appearance; don't add an app-specific appearance setting.** It makes people set two things and can make the app look broken. `[dark-mode]`
- **Support Auto**, which can switch while the app is running. `[dark-mode]`
- **Use semantic colors that adapt**; for custom colors, add a Color Set in the asset catalog with bright and dim variants. Avoid hard-coded or non-adapting colors. `[dark-mode]`
- **Dark Mode is not an inversion.** The palette has dimmer backgrounds and brighter foregrounds; many colors invert, some do not. Think "the lights were dimmed". `[dark-mode]` `[talk: What's New in iOS Design, 2019]`
- **Meet contrast in every appearance.** No lower than 4.5:1; strive for 7:1 on custom pairs, especially small text. `[dark-mode]`
- **Soften white in images.** If a content image has a white background, consider slightly darkening it so it doesn't glow in a dark context. `[dark-mode]`
- **Dark-only is rare.** Reasonable for immersive media, where the UI should recede (the Stocks app is the HIG's example). `[dark-mode]`
- **Use system label colors** and system text views; they adjust for vibrancy automatically. `[dark-mode]`

### Base and elevated backgrounds (iOS, iPadOS)

The system has two background sets: **base** (dimmer, recedes) and **elevated** (brighter, advances). Backgrounds switch automatically from base to elevated for interfaces in the foreground: a popover, a modal sheet, a slide-over, split-view panes, and separate windows in multitasking. Prefer the system background colors; a custom background hides these distinctions. `[dark-mode]` `[talk: What's New in iOS Design, 2019]`

- Drop shadows separate layers less well in dark UIs; elevation lightening replaces them. `[talk: What's New in iOS Design, 2019]`
- Elevated backgrounds change under your content, so recheck any darker color, even from the system palette, in the elevated state. Semi-transparent fills and separators adapt best across base and elevated. `[talk: What's New in iOS Design, 2019]`
- The 2019 talk's flat four-material set and card-sheet visuals are superseded by Liquid Glass; the base/elevated principle remains. `[talk: What's New in iOS Design, 2019]`

### Icons and images

- **Use SF Symbols wherever possible**; they adapt, with dynamic color tint or vibrancy. `[dark-mode]`
- **Design separate light and dark interface icons when needed.** A full-moon icon may need a thin dark outline on light backgrounds and none on dark; a black droplet may need a thin light border on dark. `[dark-mode]`
- **Make full-color images work in both appearances**; reuse one asset if it works, otherwise adjust it or provide separate assets combined in the asset catalog as one named image. `[dark-mode]`

### Testing

- Test both appearances, and with Increase Contrast and Reduce Transparency on, **separately and together**; dark text on a dark background can lose legibility, and Increase Contrast in Dark Mode can reduce contrast in places. `[dark-mode]`
- Test in bright and dim surroundings (bright light looks darker and more muted; dark environments look bright and saturated) and on different devices and True Tone. `[color]`

### macOS

With the graphite accent chosen, window backgrounds pick up color from the desktop picture (**desktop tinting**). For custom component backgrounds, include some transparency, only on components with a visible background or bezel and only in a neutral (non-colored) state; transparency on a colored state makes the color fluctuate. `[dark-mode]`

## Increased contrast

With Increase Contrast on, color differences become far more obvious (system colors have dedicated variants; see tables). Rules: `[color, accessibility]`

- Provide an increased-contrast option for each custom color variant, with significantly higher differentiation.
- If your default pairs miss the minimums, ensure at least a higher-contrast scheme when Increase Contrast is enabled.
- Check both appearances. Yellow, as an example, goes noticeably darker in light mode (#FFCC00 → #A16A00) and a label on a yellow glass button switches from white to black.
- Test with Reduce Transparency too; glass and materials change when the user turns on increase-contrast or reduce-transparency settings. `[materials]`

## Inclusive color

- **Never rely on color alone** to differentiate objects, indicate interactivity or convey essential information. Add text labels or glyph shapes. Example: a green circle vs a red circle should become a green checkmark circle vs a red octagon with an X. `[color, accessibility]`
- **Watch red-green and blue-orange pairings**, the combinations color-blind people find hard. `[accessibility]`
- **Consider letting people customize** color schemes such as chart colors. `[accessibility]`
- **Check meaning across cultures.** Red means danger in some places and good fortune in others; Stocks shows rising prices in green in English and red in Chinese. `[color]`
- **Offer the system color picker** if people choose colors (SwiftUI `ColorPicker`); it gives a consistent experience and lets them reuse saved colors. `[color]`

## Brand color

- **Let brand color shape the accent, not the whole UI.** On monochrome content, a brand-color accent is effective; on colorful content, prefer monochrome toolbars and tab bars. `[color]`
- **Keep brand color to one meaning** (interactive vs decorative). `[color]`
- **tvOS:** consider a limited palette that coordinates with the app logo; subtle color, deferring to content. `[color]`
- **Every brand color still needs light, dark and increased-contrast variants** and a contrast check (see above). `[color]`
- Brand type is also expressed through custom fonts; see `typography.md`.

## Color management

- **Apply color profiles to images.** sRGB gives accurate color on most displays. `[color]`
- **Use wide color to enrich visuals** on P3 displays. When appropriate, use the Display P3 profile at 16 bits per channel and export PNG. You need a wide-color display to design and pick P3 colors. `[color]`
- **Provide color-space-specific variants if needed.** P3 colors and images generally look fine on sRGB, but two close P3 colors can become hard to distinguish, and P3 gradients can clip. Use asset catalog variants for each color space. `[color]`
- **Test on a Mac with P3 and sRGB profiles** (System Settings > Displays), and, for tvOS, on several TV brands and HD/4K settings. `[color]`
- Reading, photo, video and game apps can adjust True Tone white-point adaptivity via `UIWhitePointAdaptivityStyle`. `[color]`

## Platforms

| Platform | Color notes | Source |
|---|---|---|
| iOS, iPadOS | System/grouped backgrounds; base and elevated in Dark Mode; UIKit label, separator, link colors | `color`, `dark-mode` |
| macOS | AppKit dynamic colors; accent from System Settings; desktop tinting; fixed sidebar icon colors survive accent changes | `color`, `dark-mode` |
| tvOS | Limited palette; never indicate focus with color alone: scale and responsive motion are primary | `color` |
| visionOS | No Dark Mode; system colors use dark values; use color sparingly on glass; prefer bold text and large areas; keep brightness balanced in immersive scenes | `color`, `dark-mode` |
| watchOS | Background color supports content or adds information; avoid full-screen color in long-on-screen views; expect tinted graphic complications | `color` |

visionOS: color in lightweight text or small areas is harder to see; avoid a bright object against a very dark or black background, especially if it flashes or moves. `[color]` watchOS: Activity rings' infographic backgrounds match the ring color, a use that communicates something. `[color]`

## Mistakes

- Using #007AFF/#FF3B30 (pre-2025) or any hard-coded hex as "system blue/red".
- Small green or orange body text on white (2.22:1 and 2.31:1): use a label color or the increased-contrast value.
- Inverting the light palette for dark instead of designing dimmer backgrounds and brighter foregrounds.
- Pure black custom backgrounds that ignore the base/elevated system; custom backgrounds that flatten popovers and sheets.
- Coloring every toolbar button's glass; tinting several controls at once.
- Red/green as the only difference between success and error.
- Light-only apps with no dark variants (also breaks glass adaptivity).
- Semantic misuse: separator color for text, secondary label as a fill.
- Shipping an in-app light/dark toggle.
