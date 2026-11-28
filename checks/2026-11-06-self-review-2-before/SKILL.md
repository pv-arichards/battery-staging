---
name: bat-code-review-workflow
description: Runs finished work through Battery's review train in order (3 self-review rounds by the tree shake, then a read-only GitHub Copilot review, then Jackson's approval), all logged under one train run id so any run can be traced to its session, helpers and project. Use when code, a plan or spec, research, or a skill, hook or agent is finished and about to be claimed done or sent to Jackson. Not for work still being shaped.
---

# bat-code-review-workflow

Jackson, 2026-11-05: agents review their own work "in a sequence of steps", round 1 exhaustive, round 2 "crumbs", round 3 "close to impossible to get to"; "3 rounds, then re-plan once"; then the outside review ("Copilot replaces Glean"); "then it comes to me for approval". Also "One at a time" and "Your yes each time".

Paths: B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness. Every command below is run from B. Every step is required; if one cannot be done, stop and tell Jackson at the top of your reply (AGENTS.md "Fail closed"). Write DIR (the work's folder) and FILES (the work's files, inside DIR) once and reuse the same ones in stations 4 and 6.

## Stations, in order

1. **Open the run.** `python3 -I tools/train_ledger.py new-run --project <the work's folder>` and keep the printed id as RUN. Only one run may be open at a time: this is refused while another is open. A run ends with an approval, or with `python3 -I tools/train_ledger.py close --run ID --reason "<why>"` when it ended at Jackson (refused, re-plan refused, Copilot FAIL). Close only on his say.
2. **Write the contract.** In a scratch folder, write `request.txt` (Jackson's request, word for word) and `criteria.txt` (his done-criteria, one per line, each from his words or an approved spec). Copilot is read-only and cannot run commands, so each criterion must be checkable by reading the files; a command's result is proven by the review's `check` in station 3 (mine: Copilot marked "tests print ok" NOT MET in the 2026-11-05 run because it could not run them).
3. **Self-review (3 rounds).** Start the Workflow tool with `scriptPath` = B/.claude/skills/jx-audit-tree-shake/workflow.js and args: `runId`, `request` (the same words), `kind`, `target` (each `{path, lines}`), `root`, `fix: true`, `check` (for built work), `maxAgents`, `maxLines`, `trainRunId: RUN`, and `models` (Sonnet or Haiku only; small work may use haiku for finder and refuter). Save the result JSON to `review.json`.
4. **Record and route.** `python3 -I tools/bat_train.py after-review --run RUN --result review.json --root DIR --files FILES...` records the review and the fingerprint of what it saw (blocked if `--root` or `--files` is missing), then prints `NEXT:`:
   - `copilot`: go to 5.
   - `replan`: re-plan once from the `stuck` list, then repeat 3 and 4 with the same RUN. A second REPLAN is refused by the run log and goes to Jackson.
   - `jackson`: stop and bring Jackson the result and the trace (step 7).
5. **Copilot review (read-only).**
   - `python3 -I tools/copilot_check.py prepare --target FILE ... --request-file request.txt --criteria-file criteria.txt --skill jx-logic-red-teaming-ideas --size small|normal|hard` sends nothing. It prints the list and a run code.
   - Every send needs Jackson's yes, written as "yes" plus the run code, one whole message (example: `yes 1a2b3c4d`). Show him the exact list and code and wait for it. His answers: "Yes plus the run code", "Examples only" (test files need none: "no, test files are fine."), "Notes need yes" (the request and criteria files always need it).
   - `python3 -I tools/copilot_check.py run --manifest <run_id> --train-run RUN > copilot.json`
   - `python3 -I tools/bat_train.py after-copilot --run RUN --result copilot.json` checks the run id, a passed review and that the result carries this RUN. `approval` goes to 6; `jackson` stops and brings him Copilot's findings (mine: a Copilot FAIL goes to Jackson until he decides whether it uses up a round; he gave "[No preference]").
6. **Jackson's approval.** Show him the work, the review verdict and Copilot's verdict. Then wait for a new message from him, sent after the Copilot pass. Approve is refused unless the review passed, then the Copilot check passed, the fingerprint equals the one from station 4, and the words are exactly one whole message he sent after the Copilot pass. Use the same DIR and FILES:
   `python3 -I tools/train_ledger.py approve --run RUN --words "<his exact words>" --fingerprint $(python3 -I tools/bat_train.py fingerprint --root DIR FILES...)`
   If any file changed after the review, go back to 3.
7. **Trace.** `python3 -I tools/train_ledger.py trace --run RUN` and include it in the report.

## Watcher

The six tree-shake helpers carry the watcher hooks (tools/train_watcher.py) in their own agent files: it blocks a loop (3 identical calls), waste (over 60 calls), a file path outside the allowed folders, and a helper that stops with 0 calls, counts failures, and logs each decision with its next step. The allowed folders default to the session folder plus the scratch folder; for another folder, set TRAIN_ALLOWED_ROOTS for that run. After each helper returns, read its watcher rows in the run log.

## Done-test

`python3 -I tools/test_bat_train.py` walks the path with stand-in results: review, Copilot, approval, trace; re-plan once; second re-plan to Jackson; not-clean and Copilot FAIL to Jackson.
