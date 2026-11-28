Verdict: BLOCKING (3 items)

Reviewer: fresh Sonnet reviewer, round 2 (crumbs). Scope: "Piece 2 in detail" (plan lines 39-55). Read-only except this receipt.

## Round 1 items (B1-B6) re-checked
- B1 fixed. Plan line 42: "Input per set (mine): `targets` ... and `context` (files the finders read but never cite)... A finding on a context file is dropped by code and logged." Line 44 gives finder inputs. Files exist (find under T/targets: known-fail/{README.md,slugify.js,slugify.test.js}, known-pass/{same three}, known-fail-writing/release-plan.md, and the -contract folders with request.txt and criteria.txt).
- B2 partly fixed. Line 47 now states the shape and the `findings` key (score_review.py:84-90 reads result["findings"]), and the last done-point pipes the result into the real score_review.py. NOT fixed: nothing forces `line` to be a whole number (see R2-3).
- B3 partly fixed. Line 46 adds "repeat of another finding in the group" (see R2-2).
- B4 fixed. Line 47: "`failed` names every helper that returned nothing usable or threw; `complete` is false whenever notRun or failed is not empty"; line 52 tests "a helper that returns nothing or throws listed in `failed` with `complete` false".
- B5 fixed. Line 48 names model and effort per role (mine); line 52 tests "every call carrying model and effort with Sonnet or Haiku only"; line 54 says stand-in helpers "only prove the wiring". `effort` and `agentType` are real agent() options: guide text in session 686910ba...jsonl: "agent(prompt, opts?: {label?, phase?, schema?, model?: string, effort?: string, ... agentType?: string})".
- B6 accepted. Line 44 has the anchoring rule ("for something missing, cite the line where it should be or the line of the rule it breaks"); whether real helpers choose the allowed line is only provable in piece 3, which line 54 names.
- Workflow guide quotes confirmed word for word in the session log: "find any bugs -> a few finders, single-vote verify"; "dedup vs ALL seen - plain code, not an agent"; "No silent caps: ... `log()` ... what was dropped". Plan line 41 now says the skill has no file on disk.

## What changed since round 1
Draft 2 added: targets/context per set, finder inputs and anchoring rule, checker "repeat" answer, full result shape with notRun/failed/complete, models and effort per role, the "what these tests cannot show" line, and tests for failure, cap, models and the real scorer. Done-points: 3 (ok, each has a test or receipt).

## BLOCKING

R2-1. The loop cannot do two things the plan gives to "code". The same guide text says of Workflow scripts: "No filesystem or Node.js API access." (session log 686910ba..., after "Script body hooks"). (a) Line 46: "A finding whose quote does not match the file's real line is knocked down by code." The script cannot read the real line. (b) Line 47: "Result shape, written to a file". A script only returns a value. Fix: say how the file text reaches the script (put each target file's lines in `args`, supplied by the caller) so the code can compare the quote; say the script returns the result and the caller (or test_loop.js) writes it to a file. Add a test where the quote differs from the args text and the finding is knocked down.

R2-2. Different problems on one line may be wrongly merged, and nothing tests it. Line 45 groups by "file name and line"; line 46 lets the checker mark a finding "repeat of another finding in the group", but "repeat" is never defined. M1 and N1 can both sit on slugify.js line 7 (key allows N1 there, plan line 20); a checker that calls the N1 finding a repeat of M1 (both mention dashes) makes N1 MISSED, failing the set. Piece 1 tests exactly this case (plan line 35); piece 2 has no matching test. Fix: define repeat as "the same fault, not just the same line", tell the checker that a finding about a different fault stays kept, and add a test with two differently worded true findings on slugify.js line 7 (one about trimming, one about the tests) that both stay in `findings`, plus one test where two wordings of the same fault leave one.

R2-3. Whole-number line is still only a request. Line 44 asks the finder for a whole number but no schema or code check is named. score_review.py:17-19 rejects a text or boolean line (finding becomes EXTRA, set fails) and check_finding does not exit 2 on it. Round 1 B2 asked for a schema and a malformed-reply test. Fix: give finder replies a schema with `line` as integer (the agent() `schema` option exists), have code drop a finding without an integer line into `failed`, and add a test for it.

## Not blocking
- Set 1 and set 2 context files: request.txt and criteria.txt live in sibling folders (known-pass-contract, known-fail-contract, known-fail-writing-contract), not in the set folder. Name those paths in line 42.
- Line 44's anchoring rule and line 47's shape are choices; only line 47 carries (mine) in the shape list at line 55. Mark the anchoring rule (mine) too.
- A duplicate of one fault on two different lines (for example N2 at release-plan.md line 9 and line 16) is in two groups and not merged; piece 3 would show it as EXTRA. Note it under "What these tests cannot show".
