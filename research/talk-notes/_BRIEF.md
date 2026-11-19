# Brief: notes from Apple design talk transcripts

You are writing research notes for a new Claude skill that helps an AI design UI/UX "the Apple way",
grounded in Apple's Human Interface Guidelines (HIG) and Apple's own WWDC design talks.
Start no subagents. Do the work yourself.

## Input
Transcript files (plain text; first lines give title, URL, summary) in:
research/wwdc-transcripts/
Read every file whose name starts with your group prefix(es), in full.

## Output
Write exactly ONE file (and modify nothing else):
research/talk-notes/<GROUP>.md

## Format
# <Group title> — notes from Apple design talks

Then, for EACH talk, in chronological order (oldest first):

## <Talk title> (<event, year>)
URL: <url>
- **Core ideas** — 3–8 bullets, in your own words. The ideas a designer must internalise.
- **Concrete guidance** — bullets of specific, actionable rules: numbers, durations, sizes, ratios,
  named components, named APIs or modifiers, exactly as the speaker said them. If the talk gives none, write "none".
- **Examples Apple used** — which Apple apps/screens illustrated the point (one line each).
- **One short quote** — at most 25 words, verbatim, the line that best captures the talk.
- **Still current?** — one line. Talks before June 2025 predate Liquid Glass (iOS 26). Say which visual specifics
  are superseded (e.g. old tab bar / navigation bar looks, flat materials) and which principles still hold.

After all talks:

## Synthesis for a designer agent
- 8–15 bullets: recurring themes across these talks, any tensions between them, and what an AI designing an
  Apple-like interface should DO differently because of these talks (phrase as instructions).
- A short list "Facts that need care": numbers or API names from these talks that are easy to get wrong.

## Rules
- Paraphrase. Do not reproduce long passages; the only verbatim text is the one short quote per talk.
- Every number and API/modifier name you write must appear in the transcript. Never add API names or values
  from memory. If the transcript is ambiguous (speech-to-text errors happen, e.g. "glass effect" vs `glassEffect`),
  write what was said and add "(as spoken)".
- Be specific over generic: "tab bars float above content and minimize on scroll" beats "navigation is modern".
- Length: about 250–450 words per talk, plus the synthesis.
- When done, reply with one line: the output path and the number of talks covered.
