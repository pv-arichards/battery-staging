Verdict: PASS

Reviewed: test_loop.js (W2 folder 11-build-loop-find-check). Read-only except this receipt; mutations ran on scratch copies only. No git.

Evidence
- red.txt is real: 21 FAIL lines, last line "0/21 passed", cause ENOENT on loop.js (red.txt). test_loop.js now runs 21/21 pass, three runs in a row, same result (deterministic: stand-in helpers, no clock or randomness, tmp dir only).
- Each done-point 2 case was checked by breaking loop.js on a scratch copy. Every mutation made a named test fail: quote check removed (test_loop.js:104), no lowercase in dedupe (:71), group by file only (:78), complete always true (7 tests), limit words changed or notRun push removed or cap off by one (:178), finder model/checker effort changed (:192), context drop off (:64), whole-number check off (:117), repeat-of-unkept accepted (:159), missing verdict treated as kept (:151), maxAgents check off (:168), schema integer to number (:204), helper throw not caught (:132, :142), result shape without where (:84).
- Only surviving mutant: removing `s.of !== i + 1 &&` in loop.js:167. It is equivalent (a self-repeat is never state 'kept', so the other condition already rejects it). Not a defect.
- The score test (:237-257) really runs `python3 -I .../10-build-answer-key-scorer/score_review.py answer-key.json <set> <file>` on all three practice sets and asserts exit 0 or 1 (:255); null status (python missing) or 2 (cannot read) fails it.

Non-blocking notes (not defects against the brief)
- The scorer tolerates a finding with no `where` (exit 1, EXTRA at None:None), so the score test alone would not catch a wrong result shape; the shape test (:84) does. Fix if wanted: also assert stdout contains no "None:None".
- The score test does not assert that items are FOUND, only exit 0 or 1, which is exactly what the brief asks for.
- Report path: task-2-report.md sits in the W2 folder, not in tasks/ (brief said same folder; fine).
