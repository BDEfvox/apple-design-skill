# Corner and surface research (4 Dec 2026)

Why: the skill's glass output didn't look like Apple's. It had quarter-circle corners, one radius everywhere, and glass drawn as a white frosted pane with a uniform border. This note records what was measured and where each number in `references/shape.md` and `assets/apple-tokens.css` §6–7 comes from.

## Inputs

- Six iOS 26 screenshots supplied by the user (not committed): Home Screen, Shortcuts (All Shortcuts, New Shortcut), Piru (a medication journal), and T3 Code (thread list, thread view). Each is 923 × 2000 px, downscaled from device resolution.
- HIG pages via `scripts/hig.py get`: `app-icons`, `widgets`, `buttons`, `toolbars`, `materials`.
- Apple documentation JSON (developer.apple.com/tutorials/data/documentation/…): `RoundedRectangle.init(cornerRadius:style:)`, `Shape.rect(cornerRadius:style:)` and `Capsule.init(style:)` declare `style: RoundedCornerStyle = .continuous`. `View.cornerRadius(_:antialiased:)` is deprecated in iOS 27.3. `CALayer.cornerCurve` and `CALayerCornerCurve.continuous` are iOS 13+. `UICornerConfiguration`, `UICornerRadius.containerConcentric(minimum:)`, `ConcentricRectangle(corners:isUniform:)` and `Edge.Corner.Style.concentric(minimum:)` are iOS 26+.
- CSS Borders 4 editor's draft (`corner-shape`, superellipse exponent 2^K), MDN and caniuse (support: Chrome/Edge 139+, Firefox 164+, Safari 27.3+; iOS row not listed).
- Figma, "Desperately seeking squircles" (2018): Apple's corner isn't a true superellipse; Figma's smoothing of 0.6 approximates it.

## Corner fit (tools/fit_corner_shape.py)

Apple's curve comes from the widely circulated reverse-engineering of UIKit's continuous corner (PaintCode, iOS 7): three cubic Béziers spanning 1.52866483 r per edge. The script searches `superellipse(K)` with radius `R` for the smallest maximum distance to that curve.

| Candidate | Max error (× r) |
|---|---|
| `superellipse(1.38)`, R = 1.24 r | **0.0040** |
| `superellipse(1.4)`, R = 1.25 r | 0.0056 |
| plain circle, R = r | 0.0125 |
| `squircle` (K = 2), R = r | 0.1872 |

Chosen tokens: `--squircle-k: 1.38; --squircle-scale: 1.24`.

### Cross-check against Apple's own renderer (macOS 27 SDK)

- `CALayer.cornerCurveExpansionFactor(.continuous)` returns **1.528665** (circular: 1.0), the same extent as the community curve's 1.52866483.
- The QuartzCore header says `cornerCurve` "Defaults to 'kCACornerCurveCircular'".
- A 1200 × 1200 `CALayer` with `cornerRadius = 200` and `cornerCurve = .continuous` was rendered with `layer.render(in:)` into an 8-bit bitmap, and the corner was traced by per-row coverage. The measurement floor, from rendering `.circular` against an exact circle, is 0.002 r.

| Comparison | Max distance (× r) |
|---|---|
| Core Animation continuous vs community Bézier curve | 0.0052 |
| Core Animation vs best superellipse (K ≈ 1.34–1.36, R ≈ 1.22–1.23 r) | 0.0046–0.0047 |
| Core Animation vs the tokens (K 1.38, R 1.24 r) | 0.0076 |
| Core Animation vs plain circle | 0.0141 |
| Core Animation vs `squircle` at the same radius | 0.1873 |

The best-fit parameters move with sampling (stride) by more than the gap between them and the tokens, so the tokens stay. Pitfall: with r = 400 in a 1200 px box (1.53 r > half the side), Core Animation alters the curve (extent 1.70 r). Apple, too, changes continuous corners whose extent would exceed half the side, which is another reason to switch to capsules there.

## Screenshot measurements

Edge profiles were traced at sub-pixel precision and fitted with both curves (RMS error in screenshot px).

| Element | Continuous fit | Circular fit | Notes |
|---|---|---|---|
| Shortcuts tile, bottom-left | r = 59.5 px, 0.27 | R = 60.3 px, 0.70 | ≈ 28 pt if the screen is 440 pt wide |
| Piru panel, bottom-right | r = 38.5 px, 0.27 | R = 38.8 px, 0.39 | ≈ 18 pt |
| Piru card | r = 32.8 px, 0.23 | R = 33.0 px, 0.31 | ≈ 15.5 pt; inset from panel ≈ 13.6 px (≈ 6.5 pt); card height 138 px |

The continuous curve fits better every time. Piru's card radius is about 0.85 × the panel radius, rounder than strict concentric (38.5 − 13.6 ≈ 25 px). The skill still teaches strict concentric as the default and notes that slightly rounder is tolerable at small insets.

Point conversions assume 2.098 px/pt (a 440 pt wide display); the device isn't known, so the skill quotes ratios and rounded values.

## Colour samples (dark mode)

| Sample | Value |
|---|---|
| Piru background / panel | #000000 / #222222 |
| Piru cards (teal item / orange item) | #1E2728 / #2B241E: opaque, tinted ≈ 7–8 % |
| Piru card rim: top / bottom / sides | #6B7577 and #736A63 / #5E5650 / #070708 hairline |
| Piru tag "oral" | #182E3A (blue ≈ 15–18 % over the card) |
| Piru glass bar fill / top rim / bottom rim / side | #1B1B1B / #535353 / #555555 / #121212 outer hairline |
| T3 tab bar fill / selected tab / top rim | #1D1D1D / #070707 (recessed) / #5A5A5A |
| Shortcuts circular "+" top rim | #5B5B5B fading over ~5 px to #222 |

Conclusions encoded in the skill:
1. Glass reads as glass because of a **lit edge**: bright top and bottom, dim sides, a sheen inside, a dark hairline outside. A uniform white border doesn't do it.
2. The "glass pills" in Piru are **opaque lit surfaces** in the content layer, so the HIG rule against glass on content stays intact.
3. Selections and tags on a surface are **fills**, never a second glass layer.
4. Floating controls are circles (one icon) or capsules (groups, bars, inputs); content containers are continuous rounded rectangles.

## Verification

`assets/reference.html` was rendered in headless Chrome 158 (which supports `corner-shape`) at 560 px in dark and light mode, and compared with the Piru crops. Safari 27.2 and earlier, which have no `corner-shape`, show round corners at the unscaled radius by design. That fallback wasn't rendered here.
