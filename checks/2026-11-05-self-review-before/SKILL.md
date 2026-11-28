---
name: bat-code-review-workflow
description: Runs finished work through Battery's review train in order (3 self-review rounds by the tree shake, then a read-only GitHub Copilot review, then Jackson's approval), all logged under one train run id so any run can be traced to its session, helpers and project. Use when code, a plan or spec, research, or a skill, hook or agent is finished and about to be claimed done or sent to Jackson. Not for work still being shaped.
---

# bat-code-review-workflow

Jackson, 2026-11-05: agents review their own work "in a sequence of steps", round 1 exhaustive, round 2 "crumbs", round 3 "close to impossible to get to"; "3 rounds, then re-plan once"; then the outside review ("Copilot replaces Glean"); "then it comes to me for approval".

Paths: B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness. Every command below is run from B. Every step is required; if one cannot be done, stop and tell Jackson at the top of your reply (AGENTS.md "Fail closed").

## Stations, in order

1. **Open the run.** `python3 -I tools/train_ledger.py new-run --project <the work's folder>` and keep the printed id as RUN.
2. **Write the contract.** Into a scratch folder, write `request.txt` (Jackson's request, word for word) and `criteria.txt` (his done-criteria for this work, one per line, each from his words or an approved spec). Copilot is read-only and cannot run commands, so each criterion must be checkable by reading the files; a command's result is proven by the review's `check` in station 3 (mine: from the 2026-11-05 run, where Copilot marked "tests print ok" NOT MET because it could not run them).
3. **Self-review (3 rounds).** Start the Workflow tool with `scriptPath` = B/.claude/skills/jx-audit-tree-shake/workflow.js and args: `runId`, `request` (the same words), `kind`, `target` (each `{path, lines}`), `root`, `fix: true`, `check` (for built work), `maxAgents`, `maxLines`, `trainRunId: RUN`, and `models` (Sonnet or Haiku only; small work may use haiku for finder and refuter). Save the returned result JSON to `review.json`.
4. **Record and route.** `python3 -I tools/bat_train.py after-review --run RUN --result review.json` prints `NEXT:`:
   - `copilot`: go to 5.
   - `replan`: re-plan once from the `stuck` list, then repeat 3 with the same RUN. A second REPLAN is refused by the run log and goes to Jackson.
   - `jackson`: stop and bring Jackson the result and the trace (step 7).
5. **Copilot review (read-only).**
   - `python3 -I tools/copilot_check.py prepare --target <file> ... --request-file request.txt --criteria-file criteria.txt --skill jx-logic-red-teaming-ideas --size small|normal|hard`
   - If the output says `needs_yes: true`, show Jackson the exact list it printed and wait for his fresh "yes" (his rule: "Your yes each time"; test files need none: "no, test files are fine.").
   - `python3 -I tools/copilot_check.py run --manifest <run_id> --train-run RUN > copilot.json`
   - `python3 -I tools/bat_train.py after-copilot --run RUN --result copilot.json`: `approval` goes to 6; `jackson` stops and brings him Copilot's findings (mine: a Copilot FAIL goes to Jackson until he decides whether it uses up a round; he gave "[No preference]").
6. **Jackson's approval.** Show him the work, the review verdict and Copilot's verdict. Only on his own words: `python3 -I tools/train_ledger.py approve --run RUN --words "<his exact words>" --fingerprint $(python3 -I tools/bat_train.py fingerprint <files>)`.
7. **Trace.** `python3 -I tools/train_ledger.py trace --run RUN` and include it in the report.

## Watcher

The six tree-shake helpers carry the watcher hooks (tools/train_watcher.py) in their own agent files: it blocks a loop (3 identical calls), waste (over 60 calls) and a helper that stops with 0 calls, counts failures, and logs each decision with its next step. After each helper returns, read its watcher rows in the run log.

## Done-test

`python3 -I tools/test_bat_train.py` walks the path with stand-in results: review, Copilot, approval, trace; re-plan once; second re-plan to Jackson; not-clean and Copilot FAIL to Jackson.
