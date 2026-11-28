# Ledger round 6, mechanical audit

Opened: drafts/ledger-2026-11-02.md (all 142 lines), drafts/engineer-direction-record.md (all 225 lines), GLOSSARY.md, ledger-before.md (scratchpad), all db/answers/*.json and db/texts/*.json (loaded by script; 152 marks, D1-D9, pride), drafts/process-map-2026-11-02.md (all), drafts/example-project-anti-stagnation-2026-11-02.md (first 12 lines), process-diagnosis (head only; only timestamp used for "predate" claim), questionnaire-answers (header, ranking, first lines).
Not opened: anything in checks/ other than this receipt; the full process-diagnosis body.

2 findings (2 defects, 0 preferences; 0 high, 0 med, 2 low)

| # | Check | Result |
|---|---|---|
| 1 | IDs S01..S51 contiguous, 6 columns, labels valid | PASS |
| 2 | Quote verbatim in record; Note R points to a line containing it (51 rows); S24-S48 equal raw JSON incl. S32 trailing space | PASS |
| 3 | All S/R/item references exist and say what the sentence claims; marks match JSON | FAIL (finding 1) |
| 4 | 1b counts 152/117/26/9, nine Dislikes, C1-06, ranking order vs {"r0":6,...} | PASS |
| 5 | Section 2 record lines, Relates-to, quoted phrases | PASS |
| 6 | Section 3 references, marks, quotes, no cross-list conflicts | PASS |
| 7 | Header counts, left-out lines (R121, R155, R161, R206, R214, R218, R143 last sentence), label definitions | FAIL (finding 2) |
| 8 | Out-of-order list (S18/S19, S22/S23, S45-S48) complete | PASS |
| 9 | Markdown structure, pipes, typos, duplicates (only "that that", "to to" inside his own quotes) | PASS |
| 10 | S01-S23 quote and label columns equal before-copy | PASS |

## Findings

1. DEFECT, LOW. Line 17 (S05 Note). It says "Don't 1" is the record's heading. The record has no such heading: R15 is "Don'ts (his words)", and "Don't 1" appears only inside the open-question note at R89. Fix: replace `"Don't 1" is the record's heading.` with `"Don't 1" is the label used at R89; the record's heading is "Don'ts (his words)" (R15).`

2. DEFECT, LOW. Line 7 (label definition) vs lines 136, 91, 93, 96. MY-NOTE is defined as "a method or research note, not about him". It is used for the avionics-background item (line 136, about him), the questionnaire-build note (91), the ranking-bug note (93) and the glossary note (96). Fix: change the definition to `MY-NOTE (a note on method, research, files or process; not a reading of what he said)` and change line 136 from `MY-NOTE:` to `MY-READING:`.
