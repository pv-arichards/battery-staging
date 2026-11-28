# Task 2 report: loop.js and test_loop.js (find and check)

Status: DONE_WITH_CONCERNS. No git commands run. No helpers dispatched.

## Implemented
- `loop.js`: Workflow script. Inputs in args: `maxAgents` (required whole number >= 1, else throws before any call), `files` (name -> lines), `targets`, `context` (request and criteria go in `context`).
- Find: one haiku/low finder per target, schema forced (`line` integer). Code drops findings on context files (logged), sends non-target files and non-whole-number lines to `failed`.
- Dedupe in code (file, line, problem lowercased), group by file+line, one sonnet/medium checker per group. Verdicts kept / knocked / repeat; quote compared (trimmed) to the real line, mismatch knocks down.
- Result `{findings, knocked, notRun, failed, complete}`; findings in `{where:{path,line}, problem}`. Cap counted per call; skipped calls go to `notRun` as "<label>: not run: helper limit reached". `complete` false if notRun or failed non-empty.
- `test_loop.js`: 21 tests, plain Node, built-ins only.

## TDD evidence
- RED: `node test_loop.js > red.txt` before loop.js existed: exit 1, "0/21 passed" (ENOENT on loop.js). Saved as red.txt.
- GREEN: `node test_loop.js` -> "21/21 passed", exit 0.
- Mutation check (4 mutations, each makes exactly 1 test fail, then restored): quote check removed, repeat-drop removed, cap check removed, whole-number check removed.

## Files (all in the W2 folder)
loop.js, test_loop.js, red.txt, task-2-report.md

## Self-review
- Every done-point 2 item has a test. Functions are all under 40 lines (a test checks this for top-level functions).
- The score test runs python3 -I score_review.py on all three real practice sets with stand-in helpers built from the answer key; exit 0 or 1 required.

## Concerns (mine, for Jackson's read)
- Choices beyond the brief: a missing verdict, a repeat pointing at a finding not kept (or itself), or a malformed verdict goes to `failed` (fail closed). Quote match is trimmed exact equality, so a partial quote knocks the finding down. A finding on a non-target, non-context file goes to `failed`; on a context file it is dropped and logged.
- Model names used are the strings 'haiku' and 'sonnet'; whether the real Workflow runtime accepts those exact strings is unchecked here (harness only records them).
- Top-level `return` and `await` in the script body work in the harness; the real runtime's handling is not verified here.
- Wording of the helper prompts is mine; real helpers' behavior is the proof run (piece 3).

## Fix round 1 report
Red output saved in fix-round-1-red.txt (21/24 passed before the code change).

- B1 (empty or missing targets, typo'd key): test "bad targets or context are refused with zero helper calls (B1)" (also a `target:` typo case). Red: `Missing expected rejection: {"targets":[]}`. Change: new `requireInput` at loop.js:59, called at loop.js:203 after `requireCap`; throws unless targets is a non-empty array of text names and context an array of text names.
- B2 (name missing from files): test "a target or context name missing from files, or not an array of text lines, is refused with zero helper calls (B2)". Red: `Missing expected rejection: {"files":{}}`. Change: same `requireInput` (loop.js:59 onward) checks every target and context name is in `files` with an array of text lines.
- N1 (repeat of a knocked-down finding): old test replaced by "a repeat of a knocked-down finding is knocked down too (N1); complete stays true"; added "a repeat pointing at itself, at nothing, or at another repeat goes to failed" (it already passed; guards the fail-closed rest). Red: strict-equal failure on the new N1 test. Change: loop.js:184 knocks the repeat down when its target was knocked down.

Deferred as told: quote whitespace match (loop.js, quoteMatches).

### Final full output of `node test_loop.js` (exit 0)
PASS one finder per target file and none for context files
PASS finder prompt carries the target, every context file, and the wording about distinct problems and whole-number lines
PASS a finding on a context file is dropped and logged
PASS exact repeats (same file, line, problem, capitals ignored) are dropped: one checker, one finding
PASS one checker per file-and-line group
PASS result has the exact shape and findings use where.path and where.line
PASS knocked-down and repeat findings are left out of findings, and listed in knocked
PASS a quote that does not match the real line knocks the finding down
PASS two findings on one line that the checker calls different faults are both kept
PASS a finder line that is not a whole number goes to failed (and not to findings)
PASS a finding on a file that is neither target nor context goes to failed
PASS a finder that returns nothing or throws is listed in failed; complete is false
PASS a checker that returns nothing or throws: its group is in failed, not kept; complete is false
PASS a verdict missing for a finding goes to failed
PASS a repeat of a knocked-down finding is knocked down too (N1); complete stays true
PASS a repeat pointing at itself, at nothing, or at another repeat goes to failed
PASS bad targets or context are refused with zero helper calls (B1)
PASS a target or context name missing from files, or not an array of text lines, is refused with zero helper calls (B2)
PASS a missing or bad maxAgents is refused with zero helper calls
PASS a cap that stops calls lists them in notRun with the exact words, complete false, and never exceeds the cap
PASS every call carries model and effort: finders haiku/low, checkers sonnet/medium
PASS every call forces a schema with an object root
PASS the result file is accepted by piece 1 score_review.py (exit 0 or 1, never 2) on each practice set
PASS loop.js has a meta header, only plain JavaScript, no clock or randomness, and every function is at most 40 lines
24/24 passed
