# Credits and sources

## Apple
- **Human Interface Guidelines** — https://developer.apple.com/design/human-interface-guidelines (snapshot read
  19 Nov 2026 through Apple's public JSON). The references paraphrase and cite the HIG; they are not a copy of it.
  `scripts/hig.py` reads the live pages on demand. The HIG is © Apple Inc.
- **WWDC sessions and Tech Talks** — 65 design-related sessions (2014–2026), listed with links in
  `references/talks.md`. Transcripts were summarised; short quotes are attributed.
- System colour values in `scripts/contrast.py` and `assets/apple-tokens.css` are taken from the HIG's colour
  specifications tables.

## Continuous corners and the web
- **CSS Borders and Box Decorations Level 4** (W3C CSSWG editor's draft) — `corner-shape` and the superellipse(K)
  definition used for the web corner tokens. Browser support from MDN and caniuse (read 4 Dec 2026).
- **Continuous-corner curve** — the Bézier coefficients in `tools/fit_corner_shape.py` are the widely circulated
  reverse-engineering of UIKit's continuous rounded rect (PaintCode, iOS 7 era). They are a community measurement,
  not an Apple specification. Figma's "Desperately seeking squircles" (2018) explains why the shape isn't a true
  superellipse.
- **Screenshot measurements** (`research/corner-research.md`) of iOS 26 screens, including the Piru app and T3 Code,
  supplied by the user for analysis. No screenshots or app artwork are included in the skill.

This skill is independent and not affiliated with or endorsed by Apple. "Apple", "Liquid Glass", "SF Symbols",
"iPhone", "iPad", "Mac", "Apple Watch", "Apple TV", "Apple Vision Pro" and related names are trademarks of Apple Inc.

## Community skills that shaped the method
Ideas and structures were adapted (and rewritten) from these public repositories. Where a small piece of code or
CSS was adapted from an MIT-licensed project, a comment in that file names the project.

| Project | Licence | What we learned from it |
|---|---|---|
| [twostraws/SwiftUI-Agent-Skill](https://github.com/twostraws/SwiftUI-Agent-Skill) (Paul Hudson) | MIT | Code-review output contract; "only genuine problems"; resizing / iPhone Duo checks |
| [AvdLee/SwiftUI-Agent-Skill](https://github.com/AvdLee/SwiftUI-Agent-Skill) (Antoine van der Lee) | MIT | iPhone Duo technique ladder; Liquid Glass availability fallbacks; topic routing |
| [Dimillian/Skills](https://github.com/Dimillian/Skills) (Thomas Ricouard) | MIT | Liquid Glass review checklist |
| [ehmo/platform-design-skills](https://github.com/ehmo/platform-design-skills) | MIT | Rule anatomy with correct/incorrect code |
| [AyushRajSinghParihar/apple-human-interface-skills](https://github.com/AyushRajSinghParihar/apple-human-interface-skills) | MIT | "Fail if" acceptance checks; evidence limits; keeping Apple's modal verbs |
| [CarlosZiegler/apple-hig-skills](https://github.com/CarlosZiegler/apple-hig-skills) | MIT | Separating Apple's rules from proposals |
| [s1gmamale1/apple-design-skills](https://github.com/s1gmamale1/apple-design-skills) | MIT | Surface type (utility vs flagship); evidence labels |
| [Wholiver/swiftui-design-skill](https://github.com/Wholiver/swiftui-design-skill) | MIT | Design directions; signature detail; scored review |
| [naplesblue/apple-design-skill](https://github.com/naplesblue/apple-design-skill) | MIT | Reference page as visual ground truth; done-gate; unified surfaces |
| [xenitV1/liquid-glass-skill](https://github.com/xenitV1/liquid-glass-skill) | MIT | Web glass fallbacks; honest "known gaps" |
| [stormaref/LiquidGlassSkill](https://github.com/stormaref/LiquidGlassSkill) | MIT | Web refraction approach and its browser limits |
| [JubaKitiashvili/onemore](https://github.com/JubaKitiashvili/onemore) | MIT | Intent routing; brief approval before building |
| [raintree-technology/hig-doctor](https://github.com/raintree-technology/hig-doctor) | MIT | The idea of an executable HIG lint |
| [NutshellEngineering/apple-design-skill](https://github.com/NutshellEngineering/apple-design-skill) | Apache-2.0 | Grep-first topic routing |
| [chaos-xxl/apple-design-skill](https://github.com/chaos-xxl/apple-design-skill) | MIT | Multi-script font stacks |
| [SudewaJay/apple-design-skill](https://github.com/SudewaJay/apple-design-skill) | MIT | Semantic token structure |
| [dickwu/apple-design-skill](https://github.com/dickwu/apple-design-skill) | none stated | Review lenses, severity-to-rating rules, routing by on-screen element, craft lens — ideas only; no text or code copied |
| [haider-nawaz/liquid-glass-skill](https://github.com/haider-nawaz/liquid-glass-skill) | none stated | Liquid Glass migration order — idea only |
| [ceorkm/macos-design-skill](https://github.com/ceorkm/macos-design-skill) | MIT (per README) | macOS keyboard-first discipline |
| [axiaoge2/Apple-Hig-Designer](https://github.com/axiaoge2/Apple-Hig-Designer) | MIT | Output contract for design specs |

The comparison of all twenty, with accuracy scores, is in the project's `research/repo-comparison.md`.
