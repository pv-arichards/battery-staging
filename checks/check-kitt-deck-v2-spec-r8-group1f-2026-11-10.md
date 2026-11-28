# Check r8 group 1f: deck-v2-spec.md (content rules, example sentence, Traced-to note, Check line, Code style snippet, rules paragraph, Success criterion 5, open question 9)
Checker: fresh, Sonnet, read-only except this file, no git. 2026-11-10. Opened this session: deck-v2-spec.md (full), r7 receipt, reports/sections/5-docs.md (grep of lines 8-16, 38-63, 87, 98-107), reports/sections/1-squire.md (line 8).

python3 -I output (source quotes, every one in the "Traced to" note plus the snippet blockquote and URL):
  'the one write-and-record system for platform data' 5-docs True
  'System of record (SoR): the place treated as the true copy' 5-docs True
  "KITT's Fact Reader and Fact Writer are the read and write doors to the Fact Store" 5-docs True
  'for Project 2030 (the PlanviewOne rebuild)' 5-docs True
  "named on other teams' dependency rows" 5-docs True
  'authoritative fact system of record and single write substrate' (snippet blockquote) 5-docs True
  'his team (KITT, inside Portfolio Intelligence' 1-squire True
  'https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850' (snippet link) 5-docs True
  example sentence == snippet context line: exact False; True once quote style is ignored (only 'system of record' quote marks differ)
  Traced-to note: the 6 quoted source phrases all True (the 3 other quoted strings the script caught are the spec's own words, not source quotes).

## 1. Previous findings (r7)
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Context line 3 sentences vs "1-2 sentences" rule | fixed | `plain context line (1-3 sentences, mine)` | Rule now 1-3; Q9 says "context line 1-3 sentences". Snippet has 3. | None |
| "content" class not in pattern list | fixed | `class="slide two-card-case"` | "Two-card case slide" is in the Layout list; rule gives that exact mapping. | None |
| Check line not marked inline | fixed | `Check (mine): a fresh checker reads every sentence...` | Marked, and Q9 names it. | None |
| Door hedge missing from snippet context line | fixed | `two doors that other teams' plans name as KITT's (your team's)` | Hedge now in the same sentence. | None |
| Placeholder card heading "Who uses it" invented | fixed | `<h3>(heading from the inventory)</h3>` | Placeholder, no invented heading. | None |
| id / data-part unmarked author choices | partly | `<section id="s3-2" class="slide two-card-case" data-part="What KITT is building">` vs rule `come from the content inventory (T2), never invented here` | Rule says never invented here, yet the snippet writes a concrete id and Part name with no "illustrative" mark. Q9 covers the rule, not these two values. | Mark them "(illustrative, mine)" in the paragraph or use `data-part="(Part name from the inventory)"` |
Counts: 5 fixed, 1 partly, 0 not fixed.

## 2. Changed or in-scope phrases vs source
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| "In Project 2030 (the rebuild of PlanviewOne)" | same meaning | `for Project 2030 (the PlanviewOne rebuild)` | Word order only. | None |
| "one place where information is saved and kept" | same meaning | `the one write-and-record system for platform data` | write -> saved, record -> kept. | None |
| "treated as the true copy; that is what 'system of record' means" | same meaning | `System of record (SoR): the place treated as the true copy` | Direct gloss. | None |
| "Information goes in and out through two doors" | same meaning | `the read and write doors to the Fact Store` | in = write, out = read. | None |
| "that other teams' plans name as KITT's" | same meaning | `named on other teams' dependency rows` | "plans" for "dependency rows": the row sits in the Nebula plan page (5-docs line 16 cites "Nebula plan"). Close, not exact. | Optional: use "dependency lists" to stay on the source word |
| "(your team's)" | same meaning, reader premise | `his team (KITT, inside Portfolio Intelligence` | Rests on Assumption 1; marked (mine), Q9. | None |
| Plain line "the true copy of the facts, and the single place they are saved" | same meaning | `authoritative fact system of record and single write substrate` | authoritative/system of record -> true copy; single write substrate -> single place saved. | None |
| Link text "the Fact Store page" | same meaning | `ADR-0021 Fact Store` (5-docs line 87) | URL matches line 87. | None |
Counts: 8 same meaning, 0 added meaning, 0 no source.

## 3. Snippet against the spec's own rules
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Context line sentence count | ok | `plain context line (1-3 sentences, mine)` | 3 sentences. | None |
| Pattern class vs Layout list | ok | `class="slide two-card-case"` | Matches "Two-card case slide". | None |
| Pattern class naming rule is unambiguous | FAIL | `each slide's pattern class is its pattern name above in lower case with hyphens (for example "Two-card case slide" = two-card-case)` | The example drops the word "slide" but the rule does not say so. Two Layout entries collide: "Recap slide" and "Recap / summary slide" both become `recap`. Names without "slide" ("Part divider", "Numbered process") are unaddressed. Success criterion 5's script ("each slide carries a pattern class from the list") cannot be exact. | State "drop the word 'slide'" and give each Layout entry its class in a list, with distinct classes for the two recap patterns (or merge them and say so in Q9) |
| Footer lists the sources the context line uses | FAIL | `with that source in the footer` (Content rules) vs `Sources: <a href=".../8657993850">the Fact Store page</a>` | The door sentence comes from the Nebula plan (5-docs line 16: `[Nebula plan](.../9097281543)`), not ADR-0021. Footer has only the ADR link. | Add the Nebula plan link to the footer, text "the Nebula team's plan page" |
| Footer "(summary)" explanation | ok | `(summary) = our plain retelling of the sources` | Present. | None |
| Plain line under quote with technical term | ok | `<p class="plain">In everyday words: ...(summary)</p>` | Present. | None |
| Quote word for word | ok | `authoritative fact system of record and single write substrate` | python3 True, 5-docs line 8. | None |
| Context line equals the example sentence | ok | see python3 block | Differs only by quote style. | None |
| Second card has no "(summary)" | low | `<div class="card"><h3>(heading from the inventory)</h3><p>...</p></div>` | Only card 1 ends "(summary)". Placeholder, but the pattern the builder copies. | Put "(summary)" on card 2 too |
| Points per slide (Success criterion 2) | ok | 2 cards + 1 quote | 3 points. | None |

## 4. Remaining look-up words in the snippet context line
- "PlanviewOne": appears only inside "(the rebuild of PlanviewOne)"; what it is, is not said. Medium. Fix: ask Jackson, or say it only once a source states it (5-docs line 8 says only "PlanviewOne rebuild").
- "facts" (plain line): used without the source meaning "a saved record of data" (5-docs line 59) on the slide. Low. Fix: use "information" as the context line does.
- "KITT": explained by "(your team's)". Acceptable.
- "Project 2030", "Fact Store", "system of record", "Fact Writer/Reader", "(summary)": explained on the slide.
- "authoritative", "substrate" (blockquote): covered by the plain line.

## 5. "(mine)" decisions vs Q9
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Example sentence | covered | `Example of the fix (mine; ...)` / Q9 `The example sentence's wording` | | None |
| Rules paragraph | covered | `Rules the snippet shows (mine, open question 9)` | | None |
| Context line 1-3 sentences, pattern class names, ids and headings from inventory, (your team), footer line, Check line | covered | Q9 `Also (mine): ...` | All named. | None |
| Q9 wording "(your team)" vs snippet "(your team's)" | low | Q9 `"(your team)" in place of "his team"` | Small mismatch. | Make Q9 say `"your team's"` too |
| Concrete id and data-part values | not named | see section 1 | | See section 1 |

## What I tried to break
- python3 -I matched every quoted source phrase in the Traced-to note, the blockquote, the link and the URL against 5-docs.md and 1-squire.md.
- Counted sentences in the context line against the 1-3 rule.
- Compared the example sentence to the snippet context line character by character.
- Traced each claim in the context line to its source page and compared with the footer: found the Nebula link missing.
- Mapped every Layout pattern name to a class by the stated rule: found the recap collision and the unstated "drop slide" step.
- Looked for added meaning in each paraphrase: none.
- Read each sentence as a new hire for look-up words: PlanviewOne remains.

## Not done
- Did not check cards marked "..." beyond the placeholder form, or any other slide.
- Did not open Confluence; relied on the two section files.
- Did not check the Layout list, Colours or Testing sections beyond what Success criterion 5 and the class rule touch.
- Did not fix anything (read-only).

PASS/FAIL: FAIL. Counts: r7 findings 5 fixed, 1 partly, 0 not fixed; phrases 8 same meaning, 0 added, 0 no source; blocking failures 2 (footer omits Nebula source; pattern-class rule ambiguous with a recap collision); partly/low 5 (id/data-part unmarked, PlanviewOne look-up, "facts" look-up, card 2 lacks "(summary)", Q9 "(your team)" wording).
