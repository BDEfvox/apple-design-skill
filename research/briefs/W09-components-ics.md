# Writer brief W09-components-ics

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/components-input-content-status.md
Line budget: about 460 lines (include a Contents list).

## Inputs — HIG pages (read in full)
- research/hig-corpus/color-wells.md
- research/hig-corpus/combo-boxes.md
- research/hig-corpus/digit-entry-views.md
- research/hig-corpus/image-wells.md
- research/hig-corpus/pickers.md
- research/hig-corpus/segmented-controls.md
- research/hig-corpus/sliders.md
- research/hig-corpus/steppers.md
- research/hig-corpus/text-fields.md
- research/hig-corpus/toggles.md
- research/hig-corpus/virtual-keyboards.md
- research/hig-corpus/boxes.md
- research/hig-corpus/collections.md
- research/hig-corpus/column-views.md
- research/hig-corpus/disclosure-controls.md
- research/hig-corpus/labels.md
- research/hig-corpus/lists-and-tables.md
- research/hig-corpus/lockups.md
- research/hig-corpus/outline-views.md
- research/hig-corpus/tab-views.md
- research/hig-corpus/charts.md
- research/hig-corpus/image-views.md
- research/hig-corpus/text-views.md
- research/hig-corpus/web-views.md
- research/hig-corpus/activity-rings.md
- research/hig-corpus/gauges.md
- research/hig-corpus/progress-indicators.md
- research/hig-corpus/rating-indicators.md
- research/hig-corpus/token-fields.md

## Other inputs
- research/talk-notes/I-data-system-ai.md (the two charts talks)
- research/wwdc-transcripts/I-data-system-ai__wwdc2022-110340__design-an-effective-chart.txt
- research/wwdc-transcripts/I-data-system-ai__wwdc2022-110342__design-app-experiences-with-charts.txt

## What this file must cover
One section per component (group the tiny ones). Same sub-parts as the spec: use/avoid, rules, specs, platforms, API names, web equivalent. Must-haves: text fields (keyboard types, placeholder vs label, validation, secure entry), toggles vs checkboxes per platform, segmented controls (count limits if stated, not for actions), pickers (styles, when a menu is better), sliders and steppers, virtual keyboards (types, return key labels, accessory views), lists and tables (styles: plain, grouped, inset grouped; row anatomy; swipe actions; editing), collections, disclosure, labels, lockups (tvOS), charts (marks, axes, accessibility, Audio Graphs, choosing a chart, the talk's guidance on simplicity), progress indicators (determinate vs indeterminate), gauges, rating indicators, activity rings (Apple-only, don't imitate).

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
