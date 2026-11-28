# Ledger round 4, semantic audit (receipt)

Auditor: independent semantic auditor, round 4. Edited no file except this receipt.

## What I opened (read in full)
- drafts/ledger-2026-11-02.md (138 lines)
- drafts/engineer-direction-record.md (215 lines)
- drafts/questionnaire-answers-2026-11-02.md (225 lines)
- GLOSSARY.md (7 lines)
- drafts/process-map-2026-11-02.md, drafts/process-diagnosis-2026-11-02.md, drafts/example-project-anti-stagnation-2026-11-02.md
- Raw store: all 152 files in scratchpad/db/answers/*.json (parsed; counts, notes, statements and groups checked) and all 10 files in db/texts/*.json (printed in full).

## What I did not open
- Anything in checks/ (independence).
- jackson-questionnaire-2026-11-02.md and the role maps (not needed for the ledger's claims).
- No ranking file exists under db/ (only answers/ and texts/). I used the ranking given in the brief; it matches ledger 1b exactly (r1=1 secure, r7=2 room for life, r2=3 craft, r5=4 cause, r6=5 hard problems, r0=6 decide how, r4=7 own thing, r3=8 lead).

## Checks that passed
- Every S01-S51 quote matches the record/JSON verbatim; every R line number cited in Table 1 and Section 2 points at the right line.
- Counts: 152 marked, Like 117, Unsure 26, Dislike 9; the nine Dislike IDs; "Unsure with no note: C1-06" (25 of 26 Unsure carry notes); all 31 non-empty item notes and D1-D9 and pride are represented in Table 1.
- All 14 mark-pair conflicts quoted in Section 3 match the JSON (same activity/domain, marks as stated).
- Header label definitions are true to his words. KNOWN-SO-FAR matches S12 ("may be temporary... may be permanent... I don't know, but it's where I am"). Only S09 is DECISION and it is an explicit choice.
- Statements about the process docs (both exist, both predate the answers: process-map says "23 statements logged", diagnosis says the questionnaire is "unanswered") and the example-project file are true.

## 21 findings (14 defects, 7 preferences; 0 high, 5 med, 16 low)

### Defects

**F01 | DEFECT | MED | Table 1 (missing row; header line 7 "S49 to S51 were added at the end")**
Evidence: record R214: Jackson (reply to my question whether I had enough answers): "so you have enough answers to pin that down?" It is a question he asked (STATED by the header's own definition), is not in Table 1, and is not in the header's left-out list.
Fix: add `| S52 | 2026-11-02 | "so you have enough answers to pin that down?" | STATED | Question to me: enough answers to pin down the type | R214. A question to me. My reply (R214, assistant note): no, not to one type; enough to narrow. No answer from him in the record. |` and change the header to "S49 to S52 were added at the end".
Fix risk: header ID list and the "S49 to S51" phrase must be updated or the ledger contradicts itself.

**F02 | DEFECT | MED | Section 2 and Section 3 (missing assistant claim and open item)**
Evidence: R214: "I said no, not to one type; enough to narrow; recommended building the first list." Neither the claim "enough to narrow" nor the recommendation appears in Section 2. Section 3 has no item for it. process-map Stage 1 stop condition: "His explicit yes to the restate"; its section (d) says "No restate written, no explicit yes". The recommendation skips that gate.
Fix: Section 2 add `| MY-READING | Enough answers to narrow, not to pin one type. | S52 | R214 |` and `| MY-NOTE | Recommended building the first list; no yes from him in the record. | S52 | R214 |`. Section 3 Still open add: "Whether to build the first list (my recommendation, R214): no yes in the record. The process-map Stage 1 gate (restate plus explicit yes) is also still not met."
Fix risk: the open item could be read as him owing an answer; word it as "no yes recorded".

**F03 | DEFECT | MED | Section 3 line 118 "Decision 1, C (kind of path): chosen (S09)"**
Evidence: S09 "a and c with a be the stronger reason" answered "which is the main thing this decision is about: A kind of work, B kind of place, C kind of path" (R60). He picked what the decision is about, not a path. A reader sees "chosen" and may think a path was chosen.
Fix: "Decision 1, C (kind of path): picked with A as what the decision is about (S09, 'a and c with a be the stronger reason'); which path (hands-on, lead, manager) is not stated."
Fix risk: none material; keep the same wording in the S09 Topic.

**F04 | DEFECT | MED | Section 2 line 94 (GLOSSARY history)**
Evidence: ledger: "the entry was removed after the round 3 audit; it carried assistant sentences". Record R211: after round 2 "GLOSSARY.md reduced to his own words only"; R215: removed in round 3 because "a term appears only after he defines it in full". By round 3 the entry no longer carried assistant sentences. Current GLOSSARY.md: "No term has been defined by him in full yet."
Fix: "UPDATE: the entry was cut to his own words in round 2 (R211) and removed in round 3 (R215) because a term appears only after he defines it in full. His words are in S15, S16 and S30."
Fix risk: none.

**F05 | DEFECT | MED | Section 3 (missing open item and internal tension)**
Evidence: R211: glossary reduction "flagged as open (process-map says the glossary takes only DECISION entries)"; GLOSSARY.md says terms appear "only after he has defined it himself". Section 3 line 106 says S26 "gives his definition" of reliable/trusted, while GLOSSARY.md says no term is defined in full.
Fix: Still open add: "Glossary rule: process-map says DECISION entries only; GLOSSARY.md says after he defines a term himself. S26 is treated here as his definition of reliable, yet GLOSSARY.md lists none. Not reconciled."
Fix risk: could look like a Jackson question; it is a process-doc conflict, so tag MY-NOTE.

**F06 | DEFECT | LOW | Section 2 line 87**
Evidence: "CONTRADICTED by S28 (he wants to work with hardware)". S28 says "i want to look ahead to see how i can blend ai with software and hardware engineering" (exploratory).
Fix: replace the parenthetical with (S28: "i want to look ahead to see how i can blend ai with software and hardware engineering").

**F07 | DEFECT | LOW | Section 2 lines 86 and 95; Section 3 line 109**
Evidence: S28's Note hedges "Contradicts S17 if S17 meant hardware generally (MY-READING)", and S17's Note says "that" may refer to S15. Line 86 says "CONTRADICTED" and line 95 says "Overturned for hardware by S28" with no "if"; line 109 says "S17 is superseded by S28".
Fix: "CONTRADICTED by S28 if S17 meant hardware generally (referent not stated)"; "Overturned if S17 meant hardware generally"; line 109: "MY-READING: if S17 meant hardware generally, S28 supersedes it."

**F08 | DEFECT | LOW | Section 3 line 129 vs line 131**
Evidence: line 129 "the process questions in S51" are "unanswered"; line 131 says process-map and process-diagnosis exist and address the complaint (diagnosis section 2 "Skills versus the process").
Fix: line 129 append "(process-diagnosis section 2 addresses them; whether given to him is not stated, see the process-docs item)". Same on the S51 Note.

**F09 | DEFECT | LOW | Table 1 Notes: untagged readings (header: "a Note that is a reading is tagged MY-READING")**
Evidence: S18 "Not a task." (a reading, R137, listed as MY-READING in Section 2); S19 "Not a decision to explore government." (R127, same); S31 "Adds to S13 ('boring')" plus Topic "Aviation and transportation" (his words never name aviation); S34 "Security wanted as part of a job" (he said "fun but as part of the job scope"); S16 "S19 calls this an example" (S19 does not refer to S16).
Fix: S18 "Not a task (MY-READING, R137)."; S19 "Not a decision to explore government (MY-READING, R127)."; S31 "MY-READING: relates to S13 only if transportation is read as aviation" and Topic "Transportation (asked as aviation)"; S34 "Says security is fun as part of a job, not the main function; calls it limiting."; S16 "S19 (MY-READING: it refers to S16) calls government one example of many".

**F10 | DEFECT | LOW | S23 Note "Contradicts S17."**
Evidence: S17's own Note hedges that "that" may refer to S15.
Fix: "Contradicts S17 if S17 meant hardware generally (MY-READING; see S17, S28)."

**F11 | DEFECT | LOW | Section 2 line 88**
Evidence: R127: "he did not answer the format question"; R123: "he sent a message instead". Row records only that the format "was my pick".
Fix: append "He did not answer the format question; his next message was S19."

**F12 | DEFECT | LOW | Section 3 line 117**
Evidence: "S33 describes the kind of place that does not make him proud". S33's "those" is not named (line 111 and the S33 Note say so).
Fix: "S33 (MY-READING: 'those' = companies) describes what does not make him proud; no choice made."

**F13 | DEFECT | LOW | Section 3 Conflicts (missing pair, MY-GUESS)**
Evidence: S34/P23 "security is maint and small incremental changes that only stay within the realm of security. fun but limiting", "not the main function". Like marks on security-main work: A31, A37, A39, C1-14, B1.29 (JSON, all like).
Fix: add "MY-GUESS: S34 (security fun but limiting as the main function) vs Like on A31, A37, A39, C1-14, B1.29 (security-centred items); not stated that these are meant as full jobs."
Fix risk: speculative; keep the MY-GUESS tag.

**F14 | DEFECT | LOW | Section 3 Conflicts (missing pair, MY-GUESS)**
Evidence: A42 note "are we talking about training people on ai?" (Unsure) vs A45 "Teach outside developers how to use an AI product." (Like).
Fix: add "MY-GUESS: A42 note (S37) asks if the job is training people vs A45 Like (teaching developers); not stated whether he objects to training."

### Preferences

**F15 | PREFERENCE | LOW | Section 2 line 99.** MY-READING "marks alone separate options poorly; the signal is in the notes..." has no record line and is a method judgment. Fix: relabel MY-NOTE.

**F16 | PREFERENCE | LOW | Header exclusion of R206 and R161.** S50 is kept because it "states a format preference"; R206 ("find all the fixes iteratively and exhaustively and not some each rounf") states a process preference too. Fix: either add a row, or say "R206 is the audit-loop instruction; the audit loop is recorded in R205-R215".

**F17 | PREFERENCE | LOW | Section 3 line 126.** "Military and money" pulls in S31, which is about transportation. Fix: drop the S31 clause; keep S14 vs S30.

**F18 | PREFERENCE | LOW | Section 3 line 113.** "military-industrial complex" expands his "military indus complex". Fix: quote his words.

**F19 | PREFERENCE | LOW | S30 Note.** Section 3 treats S14 vs S30 as "Not reconciled" but S30's Note does not point to it (header: later contradicting rows say so). Fix: append "See section 3, Military and money (S14)."

**F20 | PREFERENCE | LOW | S18 Note.** "lines in it belong to that other assistant" is broader than the example file ("the 'I', 'Earlier I said' and 'First task for you' lines"). Fix: use the file's wording.

**F21 | PREFERENCE | LOW | Header STATED definition.** S46 "idu how this works" is "I don't understand how this works", not "I don't know what this is". Fix: add "or I don't understand how it works".
