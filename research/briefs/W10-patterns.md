# Writer brief W10-patterns

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/patterns.md
Line budget: about 460 lines (include a Contents list).

## Inputs — HIG pages (read in full)
- research/hig-corpus/charting-data.md
- research/hig-corpus/collaboration-and-sharing.md
- research/hig-corpus/drag-and-drop.md
- research/hig-corpus/entering-data.md
- research/hig-corpus/feedback.md
- research/hig-corpus/file-management.md
- research/hig-corpus/going-full-screen.md
- research/hig-corpus/launching.md
- research/hig-corpus/live-viewing-apps.md
- research/hig-corpus/loading.md
- research/hig-corpus/managing-accounts.md
- research/hig-corpus/managing-notifications.md
- research/hig-corpus/modality.md
- research/hig-corpus/multitasking.md
- research/hig-corpus/offering-help.md
- research/hig-corpus/onboarding.md
- research/hig-corpus/playing-audio.md
- research/hig-corpus/playing-video.md
- research/hig-corpus/printing.md
- research/hig-corpus/ratings-and-reviews.md
- research/hig-corpus/searching.md
- research/hig-corpus/settings.md
- research/hig-corpus/undo-and-redo.md
- research/hig-corpus/workouts.md
- research/hig-corpus/privacy.md

## Other inputs
- research/talk-notes/A-principles.md (Love at First Launch, Discoverable design)
- research/talk-notes/I-data-system-ai.md (TipKit, notifications)

## What this file must cover
One section per pattern, most important first: launching and onboarding (launch fast, no splash marketing, teach in context, delay sign-in, permission requests in context with purpose strings — include the privacy page essentials here), loading (skeletons/placeholders, never block), feedback (in-place over alerts), modality, entering data, settings (in-app vs Settings app vs macOS Settings window), undo and redo, managing accounts (sign-in, deletion requirement if stated), searching (link navigation-structure.md), drag and drop, file management, offering help (tips/TipKit), ratings and reviews (when and how often to ask), notifications management, multitasking, full screen, collaboration and sharing, playback patterns (audio/video), printing, live viewing, workouts, charting data (link components file). Give the concrete do/don't for each.

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
