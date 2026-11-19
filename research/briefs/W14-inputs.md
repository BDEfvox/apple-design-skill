# Writer brief W14-inputs

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/inputs.md
Line budget: about 350 lines (include a Contents list).

## Inputs — HIG pages (read in full)
- research/hig-corpus/gestures.md
- research/hig-corpus/pointing-devices.md
- research/hig-corpus/keyboards.md
- research/hig-corpus/focus-and-selection.md
- research/hig-corpus/apple-pencil-and-scribble.md
- research/hig-corpus/game-controls.md
- research/hig-corpus/gyro-and-accelerometer.md
- research/hig-corpus/eyes.md
- research/hig-corpus/digital-crown.md
- research/hig-corpus/remotes.md
- research/hig-corpus/action-button.md
- research/hig-corpus/camera-control.md
- research/hig-corpus/nearby-interactions.md

## Other inputs
- research/talk-notes/H-spatial.md (spatial input)
- research/wwdc-transcripts/E-navigation-platforms__wwdc2020-10640__design-for-the-ipados-pointer.txt (if present; skip if missing)

## What this file must cover
Standard gestures and their expected meanings per platform (never redefine them; provide alternatives), custom gestures; touch on Mac (new 28 Oct 2026 guidance: revealing hidden controls with touch, gestures in macOS); pointing devices (hover effects, pointer shapes on iPad, hit regions); keyboards (standard shortcuts table if present — copy exactly, modifier conventions, full keyboard access, focus); focus and selection (tvOS, visionOS, iPad keyboard); Apple Pencil and Scribble; game controls (touch controls layout, controllers); motion sensors; eyes and hands (visionOS); Digital Crown; Siri Remote; Action button and Camera Control; nearby interactions.

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
