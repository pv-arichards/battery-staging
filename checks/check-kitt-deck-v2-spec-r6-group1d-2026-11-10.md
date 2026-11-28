Verdict: FAIL (1 conflict with the spec's own rule left; 1 "(mine)" decision without a matching question; 2 out-of-scope carry-overs unchanged)
Checker: fresh, read-only except this file, no git. 2026-11-10. Opened this session: r5 receipt, deck-v2-spec.md (Content rules, Code style, Success criteria, Open questions), reports/sections/5-docs.md (lines 8, 9, 11, 16, 57-62, 87, 104), reports/sections/1-squire.md (line 8).

python3 -I output:
  'the one write-and-record system for platform data' in 5-docs: True
  'System of record (SoR): the place treated as the true copy' in 5-docs: True
  "KITT's Fact Reader and Fact Writer are the read and write do..." in 5-docs: True
  'for Project 2030 (the PlanviewOne rebuild)' in 5-docs: True
  'his team (KITT, inside Portfolio Intelligence' in 1-squire: True (False in 5-docs, as the note names 1-squire)
  "named on other teams' dependency rows" in 5-docs: True
  ('What is still unknown', '(summary)' are the spec's own labels, not source quotes: False/False, expected)
  example vs snippet context line: exact False | ignoring quote marks True
  ex:  ...that is what 'system of record' means...   ctx: ...that is what "system of record" means...

## 1. Previous findings (r5, in scope)
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| "the product's information" (added meaning) | fixed | `the Fact Store is the one place where information is saved and kept` | "the product's" is gone. Rests on 5-docs line 57. | None |
| Door hedge dropped | fixed | `The doors are known only from other teams' plans ("named on other teams' dependency rows"); that limit goes in the Part's "What is still unknown" card.` | Limit now recorded as a rule. Note: the snippet's cards are "..." placeholders, so the rule is not shown in the snippet. | None required |
| "KITT" unexplained | fixed | `two doors that belong to KITT (your team)` | Explained on the slide. Source for "your team": 1-squire line 8, "his team (KITT". | See row 3 below ("your team" reader assumption) |
| "(summary)" meaning unexplained | partly | `The meaning of the "(summary)" label is explained once, on the roadmap slide (mine, open question 9).` | Moved to the roadmap slide, but the spec's own Check says "any listed word that is not explained in everyday words on the same slide fails." A new hire landing on the content slide fails that check. Also the decision is marked "open question 9" but Q9 does not mention it (see section 5). | Either add a one-line key to each content slide footer, or change the Check to allow the label to be explained once on the roadmap slide, and add it to Q9 |
| Context line vs example identical | fixed | python3 above | Only quote marks differ (single in spec prose, double in HTML). | None |
| Success criteria order 10 before 9 (carry-over, out of scope) | not fixed | `10. Plain words: ...` then `9. Understand as a new team member...` | Unchanged. | Swap 9 and 10 |
| Q5 "source pending" (carry-over, out of scope) | not fixed | `5. Contrast floor 4.5:1 (mine, source pending): right?` | Unchanged. | Reword once the WCAG source is saved |
Counts: 4 fixed, 1 partly, 2 not fixed (out of scope).

## 2. Phrase by phrase
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| "In Project 2030 (the rebuild of PlanviewOne)" | same meaning | `for Project 2030 (the PlanviewOne rebuild)` | Word order only. | None |
| "the Fact Store is the one place where information is saved and kept" | same meaning | `the one write-and-record system for platform data` | write->saved, record->kept, system->place (line 9 "one place where every platform write goes through"), "platform" dropped (less, not more). | None |
| "It is treated as the true copy; that is what 'system of record' means" | same meaning | `System of record (SoR): the place treated as the true copy` | Gloss of the term; line 8 calls the Fact Store the "system of record". | None |
| "Information goes in and out through two doors" | same meaning | `the read and write doors to the Fact Store` | "doors" is the source word; in=write, out=read is a plain-word swap. | None |
| "two doors that belong to KITT" | same meaning | `KITT's Fact Reader and Fact Writer` | Possessive restated. | None |
| "(your team)" | same meaning, reader premise | `his team (KITT, inside Portfolio Intelligence` | Source says "his" (Jackson). "your" assumes the reader is on KITT; deck premise is a new KITT member. Not stated in the sources for any other reader. | Record the premise in Q9 or the roadmap note |
| "the Fact Writer (in) and the Fact Reader (out)" | same meaning | `Fact Reader and Fact Writer` | Order swapped, names exact. | None |
| "(summary)" | no source needed | n/a | Label for a paraphrase. | See section 1 |
Counts: 7 same meaning (1 with reader premise), 0 added meaning, 0 no source.
Plain line (`the true copy of the facts, and the single place they are saved`): same meaning; "facts" is the source word (5-docs line 59).

## 3. Words a non-technical new hire may need to look up, not explained on the slide
- "(summary)": explained only on the roadmap slide. Fix: see section 1.
- "PlanviewOne": explained only as "the rebuild of ...". Likely known on day one. Fix: leave, or ask Jackson.
- "Project 2030": explained by "(the rebuild of PlanviewOne)". OK.
- "Fact Store", "system of record", "Fact Writer"/"Fact Reader", "KITT": explained. OK.
- "doors": a picture word, but the source's own. OK.

## 4. Example vs snippet context line
python3: exact False, ignoring quote marks True. Only difference is 'system of record' (single quotes) vs "system of record" (double quotes, needed inside HTML). PASS.

## 5. "(mine)" decisions and open questions
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Example sentence | covered | `Example of the fix (mine; ...)` | Q9 names "The example sentence's wording". | None |
| Snippet rules | covered | `Rules the snippet shows (mine, open question 9)` | Q9 lists all three rules. | None |
| "(summary)" explained once on roadmap slide | not covered | `(mine, open question 9)` | Q9 text does not mention this placement. | Add "where the (summary) label is explained" to Q9 |
| "your team" reader premise | not marked | `KITT (your team)` | Author's choice of audience word, unmarked and not in Q9. | Mark (mine), add to Q9 |
| "Check:" rule line (fresh checker lists look-up words; same slide) | not marked | `Check: a fresh checker reads every sentence as a non-technical new hire...` | An author-made test rule with no "(mine)" and no question. | Mark (mine), add to Q9 or a new question |
| Q9 "right?" | ok | `...(mine): right?` | Has the mark and a question. | None |
Counts: 2 covered, 3 not covered/not marked.

## What I tried to break
- python3 -I matched every "Traced to" quote (6 source quotes) against its named file; the 1-squire quote against 1-squire. All present.
- Compared each phrase with source lines 8, 9, 11, 16, 57-62, 104 for added claims and dropped hedges. Found none beyond the premise "your".
- Tested the "(summary)" explanation against the spec's own Check rule; found a conflict.
- Tested every "(mine, open question 9)" pointer against the Q9 text; found a gap.
- Compared the example and the snippet by script after quote normalisation.

## Not done
- Did not check card placeholders ("..."), the blockquote, the footer link, or slides outside the stated scope.
- Did not open Confluence itself; relied on 5-docs.md.
- Did not fix anything (read-only).

PASS/FAIL: FAIL. Counts: r5 findings 4 fixed, 1 partly, 2 not fixed (out of scope); phrases 7 same meaning, 0 added meaning, 0 no source; look-up words 1 open ("(summary)") plus 1 low ("PlanviewOne"); example vs snippet identical apart from quote marks; "(mine)" items 3 open.
