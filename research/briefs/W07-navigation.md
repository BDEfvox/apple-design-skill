# Writer brief W07-navigation

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/navigation-structure.md
Line budget: about 330 lines.

## Inputs — HIG pages (read in full)
- research/hig-corpus/tab-bars.md
- research/hig-corpus/sidebars.md
- research/hig-corpus/split-views.md
- research/hig-corpus/toolbars.md
- research/hig-corpus/path-controls.md
- research/hig-corpus/search-fields.md
- research/hig-corpus/searching.md
- research/hig-corpus/modality.md
- research/hig-corpus/tab-views.md
- research/hig-corpus/designing-for-ios.md
- research/hig-corpus/designing-for-ipados.md
- research/hig-corpus/designing-for-macos.md

## Other inputs
- research/talk-notes/E-navigation-platforms.md
- research/wwdc-transcripts/E-navigation-platforms__wwdc2022-10001__explore-navigation-design-for-ios.txt
- research/wwdc-transcripts/E-navigation-platforms__wwdc2024-10147__elevate-your-tab-and-sidebar-experience-in-ipados.txt
- research/wwdc-transcripts/E-navigation-platforms__wwdc2020-10205__design-with-ios-pickers-menus-and-actions.txt
- research/wwdc-transcripts/E-navigation-platforms__wwdc2026-292__design-intuitive-search-experiences.txt
- research/wwdc-transcripts/E-navigation-platforms__wwdc2020-10206__designed-for-ipad.txt

## What this file must cover
Decision-making about structure: how to map an app's information architecture to navigation; a decision table (tab bar vs sidebar vs split view vs hierarchical push vs modal vs page/flat); tab bar rules (tabs navigate and never act, how many, no overflow, never hide/disable tabs, labels and symbols, search tab, the sidebar-adaptable tab bar on iPad, customization); sidebars (levels, iPad and Mac behaviour); split views (2 and 3 columns); hierarchical navigation (back, titles, large titles); toolbars as action placement (what goes where; the visual glass details belong to liquid-glass.md); search (where it lives per platform, scopes, suggestions, results, the June 2026 terminology updates, the WWDC26 search talk); modality (when to interrupt, sheets vs full-screen vs popover vs alert, always an exit); macOS specifics (window toolbars, menu bar as the command home, path controls). Include an ASCII sketch for the three most common app structures.

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
