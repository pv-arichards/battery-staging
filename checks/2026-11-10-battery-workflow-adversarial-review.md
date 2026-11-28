# Battery code-review workflow: adversarial review (2026-11-10)

**What this review changed.** No Battery code, test, setting or plan was edited. The seven files named in the first-repair receipt still have the same content hashes, and their change times (21:20) are before this review began. No git write. Nothing was sent to Copilot. Files added: this receipt, the audit result beside it, and the folder checks/2026-11-10-battery-review-probes/. One side effect: the tree-shake audit of this report ran Battery's watcher, which added its usual rows to checks/train-ledger.jsonl and files to checks/train-watch/. ˢʳᶜ

Labels: ˢʳᶜ = opened or run this session. ⁱⁿᶠ = reasoning, with why it could not be sourced and a fix. "ˢʳᶜ (summary)" = a web page read through a tool that summarises; the quote was not compared with the raw page.

Words used: **fingerprint** = a code worked out from a file's contents, so any change to the file changes the code. **Hook** = a command the agent program runs by itself at a set moment, such as when the agent tries to stop. **Harvest** = Battery's tool that collects Jackson's own messages from chat logs. **Helper** = a second AI agent started to do one job. **Cap** = a fixed upper limit.

Short names: B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness. PLAN = the section "Current direction after Jackson’s correction" of /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/plans/minimal-loop-plan.md. REC = that session's memory/jackson-answers-record.md.

## Verdicts

- **Investigation plan: not sound as written; sound in direction.** It asks the right first question (who runs the tests, and can the result be trusted). Three faults: it lists as "to identify" things the code already answers; its section never mentions the 5-piece order or the proof run Jackson approved earlier, so a reader cannot tell they are being set aside; and it gives the investigation no cost or time stop and no list of the decisions it needs from him. PLAN does say it is a proposal and that he reviews the phases before any building. ˢʳᶜ
- **Implementation: not ready.** Of the nine things he asked to be evaluated, eight have a failure shown below by code or by a run, and one (recovery) is shown missing by reading only. Nothing has yet been shown, on this machine, to keep a test result out of reach of the agent being checked. ˢʳᶜ

## 1. Most serious failures, with evidence

1. **The agent being checked can rewrite what checks it.** The review code, saved results, run log and the record of Jackson's messages are ordinary files with no secret or signature. B/tools/train_watcher.py says of its own lock: "This lock cannot stop a Bash call, because running code can write anywhere". That lock is wired only into the six helper files in B/.claude/agents; the main agent has none. ˢʳᶜ While this holds, fixes to failures 2 to 4 can be undone by the same agent they guard against. ⁱⁿᶠ (reasoned from the code; not tried, because trying means tampering with Battery). Fix: test it in a scratch copy.

2. **Tests are run by an AI helper, and its word is taken as the result.** B/.claude/skills/jx-audit-tree-shake/workflow.js builds a text request (`runPrompt`: "Run this one exact command once and return whether it ran, its exit code…") and sends it to the helper `jx-runner`. The only check on the reply is its shape (`didRun`: `o.ran !== false && typeof o.exitCode === 'number'`). No program code runs the command itself. ˢʳᶜ So a reply of "exit code 0" for a command that never ran would pass. ⁱⁿᶠ (read from the code, not run). This review did not look for a real case of that.

3. **An old pass still approves changed code.** Re-run by the main agent today with the receipt's program unchanged: `original_check= 0 current_check= 1`, `after_review= (0, 'NEXT: copilot')`, `approve= (0, 'approved 2026-11-10-7812ea0a')`, `approval_rows= 1`. ˢʳᶜ Cause: the fingerprint is taken in `after_review`, after the review ends, not when the test ran; and it covers only the one target file (`fingerprint` in bat_train.py loops over `--files`; `record_review` demands exactly one). Tests, settings and other files the test relies on are not covered. ˢʳᶜ

4. **"No" counts as approval.** `his_message_gap` in B/tools/train_ledger.py only checks that the words the agent passes equal one whole message from Jackson sent after the Copilot pass (`t.strip() == words.strip()`). The meaning is never read. Run by the main agent in a throwaway fixture: `WORDS= 'no, do not approve this'` → `approve= (0, 'approved 2026-11-10-7b17d788')`; `WORDS= 'is this ready to approve?'` → `approve= (0, 'approved 2026-11-10-989179fa')`. ˢʳᶜ The message is not tied to the run: any message of his, in any chat, later than the Copilot pass, qualifies. The agent picks the words. The source of messages can be swapped with one setting (`harvest_messages`: `os.environ.get("TRAIN_HARVEST") or HARVEST`); the probe used that swap, as Battery's own tests do. ˢʳᶜ What does hold: wrong words, an old message, a changed file and a second approval were each refused. ˢʳᶜ A made-up chat-log line in a scratch folder was accepted by the real harvest tool as his message (helper run; not re-run by the main agent). Whether an agent can write into the real chat-log folder was not tested. ⁱⁿᶠ Fix: test it in the investigation.

5. **Nothing starts the review when an agent says code is finished.** The stop-time hooks in /Users/andre.richardson/.claude/settings.json run a notifier, check_commands_run.py and judge_one_reason.py. None calls the review. ˢʳᶜ

6. **The path does not work from Codex.** B/.codex holds only helper files, with no hooks. The Codex copy of the workflow instructions (B/.agents/skills/bat-code-review-workflow/SKILL.md) points at "B/.Codex/skills/jx-audit-tree-shake/workflow.js", which does not exist. The harvest tool reads only Claude Code and Cowork chat logs (`DEFAULT_ROOTS`), so an approval typed in a Codex chat would not be found. ˢʳᶜ PLAN's later sections record Codex doing the first repair ("Codex is working in the existing Battery workspace"). ˢʳᶜ

7. **The review step has not completed a fix on real work.** B/docs/specs/2026-11-05-bat-code-review-workflow/state.md, open item 11: "two runs on train_watcher.py (40 and 100 helpers, about 4 million tokens) made 0 fix steps". ˢʳᶜ PLAN piece 2 depends on this step working. Seen again today: the report-only audit of this 100-line report used 37 helpers and 1,199,419 tokens and ended BLOCKED with the error "no root proposal for: R1-3, R1-5, R1-9, R1-22, R1-30". ˢʳᶜ

8. **Outside review is not tied to the reviewed work, and its availability is unproven.** B/tools/copilot_check.py copies the target files and lists their fingerprints, but nothing compares that list with the review's fingerprint. Giving Copilot the saved test output is a written instruction, not enforced. ˢʳᶜ (by reading; no live run). The Copilot program is installed (`copilot --version`: 1.0.105). Whether it is signed in and can review today was not tested. ˢʳᶜ What holds: no approval without a Copilot OK row; sending needs "yes <run code>"; Copilot is denied the tools that run commands or write files. ˢʳᶜ

9. **Several agents at once: the log is safe, the work is not.** The run log is locked on every read and write. Nothing stops two runs editing the same file. `cmd_work_complete` runs no test on the files together; it only checks each file still matches its own approval. ˢʳᶜ (by reading; not stress-tested).

10. **No recovery.** No code resumes a run that died. `resume` only records Jackson's answer. A second approval is refused and the same Copilot request is not paid twice. ˢʳᶜ (by reading). A hard kill mid-run was not tested. ⁱⁿᶠ Fix: a kill-and-restart probe.

11. **Limits stop helper calls, not cost or time.** In code: a helper-call cap (`used >= A.maxAgents`; the caller picks the number and there is no top limit), 3 fix rounds (`MAX_FIX_ROUNDS = 3`), one re-plan, two Copilot fails then Jackson. Not in code: any token count (783,079 is in no .py or .js file), any clock ("the run script has no clock"), and restarts or reply retries inside one call. ˢʳᶜ

12. **The check against what Jackson asked is the agent's own retelling.** Reviewers get one `request` text typed by the main agent; nothing checks it is his words or complete. The done-list (`criteria.txt`) goes only to Copilot, which cannot run anything. ˢʳᶜ

## 2. Missing requirements and hidden assumptions

**Choices in PLAN made by an agent, with no approval found** (searched: REC, his-words-session.txt, intent.md, interview-log.md, state.md, spec.md, the workflow SKILL.md, the handoffs): ˢʳᶜ the 7-piece order; the final combined-files check; comparing "keep Battery with a protected runner" against "an established workflow runner"; "the program must control required steps"; the "complete input set"; "change-and-restore must fail"; "approval applies only to displayed unchanged work"; a list of supported agent programs; automatic start; the recovery design.

His recorded answers in this area: "Number one. Finish the 5 pieces." (REC, 2026-11-09) and, later, "Start the first repair (Recommended). Prove the fault, make the small change, and independently check it before moving on." (REC, 2026-11-10). Neither approves the 7-piece plan. ˢʳᶜ

**Approved things PLAN's section does not mention:** ˢʳᶜ
- the 5 pieces (locked settings file, size refusal, watcher change, Gate 1, done-list);
- the proof run in state.md (3 practice sets, every planted mistake found, no false alarm);
- work other than code: he also picked plans and specs, research, and skills/hooks/agents;
- from intent.md: "research and skills only, never training data"; "neither the agent nor Copilot is the client"; "no draft-limit hits";
- tracing a run "back to the session, to the agent, to the project"; helper model and effort; the done-list approved before work starts; the 40-line size limit; "Once, then me".
- Watcher: he picked "Block and redirect live", then "Block live (today wins)". PLAN says the watcher "observes progress and stops" and leaves its authority to a later document. Unclear rather than dropped.

**Assumptions PLAN leans on:**
- That a protected place can exist on the same machine and account the agent works in. Not shown. OpenAI's hooks page calls hooks "a useful guardrail, not a complete enforcement boundary". ˢʳᶜ (summary)
- That the review step works (failure 7).
- That sources other than Anthropic may steer the design. His words: "If it doesn't come directly from Anthropic, you don't do it." (REC, 2026-11-03). PLAN's references are Microsoft, GitHub, SLSA and LangGraph. All nine cited pages say what PLAN claims. ˢʳᶜ (summary) PLAN does not address the clash.
- "Battery first, then Squire, then Gallant" and "he asked that existing harnesses be studied": no exact words found. The source is the Codex chat logs; the permission check refused that read and it was not worked around. ⁱⁿᶠ Fix: he allows the read or pastes the messages.

**Open, and PLAN says so:** what 783,079 covers. He picked "Tokens below 783,079" from a list. The number came from an agent's count for one earlier plan review: "Helper tokens: 783,079 across 8 helper runs" (/Users/andre.richardson/.claude/plans/prompt-optimizer-optimize-make-my-zazzy-russell.md). No words from him on its scope. ˢʳᶜ

## 3. Concrete corrections to the plan

Each needs a check that fails when it is missing; the check is named in brackets.

1. Replace "identify the controller, test runner, author, reviewer and approval source" with the facts in section 1. First question: can anything on this machine hold a result the working agent cannot change? [the reproduction in checks/2026-11-10-battery-review-probes/stale-pass-repro.py must end in a refusal]
2. Move the approval fault (failure 4) into the first piece; PLAN has it third. [approval-words-probe.py must end in a refusal for both messages. Whether today's tests cover this was not checked.]
3. Name each approved item PLAN keeps, changes or drops, and put each change to him as a question. [a reviewer finds every item of section 2 in the plan]
4. For each design point, name the Anthropic source, or put the other source to him for approval. [same]
5. End the next piece with a list of decisions for him, one multiple-choice question each. [same]
6. Give the investigation a cost and time stop. [the number is written in the plan and in the run's settings]
7. Add to PLAN's acceptance list: "the test result came from a process the program started, not from a model's reply". [a made-up reply of exit code 0 must be refused]
8. Do not begin piece 2 until the review step has completed one real fix inside its helper cap. [the saved result of that run]

## 4. Repair or reuse: what the evidence supports

- Microsoft Agent Framework and LangGraph give ordered steps, pauses and saved progress. They leave failed-test handling, exact-version approval and shared-file safety to the application. ˢʳᶜ (summary) Moving to them would not remove failures 1 to 4. ⁱⁿᶠ (follows from the line before; not tried).
- GitHub gives four of the missing parts, but only for work that is committed and in a pull request: "Required checks must pass on the latest commit SHA" (found on the raw page); "Dismiss stale pull request approvals when new commits are pushed"; Copilot review on request or automatic; a required human review. ˢʳᶜ Limits: Copilot's review does not "count toward required approvals" by default (found on the raw page); nothing covers uncommitted files; whether these rules work on a private repository on a free personal plan was not confirmed. This route clashes with his stop: "no git right now. im not committing any of this slop until its cleaned up and actually functional" (REC). ˢʳᶜ
- Claude Code hooks, an Anthropic source, can run a real command when the agent tries to stop; exit code 2 "Prevents Claude from stopping" (found on the raw page). ˢʳᶜ That could answer failure 2 (a process, not a model, runs the test) and failure 5. ⁱⁿᶠ Not tried, and only the first third of that page was read. Fix: read the rest and try it in the probe below. It does not answer failure 1.
- Reading of the evidence: ⁱⁿᶠ it settles neither "repair" nor "replace". The parts shown to hold (the Copilot wrapper's refusals, the locked run log, refusal of changed files after review) are Battery's. The two parts shown not to hold (who runs the test, what counts as approval) are things an existing mechanism already does. No arrangement has been tried on this machine. Fix: the next action.

## 5. Next justified action, and decisions that are Jackson's

**Next action (waits on decision 1):** one bounded probe in a scratch folder, changing nothing in Battery. Run the existing reproduction two ways: (a) with a stop-time hook command that runs the test itself, (b) with today's helper-run test. Record for each whether the working agent's own tools can change the result or the approval. Stop and bring him the result.

**Decisions:**
1. Which order stands: "Finish the 5 pieces" (his answer of 2026-11-09), or PLAN's 7 pieces (written 2026-11-10 after the failed repair, never put to him)?
2. Which agent programs must the review work from? Today only Claude Code has the full path (failure 6).
3. May Microsoft, GitHub, SLSA and LangGraph stay as design references, given "If it doesn't come directly from Anthropic, you don't do it"?
4. Is a route that needs committing to git open at all, given "no git right now"?
5. What must an approval say, and how is it tied to one run? Today any exact message of his counts (failure 4).
6. What does 783,079 cover?
7. May the Codex chat logs be read, to source "Battery first…" and "study existing harnesses"?
8. Should this corrected report get a second tree-shake round? The first cost 1,199,419 helper tokens. ˢʳᶜ
9. Is a second opinion from a different AI model wanted (the doubt-driven-development skill says to offer it)? Not run.
10. The refining skill could not run (below). Retry later, or drop it?

## Skills and tools: used, failed, skipped

- **Used:** Addy's doubt-driven-development and code-review-and-quality; Matt's code-review (its three views and finding rules); jx-logic-red-teaming-ideas (six viewpoints, assumption challenge, pre-mortem and synthesis on the reasoning service); jx-audit-tree-shake on this report.
- **Tree-shake result:** BLOCKED, 1 round, 37 of 40 helpers, 18 distinct findings, none high after challenge. Saved at checks/2026-11-10-battery-review-report-audit-result.json. Its valid findings are corrected in this version: a missing decisions list; "meets his stop" where the evidence shows a clash; "only recorded yes" when two exist; probe outputs not shown; "every step" overclaim; plain words; unverified web quotes marked. One quote ("use the permission system rather than a hook…") was not found on the raw page and was removed. This corrected version has not been re-audited.
- **Failed:** reasoning-services:refining-iteratively. Three tries, including a one-sentence test, each returned "The refinement step ran but could not be saved". Cause found: the service cannot save a session; the first try was also refused for length (limit 10,000 characters). Not done.
- **Skipped, with reason:** Matt's code-review process as written (it reviews a git change and sends it to an outside program; there was no git change and nothing was to be sent out). The Codex chat logs (read refused). The last two-thirds of the Claude Code hooks page.
- **Rejected red-team claims:** that Copilot has write access (the wrapper denies it), and that agents were shown to fake results (not shown; the finding is that faking could not be detected).
- **Cost of this review:** four Sonnet helpers at high effort, 914,249 tokens; the tree shake, 1,199,419 tokens. ˢʳᶜ (task notices)
