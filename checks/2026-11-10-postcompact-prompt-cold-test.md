Verdict: DRIFT RISK. 9 findings (4 could send an agent to different work, 5 are ambiguities or stale statements). Piece 1 is reachable and every path and command works; the risks are in files around the prompt.

Cost line: Sonnet helper, effort high. Read-only except this receipt and the harvest output (his-words-all.md, which the prompt itself tells the agent to rebuild). Stopped before "redo the review". Nothing run that writes to the ledger, settings or git.

Short names: J = /Users/andre.richardson/Documents/jackson-richards; SF = J/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow; B = J/pv-arichards/battery-harness.

## 1. The one sentence

I am on piece 1 of 5, "install-locked-settings-file" (task-order.md line 5, first in his order), which is now rules in his user settings plus a change report; the work is redoing the review of its plan (SF/plans/locked-settings-plan.md, draft 3) through the review train, and pieces 2 to 5 (task-order.md lines 6 to 9) wait. (Sources: SF/tasks/task-order.md lines 5-9; HANDOVER-2026-11-10-0003.md line 49.)

## 2. Do the files and commands exist and work

Read in full, in the prompt's order: HANDOVER-2026-11-10-0003.md (49 lines); REC lines 356-415 (the last 60 of 415); locked-settings-plan.md (97 lines); B/AGENTS.md (131 lines, rule "Plans pass review in three rounds at most" at line 61, containing the train-review sentence, count 1); state.md (54 lines); task-order.md (9 lines). Also read: COMPACT-PROMPTS.md, tasks/install-locked-settings-file.md, session-manifest.json, ram.md, rom.md, request.txt, criteria.txt.

Exist (checked with test -e): SF/subagents/04-train-review-plan/ with request.txt, criteria.txt and locked-settings-plan.md (diff against SF/plans/locked-settings-plan.md: identical); B/tools/train_ledger.py (--help runs); B/.claude/skills/jx-audit-tree-shake/workflow.js; skills bat-code-review-workflow, jx-audit-tree-shake, jx-query, bat-anti-sycophancy (SKILL.md present, and all four are in the session's skill list); B/tools/harvest_his_words.py.
Run id 2026-11-10-232886ff: present in J/checks/train-ledger.jsonl, exactly one row, a header only (project = the 04 folder, time 2026-11-10T05:00:37+00:00); no review recorded on it, as the handoff says.

Commands run:
- harvest_his_words.py: exit 0, 2293 messages (handoff said 2286; grew by new messages), 0 damaged log lines, 0 skipped.
- git status --short: 73 entries (matches handoff). Branch chore/setup-supermatt-10x, last commit 199f636 (matches).
- pgrep -fl python: does NOT match the prompt's "only claude-observer.py at 00:03" (finding F1).

Failed: none outright. One mismatch: F1.

## 3. Findings: files disagree or could send an agent elsewhere

F1. The prompt's pgrep expectation is false now. It says "only claude-observer.py at 00:03". pgrep shows about 25 python entries: claude-observer.py (pid 2003), the cognee server and its console capture, cognee exit-watcher/idle-watcher/store-to-session hooks for this session, multiprocessing workers. None is a review helper, but an agent following "only" literally would raise a false alarm or stop. Fix: change the line to "no python process that is a helper or the review workflow (observer, cognee and hook processes are normal)".

F2. Start station. HANDOVER-2026-11-10-0003.md line 37 says "from station 3" (the contract); line 49 and the prompt say "from station 4"; B/AGENTS.md rule "Plans pass review in three rounds at most" says "from its contract station on". The contract exists (request.txt, criteria.txt), so station 4 is right, but one file says 3. Fix: edit handoff line 37 to "station 4 (contract already written)".

F3. Stopping point. The handoff (line 37) goes on after review to station 5, then "station 6 Copilot prepare and his yes plus the run code". The prompt stops at "station 5 after-review, then bring Jackson the result". bat-code-review-workflow SKILL.md line 10 says "Every step is required", and after-review prints NEXT: copilot (station 5 bullet). state.md line 49 says the next checkpoint is "The review train's result on the piece 1 plan, brought to Jackson". An agent could stop at 5 or run Copilot prepare (which sends nothing, but asks him for "yes <code>"). Fix: prompt says "after station 5, follow the NEXT line it prints; if it says copilot, run station 6 prepare only (sends nothing) and bring Jackson the result with the run code and ask; if replan or jackson, bring him that".

F4. Extra work in the handoff. Next Steps item 3 (line 38): "Have a fresh reviewer check the AGENTS.md 'train review' edit". The prompt does not mention it. An agent reading the handoff first could start it before the piece 1 review. Fix: the prompt should say "item 3 of the handoff waits until after the piece 1 review result is with Jackson".

F5. Round count and a stale plan header. locked-settings-plan.md line 3 says rounds 1 and 2 failed and "If round 3 fails, work stops"; round 3's result (11 blocking, handoff line 10) is not recorded in the plan header. B/AGENTS.md says the train "replaces the draft count: at most 3 rounds" and "If the third round does not pass, stop and tell Jackson". Neither file says whether this train run is round 1 of a fresh three (the three hand-run rounds failed) or a fourth round. Fix: Jackson decides (his words: "you can redo the review postcompact"); the plan header should record round 3.

F6. Reuse run or open a new one. The prompt says "run 2026-11-10-232886ff or a new run"; the handoff line 29 says that run has a header and no review, and the stopped workflow is not in the ledger. SKILL.md station 2 only says how to open a run. Nothing says whether reusing a run whose workflow was stopped is allowed. Fix: Jackson picks, or the agent opens a new run through train_ledger.py new-run (a ledger write, so ask first as the prompt is written).

F7. The router work sits in files an agent may open as "the handoff". (a) SF/handoff/handoff.md is byte-identical to B/memory/HANDOVER-2026-11-09-1803.md (cmp), and its line 71 "One concrete next action" is "put open question 1 (train reads whole plan or not) to Jackson", with line 48 "All router work waits on his answers". REC line 380 says the jx-query paths point the handover at "newest battery-harness/memory/HANDOVER file", which is this router handoff (that is REC's wording; I found no HANDOVER or handover text in jx-query SKILL.md). (b) SF/session-manifest.json lists "docs/specs/2026-11-09-skill-router-restart/plan.md" under "plans", and its handoff.earlier points at handoff.md. (c) B/docs/specs/2026-11-09-skill-router-restart/plan.md exists as a live draft 3. The prompt's read list avoids these, and state.md line 37 and HANDOVER line 4 say router waits, so risk is only if an agent searches for "the newest handover". Fix: add one line at the top of B/memory/HANDOVER-2026-11-09-1803.md and handoff.md "SUPERSEDED by HANDOVER-2026-11-10-0003.md" (like HANDOVER-2026-11-06-0128.SUPERSEDED.md), and drop the router plan from the manifest's plans list or label it "waits".

F8. J/CLAUDE.md (project instructions, loaded in this session) line 3 says "Read HANDOFF.md in full before doing any work. It carries everything from the Cowork session." J/HANDOFF.md exists (16826 bytes, dated Sep 24) and is about the learning workspace for teaching him, not the review train. J/CLAUDE.md also says to use the deep-learn skill for "check" or "wait" requests. An agent that obeys the first line before the prompt's list reads unrelated material and may take its "check" meaning. Fix: the prompt says "ignore HANDOFF.md in J for this session; this work is the review train", or J/CLAUDE.md scopes that line to learning work.

F9. His-words file contains machine text. B/memory/his-words-all.md has "REPLY BEING JUDGED:" blocks (lines 18180 and 18218) holding a judge prompt about replies, not his words; the harvest report counts 29 messages "kept but starting with an unlisted '<'". An agent quoting from the tail as "his words" could misquote. Fix: the harvest tool should leave such blocks out, or the prompt says "quote his words only from REC".

Not a disagreement (checked): state.md "Status" and "Next action", task-order.md line 5, the install-locked-settings-file.md update, HANDOVER line 49 and the prompt all say the same next action: redo the review of the piece 1 plan through the review train. REC lines 414-415 agree. The skill router is named as waiting in HANDOVER line 7, state.md line 37 and rom.md, never as current work.

## 4. What I would need to ask before starting the review

1. Round count (F5): is the train run round 1 of a fresh three, or a further round?
2. Run id (F6): reuse 2026-11-10-232886ff or open a new one (new-run writes to the ledger)?
3. Stopping point (F3): after station 5, may I run station 6 prepare (no send), or does the result go to him first?
4. Workflow arguments the prompt does not give: workflow runId (SKILL.md station 4 lists `runId` separately from `trainRunId`), `target` lines for the 97-line file, `root` (the 04 folder), the effort value per helper, and where review.json is saved. Station 4 says what fields exist; the values are not in the prompt. Also whether the Workflow tool is available in the wake-up session (I could not check from this helper).
5. Whether handoff Next Steps item 3 (AGENTS.md edit check) runs before or after the review (F4).
6. Whether the Gate 0 / plan section 6 questions (handoff lines 31-33) are asked now or only after the review result (the prompt does not say).

## Questions for you

1. Which of F1 to F9 do you want fixed in the prompt and the files before you compact? (Each fix is a one-line edit; none made by me.)
2. Answers to the six questions in section 4, one at a time in the question box.
