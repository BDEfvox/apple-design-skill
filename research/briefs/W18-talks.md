# Writer brief W18-talks

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/talks.md
Line budget: about 260 lines.

## Inputs — HIG pages (read in full)
- none

## Other inputs
- research/talk-notes/A-principles.md
- research/talk-notes/B-liquid-glass.md
- research/talk-notes/C-motion.md
- research/talk-notes/D-type-symbols-icons.md
- research/talk-notes/E-navigation-platforms.md
- research/talk-notes/FG-writing-accessibility.md
- research/talk-notes/H-spatial.md
- research/talk-notes/I-data-system-ai.md

## What this file must cover
An index of the 66 Apple design talks covered by the notes, grouped by theme (principles and process; Liquid Glass and the 2025–2026 system; motion and haptics; typography, symbols and icons; navigation and platforms; writing; accessibility; spatial; charts, system experiences and AI). For each talk: title, year, URL, and 1–3 bullets with its most useful takeaways for a designer agent (specific, not generic), plus "superseded:" where the notes say a visual detail is outdated. Start the file with a short "If you only read five talks" list and a "Recurring ideas across Apple's talks" list of 10–15 bullets drawn from the notes' synthesis sections. Tag nothing with HIG slugs; tag each takeaway [talk: title, year] implicitly by its placement under the talk.

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
