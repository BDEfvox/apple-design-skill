# Writer brief W13-vision-watch-tv

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/platforms/visionos.md
- apple-design/references/platforms/watchos.md
- apple-design/references/platforms/tvos.md
Line budget: visionos.md about 240 lines; watchos.md about 190; tvos.md about 150.

## Inputs — HIG pages (read in full)
- research/hig-corpus/designing-for-visionos.md
- research/hig-corpus/designing-for-watchos.md
- research/hig-corpus/designing-for-tvos.md
- research/hig-corpus/spatial-layout.md
- research/hig-corpus/immersive-experiences.md
- research/hig-corpus/eyes.md
- research/hig-corpus/ornaments.md
- research/hig-corpus/digital-crown.md
- research/hig-corpus/complications.md
- research/hig-corpus/watch-faces.md
- research/hig-corpus/remotes.md
- research/hig-corpus/top-shelf.md
- research/hig-corpus/focus-and-selection.md

## Other inputs
- research/platform-digests/visionos.md
- research/platform-digests/watchos.md
- research/platform-digests/tvos.md
- research/talk-notes/H-spatial.md
- research/talk-notes/E-navigation-platforms.md (watchOS 10 part)
- research/wwdc-transcripts/(every file starting with H-spatial__)
- research/wwdc-transcripts/E-navigation-platforms__wwdc2023-10138__design-and-build-apps-for-watchos-10.txt

## What this file must cover
Same shape for each platform: character, defining conventions, digest of platform rules from the digests (grouped by topic), key numbers copied exactly (e.g. visionOS 60x60 pt targets, ergonomic placement and distances as the inputs state them, tvOS safe area 60 pt top/bottom and 80 pt sides, watchOS text sizes), comfort and motion (visionOS), what's new in 26/27, and a port-to-this-platform checklist.

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
