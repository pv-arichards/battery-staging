# Ledger round 6, semantic audit (2026-11-02)

## What I opened
Read in full: drafts/ledger-2026-11-02.md, drafts/engineer-direction-record.md, drafts/questionnaire-answers-2026-11-02.md, GLOSSARY.md, drafts/process-map-2026-11-02.md, drafts/process-diagnosis-2026-11-02.md, drafts/example-project-anti-stagnation-2026-11-02.md. Raw store: all 152 files in db/answers and all 10 in db/texts. I recomputed the counts (Like 117, Unsure 26, Dislike 9), the nine Dislike IDs, the one Unsure with no note (C1-06), every non-empty note, and the Like/Unsure marks on every item the ledger cites. All match. The ranking JSON was given in the brief; it matches 1b. I also opened scratchpad data.json and jackson-questionnaire-2026-11-02.md only to check the HW-ADJ tags (B1.2, B1.3, B1.24 tagged in item text: confirmed).
Did not open: anything else in checks/ (independence kept), the role maps.

## Ran
1. All 51 Table 1 rows: quote verbatim vs record/JSON (all match), R-line numbers (all match), label vs header definition, topic, untagged readings in Notes.
2. Left-out lines (R121, R143 last sentence, R155, R161, R206, R214, R218): none states a want about his work or career. No omission found.
3. Every non-empty item note and D1-D9/pride: all represented in S24-S48.
4. Section 2, every row, against the record lines it cites.
5. Section 3, every bullet, and each Conflicts pair against the JSON marks (all marks cited are correct).
6. Rows vs sections, 1b vs answers file and JSON.
7. Wording that could read as a choice by Jackson.
8. Header label definitions vs his words (they hold).
9. What the ledger says about GLOSSARY.md, process-map, process-diagnosis and the example-project file: all true.

## 12 findings (7 defects, 5 preferences; 0 high, 1 med, 11 low)

### Defects

D1. DEFECT, MED. Ledger line 89 (Section 2, R117 row).
Evidence: the row says "The clause only physical hardware is out is CONTRADICTED by S28". Line 41 (S29 Note) says "whether his interest is in hardware generally or only hardware-adjacent software, is not named; S28 supports hardware generally (MY-READING)", line 111 says S17 superseded "if S17 meant hardware generally", and the R109 row (line 88) is conditional. Only this row is flat, and it cites S28 alone.
Fix text: "The clause only physical hardware is out is CONTRADICTED by S20 and S21 (a hardware project and a sensor project he wants to build), and, if "hardware engineering" in S28 means physical hardware (MY-READING), by S28 ("i want to look ahead to see how i can blend ai with software and hardware engineering"). S29 is consistent but does not name the guess. The clause that software is acceptable is not contradicted; whether it is his full meaning is not stated."
New-problem risk: S21 is read as hardware only by MY-READING (line 16), so keep the S21 mention tagged or drop S21 and cite S20 only (S20 is in his words: "never done hardware before").

D2. DEFECT, LOW. Line 86 (Section 2, R97 row UPDATE).
Evidence: "it names a broader group (entities doing damage to the world)" is stated flat. The S30 Note (line 42) tags the same reading: "MY-READING: a criterion about what an entity does ... Extends S15 (MY-READING)". S30 itself never says it widens S15.
Fix text: "UPDATE: S30 is his answer to D7. Read as a criterion about what an entity does (MY-READING), it reaches beyond a product list. It does not contradict S15."
Risk: none new; matches the S30 Note.

D3. DEFECT, LOW. Line 119 (Decision 1, B bullet).
Evidence: "not chosen, not rejected ... no choice made" with no mention that S05 (line 17) is his own stated refusal ("working for a company that doesnt make me feel proud to work there", an answer to "What work would you refuse"). A reader can take "not rejected" to mean he has not rejected such companies.
Fix text: append "B is unchosen only as the main subject of Decision 1 (MY-READING, R64). S05 is his own stated refusal of work at a company that does not make him proud; S33 describes the kind of company."
Risk: could read as deciding B. The phrase "only as the main subject of Decision 1" blocks that.

D4. DEFECT, LOW. Line 120 (Decision 1, C bullet).
Evidence: the list of "marks that bear on it" has the lead/manager side (A50, C1-23, C2-07, C2-08, A49, C2-03, C2-06, rank 8) and C2-01, but omits the hands-on marks C2-02 ("You stay deep in the codebase") and C2-05 ("You go deep into knotty problems"), both Like in the JSON. The bullet's own scope is "(hands-on, lead, manager)". The omission tilts the picture. The record at line 219 shows C2-02 was previously mis-cited as his words.
Fix text: insert after "C2-01 (individual contributor, not manager) Like;" the words "C2-02 (stay deep in the codebase) and C2-05 (go deep into knotty problems) Like;" and end with "Not a full list."
Risk: the list stays partial (C2-04, C2-09 and C2-10 also exist). "Not a full list" covers that.

D5. DEFECT, LOW (two places). Misclassification against the header definition "MY-NOTE (a method or research note, not about him)".
(a) Line 82, hybrid row: MY-NOTE, but it includes "not chosen by him", a statement about him.
(b) Line 136: "MY-NOTE: R78 records an avionics background ... beside S20 ... and S14". This pairs a claim about him with his words, so it is not a method note.
Fix text: (a) label MY-READING (or split: "MY-NOTE: hybrid was recommended by me" and "MY-READING: not chosen by him, see S10"). (b) change "MY-NOTE:" to "MY-READING:".
Risk: none; a label change only. Check that the "MY-NOTE" count elsewhere is not referenced.

D6. DEFECT, LOW. Line 142 (Conflicts).
Evidence: three issues. (1) Only the last two pairs carry MY-GUESS. The weaker pairings are listed as "Conflicts" with only the blanket "my pairing of items": S26 vs C1-17/P27/A33 (wanting less code review of agent slop vs liking checking AI output), C1-10 vs C2-03/C2-04/C2-06, C1-09 vs C1-05. (2) "A53 Like and S02 vs P3 Unsure (S47; the mark may reflect not understanding the wording)" is a pair the ledger's own line 138 says is "not preferences" ("Unknown terms, not preferences ... choosing data to record (S47)"). (3) Contradicts lines 57-60, where S47 is "not understanding the item, not a preference".
Fix text: tag the weaker pairs: "MY-GUESS: S26 ... vs C1-17, P27 and A33 Like", "MY-GUESS: C1-10 ... vs C2-03, C2-04 and C2-06 Like", "MY-GUESS: C1-09 ... vs C1-05 Like". Remove "A53 Like and S02 vs P3 Unsure (S47; ...)" from Conflicts (it is covered by the unknown-terms bullet).
Risk: removing the P3 pair loses a cross-reference. Keep one clause in line 138: "P3's mark may sit against A53 and S02 (MY-GUESS); needs a definition first."

D7. DEFECT, LOW. Line 21 (S09 row).
Evidence: label DECISION with Topic "Decision 1: A kind of work, C kind of path, A stronger". The ledger never states the question he answered. Only the record (R60) says "which is the main thing this decision is about: A the kind of work, B the kind of place, C the kind of path". A reader of the ledger alone can take it as a career choice of kind of work and path.
Fix text: add to Note: "Question asked (R60): which is the main thing this decision is about: A the kind of work, B the kind of place, C the kind of path (hands-on depth / lead / manager). He chose what the decision is about, not a job or path; the record does not say more about what "this decision" covers."
Risk: the last clause is itself a reading. Tag it MY-READING.

### Preferences

P1. PREFERENCE, LOW. Line 75 (Section 2, first row UPDATE). The guess has two halves ("building UI for feature tickets, and managing people"). UPDATE covers only the management half. Fix text: append "He has not said whether UI work is a don't (see section 3, silence about UI)." Risk: none.

P2. PREFERENCE, LOW. Line 102 (Section 2 row "Reading wouldnt be excited..."). The Record-line column says "R184-197", but those lines hold his notes, not the reading. Row 101 uses "none (my reading of the answers file)". Fix text: change the column to "none (my reading of R184-197)". Risk: none.

P3. PREFERENCE, LOW. Lines 29 and 35 (S17, S23 Label CONFLICT). The label is unconditional while both Notes say it holds "if S17 meant hardware generally (MY-READING)". Fix text: in S23's Note, begin "CONFLICT label depends on a MY-READING: ..." Risk: the header says the label is defined by naming the other row; no header change needed.

P4. PREFERENCE, LOW. Line 138 (unknown terms). "Items need a definition before the mark means anything" is the assistant's assertion, untagged. Fix text: "MY-READING: items need a definition before the mark can be read as a preference." Risk: none.

P5. PREFERENCE, LOW. Line 16 (S04 Note). "'such as' makes software and hardware examples" is a reading, untagged (header: a reading is tagged MY-READING). Fix text: "MY-READING: "such as" makes software and hardware examples." Risk: none.

## Considered and not flagged
- Closed item "Reliable/trusted" (S26): his answer never uses "trusted", and GLOSSARY.md says nothing is defined in full; the ledger discloses both on line 108. Stays as written.
- Header scope keeps S22/S50/S51 yet drops R121; reasons are stated and marked MY-READING.
- Line 83 "defined by S26": consistent with line 108.
