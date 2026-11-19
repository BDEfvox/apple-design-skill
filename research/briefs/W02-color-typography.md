# Writer brief W02-color-typography

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/color.md
- apple-design/references/typography.md
Line budget: color.md about 260 lines; typography.md about 320 lines.

## Inputs — HIG pages (read in full)
- research/hig-corpus/color.md
- research/hig-corpus/dark-mode.md
- research/hig-corpus/typography.md
- research/hig-corpus/materials.md
- research/hig-corpus/accessibility.md

## Other inputs
- research/data/system-colors.md (exact system color values extracted from the HIG tables — copy these tables exactly)
- research/talk-notes/D-type-symbols-icons.md
- research/wwdc-transcripts/D-type-symbols-icons__wwdc2020-10175__the-details-of-ui-typography.txt
- research/wwdc-transcripts/D-type-symbols-icons__wwdc2022-110381__meet-the-expanded-san-francisco-font-family.txt
- research/wwdc-transcripts/D-type-symbols-icons__wwdc2017-815__how-to-pick-a-custom-font.txt
- research/wwdc-transcripts/D-type-symbols-icons__wwdc2019-808__what-s-new-in-ios-design.txt

## What this file must cover
color.md: the full system color table (light, dark, increased contrast light/dark, hex) and the system gray table, copied exactly from system-colors.md; note these are the 2025+ values and list the stale pre-2025 hexes to avoid; semantic colors by role (label levels, backgrounds incl. grouped, fills, separators, links, placeholder) with their UIKit/AppKit names from the HIG tables; accent/tint rules; Liquid Glass color in one paragraph linking liquid-glass.md; Dark Mode rules (semantic colors, elevated base vs elevated backgrounds, not pure inverted, images and icons, testing both); increased contrast; color-blind safe use (never color alone); brand color; color management (Display P3, sRGB). Add this measured fact, tagged [judgment] with the numbers: on white, the default system tints measure blue 3.52:1, red 3.57:1, green 2.22:1, orange 2.31:1, indigo 5.09:1, while every increased-contrast variant measures about 4.54–4.59:1 — so default tints suit glyphs, fills and large/bold text, and small colored text on light backgrounds needs the increased-contrast value or a label color. Tell the reader to verify pairs with `python3 scripts/contrast.py <fg> <bg> --size <pt>`.
typography.md: system fonts (SF Pro, SF Compact, SF Mono, New York, and others named in the inputs) and when each applies; optical sizes and tracking as the talks and HIG describe; the default and minimum size per platform table; the full iOS/iPadOS Dynamic Type table at the Large (default) size, plus the xSmall and the largest standard size and AX5 rows only if you can copy them exactly; macOS, watchOS, visionOS, tvOS text style tables at their default size; emphasized weights; custom fonts and Dynamic Type (scaling); hierarchy with weight and size rather than color; line length, truncation and the largest accessibility sizes; numbers (tabular figures if the inputs mention them).

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
