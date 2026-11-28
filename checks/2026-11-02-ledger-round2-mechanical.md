# Ledger round 2, mechanical audit, 2026-11-02

## Opened
- drafts/ledger-2026-11-02.md (all 130 lines)
- drafts/engineer-direction-record.md (all 208 lines)
- drafts/questionnaire-answers-2026-11-02.md (lines 1-60 read; ranking and Dislike/Unsure tables used; marks cross-checked against raw JSON)
- GLOSSARY.md (all 9 lines)
- Raw JSON: db/answers/*.json (all 152 loaded by script), db/texts/*.json (D1-D9, pride)
- Before-copy: scratchpad/ledger-before.md (rows S01-S23, diffed by script)
- drafts/jackson-questionnaire-2026-11-02.md (grep only, for HW-ADJ tags), drafts/example-project-anti-stagnation-2026-11-02.md (grep only), existence of process-map and process-diagnosis files
## Not opened
- Anything in checks/ other than this receipt. The ranking value was taken from the brief, not from a store file.

## 14 findings (0 high, 2 med, 12 low)

Note: S32 compared character for character including the trailing space: EXACT (the cell keeps the space, line 42 shows two spaces before the pipe).

## Checks
| # | Check | Result |
|---|---|---|
| 1 | S01..S51 contiguous, 6 columns, labels valid | PASS |
| 2 | Every quote verbatim in record at the R line given; S24-S48 exact vs raw JSON | PASS |
| 3 | Every S, R, range and item ID resolves and matches its sentence and mark | FAIL (F4, F10) |
| 4 | Section 1b counts, nine Dislike IDs, ranking order | PASS |
| 5 | Section 2 record lines, Relates-to, quoted phrases | FAIL (F3) |
| 6 | Section 3 references and classifications | FAIL (F4) |
| 7 | Header counts, left-out lines, label definitions | FAIL (F2, F5, F6, F8) |
| 8 | Markdown structure, pipes, quotes, typos | PASS (duplicate words on lines 27 and 37 are in his verbatim quotes; F9 is a style item) |
| 9 | GLOSSARY.md traceable, quotes verbatim | PASS |
| 10 | S01-S23 quote and label identical to before-copy | PASS (dates and two Topic cells differ: S03, S13) |
| 11 | Out-of-order list complete | FAIL (F1) |

## Findings
- F1 MED, line 7. Heading omits S22/S23. Record R143 order is S20, S21, S23 ("So I have a great interest..."), then S22 ("I am not convinced..."). Fix: replace "except S18 and S19, and S45 to S48;" with "except S18 and S19, S22 and S23, and S45 to S48;".
- F2 MED, line 5 (and rows S03, S37, S38, S39, S45-S48, S51). STATED is defined as "his own view or fact" but is used for his questions and "I do not know this" replies. Fix: "STATED (he said it as his own view or fact; also used for his questions and for his \"I don't know what this is\" replies)".
- F3 LOW, line 96. Relates-to "S40-S44" is wrong: S41 ("would be excited only for the cap feather") and S44 ("if i must") do not carry "wouldnt be excited"/"not excited". Fix: "S40, S42, S43".
- F4 LOW, line 122. Lists B1.2 and B1.24 as tagged HW-ADJ-unconfirmed but omits B1.3 (Like, same tag). Fix: "A13, A16, C1-22, B1.2, B1.3 and B1.24 Like (B1.2, B1.3 and B1.24 are tagged HW-ADJ-unconfirmed in the item text)".
- F5 LOW, line 3. Left-out list omits R206 (Jackson: "find all the fixes iteratively and exhaustively and not some each rounf"), a process instruction. Fix: add "R206 (a process instruction about the audit loop)" to the list.
- F6 LOW, rows S45-S48 (lines 55-58). "Not understanding the item, not a preference" is a reading without the MY-READING tag required by line 3. Fix: end each Note with "(MY-READING)" after "not a preference".
- F7 LOW, line 23 (S13 Topic). "Dislike: aviation (boring)" breaks the naming of S05/S14/S17 ("Don't N") and collides with the Dislike mark. Fix: "Don't 2 (aviation, boring)"; the Note already says the heading is the assistant's.
- F8 LOW, line 3. "S49 to S51 added after the round 1 audit": not establishable from the permitted files (record R205-208 does not say when S49-S51 were added). Fix: "S49 to S51 were added at the end so the IDs did not shift" (drop the audit claim).
- F9 LOW, lines 11-33 vs 34-58 vs 59-61. Quote cells are wrapped in double quotes for S01-S23 and S49-S51 but not for S24-S48. Fix: wrap S24-S48 in double quotes, or add to line 3: "S24 to S48 are unquoted."
- F10 LOW, line 14 (S04 Note). Hardware-rows list includes S18 and S21 but their own cells do not say hardware (S18 only via the paste, example-project file line 42 "Hardware options"), and it omits S29 and S49. Fix: "(rows that raise hardware: S08, S17, S20, S23, S28, S29, S49; S18 and S21 raise it through the paste and the sensor idea)".
- F11 LOW, line 13 (S03 Topic) vs before-copy. Topic changed from "Likes (his question)"; fine, but Date text for S01-S04 also changed ("pasted; draft date not recorded"). Not an error; listed because brief asked every difference. Fix: none needed.
- F12 LOW, line 3. "R165-198" for S24-S48: rows come from R167-197; R165 is a heading and R198 is the ranking (no row). Fix: "from R167-197".
- F13 LOW, line 66. "(R203)" cites the record note, which says the order was re-read at "version 21"; the ranking itself is not checkable from the ledger. Fix: none needed; noted for completeness.
- F14 LOW, line 93 (section 2). Labeled MY-GUESS but the record line (R145) calls it "Likely reading, NOT confirmed". Fix: label MY-READING, or keep and note "record calls it a likely reading".
