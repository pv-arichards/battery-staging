# Adversarial review of drafts/root-fix-plan-2026-11-04.md (version 3, 718 lines), 2026-11-04

VERDICT: NOT SOUND (1 would-change finding, 8 costly, 10 minor).

Reviewer stance: assume the author is overconfident. Plan line numbers are from the 718-line v3 file (sha256 5be29136a1d9f0af, matches drafts/root-fix-plan-2026-11-04-data/hashes.txt). Marks: ˢʳᶜ = opened or run this session, ⁱⁿᶠ = not.

## What this review did (reading depth)

- Read in full: the v3 plan (718 lines, two reads), the v2 doubt review (256 lines), the v2 claims review (43 lines), speech lines 180-220, asks lines 36-45, AGENTS.md lines 51 and 75, the memory notes fail-closed-means-tell-jackson, plans-three-drafts-max, interview-format, helpers-sonnet-or-haiku, orchestrate-dont-do-hard-work, the whole mod source (49 lines), the cause table in why-drafts-fail (lines 30-60).
- Citations: about 110 cited lines opened by script and by hand (about 80 in hooks.md and about 30 in guide, research, audit, mods, drafts-fail, speech, asks, spec1, check3, modsrc, script, handoff, project, agents). The long hooks.md lines were read in full where a claim turned on them. Mismatches and overreaches are findings 12, 13, 14, 15, 16 and 17.
- Quotes: every quote in B2 and in the Open section was compared with the session logs (user messages only, parsed from the jsonl files named in B2a), speech, asks, AGENTS.md, the global rules file and the voice style. Every quote in B2 and in the Open section (11 from the session logs; plus the passages from AGENTS.md:75, the global rules file line 37, the voice style line 17, handoff:59, the memory note fail-closed-means-tell-jackson, and the interview-format override) matches its source, as whole messages or whole sentences. No quote is cut. The only mismatch is a pointer, finding 11.
- Ran `python3 -I tools/predraft_check.py` on: speech-rules-from-record.md, jackson-repeated-asks.md, instruction-load-audit, why-drafts-fail, the plan, plan v1 copy, plan v2 copy, guard-piece-2-spec, and the toy draft with `--checks-dir`. Also ran the marker survey over the whole workspace (1,244 .md files).
- Not done: did not run any gate (none exists); did not re-verify the 92 "Confirmed yes" rows one by one (I read the confirm script; it checks that stated words are present in a section, see finding 7); did not read every line of HANDOFF.md.

## Contract checks, one line each

1. v2 closure: 30 of 30 doubt findings and 21 of 21 claims have a row. Row-by-row result is in the table after this list: one doubt finding is not closed (27), 13 hold with a caveat, 16 hold; of the 21 claims 19 hold and 2 hold with a caveat. The "Confirmed" column is a words-present check, not a judgement that the fix works (finding 7).
2. Citations: about 110 checked; the great majority match. Mismatches in findings 12 to 17.
3. Jackson's quotes: whole. See reading depth.
4. Nothing decided for him: not fully met (findings 6, 3, 5); plain words: mostly met, with naming gaps (finding 9).
5. Fail closed = he is told, and honest about drops: met for the launch gates in Part A and B5b. Not met for the two report gates: the "ask" answer has no mechanism on SubagentStop and no prompt on Handback, so Part A line 60 ("either answer is a change to two settings and nothing more") does not hold there (finding 1).
6. Draft gate refuses no evidence file: met today as designed. The script alone refuses both evidence files I ran (speech 9 FAIL, asks 3 FAIL); neither carries the marker, so the gate skips them, and the plan itself passes because R1 is ignored. Fragile, and the plan's sentence about it is false (finding 2).
7. No test or edit without his yes: met for every piece. One unstated step needs his action (finding 18).

## Row-by-row: the 30 findings and 21 claims of the v2 reviews (contract item 1)

I opened the fix location named in B1a and B1b and judged whether the fix is real, not only whether the words are there. H = holds, HC = holds with a caveat (finding number in this review), NO = not closed.

| N | Result | Evidence |
| :- | :- | :- |
| 1 | H | Open question quotes both passages whole; matches the memory note, AGENTS.md:75 and handoff:59; B5b switch exists. The "ask" answer fails on the report gates (finding 1) |
| 2 | HC (2, 4, 8) | Marker, hash counter, R1 ignored and ask route exist; the survey sentence is false |
| 3 | HC | Fork rows exist; settings layer rests on Pr5, honestly marked |
| 4 | HC (6) | No complaint is assigned to a list; the report check cannot be declined |
| 5 | H | Part A third bullet narrows to non-copy helpers |
| 6 | H | "set to block", "an association", "by session length" all found at their rows |
| 7 | HC | Part A lists the failures; sketch prints JSON; channels untested (Pr1) |
| 8 | H | B6 classes and counts recomputed (5, 9, 16) |
| 9 | H | hooks:738 field cited, Pr2 reworded |
| 10 | HC (18) | Apps question exists; verifier works on copies in piece two; piece one trust step missing |
| 11 | H | Four questions, one per check |
| 12 | H | Confidence question quotes the other two messages whole and adds a percentage option |
| 13 | HC (1, 6) | Scope question, own counter, loss as T1 exist; overlap and no "none" option |
| 14 | HC (17) | Core ids listed (P2, P3, P4, X4); P1, P5, P6 left out |
| 15 | HC | Lock, watcher and local_settings exist; scan is one-time, named as T5 |
| 16 | HC (15) | Token made by hook, stored as hash; transcript copy not named |
| 17 | HC (10) | Part A marks present; Open options unmarked |
| 18 | H | Conflict seven is an Open question with whole quotes |
| 19 | H | B2 cites speech:220 |
| 20 | HC (11) | Quotes whole; the analogy row says the answer is used in a question where it is not |
| 21 | H | Cites match |
| 22 | HC | No shell timer; the gate's own timer mechanism is not stated and not marked ⁱⁿᶠ |
| 23 | HC (4) | Aliases, ids, own-model types and scratch copies stated; relative paths missing |
| 24 | H | Piece five names S8 and S10 (audit:128, :130) |
| 25 | H | Hybrids present in Rollout and Bigger helper models |
| 26 | H | B4 row six carries "too few for a reliable rate" |
| 27 | NO (5) | Held list exists; three questions still point at the held rules list |
| 28 | H | B6 opening sentence matches the classes |
| 29 | H | PostToolUse recorder with agent id (hooks:255) |
| 30 | H | Piece eight, mod sentence and routes bullet found |

Claims C03, C12, C22, C23, C33, C41, C62, C71, C80, C86, C98, C99, C104, C110, C111, C112, C113, C119 and C123: H (each rewritten claim checked against its source; the B0 line counts match `wc` run this session). C29 and C108: HC (C29 is a script check of ids and phrases; C108 rests on Pr4, marked ⁱⁿᶠ, and the number three is the plan's own).

---

## WOULD CHANGE THE PLAN

### 1. The two report gates overlap on Handback helpers, and the "ask" answer cannot be applied to either
- Plan lines: 330-331 (B5a report rows), 343-346 and 60 (the "two settings and nothing more" promise), 279 (B3), 452 (B7).
- Evidence, overlap:
  - hooks:1928 ˢʳᶜ: a helper that runs with the SubagentHandback tool (provided in auto mode) delivers its report through that tool, not as text. hooks:2597 ˢʳᶜ: for such a helper "The `last_assistant_message` field then holds the subagent's closing text, if any, which is not the delivered report."
  - The plan's SubagentStop row (line 331) runs "Same check on last_assistant_message" with matcher `.+` for "helpers that report as text". Nothing in the row separates the two populations. A Handback helper delivers a correct three-part report through Handback (the report is already delivered, hooks:2597), then stops; the SubagentStop gate reads its closing text, finds no three parts, and blocks. A block keeps the helper running (hooks:2618 ˢʳᶜ). So the harm is not a lost report; it is a finished helper held running and looped on the gate's own counter, then handled by his answer: "block keeps refusing" holds every Handback helper until the counter ends; "let it go" marks every correct report unchecked (noise); "ask" is the next point.
  - The plan cites hooks:2591 and hooks:2593-2595 for this row and never hooks:2597. It never says Handback exists only where auto mode provides the tool (hooks:1928), and this review and the other helpers in this workspace are exactly that kind. No probe covers it; Pr4 asks only about the cap.
- Evidence, the "ask" answer:
  - Line 331 says that after the third block, "ask asks him". Stop and SubagentStop output has only `decision: "block"`, `reason` and `additionalContext` (hooks:2808-2815 ˢʳᶜ); there is no ask decision. B5b line 346 has the crash tail print `ask` for the "hold and ask" answer; on SubagentStop that field is not part of the event's output, so the plan has no stated behaviour (a silent pass, or an invalid-output failure).
  - On the Handback gate, a PreToolUse ask is allowed, but hooks:1995 ˢʳᶜ says Handback calls get "No prompt" and run even if the classifier objects. What an ask does there is not shown.
  - So Part A line 60 and B5b line 343 ("Either answer ... is applied by two switches and nothing else") do not hold for the two report gates under "hold and ask", and the plan's own line 331 hides it in the clause "ask asks him". Pr6 tests only the Agent-launch ask.
- Fix: skip the SubagentStop check for any helper that used Handback (record the Handback call by agent id from a PreToolUse or PostToolUse hook on SubagentHandback, hooks:1928, and look it up at stop), or add a probe "what does SubagentStop hold for a Handback helper". State in B5a that the Handback row applies only where auto mode provides the tool. For the "ask" answer, say which of the three results the two report gates give instead (block, let go with a tell, or no ask available), and add Pr6 cases for Handback and SubagentStop.

---

## COSTLY

### 2. "None of the evidence files carries the draft marker" is false, and the marker is one added line away from catching saved receipts
- Plan lines: 329 (B5a draft-check row), 686 (Open: Which projects), 44 (Part A), 487 (piece two acceptance), 574 (B0 data folder).
- Evidence:
  - Line 329 says: "five of forty-two files carry it, none of the evidence files does (data folder: gate-marker-survey-output.txt)". That output file ˢʳᶜ lists `MARKED drafts/root-fix-plan-2026-11-04-data/c76-toy-draft.md`. The toy draft is the evidence input the plan cites for piece two ("the toy draft ... now fails", line 487; listed at line 574). Its first line is `# toy (version 1)` and line 3 is `Status: UNCHECKED.` Run today it prints 0 FAIL (the hollow pass). After piece two it must fail, by the plan's own acceptance line. So after piece two the gate refuses any reviewer whose job text names it, including a later re-verification of piece two.
  - The five marked files are: the plan, its v1 copy, its v2 copy, the toy draft, and guard-piece-2-spec.md. Four of the five belong to this one plan. Line 686 tells Jackson "five of forty-two files in the drafts folder say so" as if that were a rate across his drafts; it is one other draft plus four files of this plan.
  - The v1 and v2 copies are saved records of earlier versions (line 5), yet they are marked. They pass the script today. Both show `P4 NOT RUN` and `X4 NOT RUN`; piece two (line 486) gives each core check a stated-reason path, so they probably still pass after it, but the plan does not run the new rule on them.
  - The marker is a snapshot, not a guarantee. I surveyed all 978 .md files under the workspace (not only drafts/): 22 have a Status line in the first six lines, 13 have "version N" in line one, 5 have both. Six receipts in checks/ are one line away from the marker because their title already says "version N" (root-fix-plan-doubt, -v2-doubt, -v2-claims, -v3-claims, speech-spec-v3-doubt, and this one); three files in drafts/ (why-drafts-fail, why-drafts-fail-findings, questionnaire section c) already carry a Status line and need only a version in the title. The project rule makes UNCHECKED the default for saved things (project:13 ˢʳᶜ), so a `Status:` line on a receipt is an ordinary edit. A receipt cannot pass the script (S0 and R2 fail on any file with no Open section or no Status line, as speech, asks and the audit show), so it would be refused the next time a brief names it. Every review round names the earlier receipts in its brief.
- Fix: correct line 329 and line 686 (name the toy, v1 and v2 files, and say four of five are this plan's own). Remove the Status line or the version title from the toy fixture, or exempt a stated list of fixture folders in the gate. Add a third marker condition that a receipt cannot meet by accident (for example only paths under the drafts folder and not under a data folder or checks), and rerun the survey after piece two. Run piece two's new rule on the v1 and v2 copies before claiming they pass.

### 3. Part A says everything after the first pieces is named in one line, but B5 designs pieces four to seven in detail
- Plan lines: 75 and 501 vs 320-396 (B5a to B5g), 505-508.
- Evidence: Part A line 75 says "Everything after that waits on your answers and is named in one line only." The pieces under line 501 are one line each, but B5 above them is not. B5a (gate set, 13 rows), B5c (token and hash delivery), B5d (register, lock, lineage counter, ask route) and B5f fully design pieces four, six and seven, which wait on Open answers (lines 505-508). The cause table in why-drafts-fail ˢʳᶜ names this kind: "Undecided branch planned ... the spec fully designs steps that depend on unanswered decisions" (drafts-fail:48). Jackson's rule in plans-three-drafts-max ˢʳᶜ says "plan only to the next decision Jackson must make; split pieces that can be built apart and plan only the next one." The project file asks to challenge over-planning (project:21 ˢʳᶜ: "challenge over-planning"). The 718-line file is also what he must read to answer 20 questions.
- Fix: either change line 75 to say B5 holds draft designs that wait on his answers, or cut B5c, B5d and B5f to one-line pointers and keep the designs in the data folder for after his answers.

### 4. The draft gate has no rule for a relative path, an unreadable file or a link
- Plan lines: 329, 376-386 (B5e), 487.
- Evidence: B5a reads "every path ending in .md in the job text". B5e lists nine routes and none is a relative path (`drafts/x.md`), a `~/` path, an unreadable or binary file, or a symbolic link. A nonexistent output path cannot carry the marker, so the marker rule already skips it. A relative path is different: nothing says it is resolved, so a marked draft named relatively passes unread, which is a silent fail-open against project:14 ("If something can't be established, it's a failure"). Piece two makes the wrapper "return a failure for ... a missing file" (line 487); what the gate does with a file it cannot read is not stated.
- Fix: add rows to B5e and B5a: relative path (resolve against the session folder, or ask), unreadable or binary file (ask him), symbolic link (resolve). Add each as a case in piece four's tests.

### 5. v2 finding 27 is not closed: three questions still depend on a held item
- Plan lines: 639, 645, 651 (options "Keep it ... it is listed in the new rule list as history"); 631; 586-590 (Held list); 584.
- Evidence: the opening says "Every question here is independent of the others." The Held list names "Which rules go on the rules list." Three of the four check questions end an option with a fix that exists only if a rules list exists, which is the unanswered "Where each rule lives" question (line 673). v2 doubt finding 27 (v2-doubt:183-186 ˢʳᶜ) asked for the third option to be marked dependent. B1a row 27 says "four check questions" closed it. It did not. Jackson's own rule (speech:190, B2) is to hold a question that depends on another.
- Fix: reword those fixes so they do not name the list ("the check's text is kept in an archive file"), or add the four check questions to the Held list.

### 6. The report check cannot be declined, and it can destroy a helper's finished work
- Plan lines: 45 ("the helper kinds you choose"), 680-684, 330, 453.
- Evidence: the question "Which helpers get the report check" offers general helpers, every helper, or kinds he names. There is no "none" option, unlike Judgment tables (line 699 "Drop it") and Long sessions. "Only the kinds you name" can be read as none, but the question does not say so. The plan states that a report refused three times is lost (hooks:1997 ˢʳᶜ), so a decline matters. The existence of the check is therefore a decision made for him. The same is true for the watcher pop-ups and the re-delivery after compaction in piece six (line 507): neither has a question or a drop option, and neither depends on the two answers piece six waits for.
- Fix: add "None: no report check" with good, bad and fix. State in the question that "kinds you name" may be none. Make the watcher and the re-delivery separate yes or no items in piece six.

### 7. The "Confirmed yes" column proves words are present, not that the fix works
- Plan lines: 89, 93-204, 205.
- Evidence: confirm-locations.py ˢʳᶜ (read) checks that a stated phrase appears inside a named section ("`REF::phrase`"). 92 of 92 return yes. That is what line 89 says ("the stated words were found there"), so the column is honest, but B1 reads as "closed". It missed the hollow closures in findings 5, 11 and 17.
- Fix: rename the column "words found in the location" and add one column "what would show the fix fails", or drop "closed" language for rows whose fix is a pointer.

### 8. The stop-at-three counter does not say whether a refused launch uses a round
- Plan lines: 366-369 (B5d), 44, 693.
- Evidence: line 366 says each register line is a launch decision including refusals. Line 369 says "The fourth different hash at a path ... return permissionDecision ask." It does not say whether a hash that was refused by the script counts as one of the three. If refusals count, a draft refused twice for a missing citation and then fixed reaches the fourth hash with only one real review, and he is asked early. If they do not count, say so. The rule it enforces (plans-three-drafts-max ˢʳᶜ) counts drafts that reach review. A refused-then-resent unchanged hash on N parallel reviewers also yields one refusal and N-1 asks (line 366 lock serialises the writes, line 369 asks on a repeat after a refusal).
- Fix: state that only launches that pass the script count as rounds; make a repeat of the same refused hash within one launch batch count once.

### 9. Naming and plain words: the pieces are named in the Open section but not defined for him
- Plan lines: 73-74 ("the launch check and the review check"), 600, 622, 678, 684, 690, 696, 702, 708, 714, 717 ("Needed before ...").
- Evidence: Part A names two checks, "the launch check and the review check", at line 74. B8 has one piece, "Piece four. Launch check", that holds both (line 505). The Open section ends every question with "Needed before the launch check / the rule clean-up / the helper delivery / the judgment tables / the first test / any session-length piece." "Rule clean-up", "helper delivery" and "judgment tables" are not words he has been given in Part A (Part A names Fix one to Fix five). Jackson wrote at 2026-11-05T00:19:48Z in the main session log ˢʳᶜ: "None of these three are speaking to me non-technically ... So if I don't understand it, I'm not going to make a decision." The plan's B2 does not record this message, although it is the newest statement on plain words and it sets the bar for contract item four. Words in the Open section a beginner may not follow: "compaction" (line 604), "the filter for shell commands is best effort" (lines 81, 602), "hangs", "the IDE extensions" (line 211).
- Fix: name each piece once in Part A with the same words used in "Needed before" (use "Fix one" to "Fix five" or rename both). Record the 00:19:48Z message in B2. Replace the four phrases with what he sees ("a command typed in the terminal can go round this check").

---

## MINOR

### 10. The Open section's pros and cons carry no ⁱⁿᶠ marks
- Plan lines: 592-717. Project rule (project:6-7 ˢʳᶜ): every factual claim gets ˢʳᶜ or ⁱⁿᶠ. The intro of each question is marked; the Good, Bad and Fix lines are not, and many are predictions about untested behaviour ("your desktop notifier may fire as well", "an unattended run fails closed", "the log names which check would have fired"). Fix: mark each Bad and Fix that rests on an unrun test ⁱⁿᶠ and name the probe (Pr1, Pr6) that settles it.

### 11. Outside-causes answer is said to be used in a question where it is not
- Plan lines: 243 (B2a table), 592-600. The row says the answer "Used by analogy only in the question When a check cannot run". That question (lines 592-600 ˢʳᶜ, grep for "silent fail" finds only lines 243 and 227) quotes two other statements and not this one. v2 finding 20 asked for the analogy to be marked. The mark is there; the use is not. His words ("always alert to what goes wrong so that you dont skip them to remain as silent fails") bear on "let it go and tell you", so leaving them out matters. Fix: add the quote to the question with the label "about speech checkers" or change the row to "not used".

### 12. hooks:1007 and hooks:1025 are cited together for a claim that one of them contradicts
- Plan line 278 (B3). hooks:1007 ˢʳᶜ: SubagentStart "Shows stderr to user only". hooks:1025 ˢʳᶜ: for exit code 2 the notice "appears in the subagent's own transcript, not in the parent conversation." The row says the error shows in the helper's transcript, not the parent's, citing both. The two lines differ by exit code and the plan does not say which applies. Fix: state "for exit code 2 (hooks:1025); for other exit codes the page says the user sees stderr (hooks:1007)", and add this to Pr1.

### 13. The claim that a settings hook could answer the ask prompt has no citation
- Plan line 369. "A settings hook could answer it for him" cites only hooks:716 (edits are picked up while a session runs). The mechanism (a PermissionRequest hook returning allow, hooks:1163 ˢʳᶜ) is documented but not cited, and the plan does not say whether a hook can answer a prompt raised by another PreToolUse ask. Fix: cite hooks:1163 and hooks:992, and add the question to Pr6.

### 14. The ask-in-auto-mode cite stops before the exceptions
- Plan line 284 (B3). Cites hooks:1990-1993. hooks:1994 ˢʳᶜ adds that for calls Claude Code's own checks flag, "The classifier can deny one of these calls before any prompt appears." hooks:1995 adds that Handback calls get no prompt at all. Fix: cite 1990-1995 and say the exception does not apply to Agent launches (or say it is untested).

### 15. The token is also written to disk in the helper's own transcript
- Plan lines 362, 456 (T3). B5c says the state "holds hashes only, so a token cannot be read back from it". The token is delivered as additionalContext into the helper's context. The helper's transcript file (hooks:2591 `agent_transcript_path`, a path under ~/.claude/projects/.../subagents/ ˢʳᶜ, there are such files in this workspace) holds it in plain text, and any agent with a Read tool can open that file. T3 says "proves only that the text was seen", which is fair, but the one place the token is certain to be readable is not named. Fix: name the transcript in B5c and T3.

### 16. "Only test on Claude Code itself" and the omitted counter-evidence in Part A
- Plan lines 26-27. research:129 ˢʳᶜ says "Only S20 tests Claude Code directly" among the sources that record opened; Part A states it flat. research:117 ˢʳᶜ says the same study found "no detectable effect of ... contradictions"; B4 row 2 says so (line 311) but Part A line 26, the part Jackson reads, gives the Anthropic page and not the counter-evidence, and Fix four (rule clean-up) is built on the conflicts. Fix: "among the sources I opened" and add one clause to Part A line 26.

### 17. "About one in six" is an upper bound, and the core-check list leaves out the checks aimed at the biggest cause
- Plan lines 30, 534, 486. The 147 "quote or citation does not match" findings include cases no script settles; the same table's own example is "arXiv abstract page lists no venue" (drafts-fail:40 ˢʳᶜ) and drafts-fail:84 ˢʳᶜ says "whether a cited line means what the sentence says" is checked by no script. Part A line 80 and B10 say a program cannot do that. The figure 17.6 percent is therefore a maximum, not an estimate; piece three measures it. Piece two's core list is P2, P3, P4, X4 (line 486). The largest cause, "Not run or opened first" (222 first-time, 46 high; drafts-fail:38), is aimed at P1, P5 and P6, which are not core. The plan itself reports P5 looked at zero on a draft full of marks. A draft with no source marks at all still passes. Fix: write "at most about one in six" in Part A, and add P1, P5 and P6 to the core list with a stated-reason path, or say why not.

### 18. Piece one needs a step from him that is not in its "Needs" line
- Plan lines 477, 475-481. A throwaway folder with a project settings file only runs hooks after he accepts the folder trust dialog in an interactive session (hooks:4175 ˢʳᶜ); in a -p run hooks in a never-trusted folder run without it (hooks:4176). Piece one says it needs his yes and the apps answer. It does not say it needs him to accept a trust dialog, which is itself a security setting, or to run one of the probes by hand. Fix: add the trust step to "Needs" and name which probes run -p and which run interactively.

### 19. An opinion sits inside an option
- Plan line 713 (Rollout hybrid): "Good: the plainest rule is live at once." "Plainest" is a judgment, not a sourced fact, in a section whose first line says "No answer here carries my pick" and whose rule (B2, speech:220) is no opinions. Fix: "Good: the model rule, the one you set as a hard stop, is live at once."

---

## Not found wrong, so not listed
- All B2 and Open quotes are whole and match the logs, speech, asks, AGENTS.md:51 and :75, the global rules file (line 37), the voice style (line 17) and handoff:59. The memory note matches the quoted fail-closed passage; the original message is in no standalone user message in the logs (searched all jsonl files; only in agent relays), as line 593 says.
- All B1 counts recompute (30 / 21 / 41 rows, 36 / 4 / 1; B6: 0 / 5 / 9 / 16). Hashes in hashes.txt match.
- B3 rows for hooks:1735, 783-784, 873, 879, 447, 953, 243, 251, 4175, 712, 255, 732, 298, 2568, 1928, 1997, 2746, 2618, 2808, 724, 1067-1068, 1094, 2545, 2981, 1058, 1092, 1962, 434, 1050, 1053-1054, 748, 1263, 3499-3506, 3066, 1304, 3139, 1474-1478 and guide:972, 976-978 match the page. The docs say what the plan says, apart from findings 12 to 14.
- Fail-closed honesty: Part A and B5b state every place the telling can drop (Script Editor permission, -p mode, discarded systemMessage, untrusted folder, cloud, a project setting that turns hooks off). I found no channel claimed as certain.
- Contract item seven: every piece in B8 says it starts on his yes; pieces one, two and four say what they touch.
- Running the script on the plan itself returns 1 FAIL (R1 only, "3 reviews already name this draft"); the gate ignores R1, so the plan would pass the gate as written.

## Script runs (contract item six), read-only
- speech-rules-from-record.md: 9 FAIL (S0, six P4, R1, R2). Not marked (no Status line), so the gate would skip it.
- jackson-repeated-asks.md: 3 FAIL (S0, R1, R2). Not marked.
- instruction-load-audit-2026-11-04.md: 4 FAIL. Not marked.
- root-fix-plan-2026-11-04.md: 1 FAIL (R1). Marked. Passes the gate, which ignores R1.
- root-fix-plan v1 and v2 copies: 0 FAIL. Marked. P4 and X4 NOT RUN (finding 2).
- c76-toy-draft.md with the checks folder given: 0 FAIL, 1 WARN, ten NOT RUN rows. Marked (finding 2).
- guard-piece-2-spec.md: FAIL (P3, P4, P5). Marked; a real draft.
