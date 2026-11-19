# Writer brief W06-a11y-writing

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/accessibility-inclusion.md
- apple-design/references/writing.md
Line budget: accessibility-inclusion.md about 300 lines; writing.md about 220 lines.

## Inputs — HIG pages (read in full)
- research/hig-corpus/accessibility.md
- research/hig-corpus/inclusion.md
- research/hig-corpus/voiceover.md
- research/hig-corpus/writing.md
- research/hig-corpus/right-to-left.md
- research/hig-corpus/typography.md

## Other inputs
- research/talk-notes/FG-writing-accessibility.md
- research/wwdc-transcripts/(every file starting with F-writing__ or G-accessibility__)

## What this file must cover
accessibility-inclusion.md: the contrast table and the control-size table per platform (default and minimum sizes) copied exactly; text size support (Dynamic Type, largest accessibility sizes); VoiceOver (labels, hints, traits, order, grouping, custom actions, rotors as named); Voice Control, Switch Control, Full Keyboard Access; Reduce Motion, Reduce Transparency, Increase Contrast, Bold Text, Differentiate Without Color, Smart Invert if named; captions and audio descriptions; cognitive accessibility; custom controls (the WWDC26 talk); inclusion (language, gender, diverse people in imagery, avoiding stereotypes, accessibility of game content); localization pointers (right-to-left, text expansion). End with a compact "accessibility acceptance checklist".
writing.md: voice and tone; clarity and brevity; labels and buttons (verbs, title-style capitalization per Apple style, consistent naming through a flow); alerts (titles, messages, button labels); errors; empty states; onboarding and permission strings; naming features (WWDC26 talk); personality without jokes that wear thin (2024 talk); inclusive language; a short before→after examples table.

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
