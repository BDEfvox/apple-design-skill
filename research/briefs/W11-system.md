# Writer brief W11-system

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/system-experiences.md
Line budget: about 400 lines (include a Contents list).

## Inputs — HIG pages (read in full)
- research/hig-corpus/widgets.md
- research/hig-corpus/live-activities.md
- research/hig-corpus/notifications.md
- research/hig-corpus/controls.md
- research/hig-corpus/app-shortcuts.md
- research/hig-corpus/snippets.md
- research/hig-corpus/status-bars.md
- research/hig-corpus/complications.md
- research/hig-corpus/watch-faces.md
- research/hig-corpus/top-shelf.md
- research/hig-corpus/siri.md
- research/hig-corpus/generative-ai.md
- research/hig-corpus/machine-learning.md
- research/hig-corpus/managing-notifications.md

## Other inputs
- research/talk-notes/I-data-system-ai.md
- research/talk-notes/B-liquid-glass.md (only for any widget/glass mentions)

## What this file must cover
Widgets (families/sizes and their specs if given, glanceable content, deep links, rendering modes full-color / accented / vibrant, appearances light/dark/clear/tinted, removable background for StandBy, CarPlay and Apple HomeView (Oct 2026), interactivity limits), Live Activities and the Dynamic Island (compact, minimal, expanded; the Oct 2026 limited-width layout guidance and specs, e.g. the 28 pt circle if stated), notifications (when, content, actions, interruption levels if named), controls (Control Center, Lock Screen, Action button), App Shortcuts and app schemas (June 2026), snippets (new page June 2026), status bars, watchOS complications and faces, tvOS top shelf (brief), Siri (revised for Siri AI, June 2026), generative AI (June 2026 additions: refine results, feedback during generation, choosing a model type) and machine learning UX (expectations, mistakes, corrections, attribution). Copy any size tables exactly.

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
