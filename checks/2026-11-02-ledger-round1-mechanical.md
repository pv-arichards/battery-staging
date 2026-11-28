# Ledger round 1 mechanical audit, 2026-11-02

Auditor: independent, read-only (only this receipt written).

## Opened
- drafts/ledger-2026-11-02.md (all 123 lines)
- drafts/engineer-direction-record.md (all 203 lines)
- GLOSSARY.md (all 9 lines)
- scratchpad/ledger-before.md (rows S01-S23)
- scratchpad db/answers/*.json (152 files) and db/texts/*.json (10 files), by script
- drafts/example-project-anti-stagnation-2026-11-02.md (grep for "hardware" only)

## Not opened
- drafts/questionnaire-answers-2026-11-02.md: opened only first 60 lines (Dislike and Unsure tables); the Like table and the end were not read. Marks and counts were checked against the raw JSON instead.
- No raw ranking JSON exists in db/ (searched); ranking checked against the value given in the task only.

## 13 findings (0 high, 5 med, 8 low)

| # | Check | Result |
|---|---|---|
| 1 | IDs S01-S48 contiguous, no duplicates, 6 columns, valid labels | PASS |
| 2 | Quotes verbatim in record; Note R-number points to line containing quote; S24-S48 equal raw JSON | PASS (S32 JSON and ledger both keep a trailing space) |
| 3 | Cross-references exist and are about the claim | FAIL (findings 1, 2, 4, 5, 9) |
| 4 | 1b counts (152 = 117 + 26 + 9), nine Dislike IDs, ranking order vs JSON | PASS |
| 5 | Section 2 record lines and Relates-to S-refs | FAIL (finding 3; 10-12 quote wording) |
| 6 | Section 3 S-references support claims | FAIL (findings 4, 6, 7) |
| 7 | Header and prose counts ("S24 to S48", "R165-198", 48) | PASS; ordering claim FAIL (finding 8) |
| 8 | Table structure (6-col rows, 4-col rows, no stray pipes) | PASS |
| 9 | GLOSSARY.md traceable | PASS apart from the known stale entry (not reported) |
| 10 | S01-S23 quote and label columns identical to before-copy | PASS (23 of 23; dates also identical) |

## Findings and fixes

1. MED. Row S05 Note. Says `"Proud" undefined (R88)`. R88 is "Where his line on military related sits"; the proud question is R89. Fix: change `(R88)` to `(R89)`.
2. MED. Section 3 Still open, line "Whether the draft's silence about UI ... (R25)". R25 is "What makes a company one he is proud of?"; the UI question is R26. Fix: change `(R25)` to `(R26)`.
3. MED. Section 2, row "Questionnaire built, sections A to D, drafted and audited by agents." R131 says section D was not audited and B and C last edits were not re-audited. Fix: replace the entry with `Questionnaire built, sections A to D. A, B, C drafted and audited twice by different agents (A a third short check); B and C last edits not re-audited; D drafted, not audited (R131).`
4. MED. Section 3, line "Hardware-adjacent software: only A14 and A15 speak to it, and the marks are mixed." Raw JSON also has A13 (GPU utilization tools, Like), A16 (3D sensor data simulation, Like), B1.2 (software for production lines and robots, Like). Fix: `Hardware-adjacent software: A14 (Unsure) and A15 (Dislike) are the chip items; A13, A16 and B1.2 are Like. The marks are mixed.`
5. MED. Row S23 Note says "Contradicts S17. No resolution." Section 3, R163 and S17's note say S28 and S29 resolve it. Fix: `R143. Contradicts S17; resolved by his later words S28, S29 (section 3).`
6. LOW. Section 3 line "Dislike marks with no note: A15 ..., B1.23 ..." implies only two. Seven Dislikes have no note (also A50, C1-04, C1-23, C2-07, C2-08). Fix: `Dislike marks with no note (seven of nine; A50, C1-04, C1-23, C2-07, C2-08 also have none): A15 ... ; B1.23 ...` and keep the rest.
7. LOW. Section 3 Closed: `"no this is fine" (R112-115)`. R112 is blank; the question is R113, the quote R115. Fix: `(R113-115)`.
8. LOW. Section 1 heading says "in order". S18 (R135) comes before S19 (R125); S45-S48 (R188-191) come after S42-S44 (R192-197). Fix: add to the header: `Rows S18/S19 and S42-S48 are not in record-line order; IDs were kept stable.`
9. LOW. S04 Note lists "rows that raise hardware" as S08, S17, S18, S20, S23. It omits S21 (soil moisture sensor) and S28. Fix: `see S08, S17, S18, S20, S21, S23, S28`.
10. LOW. Section 2 MY-GUESS hybrid row: quote `"recommended by me, not chosen by him."` is not verbatim (R68 reads `(hybrid recommended by me, not chosen by him)`). Fix: drop the period inside the quote, or write `"hybrid recommended by me, not chosen by him"`.
11. LOW. Section 2 "no" = row: `"NOT confirmed by him."` — R117 has `NOT confirmed by him:` (colon). Also the quoted `"no" = hardware-adjacent software is acceptable` paraphrases R117. Fix: `"NOT confirmed by him"` and unquote the paraphrase.
12. LOW. Section 2 hardware row quotes `"aviation sections low priority"`; not verbatim. R109 says `section I (aviation standards) ... low priority`. Fix: remove the quotation marks or quote `low priority`.
13. LOW. Header line 3 gives only "Make this a questionnaire." as the left-out instruction. Other instruction or feedback messages also left out: R150 ("The question here is multiple choice..."), R155 ("done but What you would not give up malfunctioned"), R161 ("done. tldr"). Fix: add `Also left out: R150, R155, R161 (feedback or instructions to me).`
