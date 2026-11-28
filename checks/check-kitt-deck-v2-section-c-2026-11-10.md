# Check: KITT deck v2, section c ("3. Who's who"), 2026-11-10

Checker: fresh Sonnet checker. Read: CHECKER_BRIEF.md, BRIEF.md, section_c.py, section_c-trace.md, source section 3 of kitt-catch-up.html, and files in reports/sections/ (1-squire, 1-squire-gaps, 2-slack, 2-slack-gaps, 5-docs, 5-docs-gaps, searched all). Verdict: FAIL (3 blocking, 8 non-blocking).

## Check 1: sentence vs source
| Item | Verdict | Exact quote | Why | Fix (blocking?) |
|---|---|---|---|---|
| c9 context: "two people's words say the owner is not known" | added meaning | `A team is coming over to take the Unit of Work` (Elijah, 1-squire.md) ; `I don't know which team is taking Unit of Work.` (Jackson) | Elijah says a team is coming to take it; he does not say the owner is unknown. Only Jackson says he does not know which team. | Retell: "Elijah said a team is coming to take it; Jackson said he does not know which team." BLOCKING |
| c9 People's words card: Jackson 2026-10-22 quote linked only to the Slack message of 2026-10-21 | link wrong/dropped | `(<a ...p1792588010345789">Slack</a>; <code>SQ/ASKS-VERBATIM.md</code>)` (kitt-catch-up.html, Who owns Unit of Work row) | Source cites Slack and SQ/ASKS-VERBATIM.md; slide has only Slack (L_SLACK_UOW). Jackson's quote comes from the local file, not Slack. | Add `file:../../../../../squire/ASKS-VERBATIM.md` to that point and to sources. BLOCKING |
| c3 Stuart Will: "Squire's notes ask if he is a teammate" linked to L_GAPS1 (1-squire-gaps.md) | wrong link | `Squire's open question "Stu Will: teammate or not?"` (1-squire.md line 46; grep of 1-squire-gaps.md finds no Stu/Stuart line about it) | The claim is in 1-squire.md (L_BRIEF), not the gaps file the point cites. | Use L_BRIEF for that point; add to c3 sources. BLOCKING |
| c7 Arrow card: Elijah quote placed on the Arrow card | link not stated by source | `The "(Arrow, Enrichment)" detail in 2-slack.md is NOT in this message and has no thread.` (2-slack-gaps.md) | Slide's `by` says "does not name Arrow" (good hedge) but the point text never says the demo is unconnected to Arrow in the sources; the html ties them. | Add a sentence: "The Slack message itself does not name Arrow; the page that links them is not backed by the message." non-blocking |
| c7 Arrow text: "Another note says it is used by the Gateway and Policy Governance, not the Fact Reader." | same meaning (from gap file) but vague/no (summary) | `Enrichment (Arrow) is used by Gateway and Policy Governance hosts, not by the Fact Reader.` (5-docs-gaps.md) | "Another note" does not name the source (Enrichment HLD and a transcript); text lacks "(summary)"; it contradicts the Live doc line but is not shown as a disagreement. | Name the source (Arrow's Enrichment design page, draft v0.4), end with "(summary)", say the two notes differ. non-blocking |
| c4 PM: "weekly 30-minute call between the product manager and the developers" | added meaning | `asked for a weekly 30-minute PM-Dev call` ; `30min weekly call PM-Dev on ongoing work and Q&A` | "developers" expands "Dev"; slide's own term list says PM-Dev is "Not stated in the sources". | Say "a weekly 30-minute PM-Dev call (Wednesdays proposed)" or drop the expansion. non-blocking |
| c7 Matrix: "The Live doc is a draft." | slightly different | `Read-initiatives flow (draft diagram)` (5-docs.md) | Source says the flow/diagram is a draft, not the whole document. | "The Live doc's read flow is a draft diagram." non-blocking |
| c4 Architects: "answer questions for the team" | slightly added | `Architects outside the team who answer questions:` (html) | "for the team" not stated in the html (1-squire.md says answer questions in #team-kitt work context). | Drop "for the team". non-blocking |
| c5 context: "The Confluence page could not be retrieved" | near same | `Confluence page: found locally only as a failed fetch.` (1-squire-gaps.md) | Source says only a failed fetch is on disk; it does not say it can never be retrieved. | "Only a failed fetch of the Confluence page is on this Mac." non-blocking |
| c6/c8/c2/c1 remaining sentences, c3 others, c4 Lead/Front-back, c5 points, c6 Aurora/Nebula/Catapult, c7 Cerebro, c8 Keystone/Design/Other, c9 org/Squire cards | same meaning | see section_c-trace.md rows, each verified present in the cited file | Hedges kept: "(summary)", "PROPOSED", "draft not yet signed off", "(inferred)", "as recorded", "page read does not say Keystone owns Nima", dates 2026-10-13/10-16/10-21/10-22/10-29/11-04 match. | none |

## Check 2: nothing dropped
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| 16 list items | all present | two lists c1; Lead, PM, Front/back, Architects c4; Who did what c5; Aurora, Nebula, Catapult c6; Matrix, Arrow, Cerebro c7; Keystone/Nima, Design, Other teams c8; Unit of Work c9 | none missing | none |
| 10 table rows | all present | Elijah, Ryan N, Ryan B, Shawn, Eric c2; Josh, Darren, Stuart, Bhavin, Andre c3 | none missing | none |
| Links | one dropped | `SQ/ASKS-VERBATIM.md` (Unit of Work row) | see Check 1 | BLOCKING (listed above) |
| Cerebro quote | detail dropped | `Owner Cerebro Team` | slide says "owns the Ledger" without the page's own "Owner Cerebro Team" quote | Add as quote, non-blocking |

## Check 3: words a new hire would look up
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| c5 "branch", "master store" | listed as "Not stated in the sources" | terms | A new hire cannot learn them from the slide; allowed by the brief but still unexplained | non-blocking: keep, or add a plain parenthetical marked as the deck's wording |
| c6 "events", "dependency", "Opportunities" | "dependency"/"events" not in terms | `policy-violation events` | "depends on" has no plain gloss | add term "depends on" (as used by the source, not stated) non-blocking |
| c1 "task brief", "Project 2030" | not in terms on c1 (Project 2030 sits in KITT term) | | minor | non-blocking |
| Quotes with technical words lacking a `plain` line | brief rule broken | Aurora `we have a very clear dependency on Fact Store.`; Arrow `yes, this is the first time we have shown the fact store to any other team`; Keystone `Nima is the authority`; PM `30min weekly call PM-Dev on ongoing work and Q&A` | Brief: a quote with a technical word gets a plain line. Only Nebula and c9 and c3 have one. | Add "In everyday words: ... (summary)" to each. non-blocking |

## Check 4: structure per slide
| Item | Verdict | Why | Fix |
|---|---|---|---|
| Question titles, c1-c9 | pass | all end in "?" | none |
| Opening line ends "(summary)", 1-3 sentences | pass (c1 has 2, c9 2) | | none |
| 3+ points | pass (3,5,4,4,4,3,3,3,3) | | none |
| Every used link in `sources` | pass for listed; but c3 and c9 links need changes above | | see blocking |
| Point text ends "(summary)" | c7 Arrow lacks it | | add, non-blocking |

## Check 5: script
`SUMMARY section c: 9 slides, 99 trace rows, 0 problems`

## What I tried to break
- Compared each of 26 source points to slides and to the gap files; grepped all 11 section files for Stu Will, Apollo, Enrichment, ASKS-VERBATIM, Votes For, Unit of Work, TBD, first time we have shown.
- Looked for dropped hedges, changed speakers and dates: found none beyond the above.
- Checked that Cerebro "title/summary only" is still true: 5-docs-gaps.md shows the Ledger HLD was later read in full, so the slide's S1-G-only statement stands.
- Tested every cited link against the file that holds the claim: found the Stuart Will and Jackson-quote mismatches.
