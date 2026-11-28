# Check: Task 6, reliability grouping

Checked file: engineer-direction/knowledge/synthesis/reliability-grouping.md
Checked against: engineer-direction/input/ideas/engineer-type-map-plan.md (Task 6; decision 6), knowledge/synthesis/engineer-type-list.md, knowledge/_meta/log.md (line 48), output/data-analysis/.

## Verdict: PASS (no required fixes; one optional)

| Check | Result | Evidence |
|---|---|---|
| His definition quoted exactly | PASS | Script compared the 442-character quote in the grouping file to the plan's Task 6 quote: identical. |
| One test sentence, marked as a proposal for Review point 2 | PASS | One blockquote sentence; preceded by "Proposal: Jackson reads and approves this sentence at Review point 2." Matches decision 6. |
| 32 types, exactly one verdict each, with reason and source row | PASS | Script: 32 rows in the type list, 32 rows in the grouping; same numbers 1 to 32; no empty reason or source cell; each verdict is "reliability" or "not reliability" (3 and 29; totals line matches). |
| No mark, rating or pay used | PASS | Word scan: only line 17 says the file "records nothing about how well any type suits him or what it pays", which is a disclaimer, not content. No marks, ratings or pay figures appear. |
| Status draft, for Review point 2, no lock line | PASS | Front matter `status: draft`; status lines say "locked only after his yes"; no lock line present. |
| Files-in-data-analysis list | PASS | Directory holds extract-his-answers.py, his-answers-extract.csv, his-answers-extract.log, his-ranking.csv, his-written-answers.csv (plus an empty .gitkeep). Matches the list. |
| No *fit* / *gauge* file, judged by intent | PASS (deviation accepted) | knowledge/synthesis/fit-rule.md exists (a rule file, logged deviation at log.md line 48). Intent is met: output/data-analysis/ contains no rating file, and no other file named *fit* or *gauge* exists under engineer-direction/. |

## Mismatches

1. Type 31 name differs: the type list says "MLOps engineer (machine learning operations)", the grouping says "MLOps engineer". Same type, same number; cosmetic. Optional fix: change the grouping's row 31 name to "MLOps engineer (machine learning operations)". All other 31 names match exactly.

Not assessed (per brief): quality of the verdicts or reasons; whether each source row actually supports its verdict.
