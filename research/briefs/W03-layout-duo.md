# Writer brief W03-layout-duo

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/layout.md
- apple-design/references/platforms/iphone-duo.md
Line budget: layout.md about 300 lines; platforms/iphone-duo.md about 200 lines.

## Inputs — HIG pages (read in full)
- research/hig-corpus/layout.md
- research/hig-corpus/right-to-left.md
- research/hig-corpus/multitasking.md
- research/hig-corpus/windows.md
- research/hig-corpus/spatial-layout.md
- research/hig-corpus/designing-for-iphone-duo.md
- research/hig-corpus/split-views.md

## Other inputs
- research/talk-notes/E-navigation-platforms.md (the iPhone Duo and iPad parts)
- research/wwdc-transcripts/E-navigation-platforms__tech-talks-111466__design-for-iphone-duo.txt
- research/wwdc-transcripts/E-navigation-platforms__tech-talks-111463__strike-a-pose-with-adaptive-layouts-on-iphone-duo.txt
- research/wwdc-transcripts/B-liquid-glass__wwdc2025-208__elevate-the-design-of-your-ipad-app.txt

## What this file must cover
layout.md: visual hierarchy, alignment, grouping, progressive disclosure; spacing (the HIG says use consistent spacing — it does NOT define an 8-pt grid; you may mention a 4/8-pt scale only as [judgment]); safe areas, layout margins and readable width; size classes (and that layout is based on size classes, not device or orientation), every size-class combination, window resizing; device screen dimensions and size classes tables if the inputs have them (copy exactly); platform grids (tvOS, visionOS column tables) and margins; partially hidden content; right-to-left mirroring rules (what flips, what does not); multitasking and windows only as far as layout is concerned (link navigation-structure.md and platforms files). Note the Sept 2026 layout page update.
platforms/iphone-duo.md: everything about designing for iPhone Duo (folding iPhone, new page 9 Sep 2026): the displays, device poses, continuity between outer and inner display, dynamic layouts across two displays and the fold, toolbars and tab bars on the vertical axis, camera and fold avoidance, what system components adapt automatically, what custom UI must handle, testing. Be careful: these facts are new; use only what the inputs say.

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
