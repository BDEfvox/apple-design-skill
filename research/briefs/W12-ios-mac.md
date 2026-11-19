# Writer brief W12-ios-mac

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/platforms/ios-ipados.md
- apple-design/references/platforms/macos.md
Line budget: about 260 lines each.

## Inputs — HIG pages (read in full)
- research/hig-corpus/designing-for-ios.md
- research/hig-corpus/designing-for-ipados.md
- research/hig-corpus/designing-for-macos.md
- research/hig-corpus/mac-catalyst.md
- research/hig-corpus/the-menu-bar.md
- research/hig-corpus/windows.md
- research/hig-corpus/pointing-devices.md

## Other inputs
- research/platform-digests/ios.md
- research/platform-digests/ipados.md
- research/platform-digests/macos.md
- research/talk-notes/E-navigation-platforms.md
- research/talk-notes/B-liquid-glass.md
- research/wwdc-transcripts/E-navigation-platforms__wwdc2020-10104__adopt-the-new-look-of-macos.txt
- research/wwdc-transcripts/B-liquid-glass__wwdc2026-289__modernize-your-appkit-app.txt

## What this file must cover
Each file: the platform's character (how people hold/use the device, typical sessions), the defining conventions, then a digest of the platform-specific rules from every HIG page (the platform digests collect them mechanically — group them by topic, keep the useful ones, drop trivia), the key numbers, what's new in 26/27 for that platform, and a "port to this platform" checklist. iOS/iPadOS: one-handed reach, tab bar first, sheets, large titles, iPad windowing and the adaptable sidebar, pointer and keyboard on iPad, Apple Pencil. macOS: windows and the menu bar as the command home, toolbars, sidebars, settings window, keyboard shortcuts, pointer and hover, density (13 pt body), Mac Catalyst, and the Oct 2026 touch input on Mac guidance from designing-for-macos/gestures/pointing-devices.

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
