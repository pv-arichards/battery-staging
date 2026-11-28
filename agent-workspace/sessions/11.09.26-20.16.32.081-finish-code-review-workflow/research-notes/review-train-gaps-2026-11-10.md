# The seven gaps in the review train: where each one stands (2026-11-10)

Short names: J = /Users/andre.richardson/Documents/jackson-richards; B = J/pv-arichards/battery-harness; SF = J/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow; R = SF/workspace/research/2026-11-10-are-the-seven-gaps-reported-in-the-batte (the research record: R/record.md holds quotes Q1 to Q42 and claims C1 to C27; R/sources.json lists sources S1 to S27).

## What this is

One short block per gap, taken from R/record.md (claims C1 to C27, read in full for this note) and from the round 2 check receipt J/checks/2026-11-10-review-train-gaps-research-check-r2.md (read in full). The seven gaps are worded as first reported (wording given by the coordinator; the record itself does not list them, which the round 2 receipt names as a defect in section 3, row C24). In each block: "Source shows" is what a quoted source says; "Only reasoning" is what rests on the agent's own thinking; "Counter-source" is what narrows or weakens the gap. Claim and quote numbers point into R/record.md.

Status of the record when this note was written: the round 2 receipt says PASS but lists wording fixes that were not yet applied (handoff HANDOVER-2026-11-10-1754.md, "Next Steps" item 1). I confirmed one: C21 in R/record.md still reads "cost more than 40 times its upper figure would give (840,000)", which the receipt (section 3, row C21) calls garbled. This note uses the receipt's corrected readings where they differ.

## Gap 1: no size check before the self-review

- Source shows: all three recent review runs stopped at the 40-helper limit with 0 fixes (C2; cap-root note S12, Q18). The state file says the work "is not split small before review" (Q25; C2) and lists it as open item 11 and, in its build order, as piece 2, "size check" (B/docs/specs/2026-11-05-bat-code-review-workflow/state.md, open items and "Build order"; I opened this file now). Google's public guide for human authors of code changes says reviewers may reject a change for being too large, gives 100 lines as usually reasonable and 1000 as usually too large, and says there are no hard and fast rules (C3; Q7, Q8, Q41).
- Only reasoning: applying Google's size advice for human changes to an AI review pipeline (C4). The guide does not speak about AI review.
- Counter-source: the same guide says a change should not be so small that its effect is hard to understand, and that it is better to err on the side of too small; it sets no floor in lines (C5; Q9, Q42). Anthropic's workflow guide text says to scale the check to what the user asked for, and when unsure to lean toward thoroughness for review and audit (C6, C7; Q30 to Q32). The record says what stands is narrower: a run sized for a thorough check did not fit its 40-call cap (C7, labeled inference).
- Wording problem I found (mine): the tree-shake sheet already has a size check, a cap of 4000 lines (`maxLines`; B/.claude/skills/jx-audit-tree-shake/SKILL.md step 1 and reference/verdicts.md, BLOCKED row: "work over the `maxLines` cap"). The record does not mention it. "No size check" is too wide; the state file's wording, "work is not split small before review", fits. Fix: reword gap 1 that way and note that the 4000-line cap exists.

## Gap 2: double-checking uses the helper budget before any fix

- Source shows: the cap-root note counts 31 of 40 helper calls as double-checks in the Task 0 run and 30 of 40 in the folder-plan run, with no fix helper started in either (S12, Q19, Q29; C2). The Task 0 run's own journal, counted by a command this session, shows 31 of 40 started calls were double-checks, 1 was a cause search and none was a fix (S25; Q33, Q34; C2). The receipt re-counted the same journal and got the same numbers (receipt section 4b). The sheet says a high finding gets 3 double-checkers and others 1 (cap-root note, item 1).
- Only reasoning: that fixing should come before double-checking. No source says so.
- Counter-source: Anthropic's own Code Review page says a verification step checks findings against the code before they are reported (C9; Q36), and the workflow guide leans toward thoroughness for review and audit (Q32). Together they cut against the earlier wording "fix before checking" (C7). What stands: a thorough run did not fit the cap.

## Gap 3: a stop caused by the cap is reported as a helper failure

- Source shows: the cap-root note says that when the cap refuses a call, the code writes "no root was found: the investigator returned nothing usable" and "the fixer returned nothing usable, even after one follow-up" on findings the cap never reached, so findings the cap stopped are reported as helper failures (S12, Q20; C11). The review results of all three runs say the stop reason was the cap (R/test-2.txt): for the Task 0 run "agent cap reached: maxAgents 40, 40 helper calls made; 10 calls not made"; the folder-plan run says the same with 10 not made; the locked-settings run with 62 not made. So the run-level reason is true; the note's point is about the reason written on each finding.
- Only reasoning: nothing beyond the note. The round 2 receipt says neither test file shows the false per-finding reason, so "observed in real runs" overstates gap 3 (receipt section 3, row C24). My own count, not a read: the phrase "nothing usable" appears 12 times in B/.claude/skills/jx-audit-tree-shake/workflow.js.
- Counter-source: the tree-shake sheet says a refused call "is not a failure and not in `failures`" (reference/helpers.md, last paragraph), which agrees with the run-level reason and is silent about the per-finding text. Fix: read the root-finding and fix functions in workflow.js and quote them (this note does not).

## Gap 4: no proof the reviewer catches anything (the trial has not been run)

- Source shows: the state file lists "Trial of the train (set 2 first)" as "not run" (Q23; C12; open item 4). Anthropic says to test a model grader for reliability first and describes a known working output that passes all graders (Q1, Q6; C1, C12).
- Only reasoning: none beyond reading those two together.
- Counter-source: none found. Newer standing (handoff HANDOVER-2026-11-10-1754.md): three practice-set results were saved and scoring has not been done; Jackson approved "Run it now (Recommended)" for trial 1 (stage D dropped). The state file's line is older than that work.

## Gap 5: no human check of the AI grader (wording corrected)

- Source shows: Anthropic's page lists "Requires calibration with human graders for accuracy" as a weakness of model graders (Q4; C14). Two papers report biases in model judges (Q13, Q15; abstracts only). The plan records that Jackson's own check of the grader's verdicts (stage D) was dropped, by his own pick (Q28; C14).
- Corrected wording (C14, round 1 receipt): the check was dropped by his pick, so "no human check" must say it was dropped by Jackson's choice, not missed by the agent.
- Only reasoning: that Google's line "a human must ensure that tests are valid" (Q11) applies to a model grader is an analogy by the agent (C15); that the human check could be a small sample is the agent's reasoning from C16 (C17).
- Counter-source: a paper reports strong model judges matched human preferences over 80 percent of the time, the level humans reach with each other, on chat-assistant answers (Q14; C16; abstract only), and Anthropic prefers more automated questions over fewer hand-graded ones (Q2; C16).

## Gap 6: no approval by Jackson of the done-list before work starts

- Source shows: the state file records his yes: "For the done list gap, the answer is yes." (Q24; C18) and marks it "plan it" (open item 10), as piece 5 of 5 in the build order. Station 3 of the train has the agent write criteria.txt, "his done-criteria, one per line, each from his words or an approved spec" (Q27; C18).
- Only reasoning: that station 3 has no approval step for the done-criteria is an absence read in a file this session, not a quoted statement (C19). The receipt notes station 3 does say the criteria come from "his words or an approved spec", which the claim does not mention (receipt section 3, row C19).
- Counter-source: that same station 3 wording (the spec approval may cover it). "Not built" is read in the state file but not quoted in the record (receipt, row C24).

## Gap 7: no cost shown before a run (not established)

- Source shows: the train skill sends a bigger cap to Jackson "through jx-query, with its cost" (Q26; C20). The tree-shake sheet states "about 14,000 to 21,000 tokens per helper on average in report-only runs" (Q35; C20). The cap-root note records 1,088,246 and 1,111,893 helper tokens for the last two runs, each blocked at the 40-helper cap (Q22, Q18). The receipt's corrected reading (row C21): 40 helpers at 21,000 tokens is 840,000; the two runs are about 30 percent above that, about 27,200 and 27,800 per helper.
- Only reasoning: whether a cost is shown to him before a standard-cap run was not found in either skill file read this session. That is an absence, labeled inference (C21).
- Standing: not established as fact (C25). No source ranks the seven gaps; the order inside any group is the agent's reasoning (C24, C25). Next step the receipt asks for: put the order to Jackson through jx-query.

## Counts for the three blocked runs (round 2 receipt, section 4b)

All three review runs ended BLOCKED at maxAgents 40 with no fix helper. Counts of started helper calls by job, from each run's journal file:

| Run | Journal folder | find | whole | dedupe | refute | join | root | fix | Total |
|---|---|---|---|---|---|---|---|---|---|
| Task 0 plan (2026-11-10-task0-plan-r1) | wf_6ab2f535-8d4 | 1 | 5 | 1 | 31 | 1 | 1 | 0 | 40 |
| Folder plan (2026-11-10-folder-plan-r1) | wf_0b7b7195-b24 | 1 | 5 | 1 | 30 | 1 | 2 | 0 | 40 |
| Locked-settings plan (2026-11-10-locked-settings-plan-r1) | wf_d43a0c4e-fc4 | 1 | 5 | 1 | 33 | 0 | 0 | 0 | 40 |

- Task 0 row: counted by a command this session (R/test-2.txt) and re-counted by the checker (receipt 4b). The other two rows are the receipt checker's read-only counts; they are not yet in the record (record claim C27 still says UNKNOWN; the receipt's fix is to save them as test-3.txt). The folder-plan count matches the cap-root note's "30 of 40 refute" and "root-finders that ran: 1 and 2" (receipt 4b). The locked-settings count of 33 refute has no match in the note.
- Journal paths and sessions (from the receipt): wf_d43a0c4e-fc4 is in session a1302aac-cbee-4455-98a6-cc3687d919c8; wf_0b7b7195-b24 and wf_6ab2f535-8d4 are in session 686910ba-7219-4132-ab7f-c0a939d66fde (the receipt gives the full path for wf_6ab2f535-8d4 only).

## Outside challenge (red-team) of this answer

UNCHECKED (given by the coordinator): it ran in this session through the devils-advocate tool (session id de33f795-1b2d-41c8-af20-41c9f6c79b6e, two viewpoints). I did not open that session or its output. The record itself never mentions a red-team run; the round 2 receipt (section 6) lists "Whether jx-logic-red-teaming-ideas ran" as NOT CONFIRMED. What the coordinator gave as its strongest points, and what the files confirm:

- (a) The evidence for gaps 1 to 3 rested on one note whose run logs had not been opened. Answered by counting the Task 0 run journal (R/test-2.txt) and by the round 2 checker's count of the other two (receipt section 4b). Confirmed by the files: test-2.txt and the receipt hold those counts. Still open: the other two counts are not yet saved in the record (C27).
- (b) Five papers were read by abstract only. Confirmed still true: C26 and the record's "Final status" line say the full texts (S16 to S20, S22) were saved but not read past the abstracts; the Google case study S10 was also abstract only. Fix (the record's own, C26): read each full text and quote methods and limits before any claim leans on it.
- (c) General guidance applied to this system is reasoning. Confirmed in the files: the record now labels these as INFERENCE (C4, C15, C17, C19, C21, C23, C25).

## Left open, with fixes

- Gap 1 wording and the 4000-line cap (above). Fix: reword and add the cap.
- Gap 3 per-finding text not read in workflow.js. Fix: read and quote it.
- Receipt wording fixes for C6, C7, C10, C20, C21, C24, C25, C27 and the final status line are not yet applied; any record edit needs the script check and one last fresh check (handoff "Next Steps" item 1). The script check fails on source S15 only because the plan it cites was edited later (handoff "What Was Done"; I did not run the script).
- The order of the gaps: no source sets it. Fix: Jackson decides, through jx-query.
