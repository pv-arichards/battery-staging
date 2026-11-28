# Brief for every section helper (deck v2)

S = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions

You write the slides for ONE section of the source page, as data, plus a trace file. Another helper writes each other section at the same time; touch only your two files. No git, no installs, nothing published, no web access.

## Read first, in full
1. Your section in `S/reports/kitt-catch-up.html` (the `<h2>` heading named in your prompt, up to the next `<h2>`). Every list item and table row there is one source point.
2. `S/plans/deck-v2-spec.md`, sections "Content rules" and "Rules the outline shows". These are the client's approved rules.
3. `S/reports/deck-v2/content.py`: the data shape, and a finished example (slides s1-3, s1-4).
4. `/Users/andre.richardson/Documents/jackson-richards/checks/check-kitt-deck-v2-slice1-2026-11-10.md`: what a checker found wrong in that example. Do not repeat those mistakes.
5. The section files your points come from in `S/reports/sections/` (the `N-name.md` and its `N-name-gaps.md`). Where a gaps file corrects a point, use the correction and say so in the trace.

## Rules (the client's, approved)
- Nothing dropped: every source point and every link of your section appears on your slides.
- Every sentence is built from source phrases, retold in everyday words for a new hire with no engineering background. Same meaning only: keep hedges ("meant to be", "pages read", "draft", "proposed", "guess"), keep who said it, keep dates. No added meaning, no cause or link the source does not state.
- Each content slide: a title that is a question a new team member would ask; an opening line of 1-3 sentences ending "(summary)" that says how the points connect, using only links a source states (or "Not stated in the sources"); at least 3 points (cards, columns, dated rows); every point carries its link(s); the slide's `sources` lists every link its points use.
- Quotes are short, word for word, after the explanation. A quote with a technical word gets a `plain` line ("In everyday words: ... (summary)").
- Every team word, product name, tool name or technical word on a slide gets its meaning on that slide in `terms`: `("word", "meaning from a source")` or `("word", "Not stated in the sources")`. Never invent a meaning.
- Disagreements between sources are shown side by side (style `comparison`, with an `axis` line), never settled by you.
- Fewer, fuller slides: merge related points onto one slide. Most sections need 2-5 slides.

## Data shape (Python, file `S/reports/deck-v2/parts/section_<letter>.py`)
```python
SLIDES = [
  {"id": "<letter>1", "style": "<one of the styles below>", "content": True,
   "where": "Part <N> · <section heading>", "title": "<question>?",
   "context": "<1-3 sentences> (summary)",
   "points": [{"label": "...", "text": "... (summary)", "quote": "...", "by": "<who, date>",
               "plain": "In everyday words: ... (summary)", "date": "<YYYY-MM-DD, timeline only>",
               "link": ("<url>", "<page name in everyday words>")  # or "links": [(...), (...)]
              }, ...],
   "axis": "<comparison only: what the sources disagree on>",
   "terms": [("word", "meaning or Not stated in the sources"), ...],
   "sources": [("<url>", "<name>"), ...]},
]
```
Points with no web link (a local Squire file): `"link": ("file:<path relative to S>", "<name>")`.
Styles for content slides (pick by the shape of the points): `key-concept` (label left, explanation right), `comparison` (2-3 cards side by side plus `axis`), `two-card-case`, `numbered-process` (steps 1-3), `four-column-process` (4 columns), `main-side-cards` (one main point plus 2-3 side cards), `vertical-timeline` (dated rows), `primary-source` (one key quote plus 2 "what to notice" points).

## Trace file (`S/reports/deck-v2/parts/section_<letter>-trace.md`)
One table row per sentence on your slides, and at least one row per source point:
`| <slide id>: <your sentence> | `<exact source words>` | <file> |`
`<file>` is `kitt-catch-up.html` or a file name in `reports/sections/` (for example `2-slack-gaps.md`). The source words go between backticks, word for word.

## Before you finish
Run `python3 S/reports/deck-v2/parts/check_part.py <letter>` until it prints 0 problems, and paste its output. Then re-read every sentence once as a new hire and fix any word they would have to look up.
End your reply with: slides written, points covered of how many, the check output, and a "Not done" list ("None" only if truly none).

## Added after the first sections came back: fit
`check_part.py` now also builds your slides and measures them at the client's two screen sizes (3440x1440 and 2056x1329). Every slide must fit above its footer with text at 20px or more. If a slide is too full, split it into two slides (each still 3+ points and a question title) or tighten wording with the same meaning. Never drop a point and never shrink text.
