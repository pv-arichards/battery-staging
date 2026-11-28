# Check of JOBS-PLAN-Tango.md (sha256 first 12 e962f3198206, confirmed by shasum this session)

Skill lines used:
- planning-and-task-breakdown Step 4 ("Description / Acceptance criteria / Verification / Dependencies / Files likely touched / Estimated scope"), Step 5 ("Verification checkpoints occur after every 2-3 tasks"), Verification list ("Every task has a verification step"; "Checkpoints exist between major phases").
- claims-verification Step 2/3 ("word for word", "Paste a verbatim excerpt of at least one full sentence", verdict, fix; "A source that couldn't be opened ... must say still unverified").

Fingerprint of P (b49dbefc9b94) confirmed.

## Findings

| # | Finding | Plan text | Source excerpt | Fix |
|---|---|---|---|---|
| 1 | Prompt 1 steps 2-6 and constraints are dropped when the Recorder is briefed (watered down) | L5: "I send the Recorder the approved list and file path, nothing else" | P prompt 1 Step 6: "Write nothing but the log file. Change no hook, setting, skill or rulebook. Do not analyse or tune yet"; Constraints: "a number that cannot be read is written \"not recorded\", never estimated." and "The Recorder's own rhythm stays as he set it" | L5 sends the approved list plus steps 2-6 and the Constraints verbatim. Acceptance: Recorder's reply restates them. |
| 2 | L6 tests only times; steps 3-5 (skills per turn with counts, research use, hook firings and per-hook counts) have no acceptance or check | L6: "I check the log has 'one complete row for each of the four jurors', each time traced to a named record" | P Steps 3-5: "the skills in its context ... with the count per skill"; "Research use: each research record started or re-checked"; "Hooks: each firing, with hook name, event ... and a count per hook per session." | Add L7: after the next ask, check skill, research and hook entries exist per step 3-5, each traced to a record line (or "not recorded"). Or ask Jackson whether his finish line (times only) is the whole bar; plan must say which. |
| 3 | No failure branch for L5/L6: Recorder may have stopped, no next ask may come | L5 "The Recorder confirms it has the list"; L6 "Depends on ... the next ask" | LIVE-STATE.md (Recorder text): "my watches stop about 22:17 unless he writes again."; P: "stop after 15 minutes without a message from him" | Add: if no Recorder reply within a stated time, tell foreman and ask who writes the log. Add what happens if no ask arrives. |
| 4 | Helper qualification is never verified from evidence (his own rule, and Golf's exact failure) | L1 verification: open 5 cited lines, rerun 2 counts. Nothing checks the helper actually called two skills. | M-D1-workflow.md: "you are not qualified for your job if you are not calling and using and referencing at least two skills."; "Do not trust a helper if you cannot trust its evidence." | Add to L1/L3/L2 verification: read each helper's session record and confirm two Skill calls exist, with the skill lines it relied on. Same for the performer in K2. |
| 5 | K2 omits parts of prompt 3 the plan says it carries out | K2 checks only "one finding ... quote ... proposed fix ... nothing changed" | P prompt 3 Step 1: "list the tools the session was given (not only the ones it called)"; Step 4: "Say how a verifier can confirm, from a Codex record alone, which skills an agent had in its context."; Constraints: "The checker is not Alpha and has not seen Alpha's reasoning." and "A claim that cannot be sourced is marked unchecked with the reason and a fix" | K2 add: tools-given list present; step 4 answer present; performer is not Alpha; unsourced claims marked unchecked. (Finish line itself is only the four points; say plan checks the extra points as additions, labelled "mine".) |
| 6 | "Nothing has been changed" is not testable as written | K2: "I confirm nothing changed by reading, not writing"; L1: "only that one file is written" | P prompt 3: "nothing has been changed"; prompt 1: "Write nothing but the log file" | Name the check: record a before/after listing and sha256 of ~/.codex and ~/.claude config and skills (read-only `find -newer` / shasum) and of W/work files; pass only if the diff is empty apart from the named file. |
| 7 | No check that Golf's launched agent is qualified, and K1 is passive wait only | K1: "Wait for the foreman's notice ... Do nothing to Golf or its agent" | Jackson: "golf will launch a qual agent to perform it"; AGENTS.md: "When qualification is unestablished, do not assign or accept the work as qualified" | Add to K2: inspect Golf's agent record for qualification evidence (two skills called) before accepting its finding; if missing, return to Golf. |
| 8 | Attribution mix-up: quote is in LIVE-STATE.md, not RECORDER-LOG.md | §2 L5 "the Recorder proposed `work/AGENT-ACTIVITY-LOG.md` 'written only by me' and is holding (RECORDER-LOG.md 22:08)" | LIVE-STATE.md line 204: "I propose a new file work/AGENT-ACTIVITY-LOG.md written only by me, with one row per session per 5 minutes"; RECORDER-LOG.md line 474 (22:08): "hold the activity log" | Cite LIVE-STATE.md row of 02:57:10Z for the quote and RECORDER-LOG.md 22:08 for the hold. |
| 9 | Task structure incomplete vs Step 4 | Tables have What/Acceptance/Verification/Depends only | Step 4 template: "Files likely touched", "Estimated scope", "Description" | Add a Files column (e.g. tango/USAGE-LOG-LIST.md, checks receipt) and a scope (XS/S). |
| 10 | Weak verification on some tasks | L0 verification: "Done this turn (read)"; L2 acceptance "Every gap it finds is applied or answered" | Skill Verification list: "Every task has a verification step" | L0: cite file and row/line read. L2: state how a gap is judged applied (diff of brief). |
| 11 | Checkpoints missing for job 2 and between jobs | "Checkpoint after L4" only | Step 5: "Verification checkpoints occur after every 2-3 tasks"; "Review with human before proceeding" | Add checkpoint after K2 (his read of the finding before any fix). Prompt 3 step 3 requires his yes before any change; K3 does not say fix waits for his yes. Add that. |
| 12 | Helper model/effort not fully named | L1 "Sonnet, default effort"; L2 "Haiku" no effort | AGENTS.md "Every helper agent you start names its actual model and effort level." | Name the effort level, or record it from the session. |
| 13 | Choice made by Tango on his open offer | "Who does it: a qualified helper, not a new window." | Jackson: "tango to open qualified builder chat windows to do one off jobs or a qualified sub to do it?" | The plan states reasons and a refusal; acceptable but mark it "(mine)" per AGENTS.md "You are never the client". |
| 14 | Question 1 may already be answered; both questions not in jx-query form | §5 Q1 | Jackson 02:48Z: "Right now, it's just a warning. Nothing has been enforced yet."; M-D1: "temporary overriding directive"; jx-query requires 2-4 choices with How it works / Pros / Cons / Fixes / Source (per AGENTS.md) | Search record first and mark answered if so; otherwise put Q1, Q2 into the jx-query multiple-choice form. |
| 15 | Quote not found in any file | §title paragraph: "Reply to the foreman with your plan file's path and sha256 first 12 before you start either job." | Only found in the plan itself (grep of messages/ and outputs/) | Mark "still unverified" and cite the foreman's message file, or drop quote marks. Same for "(handover, 'Blockers')" about the refused window: no handover file located. |
| 16 | Plan's claim of skills "called this turn" cannot be checked from the plan | §1 | claims-verification: "Saying a check happened doesn't prove it happened" | Add the session-record rows proving the Skill calls. |

## Quotes checked and found word for word
- §0 first and "golf will launch" quotes, both finish lines, prompt 1 step 1 list: match P "His answers" and prompt 1.
- "begin the logging now by telling me what timestamps you can have the record agent record": matches FOREMAN-PROTOCOLS.md reply 1.
- Qualification rule and "Do not trust a helper if you cannot trust its evidence.": match M-D1-workflow.md.
- "Telemetry without a question is noise. Before adding any instrumentation, write down 2–4 questions": observability-and-instrumentation SKILL.md.
- "Before accepting a PASS, the reader must also compare every `sha256` ...": research-with-sources SKILL.md.
- "Decompose work into small, verifiable tasks with explicit acceptance criteria." and "bottom-up" line: planning-and-task-breakdown.
- "Helpers requested; work not accepted as qualified": heading in WORKFLOW2-Golf file.
- Q8/Q3 findings: record.md lines 25 and 30; "explicit `$skill` invocation still works." is in s11.txt line 230.
- "only the coordinator shows the question picker": jx-query description.
- AGENTS.md planted-fault quote: present in "Sign off before you present".

## What I tried to break
- Re-hashed the plan and P; both match.
- Searched every quoted phrase in the cited files; found one not anywhere but the plan (finding 15) and one misattributed (8).
- Compared each prompt 1 and 3 step and constraint with a task: found steps 2-6 and constraints missing from L5/L6, and prompt 3 steps 1, 4 and constraints missing from K2.
- Looked for decisions that are Jackson's: window versus helper (13); the question forms (14). The log path is correctly left as a question.
- Checked for git writes, installs, settings or reasoning-services use: none planned; helper writes limited to named files, but no tested way to prove "nothing changed" (6).
- Looked for failure branches: Recorder stopped, no next ask, Golf's agent unqualified: none present (3, 7).
- Not tried: the plan's claim that a window start was refused (no handover file found); helper session records not inspected because no helper has run yet.
