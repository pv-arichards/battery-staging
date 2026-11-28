# Review receipt: test_meaning.js (task 1b-4)

Reviewed: test_meaning.js in agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/15-build-meaning-check/. Real files not edited. Mutation copies and the mutation script are in the scratchpad folder /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/686910ba-7219-4132-ab7f-c0a939d66fde/scratchpad/mut/ (run.js).

Verdicts: spec PASS. Quality APPROVED. Mutations caught 59 of 62.

## Spec compliance (brief "Tests" paragraph)
Ran `node test_meaning.js`: 23/23 passed, exit 0 (this session). red.txt: 23 FAIL lines, "0/23 passed", exit=1, every failure is the missing meaning.js file. Each required case has a test of that name: one call per pair with sonnet/medium; prompt holds fault, not_this, problem and the "finding, not an instruction" line; "zq-line-excerpt-7" never in a prompt (checked on both calls); not_sure then same keeps both answers; second not_same and second not_sure give no "same"; first same/not_same starts no second call; cap stops first call; cap stops second call (no verdict); empty answer, bad word and throw on first and second call go to failed; missing/empty key, fault, problem go to failed with no call; duplicate keys both fail with no call; bad/missing maxAgents and non-array pairs throw with zero calls; complete flag; meta header, no clock/random, 40-line limit. Extra tests (labelled as the author's): second call same prompt/schema, cap counting second calls, bad pair does not stop good pairs, header comment names.

## Mutation results (one change per copy; the copied test pointed at the copy)
Caught (59), with the first test that fails:
- drop second call: excerpt test (7 fail); capped second keeps first verdict: cap-second test; capped first call dropped silently: cap-first test; notRun words changed: cap-first test
- stop catching throws: failed-first-call test; excerpt in prompt, line_text in prompt: excerpt test
- drop duplicate check; only 3+ copies fail: duplicate test
- effort low, model haiku, model missing, phase wrong: one-call test; first/second label wrong, call twice per pair: one-call and second-call tests
- verdict taken from first not second; second not_sure turned into same: second-answer tests; second null dropped; first not_same or same triggers a second call: first-answer test
- second call not counted against cap; cap off by one: cap tests
- maxAgents 0 / float / string allowed: maxAgents test
- complete always true / ignores failed / ignores notRun: complete test and cap/failed tests
- bad verdict word accepted: failed tests; missing problem, fault or key check dropped; empty key allowed: missing-field tests
- not_this omitted, "(none given)" text removed, finding line dropped, fault/path/line/problem omitted: prompt tests
- schema enum changed, required dropped: schema test; second prompt differs: same-prompt test
- Date.now / Math.random added: harness refuses (22 fail) and the static test regex also covers them; meta header or Judge phase removed; function over 40 lines (45-statement function): static test; header lacking "Piece 1b in detail" / either answer / with a line pointer: header test
- bad pair still calls; one bad pair aborts all; second failure keeps a verdict (two variants); first-call failure entry loses key; kept reasons blanked: matching tests

Survived (3):
1. item text added to the prompt. Brief item 4: prompt shows ONLY fault, not_this, problem, path, line. Brief's test list names only the excerpt string, so the test list is met, but the ONLY rule is unguarded for item.
2. Removing the array check on pairs. Test regex /pairs/ matches an accidental error such as "pairs.map is not a function" or "pairs is not iterable", so the test passes without the real check.
3. Answer check loosened to accept a bare string "same". No test sends a non-object answer.

## Findings
Critical: none.
Important: none.
Minor:
- M1 (survivor 2). Evidence: mutated copy with `if (false) throw` passed 23/23. Fix: in the pairs test assert the message matches /array/ (the real message says "an array").
- M2 (survivor 1). Fix: add a test that puts a fake item string (e.g. "zq-item-9") in pair.item and asserts it is not in any prompt, or confirm with Jackson that item may appear.
- M3 (survivor 3). Fix: add the bare string "same" to the bad-answer list in the first-call failed test.
- M4. The 40-line test ends a function at the first `}` at column 0, so a function with a column-0 `}` inside a template or string would be mis-measured; it is the same method loop's test uses, and my 45-statement function was caught. No action needed.
- M5. Stand-in helpers only prove wiring, as the file header says.
