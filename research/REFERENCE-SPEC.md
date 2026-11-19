# Reference-file spec for the `apple-design` skill

Every writer follows this spec. It exists so that ~20 reference files written in parallel read as one system.

## Who reads these files

An AI agent (Claude) that is designing, building or reviewing a user interface "the Apple way". It opens a
reference only when the task touches that topic, often mid-task, looking for a decision, a rule or a number.
So every file must be **decision-oriented and scannable**: no introductions, no history lessons, no filler.
The agent already knows general UI design; tell it what is specific to Apple and current.

## The skill folder (for cross-links)

`apple-design/` contains `SKILL.md`, `scripts/hig.py` (fetches any live HIG page as Markdown:
`python3 scripts/hig.py get <slug>`), and these references. Link to a sibling file instead of repeating it:

| File | Scope |
|---|---|
| `references/principles.md` | Apple's eight design principles (2026), the layer model, the "Apple feel", tensions and how Apple resolves them |
| `references/liquid-glass.md` | The current design system (2025 Liquid Glass, iOS/macOS 26 and 27): functional vs content layer, glass variants, scroll edge effects, concentric shapes, bars, color on glass, brand identity, adoption |
| `references/whats-new.md` | Dated list of HIG changes since June 2025 and what they mean for designs |
| `references/color.md` | System colors (exact values), semantic colors, accent/tint, Dark Mode, increased contrast, brand color, color management |
| `references/typography.md` | System fonts, Dynamic Type tables per platform, text styles, tracking/leading, custom fonts, minimums |
| `references/layout.md` | Layout, spacing, alignment, safe areas, margins, size classes, adaptivity, device classes, grids, right-to-left, multitasking/windows basics |
| `references/motion-haptics.md` | Motion, springs, fluid gestures, transitions, interruptibility, haptics, sound, Reduce Motion |
| `references/icons-symbols-imagery.md` | SF Symbols, interface icons, standard icons, app icons (Icon Composer), images, branding assets |
| `references/accessibility-inclusion.md` | Accessibility (contrast, target sizes, VoiceOver, Dynamic Type, reduce motion/transparency, etc.), inclusion, localization basics |
| `references/writing.md` | UX writing: voice, labels, buttons, alerts, errors, empty states, naming, capitalization |
| `references/navigation-structure.md` | Information architecture and navigation: tab bars, sidebars, split views, toolbars, search, hierarchy, modality choices |
| `references/components-actions-presentation.md` | Buttons, menus, context/edit menus, pop-up/pull-down buttons, activity views, menu bar, dock menus, quick actions; sheets, alerts, action sheets, popovers, panels, windows, page controls, scroll views |
| `references/components-input-content-status.md` | Pickers, segmented controls, sliders, steppers, text fields, toggles, color/image wells, combo boxes, token fields, keyboards; lists and tables, collections, boxes, disclosure, labels, outline/column views, tab views; charts, image/text/web views; progress, gauges, rating indicators, activity rings |
| `references/patterns.md` | Onboarding, launching, loading, feedback, modality, settings, entering data, drag and drop, undo/redo, accounts, notifications management, files, multitasking, full screen, printing, help, ratings, collaboration, charting data, audio/video playback, live viewing |
| `references/system-experiences.md` | Widgets, Live Activities, notifications, controls, App Shortcuts, snippets, status bars, Siri, generative AI and machine-learning features |
| `references/inputs.md` | Gestures (incl. touch on Mac), pointing devices, keyboards, focus and selection, Apple Pencil, game controls, motion sensors, eyes/hands (visionOS), Digital Crown, remotes |
| `references/platforms/ios-ipados.md` | Designing for iPhone and iPad |
| `references/platforms/macos.md` | Designing for Mac |
| `references/platforms/iphone-duo.md` | Designing for iPhone Duo (folding iPhone, 2026) |
| `references/platforms/visionos.md` | Designing for Apple Vision Pro |
| `references/platforms/watchos.md` | Designing for Apple Watch |
| `references/platforms/tvos.md` | Designing for Apple TV |
| `references/swiftui.md` | HIG concept → SwiftUI / UIKit / AppKit API map, iOS 26/27 adoption, correct-vs-incorrect code pairs |
| `references/web.md` | Making web/HTML/CSS/React (and Electron/Tauri/Flutter/React Native) feel Apple-native: tokens, fonts, materials, motion, components, page anatomy |
| `references/review.md` | Review/audit protocol, severity, report template |
| `references/anti-patterns.md` | What makes UI look un-Apple or AI-generated |
| `references/talks.md` | Index of Apple design talks with key takeaways |
| `references/technologies-index.md` | One line per HIG Technologies page and when to fetch it |

## File shape

```markdown
# <Title>

> **Sources:** HIG `slug-a`, `slug-b`, … (snapshot 19 Nov 2026) · Talks: <short titles> ·
> **Live check:** `python3 scripts/hig.py get <slug>`

<one or two sentences: what this file helps decide>

## Contents            ← only if the file is over 250 lines

## <Topic or component>
**Use when** … **Avoid when** … (or a decision table)
**Rules**
- **<Imperative rule in bold.>** Why, or the detail that makes it actionable. `[slug]`
**Specs** — exact numbers in a table, each row tagged with its slug.
**Platforms** — only real differences: iOS/iPadOS · macOS · watchOS · tvOS · visionOS.
**Build** — SwiftUI / UIKit / AppKit names; web equivalent where meaningful.
**Mistakes** — what generated UIs typically get wrong here.
```

Use only the sub-parts a topic needs. Tables beat prose for comparisons and numbers.

## Rules for writers

1. **Paraphrase Apple; never paste it.** Write rules in your own words. Short verbatim phrases are fine only when
   the exact wording matters, in quotes, with the slug. No paragraphs copied from the HIG or transcripts.
2. **Keep Apple's strength of language.** "Prefer", "consider", "avoid" and "don't" mean different things. Do
   not turn "consider" into "must". Do not invent absolutes.
3. **Every number is sourced and exact.** Copy values exactly with their unit and platform scope; never round or
   generalise ("44x44 pt on iOS; 60x60 pt in visionOS", not "about 44"). Tag each with its slug.
   If a number you remember is not in your inputs, leave it out.
4. **Every API name is sourced.** Only write SwiftUI/UIKit/AppKit identifiers that appear in your input files
   (the HIG pages contain developer-documentation links; WWDC transcripts name modifiers). Grep before you write
   one. If you cannot find it, omit it or write the concept in words.
5. **Provenance tags.** End each rule with its source: `[slug]` for a HIG page, `[talk: <short title>, <year>]`
   for a WWDC talk, `[judgment]` for your own reasoning or common industry practice. Never present judgment as
   Apple's rule. Example: an 8-pt spacing scale is common practice, **not** HIG — tag it `[judgment]` if used.
6. **Current era first.** The current design system is Liquid Glass (June 2025; iOS, iPadOS, macOS, watchOS,
   tvOS 26) as updated in 2026 (iOS 27, iPhone Duo, touch on Mac, reintroduced principles). Your inputs outrank
   your memory, which may be out of date. Where an older look is superseded (opaque bars, flat 2013–2024
   styling, old system colors such as #007AFF), say so.
7. **Be concrete.** "Put the primary action at the trailing end of the toolbar with the prominent style" beats
   "make primary actions prominent".
8. **No duplication.** If a sibling file owns a topic, give a one-line rule and link it (`see color.md`).
9. **Length.** Stay within the line budget in your task. Cut generic advice first.
10. **No secrets, no external calls** except reading the given local files. Start no subagents.
11. Write only the file(s) named in your task. Modify nothing else.

## Final self-check before you finish

- Grep every number and every API name you wrote against your input files. Fix or delete misses.
- Count lines against the budget.
- Every rule has a provenance tag.
- Reply with one line per file written: path, line count, and anything you could not verify.
