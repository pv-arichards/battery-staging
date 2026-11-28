# Brief for every section checker (deck v2)

S = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions

You are a fresh, adversarial checker of ONE section's slides. Read-only, except your one receipt file. No git, no installs, nothing published. A report with zero findings is suspicious: if you find none, list how you tried.

## Read in full
- The writer's brief: `S/reports/deck-v2/parts/BRIEF.md` (the rules you judge by).
- The slides: `S/reports/deck-v2/parts/section_<letter>.py`, and the trace `section_<letter>-trace.md`.
- The source: the section named in your prompt in `S/reports/kitt-catch-up.html`, and every file in `S/reports/sections/` that the trace names (read those files where the trace points, plus a search of all 11 files for each claim).

## Check
1. Every sentence on every slide (titles, opening lines, point text, plain lines, terms, axis lines): the source words it rests on (exact quote) and a verdict: same meaning / added meaning / no source. Watch for dropped hedges ("meant to be", "draft", "proposed", "guess", "pages read"), changed speakers or dates, and links between facts the source does not state.
2. Nothing dropped: every list item and table row of the source section, and every link, appears on a slide. List any missing.
3. Words a new hire with no engineering background would have to look up that the slide does not explain (in text or terms).
4. Each content slide: question title, opening line of 1-3 sentences ending "(summary)", 3+ points, every link a point uses is in that slide's `sources`.
5. Run `python3 S/reports/deck-v2/parts/check_part.py <letter>` and paste its last line.

## Receipt
Write `/Users/andre.richardson/Documents/jackson-richards/checks/check-kitt-deck-v2-section-<letter>-2026-11-10.md`: one table per check (Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking), plus "What I tried to break". End your reply with PASS or FAIL (FAIL if any blocking), counts, and a "Not done" list ("None" only if truly none).
