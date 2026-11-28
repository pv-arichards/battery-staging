# Check: deck v2 section d (source "4. Key terms", 18 points), 2026-11-10
Checker: fresh Sonnet. Read: CHECKER_BRIEF, BRIEF, section_d.py, section_d-trace.md, catch-up section 4, 5-docs.md, 5-docs-gaps.md, 1-squire*.md, 2-slack*.md, 4-github*.md, the glossary draft (all rows 41, 63, 68, 69, 71, 75, 86-88, 91, Scotty line) and note 0025.

check_part.py last line: `SUMMARY section d: 8 slides, 108 trace rows, 0 problems`

## 1. Sentence-by-sentence (summary; every trace row was scripted against its named file: all quotes found except the 15 rows whose path is wrong, which I opened by hand and matched)
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| d1-d7 (all sentences) | same meaning | (see trace) | Rows match source. | none |
| d8 BRE/WRE card: WRE as "Workflow Rule Engine" | added meaning (dropped hedge) | draft row 87: `ADR-0020 title: "Adopt a Workflow Rule Engine ..."`; `The ADR-0020 part is (proposed, not yet built).` | The WRE name rests on a proposal title; the slide gives it with no "proposed". | BLOCKING: add "(the name comes from the title of a proposed design page, ADR-0020)". |
| d8 Dovetail, PVDS cards | dropped hedge | draft rows 88, 91: `yes (search text)` | Draft only saw these as search snippets, not opened pages. Slide says only "draft". | non-blocking: add "(the draft saw this only as search text)". |
| d8 Service Fabric: "in the draft's wording" | same meaning, mild misattribution | row 68: `"the capabilities that govern and use facts"` source SL (slides, 2026-09-28) | Quote is from the slide set via the draft. | non-blocking: "the draft quotes the overview slides:". |
| d8 BRE, Onetology, Policy Governance, Service Fabric, Dovetail, PVDS | same meaning | rows 71, 86, 69, 68, 88, 91 | All quotes match the draft exactly. | none |
| d8 title omits Service Fabric though a card covers it | non-blocking | n/a | Title/card mismatch. | add Service Fabric to title or shorten. |
| d1 Fact Store plain: "the team is now using the name" | added meaning (small) | `also, we're calling it the fact store` | "the team" is not stated; Josh says "we". | non-blocking: "Josh Bush says 'we' now use...". |
| d2 context/term: Nebula "a team", "Another team's plan" | no source for "team" | `Nebula (Insight Engine, Ontology Mapping) depends on KITT`; `named on other teams' dependency rows` | "Nebula is a team" is inferred. | non-blocking: say "a group that depends on KITT". |
| d4 Host card: "ADR-0030 page ... PROPOSED ... table" | same meaning, conflict not shown | 5-docs-gaps.md: `Searched only (page not opened): Org Structure, ADR-0021, ADR-0030` vs 5-docs.md marks them ˢʳᶜ | Sources disagree on whether the page was opened; slide does not mention. | non-blocking: note it in d4 context or here. |
| d4 Host card: "table's own wording is not copied in the sources" | weak source | trace cites `defined in a table on the ADR-0030 page.` | Reasonable but not a stated fact. | non-blocking: reword "the research notes do not copy the table". |
| d7 Consistency Orchestrator plain | same meaning, drops "in every capability involved" | `settled in every capability involved` | Quote is kept in full in the quote line. | none |
| d7 Other-terms: "gives eight of them a meaning (next slide)" | count right, pointer loose | draft has rows for BRE, WRE, PG, CO(75), Onetology, SF, Dovetail, PVDS = 8; Scotty none | d8 shows 7; Consistency Orchestrator's draft row is not shown (d7 uses the slide set). | non-blocking: say "seven on the next slide". |

## d8 judge: draft quotes and the unapproved-draft label
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Every d8 quote vs the draft file | match | rows 71, 86, 87, 88, 91, 69, 68 | All 7 present word for word. Row 41 (d6) and 63 (d7) also match. | none |
| Does d8 say the meanings come from an unapproved draft | yes | slide: `Squire's glossary draft, which is not yet signed off`; link label `(not yet signed off)`; each card begins "Squire's glossary draft gives / The draft quotes" | Draft header: `DRAFT for Jackson ... Draft only. Nothing here is built yet.` Meets the rule. | none |
| d7 vs d8 contradiction with catch-up page | handled | page: `without definitions in the research notes` | d7 states the page's claim and says the draft gives meanings; consistent. | none |
| Draft's own caveat "Draft only. Nothing here is built yet." | not carried | draft header | Slide says "not yet signed off" only. | non-blocking: add "a draft for Jackson". |

## 2. Nothing dropped
| Item | Verdict | Quote | Why | Fix |
|---|---|---|---|---|
| 18 source points | all present | n/a | KITT, Fact Store, Fact d1; Mutation Store, Fact Reader/Writer, fax store d2; Tenant/Group, Write pass, SoR d3; Nima, Host list, Ledger d4; Policy Engine, Atomic check, Initiative/Outcome d5; Slice 1, Policy note, WBS d6; Unit of Work, Other terms d7. | none |
| Links | all present | n/a | Org, ADR-0021, Slack, Nebula, ADR-0030, Gov, S1, S1-G, Live doc, glossary draft, note 0025 each appear in a point and in sources. | none |

## 3. Words a new hire must look up
| Item | Verdict | Quote | Why | Fix |
|---|---|---|---|---|
| "entity model" (d8 Onetology), "embedded" | not explained | `'Onetology' means one entity model.` | no terms entry and no plain line | non-blocking: add terms "Not stated in the sources". |
| "Insight Engine", "Ontology Mapping" (d2 Nebula term) | not explained | `Nebula (Insight Engine, Ontology Mapping)` | names unexplained | non-blocking: add terms "Not stated in the sources". |
| d8 cards have quotes inside text but no `plain` line | rule 5 of brief | n/a | Technical quotes without plain lines | non-blocking: add one plain line per card. |

## 4. Format
| Item | Verdict | Why | Fix |
|---|---|---|---|
| Question titles, "(summary)" openers (2 sentences each), 3 points, links in sources | pass | all 8 slides | none |
| Trace path to glossary draft and note 0025 | wrong | `../../../../../pv-arichards/...` has one `../` too few (needs 6 from parts/) | non-blocking: fix path. |

## 5. check_part
`SUMMARY section d: 8 slides, 108 trace rows, 0 problems`

## What I tried to break
Scripted every trace quote against its file (found all except the path-broken ones, then matched those by hand); opened every glossary row d6-d8 cite and Scotty; counted draft rows for the "eight" claim; searched all section files for Josh Bush, Nebula, ADR-0030, Ledger; looked for dropped "proposed/draft/search text" hedges; checked each of the 18 source items and 11 links; checked that the draft's header and "AI-written source" labels do not contradict d8.
