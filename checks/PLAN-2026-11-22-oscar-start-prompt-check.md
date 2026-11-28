# Plan: Oscar start prompt check (2026-11-22)

Skills applied (invoked first, in order):
1. claims-verification: list each claim word for word, mark src/inf, produce a receipt file with verdict + verbatim evidence. Failed-check rules: no receipt = UNCHECKED; excerpts must exist on the page; no reword.
2. verify-before-done: state claim and proof before running; run real checks with an odd input; report PASS/FAIL/BLOCKED; "unavailable" for checks not run.

Open:
- START-PROMPT-oscar-successor.md (target)
- SUCCESSOR-PROMPT-MUST-HOLD.md (12 points)
- every path and source the prompt names

Tests:
- Paths: `test -e` on each full path (script).
- Headings: grep exact heading text in each named file.
- Jackson quotes: script checks that the quote string is a substring of its source, and whether it is the whole message (not a cut piece).
- sha256: `shasum -a 256` compared to the first-12 marks.
- Orders: read each imperative in the prompt and check against Jackson's source text.
- Secrets/personal detail: grep for keys, emails, tokens.
- Cold-start: walk the prompt as a fresh agent, note unresolved references.
- 12 points: grade each met / partly / not met with evidence.
Receipt: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-22-oscar-start-prompt-claims.md
