# Check r7 group 1e: deck-v2-spec.md (example sentence, Traced-to note, Check line, Code style snippet, open question 9)
Checker: fresh, Sonnet, read-only except this file, no git. 2026-11-10. Opened this session: r6 receipt; deck-v2-spec.md (lines 1-129); reports/sections/5-docs.md (lines 8, 9, 11, 16, 55-62, 87, 104); reports/sections/1-squire.md (line 8).

python3 -I output:
  'the one write-and-record system for platform data' 5-docs True
  'System of record (SoR): the place treated as the true copy' 5-docs True
  "KITT's Fact Reader and Fact Writer are the read and write doors to the Fact Store" 5-docs True
  'for Project 2030 (the PlanviewOne rebuild)' 5-docs True
  "named on other teams' dependency rows" 5-docs True
  'authoritative fact system of record and single write substrate' (snippet blockquote) 5-docs True
  'his team (KITT, inside Portfolio Intelligence' 1-squire True
  example == snippet context line: exact False, ignoring quote style True
  "(summary) = our plain retelling of the sources" present in snippet footer: True

## 1. Previous findings (r6, in scope)
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| "(summary)" explained only on the roadmap slide | fixed | `The "(summary)" label is explained in the footer of every content slide: "(summary) = our plain retelling of the sources" (mine, open question 9), so it is explained on the same slide.` | Footer is in the snippet too. Q9 now names it. | None |
| Q9 missing the (summary) placement | fixed | `the "(summary)" footer line on every content slide` | In Q9. | None |
| "your team" reader premise unmarked | fixed | `Also (mine): "(your team)" in place of "his team"` | Marked and in Q9; spec also says `the deck is read by Jackson alone (Assumption 1)`. | None |
| "Check:" line unmarked / not in Q9 | partly | `Check: a fresh checker reads every sentence as a non-technical new hire...` | Q9 names it with "(mine)", but the Check line itself carries no inline "(mine)" mark. | Add "(mine, open question 9)" to the Check line |
| Door hedge not shown in snippet (note) | not fixed | `The doors are known only from other teams' plans ("named on other teams' dependency rows"); that limit goes in the Part's "What is still unknown" card.` | Snippet context line states the doors flat; hedge sits on another slide. Source bullet (5-docs line 62 area) keeps the hedge in the same sentence. | Add a short hedge to the context line ("as other teams' plans name them") or a card on the same slide |
Counts: 2 fixed, 1 partly, 1 not fixed (plus 1 fixed row for Q9 placement counted above: 3 fixed total).

## 2. Phrase by phrase
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| "In Project 2030 (the rebuild of PlanviewOne)" | same meaning | `for Project 2030 (the PlanviewOne rebuild)` | Word order. | None |
| "one place where information is saved and kept" | same meaning | `the one write-and-record system for platform data` | write->saved, record->kept; line 9 "one place where every platform write goes through". | None |
| "treated as the true copy; that is what 'system of record' means" | same meaning | `System of record (SoR): the place treated as the true copy` | Direct gloss. | None |
| "Information goes in and out through two doors" | same meaning | `the read and write doors to the Fact Store` | in=write, out=read. | None |
| "doors that belong to KITT" | same meaning | `KITT's Fact Reader and Fact Writer` | Possessive restated. | None |
| "(your team)" | same meaning, reader premise | `his team (KITT, inside Portfolio Intelligence` | Marked (mine), Q9. | None |
| Plain line "the true copy of the facts, and the single place they are saved" | same meaning | `authoritative fact system of record and single write substrate` | authoritative/system of record->true copy; single write substrate->single place saved. | None |
| Link text "the Fact Store page" | same meaning | `ADR-0021` (5-docs line 55) | Page is the ADR-0021 Fact Store page (5-docs line 87 "ADR-0021 Fact Store"). URL matches. | None |
| Card headings "What it stores", "Who uses it" | no source (placeholder) | `<h3>Who uses it</h3>` | Cards are "..." placeholders; heading "Who uses it" is author-invented, unmarked. | Mark "(mine, placeholder)" |
Counts: 7 same meaning, 0 added meaning, 1 no source (placeholder heading).

## 3. Look-up words not explained on the slide
- "PlanviewOne": only as "(the rebuild of PlanviewOne)". Low. Fix: leave, or ask Jackson.
- "KITT": "(your team)"; what the letters stand for is not given. Low, acceptable for the reader.
- "authoritative", "substrate" (blockquote): covered by the plain line.
- "Fact Store", "system of record", "Fact Writer/Reader", "Project 2030", "(summary)": explained on the slide.
Counts: 0 blocking, 1 low.

## 4. "(mine)" decisions vs open questions
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Example sentence | covered | `Example of the fix (mine; ...)` | Q9 "The example sentence's wording" | None |
| Snippet rules | covered | `Rules the snippet shows (mine, open question 9)` | Q9 lists them | None |
| "(your team)", footer line, Check line | covered | Q9 "Also (mine): ..." | All three named. | None |
| Check line inline mark | partly | see section 1 | Not marked inline. | Mark it |
| Placeholder card headings / `data-part` / id | not marked | `<h3>Who uses it</h3>`, `data-part="What KITT is building"` | Author choices in snippet, unmarked, not in Q9. | Add "(headings and names in the snippet are illustrative, mine)" to Q9 |

## 5. Snippet vs the spec's own rules
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Context line length | CONFLICT | Rule: `plain context line (1-2 sentences)`; snippet context line has 3 sentences ("In Project 2030 ... kept." / "It is treated ... means." / "Information goes ... (out).") | Example sentence in the rule has the same 3 sentences. | Change the rule to "1-3 sentences" (and say so in Q9) or trim to 2 |
| Plain line under quote with technical term | ok | `<p class="plain">In everyday words: ...(summary)</p>` | Present. | None |
| Quote word for word | ok | `authoritative fact system of record and single write substrate` | python3 True. | None |
| Footer sources + link | ok | `Sources: <a href=".../8657993850">` | URL matches 5-docs line 55. | None |
| Colour / pattern class | ok | `class="slide content"` | Pattern class "content" is not in the layout pattern list (Success criterion 5 says each slide carries a pattern class from the list). | Use a listed pattern class name or add "content" to the list |

## What I tried to break
- python3 -I matched all 7 quoted source phrases, plus the snippet blockquote, against their files.
- Counted sentences in the context line against the "1-2 sentences" rule: found a conflict.
- Tested the "(summary)" footer against the Check line's same-slide requirement: now satisfied.
- Looked for added meaning in each paraphrase (in/out, kept, true copy, belong to): none.
- Looked for dropped hedges: door hedge still not on the slide.
- Compared every "(mine)" mark with Q9 text: gaps minor.

## Not done
- Did not check cards marked "...", other slides, or the layout patterns beyond the class name.
- Did not open Confluence; relied on 5-docs.md and 1-squire.md.
- Did not fix anything (read-only).

PASS/FAIL: FAIL. Counts: r6 findings 3 fixed, 1 partly, 1 not fixed; phrases 7 same meaning, 0 added, 1 no source (placeholder); look-up words 0 blocking, 1 low; conflicts 2 (context line length; "content" class not in pattern list); unmarked (mine) items 2 minor.
