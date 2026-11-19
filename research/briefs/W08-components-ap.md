# Writer brief W08-components-ap

Read the spec first and follow it exactly: research/REFERENCE-SPEC.md
Also read: research/canonical-facts.md (current facts and the stale values to avoid).
Start no subagents. Write only the output file(s) named below; modify nothing else.
HIG pages are Markdown snapshots (19 Nov 2026) named by slug; transcripts are WWDC talk transcripts; talk notes are summaries of them.

## Output
- apple-design/references/components-actions-presentation.md
Line budget: about 460 lines (include a Contents list).

## Inputs — HIG pages (read in full)
- research/hig-corpus/buttons.md
- research/hig-corpus/context-menus.md
- research/hig-corpus/dock-menus.md
- research/hig-corpus/edit-menus.md
- research/hig-corpus/home-screen-quick-actions.md
- research/hig-corpus/menus.md
- research/hig-corpus/ornaments.md
- research/hig-corpus/pop-up-buttons.md
- research/hig-corpus/pull-down-buttons.md
- research/hig-corpus/the-menu-bar.md
- research/hig-corpus/activity-views.md
- research/hig-corpus/action-sheets.md
- research/hig-corpus/alerts.md
- research/hig-corpus/page-controls.md
- research/hig-corpus/panels.md
- research/hig-corpus/popovers.md
- research/hig-corpus/scroll-views.md
- research/hig-corpus/sheets.md
- research/hig-corpus/windows.md

## Other inputs
- research/talk-notes/E-navigation-platforms.md (pickers/menus/actions talk part)
- research/talk-notes/B-liquid-glass.md (button styles, menus in iOS 27)

## What this file must cover
One section per component (group small ones). For each: use when / avoid when, the key rules (paraphrased from the bold rule sentences), specs and numbers, platform differences, API names (SwiftUI/UIKit/AppKit from the developer links), and the web equivalent element or pattern in a few words. Must-haves: button styles and roles (prominent for the most likely action, at most one or two per view, style not size to mark preference, destructive never primary, 44x44 pt / 60x60 pt hit regions, press states), menus (ordering, grouping, icons — note the June 2026 menu-icon guidance), context menus, the macOS menu bar (standard menus and items, keyboard shortcuts), sheets (detents, grabber, dismiss, the March 2026 button-placement update), alerts (when, title/message/buttons, button order, never on launch), action sheets, popovers, panels and windows (macOS), page controls, scroll views (edge effects link liquid-glass.md).

## Finish
Run the spec's final self-check (grep numbers and API names against your inputs). Reply with one line per file: path, line count, and anything you could not verify.
