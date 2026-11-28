Verdict: DRIFT RISK. 9 findings (3 could pull an agent toward other work, 6 are gaps or stale statements). Piece 1's plan review is reachable and unambiguous from the prompt plus the handover; every file and command the prompt names exists and works. None of the 9 stops an agent from reaching piece 1, but F4 could lead to a write nobody approved.

Cost line: Sonnet helper, effort high. Read-only except this receipt and the output of harvest_his_words.py (B/memory/his-words-all.md and its .report.json), which the prompt itself tells the agent to rebuild. Stopped before the review. Nothing run that writes to the ledger, settings or git; no workflow, train_ledger, bat_train or Copilot command run.

Short names: J = /Users/andre.richardson/Documents/jackson-richards; SF = J/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow; B = J/pv-arichards/battery-harness; D = SF/subagents/04-train-review-plan.

## 1. The one sentence the prompt asks for

I am on piece 1 of 5, "install-locked-settings-file", the first line of SF/tasks/task-order.md (line 5), and the work is redoing the review of its plan (SF/plans/locked-settings-plan.md) through the review train, from station 4; pieces 2 to 5 (task-order.md lines 6 to 9) wait. ˢʳᶜ (task-order.md lines 5-9; HANDOVER-2026-11-10-0003.md lines 36-37 and 51)

## 2. Files and commands: do they exist and work

Read in full, in the prompt's order: HANDOVER-2026-11-10-0003.md (51 lines); the last 60 lines of jackson-answers-record.md (file is 415 lines, so lines 356-415); state.md (54 lines); task-order.md (9 lines); locked-settings-plan.md (97 lines); B/AGENTS.md (131 lines, including the rule "Plans pass review in three rounds at most", which holds the sentence "Each review round is a run of the review train ... never review a plan or any work with reviewers launched by hand"). Also read: reference/inputs.md, request.txt, criteria.txt, workflow-args.json, COMPACT-PROMPTS.md (first lines), bat-code-review-workflow SKILL.md stations 4 to 6, the earlier cold test (checks/2026-11-10-postcompact-prompt-cold-test.md).

Exist and work:
- All six reading targets exist. Handover pointers J/checks r3 notes (AB, CD, E) exist. workflow.js, bat_train.py, copilot_check.py, harvest_his_words.py, the four named skills' SKILL.md files (jx-audit-tree-shake, bat-code-review-workflow, jx-query, bat-anti-sycophancy) all exist.
- harvest_his_words.py ran: exit 0, "2294 messages; read 4 of 2958 logs", 0 damaged log lines, 0 skipped. (Handover says 2286; growth since is expected.)
- git: branch chore/setup-supermatt-10x, last commit 199f636, 73 status entries. All three match the handover (line 46).
- pgrep: no review helper or workflow process. Processes are claude-observer.py (pid 2003), the Cognee server and hooks, multiprocessing workers, exit-watchers, and short-lived hook shells of this helper. Matches the handover's "none is this work". See F9 for one stale process.
- Train run 2026-11-10-232886ff: one row in J/checks/train-ledger.jsonl, a header only, project = D, time 2026-11-10T05:00:37+00:00. Matches handover line 29.
- D/locked-settings-plan.md is byte-identical to SF/plans/locked-settings-plan.md (diff), 97 lines.
- B/memory/HANDOVER-2026-11-10-0003.md is identical to the SF copy (diff). B/memory now has the newest HANDOVER as the correct one.
- The earlier test's findings F1 (pgrep "only observer"), F2 (station 3 vs 4), F4 (reviewer-check item) no longer apply: the handover now says station 4 and item 3 is "bring Jackson the result".

## 2b. The review-arguments file (D/workflow-args.json)

- Valid JSON (parsed with python3 -I). Top-level keys: runId, kind, target, root, fix, maxAgents, maxLines, trainRunId, request, rules, models, _save_result_to.
- Against B/.claude/skills/jx-audit-tree-shake/reference/inputs.md and workflow.js lines 152-169 (the validator): runId (non-empty string) present; request present; kind "writing" is allowed; target is a list of exactly one {path, lines}, absolute, file exists, lines 97 equals `wc -l` of the file; root is an existing absolute folder (D); fix true (check not required, kind is "writing"); maxAgents 40 (whole number, the inputs.md value for a run you start yourself); maxLines 4000; trainRunId matches the ledger header; models has only the six allowed keys with sonnet/haiku and effort values medium/low (allowed).
- "_save_result_to" is not a field of workflow.js (grep: no match), and the prompt and handover both say to drop it. Correct to drop. No unknown-key check exists in workflow.js (grep found none), so even keeping it would not break, but the instruction is right.
- args.request starts with the whole of request.txt (983 characters) and then adds the six done-criteria (1901 characters total); all six lines of criteria.txt appear in it (checked by script). SKILL.md station 4 says request is "the same words" as request.txt; this differs (F5).
- review.json does not exist yet, as expected.

## 3. Findings: where the files disagree or could send an agent elsewhere

F1. Stale pointer. HANDOVER-2026-11-10-0003.md line 4 names "SF/handoff/handoff.md (18:03, router)" as an older handoff. That file does not exist; the router handoff is now SF/handoff/SUPERSEDED-2026-11-09-1803-router-handoff.md (ls). Harmless because the prompt names the right file, but a fresh agent that follows line 4 hits a missing file. Fix: change line 4 in both copies (SF/handoff and B/memory) to the SUPERSEDED name.

F2. Conflicting first instruction. J/CLAUDE.md line 3 says "Read HANDOFF.md in full before doing any work" and its "Always" list sends "check" and "wait" requests to the deep-learn skill. J/HANDOFF.md is the September learning-workspace handoff. The prompt and handover line 40 say it is not this work, so a careful agent is fine, but J/CLAUDE.md loads automatically at wake-up and says the opposite first. Fix: a line in the prompt "J/CLAUDE.md line 3 does not apply to this session", or scope that CLAUDE.md line to learning work (Jackson's call, it is his file).

F3. Router handover is still the plain-named older file in B/memory. B/memory/HANDOVER-2026-11-09-1803.md is not marked superseded, unlike HANDOVER-2026-11-04-1721.SUPERSEDED.md and HANDOVER-2026-11-06-0128.SUPERSEDED.md. Newest-by-name is now 11-10-0003, so "the newest HANDOVER file" (jx-query path rule, REC) resolves correctly. Risk is only an agent that opens the 1803 file by name and follows its router next action. Fix: rename or mark it SUPERSEDED (the file move needs no git yes if git is not used for it; ask first).

F4. Where do the fixes land? The args set `fix: true` on D/locked-settings-plan.md, so the fixer edits the copy in D. Neither the prompt nor the handover says whether the fixed copy goes back to SF/plans/locked-settings-plan.md (the plan Jackson sees named in task-order.md and the plan header line 3 says "plans/"), who does it, or whether it needs his yes. The prompt only gates "copied back" generally ("Nothing installed, committed, copied back or sent to Copilot without his yes"). An agent could copy it back unprompted, or leave the two plans different. Fix: add to the prompt "after the review, show Jackson the difference between D's copy and SF/plans; copy back only on his yes".

F5. Request words differ between the two places. args.request is longer than request.txt (adds the six done-criteria). Station 4 of SKILL.md says "request (the same words)" as request.txt. Copilot at station 6 reads request.txt and criteria.txt, the tree-shake reads args. Not wrong (the criteria are the same lines), but a strict reading of "same words" fails. Fix: Jackson or the author confirms the longer args.request is intended, or move the criteria out of args.request.

F6. How review.json is saved is not stated. SKILL.md station 4 says "Save the result JSON to review.json", the args file carries a `_save_result_to` key that the script ignores, and the prompt says "result saved to review.json in that folder". Nothing says the agent must write the Workflow tool's returned JSON by hand, and that it must also copy the printed "Transcript dir" (wf_...) folder name for station 5 (SKILL.md line 19). Also I could not check that the Workflow tool exists in the waking session (it is not in my helper's tool list) ⁱⁿᶠ (reason: the helper session has no Workflow tool; the workflow-authoring skill is listed, which suggests the main session has it). Fix: add "the Workflow tool prints the result; write that JSON to D/review.json; note the Transcript dir wf_ folder".

F7. state.md still carries action text for other pieces. state.md lines 22-35 (open items table, headed "round 3, 2026-11-08 22:20") give next actions for item 1 ("review train on a scratch copy, copy-back after his yes", line 25), item 2 ("plan the fix in small pieces", line 26), item 10 ("plan it", line 34) and item 11 ("goes to Jackson", line 35); lines 51-54 are the item 1 review runs. These are pieces 3, 4, 5 and the X3 watcher. The same file says the next action is the piece 1 plan review (lines 5, 43, 46, 49), so it points the right way, but an agent that reads the table top-down could start item 1's review. Fix: add one line above the table "pieces wait in the order in task-order.md; only piece 1 is current".

F8. Plan header calls itself the last draft. locked-settings-plan.md line 1 says "draft 3 of 3, the last", while the train's fix mode edits the file and handover line 37 says this run is round 1 of the train's own 3 rounds. B/AGENTS.md rule "Plans pass review in three rounds at most" says the train replaces the draft count. So "the last" in the plan header reads as contradicting a fix-mode edit. Fix: change the header to "draft 3; review-train round 1 of 3 next".

F9. A stale process. pid 28166 (parent 67563, running 6 hours 11 minutes) is a shell from earlier work in another session; its children are a hung `ugrep` and `diff`, and its command text names ~/.claude/plans/battery-skill-suite.md and the Squire AGENTS.md. It is not this work and not a review helper (the handover's claim holds), but it matches none of the handover's list ("claude-observer.py, Cognee and hooks, watchers"). Fix: the prompt says "stale shells older than the session are not this work; do not kill them".

## 4. What I would still need to ask before starting the review

1. F4: after the review, does the fixed copy go back to SF/plans/locked-settings-plan.md, and is that gated by his yes?
2. F6: confirm the agent writes the Workflow tool's returned JSON to D/review.json itself, and that the Workflow tool is present in the waking session.
3. F5: is the longer args.request (with done-criteria) intended?
4. F2: confirm J/CLAUDE.md line 3 (read HANDOFF.md) does not apply (the prompt already says HANDOFF.md is not this work).
No other question: the round count (round 1 of the train's three, handover line 37), the run id (reuse 2026-11-10-232886ff, handover line 37) and the stop (Copilot send needs his "yes" plus the code, prompt and handover line 37) are stated and consistent.

## Questions for you

1. Which of F1 to F9 do you want fixed in the prompt or the files before the compact? None was changed by me.
2. Answers to section 4, one at a time in the question box.
