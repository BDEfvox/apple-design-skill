# Public "Apple design" skills compared (19 Nov 2026)

How the `apple-design` skill was assembled: 20 public repositories were found on GitHub (searches for Apple HIG,
Human Interface Guidelines, Apple design, Liquid Glass and SwiftUI design skills, sorted by stars), cloned, and
analysed against a rubric. Each repo's accuracy was checked against Apple's current HIG, downloaded in full the
same day (172 pages, via `apple-design/scripts/hig.py`), using a sheet of 16 reference facts
(`research/canonical-facts.md`) and a mechanical scan for stale values. Full per-repo reports are in
`research/repo-analysis/R1–R5`.

## The field at a glance

Fidelity = how well the repo's claims match the current HIG (1 = mostly stale or invented, 5 = accurate and current).

| Repo | ★ | Licence | What it is | Fidelity | Best at | Worst at |
|---|---|---|---|---|---|---|
| dickwu/apple-design-skill | 3578 | none | Review-first skill; 123 HIG pages bundled verbatim | 4 | Routing by what's on screen; five audit lenses; severity → rating rules; anti-template "craft lens"; code-audit patterns (Apple Pay, glass, iPhone Duo); refresh script | Missed the 28 Oct 2026 touch-on-Mac change; colour values lost in conversion; no licence; web treated as "principles only" |
| ehmo/platform-design-skills | 646 | MIT | 300+ rules across six Apple platforms + web + Android | 2 | Rule anatomy (impact level, correct/incorrect code), per-platform checklists | No Liquid Glass at all; invented 8 pt grid, row heights, "3–5 tabs" |
| naplesblue/apple-design-skill | 292 | MIT | Web "Liquid Glass" aesthetic for apple.com-like pages | 3 | A rendered reference page as visual ground truth + a done-gate; "one unified surface, not fragmented cards"; wayfinding questions | Treats Liquid Glass as CSS blur; apple.com colours as UI tokens; pre-2025 tab bar |
| axiaoge2/Apple-Hig-Designer | 232 | MIT | iOS/macOS component specs + CSS tokens | 2 | Output contract; correct Dynamic Type table | Pre-2025 colours (#007AFF); 8 pt grid; "glass only when requested" |
| Wholiver/swiftui-design-skill | 214 | MIT | SwiftUI visual design, anti-"AI slop" | 2 | Anti-slop before/after catalogue; five-dimension scored review; "offer 2–3 directions"; placeholder over bad asset | Fixed font sizes (breaks Dynamic Type); wrong Footnote/Subhead sizes; 8 pt grid; no Liquid Glass |
| ceorkm/macos-design-skill | 159 | MIT (README) | Native-feeling macOS app design | 2 | Keyboard-shortcut discipline; "don't invert colours for dark"; window archetypes | Wrong macOS caption sizes; stale colours; no accessibility |
| raintree-technology/hig-doctor | 157 | MIT | 431-rule cross-framework HIG linter + skills | 2 | Executable audit across 14 frameworks, SARIF, suppressions | Content snapshot labelled Feb 2025; numeric tables stripped; web heuristics cited as HIG |
| haider-nawaz/liquid-glass-skill | 84 | none | SwiftUI Liquid Glass migration | 3 | Migration order; BAD/GOOD pitfalls; morph recipe | No HIG content; unverified API spellings |
| s1gmamale1/apple-design-skills | 41 | MIT | 9-skill family incl. marketing web | 2 | Restraint × surface-type model (utility vs flagship sets the motion budget); evidence labels | Stale colours; invented metrics; "clarity, deference, depth" as current |
| JubaKitiashvili/onemore | 34 | MIT | Multi-agent "design intelligence" pipeline | 2 | Intent routing; brief-approval step; checklist schema; trigger evals | 193 uses of stale #007AFF; 4/8 grid; 5-tab cap; heavy agent spend |
| AyushRajSinghParihar/apple-human-interface-skills | 30 | MIT | Router + 13 subskills + 158 article guides | **5** | Accurate full tables; "Fail if" acceptance checks; key-numbers table; honest evidence limits; paired evals | ~150k words: large token cost |
| chaos-xxl/apple-design-skill | 26 | MIT | Apple-style marketing web frontends | 1 | Multi-script (CJK) font-stack logic | Stale #0066CC; no Liquid Glass; invented breakpoints |
| NutshellEngineering/apple-design-skill | 24 | Apache-2.0 | HIG mirror + topic index | 3 | Flat topic index, grep-first routing; component templates | iOS Dynamic Type tables missing; no iPhone Duo |
| stormaref/LiquidGlassSkill | 20 | MIT | Web Liquid Glass refraction | 2 | SVG refraction pipeline; engine gating; legibility tiers for menus/modals | Glass on cards; no reduced-transparency fallback |
| xenitV1/liquid-glass-skill | 15 | MIT | Web Liquid Glass + HIG tokens | 4 | Corpus-traceable colour/type tokens; fallback trio (`@supports`, reduced transparency, contrast); honest "known gaps" | White-on-tint small text fails 4.5:1 |
| SudewaJay/apple-design-skill | 12 | MIT | HIG + Liquid Glass for app UI, landing pages, Figma | 3 | Accurate tint/gray/type tables; semantic token structure | Wrong tracking values; "4/8 grid" as HIG |
| CarlosZiegler/apple-hig-skills | 12 | MIT | 21 small HIG skills | 4 | Source-use boundary (Apple rule vs own proposal); accurate iPhone Duo | Thin; withholds numbers |
| twostraws/SwiftUI-Agent-Skill | 6589 | MIT | SwiftUI code review (not design) | 4 | Review output contract; "only genuine problems"; current iOS 27 / iPhone Duo resizing checks | Little visual HIG guidance |
| AvdLee/SwiftUI-Agent-Skill | 3933 | MIT | SwiftUI expert (code) | 4 | Topic router; iPhone Duo technique ladder; Liquid Glass fallbacks; API-refresh pipeline | "Glass only when requested" (contrary to HIG); little visual guidance |
| Dimillian/Skills (Liquid Glass, UI patterns) | 4031 | MIT | SwiftUI skills collection | 3 | Compact glass review checklist; state-ownership table | Glass aimed at cards |

## What the scan found across all 20

- **Stale colours are the most common error.** Only 3 repos use the 2025 system blue (`#0088FF`); 5 still use
  the pre-2025 `#007AFF` (one repo 193 times), and others use apple.com web colours as app tokens.
- **Invented "Apple rules"** recur: an "8 pt grid" presented as Apple's rule (6 repos), fixed tab counts, fixed animation durations,
  apple.com marketing colours as UI tokens, "clarity, deference, depth" as current principles.
- **Liquid Glass is widely misunderstood** as glassmorphism. Most web repos put glass on cards and panels; the HIG
  says never in the content layer. Only a few (dickwu, CarlosZiegler, AyushRaj, naplesblue in CSS form) get this right.
- **The 2026 changes are mostly missing:** the reintroduced design principles (June), iPhone Duo (Sept), touch on
  Mac (Oct), iOS 27 toolbar/menu changes. Only dickwu, AyushRaj, CarlosZiegler and the two SwiftUI code skills
  cover iPhone Duo; none of the repos checked covered touch on Mac.
- **Accuracy and number-count are inversely related.** Repos that give exact sizes from memory carry the most errors;
  repos that bundle Apple's text or cite few numbers are accurate but either huge or thin.
- **Nobody checks contrast of their own tokens.** Apple's own default tints fail 4.5:1 as small text on white
  (blue 3.52:1, green 2.22:1, orange 2.31:1), and so do several repos' "accessible" palettes.

## What the combined skill takes from each (ideas and structure, rewritten)

| From | Taken |
|---|---|
| dickwu | Routing table by what's on screen; lens order with default severities; deterministic rating rules; citation format `slug › Heading`; the craft/anti-template lens and "critique the plan" step; specialised review modes. (No licence — ideas only, nothing copied.) |
| AyushRaj | "Fail if" acceptance lines per lens; honest evidence limits (what a screenshot or static code can't prove); keep Apple's modal verbs; key numbers kept with platform scope |
| twostraws | Code-review output contract (by file, line, rule, before/after, prioritised summary); "report only genuine problems; suggest unrelated modernisation separately" |
| AvdLee | iPhone Duo technique ladder; availability fallbacks for glass APIs; current SwiftUI API names (tagged `[community]` where Apple's transcripts don't show them) |
| ehmo | Rule anatomy for code pairs (impact, incorrect, correct, why) |
| s1gmamale1 | Surface type (utility vs flagship) as part of framing; evidence labelling, simplified to `[slug]` / `[talk]` / `[judgment]` |
| Wholiver | Offer 2–3 genuinely different directions for open briefs; one signature detail; placeholder over bad asset; optional 1–10 scorecard |
| naplesblue | A rendered reference page as the visual target for web work; a done-gate checklist; unified surfaces over fragmented cards |
| xenitV1, stormaref | Web glass recipe with fallbacks for unsupported browsers, Reduce Transparency and Increase Contrast; optional refraction with its browser limits stated |
| onemore | Mode routing (design, build, review, adapt, explain) without the multi-agent cost; plan approval before building |
| CarlosZiegler | Separating Apple's rule from the skill's own proposal |
| hig-doctor | The idea of an executable lint (`scripts/audit.py`), scoped to Swift and web with fixes and HIG slugs |
| haider-nawaz, Dimillian | Liquid Glass migration order; glass review checklist |

## Where the combined skill goes further

1. **Live source of truth.** `scripts/hig.py` reads any current HIG page from Apple's JSON on demand, searches it,
   and lists Apple's change log since any date — so the skill doesn't go stale the way bundled snapshots do.
2. **Current to Nov 2026:** Liquid Glass, iOS/macOS 27, the eight 2026 principles, iPhone Duo, touch on Mac, Siri AI,
   snippets, app schemas — taken from Apple's pages and 65 WWDC/Tech Talk transcripts, not memory.
3. **Every number checked.** A verifier (`tools/verify_refs.py`) checks every value, colour and API name in the
   references against Apple's text and the transcripts; system colours are extracted from Apple's tables by script.
4. **Measured contrast.** `scripts/contrast.py` has Apple's colours built in, and the web tokens are contrast-checked.
5. **Design and review, native and web.** Most repos do one; this one covers designing, building (SwiftUI and web),
   reviewing, adapting between platforms and answering HIG questions, with the web treated as a first-class target.
6. **Small and routed.** One router `SKILL.md` and ~29 focused references (~7k lines) instead of 150k words;
   an agent loads 3–7 files per task.
