Verdict: FAIL (0 blocking; 2 summary-line additions, 1 missing open question for the example sentence, 1 numbering defect not fixed)
Checker: fresh, read-only, no git. Date 2026-11-10. Opened this session: r3 receipt, the spec (Content rules, Code style, Success criteria, Open questions), reports/sections/5-docs.md.

Python (python3 -I) output:
  quote in spec True in source True
  url spec True url src True
  blockquote exact True
  fences 2
  "Project 2030 (the PlanviewOne rebuild)" in source True ; "Project 2030 (the rebuild of PlanviewOne)" in spec True

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| r3-1 snippet link text "ADR-0021" / ADR aside | fixed | `<a href="https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850">the team page that sets out the Fact Store's job</a>` | ADR and the "Not stated" aside are gone from the snippet; link text is everyday words. | None for this item (see new item on "team page"). |
| r3-2 unmarked "door" | fixed | `like one door into a building (comparison, mine)` | Marked in snippet context line and in the Example sentence. Plain line no longer says "door". | None. |
| r3-3 look-up words | partly | `it goes in through the Fact Store` | Product now named ("Project 2030 (the rebuild of PlanviewOne)"). "Fact Store" is named but the line only implies what it is. | Add four words: "the Fact Store, the single entry point". Words still to look up: "Fact Store" (partly explained by use), "Project 2030" (named, not explained beyond "the rebuild of PlanviewOne"), "PlanviewOne" (company product, probably known). |
| r3-4 blockquote and URL | fixed | `<blockquote>"authoritative fact system of record and single write substrate"</blockquote>` | python3: quote and URL identical to 5-docs.md line 8. | None. |
| r3-5 "(summary)" lines add meaning | partly | `That way there is one copy that counts as the real one.` | "everyone trusts" removed. Two new additions below. | See next two rows. |
| (summary) added meaning: "That way" | not fixed | `That way there is one copy that counts as the real one.` | "That way" states a cause (entering through one route produces one real copy). Source states two separate attributes in one list: "system of record" and "single write substrate". Cause not stated. "copy" for "place": source gloss is "the place treated as the true copy" (5-docs line 62). | Replace with "It is also the one place treated as the true copy." |
| (summary) added meaning: "The team calls that copy" and "anyone" | not fixed | `The team calls that copy the "system of record".` and `every time anyone adds or changes information` | Source never says the team uses this phrase; it is a quote from ADR-0021 (author not stated as the team). "anyone" is not in the source ("single write substrate" says nothing about who writes). "authoritative" gloss ("counts as the real one") is not in the sources; only "system of record" is glossed. | Use "The page calls it the 'system of record'." Drop "anyone": "every time information is added or changed". Say "treated as the true copy" for both. |
| (summary) added meaning: plain line | partly | `the one copy that counts as the real one, and the only way in for new or changed information.` | "single" rendered as "only way in"; "fact" and "authoritative" are not glossed in any source. Closer than r3 but still a reading. | "the place treated as the true copy, and the single way new or changed information is written." |
| Link text "the team page that sets out the Fact Store's job" | not fixed | `the team page that sets out the Fact Store's job` | New. Source (5-docs line 8) only calls it "ADR-0021" in space PSP0; nothing says it is a "team page". "sets out the job" is a gloss of "authoritative ... for Project 2030". | "the page about the Fact Store (ADR-0021)" is not allowed by r3; use "the Fact Store page in space PS-P0". |
| Every comparison marked | fixed | `like one door into a building (comparison, mine)` | Only one comparison in the Example and snippet; marked. No other comparison found in my scope (cards are "..."). | None. |
| Every (mine) decision has an open question | partly | `Example of the fix (mine): ...` and `9. The snippet's rules (plain line under any quote with a technical term; link text in everyday words; a team term's meaning only from a source) (mine): right?` | Q9 covers the rules, Q8 the 20px. No question covers the Example sentence itself (wording, "one door" comparison choice, "Project 2030 (the rebuild of PlanviewOne)" gloss) or the title "What is the Fact Store for?" (marked "for example"). Q9 and the rules paragraph agree ("mine, open question 9"). | Add Q10: "Example sentence and its door comparison (mine): right?" |
| Numbering: Success criteria | not fixed | `10. Plain words: ...` then `9. Understand as a new team member ...` | Lines 116-117 run 8, 10, 9. Open questions 1-9 are in order. | Swap 9 and 10. |
| Fences intact | fixed | ` ```html ` ... ` ``` ` | python3: 2 fence markers; opens line 76, closes line 88. Snippet tags balanced by reading. | None. |
| Out of scope but unchanged | not fixed | `5. Contrast floor 4.5:1 (mine, source pending): right?` | Same stale text as r3 (the spec cites the WCAG source earlier). Not in this check's scope. | Reword "(mine; WCAG 1.4.3 source saved)". |

## Look-up list (non-technical new hire), example sentence, snippet context line, plain line, link text
- "Project 2030": named, glossed only as "the rebuild of PlanviewOne"; a new hire may not know the project. Fix: keep, it is the source's own naming.
- "PlanviewOne": company product; likely known on day one.
- "Fact Store": named, explained only by use. Fix: add "the single entry point".
- "system of record": explained on the same slide ("one copy that counts as the real one"), term after idea. OK.
- In the blockquote: "authoritative", "fact", "single write substrate": plain line covers the meaning; "fact" not covered. Fix: gloss in the plain line or in a card.
- "the team page", "ADR": "ADR" no longer appears in the reader-facing snippet. OK.
- "KITT" (not in these lines): not checked.

## What I tried to break
- python3 -I match of the quote, URL, blockquote form and project name against 5-docs.md: all match.
- grep of 5-docs.md for any statement that the team uses "system of record" or that the page is a "team page": none found (line 62 only defines SoR; line 8 only calls the page ADR-0021).
- Read each "(summary)" line against the source word by word: "That way", "The team calls", "anyone", "only way in" found as additions.
- Checked every comparison for a "(comparison, mine)" mark: one comparison, marked.
- Looked for an open question per (mine) mark: Example sentence has none.
- Checked fences (2) and criteria and question numbering: criteria 10 before 9.

## Not done
- Did not check the "..." card placeholders (empty).
- Did not check other spec sections (layout, colours, testing).
- Did not re-run contrast or WCAG checks.
- Did not check whether the page 8657993850 itself calls the Fact Store the "system of record" beyond what 5-docs.md quotes (Confluence not opened; relied on the section file).

PASS/FAIL: FAIL. Counts: 6 fixed (link text, door mark, blockquote/URL, comparisons marked, fences, 20px/Q8 carried), 4 partly (look-up words, summary lines/plain line, (mine)-to-question coverage), 4 not fixed (summary additions "That way"/"The team calls"/"anyone", link text "team page", criteria numbering, stale Q5 out of scope).
