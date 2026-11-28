# Receipt: engineer-type-map Task 5 (independent check)

Date: 2026-11-03
Plan: `/Users/andre.richardson/Documents/jackson-richards/engineer-direction/input/ideas/engineer-type-map-plan.md`, section "Task 5: Extract his answers into one table" (checker: a different agent from the owner)
Checker: independent agent (Claude Haiku 5.5). Did not write the extract script or the CSVs. Did not read the owner's script logic; used only its paths (grep) and a re-run in scratchpad.

## Verdict

**PASS WITH FIXES**

Everything Task 5 asks the checker to compare matches byte-for-byte: row counts, marks, notes, full item wording, written answers (trailing space included), ranking order, and the log counts. Two findings need a decision before Task 6 relies on the marks (see Findings 1 and 2). Neither is an extract error.

## Commands run

Nothing was written to the project except this receipt. All scripts ran inline with `python3 -I -B` (stdin heredoc). No script was saved.

1. Read the plan Task 5 section, `HANDOFF.md`, `drafts/questionnaire-answers-2026-11-02.md`, `drafts/jackson-questionnaire-2026-11-02.md` (all 412 lines), and the four output files. ˢʳᶜ
2. Raw-format probe of both source files (line endings, BOM, NUL, pipe counts per table row). Output: questionnaire 157 table rows with 7 cells (152 items + 5 header rows) and 9 rows with 2 cells (C3 choices and header); answers file 155 table rows with 3 cells (152 items + 3 header rows); no CRLF, no BOM, no NUL.
3. Source parse, independent of the owner's script (`python3 -I -B -`). Output:
   - questionnaire items: 152 (A 53, B1 36, P 30, C1 23, C2 10); C3 choices: 8; "Question:" lines: 9; company question: `Say what you want in your own words.`
   - answers marks: 152 (Like 117, Unsure 26, Dislike 9); written answers: 10; ranking lines: 8; header `Counts: 152 marked. Like 117, Unsure 26, Dislike 9.`
   - IDs in answers vs questionnaire: no duplicates, no extras, no missing.
   - shortened statements in the answers file: 15 (each an exact prefix of the full questionnaire statement, length 110); statement mismatches that are neither equal nor prefix: 0.
   - notes non-empty: 29; notes with leading or trailing space: 0. Written answers ending with a space: D9 only.
4. Re-run of the owner's script in scratchpad only. The copy's OUT path was redirected to `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/34f5e862-05c4-460a-95a1-6e2d39a3fd81/scratchpad/t5-repro`. Output: the script exits 0 and its log says `RESULT: PASS`. `cmp` against the project files: all four outputs IDENTICAL. The project output folder was not touched.
5. Independent comparison of the project CSVs and log against the source parse. Output:
   - marks CSV: 153 records (header + 152); header `row,source_id,item_wording,mark,note`; mark counts Like 117, Unsure 26, Dislike 9; per-row mismatches (row number, source_id order, full wording, mark, note): 0; 15 wordings differ from the answers file's shortened text (exactly the 15 shortened items); no multi-line fields; no BOM, no CR, trailing newline present.
   - written CSV: 11 records (header + 10); header `row,question,his_exact_text`; every question equals the questionnaire wording (D1 to D9 "Question:" lines, pride = company question); every text equals the answers-file text byte-for-byte; row 9 keeps its trailing space in both.
   - ranking CSV: header `rank,wording`; 8 rows, ranks 1 to 8; order = answers-file ranking; wording set = questionnaire C3 choice set (8 distinct). Order: My job is secure. / My work leaves room for the rest of my life. / I get better at my craft. / My work serves a cause I believe in. / I take on very hard problems. / I decide how I do my work. / I build something of my own. / I lead other people.
   - log: every count checked against the independent computation: marks 152, Like 117, Unsure 26, Dislike 9, written 10, ranked 8, full wording found 152, marks matched 152, shortened 15, notes non-empty 29, notes with trailing space 0, written with trailing space 1. The header counts line is present. Log mismatches: 0.

Result of check 5: 0 failures.

## Checks against the plan's list

| Plan requirement | Result |
|---|---|
| Row counts 152; Like 117, Unsure 26, Dislike 9 | PASS (CSV and log) |
| 10 written answers, 8 ranked lines | PASS |
| Every mark byte-for-byte (note column) | PASS, 152 of 152 |
| Full item wording matches the questionnaire file (not the shortened answers-file text) | PASS, 152 of 152; 15 shortened source texts correctly replaced |
| Written answers byte-for-byte incl. trailing spaces | PASS, 10 of 10 |
| Ranking order | PASS |
| Log file matches | PASS (all 12 counts) |
| Extra `source_id` column allowed | Noted, accepted |
| Owner's script reproduces the outputs | PASS (byte-identical re-run in scratchpad) |

## Findings with fixes

1. **Writer flag inside three statements (not an extract error).** Statement cells for B1.2, B1.3 and B1.24 contain `[HW-ADJ-unconfirmed]`. All three were marked Like. The questionnaire says the opposite of its own layout: line 104 of `drafts/jackson-questionnaire-2026-11-02.md` reads "Writer flags sit in the Source column, not in the answer cells." The CSV copies the statement cell exactly, so it passes the plan's rule, but Jackson's Like on these three may rest on a tag he was not supposed to see. Whether he saw it is ⁱⁿᶠ. Fix: read the stored item text in the live artifact (`claude.ai/artifact/2ZSKU5Z8rdhTCkPCSFd2WS`) to see whether the tag was displayed. If it was, ask Jackson whether the tag changed his Like. If it was not, move the tag to the Source column in the questionnaire and re-run this check. Do not strip it from the CSV by hand.

2. **Provenance not checked (scope limit).** This check compares the CSVs to the two drafts files, as the plan asks. It does not compare the drafts with what the artifact currently holds. The answers file says it was read "after Jackson said 'done'", and its ranking "was redone after the bug fix", so the saved answers may not match the artifact's store. ⁱⁿᶠ. Fix: run `Artifact` read on `claude.ai/artifact/2ZSKU5Z8rdhTCkPCSFd2WS`, compare its stored 152 marks, 29 notes, 10 written answers and 8-line ranking with the CSVs, and write the result as a second receipt. Not done here.

3. **Shortened source text (handled, FYI).** 15 statements in the answers file are cut at 110 characters with no ellipsis (for example A14 ends "lang"). The CSV uses the full questionnaire wording, as the plan requires. Any later task that reads the answers file directly will see the truncated text. Fix: have later tasks read `his-answers-extract.csv`, not the answers file.

## What this receipt does not prove

- Not checked: the artifact store (Finding 2).
- Not checked: whether the item statements were displayed to Jackson with the tags shown in Finding 1.
- The owner's `log` line `RESULT: PASS` was not used as evidence. The verdict above comes from my own parse and comparison.
