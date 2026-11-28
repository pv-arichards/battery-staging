# Reader gate: path-ahead (brand-new hire test)

Gate: reader. Page: site/path-ahead.html. Reviewer: agent 19-haiku-audit-reader-4pages. Review only; no site edits.
Verdict: REVISE.

## TL;DR
The first screen is a good summary: four KITT and Planview lines, each with a status and sources. The rest of the page sits in closed blocks and is very long. The first screen also says "Unit of Work is moving away from KITT" more firmly than the sources do. Fix the lead, move the long blocks out, and cut the speaker-hedge labels.

## Measurements (method: visible text from site/path-ahead.html)
| Measure | Value | How |
|---|---|---|
| Words, all text, extractor A | 50,550 | extract_text.py |
| Words, all text, extractor B | 55,151 | count_default_visible.py |
| Words visible on load | 1,574 | count_default_visible.py |
| Words inside closed details blocks | 53,493 | count_default_visible.py |
| "Speaker's hedge in the source:" lines | 590 | grep |
| "Source: <file> L0000" lines | 1,130 | grep |
| Footnote tags like [FA-142] | 1,208 | grep |

[NV] The two extractors differ by about 4,600 words. Cause not checked. Fix: Opus picks one method.

## Read coverage
- Read in full: the first screen (KITT path, Planview path, the page count, the Policy opening).
- Sampled: middle 5,000 characters of collapsed content; last 2,500 characters.
- Not read: the rest of the closed blocks (about 53K words). [NV]

## Terms I cannot follow
Glossary links from this page: 0 (verified in HTML). Question links: 4 (verified). Footnote links to references: 1,208.
- KITT: named in the first line. Never defined here. Not linked.
- Unit of Work, Fact Store, Mutation Store: Not linked.
- "PI" and "Portfolio Intelligence (2030)": Not linked. Two different names appear.
- "Policy MVP", "structured form", "document upload", "imported configuration", "policy library": listed as later phases with no explanation. Not linked.
- "Intelligence-led suggestions", "explainability", "provenance": Not linked.
- "workspaces", "application host", "Ensemble", "Planviewone", "dovetail mono repo": Not linked.
- "SKUs": Not linked. Plain meaning absent.
- "Room - Pollock - ATX": read as a person. The sentence adds "not a person", which is confusing.
- "Metaverse-hosted services", "Authorization Engine", "Business Rule Engine", "read and write paths": Not linked.
- "Planview.Capabilities repo": Not linked.
- Badges Changed, Proposed, Open, Info, Decided, Planned, Being checked: no legend on the page.
- "Q03", "Q05": link to questions. The labels are not explained at first use.

## Confusing sentences
1. "Unit of Work is moving away from KITT. Oct 21: Elijah wrote that another team is coming over to take it; Josh wrote that KITT lost the responsibility; asked if it blocks KITT, Eric wrote 'i dont think so.'" Three people, two claims, one reply, in one sentence. Fix: split into three short sentences, one per person.
2. "Where that stops is not in our docs ( Q03)." Fix: "Our docs do not say where that stops. See Q03."
3. "Platform, said at the Oct 22 demo by Doug Neiner: the plan is to move from workspaces to an application host that supports many features." A reader cannot tell what "application host" means. Fix: plain words and one sentence on what changes for users, sourced.
4. "a speaker (shown as the room 'Room - Pollock - ATX', not a person)". Fix: "said in the meeting in Pollock - ATX, a room name."
5. "Commercial, before Oct 15: ... a speaker ... said the plan is SKUs that bundle the full solution." Fix: define SKU once or drop it.
6. "Page count, items shown from Oct 15-22: 2 Decided, 10 Planned, 102 Proposed, 65 Open, 3 Changed, 0 Being checked, 176 Info." A list of numbers with no use for a new hire. Fix: cut.

## Repetition
- "Speaker's hedge in the source:" 590 times. Fix: keep the hedge in the quote only.
- "Source: <file> L0094" 1,130 times. Fix: keep in receipts, not in the reader view.
- "Earlier: FE-091[FE-091]" trailing tags. Fix: cut.
- Same Unit of Work and Slice 1 points repeat in the first screen and in the collapsed blocks. Fix: one line each on this page, with a link to the timeline.

## Word count
50K to 55K words in total. 1,574 words visible on load. Target for the first screen: under 400 words [Judgment].

## Top 5 cuts
1. The closed blocks (53,493 words). Keep the first two per topic; link the rest to the timeline.
2. "Speaker's hedge in the source:" (590). Cut the label.
3. "Source: <file> L..." lines (1,130). Cut from the reader view.
4. The page-count paragraph (about 40 words). Cut.
5. The "Everything labeled Changed" list. Keep three; link the rest.

## Findings
- R-001 · blocker · lens: rigor. The first line says "Unit of Work is moving away from KITT." Sources: Elijah says another team is coming over (FA-142); Josh says KITT lost it (FA-164); Eric says "i dont think so" (FA-151). The page flattens three claims into one. Fix: attribute each claim in the lead sentence. [Sourced: quotes in the page]
- R-002 · blocker · lens: audience. 53K words are closed. Fix: move closed blocks to the timeline or a linked page; keep the first screen.
- R-003 · weakens · lens: audience. Terms unlinked (0 glossary links). Fix: link KITT, Unit of Work, Fact Store, Policy, PI, SKU on first use.
- R-004 · weakens · lens: audience. Badges have no legend. Fix: one legend line.
- R-005 · polish · lens: brevity. Hedge label repeated 590 times. Fix: cut the label.

## Verdict
REVISE. Top 3 fixes:
1. Make the first screen the page. Move the 53K closed words to the timeline or a linked page.
2. Rewrite the lead "Unit of Work is moving away from KITT" with each person's claim attributed.
3. Link KITT, Unit of Work, Fact Store, Policy, PI and SKU to the glossary, and add one badge legend.
