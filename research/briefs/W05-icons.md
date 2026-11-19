# Writer brief W05-icons

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/icons-symbols-imagery.md
Line budget: about 320 lines.

## Inputs — HIG pages (read in full)
- research/hig-corpus/sf-symbols.md
- research/hig-corpus/icons.md
- research/hig-corpus/app-icons.md
- research/hig-corpus/images.md
- research/hig-corpus/branding.md

## Other inputs
- research/talk-notes/D-type-symbols-icons.md
- research/wwdc-transcripts/D-type-symbols-icons__wwdc2019-206__introducing-sf-symbols.txt
- research/wwdc-transcripts/D-type-symbols-icons__wwdc2025-337__what-s-new-in-sf-symbols-7.txt
- research/wwdc-transcripts/D-type-symbols-icons__wwdc2025-220__say-hello-to-the-new-look-of-app-icons.txt
- research/wwdc-transcripts/D-type-symbols-icons__wwdc2025-361__create-icons-with-icon-composer.txt
- research/wwdc-transcripts/C-motion__wwdc2023-10258__animate-symbols-in-your-app.txt

## What this file must cover
SF Symbols: weights, scales, alignment with text, rendering modes (monochrome, hierarchical, palette, multicolor), variable color, gradients/draw if SF Symbols 7 introduced them per the inputs, animations/effects and when to use each, custom symbols (templates, annotation), usage restrictions (symbols are for Apple-platform apps; some depict Apple products and can't be modified — say what the HIG says). Interface icons: style consistency, filled vs outline, the standard icons table (common actions → symbol names) copied exactly if present. App icons: layers, Icon Composer, appearances (default, dark, clear, tinted), sizes/grids if given, what to avoid (text, photos, UI replicas), the Oct 2026 format-options update. Images: resolutions/scale factors, formats. Branding: where brand goes and where it does not. Note for web: SF Symbols are licensed for Apple platforms — on the web use an equivalent open icon set with matching weight, and never redraw Apple product symbols (tag [judgment] unless the HIG says it).

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
