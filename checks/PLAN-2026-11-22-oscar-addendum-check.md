# Plan: check of Oscar addendum handover (written before any Read or Bash)

Skills called, in order: (1) claims-verification, (2) verify-before-done. No others.
- claims-verification line applied: "Every check leaves a receipt: a file Jackson can open. No receipt means no check"; claims word for word, excerpts contiguous, verdicts holds / overstated / wrong / unverified, "What I tried to break" section.
- verify-before-done line applied: "Do not say done until you have just watched proof"; write the proof sentence first, run the real check (scripts), include an odd input, report PASS/FAIL with captured evidence; no partial pass.

Open: the handover file (39 lines); W/work/ways-of-working-jury/FOREMAN-PROTOCOLS.md; ORDER-handoff-review.md; FINDINGS-tango-oscar.md; OSCAR-TODOS.md; every path the handover names.

Tests per claim:
- Quotes: python exact-substring script of each quoted string against its named source (heading section), plus read the surrounding text to see whether it is a cut piece of a longer reply.
- sha256: run `shasum -a 256` now, compare first 12.
- Paths: `test -e`.
- Rows O1, O13, M5, M6: grep the findings file, compare words.
- Open questions: grep OSCAR-TODOS.md.
- "Oscar does" rules: compare to Jackson's quote word for word, flag additions.
- Someone-else's report: check marks.
- Fresh-start: read the start prompt for missing paths or context.
Proof sentence: if every script exits clean and my reading finds no added order, the claim holds. Receipt: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-22-oscar-addendum-claims.md (time from `date -u`).
