# Check (round 2): deck v2 section d (source "4. Key terms", 18 points), 2026-11-10
Checker: fresh Sonnet, medium effort. Read in full: CHECKER_BRIEF, BRIEF, section_d.py (and the built SLIDES printed by python), section_d-trace.md, the round 1 receipt, catch-up section 4 (all 18 points), 5-docs.md, 5-docs-gaps.md (the lines the trace cites, plus Unit of Work, Searched-only and Nebula lines), the glossary draft (header, rows 41, 63, 68, 69, 71, 75, 86, 87, 88, 91, Scotty line), note 0025, 2-slack.md and 1-squire.md for the Josh Bush line.

check_part.py last line (run this turn): `SUMMARY section d: 8 slides, 113 trace rows, 0 problems`
My own script: all 113 trace quotes found in their named files (0 misses; paths now absolute and correct).

## 0. Round 1 items: fixed / partly / not fixed
| # | Round 1 item | Status | Exact quote now on the slide / in the trace | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|---|
| R1-1 | BLOCKING: d8 WRE name given without "proposed" | FIXED | d8 BRE and WRE card: `(the WRE name comes from the title of a proposed design page, ADR-0020)` | Hedge now present; trace row `The ADR-0020 part is (proposed, not yet built).` matches draft row 87. | none |
| R1-2 | d8 Dovetail and PVDS: draft saw only search text | FIXED | `The draft saw Dovetail and PVDS only as search text.` | Matches draft rows 88, 91 `yes (search text)`. | none |
| R1-3 | d8 Service Fabric "in the draft's wording" (really the slide set) | FIXED | `in the draft's quote of the overview slides.` | Row 68 source column is SL (slides, 2026-09-28). | none |
| R1-4 | d8 title omits Service Fabric | FIXED | `What do BRE, WRE, Onetology, Dovetail, PVDS, Policy Governance and Service Fabric mean?` | All 7 cards' words are in the title. | none |
| R1-5 | d1 Fact Store plain: "the team is now using the name" | PARTLY | card: `Josh Bush says "we" are now using the name Fact Store.` ; but d1 context still: `a Slack message from Josh Bush says the team now calls it the Fact Store.` | The card is fixed. The context sentence still turns "we" into "the team" (source: `also, we're calling it the fact store`; the "team settled" wording is a note-taker's, 2-slack.md). | non-blocking: context to read `says "we" now call it the Fact Store`. |
| R1-6 | d2 Nebula called "a team" | FIXED | `A plan page from Nebula, a group that depends on KITT, names the two doors.` ; term: `a group that depends on KITT; its areas are Insight Engine and Ontology Mapping` | Source: `Nebula (Insight Engine, Ontology Mapping) depends on KITT` (5-docs.md). | none |
| R1-7 | d4 Host card: sources disagree on whether ADR-0030 was opened | PARTLY | `one note says this page was only searched, not opened.` | Only one side is shown. 5-docs.md lists the page under "Read in full" (`ADR-0030 Capture enrichment at the commit, PSP0, Nov 01 2026`) and 5-docs-gaps.md, under its `### Searched only (page not opened): Org Structure, ADR-0021, ADR-0030`, adds `Already read in 5-docs.md.` The slide drops that second half, so a reader may think it was never read. | non-blocking: "5-docs.md lists it as read in full; a later search note lists it under 'searched only (page not opened)' and adds 'Already read in 5-docs.md'." |
| R1-8 | d4 Host card: "table's own wording is not copied" weak source | PARTLY | `The research notes do not copy the table's wording` | Reworded as the fix asked, but it is a claim of absence with no source words; trace row only repeats `defined in a table on the ADR-0030 page.` | non-blocking: drop the sentence, or mark it as this deck writer's observation. |
| R1-9 | d7 "gives eight of them a meaning (next slide)" | PARTLY | `Squire's glossary draft gives seven of them a meaning (next slide)` | d8 shows 7, so "next slide" is now right, but the draft has 8 rows for the nine words (rows 71 BRE, 87 WRE, 69, 75 Consistency Orchestrator, 86, 68, 88, 91); "gives seven of them" is false as a count of the draft. Also there is no trace row for this sentence. | non-blocking: "gives meanings to eight of them: seven on the next slide, the Consistency Orchestrator below"; add the trace row (draft rows). |
| R1-10 | d8 draft's own caveat not carried | FIXED | `Squire's glossary draft (a draft for Jackson, not yet signed off)` | Draft header: `DRAFT for Jackson (2026-11-04)`. Trace row added. | none |
| R1-11 | d8 "entity model", "embedded" not explained | FIXED | d8 terms: `capability, BRE, WRE, Policy Governance, Onetology, Service Fabric, Dovetail, PVDS, violations, entity model, embedded` -> `Not stated in the sources` | Present in terms. (But see N-1: the same entry wrongly includes BRE, WRE and others.) | none for this item |
| R1-12 | d2 "Insight Engine", "Ontology Mapping" not explained | FIXED | d2 terms: `Slack, dependency row, Insight Engine, Ontology Mapping` -> `Not stated in the sources` | Present. | none |
| R1-13 | d8 cards have quotes but no `plain` line | NOT FIXED | d8 cards carry no `plain`, e.g. BRE card: `It says the BRE "Evaluates rules, returns approve or reject."` | Brief rule: a quote with a technical word gets a "In everyday words" line. d8 still has none on all 3 cards. | non-blocking: add one plain line per card. |
| R1-14 | trace path to glossary draft and note 0025 wrong | FIXED | trace now uses `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/...` | My script found every one of the 113 quotes in its file. | none |
| R1-15 | d1-d7 same meaning rows, d7 CO plain drop, d8 quotes match | UNCHANGED / ok | rows 71, 86, 87, 88, 91, 69, 68, 41, 63 | Re-matched against the draft this round. | none |

## 1. Sentence-by-sentence (new or still-open findings; all other sentences match their trace rows: same meaning)
| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| N-1 d8 terms line contradicts the cards | wrong claim (new) | terms: `capability, BRE, WRE, Policy Governance, Onetology, Service Fabric, Dovetail, PVDS, violations, entity model, embedded` -> `Not stated in the sources` ; cards on the same slide: `gives BRE as "Business Rule Engine"`, `'Onetology' means one entity model.`, `PVDS is the "Planview Design System"` | The slide gives sourced meanings (draft rows 71, 86, 88, 91, 69, 68) and its terms box says the sources do not state them. | BLOCKING: remove BRE, WRE, Policy Governance, Onetology, Service Fabric, Dovetail, PVDS from the "Not stated" line and give each its draft meaning (keep "Not stated" for capability, violations, entity model, embedded). |
| N-2 d7 terms line, same contradiction | wrong claim (new, milder) | d7 terms: `BRE, WRE, Policy Governance, Onetology, Service Fabric, Dovetail, PVDS, Scotty` -> `Not stated in the sources` ; card: `Squire's glossary draft gives seven of them a meaning` | On d7 the catch-up page's own words are "without definitions in the research notes", so "Not stated" is defensible for the research notes, but it contradicts the card. | non-blocking: label "Not stated in the research notes; the draft's meanings are on the next slide". |
| N-3 d4 context "the steps that react to a save" | added meaning (small) | context: `the permissions system, the steps that react to a save, and a record of decisions` ; source: `it runs each capability's small "package" at commit` | "react to a save" has no source words; trace row for this clause covers only the Nima and Ledger parts. | non-blocking: "the steps that run at commit". |
| N-4 d4 title "sit around the Fact Store" | link not stated on the slide | title; the Ledger card gives only `Policy results can be sent to it.` | The slide itself says `Not stated in the sources: one link that joins all three`, so title and context pull in two directions. | non-blocking: title "Which other words are next to the Fact Store..." -> "Which other key words: Nima, ..." or cite the Ledger HLD link (5-docs-gaps.md: `the Fact Writer and Write Path call the Ledger`). |
| N-5 d2 Reader/Writer card, Nebula dependency hedge | dropped hedge | card: `They are named on other teams' dependency rows` ; 5-docs.md: `The Nebula plan marks several KITT dependencies "(inferred)"` | The Nebula plan marks several KITT dependencies "(inferred)"; the sources do not say whether this row is one of them. | non-blocking: add "(the Nebula plan marks several KITT rows as inferred)". |
| N-6 d7 Unit of Work plain: "a group of changes" | small added meaning | plain: `a group of changes that are all saved together, or none of them is saved.` ; draft row 63: `One unit can hold thousands of entities; "They all commit or none do."` | Draft says entities, not changes. | non-blocking: "a group of items". |
| N-7 d8 context: "gives short meanings for these words" | overstated for WRE | WRE card gives only a name: `WRE as "Workflow Rule Engine"` | Draft row 87's meaning (state machine and triggers) is not on the card. | non-blocking: add it or say "gives names or short meanings". |
| N-8 d2 Mutation Store: quote with no plain line | rule 5 | quote: `Fact Writer (Mutation Store)` | Technical quote, `plain` dropped by `_NOPLAIN`. | non-blocking: add `In everyday words: the write door's name still has Mutation Store in brackets after it.` |

## 2. Nothing dropped
| Item | Verdict | Quote | Why | Fix |
|---|---|---|---|---|
| 18 source points | all present | n/a | KITT, Fact Store, Fact on d1; Mutation Store, fax store, Fact Reader/Writer on d2; Tenant/Group, Write pass, SoR on d3; Nima, Host list, Ledger on d4; Policy Engine, Atomic check, Initiative/Outcome on d5; Slice 1, Policy (Squire's note), WBS on d6; Unit of Work, Other terms, Consistency Orchestrator (added) on d7; BRE/WRE etc. on d8. | none |
| Links (11) | all present | n/a | Org, ADR-0021, Slack, Nebula, ADR-0030, Gov, S1, S1-G, Live doc, glossary draft path, note 0025 each used by a point and in that slide's sources (checked per slide from the built SLIDES). | none |

## 3. Words a new hire must look up
| Item | Verdict | Quote | Why | Fix |
|---|---|---|---|---|
| "Fact Store" on d2, d3, d4 | no terms entry on those slides | d2: `Fact Store is the new name`; d3 title `How does the Fact Store group...`; d4 title | Meaning is on d1 only; brief says each slide. | non-blocking: add the d1 meaning to those terms. |
| "Decision" (d6 quote), "violations" (d8) | listed as Not stated | d6 terms `Decision`; d8 terms `violations` | Disclosed, no fix possible from sources. | none (listed) |
| d8 plain lines | see R1-13 | n/a | n/a | non-blocking |

## 4. Format
| Item | Verdict | Why | Fix |
|---|---|---|---|
| Question titles; openers 1-3 sentences ending "(summary)"; 3 points each; every point's link in that slide's `sources` | pass on all 8 slides | checked from the built SLIDES | none |
| d7 title mentions two words but the slide has three cards | non-blocking mismatch | title `Unit of Work and the glossary list`; third card is Consistency Orchestrator | add it to the title |

## 5. check_part
`SUMMARY section d: 8 slides, 113 trace rows, 0 problems`

## What I tried to break
Re-ran check_part; matched all 113 trace quotes to their named files by script (normalising HTML and spacing); opened the glossary draft rows named, counted the draft's meaning rows for the nine "other terms" (8, not 7); searched the sources for Josh Bush's line and for "Searched only"/"Already read"; checked each round 1 fix against the built slide text, not the trace; looked for "Not stated" terms that the same slide contradicts; looked for sentences with no trace row (found the "seven of them" sentence); checked the d6 pointer "What KITT is building, explained" against the catch-up h2 (it is section 2's heading); checked every link per slide.

## Result
FAIL: 1 blocking (N-1). Round 1: 1 blocking fixed, 8 items fixed, 4 partly, 1 not fixed.
Not done: I did not re-open the live Confluence/Slack/SharePoint pages (the receipt rests on the saved section files and the local draft); I did not re-measure slide fit beyond check_part.
