---
title: "Check: Task 7, rule for linking his answers to types"
type: check
created: 2026-11-03
checked: knowledge/synthesis/answer-linking-rule.md
spec: Task 7 in engineer-type-map-plan.md, "Decisions he made before sign-off", engineer-type-map-design.md, knowledge/_meta/log.md (incl. Review point 1)
verdict: PASS WITH FIXES
---

# Verdict: PASS WITH FIXES

The file matches the Task 7 spec on every required item. One gap: the file's "Points Jackson can change at Review point 2" list has 3 items, but 4 more choices are written as settled that no decision of his covers. Spec compliance only; quality not assessed. Files opened this session: the rule file, the plan (lines 1-60, 170-235), the design (whole), the log (whole), `his-answers-extract.csv` (grep), `engineer-type-list.md` (grep).

## Item-by-item

| Spec item | Result | Where in the rule file |
|---|---|---|
| Design requirement 1: every link needs a source | MATCH | "The three requirements" 1 |
| Design requirement 2: every link checked by a second agent | MATCH | requirement 2; "Checking, in the order it happens" |
| Design requirement 3: every link visible to him | MATCH | requirement 3 (`links-by-type.md`, Review point 4, matches plan line 233) |
| Link definition: one row, exact wording, type slug, one-sentence plain reason, source row | MATCH | "What a link is" (also adds mark, strength, verdict) |
| Strength direct / partial, short test for each | MATCH | "Strength of a link", test for each |
| Left out: the 4 not-understood items, not linked until re-marked | MATCH | "What is never linked" 1. The four wordings match extract rows 10, 13, 23, 26 (each note says idk/dk/idu). |
| Left out: 3 questions he asked back, not linked as preferences | MATCH | item 2. The customers/clients question matches extract row 29. |
| Left out: complaints about the process and the questionnaire format | MATCH | item 3 |
| Ranking of the eight lines not linked, not a fit step, background in the map's opening only, reason (his order, my wordings, lines describe what he gives up) | MATCH | item 4 |
| "Said" only for his exact words; marks labelled "marked" | MATCH | "How his marks and notes are linked"; "How his written words are linked" |
| No item or statement codes | MATCH | Grep for code patterns found none. Rows are identified by plain row number 1-152, as plan line 161 requires. The extract's `source_id` codes (A9, P3...) are not used. |
| Status draft for Review point 2, no lock line | MATCH | Frontmatter `status: draft`; "Status: draft for Review point 2." The closing sentence describes what happens after his yes. It is not a lock line. |
| Batch sizes (10 marks, last batch 2) | MATCH | Plan lines 225-226 (152 = 15 x 10 + 2) |
| Type count 32 | MATCH | `engineer-type-list.md` row 32 aerospace-engineer; log Review point 1 |

## Mismatch: choices written as decided that Jackson has not decided

The file lists three choices he can change (question-phrased statements; conditions of work with no source row; the "unclear" direction). All three are real and not decided by him. The list is incomplete. These four are also written as settled, and no log entry, plan decision or design sentence covers them:

1. **Checker cannot tell direct from partial: mark "partial".** This default changes how a Dislike is treated under the fit rule (main work vs side part). It appears in neither the plan nor the log.
2. **Items about job levels link to no type.** His quote ("job levels dont matter at all for this work", log, Review point 1) answers a question about senior paths (tech lead, architect, staff engineer) and says levels are left off the map entries. Applying it to questionnaire items is the assistant's extension.
3. **Items about managing or leading people link to no type.** The design's scope boundary puts people-manager roles out of scope, so this is close to spec. The rule goes further, though, by keeping his mark "shown in the map's background". Neither the plan nor the design says that.
4. **Where his words and his marks disagree, both links are written and the words row is labelled "words and marks disagree".** The design says his words weigh most, but the labelling and the both-rows procedure are the assistant's choice.

Minor additions beyond the spec, not decisions: the source row must include "a short exact quote"; the left-out list adds "his instructions ... to the assistant". Both are consistent with the spec and need no fix.

## Exact fixes

1. In "Points Jackson can change at Review point 2", add four bullets:
   - "Whether a link the checker cannot sort into direct or partial defaults to partial, as written."
   - "Whether items about job levels link to no type, as written (your 'job levels dont matter' answer was about senior paths; this extends it to questionnaire items)."
   - "Whether items about managing people link to no type and keep their mark only in the map's background, as written."
   - "Whether, when your words and marks about a type disagree, both links are written with the words row labelled 'words and marks disagree', as written."
2. Alternatively, mark each of the four in its own section with "proposal, awaiting his yes". This matches the plan's rule at line 346 that proposals carry his answer before the status changes.
3. In "How his marks and notes are linked", delete "His mark is still kept in the extract and shown in the map's background" or move it into fix 1's bullet. The spec only allows the ranking to appear in the map's opening.

No other change needed.
