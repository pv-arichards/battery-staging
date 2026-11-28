# Check (round 3, last): deck v2 section d (source "4. Key terms"), 2026-11-10
Checker: fresh Sonnet, medium effort. Read in full: CHECKER_BRIEF, BRIEF, section_d.py (and the built SLIDES printed by python for d1, d2, d4, d7, d8), section_d-trace.md, the round 2 receipt, the whole glossary draft (2026-11-04-glossary-and-scope-draft.md, 184 lines), the catch-up section 4 points, 5-docs.md and 5-docs-gaps.md lines the trace cites. The client has approved Squire's glossary draft as a source for word meanings, labelled as a draft; I used it that way (every glossary-draft claim on a slide must carry the "draft" label).

check_part.py last line (run this turn): `SUMMARY section d: 8 slides, 134 trace rows, 0 problems`
My own script: all 134 trace quotes found in their named files (0 misses).

## 0. Round 2 items: fixed / partly / not fixed
| # | Round 2 item | Status | Exact quote now | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|---|
| N-1 | BLOCKING: d8 terms said BRE, WRE etc. "Not stated" | FIXED | d8 terms: `BRE` -> `Business Rule Engine (draft)`; `Onetology` -> `one entity model (draft)`; `capability, violations, entity model, embedded` -> `Not stated in the sources` | Matches draft rows 71, 86, 88, 91, 69, 68, 87. The "Not stated" line now holds only words with no meaning given. | none |
| N-2 | d7 terms line contradicts card | PARTLY | d7 terms: `BRE, WRE, Policy Governance, Onetology, Service Fabric, Dovetail, PVDS, Scotty` -> `Not stated in the research notes; the next slide gives the draft's meanings` | Label is better, but Scotty has no meaning anywhere (draft: `I found no page that defines "Scotty".`) and the card itself says so; so "the next slide gives the draft's meanings" is wrong for Scotty. | non-blocking: split Scotty out: `Scotty: no page found that defines it (Squire's glossary draft)`. |
| N-3 | d4 "the steps that react to a save" | FIXED | d4 context: `the steps that run at commit` | Source: `it runs each capability's small "package" at commit`. | none |
| N-4 | d4 title/context link to the Fact Store not stated | NOT FIXED | title: `Which other words sit around the Fact Store: Nima, the Host words and the Ledger?`; context: `These three words describe things next to the Fact Store` and `Not stated in the sources: one link that joins all three.` | Only Nima and the Host words have a stated link to the Fact Store; the Ledger point (`append-only record of decisions (Cerebro team)`, S1-G) states none. Title and context both imply one. | non-blocking: title `Which other words should I know: Nima, the Host words and the Ledger?`; context drop "next to the Fact Store". |
| N-5 | d2 Nebula "(inferred)" hedge | FIXED | `(the Nebula plan marks several KITT dependencies "(inferred)")` | Source line 47 of 5-docs.md. | none |
| N-6 | d7 "a group of changes" | FIXED | plain: `a group of items that are all saved together, or none of them is saved.` | Draft row 63: `One unit can hold thousands of entities`. | none |
| N-7 | d8 context overstated for WRE | FIXED | `gives names or short meanings for these words` | WRE card gives a name only. | none |
| N-8 | d2 Mutation Store quote without plain line | FIXED | `In everyday words: in that slide set, the write door's name, Fact Writer, still has Mutation Store in brackets after it.` | Present. | none |
| 3-a | "Fact Store" no terms entry on d2, d3, d4 | FIXED | d2 and d4 terms: `Fact Store` -> `the one write-and-record system for platform data` | d3 not in my scope this round; d2 and d4 confirmed. | none |
| 4-a | d7 title mentions two words, slide has three cards | FIXED | d7 title: `Which words are still not fully explained?` | Covers all cards. | none |
| R2-1 | R1-5 d1 context "the team now calls it" | FIXED | d1 context: `a Slack message from Josh Bush says "we" now call it the Fact Store.` | Matches `also, we're calling it the fact store`. | none |
| R2-2 | R1-7 d4 Host card shows only one side of the ADR-0030 read status | FIXED | `One research note lists this page as read in full; another lists it under "Searched only (page not opened)" and adds "Already read in 5-docs.md."` | 5-docs.md lists `ADR-0030 Capture enrichment at the commit` under "Read in full"; 5-docs-gaps.md line 87-88 has the other. Both sides shown. | none |
| R2-3 | R1-8 "table's wording is not copied" unsourced | FIXED | sentence removed from the d4 Host card | | none |
| R2-4 | R1-9 d7 "gives seven/eight of them" | FIXED | d7: `Squire's glossary draft gives meanings to eight of them: seven on the next slide, the Consistency Orchestrator below; for Scotty it found no page that defines it.` | Draft rows: 71 BRE, 87 WRE, 69, 75, 86, 68, 88, 91 = eight; Scotty "Could not confirm" item 2. | none |
| R2-5 | R1-13 d8 cards had no `plain` line | FIXED | all three d8 cards now carry `In everyday words: ...` | | none |

## 1. Sentence-by-sentence on d2, d4, d7, d8 (every sentence checked against its source; all not listed here are same meaning)
| Item | Verdict | Exact quote | Source quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|---|
| d2 Reader/Writer card, dropped words | dropped hedge (small) | `no page was found for their design.` | `No page found for the "Fact Reader"/"Fact Writer" design by name.` (5-docs.md) | "by name" dropped: a search by name found nothing, which is weaker than "no page exists". | non-blocking: `no page was found for their design by name.` |
| d2 Mutation Store card | wording slip | `The overview slide set below, updated 2026-09-28` | the slide set is the card's own quote line, not something below | "below" points at nothing. | non-blocking: "the overview slide set quoted here". |
| d2 context | same meaning (relies on catch-up) | `A Slack message says "we" now call the Mutation Store the Fact Store.` | `also, we're calling it the fact store`; catch-up Mutation Store point: `the Slack quote above does` | "it" is tied to Mutation Store only by the catch-up page's own wording, which the slide follows. | none |
| d2 terms | words not explained | card text `KITT's area name`, `Squire note 0025`, `PI Architecture Overview slides` | none on d2 | KITT, Squire, PI have no terms entry on d2. | non-blocking: add KITT, Squire, PI entries as on d1. |
| d4 Host card | same meaning | `One research note lists this page as read in full; another ... adds "Already read in 5-docs.md."` | see 0 / R2-2 | | none |
| d4 Ledger card | same meaning | `The page was seen by title and summary only.` | `(title/summary only for S1-G and C2-8)` | | none |
| d4 Nima card | small gloss | `The authorization (permissions) system` | `the authorization system whose permissions the store enforces` | "(permissions)" is an everyday gloss, not new meaning. | none |
| d7 Unit of Work card | same meaning | `the Fact Writer records the unit of work in the "distributed cache"` | `the Fact Writer records the unit of work in the distributed cache` (5-docs-gaps.md, slide 8 notes) | The gaps file says the deck was searched and slides 4, 8, 13, 14, 15, 19, 23 read, "not every slide line by line"; the card says "A later search found it", which keeps that. | none |
| d7 Unit of Work card link | link not tied to the card's words | `links`: Live doc page | catch-up: `Unit of Work: no definition found ... WBS: ... Live doc` (one combined point) | The Live doc link in the source belongs to the WBS half of that point; it is kept because the source point carries it. | none |
| d7 terms "Squire" | added meaning | `the notes folder (SQ) and the dashboard folder (SD) whose files the catch-up page cites` | `Source notes: SQ = /Users/andre.richardson/squire; SD = .../squire-dashboard` | "notes folder" and "dashboard folder" are read from the folder names; the source gives only paths. | non-blocking: `SQ and SD are two folders on this computer that the catch-up page names as its source notes (Squire is not defined in the sources)`. |
| d7 terms | words not explained | `capability` (in the Consistency Orchestrator quote), `live doc`, `KITT` | none on d7 | `capability` and `live doc` have no entry on d7 (they do on d4 and d5). | non-blocking: add them, `capability` as Not stated. |
| d7 Consistency Orchestrator | same meaning | `a read waits until the saves touching that information have finished.` | `holds a query until the units of work touching those facts have settled`; draft row 75 | Retold in everyday words. | none |
| d8 Onetology plain | small added word | `Onetology is one shared model` | `'Onetology' means one entity model.`; draft row 86 `one unified ontology for the whole platform` | "shared" is not in the quote (the row supports "for the whole platform"). | non-blocking: `one entity model for the whole platform`. |
| d8 BRE card | speaker slip | `It says the BRE "Evaluates rules, returns approve or reject."` | draft row 71: the slide's words, quoted by the draft | Draft is quoting the slides; the card says the draft says it (true, since the draft prints it). Source slide named on the Service Fabric card but not here. | non-blocking: `The draft quotes the overview slides: ...` |
| d8 Dovetail, PVDS | same meaning, hedge kept | `The draft saw Dovetail and PVDS only as search text.` | rows 88, 91 `yes (search text)`; header `Seen as Glean search text only` | | none |
| d8 WRE | same meaning, hedge kept | `(the WRE name comes from the title of a proposed page, ADR-0020)` | row 87 `The ADR-0020 part is (proposed, not yet built).` | | none |
| d8 terms | words not explained | `ADR-0020`, `proposed` in the card text | none on d8 | `ADR` is Not stated on d1 and d4 but has no entry on d8. | non-blocking: add `ADR, proposed` to the Not stated line. |
| d8 context | same meaning | `a draft for Jackson, not yet signed off` | draft header `DRAFT for Jackson`; catch-up `(draft, not yet signed off)` | Draft label kept, as the client asked. | none |

## 2. Nothing dropped (d2, d4, d7, d8 and links)
All 18 source points appear (checked from the built SLIDES against catch-up section 4); the Ledger HLD is named only as a link in 5-docs-gaps, not a link in the catch-up Ledger point (S1-G only), so nothing is missing. Every link a point uses is in that slide's `sources` (checked per slide on d2, d4, d7, d8). Verdict: none missing.

## 3. Words a new hire must look up
Listed in section 1 (d2: KITT, Squire, PI; d7: capability, live doc; d8: ADR, proposed). All non-blocking.

## 4. Format
d2, d4, d7, d8: question or heading title, opening line 1-3 sentences ending "(summary)", 3 points each, every point's link in that slide's `sources`. d7's title is a question ("Which words are still not fully explained?"). Pass.

## 5. check_part
`SUMMARY section d: 8 slides, 134 trace rows, 0 problems`

## What I tried to break
Re-ran check_part; matched all 134 trace quotes to their files by script; opened every glossary-draft row the d8 and d7 sentences use (68, 69, 71, 75, 86, 87, 88, 91, 63, Scotty item) and the draft header and "Could not confirm" list; re-counted the eight meanings; looked for any "Not stated" term the same slide gives a meaning for (none left on d8; one mismatch on d7, Scotty); checked the d4 Host card against both 5-docs files; checked each Live doc / S1-G link against the catch-up point it comes from; read each plain line against its quote for added words ("shared", "records", "parts"); checked whether the glossary-draft label ("draft") travels with every draft meaning on d7 and d8 (it does).

## Result
PASS: 0 blocking. Round 2: 1 blocking fixed; 12 items fixed, 1 partly (N-2), 1 not fixed (N-4, non-blocking). 14 new non-blocking notes (small).
Not done: I did not re-open the live Confluence, Slack or SharePoint pages (the receipt rests on the saved section files and the local glossary draft); I did not re-measure slide fit beyond check_part; I did not re-check d1, d3, d5, d6 sentences this round (the prompt scoped d2, d4, d7, d8; d1's context was only checked for the R1-5 fix).
