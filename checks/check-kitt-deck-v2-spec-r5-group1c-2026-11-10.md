Verdict: FAIL (1 added meaning left in the example sentence; 1 hedge dropped; 2 out-of-scope carry-overs unchanged)
Checker: fresh, read-only except this file, no git. Date 2026-11-10. Opened this session: r4 receipt, deck-v2-spec.md (Content rules, Code style, Success criteria, Open questions), reports/sections/5-docs.md (lines 8, 9, 11, 16, 57-62, 87, 104).

Python (python3 -I) output:
  'the one write-and-record system for platform data' in source: True
  'System of record (SoR): the place treated as the true copy' in source: True
  "KITT's Fact Reader and Fact Writer are the read and write do..." in source: True
  'for Project 2030 (the PlanviewOne rebuild)' in source: True
  identical exact: False | identical ignoring quote marks: True
  fences 2
  doors in source: True | "comparison, mine" in example: False
  link text ['the Fact Store page']
  ADR-0021 Fact Store title in src: True
  blockquote in src: True

## 1. Previous findings (r4)
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| r4 "That way" (cause not stated) | fixed | `It is treated as the true copy; that is what 'system of record' means.` | "That way" gone. Sentence now rests on 5-docs.md "System of record (SoR): the place treated as the true copy." | None. |
| r4 "The team calls" / "anyone" | fixed | `Information goes in and out through KITT's two doors` | Neither phrase remains in the example or snippet. | None. |
| r4 plain line ("only way in", reading) | fixed | `In everyday words: the true copy of the facts, and the single place they are saved. (summary)` | Now rests on "system of record" gloss and "single write substrate" / "one place where every platform write goes through" (5-docs line 9). "authoritative" is dropped, not added. Small note: "facts" is the source's own word ("Fact: a saved record of data", line 59). | None required. |
| r4 link text "team page" | fixed | `<a href="https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850">the Fact Store page</a>` | 5-docs line 87 names it "ADR-0021 Fact Store". python3: True. | None. |
| r4 "Fact Store" not explained | fixed | `the Fact Store is the one place where the product's information is saved and kept` | Explained in everyday words in the same sentence (but see new finding on "product's"). | See row below. |
| r4 door comparison unmarked / every comparison marked | fixed | `KITT's two doors` | "doors" is the source's own word (line 16: "the read and write doors"), so it is not a comparison and needs no mark. python3: "doors" in source True. | None. |
| r4 no open question for the example | fixed | `9. The example sentence's wording and the snippet's rules (plain line under any quote with a technical term; link text in everyday words; a team term's meaning only from a source) (mine): right?` | Q9 now names the example sentence. Content rules say "Example of the fix (mine; ...)" and Code style says "(mine, open question 9)". Consistent. | None. |
| r4 blockquote and URL exact | fixed | `<blockquote>"authoritative fact system of record and single write substrate"</blockquote>` | python3: True. URL matches line 8 page 8657993850. | None. |
| r4 fences | fixed | two ``` markers | python3: 2. | None. |
| r4 success criteria numbered 8, 10, 9 | not fixed (out of scope) | `10. Plain words: ...` then `9. Understand as a new team member ...` | Still out of order. | Swap 9 and 10. |
| r4 Q5 "source pending" stale | not fixed (out of scope) | `5. Contrast floor 4.5:1 (mine, source pending): right?` | Spec line 59 now says the WCAG source is saved and checked. | Reword "(mine; WCAG 1.4.3 source saved)". |

Counts r4: 9 fixed, 0 partly, 2 not fixed (both out of scope, unchanged).

## 2. Example sentence, phrase by phrase
python3 check: all four "Traced to" quotes are in 5-docs.md word for word (output above).

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| "In Project 2030 (the rebuild of PlanviewOne)" | same meaning | source: `for Project 2030 (the PlanviewOne rebuild)` (line 8) | Word order only. | None. |
| "the Fact Store is the one place where ... information is saved and kept" | same meaning | source: `the one write-and-record system for platform data` (line 57) | write -> saved, record -> kept, system -> place (line 9 "one place where every platform write goes through"), data -> information. | None. |
| "the product's information" | added meaning | source: `the one write-and-record system for platform data` (line 57); line 11: `It stores facts only: "It is not the calculation store."` | Source says "platform data", not "the product's information". Platform and product are not the same word and the source does not say they are. "information" with "the product's" also reads as everything the product holds; line 11 says only facts, with calculated data kept elsewhere. | Drop "the product's": "the one place where information is saved and kept." Adds nothing. Or ask Jackson whether "platform" may be glossed. |
| "It is treated as the true copy" | same meaning | source: `System of record (SoR): the place treated as the true copy` (line 62); line 8 calls the Fact Store the "system of record" | The gloss is for the term, applied to the Fact Store by line 8. | None. |
| "that is what 'system of record' means" | same meaning | source: `System of record (SoR): the place treated as the true copy` | Term after idea, as the rule asks. | None. |
| "Information goes in and out through KITT's two doors: the Fact Writer (in) and the Fact Reader (out)" | same meaning (one hedge dropped) | source: `KITT's Fact Reader and Fact Writer are the read and write doors to the Fact Store (named on other teams' dependency rows).` (line 16); line 104: `No page found for the "Fact Reader"/"Fact Writer" design by name.` | write = in, read = out, two named. The source adds "(named on other teams' dependency rows)" and says no design page was found; the sentence states it flat. Meaning of the doors is the same; the certainty level is stronger. | Add to the slide's "What is still unknown" card (or the inventory) that the doors come from other teams' dependency rows. Not a blocker for the sentence. |
| "(summary)" | no source needed | n/a | Label for a paraphrase. | None. |

Counts r5 sentence: 5 same meaning, 1 same meaning with hedge dropped, 1 added meaning, 0 no source.

## 3. Words a non-technical new hire may need to look up (not explained on the slide)
- "KITT": never explained in the context line or plain line. Fix: first mention "KITT (the team that builds the Fact Store's doors)" only if a source states that; else show the unknown in a card.
- "PlanviewOne": company product; explained only as what is being rebuilt. Likely known on day one. Fix: leave, or ask Jackson.
- "Fact Writer" / "Fact Reader": explained by "(in)" and "(out)". OK.
- "Project 2030": explained as "the rebuild of PlanviewOne". OK.
- "Fact Store", "system of record": explained in the sentence. OK.
- "(summary)": a new hire may not know it means "this line is our paraphrase". Fix: footer note on the slide, or let the deck legend say it once.
- "facts" in the plain line: source gloss is "a saved record of data"; everyday "facts" is close enough. Low.

## 4. Context line vs example sentence
Identical apart from quote marks: python3 says exact False, ignoring quote marks True. The only difference is 'system of record' (single quotes, in the spec prose) against "system of record" (double quotes, inside HTML). PASS for this item.

## What I tried to break
- python3 -I matched every "Traced to" quote, the blockquote and the URL against 5-docs.md: all present word for word.
- Read each phrase of the example against the source line by line; found "product's" has no source ("platform" is the source word) and line 11 narrows what the store holds.
- Checked line 16 and line 104 for hedges the sentence drops: found both.
- Searched the example and snippet for any leftover "door ... (comparison, mine)" mark: none, and "doors" is the source's word, so not a comparison.
- Checked link text against 5-docs.md titles: "ADR-0021 Fact Store" (line 87) supports "the Fact Store page".
- Checked Q9 against the "(mine)" marks in Content rules and Code style: consistent.
- Compared context line and example by script after normalising quote marks.

## Not done
- Did not check the "..." card placeholders, the h2 title "What is the Fact Store for?", or the footer wording "Sources:" (outside the stated scope).
- Did not open Confluence page 8657993850 itself; relied on 5-docs.md as the source.
- Did not check other spec sections (layout, colours, tests). Success-criteria numbering and Q5 were only seen, not fixed.
- Did not check whether KITT is explained elsewhere in the deck.

PASS/FAIL: FAIL. Counts: r4 findings 9 fixed, 0 partly, 2 not fixed (out of scope); r5 sentence 6 same meaning, 1 added meaning ("the product's information"), 0 no source; look-up words 2 open ("KITT", "(summary)"); context line identical apart from quote marks.
