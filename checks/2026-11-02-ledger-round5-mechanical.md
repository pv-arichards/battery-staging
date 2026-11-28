# Ledger round 5, mechanical audit, 2026-11-02

Auditor: independent mechanical auditor. Edited nothing except this receipt.

## Opened
- drafts/ledger-2026-11-02.md (all 139 lines)
- drafts/engineer-direction-record.md (all 222 lines)
- drafts/questionnaire-answers-2026-11-02.md (all)
- Raw JSON: scratchpad/db/answers/*.json (152 files) and db/texts/*.json (10 files)
- scratchpad/ledger-before.md (rows S01-S23, quote and label columns)
- GLOSSARY.md, drafts/process-map-2026-11-02.md (read), drafts/example-project-anti-stagnation-2026-11-02.md (head and grep), drafts/jackson-questionnaire-2026-11-02.md and questionnaire-parts (grep for HW-ADJ tags only), file modification times of process-map, process-diagnosis and the answers file.

## Not opened
- Anything in checks/ (other than this receipt).
- drafts/process-diagnosis-2026-11-02.md contents (only its modification time and line count were taken; the ledger claims only that it exists and predates the answers).
- The ranking page store itself (used the ranking value given in the brief; it matches the answers file and the ledger).
- Not verifiable from files: the ledger line 94 claim that the removed glossary entry was "written from S14, S15, S16" (the before-copy shows the row existed with that wording; the glossary text itself is gone).

## 6 findings (2 defects, 4 preferences; 0 high, 0 med, 6 low)

## Checks
| # | Check | Result |
|---|---|---|
| 1 | S01..S51 contiguous, no duplicates, 6 data columns each, labels valid | PASS (script) |
| 2 | Every quote verbatim in record; Note R-number points to a line containing it; S24-S48 equal raw JSON char for char (S32 trailing space ok) | PASS (script, 51/51) |
| 3 | Every S/R/item reference exists and says what the sentence says; marks in JSON | PASS (all 66 item IDs checked against JSON: marks, notes, statements) |
| 4 | Section 1b counts 152 / 117 / 26 / 9; nine Dislike IDs; ranking order vs value and answers file; "Unsure with no note: C1-06"; 7 of 8, rank 8 | PASS |
| 5 | Section 2 record lines, Relates-to rows, quoted phrases, R211/R215 | PASS except F6 |
| 6 | Section 3 references, marks, no item in two lists with conflicting classes, quotes | FAIL, one non-verbatim quote (F1) |
| 7 | Header counts and line claims, left-out lines, scope sentence, label definitions | FAIL (F2, F3, F4, F5) |
| 8 | Section 1 heading out-of-order list (S18/S19, S22/S23, S45-S48; S49-S51 appended) | PASS, complete and correct |
| 9 | Markdown structure, stray pipes, unmatched quotes, duplicates | PASS (only duplicates are inside his own quotes: "that that" in S17, "to to" in S27) |
| 10 | S01-S23 quote and label columns equal before-copy | PASS (23/23) |

## Findings

F1. DEFECT, LOW. Line 40 (S30 Note). The quoted phrase is not verbatim. S14 says "It would only be interesting lucratively". Ledger has: `S14 (military "only interesting lucratively")`.
Fix text: `See also S14 (military "only be interesting lucratively").`

F2. DEFECT, LOW. Line 3 (header scope sentences). "Record lines after R198 are about auditing this ledger and are out of scope." R217-R219 are a claims-verification of my "enough answers" reply, not an audit of the ledger.
Fix text: `Record lines after R198 are about auditing this ledger or checking my replies, and are out of scope.`

F3. PREFERENCE, LOW. Line 3. The left-out list quotes the last sentence of R143 with a trailing ellipsis: `"...come back to the table..."`. The record sentence ends "come back to the table here where you know what you are doing." A quote with an ellipsis is not verbatim.
Fix text: `"Don't tell me, go figure it out and then go fix it so we can come back to the table here where you know what you are doing."`

F4. PREFERENCE, LOW. Line 3. The sentence "His messages from R155 onward that only instruct me ... are left out; S50 and S51 are kept because ..." reads as if S50 and S51 come from R155 onward. S50 is R150 and S51 is R143, both before R155, so the R155 rule never applied to them.
Fix text: `... state nothing about what he wants, so they are left out. S50 (R150) and S51 (R143) come before R155; they are kept because they state what he wants from the work (multiple choice; a common thread).`

F5. PREFERENCE, LOW. Line 5 (label definition). `"I don't know or understand this"` is in quotation marks but is not his wording anywhere (his words are "dk what this is", "idu how this works", "idk what this means", "idk what this is").
Fix text: `STATED (his own view or fact, or a question he asked, or that he does not know or understand an item)`

F6. PREFERENCE, LOW. Line 94 (glossary row). "by round 3 the entry had been cut to his own words (R211)". R211 is the round 2 entry, so the cut happened in round 2.
Fix text: `in round 2 the entry was cut to his own words (R211); it was then removed in round 3 because ...`
