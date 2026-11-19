# Writer brief W04-motion

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/motion-haptics.md
Line budget: about 280 lines.

## Inputs — HIG pages (read in full)
- research/hig-corpus/motion.md
- research/hig-corpus/playing-haptics.md
- research/hig-corpus/playing-audio.md
- research/hig-corpus/feedback.md
- research/hig-corpus/accessibility.md

## Other inputs
- research/talk-notes/C-motion.md
- research/wwdc-transcripts/(every file starting with C-motion__)

## What this file must cover
Motion principles (purposeful, brief, precise, optional; realistic and responsive; motion as feedback and wayfinding); fluid interfaces (direct manipulation, interruptible and redirectable animations, velocity hand-off, rubber-banding, projection of momentum — as the 2018 talk explains); springs as Apple parameterises them (duration and bounce, and how they relate to damping/response) with the exact values and presets the 2023 talk gives; the life of a button (press states, feedback timing); transitions (zoom, morph, matched geometry where the inputs name them); symbol animations (link icons-symbols-imagery.md for detail); Reduce Motion — what to replace motion with; haptics (when to use, patterns, the system feedback types named in playing-haptics, and audio-haptic pairing from the 2021 talk); sound. Add a short web translation note pointing to web.md.

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
