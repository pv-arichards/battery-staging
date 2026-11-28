# Ledger round 2, semantic audit receipt (2026-11-02)

## What I opened
- drafts/ledger-2026-11-02.md (all 131 lines)
- drafts/engineer-direction-record.md (all 209 lines)
- drafts/questionnaire-answers-2026-11-02.md (all 226 lines)
- GLOSSARY.md (all 10 lines)
- drafts/process-map-2026-11-02.md and drafts/process-diagnosis-2026-11-02.md (all lines)
- Raw store: all 152 files in db/answers/*.json and all 11 files in db/texts/*.json, parsed in full by script. Marks (117/26/9), every non-empty note, all nine Dislike IDs and all 11 written answers match the answers file exactly. The 1b ranking order matches the supplied r0..r7 values.
- Script checks: every quote in "His exact words" (S01-S51) is a verbatim substring of the record, and S24-S48 also match the store; every R line cited in Table 1 and Section 2 was printed and matches its content.
- drafts/example-project-anti-stagnation-2026-11-02.md: first 3000 of 4596 bytes only (enough to see the header saying the paste was written in another chat by another assistant).

## What I did not open
- Anything in checks/ except `ls` of the folder names (no file contents read).
- jackson-questionnaire-2026-11-02.md, the role maps, the interview-me and grilling skills (not in scope). Process-diagnosis claims about those files are unverified by me.
- The ranking store file itself (I used the value supplied in the brief).

## 38 findings (1 high, 7 med, 30 low)
Line numbers are ledger lines unless marked.

### HIGH
F1. GLOSSARY.md 7-9, "Military-related". The glossary rule (line 3) says a term appears only after he has defined it himself. The entry opens with the assistant's definition "Military aircraft and defense systems" (his S15 words answered where the line sits; ledger 84, 109 and 94 say boundaries beyond S15 are open and D7 gives no include list). It states "It does not cover government itself" as fact; that is the assistant's reading (record R103 note, ledger 85, MY-READING) of S16, a double negative, and sits against S30 ("enriching gov resources that further the military indus complex"). It says S30 is "in his own words on what it includes"; ledger 40 says "No include or exclude list given".
Fix: replace the entry with: "**Military-related**: Not yet defined by him. His words: 'military aircraft. Defense systems, none of that is interesting to me whatsoever.' When asked what it includes and does not include: 'i dont care about enriching gov resources that further the military indus complex or any entities engaged in doing damage to the world'. He has not listed which employers or kinds of work count. On government he said: 'But that doesn't mean that I'm not interested in government itself.'" Delete "It does not cover government itself" and delete the "_Avoid_" line.

### MED
F2. Line 3 (header, left-out list). R206 is his exact words ("find all the fixes iteratively and exhaustively and not some each rounf") and is neither a row nor in the left-out list.
Fix: append to the left-out sentence: ", and R206 ('find all the fixes iteratively and exhaustively and not some each rounf'), a standing process instruction, not a statement about himself."

F3. Line 102 (Section 3, Closed, hardware). It lists S17 vs S23 as closed and says "S28 and S29 say he is interested and my guess was wrong". S29 does not name the guess or hardware (ledger 39 and 107 say so). S28 is exploratory ("i want to look ahead to see how i can blend ai with software and hardware engineering"). He never said S17 is withdrawn. Line 107 puts the same S29 in Partly closed. Closed overclaims.
Fix line 102 to: "Hardware, S17 vs S23: S28 says 'i want to look ahead to see how i can blend ai with software and hardware engineering'. S29 says an unnamed guess of mine was wrong 'to think i would not be interested'. He did not say S17 is withdrawn. MY-READING: S17 is superseded by S28. Move to Partly closed."

F4. Lines 27, 38, 86, 87 (S17, S28 notes; Section 2 R109 and R117 entries) say "CONTRADICTED by S28 and S29". S29 refers to the S49 reply, names no guess, and cannot contradict the R109 clause "hardware is not his direction" or the R117 clause "only physical hardware is out" by itself (ledger 39, 107).
Fix: replace "S28 and S29" with "S28 (S29 is consistent but does not name the guess)" in all four places.

F5. Lines 41, 82, 120 (S31 and the aviation/transportation items). The store's D8 question is "What does \"aviation\" include for you here?". The ledger never records that he was asked about aviation and answered with the word "transportation", and says "aviation is not named" as if D8 were off-topic. It also states "Gives a moral reason" without tagging that the antecedent of "its" in "its more a morality block than anything" is not stated.
Fix S31 Note: "R174. Answer to the question 'What does aviation include for you here?' (D8). He wrote 'transportation' and did not use the word aviation. MY-READING: 'its more a morality block' refers to his disinterest in transportation; 'its' is not defined. 'depends' on 'my other goals' (undefined). Adds to S13." Add the same question to lines 82 and 120.

F6. Lines 43, 103, 113 (S33, Section 3 Closed "proud", Decision 1 B). S33 reads "meaning those that do not make life for people and the earth better. instead they use resources to make it worse to benefit the few". It describes the kind of entity that does not make him proud; "those" is not named. He did not state what makes a company one he is proud of (R25 question). The ledger says "Defines 'proud'" (43), "S33 gives his criterion" as Closed (103), and "his criterion for places he is proud of" (113).
Fix S33 Topic: "Describes what does not make him proud (S05)". Note: "R176. 'those' is not named in the saved answer; MY-READING: companies that do not make him proud. He did not say what makes a company one he is proud of." Move line 103 to Partly closed with "the positive criterion is not stated". Line 113: "S33 describes the kind of place that does not make him proud".

F7. GLOSSARY.md (whole entry) vs process-map line 47 and process-diagnosis line 48: both say the glossary takes only DECISION entries. The entry rests on S14, S15, S30 (all STATED). Ledger 94 calls the glossary entry MY-READING but does not flag the rule break.
Fix: either remove the glossary entry until he gives an explicit yes, or add to ledger line 94: "Exception to the process-map rule that the glossary takes only DECISION entries; kept because every claim in it is a direct quote of his."

F8. Line 93 (Section 2, R145 entry). The record calls it "Likely reading, NOT confirmed"; the ledger labels it MY-GUESS, but a guess is defined as one offered to him (header 5). It also says the second half is "CONFIRMED by S28, S29"; S29 does not name the guess.
Fix: label MY-READING; replace "CONFIRMED by S28, S29" with "consistent with S28 (S29 does not name the guess)".

### LOW
F9. Lines 3 vs 60-61. Rule for omissions is inconsistent: R121 ("Make this a questionnaire.") is left out as "not a statement about himself", yet S50 (format instruction, R150), S22 and S51 are kept.
Fix: add to line 3: "S50 is kept because it states a format preference; R121 states none."

F10. Line 3. "the instruction in R143 and R146": R146 is the assistant's paraphrase, not his words.
Fix: "the last sentence of R143 ('Don't tell me, go figure it out ...'; paraphrased by me at R146)".

F11. Line 34 (S24). "he assigns the questionnaire to surface them" is an unmarked interpretation of "thats what the questionnaire was to eek out".
Fix: "Not an answer to what the other things are. MY-READING: he says the questionnaire was meant to draw them out."

F12. Line 37 (S27). "Gives no definition. 'Bottleneck' stays undefined" is untagged. S11 sets the word beside "If I have to go over every little thing that you do" and P9 is marked Like.
Fix: "MY-READING: gives no definition. S11 uses the word next to 'go over every little thing'; he has not said that is the definition."

F13. Line 42 (S32). "he asks the assistant" reads "you" as the assistant without a tag (S25 tags the same reading).
Fix: add "(you = the assistant: MY-READING, not confirmed)".

F14. Lines 35 vs 22 vs 108. S25 Note says "Answers the retraining question"; S12 says "in part"; Section 3 says Partly closed.
Fix S25: "Answers the retraining question in part."

F15. Lines 5, 51, 80, 121. MY-GUESS is defined as "a guess I offered", but the "cap feather" guess (S41) and the B1.23 guess were never offered to him, and the hybrid (80) is a recommendation.
Fix header: "MY-GUESS (a guess of mine, offered to him or not)". Relabel line 80 MY-NOTE.

F16. Lines 89, 91. Questionnaire audit status and the page-bug fix are method notes, labelled MY-READING; header defines MY-NOTE for these.
Fix: label both MY-NOTE.

F17. Line 14 (S04 Note). "S18 ... S21 (rows that raise hardware)": neither row's words say hardware (S21 says "sensor"; S18's paste is another assistant's text). S29 and S49 are omitted.
Fix: "see S08, S17, S20 ('never done hardware before'), S23, S28 (they say hardware). S18 and S21 (sensor project) are MY-READING as hardware; S29 and S49 also concern it."

F18. Line 28 (S18 Note). It does not say the paste was written in another chat by another assistant (example-project file, header), so a reader may take the paste as his words.
Fix: add "The paste was written in another chat, not by him; only 'for instance i want to build this:' is his."

F19. Lines 5, 13, 47-49, 61, 66. STATED is defined as "his own view or fact", but S03, S37, S38, S39, S51 are questions and the marks/ranking in 1b are choices ("choices, not words").
Fix: header: "STATED (his own view or fact, or a question he asked)"; in 1b replace "STATED" with "choices".

F20. Line 26 (S16). Label STATED, but S19 calls the government mention an example.
Fix Note: add "S19 calls this an example; label kept STATED because S16's own words do not say example."

F21. Line 27 (S17). It names only S23 as the conflicting row, but S04 (R13) and S08 (R54) predate it and raise hardware.
Fix: "S17 is later than S04 and S08, which raise hardware; CONFLICT is kept on S17 and S23."

F22. Lines 55-58 (S45-S48). "Not understanding the item, not a preference" is an untagged reading.
Fix: prefix "MY-READING:".

F23. Line 130 (Conflicts). Missing: S02 and A53 (Like, "Collect the right data into a database") vs P3 (Unsure, "Choosing which data to record so it can be used later", "idk what this means", S47).
Fix: add "A53 Like and S02 vs P3 Unsure (S47): the mark may reflect not understanding the wording."

F24. Line 130 (Conflicts). Missing: A44 Like, A46 Like, P17 Like (customer problems) vs C1-07 Unsure (S38); A44 Like (handle problems passed up) vs C1-11 Unsure "if i must".
Fix: add both pairs.

F25. Lines 111-126 (Still open). Missing tension: S14 ("It would only be interesting lucratively") vs S30/S31 (moral reasons). process-diagnosis line 55 lists the money tension.
Fix: add "S14 says military would be interesting for money; S30 and S31 give a moral reason. Not reconciled."

F26. Lines 63-67. Possible tension, not listed: S34 ("i want to create, tinker, innovate"), S20 and S21 (own projects) vs the ranking line "I build something of my own" ranked 7 of 8.
Fix: add as "MY-GUESS: item wording is mine and may not mean the same as his projects; not stated."

F27. Lines 65-67 (1b). Unsure item C1-06 ("You depend on many other teams to get your work done", no note) appears nowhere; the 117 Like marks are only counted.
Fix: add "Unsure with no note: C1-06. Like marks: see the answers file."

F28. Line 121. "A15 ... sits against his hardware interest (S28)" is an untagged reading (A15 is software for a chip).
Fix: "MY-READING: A15 may sit against S28".

F29. Line 124. Process map and diagnosis are stale: map says "23 statements logged" and hardware unresolved; diagnosis calls the questionnaire unanswered. Their label definitions differ (map 44, 46).
Fix: add "Both predate the questionnaire answers."

F30. Line 15 (S05 Date). "2026-11-02" has no dated heading in the record (R3 says Started 2026-11-02), while S01-S04 are flagged.
Fix: "2026-11-02 (record start; heading undated)".

F31. Lines 34-58. Words for S24-S48 are not in quotation marks, unlike S01-S23 and S49-S51; S32 has a trailing space.
Fix: wrap in quotes, keeping the space.

F32. Section 2 omits assistant claims about him: R109 "this answer replaces that for hardware" (his first draft); R72 "reliability is a means to using AI for 'other things' in his work"; R145 "wants projects that are useful to him personally".
Fix: add three MY-READING rows.

F33. Line 104. "Reliable and trusted (R72)": R72 lists only "reliable"; "trusted" comes from S11 (R70).
Fix: "(R72, S11)".

F34. Line 112. "he states interest in government itself (S16)": S16 is a double negative; S19 adds "what about the government I like".
Fix: "S16 says disinterest in military aircraft and defense systems does not mean he is uninterested in government itself; S19 says 'I'm not saying specifically what about the government I like'."

F35. Section 3 Still open misses: Decision 1 C (path: hands-on, lead, manager) chosen but which path is not stated; S03 question unanswered; line 123 omits S03 from "His questions to me".
Fix: add both.

F36. Lines 20-22 (S10-S12 Topic). "Decision 2 answer" implies he answered; S10 Note says he did not.
Fix: "Reply to Decision 2 (not a pick): ..." on all three.

F37. Lines 129-130. Several pairs share a domain, not an activity (A9/P11 builds models vs finds fraud; A37 security incidents vs C1-12 live incidents).
Fix: "Same activity or domain (my pairing)".

F38. GLOSSARY.md 9. "_Avoid_: defense work (too wide...)" is assistant judgment in a file for his words.
Fix: delete (included in F1 fix).
