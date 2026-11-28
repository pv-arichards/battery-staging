# Task 8 spec compliance check: fit-rule.md

Checker: spec compliance reviewer (separate from owner). Date: 2026-11-03.
Verdict: **PASS WITH FIXES**

Fails closed: anything not established counts as a failure. Quality not assessed.

## Files read
- engineer-direction/input/ideas/engineer-type-map-plan.md (full: Decisions 1-6, The gauge, Task 8, Review point 2)
- engineer-direction/knowledge/_meta/log.md (full, 47 lines)
- engineer-direction/knowledge/synthesis/fit-rule.md (full, 101 lines)
- ls of engineer-direction/output/data-analysis/

## Checks
| Check | Result |
|---|---|
| Gauge table: part, question, yes/partly/no, evidence file (course links file for WGU part) | PASS |
| AI work meaning = decision 3 ("Main = yes, part = partly") | PASS |
| Software/hardware = "Either is enough" | PASS (adds a "No = neither" cell and "partly not used"; plan is silent, consistent, harmless) |
| Impact meaning = decision 1 incl. "nothing shady or questionable" (his words) | PASS (substring of his logged quote "yes but as long as its nothing shady or questionable") |
| WGU: 2+/1/0, 8-course set | PASS (set matches log decision 4 name for name; counts once; associate list excluded) |
| His gauge words quoted | PASS (both quotes match log lines 22 and 24 exactly) |
| Fit steps in order 1 words, 2 marks, 3 notes, 4 gauge; ranking not a step | PASS |
| Result table (with gauge): rows 1/2/3, first match wins, wording | PASS (row 3 adds "a Dislike on a side part", which the plan's row 1 parenthetical states) |
| "Main work only" side-part Dislike = partial at most | PASS |
| Words win over marks, stated | PASS (line 18, section 6 case F) |
| Evidence-only table | **MISMATCH, see Fix 1** |
| Like-is-weak note (117 of 152; Dislike or Unsure-with-note stronger than bare Like) | PASS |
| Tie rule (same top rating goes to Task 13 pick round, no other tie-breaker) | PASS |
| Lock: status draft for Review point 2, no lock line (intended) | PASS (section 7 and header say draft, no lock line) |
| No rating file exists in output/data-analysis | PASS (ls shows only extract-his-answers.py, his-answers-extract.csv/.log, his-ranking.csv, his-written-answers.csv) |
| Marks never called "said" | PASS |
| No postings/companies/outlook rule; pay cannot change rating | PASS |

## Six invented examples worked through the table myself
Order of rows as in file section 3 (first match wins). Each gives exactly one result.
| Ex | Inputs | Row 1? | Row 2? | Result |
|---|---|---|---|---|
| A | 4 yes, 1 supporting statement, 4 Like | no | yes | strong |
| B | impact partly, 1 supporting statement | no | no (not all yes) | partial (row 3) |
| C | impact no | yes | n/a | poor |
| D | WGU partly, Dislike on side part, no words | no (side part, no "no") | no | partial (row 3) |
| E | 4 yes, marks only | no | no (no statement) | partial (row 3) |
| F | 4 yes, words against | yes | n/a | poor |
Result: 3 distinct outcomes covered (A, B/D/E, C/F); every example has exactly one result. File's table agrees with my results for the main column.

## Mismatches and exact fixes

**Fix 1 (evidence-only table differs from the plan text).**
Plan line 202: "row 1 = a linked Dislike or words against; row 2 = no Dislike, no words against, and at least one supporting written statement; row 3 = everything else."
File section 4 says: row 1 = "A linked Dislike (on the main work) OR words against"; row 2 = "Row 1 does not match AND no Dislike on a side part AND at least one supporting written statement"; and adds a paragraph (lines 72) explaining the side-part reading.
Effect: for a type with a side-part Dislike, the plan's literal table gives poor (evidence only); the file gives partial. Example D's evidence-only cell ("partial") depends on this; under the plan's literal wording it would be "poor".
The plan's phrase "the same table without the gauge" and decision 5 support the file's reading, so the plan is ambiguous, but the file does not match the plan's wording "exactly as decided".
Exact fix, pick one (lead or Jackson decides; do not leave both):
- (a) Match the plan literally. Section 4 row 1: "A linked Dislike OR words against the type." Row 2: "Row 1 does not match AND no Dislike AND no words against AND at least one supporting written statement." Delete the paragraph at line 72. In example D, change the Evidence only cell from "partial" to "poor". Or
- (b) Keep the file's reading, and log it as an explicit interpretation of line 202 (cite decision 5 "Main work only") so Review point 2 shows Jackson that this differs from the plan's literal text.

## Non-blocking notes (no fix needed)
- The plan's Task 8 file line carries "pre-registered: true"; the file has status draft and no such marker. This is the intended draft state. Add the marker with the lock line after Jackson's yes at Review point 2.
- Example D's Evidence-only value should be re-checked after Fix 1 is decided.

## Verdict
PASS WITH FIXES: one mismatch (Fix 1), everything else matches the spec and his logged decisions.
