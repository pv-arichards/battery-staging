# Check: drafts/ledger-2026-11-02.md, round 1, semantic (2026-11-02)

Auditor: independent. No file edited except this receipt. Fail closed.

## What I opened and did not open

Opened in full:
- drafts/ledger-2026-11-02.md (123 lines)
- drafts/engineer-direction-record.md (203 lines)
- drafts/questionnaire-answers-2026-11-02.md (225 lines)
- GLOSSARY.md (9 lines)
- All 10 files in scratchpad db/texts (D1-D9, pride)
- All 152 files in scratchpad db/answers. A script compared mark and note for every item against the answers file: 0 differences, no extra or missing ids. Counts: Like 117, Unsure 26, Dislike 9. Dislike ids match 1b.
- checks/2026-11-02-ledger-check.md (the earlier receipt), read so I would not repeat its fixed items.

Scripted: every quote in S01-S48 is a verbatim substring of the record line it cites. All 48 R-numbers are correct. The quote column is clean.

Not opened or not verifiable:
- The ranking JSON. db/ has only answers/ and texts/. 1b's ranking is checked only against the answers file and record R198; both agree. Not checked against raw data.
- The other files in drafts/ (questionnaire parts, role maps, example project, process-diagnosis). Not needed for the checks.
- The artifact page itself.

Not reported (known): the stale GLOSSARY.md "Military-related" entry.

## Count

39 findings (2 high, 17 med, 20 low)

## Findings

### HIGH

**H1. Table 1 omits "no this is fine".** Record R115 is his exact words. Section 2 (line 84, R117) and Section 3 Closed (line 98) both depend on it, but no S row holds it.
Fix: add a row between S17 and S18 (call it S17a so the S numbers do not shift): `| S17a | 2026-11-02 | "no this is fine" | STATED | Answer to the hardware-boundary question | R115. Reply to my question whether "not hardware" includes software close to hardware or only physical hardware. His meaning per S29: "your guess was wrong to think i would not be interested". |`

**H2. Section 2 line 86 repeats the audit claim the record corrected.** Ledger: "Questionnaire built, sections A to D, drafted and audited by agents." R131: "Section D was drafted by one agent and has not been audited"; B's and C's last edits were not re-audited; "(Corrected 2026-11-02: an earlier version of this line overstated the checking.)"
Fix: replace with "Questionnaire built, sections A to D. A, B, C each drafted by one agent and audited twice by a different agent; B's and C's last edits not re-audited; D drafted only, not audited. Later rebuilt as a web page (R152)."

### MED

**M1. Table 1 omits R150.** His words: "The question here is multiple choice. So what you gave me is a document. So this is still not what I want your rejected." It is a stated format preference and a rejection, not a bare command, so the header exclusion ("Make this a questionnaire.") does not cover it.
Fix: add a row after S19: `| S19a | 2026-11-02 | "The question here is multiple choice. So what you gave me is a document. So this is still not what I want your rejected." | STATED | Questionnaire format | R150. Wants multiple choice, rejects the document. |`

**M2. Section 2 never records R152 and R156-158, and the R127 row is stale.** Line 85 says "Format (markdown, Like/Unsure/Dislike) was my pick." R150-152 show he rejected that format and the page that replaced it "was my pick" and "he did not choose". R156-158 say the first ranking picks were lost and redone.
Fix: add rows. `MY-READING | He wants multiple choice, not a document. Rebuilt as a page with Like/Unsure/Dislike buttons; the page was my pick, not his (R152) | S19a | R152`. `MY-READING | Ranking picks were lost to a page bug and redone; fix tested on a mock store, not the live page (R157) | 1b | R156-158`. Append to line 85: "UPDATE: he rejected the markdown format (R150)."

**M3. S17 is labeled CONFLICT as if it meant hardware generally, but its antecedent is unstated.** S17 (line 27): "So that lets you know, as far as hardware, that that is not the direction that I want to go." It directly follows the military-aircraft and government rows (R95, R101). "That" may mean military aircraft and defense systems. R145 and D6 show the narrower reading is live. The ledger presents the broad reading as fact.
Fix: append to the S17 Note: "'that' may refer back to S15 (military aircraft, defense systems); whether S17 meant hardware generally is not stated (MY-READING)."

**M4. S30 is over-read in four places.** His words (D7): "i dont care about enriching gov resources that further the military indus complex or any entities engaged in doing damage to the world". Neither "moral" nor "exclude" nor "wider" appears. "dont care about" could mean indifferent or will not do.
- Line 40 Topic "his definition". D7 asked what military related includes and does not include. He gave no list.
- Line 40 Note "Criterion is moral".
- Line 81 "wider and moral".
- Line 106 "S30 excludes work that feeds the military".
Fix: line 40 Topic "Military-related, his answer to what it includes". Note: "R173. MY-READING: a criterion about what an entity does. 'dont care about' may mean indifferent or will not do; not confirmed. No include/exclude list given. Extends S15 (MY-READING)." Line 81: "S30 is his answer to D7; it names a broader group (entities doing damage to the world). It does not contradict S15." Line 106: "S30 (read as an exclusion, MY-READING) would rule out work that feeds the military."

**M5. S32 and Section 3 "Q1 event" equate "I ask you to do something daily" with the S07 activity.** S32: "everyday i ask you to do something. literally every single day". S07's activity is "trying to figure out how to make you better". The Note says "Says it happens daily". Line 109: "S32 says daily". He did not say the daily "something" is the S07 activity.
Fix: S32 Note: "Says he asks the assistant to do something every day. Does not say each day involves the S07 activity (making the assistant better). Still no single concrete instance." Line 109 the same wording.

**M6. Two Table 1 notes are stale against rows added later.**
- S05 (line 15): "'Proud' undefined (R88)". S33 defines it.
- S23 (line 33): "No resolution." Section 3 line 97 and S28 close it.
Fix: S05: "'Proud' defined later in S33." S23: "Later words S28, S29 resolve it; see section 3."

**M7. S13 Topic "Don't 2 (aviation)" overstates "boring".** He said "Aircraft are boring. Aviation is boring to me." That is a disinterest. S31 later says "i will do it if it furthers my other goals so it depends". "Don't N" is the assistant's heading (R74-76), not his word.
Fix: Topic "Dislike: aviation (boring)". Note: add "Heading 'Don't 2' is the assistant's, not his."

**M8. Section 3 omits the open Decision 1, B (kind of place).** R64: "B ... was neither chosen nor rejected: still open, not dropped." Only Section 2 carries it. S33 gives his pride criterion for places but no choice.
Fix: add under Still open: "Decision 1, B (kind of place): not chosen, not rejected (S09, R64). S33 gives his criterion for places he is proud of; no choice made."

**M9. "Reliable" is defined by S26 but not shown as closed.** Section 2 line 78 (R72) lists "reliable" as unresolved and has no UPDATE. Section 3 lists nothing about it. S26 is his answer to D3 ("reliable" and "trusted").
Fix: add to Closed: '"Reliable" and "trusted" (R72): S26 gives his definition (D3).' Append to line 78: "UPDATE: 'reliable' defined by S26; 'other things' open; 'retraining' partly closed (S25); 'bottleneck' open (S27)."

**M10. Conflicts list includes a pair that is not a conflict, and attributes assistant wording to him.** Line 121: "S16 vs S19 (government: 'not ruled out' vs one example of many)". S16 and S19 do not contradict; S19 explains S16 (the S16 Note already says "Qualified by S19"). "Not ruled out" is the assistant's wording (R103), not his.
Fix: delete the line, or reword: "S16 and S19 are not in conflict. S19 says government is one example of many. See Still open."

**M11. Section 3 omits conflicts between his own marks and notes on the same activity.** All are in the raw data.
- A34 Like (be on call) against C1-01 Unsure ("no one WANTS to be on call but if thats the job then thats the job").
- A37 Like (respond to security incidents) and P25 Like (incident response) against C1-12 Unsure ("if i must").
- A41 Like (build a customer demo) and A42 note "i dont mind demos" against C1-08 Unsure ("if i must").
- A21 Unsure with a "wouldnt be excited" note (keep the request routing working) against P22 Like (same task, no note).
- A9 Dislike (fraud models) against P11 Unsure ("sure but not excited"). A10 Dislike (harmful content) against P12 Unsure (same note).
- A42 Unsure against P17 Like (helping a customer's team get an AI product working).
Fix: add under Conflicts: "Same activity, different marks (item wording is mine): A34 vs C1-01; A37 and P25 vs C1-12; A41 and A42 note vs C1-08; A21 vs P22; A9 vs P11; A10 vs P12; A42 vs P17. Not resolved."

**M12. Section 2 line 84 (R117) drops the clause that his words contradict.** R117: "'no' = it does not include hardware-adjacent software, 'this is fine' = that software is acceptable; only physical hardware is out." The ledger text omits "only physical hardware is out". S28 and S29 contradict that clause: he wants hardware.
Fix: append: 'The clause "only physical hardware is out" is CONTRADICTED by S28 and S29 (he wants to work with hardware). The clause "hardware-adjacent software is acceptable" is not contradicted.'

**M13. "Hardware-adjacent software: only A14 and A15 speak to it" (line 114) is wrong.** The raw statements show others:
- B1.2: "software only ... robots ... [HW-ADJ-unconfirmed]", Like.
- B1.24: "[HW-ADJ-unconfirmed]", Like.
- A13 (GPU use tooling), A16 (3D sensor simulation) and C1-22 (make AI models run faster), all Like.
Fix: "Hardware-adjacent software: A14 Unsure (note S41), A15 Dislike, A13, A16, C1-22 Like; B1.2 and B1.24 Like (both tagged HW-ADJ-unconfirmed in the item text). Marks are mixed."

**M14. S28 contradicts S17 but is labeled STATED, while the header says CONFLICT names the other row.** S23 is CONFLICT for the same pair. Line 38 Note: "Contradicts S17".
Fix: relabel S28 as CONFLICT with the Note "Contradicts S17", or add to the header: "later rows that contradict an earlier row say so in the Note; CONFLICT stays on the earlier pair."

**M15. Header (lines 3 and 5) does not match the table, and the labels are undefined.**
- Line 3: "Table 1 holds his words only". Only the quote column does. Label, Topic and Note are assistant-written, and some Notes carry readings (S05, S08, S09, S30, S32) without a tag.
- Line 5 names STATED, EXAMPLE, KNOWN-SO-FAR and CONFLICT but defines only DECISION. KNOWN-SO-FAR is used once (S12).
Fix: line 3: 'The "His exact words" column holds only his words, copied verbatim. Label, Topic and Note are mine; a Note that is a reading is tagged MY-READING.' Line 5: add one-line definitions of all five labels, or retire KNOWN-SO-FAR and label S12 STATED.

**M16. Section 2 line 83 (R109) states S31 against the aviation clause as if S31 were about aviation.** S31 Note (line 41) says "aviation is not named". Line 83 says "S31 says 'it depends'" in reply to the aviation clause. Line 83 also does not say that the role-map section H (hardware plus AI) low-priority clause is overturned by S28, S20 and S23. Only "the hardware clause" is named.
Fix: "The clause 'role-map section H (hardware plus AI) low priority' is overturned by S28, S20 and S23 (MY-READING). The clause 'section I (aviation standards) low priority' is not contradicted; S31 is about transportation and says 'it depends'; aviation is not named."

**M17. "My other goals" (S31) is an undefined term not on the open list.** D8: "i will do it if it furthers my other goals so it depends". It has the same shape as the open "other things".
Fix: add under Still open: '"My other goals" (S31): undefined. What goals would make him take transportation or aviation work is not stated.'

### LOW

**L1.** R143 questions to the assistant are not in Table 1: "Am I not providing enough structure? ... Why does it feel like you are dotting everywhere around the actual main job here?" S37-S39 (questions to me) are included, so the standard is inconsistent. S19's "You are not approaching this correctly at all." is also not noted as process feedback. Fix: append to the S22 Note: 'Same message also asks, unanswered in the record: "Am I not providing enough structure?", "Are you not invoking the right skills, or do I need to?", "Why does it feel like you are dotting everywhere around the actual main job here?"' Append to the S19 Note: "Also a process complaint."

**L2.** The heading "His statements, in order" is not true. S19 (R125) comes before S18 (R135). In R143 the S23 sentence comes before the S22 sentence. S45-S48 (R188-191) come after S44 (R195). Fix: heading "His statements, grouped by source (record order within each group, except as noted)", or reorder.

**L3.** Line 111 cites "(R25)" for the UI-silence question. Record R25 is "What makes a company one he is proud of?". The UI question is R26. Fix: "(R26)".

**L4.** S03 Topic "Likes (his question)" files a question under Likes. He wrote "how do you translate..." with no "I like". "Likes" is the record's heading, not his word. Fix: Topic "His question (record files it under Likes)".

**L5.** Unmarked assistant readings in Notes: S05 "Place (B) neither chosen nor rejected", S09 "B not chosen, not rejected", S08 "Widens S06", S07 "A repeating activity". "Not rejected" and "widens" are readings (R64, R56 are MY-READING in Section 2). Fix: tag each "(MY-READING)" or cross-reference Section 2.

**L6.** S41 Note: "'cap feather' is not clear to me" is an assistant remark in a Table 1 row. It may be the idiom "feather in one's cap" (an accomplishment). I cannot source that; it is a guess. Fix: Note: '"cap feather" unclear; MY-GUESS: may mean a feather in the cap, an accomplishment; ask him.'

**L7.** S42 and S44 Topics hide which areas and conditions. S42 covers B1.4 freight, B1.5 logistics, B1.14 insurance, B1.18 health care, B1.20 government, B1.21 courts, B1.22 emergencies. S44 covers C1-08 demos, C1-09 stakeholders, C1-10 guidance, C1-11 escalation, C1-12 live incidents, C1-13 code review. Fix: list the areas and conditions in the Note.

**L8.** Section 2 line 73 (R31-36) is not an interpretation of him, so neither MY-READING nor MY-GUESS fits. The quote "None of their output is audited" cuts "by a second agent yet" (R31). Fix: quote in full ("None of their output is audited by a second agent yet") and add a third assistant label (MY-NOTE: method or research note, not about him), or state the mismatch.

**L9.** Two different questions are both called "Q1": the refuse-work question (R17, Section 2 line 70) and the hours-passed question (R46, line 71). Fix: "Q1 (refuse work)" and "Q1 (hours passed)".

**L10.** 1b does not say the ranking was lost to a bug and redone (R156-158; answers file line 3: "Ranking of C3 was redone after the bug fix"). Fix: add to the ranking bullet: "Redone after a page bug lost the first picks (R156-158); current order read from the page store (R203)."

**L11.** The Government open item (line 106) omits that he states an interest in government itself: S16 "doesn't mean that I'm not interested in government itself", S19 "what about the government I like". Fix: "He states interest in government (S16, S19) but not what; no stated wish to work in it."

**L12.** S29's "your guess" and "not be interested" have no stated referent. Candidates: the R109 reading (hardware is not his direction) or the R117 reading (hardware-adjacent software is fine, only physical hardware out). "Not interested" in what is also unstated. Section 3 Closed (line 98) says "S29 says the guess he would not be interested was wrong" without naming it. Fix: add "which guess, and interest in hardware generally or in hardware-adjacent software, is not named; S28 supports hardware generally."

**L13.** The line 113 bullet "Dislike marks with no note" lists only A15 and B1.23. Five other Dislike marks also have no note (A50, C1-04, C1-23, C2-07, C2-08). "It may be the S30 criterion" is an untagged guess. Fix: reword "Dislike marks with no note that sit against a stated interest or have no stated reason: A15, B1.23 (A50, C1-23, C2-07, C2-08 are management items; C1-04 has no stated reason). MY-GUESS: B1.23 may reflect S30; not stated."

**L14.** S18 and S21 are the same kind of statement (a project he wants to build). S18 is labeled EXAMPLE ("for instance") and S21 STATED. Fix: label S21 EXAMPLE, or add to S21: "no 'for instance' wording; offered as a second idea."

**L15.** S28 carries two facts that the ledger does not surface: "i work in software" and "im in school for AI/ML". Both bear on the open item at line 111 (his current work). Fix: S28 Note: "States he works in software and is in school for AI/ML (current situation)." Line 111: "S28 states he works in software; whether the silence about UI means 'don't' is still not stated."

**L16.** Under "Conflicts" (line 122), "S09 vs S10 to S12: not a conflict". A non-conflict listed under that heading can be misread. Fix: delete it (Decision 2 is already under Still open).

**L17.** Aviation bullet (line 112) uses B1.4 as if it spoke to aircraft. B1.4's text is "move goods by road, rail or ship [EXCLUDES military/aircraft]". It speaks to transportation only. Fix: add "B1.4's wording excludes aircraft, so it speaks to transportation, not aviation. D8 'morality block' against B1.4 'sure but ... wouldnt be excited' is also a mild tension, unresolved."

**L18.** The instruction at R146 ("figure out why the process has no common thread, fix it, then return") and the questions in R143 have no entry in Section 3. This was in the previous receipt as UNVERIFIED and is still untracked. Fix: add under Still open: "Process complaint S22 and the R146 instruction: status not tracked here; see process-diagnosis-2026-11-02.md (not verified by this check)."

**L19.** S01-S04 Date "2026-11-02 (pasted draft)": the record does not say when the draft was written, only that he pasted it (R5). Fix: "2026-11-02 (pasted; draft date not recorded)".

**L20.** The Closed/Partly-closed text on "retraining" (line 102) says "model versus agent is not stated". S26 says "agents" about what should become more reliable, and S25 says "training you". Neither names a model, an agent or a fine-tune. Fix: add "S26 uses 'agents'; neither S25 nor S26 says retraining a model, tuning an agent or prompting."

## What I ran (checks 1-7)

- 1: row-by-row label, topic and note read, 48 of 48.
- 2: whole-record read, all of Jackson's lines listed.
  - Not represented, substantive: R115 (H1), R150 (M1), R143 questions (L1).
  - Not represented, not substantive: R121 "Make this a questionnaire." (command), R156 "done but What you would not give up malfunctioned" (bug report, see L10), R161 "done. tldr" (command).
- 3: all 29 non-empty notes on items and all 10 written answers (D1-D9, pride) are represented. Grouped notes check out.
- 4: Section 2, 23 rows read. Findings H2, M2, M4, M9, M12, M16, L8, L9.
- 5: Section 3 lists. Findings M8, M9, M10, M11, M13, M17, L3, L11, L12, L13, L16, L17, L18, L20.
- 6: internal consistency. Findings M6, M14, M15, L2. Section 1b agrees with the answers file: counts, Dislike ids, and ranking.
- 7: misleading wording. Findings M3, M4, M5, M7, L4, L5.
