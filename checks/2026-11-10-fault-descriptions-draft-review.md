# Receipt: fault-descriptions-draft.md check (2026-11-10)
File checked (unchanged): /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/10-build-answer-key-scorer/fault-descriptions-draft.md
Log: /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/b13933bd-de01-44bb-aebb-225dc8e0ce43.jsonl (the path in the task, .claude-placeholder, was replaced as the task said)

## Check 1: Fault quotes word for word in log. PASS
Command: grep -o -F -- "<text>" <log> | sort | uniq -c. Each of the five found, 4 matches each, text identical:
- M1: "the broken code never trims the dashes at the start and end, though its instructions promise it"
- N1: "the broken code's tests never test trimming (same mistake, seen from the tests)"
- M2: "the fake memo releases on a Friday, which its own rules forbid"
- M3: "the fake memo has nobody in charge online after Thursday's small release"
- N2: "the memo never says to watch errors after Friday's big release, which its rules require"
Apostrophes are plain ASCII in the log (matched with -F).

## Check 2: ids, sets, kinds match answer-key.json. PASS
Draft: M1 set 2 planted, N1 set 2 near-miss, M2 set 3 planted, M3 set 3 planted, N2 set 3 near-miss.
answer-key.json: known-fail has M1 planted, N1 near-miss; known-fail-writing has M2 planted, M3 planted, N2 near-miss. Same ids, sets, kinds.
(Draft says "set 2" and "set 3"; answer-key.json uses set names, not numbers. The mapping known-fail = 2 and known-fail-writing = 3 is not stated in the key. Not blocking.)

## Check 3: "Not this" lines. PASS
Present on M1, N1, N2; each carries "(mine)". None contradicts its Fault line (M1/N1 point at each other as the two views; N2's excludes the 2% wording finding, a different fault).
Observation, not blocking: M2 and M3 have no "Not this" line.

## Check 4: Jackson's three answers. PASS
Command: grep -o -F / grep -c -F.
- "Near-misses are required too": log 10 hits; trial-plan.md 1 hit; task_plan.md 0.
- "Exact line only": log 10 hits; trial-plan.md 1; task_plan.md 0.
- "Any extra fails": log 28 hits; trial-plan.md 3; task_plan.md 1.
(trial-plan.md and task_plan.md in /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-05-bat-code-review-workflow/)

Result: PASS, 0 blocking.
