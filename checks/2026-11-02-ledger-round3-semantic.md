# Ledger round 3, semantic audit, 2026-11-02

Auditor: independent. Edited nothing except this receipt. Did not open any file in checks/ other than this one.

## Opened in full
- drafts/ledger-2026-11-02.md (136 lines)
- drafts/engineer-direction-record.md (211 lines)
- drafts/questionnaire-answers-2026-11-02.md (225 lines)
- GLOSSARY.md (8 lines)
- drafts/process-map-2026-11-02.md (50 lines) and drafts/process-diagnosis-2026-11-02.md (89 lines)
- Raw store: all 152 db/answers/*.json (marks, notes, statements) and all 10 db/texts/*.json
- Also opened, outside the list: drafts/example-project-anti-stagnation-2026-11-02.md (to test the S18 note) and grep on drafts/jackson-questionnaire-2026-11-02.md (to test the HW-ADJ tags on B1.2, B1.3, B1.24: confirmed)

## Not opened
- Everything in checks/ (other than this file), questionnaire-parts/, role maps, ranking JSON file itself (the ranking values were taken from the task brief; they match answers file lines 9-16 and ledger line 66).

## Ran
- Script: every S01..S51 quote checked as a verbatim substring of the record or answers file. All 51 pass.
- Script: marks 117/26/9 recounted from JSON; the 9 dislikes, the 7 dislikes without note, C1-06 as the only note-less Unsure, and all 28 non-empty notes checked against S34-S48. All represented.
- All R line numbers in Table 1, Section 2 and the header's left-out list checked against the record. All correct.
- Pair check of every "Conflicts" pair against the JSON marks. All pairs are as stated.
- Ranking in 1b checked against the brief's r0..r7 values. Correct.

## 29 findings (20 defects, 9 preferences; 0 high, 5 med, 24 low)

### Defects

D1. DEFECT, MED. Line 15 (S05 Note).
Evidence: "defined later in S33". Line 110 says S33 only describes what does not make him proud and "The positive criterion ... is not stated"; GLOSSARY.md says a term appears only after he defines it.
Fix: replace with "partly described later in S33 (what does not make him proud); the positive criterion is not stated (see section 3)".

D2. DEFECT, MED. Line 94 and line 130 (glossary description).
Evidence: "GLOSSARY.md now holds his words only (S15, S30, S19)". GLOSSARY.md line 8 contains the assistant sentences "Not yet defined by him in full." and "He has not listed which employers or kinds of work count." and the framing "On government he said:". The government quote ("But that doesn't mean that I'm not interested in government itself.") is S16 (R101), not S19.
Fix: "GLOSSARY.md holds his quoted words (S15, S30, S16) inside assistant framing sentences ('Not yet defined by him in full.', 'He has not listed which employers or kinds of work count.', 'On government he said:'). It is an exception to the DECISION-only rule; needs his yes or removal."

D3. DEFECT, MED. GLOSSARY.md lines 3 and 8 (check 9).
Evidence: line 3 "A term appears here only after he has defined it himself." Line 8 "Not yet defined by him in full." The entry sits under "Military-related" a quote about government, a grouping of mine, not his. The two assistant sentences are beyond his words.
Fix: remove the entry (or keep only the three quotes, each with its row ID, and no assistant sentences) until he defines the term; do not file the government quote under "Military-related".

D4. DEFECT, LOW. Line 94 (record-line column).
Evidence: "GLOSSARY.md 7-9"; the file has 8 lines and the entry is lines 7-8.
Fix: "GLOSSARY.md 7-8".

D5. DEFECT, MED. Line 128.
Evidence: "His questions to me, unanswered: ... and the S03 question". S03 is a sentence in the draft he pasted (R11, filed under Likes); the record never says he asked the assistant.
Fix: remove S03 from this list and add under Still open: "S03 (a question in his pasted draft, not shown as asked to me): how to turn the nondeterministic into deterministic protocols. S04 says he can name use cases only once it is figured. Not answered in the record."

D6. DEFECT, LOW. Line 121.
Evidence: "S32 says he asks the assistant to do something every day". S32's own Note says "you" read as the assistant is MY-READING, not confirmed.
Fix: "S32 says he asks 'you' (read as the assistant, MY-READING) to do something every day".

D7. DEFECT, MED. Line 125 (Military and money).
Evidence: "S30 and S31 give moral reasons." S31 (D8) is about transportation and names no military.
Fix: "S14 says military 'would only be interesting lucratively'; S30 gives a moral criterion about entities doing damage. S31 (transportation, not military) also says 'morality block'. Not reconciled."

D8. DEFECT, LOW. Line 82 (Section 2, R78 row).
Evidence: "S31 ... gives a moral reason, not only boredom". S31's Note says what "its more a morality block" refers to is MY-READING and "its" is undefined.
Fix: "UPDATE: S31 (about transportation; aviation not named) says 'its more a morality block than anything'; what 'its' refers to is MY-READING."

D9. DEFECT, LOW. Line 83 (Section 2, R84 row).
Evidence: the row ends with "defense employers out unless he says otherwise" and has no UPDATE. S15 has "Contractors' non-weapon work, intelligence, dual-use: not said" and line 112 says which employers meet it "is not stated".
Fix: append "UPDATE: S15 and S30 list no employers; 'defense employers out' is my inference, unconfirmed (see Partly closed: Military beyond S15)."

D10. DEFECT, LOW. Line 116.
Evidence: "not chosen, not rejected (S09, R64)". "Not rejected" is a reading; S09 tags it MY-READING, this line does not.
Fix: "not chosen; not rejected is MY-READING (S09, R64)".

D11. DEFECT, LOW. Line 38 (S28 Note), line 27 (S17 Note), lines 86 and 87 (Section 2).
Evidence: "Contradicts S17", "S28 later contradicts it", "CONTRADICTED by S28" are flat, but S17's own MY-READING says "that" may refer back to S15, so S28 contradicts S17 only if S17 meant hardware generally; line 108 says "He did not say S17 is withdrawn".
Fix: write "Contradicts S17 if S17 meant hardware generally (see S17 MY-READING)" in each place.

D12. DEFECT, LOW. Line 27 (S17) and line 108.
Evidence: S17 is later than S08 ("what about hardware?") and S04, and S20 (same message as S23) says hardware draws him. Header says CONFLICT "names the other row"; S17 names only S23, and line 108 lists "S17 vs S23" only.
Fix: S17 Note "CONFLICT with S23; also against S08 and S20, which raise hardware"; line 108 "Hardware, S17 vs S08, S20, S23".

D13. DEFECT, LOW. Line 28 (S18 Note).
Evidence: "The paste was written in another chat, not by him". The only source (example-project file line 7) says it "was written in another chat" and that the "I", "Earlier I said" and "First task for you" lines belong to that other assistant. It does not say he wrote none of it. The record does not say it at all.
Fix: "The paste was written in another chat (example-project file, line 7); its 'I', 'Earlier I said' and 'First task for you' lines belong to that other assistant; which parts he wrote is not stated. Only 'for instance i want to build this:' is his."

D14. DEFECT, LOW. Line 99 (Section 2).
Evidence: "S40-S44 ... 'not excited'" but S44 is "if i must" and S41 is "would be excited only for the cap feather".
Fix: "S40, S42, S43 (R184-197)"; add S44 "if i must" as a separate unread group.

D15. DEFECT, LOW. Line 98 (Section 2).
Evidence: record-line column says "answers file"; the answers file holds only the counts, not the claim "marks alone separate options poorly".
Fix: "ledger only; counts at R162".

D16. DEFECT, LOW. Section 2 (missing entry).
Evidence: R163 "Ledger conflict S17 vs S23 is resolved by his own words in D5/D6" is an assistant claim about him. Line 108 says the pair is only partly closed.
Fix: add row "MY-READING | R163 says S17 vs S23 is 'resolved' by D5/D6. Overstated: S28 contradicts S17 only if S17 meant hardware generally; he did not say S17 is withdrawn (see Partly closed). | S17, S23, S28 | R163".

D17. DEFECT, LOW. Line 129.
Evidence: "Process complaint (S22, S51)". S19 also says "You are not approaching this correctly at all."
Fix: "(S19, S22, S51)".

D18. DEFECT, LOW. Line 136 (Conflicts, missing).
Evidence: S26 "less time spent in code review of agent slop" against C1-17 "You check output that AI wrote" (Like), P27 "Testing software that AI helped write, so its mistakes are caught" (Like), A33 (Like). Possible conflict, not listed.
Fix: add "S26 (wants less review of agent output) vs C1-17, P27 and A33 Like (checking AI output). Not resolved; may be different kinds of checking."

D19. DEFECT, LOW. Line 117 and line 136 (missing).
Evidence: 1b ranks "I lead other people" 8 and A50, C2-07, C2-08, C1-23 are Dislike, but C2-03 ("guide the approach and execution of one particular team") and C2-06 ("work like a senior organizational leader") are Like, and A49 is Like.
Fix: add to Conflicts "Ranking 'I lead other people' 8 and management Dislikes vs C2-03, C2-06, A49 Like. Not resolved (my pairing)". In line 117 add "marks and ranking are mixed (1b); no words on the path".

D20. DEFECT, LOW. Line 124.
Evidence: "its wording excludes aircraft, so it speaks to transportation, not aviation" is my inference, untagged.
Fix: "MY-READING: ... so it speaks to transportation, not aviation".

### Preferences

P1. PREFERENCE, LOW. Line 5 (KNOWN-SO-FAR definition) vs S12.
Evidence: S12 says "It may be permanent ... I don't know". Definition says "which he says may change".
Fix: "where he is now; he says it may be temporary or permanent and does not know".

P2. PREFERENCE, LOW. Line 26 (S16 label).
Evidence: S19 is his own word that his government remark was an example; header defines EXAMPLE as "he gave it as an example".
Fix: label EXAMPLE with Note "S19 says it was an example; the quote itself is a negation, not a stated interest".

P3. PREFERENCE, LOW. Line 43 (S33).
Evidence: "He did not say what makes a company one he is proud of." His words ("do not make life for people and the earth better") imply the converse.
Fix: add "The converse is implied (MY-READING) but not stated."

P4. PREFERENCE, LOW. Lines 17, 21, 22, 37.
Evidence: only S25 and S32 tag "you" as MY-READING; S07, S10, S11, S27 also say "you".
Fix: add "'you' read as the assistant (MY-READING)" to those Notes or drop the tag from S25/S32.

P5. PREFERENCE, LOW. Line 126.
Evidence: "MY-READING: may sit against S28" is hedged with "may".
Fix: "MY-GUESS".

P6. PREFERENCE, LOW. Line 80 (Section 2).
Evidence: MY-NOTE is defined "not about him"; the row says "not chosen by him".
Fix: "MY-NOTE | Hybrid recommended by me (my recommendation). Whether he chose it is recorded in S10-S12."

P7. PREFERENCE, LOW. Line 3.
Evidence: R121 "Make this a questionnaire." is the only record of him asking for it; no row says so.
Fix: add to S50 Note "He had asked 'Make this a questionnaire.' (R121, left out of the table)".

P8. PREFERENCE, LOW. Lines 34 and 35.
Evidence: "Not an answer to what the other things are" and "Answers the retraining question in part" are untagged judgments.
Fix: prefix "MY-READING:" to each.

P9. PREFERENCE, LOW. Line 14 (S04 Note).
Evidence: "S18 and S21 ... are MY-READING as hardware", yet S20 (his words) says "I've never done hardware before" about the S18 project.
Fix: "S20 (his words) ties hardware to the S18 project; S21 (soil sensor) as hardware is MY-READING".

## Checks with no finding
- Check 1: all labels fit header definitions; only S09 is DECISION and is an explicit choice. S12, S45-S48 fit.
- Check 2: no other statement of his is missing from Table 1. Left-out lines R121, R155, R161, R206 and the last sentence of R143 are not statements about himself (R121 see P7).
- Check 3: all 28 notes and 10 written answers are in Table 1.
- Check 6: 1b matches the answers file and JSON.
- "Closed" item and the five "Partly closed" items are correctly classed. Process-map/diagnosis do both say "DECISION entries only", and both predate the answers (file times 03:27/03:28 vs 05:22).
