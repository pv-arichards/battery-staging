# Round 1, Part D (Battery rules), reviewing plan.md

Reviewer: Part D. Files read in full: B/AGENTS.md (87 lines), plan.md (187 lines), review-checklist.md (71 lines), review-r1-contract.md. Read-only except this file.
Paths: B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness; OUT = B/docs/specs/2026-11-06-skill-router; F = /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts.

Counts: blocking 8, minor 8.

## BLOCKING

### D-B1. Plain words: many unexplained technical words, and the plan claims the opposite
- Where: plan.md:6 says "Technical words are explained where they first appear." That is false. Unexplained terms (line numbers from `grep -n`): hook (15, 19, 24, 43-47, 120), "gate" (20, 40, 50, 55, 64, 81, 92-100, 113, 116, 155, 162, 174), "before-tool check" / "after-tool check" / "prompt-time check" / "reply-end check" (19, 37-38, 41-42, 45, 50, 54, 62, 93, 96, 113, 165, 170; never defined), matcher and lookahead (48, 94, 139, 162), JSON (83, 95, 109-134), atomic write (113, 164), preload (40, 51, 64, 96, 100, 113; line 40 half-explains), compaction (52, 104, 166; line 52 uses it without saying what it is), token (52, 86, 99), timeout / crash (44, 93-94, 113, 165), "lock-out" (94, 118), "race" (164), "offline" (95, 100, 111, 114), environment variable (97), "settings file" (97), raw field names tool_name, tool_input, tool_response, agent_id, agent_type, prompt_id, SessionStart, UserPromptExpansion (37-42, 96, 113, 156), onFailure and CLAUDE_CODE_STOP_HOOK_BLOCK_CAP (36, 44-46, 50, 64, 93-94, 165, 168), "byte-identical", "cmp" (113), "typed-command event" (42, 92, 113, 170), "tell then refuse" and "skill map" (24, 62; never said in plain words).
- Evidence: B/AGENTS.md:29-31 "If a technical term cannot be avoided, say what it means in the same sentence." Only "spike" (77), "practice test" (6) and "agent hook" (50) are explained, checked by reading the file.
- Fix: rewrite in plain words, with a one-line meaning at first use for each term that must stay (or a short "words used" list at the top). Make the line 6 claim true or delete it.

### D-B2. Section 6 questions break the question rules and his "non tech lang only"
- Where: plan.md:131-157 (6a and 6b), esp. 135-146.
- Evidence:
  - B/AGENTS.md:39 "one question per message"; 6a puts 12 questions (M1-M12) plus a yes in one list.
  - B/AGENTS.md:87 "Write each as a real question, with short answer choices and a suggested default, so one word answers it." Plan.md:133 says "none has a default"; 6b items (150-157) are topic lines with facts, not questions with choices.
  - His words: "non tech lang only" (R:289, `sed -n 289p` of /Users/andre.richardson/.claude/plans/battery-skill-suite.md). M6 ("lookahead pattern for the matcher"), M7 ("Raised-limit value"), M8 ("Practice-folder script names"), M9, M10 ("50 parallel writers"), M12 ("Turn limit per run") are jargon he must decode.
- Fix: send as one question per message, plain words, with a suggested default; fold trivial picks of mine (M4, M7, M8, M10, M11, M12) into one "keep my numbers?" question or drop them; turn 6b into real held questions only when asked.

### D-B3. A stated fact is now false: "The prototype is not built yet"
- Where: plan.md:81.
- Evidence: F/prototype.md exists (mtime 2026-11-06 00:46:15; plan.md mtime 00:58:09) and ends with a full test result and 17 weaknesses; /private/tmp/claude-501/router-proto/ holds common.py and gate.py (`ls`). B/AGENTS.md:25-27 "No non-fact belongs in any file here."
- Fix: replace line 81 with what the prototype showed (F/prototype.md "Result" and "Weaknesses"), and add each weakness the plan does not yet carry (e.g. F/prototype.md weaknesses 4, 6, 15: a failed Skill call counted, name forms, once-recorded-lasts-all-session) to section 5 or 7, or state why not.

### D-B4. Red team and by-script citation/quote checks not run before review
- Where: plan.md:81 ("Red team of this draft. Not run in this draft."); plan.md:3 "Reviewed by: nobody yet".
- Evidence: B/AGENTS.md:67 "Before any review, run the citation and quote checks by script and red-team your own draft with a challenge skill (for example `jx-logic-red-teaming-ideas`)"; B/AGENTS.md:59 "Before each review ... check every line with every check that can be run by a script". No output of such a run is in F (`ls F`: env, battery, docs, earlier-work, probe-logging, prototype, probe-logs, claude-help.txt, draft-brief.md; no script output). I ran two quote checks myself (R:253 and R:264 quotes match, `grep -c -F` printed 1 each), so quotes can be checked by script.
- Fix: run a quote/citation script over plan.md, run the red-team skill, save both outputs in F, and fix what they find before round 1 counts.

### D-B5. Commands named in the plan were not run first; output not kept
- Where: plan.md:109 ("that output was not saved in F"), and the commands in tasks 0.1-0.10 (lines 109-128).
- Evidence: B/AGENTS.md:59 "Before the first draft, run every command the plan names ... and keep the output"; B/AGENTS.md:79 "Run every command exactly as you give it, in the order you give it, before you give it". `ls /private/tmp/claude-501/router-spike` fails (does not exist), and nothing in F holds a dry run of `ls -R`, `cmp`, `spike_check.py --item`. I ran the one grep: `grep -c '"type": "command"' F/probe-logs/probe-settings.json` prints 9, but this was not saved by the author.
- Fix: dry-run every named command in a scratch folder with stand-in files (an empty spike_check.py stub, a copied test file for `cmp`), save the output in F, and cite it. Where a command truly cannot run yet (it needs a later task's output), say so on that line.

### D-B6. "Only files under P" is false for Piece 0
- Where: plan.md:146 ("which creates only files under P"), plan.md:83 and :187 ("Nothing outside P is touched").
- Evidence: task 0.9 writes E = J/checks/2026-11-06-skill-router-spike (plan.md:21, :126); task 0.10 writes J/checks/2026-11-06-skill-router-spike-check.md (plan.md:128). Both are outside P. He is asked for a yes on a scope that is misdescribed. B/AGENTS.md:33-35 (never change his request without his knowledge) and :25-27.
- Fix: say "files under P, plus a results folder and a check receipt under J/checks (named)"; M3 already asks about E, so tie the yes to both.

### D-B7. Helpers started inside the tests have no model or effort named
- Where: plan.md:122 (spike-helper.md and spike-helper-bare.md: no model, no effort), plan.md:124 and :96 (U5: Workflow-started helpers), plan.md:99 (U8: "Sonnet agent hook", no effort), plan.md:86 (`--model sonnet` but no effort for the `claude -p` runs).
- Evidence: B/AGENTS.md:51 "Every helper agent you start names its model and its effort level. Use Sonnet or Haiku only." The task owners A to I do name "Sonnet, low/medium/high" (lines 109-128); the helpers the tests start do not. Without a `model:` line the helper file inherits the run's model, which is not stated for helpers.
- Fix: name model and effort in each helper file and hook (e.g. `model: sonnet`, effort), for U5 say which model and effort the Workflow's helpers use, and add an effort flag (or say why none) to the run form.

### D-B8. Fail closed: a task can pass with "NOT ESTABLISHED", and no stop-and-tell rule for failed tasks
- Where: plan.md:116 ("exit 0 (or print NOT ESTABLISHED with the reason)"); plan.md:118 ("NOT ESTABLISHED ... the offline part stands"); no stop rule anywhere in sections 5, 7 or 9.
- Evidence: B/AGENTS.md:75 "When anything cannot be found, run, read or checked ... stop and tell Jackson at the top of that same reply ... Never pass it, warn only, or carry on as if it worked." /Users/andre.richardson/Documents/jackson-richards/CLAUDE.md: "Fail closed. If something can't be established, it's a failure. Never pass it". A task whose acceptance accepts NOT ESTABLISHED lets a helper carry on. Plan.md:182 says spike_check.py fails closed on an unknown shape, but that is one case.
- Fix: write a rule once in section 5: any task that cannot run or check what it names stops, and the orchestrator tells Jackson at the top of the reply with cause and options; "NOT ESTABLISHED" is a stop for items that gate a later piece, not a pass.

## MINOR

### D-m1. S1: roadmap rows and checkpoints carry no owner
- plan.md:59-73 (Piece 0, Pieces 1-6c, Checkpoints A, 1-4) have a "Waits on" column but no owner; Checkpoint 0-a (line 114) says "(me)" but has no output path or check command; tasks 0.1-0.10 all name owners (checked). Fix: add an owner column (me / Sonnet helper / Jackson) to the roadmap, and an output and command to Checkpoint 0-a.

### D-m2. S2: an input exists only in a temp folder, and tasks use a script before it exists
- U9 offline reads "saved helper input gives probe-helper's list" (plan.md:100). The helper file probe-helper.md exists only in /private/tmp/claude-501/router-probe/proj/.claude/agents/ (`find / -name probe-helper.md`); `find F -name 'probe-helper*'` returns nothing. B/AGENTS.md:71 item 8 says nothing needed lives only in a temp folder. Fix: copy probe-helper.md to F and cite it.
- Tasks 0.6 and 0.7 depend only on 0.3 (plan.md:120, :122) but "Same method" (0.5) and the run_variants.sh script come from task 0.4 (plan.md:116, :118). If 0.6 or 0.7 starts alongside 0.4, the script does not exist yet. Fix: say what 0.6/0.7 use to run, or make them depend on 0.4.
- Task 0.3 acceptance needs four "deliberately broken copies" (plan.md:113) but they are not in its file list ("the 5 scripts") or named paths. Fix: list their paths and count.

### D-m3. High-risk order: a gate lock-out is found after other tasks may already use the gate
- Task 0.5 waits for 0.4 "so a lock-out is known first" (plan.md:118), but 0.7 (U9 live, uses the gate) depends only on 0.3 (plan.md:122) and "may run side by side" (plan.md:120). Fix: make 0.7 wait on 0.4 too, or say why a lock-out does not matter for U7/U9.

### D-m4. Tests do not all name the decision they trace to
- B/AGENTS.md:47 requires each test to name its source. In the U table (plan.md:90-100) only U1 (Q10, Q7), U3 (Q5, Q6), U6 (Q5), U7 (Q8), U9 (Q8) name a Q; U2 (onFailure, Q5), U4 (no Q), U5 (no Q), U8 (Q9/Q10, "Both") do not. Several thresholds are mine and are labeled (M6, M7, M10, M12), which is correct. Fix: add the Q or "(mine)" to each U row.

### D-m5. Plan only to the next decision: Piece 0 is splittable, and later rows are over-specified
- B/AGENTS.md:59 "A plan holding pieces that can be built and checked apart is split, and only the next piece is planned." Piece 0 holds U1-U4 (the risky core, plan.md:116-118) and U5-U9 (plan.md:119-124), which are checked apart (each has its own folder, plan.md:120). Piece 2's row (plan.md:64) lists design details (record, credit, reset, re-call, onFailure) that depend on spike results, not a one-line wait. M1 and M2 (skill map path, router script names, plan.md:134-135) belong to Piece 1, not Piece 0, yet are asked "before Piece 0 starts" (plan.md:132) and again as 6b-5 (plan.md:153). Fix: plan only 0.1-0.5 in full now (the lock-out and refusal questions) and one-line the rest, or state why Piece 0 must stay whole; move M1/M2 to Checkpoint A and drop the duplicate.

### D-m6. Waste: repeated text
- Fact 15 (plan.md:50) is repeated in 6b-6 (plan.md:154) and the pre-mortem (plan.md:175); the app-only list appears in plan.md:104, :126, :71 and :169; M1 and 6b-5 ask the same thing. Fix: keep each once and point to it. (B/AGENTS.md:83.)

### D-m7. Citations point at rule headings, not the rule text
- plan.md:49 cites "B/AGENTS.md:49" (heading of "Helpers run on Sonnet or Haiku"; text is :51); plan.md:187 cites ":53" (heading of the git rule; text is :55); plan.md:6 and :81 cite ":57-59" (heading :57, text :59) and plan.md:85 ":71, item 8" (correct). Fix: cite :51, :55, :59.

### D-m8. Orchestrator does a small task and helpers are not told the git/settings rule
- Task 0.9 (copy files, write results.md; plan.md:126) is owned by "me". B/AGENTS.md:51 "Hand small tasks, research and lookups to a Sonnet or Haiku helper instead of doing them yourself." Plan.md:187 states the git/settings yes rule but not that every helper brief carries it, while B/AGENTS.md:55 says "Helpers follow the same rule." Fix: give 0.9 to a Sonnet/Haiku helper with me auditing, and add one line that each helper brief repeats "no git write, no settings change, nothing outside the named folders".

## Rules checked and found OK (so the author does not re-open them)
- Owners named with model and effort for tasks 0.1-0.10 (plan.md:109-128).
- No git write or settings write is part of Piece 0; Piece 6b and Piece 3 wait on his yes per command (plan.md:66, :72, :187).
- Tests-first for the spike scripts: 0.2 writes failing tests, 0.3 makes them pass, test file unchanged by `cmp` (plan.md:111-113), a different helper writes each (B not C).
- Independent check by a fresh helper with a receipt (plan.md:128).
- Fail-closed exception for "skill cannot be found" matches R:264 (`grep -c -F` of the quote prints 1).
- Quote at plan.md:6 matches R:253 (`grep -c -F` prints 1).
- Roadmap lists all later steps as one-liners that name what they wait on (plan.md:59-73).
- Draft count: this is draft 1; review-checklist round log empty (review-checklist.md:70-71).
- Paths named exist except those marked created by a task: P (task 0.1), E (task 0.9). All other cited files in section 1 exist (checked by `[ -e ]`), including K's two plugin skill folders and H, G scripts.
