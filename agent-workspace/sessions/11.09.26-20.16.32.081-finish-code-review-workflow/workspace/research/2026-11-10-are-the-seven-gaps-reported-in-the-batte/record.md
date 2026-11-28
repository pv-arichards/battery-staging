# Research record
QUESTION: Are the seven gaps reported in the Battery review train supported by sources: do the Anthropic quotes exist on their pages, what do sources beyond Anthropic say an AI-assisted code review pipeline needs, and is there a sourced basis for ordering the gaps?
SUCCESS: Each Anthropic quote matched word for word to a freshly saved page; quoted primary sources beyond Anthropic (official engineering guidance and peer-reviewed or archived papers) on review size, independent verification, model judges and human calibration, including sources that counter the gaps; the ordering replaced by facts from local files or marked as inference
STARTED: 2026-11-10T17:42:45

## Plan
Mode: Thorough plus Verify, run in the main agent (no jx-researcher helper exists on disk; searched ~/.claude/agents and battery-harness/.claude/agents).
Decision it informs: which gaps in the review train are backed by sources before any becomes a plan.
Subquestions: (a) do the Anthropic quotes used exist on their pages; (b) what do sources beyond Anthropic say about review size, checking findings, model judges and human checks, including sources against the gaps; (c) is there a sourced basis for the order of the seven gaps.
Rival answer: the gaps are the agent's opinion and sources point the other way. Check: one counter-source search per gap group.
Cap: 2 rounds, about 15 tool calls. Stop on a dry round.
Final status: (a) answered; (b) answered from abstracts and official pages; full texts of the five papers were saved in round 2 (S16 to S20) but not read past the abstracts; (c) answered as a grouping by fact, no source ranks the gaps.
Plan change (round 2, after the checker's first receipt checks/2026-11-10-review-train-gaps-research-check.md): added the guide text from the installed program (S24), the run log counts (S25), the tree-shake sheet (S26), two sources that are about multi-agent AI review pipelines (S21 to S23), and two new counter-searches. Before round 2 no source opened was about a multi-helper AI review pipeline.

## Search log
(one line per search: query | date | opened | blocked | stopped)
- reopen of earlier record 2026-11-10-what-does-anthropic-s-official-guidance- (lead) | 2026-11-10 | S1, S2 saved again; fingerprints equal the earlier copies | none | -
- Google eng-practices review pages (known official address) | 2026-11-10 | S3, S4, S11 | none | -
- "Modern Code Review: A Case Study at Google" Sadowski ICSE SEIP 2018 pdf | 2026-11-10 | S10 (publication page, abstract only; says nothing on the gaps, not quoted) | none | -
- LLM-as-a-judge reliability bias human agreement paper arXiv self-preference position bias evaluation | 2026-11-10 | S6, S7 (abstract pages only) | none | -
- automated code review LLM empirical study industry usefulness false positives arXiv 2024 2025 | 2026-11-10 | S8, S9 (abstract pages only) | none | -
- Huang et al. arXiv 2310.01798 (address from HANDOFF.md rule 6) | 2026-11-10 | S5 (abstract page only) | none | -
- (counter-search) evidence against the gaps: looked in S1, S3, S4, S6, S9 for text that weakens them | 2026-11-10 | found Q2, Q9, Q10, Q14, Q17 | none | dry after these
- Anthropic workflow guide text "Scale to what the user asked for" as a file on disk (grep of ~/.claude/skills, ~/.claude/plugins, Application Support/Claude) | 2026-11-10 | found only inside the cap-root note S12 and a side-session note | none | stopped: the guide is a built-in skill with no file found
- (counter-search, new) multi-agent LLM code review pipeline verification agent filters findings precision empirical evaluation | 2026-11-10 | S21, S22 (paper: abstract read, full text saved and skimmed by keyword), S23 (official doc page, top section read) | vendor blogs not saved (not primary) | -
- (counter-search, new) LLM judge verifying LLM-generated findings same model family agreement bias self-preference code review does not improve | 2026-11-10 | none saved: results were about other fields (RAG, forensics), no code review study found; leads only | none | dry round, stopped
- installed Claude Code program file for the workflow guide sentence (place named by the checker) | 2026-11-10 | S24 (extract written by a command to test-1.txt) | none | -
- run journal wf_6ab2f535-8d4 and the three review.json files | 2026-11-10 | S25 (counts written by a command to test-2.txt) | journals of the other two runs not located | -

## Quotes
Q1 S1 "Test to ensure reliability first, then scale."
Q2 S1 "More questions with slightly lower signal automated grading is better than fewer questions with high-quality human hand-graded evals."
Q3 S1 "so that it reasons before it produces an evaluation score"
Q4 S2 "Requires calibration with human graders for accuracy"
Q5 S2 "Because model outputs vary between runs, we run multiple trials to produce more consistent results."
Q6 S2 "a known working output that passes all graders"
Q7 S3 "reviewers have discretion to reject your change outright for the sole reason of it being too large"
Q8 S3 "100 lines is usually a reasonable size for a CL, and 1000 lines is usually too large"
Q9 S3 "The CL is not so small that its implications are difficult to understand."
Q10 S4 "Reviewers should not require the author to polish every tiny piece of a CL before granting approval."
Q11 S11 "a human must ensure that tests are valid"
Q12 S5 "LLMs struggle to self-correct their responses without external feedback, and at times, their performance even degrades after self-correction"
Q13 S6 "including position, verbosity, and self-enhancement biases, as well as limited reasoning ability"
Q14 S6 "achieving over 80% agreement, the same level of agreement between humans"
Q15 S7 "position bias is not due to random chance and varies significantly across judges and tasks"
Q16 S8 "concerns (e.g., false positives and trust issues) in using LLMs"
Q17 S9 "hybrid techniques of LLM and static analysis eliminate 94-98% of false positives with high recall"
Q18 S12 "All BLOCKED at maxAgents 40 in round 1, 0 fixes"
Q19 S12 "31 of 40 refute; folder-plan run: 30 of 40 refute"
Q20 S12 "So findings the cap stopped are reported as helper failures."
Q21 S12 "Scale to what the user asked for."
Q22 S12 "1,088,246 + 1,111,893 helper tokens for the last two"
Q23 S13 "Trial of the train (set 2 first) | not run"
Q24 S13 "For the done list gap, the answer is yes."
Q25 S13 "work is not split small before review"
Q26 S14 "a bigger cap goes to Jackson first, through jx-query, with its cost"
Q27 S14 "his done-criteria, one per line, each from his words or an approved spec"
Q28 S15 "stage D dropped (replaces"
Q29 S12 "fixers that ran: 0 and 0"
Q30 S24 "Scale to what the user asked for."
Q31 S24 "a few finders, single-vote verify"
Q32 S24 "When unsure, lean toward thoroughness for research/review/audit requests and toward brevity for quick checks."
Q33 S25 "'refute': 31, 'join': 1, 'root': 1} total 40"
Q34 S25 "06-train-review-task0 | runId 2026-11-10-task0-plan-r1 | verdict BLOCKED"
Q35 S26 "about 14,000 to 21,000 tokens per helper on average in report-only runs"
Q36 S23 "A verification step checks findings against the code before they're reported."
Q37 S23 "A review never approves or blocks the pull request, so the decision to merge stays with your team."
Q38 S21 "it was killed only by a single empirical test, motivating the mandatory empirical gate"
Q39 S21 "cross-family review can catch correlated blind spots that same-family review misses"
Q40 S21 "No vulnerability was discovered autonomously"
Q41 S3 "There are no hard and fast rules about how large is"
Q42 S3 "it’s better to err on the side of writing CLs that are too small"

## Claims
C1 FACT [Q1, Q2, Q3, Q4, Q5, Q6]: The six Anthropic quotes Q1 to Q6 are on the two pages word for word in copies saved 2026-11-10; the pages have the same fingerprints as the S1 and S2 copies in the earlier record.
C2 FACT [Q18, Q19, Q29, Q25, Q33, Q34]: Gap 1 and gap 2: all three runs were blocked at the 40-helper cap with 0 fixes (cap-root note). The note gives double-checker counts for two of them (31 of 40 and 30 of 40) and says no fix helper ran in either. The Task 0 run's own journal, counted by a command this session, shows 31 of 40 started calls were double-checks, 1 was a cause search and none was a fix. The state file says work is not split small before review.
C3 FACT [Q7, Q8, Q41]: Google's public guide for human authors of code changes says reviewers may reject a change for being too large, and gives 100 lines as usually reasonable and 1000 as usually too large, while saying there are no hard and fast rules.
C4 INFERENCE [Q7, Q8]: Applying Google's size advice for human changes to an AI review pipeline is the agent's reasoning; the guide does not speak about AI review.
C5 FACT [Q9, Q42]: The same guide says a change should not be so small that its effect is hard to understand, and also that it is better to err on the side of too small. It sets no floor in lines.
C6 FACT [Q30, Q31, Q32]: The workflow guide text inside the installed Claude Code program says to scale to what the user asked for, gives a few finders with single-vote verify for a find-any-bugs request, and says when unsure to lean toward thoroughness for research, review and audit requests. The extract was written to test-1.txt by a command; it shows that file's bytes on this Mac, not a published page.
C7 INFERENCE [Q32, Q36]: The guide's lean toward thoroughness for review and audit, and Anthropic's own product checking findings before reporting, cut against the earlier wording of gap 1 and gap 2 (fewer checks, fix before checking). What the sources leave standing is narrower: a run sized for a thorough check did not fit its 40-call cap.
C8 FACT [Q17, Q16]: A study at Tencent on alarms from a static analysis tool reports that LLM filtering in hybrid with static analysis removed 94 to 98 percent of false positives with high recall; a field study at WirelessCar names false positives and trust as concerns with LLM code review. Abstracts only. Neither tests a second AI check on AI review findings.
C9 FACT [Q36, Q37]: Anthropic's Code Review doc page describes a multi-agent review where a verification step checks findings against the code before they are reported, and says a review never approves or blocks the pull request. Top section of the page read.
C10 FACT [Q38, Q39, Q40]: A 2026 arXiv paper on a multi-agent adversarial review pipeline reports that a false finding endorsed by all its reviewers was killed only by an empirical test, which led to a mandatory empirical gate; it says cross-family review can catch blind spots same-family review misses; and it says no vulnerability was found autonomously. Abstract read; one author's retrospective case study; not checked for peer review.
C11 FACT [Q20]: Gap 3 (a false reason on stop) is stated in the cap-root note: findings the cap stopped are reported as helper failures.
C12 FACT [Q23, Q1, Q6]: Gap 4: the state file lists the trial as not run; Anthropic says to test a model grader for reliability first and describes a known working output that passes all graders.
C13 FACT [Q12]: A paper on arXiv (its comment field says ICLR 2024) reports that, in reasoning tasks, models struggle to correct their own answers without outside feedback and sometimes get worse. Abstract only; the page does not show whether it was peer-reviewed.
C14 FACT [Q4, Q28, Q13, Q15]: Gap 5: Anthropic's page lists "Requires calibration with human graders for accuracy" as a weakness of model graders; the plan records that stage D (Jackson's check of the grader's verdicts) was dropped, by his own pick; two papers report biases in model judges (abstracts only).
C15 INFERENCE [Q11]: Google's sentence that a human must ensure tests are valid is about human review of test code; using it for the model grader is an analogy by the agent.
C16 FACT [Q14, Q2]: A paper reports that strong LLM judges like GPT-4 matched human preferences over 80 percent of the time on chat-assistant answers, the same level as humans with each other (abstract only); Anthropic prefers more automated questions over fewer hand-graded ones.
C17 INFERENCE [Q14, Q2]: That the human check could be a small calibration sample is the agent's reasoning from C16; no source opened says so for this pipeline.
C18 FACT [Q24, Q27]: Gap 6: the state file records his yes to closing the done-list gap; the train skill has the agent write the done-criteria.
C19 INFERENCE []: Station 3 of the train skill was read and no approval step for the done-criteria was found; this is an absence in a file read this session, not a quoted statement.
C20 FACT [Q26, Q35, Q22]: Gap 7: the train skill sends a bigger cap to him with its cost; the tree-shake sheet states about 14,000 to 21,000 tokens per helper in report-only runs; the cap-root note records 1,088,246 and 1,111,893 helper tokens for the last two runs at the 40-helper cap.
C21 INFERENCE [Q35, Q22]: So a cost figure exists in the sheet, and the measured runs cost more than 40 times its upper figure would give (840,000); whether a cost is shown to him before a standard-cap run was not found in either skill file read this session.
C22 FACT [Q10]: Google's guide says reviewers should not require authors to polish every tiny piece before approval.
C23 INFERENCE [Q10]: Whether C22 bears on a train that checks every finding before any fix is the agent's reasoning.
C24 FACT [Q18, Q33, Q34, Q20, Q23, Q24, Q28]: Grouping by fact in place of the earlier ranking: gaps 1 to 3 were observed in real runs (cap-root note, run journal, review results); gap 4 is not run and gap 6 is not built (state file); gap 5's check was dropped by Jackson's pick (plan).
C25 INFERENCE []: Gap 7 rests on C21 and is not established as fact. No source opened ranks the seven gaps; any order inside the groups is the agent's reasoning.
C26 UNKNOWN []: What the full texts of the papers say beyond their abstracts. The full texts are saved (S16 to S20, S22) but were not read past the abstract; S22 was only searched by keyword. Fix: read each full text and quote the methods and limits before any claim leans on them.
C27 UNKNOWN []: The double-checker counts for the third blocked run (locked-settings plan) and the journals of the folder-plan run; only the Task 0 journal was located and counted this session.
