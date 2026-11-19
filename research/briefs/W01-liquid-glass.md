# Writer brief W01-liquid-glass

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/liquid-glass.md
Line budget: about 380 lines.

## Inputs — HIG pages (read in full)
- research/hig-corpus/materials.md
- research/hig-corpus/color.md
- research/hig-corpus/buttons.md
- research/hig-corpus/toolbars.md
- research/hig-corpus/tab-bars.md
- research/hig-corpus/sidebars.md
- research/hig-corpus/search-fields.md
- research/hig-corpus/scroll-views.md
- research/hig-corpus/sheets.md
- research/hig-corpus/app-icons.md
- research/hig-corpus/branding.md
- research/hig-corpus/designing-for-ios.md
- research/hig-corpus/designing-for-ipados.md
- research/hig-corpus/designing-for-macos.md

## Other inputs
- research/talk-notes/B-liquid-glass.md
- research/wwdc-transcripts/(every file starting with B-liquid-glass__)

## What this file must cover
This is the most important and most error-prone file. Cover: the two-layer model (content layer vs the functional layer of controls and navigation that floats above it); where glass belongs and never belongs; regular vs clear variants, when clear is allowed, the 35% dimming layer; standard materials for the content layer; scroll edge effects (soft/hard, one per view, only where floating UI sits over content); concentric shapes (capsule, concentric radius, fallback radius) and spacing near device edges; tab bars (floating, minimize on scroll, accessory, search as a tab), toolbars (grouping, overflow, one prominent action, monochrome labels over colourful content), sidebars and background extension, sheets; Liquid Glass color (tinting rules, monochrome by default, accent only for the primary action); how glass responds to system settings (Reduce Transparency, Increase Contrast, people's preferred Liquid Glass look); brand identity within the system (WWDC26 talk); app icons in the new style in one short paragraph linking icons-symbols-imagery.md; what changed in 2026 / iOS 27 (from the WWDC26 transcripts); an adoption checklist for an existing app; and a table of API names per framework (SwiftUI, UIKit, AppKit) — only names you can grep in the transcripts or HIG developer links. Write "glass" effects on the web only as a pointer to web.md. Structure decisions about navigation belong to navigation-structure.md: cover the glass/visual side of bars, not when to choose a tab bar.

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
