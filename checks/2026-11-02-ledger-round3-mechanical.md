# Ledger round 3, mechanical audit (2026-11-02)

Opened: drafts/ledger-2026-11-02.md (all 136 lines), drafts/engineer-direction-record.md (all 211 lines), GLOSSARY.md (8 lines), drafts/questionnaire-answers-2026-11-02.md (head, ranking, dislike table), scratchpad ledger-before.md, all 152 db/answers/*.json and all 10 db/texts/*.json (by script), drafts/process-map-2026-11-02.md and process-diagnosis-2026-11-02.md (grep for glossary/DECISION), drafts/example-project-anti-stagnation-2026-11-02.md (head), jackson-questionnaire-2026-11-02.md (grep HW-ADJ).
Not opened: anything else in checks/ (stayed independent), the live page, full body of the questionnaire files.

11 findings (8 defects, 3 preferences; 0 high, 2 med, 9 low)

| # | Check | Result |
|---|---|---|
| 1 | Table 1 IDs, 6 columns, labels | PASS (S01-S51 contiguous, 7 pipes per row) |
| 2 | Quotes verbatim, R at start of Note | PASS (51/51 in cited line; S24-S48 equal raw JSON, S32 trailing space kept) |
| 3 | Every reference | FAIL (findings 1, 3, 4) |
| 4 | Section 1b | PASS except finding 2 (counts 152/117/26/9, nine Dislikes, ranking order, C1-06 only unsure with no note all match) |
| 5 | Section 2 | FAIL (findings 3, 4, 5, 6, 7, 8) |
| 6 | Section 3 | FAIL (findings 3, 5, 9, 10) |
| 7 | Header | PASS except finding 11 (left-out lines R121, R155, R161, R206, R143 last sentence verified) |
| 8 | Out-of-order list | PASS (S18/S19, S22/S23, S45-S48 are the only ones) |
| 9 | Markdown, typos | PASS (duplicate words "that that", "to to" are inside his quotes) |
| 10 | GLOSSARY.md | FAIL (findings 3, 4, 5, 10) |
| 11 | S01-S23 vs before-copy | PASS (quote and label identical for all 23) |

## Findings

1. DEFECT, MED, line 15 (S05 Note). Says "Proud" was "defined later in S33"; line 110 and S33's own Note say only what does not make him proud is stated. Fix: replace "defined later in S33" with "partly described later in S33 (what does not make him proud)".
2. DEFECT, LOW, line 66. "his own projects in S20, S21 and S34": S34 (P23) is a security note, not a project. Fix: "his own projects in S20 and S21 and his wish to create and tinker in S34".
3. DEFECT, MED, lines 94 and 130. GLOSSARY.md holds S15, S30 and S16 (its government sentence is S16's words), not S19. Fix: change "(S15, S30, S19)" to "(S15, S30, S16)" in both places.
4. DEFECT, LOW, line 94. "GLOSSARY.md 7-9": the file has 8 lines. Fix: "GLOSSARY.md 7-8".
5. DEFECT, LOW, lines 94 and 130. "holds his words only": GLOSSARY.md also has two assistant framing sentences ("Not yet defined by him in full.", "He has not listed which employers or kinds of work count.") and connective text. Fix: "holds his quoted words plus two short framing sentences; no assistant definition".
6. DEFECT, LOW, line 86. Quoted clauses not verbatim in R109: "hardware is not his direction" (record: "Hardware is recorded as not his direction"), "role-map section H (hardware plus AI) low priority", "section I (aviation standards) low priority". Fix: use the record wording or drop the quotation marks.
7. DEFECT, LOW, line 87. Quoted clause "hardware-adjacent software is acceptable" is not verbatim in R117 (record: "that software is acceptable"). Fix: drop the quotation marks or quote "that software is acceptable".
8. DEFECT, LOW, line 99. Relates-to "S40-S44" includes S44 ("if i must"), which is not a "not excited" note. Fix: "S40-S43".
9. PREFERENCE, LOW, line 121. "S32 says he asks the assistant" states as fact what S32's Note marks MY-READING. Fix: "S32 says he asks 'you' (read as the assistant, MY-READING) to do something every day".
10. PREFERENCE, LOW, line 130. Calls the glossary an exception to the process-map rule only; GLOSSARY.md line 3 ("A term appears here only after he has defined it himself") is also broken by the "Not yet defined by him in full" entry. Fix: add "and to GLOSSARY.md's own line 3".
11. PREFERENCE, LOW, line 3. "Only the 'His exact words' column holds his words" while Notes and section 3 quote his words as citations. Fix: "Only the 'His exact words' column is the record of what he said; words quoted elsewhere are citations".
