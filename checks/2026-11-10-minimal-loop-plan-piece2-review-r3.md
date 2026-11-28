Verdict: PASS

Reviewer: fresh Sonnet reviewer, round 3 (triple check). Scope: "Piece 2 in detail" (plan lines 39-55). Read-only except this receipt.

## What changed since round 2 (each R2 item re-checked against the plan text)
- R2-1 fixed. Plan line 41: "a Workflow script has 'No filesystem or Node.js API access' (workflow guide). So the caller ... reads every target and context file and passes their text in `args` (`files`: name to list of lines), and writes the returned result to a file itself". Step 3 ends: "Code compares each quote with the real line from `files` and knocks the finding down when they differ." Done-point 2 lists "a quote that does not match the real line knocked down". Guide quote confirmed in session log 686910ba (9 hits).
- R2-2 fixed. Step 3: "A repeat means the same fault: fixing the one kept fixes the other (the old script's own wording, jx-audit-tree-shake workflow.js line 478); two different faults on the same line are both kept." workflow.js line 478 reads "Group findings that describe the same fault: fixing the kept one fixes the others." Done-point 2 lists "two findings on one line that the checker calls different faults both kept" and "repeats and knocked-down findings left out of `findings`".
- R2-3 fixed. Step 1: schema forces `line` as a whole number ("forced to call a StructuredOutput tool" confirmed in the log, 7 hits), "code still sends any finding whose line is not a whole number, or whose file is not a target, to `failed`". Done-point 2: "a finder line that is not a whole number sent to `failed`". score_review.py lines 17-19 would otherwise make such a finding EXTRA, so the guard matters and is in place.

## Triple check, whole section
- Facts and files: guide quotes ("find any bugs → a few finders, single-vote verify", "dedup vs ALL seen — plain code, not an agent", "No silent caps", "log() what was dropped") all found in the session log. Trial-plan Q8 at trial-plan.md line 227 reads "As planned (Haiku for small finders)". SKILL.md line 37 is step 7 (writes the returned object to a file). harness.js exists in tests/ and takes {file, source, responder, args}; it records label and model per call (harness.js line 74) and passes all opts to the responder. Memory file battery-install-one-way.md exists.
- Result shape vs score_review.py: load() reads result["findings"]; each finding needs where (object with text path) and text problem (check_finding lines 55-64); extra keys (knocked, notRun, failed, complete) are ignored. The plan's shape fits, so a correct run can pass the scorer.
- Wrong run hidden? A finding with a non-integer line, a context-file finding, or a mis-quoted finding cannot reach `findings`. See N-1 for the one remaining gap.
- Done-points: 3, each testable with a failing case (point 1 red.txt, point 2 a named test per behaviour, point 3 a receipt as in piece 1).
- (mine) marking: present on folder, targets/context, one finder per file, checker per group, models, shape.

## BLOCKING
None.

## NON-BLOCKING (carried from round 2 or new; small fixes)
N-1 (new). score_review.py ignores `complete`. Set 1 has no key items, so a run whose finders all failed or were cut short returns empty `findings` and the scorer exits 0, although the plan says "a cut-short run never looks clean" (step 4). Fix: add one sentence to "What these tests cannot show" or to the piece 3 line: "piece 3 counts a set as passed only when the scorer exits 0 and `complete` is true".
N-2 (R2, not fixed). Line 42 says "the set's request.txt and criteria.txt", but they live in sibling folders: T/known-pass-contract, T/known-fail-contract, T/known-fail-writing-contract (find output this session). Fix: name those paths in line 42.
N-3 (R2, not fixed). The finder rules in step 1 (anchoring: "for something missing, cite the line where it should be ..."; "report each distinct problem once") are not marked (mine) and are not in the final "Picks of mine" list. Fix: add (mine) and list them.
N-4 (R2, not fixed). A duplicate of one fault on two different lines (for example N2 at release-plan.md lines 9 and 16) sits in two groups and is not merged; piece 3 would show it as EXTRA. Fix: add one line under "What these tests cannot show".
N-5 (minor). The done-point "every call carrying model and effort" needs the test to read effort from the responder's opts; harness.js records only model in `calls` (lines 13, 74), though the responder receives all opts. Fix: say in the test seam line that effort is read in the responder.
