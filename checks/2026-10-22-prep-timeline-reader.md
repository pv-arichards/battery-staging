# Reader gate: timeline (brand-new hire test)

Gate: reader. Page: site/timeline.html. Reviewer: agent 19-haiku-audit-reader-4pages. Review only; no site edits.
Verdict: REVISE.

## TL;DR
The top of the page is clear: status counts and seven conflicts side by side. The page is too long for a new hire. It holds about 38K to 44K words and 1,555 dated items, with 1,726 footnote tags. Fix the audience line, cut the day-by-day list out of this page, and add a status legend.

## Measurements (method: visible text from site/timeline.html, scripts and styles removed)
| Measure | Value | How |
|---|---|---|
| Words, all text, extractor A | 38,221 | agents/19-haiku-audit-reader-4pages/extract_text.py |
| Words, all text, extractor B | 43,842 | agents/19-haiku-audit-reader-4pages/count_default_visible.py |
| Words visible on load (not in closed details or hidden attribute) | 43,785 | count_default_visible.py |
| Footnote tags like [FA-165] | 1,726 | grep on extracted text |
| "Hedge in source:" lines | 839 | grep on extracted text |
| "What it replaced: ..." lines | 10 | grep |
| "Same conflict on Canopy" links | 7 (7 hrefs to canopy in the HTML) | grep on HTML |

[NV] The two extractors differ by about 5,600 words. Cause not checked. Fix: Opus picks one method before any word cap is set. [NV] JS-driven collapsed groups may still count as visible. Fix: count rendered text in a browser, not from HTML.

## Read coverage
- Read in full: first screen (header, status table, all seven conflicts, first day groups).
- Sampled: middle 7,000 characters; last 3,000 characters.
- Not read: the rest of the day-by-day list. [NV]

## Terms I cannot follow
Glossary links from this page: 0 (verified in HTML). None of these terms links to the glossary.
- KITT: team name. Never defined on this page. Not linked.
- Status words Decided, Planned, Proposed, Open, Changed, Info, Being checked: no legend on the page. Not linked.
- "time out" / "out-of-office" / "prep brief": assumes the reader is Andre. Not linked, no legend.
- Pollock: shown as "Room - Pollock - ATX" and read as a speaker name. Not linked. The glossary says it is a room.
- WS3, S1-B, S1 - Policies, P0.5, Epic, collector note, channel-docs-A1: page codes. Not linked.
- Unit of Work, Fact Store, Mutation Store, Policy, Nima, Detect / Recommend, Data Fabric, GraphMetadata, Metaverse: named in conflicts and items. Not linked.
- "as returned": tool wording, meaningless to a new hire. Appears on the page as "(page author, as returned)".

## Confusing sentences
1. "565 of them fall in your time out, Oct 15 to 22." "your time out" has no referent for a new hire. Fix: "565 fall in Oct 15 to 22, Andre's out-of-office week." (Open question for Opus, see output.md.)
2. "Counts only dated items on this timeline (1555). Not charted: 727 Info and 0 being checked. 149 undated or out-of-range items sit in the lane at the bottom and are not counted here." Three totals (1,555 / 1,704 / 565) with no key. Fix: one line: "1,704 items. 1,555 are dated. 565 of the dated items fall in Oct 15 to 22."
3. "Very little is settled. Of all 1704 items, 11 are labelled Decided and 608 Proposed." Statuses are not defined, and the spelling "labelled" differs from path-ahead's "labeled". Fix: add a one-line legend for each status and use one spelling.
4. "Erik Peterson (page author, as returned)". "as returned" is tool wording. Fix: "Erik Peterson (page author)".
5. "Hedge in source: we might come". The label and the quote run together and are hard to scan. Fix: put the hedge in italics after the quote, and explain it once in a legend.

## Repetition
- "Hedge in source:" 839 times. Fix: one legend sentence at the top.
- "(as written: ... (page last modified))" repeated on most items. Fix: show the date only.
- "What it replaced: the claim itself says what changed; no separate 'before' item in our docs." 10 times. Fix: delete.
- "Unresolved. Same conflict on Canopy" 7 times, each beside a conflict block. Fix: once, under the heading.
- Same seven conflicts appear on canopy.html too. Fix: keep the full pairs on canopy only, link from here.

## Word count
38K to 44K words (see Measurements). Target for a new-hire page: under 1,500 words on the first screen [Judgment].

## Top 5 cuts
1. The day-by-day list, about 90% of the page. Move it to a linked page and keep only the status table and the seven conflicts here.
2. "Hedge in source:" lines (839). Replace with one legend sentence.
3. The three-total counting sentence. Keep the 1,704 / 1,555 / 565 line only.
4. "What it replaced" lines (10).
5. "(as written: ...)" and "(page author, as returned)" labels. Keep the date only.

## Findings (reviewing-docs format)
- R-001 · blocker · lens: audience · root cause: decision · route: Opus question. "your time out" and "your out-of-office" assume the reader is Andre. A new hire cannot use them. Fix: decide the audience; if new hire, rewrite the lead line in plain words.
- R-002 · blocker · lens: brevity. About 38K to 44K words for a page a new hire must scan. Fix: cut the day list to a linked page (see Top 5 cut 1).
- R-003 · weakens · lens: audience. Status words never defined. Fix: add one-line legend, sourced from the page's own wording.
- R-004 · weakens · lens: audience. No glossary links (0). Fix: link KITT, Unit of Work, Fact Store, Policy, Nima on first use.
- R-005 · polish · lens: brevity. Repeated "Hedge in source" label (839). Fix: one legend line.

## Verdict
REVISE. Top 3 fixes:
1. Cut to the status table and seven conflicts; move the day list to its own page.
2. Decide the audience (Andre or a new hire) and rewrite the "your time out" line to match.
3. Add a status legend and link KITT, Unit of Work, Fact Store, Policy and Nima to the glossary.
