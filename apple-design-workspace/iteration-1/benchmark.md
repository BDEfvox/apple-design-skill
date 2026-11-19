# Skill Benchmark: apple-design

**Model**: claude-sonnet-5-5 (both configurations)
**Date**: 2026-11-19T11:57:59Z
**Evals**: recipe-app-multiplatform-spec, swiftui-settings-review, web-reading-dashboard (1 run each per configuration)

## Summary

| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 98% ± 4% | 80% ± 13% | +0.18 |
| Time | — | — | — |
| Tokens | — | — | — |

## Notes

- Time recorded for 0 of 3 with_skill runs, 0 of 3 without_skill runs, so there is no time delta.
- Token count recorded for 0 of 3 with_skill runs, 0 of 3 without_skill runs, so there is no token count delta.
- Both configurations ran on claude-sonnet-5-5 (medium effort), one run each; the user's own sessions use Opus, so absolute quality there should be higher for both arms.
- web-reading-dashboard separates the arms most (12/12 vs 8/12). The baseline shipped pre-2025 #007AFF, UIKit's secondaryLabel at 3.44:1 (fails the HIG's 4.5:1), 30–38 px buttons, no reduced-transparency fallback, decorative fake traffic-light window controls, and an opaque pre-Liquid-Glass sidebar and tab bar. The skill run produced an inset glass sidebar, a floating glass tab bar, AA-passing tokens and a lint-clean file (verified by screenshots in light/dark and at 375 px).
- swiftui-settings-review is non-discriminating (13/14 both): Sonnet already knows the iOS 26 basics. Differences were qualitative — the skill run computed the grey text's contrast (3.34:1), ranked by severity with an overall rating, cited HIG pages/talks and listed what it could not verify; the baseline cited no sources. The skill run missed the 30x30 pt hit target. Sharpen this case (e.g. subtler Liquid Glass misuse, iOS 27 API names) before the next iteration.
- recipe-app-multiplatform-spec: 10/10 vs 8/10. The baseline said it could not describe the iOS/macOS 27 cycle and never said content must stay glass-free; the skill run named verified 2026 changes and checked API names against Apple's documentation index.
- Timing and token counts were not captured: T3 Code's delegated-task notifications don't report them.
