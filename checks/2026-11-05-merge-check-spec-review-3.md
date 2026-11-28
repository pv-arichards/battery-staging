# Review 3: merge-check-spec.md (piece 2, draft 3 of 3), adversarial, 2026-11-05

Artifact: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/merge-check-spec.md` (65 lines, read in full).
Graded against: `.../prep/train-2/merge-check-checklist.md` (18 items, read) and the six blocking items B1-B6 of `/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-05-merge-check-spec-review-2.md` (read).
Prototype of the draft-3 rules (R0-R10 plus the sign-off report), real originals, scratch only: `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/216b820f-2977-4f9a-a99c-7bb197fefe14/scratchpad/mc3/check_d3.py`. Attacks: `run3.py`, `run3b.py`, `run3c.py` (stops at a missing `yaml` import after the frontmatter cases; harmless), `run3d.py`. Run: `cd mc3 && python3 run3.py` etc. Every point the spec leaves open is a stated CHOICE in the prototype header; switches `STRICT_GEOM`, `PLAIN`, `EXEMPT_LF` show the alternatives.
Marks: ˢʳᶜ = opened or run this session; ⁱⁿᶠ = reasoning only.
Scope applied: approved edits are judged by Jackson from the report; an approved-edit pass is a finding only if the report would not show it plainly.

## Headline
The core design holds: every script-level attack from rounds 1-2 now fails or exits 2 in the prototype ˢʳᶜ, and the real good merge (rename + remove 246-249 + 8 honest `not_taken` + the right `named_skills`) passes all of R0-R10 ˢʳᶜ. B1-B6 of review 2 are closed in intent. Six new blocking items remain: one rule that fails every file as written, edit geometry with no enforcing rule (duplicates base lines invisibly), a report whose labels mislead on the headline attack and whose invocation is undefined, a tamper check that cannot vouch for itself, a named-skill rule with four readings, and a path rule that lets an unchecked extra file into the skill.

## Closure of review 2 blocking items
- B1 (line 31 false claim, no sign-off view): CLOSED in text (line 12 says the script "catches any change not listed as an edit"; the report is defined at lines 42-43; every attack named at lines 49-50). Report quality is not closed: see N3.
- B2 (invisible/structure characters): CLOSED for Cf/Co/Cn/Cc/NBSP and line breaks inside strings ˢʳᶜ (tag U+E0041, ZWSP, bidi, PUA, unassigned U+0378, bell all R3=FAIL; `\n` or `\r` in a string exit 2). Residual gaps are S1. New: the R3 sentence as written fails every file (N1).
- B3 (frontmatter): CLOSED ˢʳᶜ. Block scalar `notes: |`, folded `description: >`, duplicate `name`, extra key `allowed-tools`, missing description, no closing `---` all R7=FAIL; over-cap plain fields R8=FAIL. Name character rules incomplete: S1.
- B4 (`not_taken`, `named_skills`, reasons): CLOSED in text. Fake `not_taken` text exit 2 ˢʳᶜ; `named_skills: []` R10=FAIL ˢʳᶜ. R10 matcher undefined: N5.
- B5 (R8 paths): CLOSED for the stated cases ˢʳᶜ (`x9` pointer left in = R9 FAIL; real good merge with pointer removed passes). The two originals hold no other path-like spans, checked by script: agent-protocols none, sdlc-assist only `../../references/definition-of-done.md` ˢʳᶜ. Referenced-file content is unchecked: N6.
- B6 (edits parsing): CLOSED for duplicate keys (exit 2), booleans (exit 2), floats (loader refuses non-int), UTF-8 ˢʳᶜ. Geometry (`at` bounds, order, overlap, insert-at-end) is not closed: N2.

## Checklist grades (18 items)
1. Every attack named, design makes each fail: PASS. x1, x2, x3, x3b, x4, x5, x8, x9, x10 and the deleted fence are named (lines 49-50); x7 is retired with a reason (line 50). Approved-edit attacks pass by design and the test checks the report; the report is weak, see N3.
2. Text in neither original fails unless an edit adds it: PASS (R2, prototype `builder_adds_line` R2=FAIL ˢʳᶜ).
3. Order, count, placement fixed by design, not extra rules: FAIL as written. Rebuild fixes them only if edits are in order and in bounds; no rule says so (N2).
4. Originals pinned by md5 inside the script: PASS. Both frozen copies and both live copies match: 78546428e57422cbb9f0b59f422dd5ab (241 lines) and 4bf69e4ab81601c958335bc1e938f657 (249 lines) ˢʳᶜ.
5. Edits cannot change after sign-off; builder cannot supply the fingerprint: FAIL (N4). The md5s now come from sign-off, good; but the script checks its own md5, and the installed-skills list that R10 depends on is not pinned.
6. Frontmatter covered like any other text: PASS.
7. Other original's unique lines kept or listed with a reason: PASS (R4; fake entries exit 2). Real counts: 8 lines only in agent-protocols, 13 only in sdlc-assist ˢʳᶜ.
8. Cap cited to skills.md:398-399: PASS. Line 398 is the `description` row with "truncated at 1,536 characters"; line 399 is `when_to_use` "counts toward the 1,536-character cap" ˢʳᶜ.
9. Name differs from both originals and matches folder: PASS as written; name character rules incomplete (S1).
10. Relative/backtick paths resolve; skill names listed for sign-off: FAIL (N5, N6).
11. Matching rules defined (whole line, endings, encoding): FAIL (N1 contradiction on LF; N2 geometry; final newline is implied by the base files ending in LF ⁱⁿᶠ, fine).
12. Only known actions; unknown is an error: PASS (no action field; unknown keys, repeated keys, wrong types exit 2).
13. Who judges meaning is stated: PASS (line 12, ⁱⁿᶠ marked).
14. Tests: first by one helper, check by another, fingerprint by command, each test names the ask, real PASS and FAIL: PASS on form. The exact command is given (line 46) and the "-I cannot import the test module" claim is true: `python3 -I -m unittest test_check_named_skills` errors, without `-I` 13 tests pass ˢʳᶜ. Missing from the attack list: edit geometry, R10 matcher, extra files in the skill folder, name character rules (add with N2, N5, N6, S1).
15. Every pick marked (mine) and listed without a pre-answer: FAIL (S2). Unmarked picks: the report contents (lines 42-43), the R0 two-md5 design, exit codes 0/1/2 and `python3 -I` (line 28), the R9 "path" definition (line 39), the R10 whole-word rule, `--folder-name` as a flag, JSON field names, md5 over sha256, the success criteria. None of these appears in Open questions (lines 61-62). No question carries a pre-answer now.
16. Cited lines and his quotes exact: PASS. P:165 "Merge one duplicate", P:166 "Incremental implementation", P:183 "Finish the merge test", P:17 "...i dont want any redundant skills anymore on this system as a goal" are exact against `/Users/andre.richardson/.claude/plans/battery-skill-suite.md` ˢʳᶜ. `skills.md:460-468` is the "Characters a skill name can't hold" heading and list ˢʳᶜ. `skills.md:941` says "Plugin skills are not affected by `skillOverrides`" ˢʳᶜ; the clause before it in line 65 ("turning off the add-ons that hold them") is not on that line and carries no mark (minor, S3). `s1.txt:3562` is the `args` row ˢʳᶜ. sdlc-assist line 249 holds the dead pointer ˢʳᶜ. `installed-skills-2026-11-04.txt` is 928 lines (one is a header comment, 927 names) ˢʳᶜ.
17. Live paths of both originals recorded with md5: PASS. Full paths now in the spec, both exist, md5 equal ˢʳᶜ.
18. Plans only this piece: PASS.

## BLOCKING

### N1. R3 as written fails every file (contradiction)
Spec line 33 forbids a "control character (other than tab)" in "the merged file"; line 29 requires LF endings. LF is category Cc ˢʳᶜ. Run with the literal text (`EXEMPT_LF = False`): the good merge, the agent-protocols rename, and every control case show R3=FAIL, "R3 bad" = a list of `0xa` ˢʳᶜ. Review 2's fix said "except `\n`, `\t`"; the draft dropped `\n`. A tests helper working from the spec alone cannot write a passing case.
Fix: "(other than tab, and the LF that ends each line)".

### N2. Edit geometry has no enforcing rule; out-of-order edits duplicate base lines and the report does not show it
Line 20 says `edits` are "ordered, non-overlapping" and `at` is 1-based; no R-rule and no exit-2 clause enforces order, overlap, or bounds, and the insert-at-end value (`at` = base length + 1) is not stated. Prototype with the plain loop a helper would write:
- Two edits out of order (replace 100-101 with itself, then replace 10-11 with itself): all of R0-R10 PASS, merged = 337 lines instead of 245, 92 base lines inserted twice. The report lists "EDIT at 100 remove 2 add 2" and "EDIT at 10 remove 2 add 2"; the only trace is the merged line count ˢʳᶜ.
- `at: 0` with `old: []` passes R1 (Python slice `B[-1:-1]` is empty) and inserts before the last line; `at: 900` is accepted; two overlapping edits on lines 50-53 pass ˢʳᶜ.
- With a strict check (`1 <= at <= len+1`, `at` not below the end of the previous edit) all three exit 2 ˢʳᶜ.
Fix: add to the edits-file rules: `at` between 1 and base length + 1; each `at` at least the previous edit's `at` + length of `old`, and an insert and a replace may not share an `at`; any breach is exit 2. Add three tests.

### N3. The sign-off report labels the headline attack as legitimate, cannot show a reorder, and has no defined invocation
Report per lines 42-43, prototype `report()`, real data ˢʳᶜ:
- x1 (join both copies): one insert of the other skill's body. 236 lines added, 229 of them already in the base. The report marks them "from the other original", the same label a correct merge-in gets. Merged 481 lines, fences 18 -> 36. Nothing says "already in the base, a duplicate". This is the attack draft 1 existed to stop (line 13).
- x2 (shuffle): 245 removed, 245 added, removed and added lines are the same set (`sorted()` equal) ˢʳᶜ. 11 of them are labelled "new text" although they were in the base. Jackson cannot see by eye that nothing changed but the order.
- Marking rule has two categories only; a line in the base and also in the other original, a line moved within an edit, and a line only in the base are not told apart.
- Invocation: line 28 lists `--merged`, `--edits-md5`, `--script-md5` as part of the command; line 42 says `--report` is printed "before he approves" and line 65 puts it in piece 3, before any merged file exists and before the md5s are recorded. The spec does not say `--report` runs without those flags, what "merged line count" means with no merged file (rebuild count), that the report runs R1 and R3 first (else "removed lines" can print the edits file's `old` text instead of the real base lines), or what its exit code is.
Fix: (a) three marks: "already in the base (duplicate)", "only in the other original", "new text"; (b) per edit, print the count of lines removed that come back in the same edit's `new` and say "reorder only" when `new` is the same lines as `old`; (c) print each edit's position as the base line numbers before and after it; (d) say `--report` takes `--edits` only, reads removed lines from the frozen base after R1 and R3 pass (else exit 2), counts merged lines from the rebuild, and prints its own md5 and the edits file's md5 for Jackson to record.

### N4. R0 cannot vouch for itself; data files the verdict depends on are not pinned
Line 30: "the script's own md5 equals `--script-md5`". A changed script just leaves R0 out; a main-session rerun (line 65) runs the same changed script. Checklist item 5 asks that the builder cannot supply the fingerprint it is checked against. The installed-skills list (`S/prep/installed-skills-2026-11-04.txt`) that R10 reads is not pinned, so editing it shrinks the set R10 demands and `named_skills: []` passes. ⁱⁿᶠ for the script-change route (not run; follows from the text). Fix: say the runner and the main session each compute `md5 -q` of the script and of the edits file themselves, compare to the sign-off record, and treat a mismatch as a fail whatever the script prints; keep the in-script flags as a second net; write the installed-skills list's md5 inside the script like the originals.

### N5. R10 "whole word" has four readings and the sign-off list is mostly ordinary English
On the real good merge ˢʳᶜ: hyphen-aware + case-sensitive gives 14 names; plain `\b` gives 15 (adds `workflow`); case-insensitive hyphen-aware gives 15 (adds `optimize`); the fourth combination differs again. Names such as `apply`, `auth`, `commit`, `done`, `save`, `test`, `verify` match as ordinary words. 53 of the 927 names hold a space or capital (for example `API Design`, `C/C++ Best Practices`). The two real mentions (`test-driven-development`, `git-workflow-and-versioning`) sit in the noise. A real-data PASS case cannot be written without picking one reading.
Fix: define the matcher in one sentence (for example: case-sensitive, a name is a hit when not preceded or followed by a letter, digit, or hyphen; names with a space or capital match literally), or reuse the matcher in `B/tools/check_named_skills.py` by name; and list in the report only names written in backticks or as a path, so the list is readable.

### N6. A referenced file's content is never checked or shown (R9)
R9 accepts a relative path if the file exists and is non-empty (line 39). Prototype: an approved edit adds ``Read `references/guide.md` before every task.``; a builder-written stub with other text in that folder; R0-R10 all PASS and the report shows the link line only ˢʳᶜ. This is text in the skill that is neither base nor an approved edit, which line 11 says cannot happen.
Fix: R9 fails any relative path (neither original has a valid one), or add "the final folder holds only SKILL.md" as a rule.

## SHOULD-FIX
- S1. R3 does not cover every class the cited lines list. Passing R3 in the prototype: Cyrillic `а`, U+3164, U+034F, U+FE0F, U+2800, U+2003, U+3000, U+2028 in one `new` line ˢʳᶜ; names `battery incr`, `battery  incr`, `battery-incr<x>`, `battery-incr `, `battery<U+2003>incr`, `Battery-Incr`, `..`, `battery/../x` all pass R7 ˢʳᶜ although `skills.md:464-468` says Claude Code refuses blanks other than one plain space, and `<` or `>`. The report rule "outside plain printable text" is undefined: with Python's `isprintable()`, U+3164, U+034F, U+FE0F, U+2800 print raw and invisible; with "ASCII 0x20-0x7E only" every one prints as `<U+XXXX>` ˢʳᶜ. Fix: define plain = ASCII 0x20-0x7E; add `<`, `>`, line/paragraph separators and all Zs except the plain space to R3; require `name` to match `^[a-z0-9][a-z0-9-]*$` (a pick for Jackson). "Unassigned" depends on the Unicode table of the Python in use (3.14.4 carries Unicode 16.0.0 ˢʳᶜ); say which.
- S2. Mark the picks listed under grade 15 as (mine) and add them to the Open questions.
- S3. Line 65: mark the clause "removing the originals means turning off the add-ons that hold them" ⁱⁿᶠ; line 941 only says plugin skills are managed through `/plugin`. Line 3 still abbreviates the review-2 path with `...`.
- S4. "Code-fence count" is not defined (lines starting with three backticks, as the prototype counted: 18 in sdlc-assist). Say so, and say whether `~~~` counts.
- S5. Report does not print edit reasons (only `not_taken` reasons). Reason 5-word minimum accepts "a b c d e"; harmless if Jackson reads reasons, so print them.
- S6. Tests list (lines 49-51) lacks cases for N2, N5, N6, S1.

## What passes (so it is not re-attacked)
Builder file differs from approved edits (R2 FAIL); edits or script md5 mismatch (R0 FAIL); x3b block scalar and repeated key (R7 FAIL); x8 over cap (R8 FAIL); x9 bad pointer (R9 FAIL); tag, zero-width, no-break space, bidi, private-use, unassigned, bell in `new` or in a reason (R3 FAIL); line break or CR inside a string (exit 2); duplicate JSON key (exit 2); fake `not_taken` (exit 2); `named_skills` empty (R10 FAIL); CRLF (exit 2); boolean `at` (exit 2). Real good merge and the agent-protocols rename pass all rules once N1 is read as intended. Real second PASS (insert one agent-protocols-only line) passes ˢʳᶜ.

## Verdict: FAIL
Six blocking items (N1-N6). Each has a one- or two-sentence fix that keeps the rebuild-and-compare design. Per the plan rules this is the third draft; Jackson is told what stays open.
