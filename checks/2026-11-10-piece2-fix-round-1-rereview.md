Verdict: all findings addressed

Scope: fix round 1 of piece 2 (loop.js, test_loop.js in W2). Read-only; probes run on a scratch copy with the real harness.

## Verdicts
- B1: ADDRESSED. loop.js:59-61 (requireInput) throws unless targets is a non-empty array of non-empty text names and context an array of text names; called at loop.js:203 right after requireCap, before any helper call. Probes via harness.js: targets [] , no targets, and typo'd `target` each REFUSED with 0 helper calls.
- B2: ADDRESSED. loop.js:62-68 checks files is an object and every target and context name is an own key holding an array of text lines. Probe `files: {}` with target a.js: REFUSED ("files has no list of text lines for a.js"), 0 calls. Test at test_loop.js:196 also covers undefined entries, non-array, non-text lines.
- N1: ADDRESSED. loop.js:184 knocks a repeat down when its target was knocked down (reason "repeat of knocked-down finding N"); self, out-of-range, missing-number and repeat-of-repeat still fall to failed (loop.js:185). Test at test_loop.js:159 asserts complete true; test at :170 guards the failed cases.

## New breakage
- Valid input refused? No. Probes accepted and ran: empty context [], a target with an empty lines array [], and context file present in files (each 1 helper call, complete true). Extra unused names in files are allowed.
- Function length: requireInput is 11 lines, settle 12; the suite's size test (all functions at most 40 lines) passes.
- Test coverage: the replaced N1 test now asserts the new behavior; the failed-path coverage moved to the self/nothing/other-repeat test. Full suite re-run on the scratch copy: 24/24 passed.

## Deferred
- Quote whitespace match (loop.js:158 quoteMatches uses trim): out of scope as told.
- Minor, not blocking: a repeat whose target is a "missing" verdict has no dedicated test (it falls to failed via loop.js:185; self/nothing/repeat-of-repeat are tested).
