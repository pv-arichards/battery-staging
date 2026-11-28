# Facts gate: People page (site/people.html)

Auditor: 12a-haiku-audit-facts-people · Date: 2026-10-22 · Review only, no site file edited.
Abbreviations: SQ = `/Users/andre.richardson/squire/research/`. TR = `W/data/transcripts/`. Line numbers are file lines.

## TL;DR
- Roles: Bhavin Patel, Daniel Rubinstein, Jordi Boehme hold. Erik Peterson's role is WRONG. Dominique's role is OVERSTATED (C3 is on a different page).
- Asks: 8 of 13 hold. 5 are OVERSTATED (Eric, Daniel, Erik, Vince, Dominique).
- Identity merges: no merge has its evidence shown on the page. Every merge carries a visible flag, which is correct. Three merges have source evidence the page leaves out. One source conflicts with the Ryan Baumgardner merge (`ryanB`). Chris Hennig's "Never quoted" line is WRONG.
- KITT grouping: Andre Richardson is WRONG. The team-kitt roster says Andre "posted nothing". No transcript has him speaking. His one card statement is from a private DM. The TL;DR count of "10 people spoke" is 9 at most.
- Four "Never quoted" people are WRONG: Chris Hennig, Alex Little, Matt Muyres, Manpreet Kaur each have speaker lines in transcripts.
- Sample: 27 cited facts checked by hand. 23 SUPPORTED, 4 OVERSTATED.
- Automated check: 154 of 160 cited quotes appear verbatim in their cited file (transcript quotes checked at line level). The other 6 are in `~/squire/data/dashboard.json` and all 6 match.

## 1. Stated roles (priority 1)

| # | Page role (footnote) | Fact | Verdict | Source evidence (file line) | Fix |
|---|---|---|---|---|---|
| R1 | Bhavin Patel: Primary owner of Confluence "S1 - Policies" [16] | FF-001 | SUPPORTED | `SQ/confluence/8948940802.md` L10: "**Owner:** Primary Bhavin Patel" | None. Same page L5 says "Author (as returned): Erik Peterson"; the page does not show this. |
| R2 | Bhavin Patel: Organizer of Weekly PM & KITT call, Oct 21 [17] | FA-094 | SUPPORTED | `SQ/week-2026-10-15/meetings.md` L11, Organizer column = Bhavin Patel | Cite the Organizer cell. The cited quote is only the attendance cell. Note the same row says the transcript was NOT SAVED, while `TR/2026-10-21-weekly-pm-kitt-dev-team.json` exists. Conflict recorded, not resolved. |
| R3 | Daniel Rubinstein: "Chief Architect, Planview" on the Metaverse page he wrote [94] | FG-030 | SUPPORTED | `SQ/confluence/8594554901.md` L5 "**Author:** Daniel Rubinstein"; L11 contains "Daniel Rubinstein, Chief Architect, Planview" | None. |
| R4 | Jordi Boehme: Leads five engineers on Scotty [138] | FB-041 | SUPPORTED with context | `TR/2026-10-22-pi-weekly-demo.json` L0086 (Jordi): "some are assigned to Scotty"; L0088: "It's 5 engineers led by me." | Cite L0086 and L0088 together. The word "Scotty" is not in the L0088 quote. |
| R5 | Erik Peterson: "Named as an owner, with Bhavin Patel, of S1-B" [104] | FF-044 | WRONG | `SQ/confluence/8863678481.md` L5: "Author (as returned): Erik Peterson"; L10: "B1 - Ontology and Mapping - Erik NOT STARTED"; no owner line names Erik with Bhavin. The fact's `who` field says "owners, per this page". The source does not say that. | Replace with: "Author (as returned) of the S1-B page; assigned B1 (Ontology and Mapping), marked NOT STARTED (L10)." Cite L5 and L10. Remove the FF-044 citation for this role. |
| R6 | Dominique: "assignee of items B2 and C3 (Outcome Management) on the Confluence page S1-B" [153] | FF-023 | OVERSTATED | B2: `SQ/confluence/8863678481.md` L26 heading "B2 - Outcome Management - Dominique DONE" (supports name and DONE). C3: NOT on S1-B. It is on `SQ/confluence/8863744033.md` L115 "## C3 - Outcome Management - Dominique" (fact FF-065). "Assignee" is a gloss; the heading is the only evidence. | Say "B2 on S1-B and C3 on S1-C (headings name Dominique)". Add the uncertainty: name is first name only, and no source gives a surname. |

## 2. "Ask about" lines (priority 2)

| # | Page ask (footnote) | Fact | Verdict | Source evidence | Fix |
|---|---|---|---|---|---|
| A1 | Elijah: Defining the team (his PR, LeanKit 2525750680) [1] | FA-138 | SUPPORTED | `SQ/week-2026-10-15/team-kitt.md` L44: "in prep for it I created this PR [LeanKit card 2525750680] (defining our team)" | None. |
| A2 | Bhavin: The Policies page for Slice 1 (primary owner) [16] | FF-001 | SUPPORTED | As R1 (L10). | None. |
| A3 | Eric: Building the new Fact Store ("we'll build this new fact store") [30] | FA-149 | OVERSTATED | `SQ/week-2026-10-15/team-kitt.md` L76: "that team will modernize [sync], we'll build this new fact store". "We" is the team, not Eric alone. | "Eric said 'we'll build this new fact store' (the team's build)." |
| A4 | Ryan Baumgardner: The grid, filter and details panel of the policy UI (his words) [54] | FC-075 | SUPPORTED | `TR/2026-10-21-weekly-pm-kitt-dev-team.json` L0145: "A container is going to be the grid and the filter and the details panel, but the thing that encompasses us is going to be ensemble." | Keep "his words." Drop "of the policy UI" or mark it as the page's gloss. The line also says the container sits inside "ensemble". |
| A5 | Darren: The Portfolios user story and entity map page (he wrote it) [75] | FG-104 | SUPPORTED | `SQ/confluence/8845590529.md` L5 "**Author:** Darren Martin". Title matches. | Say "Author field" rather than "he wrote it", since the field is what the source shows. |
| A6 | Daniel: The Metaverse architecture page (he wrote it) [94] | FG-030 | OVERSTATED | Author: L5 of `8594554901.md`. Page title is "Metaverse — Executive Summary" (L2). The word "architecture" is not in the title. | Use the real title: "Metaverse — Executive Summary (Author field)." |
| A7 | Erik: The Rules & Policy Engine epic: Evaluate, the Suggest verdict and the Record [105] | FF-116 | OVERSTATED | The cited sentence "This epic owns Evaluate, the Suggest verdict, and the Record" is at `SQ/confluence/8773369857.md` L16 and does not name Erik. Erik's tie is "Author: Erik Peterson" at L5. L12 says the epic was "Updated by Glean... from Bhavin Patel's Governance: Rules and Policy Engine". | Cite L5 for the author tie. Show L12. Use "Author field" wording. |
| A8 | Jordi: Scotty (he presented it at the Oct 22 demo) [138] | FB-041 | SUPPORTED | `TR/2026-10-22-pi-weekly-demo.json` L0078–L0085 (Jordi explains Scotty at length). | None. |
| A9 | Steffen: The four-layer component architecture (he presented it) [142] | FB-049 | SUPPORTED | `TR/2026-10-22-pi-weekly-demo.json` L0099 (speaker Steffen Pingel): "So there's essentially 4 layers." | "Component" is the page's word, not the source's. Minor. |
| A10 | Doug: Onboarding docs for teams (he presented them) [146] | FB-031 | SUPPORTED | `TR/2026-10-22-pi-weekly-demo.json` L0053 (Doug Neiner): "we did some onboarding documentation for the teams. So I'll show that" | None. |
| A11 | Vince: Template packs (he presented them) [150] | FB-055 | OVERSTATED | `TR/2026-10-22-pi-weekly-demo.json` L0125 (Vince Rimkus): "I don't have to actually like show anything off per se. I went ahead and just posted it in the chat." The same sentence says the CI "actually failed publishing". | "Vince said the template packs are available (he posted them in chat; he did not show them; CI publish had failed)." Drop "presented". |
| A12 | Kaitlin: The Slice 1 section in Figma (she created it) [122] | FA-065 | SUPPORTED | `SQ/week-2026-10-15/2030-policy-engine-ux.md` L24: "Created focused Slice 1 section ... docs on main screens, evaluations, states" | None. |
| A13 | Dominique: Outcome Management items B2 and C3 (assigned to Dominique) [153] | FF-023 | OVERSTATED | As R6. | As R6. |

## 3. Identity merges (priority 3)

Verdict for every merge: UNCHECKABLE as an explicit identity. No source says in plain words that the two names are one person. The uncertainty flag is visible on the page for each merge (the flag itself is correct). The table records what evidence exists and what the page leaves out.

| # | Merge | Source evidence found (file line) | Page shows evidence? | Fix |
|---|---|---|---|---|
| M1 | Bhavin ← posts signed "Bhavin" | `SQ/week-2026-10-15/2030-policy-engine-pm.md` L23 "Bhavin" posts. No source links it to Bhavin Patel. | No | Keep flag. Add "no source links the two names." |
| M2 | Elijah Manor ← handle "elijah" | `SQ/week-2026-10-15/team-kitt.md` L3 roster: "elijah (emanor, U8G1XKC0L)". The roster gives "emanor" as an alias for elijah. `SQ/week-2026-10-15/fact-store-channel-search.md` L2 says "Elijah Manor in #team-kitt". `SQ/week-2026-10-15/meetings.md` L31 queried the calendar of "emanor" for the Elijah Manor meeting. | No | This is the strongest of the M-set but still implied. Show the roster line (L3) with the flag. |
| M3 | Ryan Baumgardner ← handle "rbaumgardner" | `SQ/week-2026-10-15/2030-policy-engine-ux.md` L5 join list has "rbaumgardner". `SQ/week-2026-10-15/cross-slack-uow-and-andre.md` L25 "DM Ryan Baumgardner". `SQ/week-2026-10-15/team-kitt.md` L33 "rbaumgardner (TL)". CONFLICT: L3 roster gives alias "ryanB" to rniemeyer (Ryan Niemeyer). L51 says "the UI which ryanB has been working on", which fits Ryan Baumgardner. | No | Keep flag. Record the "ryanB" conflict on the page or in the open questions. |
| M4 | Aaron Luther ← handle "aluther" | `SQ/week-2026-10-15/cross-slack-uow-and-andre.md` L44 and L46 name "Aaron Luther" with user ID U7E4AHA05. No line in the files read ties "aluther" to U7E4AHA05. `TR/2026-09-28-pi-architecture-overview.json` has 23 speaker lines under "Aaron Luther", not shown on the card. | No | Keep flag. Add the transcript speaker evidence (23 lines). |
| M5 | Wendy Willard ← posts signed "Wendy" | `SQ/week-2026-10-15/2030-policy-engine-ux.md` L5 join list names "Wendy Willard"; L8–L9 "Wendy" posts in same channel. `SQ/channel-docs-B.jsonl` L38 "Wendy Willard 10-19". Circumstantial only. | No | Keep flag. Show L5 with the flag. |
| M6 | Steffen Pingel ← posts signed "Steffen" | `SQ/week-2026-10-15/2030-policy-engine-arch.md` L5 "(fwd Steffen Pingel)". `SQ/channel-docs-B.jsonl` L31 "forwarded from Steffen Pingel". These use the full name for the same Slack messages. | No | This is the best-supported merge. Show the "fwd Steffen Pingel" line. Keep flag. |
| M7 | Chris Hennig ← "Chris Henning" | Spellings in sources: `SQ/week-2026-10-15/team-kitt.md` L104 "asked Chris Henning". `TR/2026-09-23-placeholder-2-policy-foundation-dev-team-pm.json` L0277 (Josh Bush) "Chris Henning's team"; L0406 (Elijah) "Hennig's team". Speaker name in `TR/2026-10-07-portfolio-intelligence-product-check-in.json` is "Chris Hennig" (L0010, L0012, L0014). | No | Keep flag. Show both spellings and the speaker line. |

Conflict recorded: M3's `ryanB` alias (see M3). Not resolved.

Other identity issue, not flagged on the page:
- Dominique: first name only, no surname, no merge note. Add an uncertainty note.
- "Alex" (demo): see A-row in section 5 (item 157).

## 4. KITT grouping (priority 4)

| # | Claim | Verdict | Evidence | Fix |
|---|---|---|---|---|
| K1 | Header: "Each person here spoke in the Weekly PM & KITT Dev Team call or posted in #team-kitt." | OVERSTATED for Andre Richardson | `SQ/week-2026-10-15/team-kitt.md` L3: "Andre (U07T34KMLLD) posted nothing and is not mentioned by name ('andre') anywhere in channel or threads." Speaker list across all 8 transcripts has no "Andre" (checked). His one card statement (FA-074, "yes its working now") is from a private DM (`SQ/week-2026-10-15/cross-slack-uow-and-andre.md` L24, "DM Elijah/Andre"), not #team-kitt. The card's KITT membership rests on FA-094, an attendance cell (`meetings.md` L11), and the code hard-codes it (`agents/10-sonnet-build-people/build_people.py` L141). | Move Andre out of the KITT group. Relabel as "listed as attendee". Change the TL;DR count. |
| K2 | TL;DR: "10 people spoke in KITT's meetings or channels." | WRONG as a count | 9 people have speech or posts: Elijah, Bhavin, Eric, Shawn, Ryan Baumgardner, Josh, Alex Glabman, Darren, Ryan Niemeyer. Andre is not one. | Change to "9". |
| K3 | Darren Martin: "Spoke ... call or posted in #team-kitt" | SUPPORTED by posts | Darren has no speaker lines in the Oct 21 weekly transcript. His KITT evidence is #team-kitt posts (`team-kitt.md` L11, L31, L78). "Or" makes the header true for him. | None. |
| K4 | Josh Bush, Alex Glabman, Ryan Niemeyer, Eric, Shawn, Elijah, Bhavin, Ryan Baumgardner | SUPPORTED | Speaker lines in `TR/2026-10-21-weekly-pm-kitt-dev-team.json`: Elijah 52, Bhavin 81, Eric 15, Shawn 10, Ryan B 45, Josh 4, Alex G 23, Ryan N 10. | None. |

Conflict recorded: `meetings.md` L11 says the Oct 21 weekly transcript was NOT SAVED. `TR/2026-10-21-weekly-pm-kitt-dev-team.json` exists and is the cited source for many facts. Which one is current is not established here.

## 5. Sample of cited facts (priority 5)

Method: every 6th cited fact in `site/data/refs-people.json` (27 items, footnote numbers shown). Each checked against its source file and line. Claim text is the page's wording. Quote text is the source wording.

| Fn | Fact | Person | Claim (page) | Source quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 3 | FA-067 | Elijah | thanked Kaitlin Noonan for the Slice 1 comps | "YAY, thanks so much" (`2030-policy-engine-ux.md` L26, reply under Kaitlin's L24) | OVERSTATED | "comps" and "Kaitlin" come from the thread parent, not the reply. Fix: "thanked Kaitlin for the Slice 1 Figma section." |
| 9 | FA-148 | Elijah | asked whether another team doing the unit of work would block KITT | "if another team does unit of work does that block us?" (`team-kitt.md` L75) | SUPPORTED | |
| 15 | FC-222 | Elijah | policy is one, cannot be edited | "they'll just be one and you can't edit it, it's just what you get." (meeting) | SUPPORTED | |
| 21 | FB-027 | Bhavin | The policy UI is built on the Pvds component set | "And everything is built on the Pvds." (demo L0043, context L0043–L0044) | SUPPORTED | Context makes "everything" = the UI. "Policy UI" is the gloss. |
| 27 | FB-022 | Bhavin | Slice one starts with the simplest evaluation method: manual | "We gonna start with a slice one, simplest way. We do it manually." (demo L0034) | SUPPORTED | |
| 33 | FA-081 | Eric | suggested a Planview banner at the top, if simple | "Planview banner up top, if super simple, might be a good add" | SUPPORTED | Hedge "might" kept. |
| 39 | FA-143 | Eric | guessed the phase 1 list got smaller | "guess our phase 1 list got smaller?" | SUPPORTED | Hedge kept. |
| 45 | FA-168 | Shawn | described the final state as predefined complex rule types | "final state = predefined complex rule types with specific UI/backend plus generic and/or type over ontology" | SUPPORTED | |
| 51 | FC-257 | Shawn | the evaluation header says 'Linked outcome' | "that header says. Linked outcome, for instance" | SUPPORTED | |
| 57 | FA-053 | ryan (rbaumgardner) | posted policy-demo.html (848.6 KB) with no text | "Posted file policy-demo.html (F0CAW1E8DGV, 848.6 KB) no text" | SUPPORTED | Attribution depends on M3 (merge). |
| 63 | FA-083 | Josh | said the demo uses PVDS components that do not match the comp just shown | "this is PVDS components, just not matching the comp we just saw." | SUPPORTED | |
| 69 | FA-133 | Josh | suggested the Slice_1_Questions doc may help | "Maybe that will help us steer towards concrete detail tomorrow?" | SUPPORTED | Hedge kept. The source is a question; the claim is a statement with "may". Minor. |
| 75 | FG-104 | Darren | Page author is Darren Martin | "**Author:** Darren Martin" (`8845590529.md` L5) | SUPPORTED | |
| 81 | FG-116 | Darren | A policy definition includes scope, condition... | "The definition includes the scope, condition, threshold or tolerance, effect, version, and owner." | SUPPORTED | Paraphrase of a Confluence sentence. |
| 87 | FA-087 | Darren | very interested in writing the side-scroller progress bar | "I am Very interested in writing the side scroller progress bar, please make that a thing" | SUPPORTED | |
| 93 | FA-074 | Andre | replied that the JetBrains license is working now | "yes its working now" (DM, `cross-slack-uow-and-andre.md` L24) | SUPPORTED | The claim holds, but the source is a private DM with Elijah, not #team-kitt. See K1. |
| 99 | FG-096 | Daniel | Rule definitions are shared with ADR-0019, not duplicated | Exact sentence, `SQ/confluence/8651669507.md` L116. Author: Daniel L5. | SUPPORTED | Card calls this "said". It is page text under an Author field. Label it. |
| 105 | FF-116 | Erik | This epic owns Evaluate, the Suggest verdict, and the Record | Exact sentence, `8773369857.md` L16 | OVERSTATED | Sentence is about the epic, not Erik. See A7. |
| 111 | FF-002 | Erik | The S1 - Policies page sets out the policy scope for Slice 1 | "This page outlines the policy scope for Slice 1..." (`8948940802.md` L14) | SUPPORTED (sentence) | But the card lists it under Erik's "owned". The Owner field says Bhavin. WRONG attribution (see E-owned below). |
| 117 | FC-208 | Wendy | a new version is a revision, not a new policy | "So you're not really creating a new, yeah, you're not creating a new policy." (Policy Mgmt transcript L0124) | OVERSTATED | "Revision" is not in this line. It comes from a different fact (FC row for L0116). Fix: quote L0124 only, or quote the revision line on its own. |
| 123 | FC-288 | Kaitlin | will swap in a version targeted for slice one | "this is what I'll swap in for those other ones that we can have it more targeted for slice one" | SUPPORTED | |
| 129 | FC-225 | Kaitlin | run the evaluation again or close the modal | "The user can also run the evaluation again or close the modal here." | SUPPORTED | |
| 135 | FA-025 | aluther | Step 10: changes committed once... | "Commit once: final changes only, one atomic DB op to Mutation Store; history rows + change event with same commit." | SUPPORTED | Attribution depends on M4 (merge). |
| 141 | FB-045 | Jordi | Some PRs for Portfolio Intelligence were already delivered by Scotty | "Scotty for a portfolio intelligence of the net stack, we already had some PRs delivered" (demo L0094) | SUPPORTED | Context supports "by Scotty". |
| 147 | FB-036 | Doug | the UI will look very much the same | "from a design perspective, it will look very much the same" | SUPPORTED | Hedge "will" kept. |
| 153 | FF-023 | Dominique | B2 is assigned to Dominique and marked DONE | "Outcome Management - Dominique DONE" (`8863678481.md` L26) | OVERSTATED | "Assigned" is a gloss on a heading. See R6. |
| 159 | FF-073 | Matt, Darren, Daniel | rated 4 - Confident; Daniel 5 - Champion | Table row `SQ/confluence/8657993850.md` L47; column layout puts Matt and Darren in "4 - Confident", Daniel in "5 - Champion" (L44 header) | SUPPORTED | Holds on table column position. The cited quote is only names. |

Sample totals: 23 SUPPORTED (1 with a minor wording note), 4 OVERSTATED (3, 105, 117, 153).

Extra checks outside the sample:
- 157 FB-048 "Alex Little's data science segment may move to next week." Source (`TR/2026-10-22-pi-weekly-demo.json` L0098, speaker Erik Peterson): "We may have to scrub Alex's segment till next week." The source does not name Alex Little or say "data science." OVERSTATED. Fix: "Erik said 'Alex's segment' may move (which Alex is not stated)." Note there are two Alexes in the sources: Alex Glabman and Alex Little.
- 158 FA-178 "Chris was not aware of any other announcement." Source (`team-kitt.md` L104): "elijah 14:25 asked Chris Henning, not aware of any other announcement." The log does not say who was unaware. OVERSTATED. Fix: "The log says Elijah asked Chris Henning and records 'not aware of any other announcement'; it does not say who was unaware."

## 6. Other page problems found while checking (not in the brief list, but in the facts)

- E-owned: Erik's card heading "What they have said or owned" lists S1 - Policies facts. Source L10 says Owner = Bhavin. WRONG attribution. Fix: remove from Erik's "owned"; keep as "author field" only.
- "Never quoted as a speaker" lines are WRONG for four people:
  - Chris Hennig: speaker, `TR/2026-10-07-portfolio-intelligence-product-check-in.json` L0010, L0012, L0014.
  - Alex Little: speaker, same file L0015–L0027 (7 lines).
  - Matt Muyres: speaker, `TR/2026-09-28-pi-architecture-overview.json` L0018, L0020.
  - Manpreet Kaur: speaker, `TR/2026-10-07-portfolio-intelligence-product-check-in.json` L0032.
  Fix: remove the "Never quoted" line for these four and show the speaker lines. Keep "Not in our docs; nothing usable found" only where it is true (Beth Weeks, Maika Leibbrandt, Rachel Austin, Sarah Laue, Manpreet beyond L0032).
- Daniel and Erik cards list Confluence page text under "said". Page text is authored, not spoken. Label it as "Author field".
- Missing uncertainty: Erik's "(page author, as returned)" wording in the facts is removed from the page. The page should show "as returned" to keep the uncertainty visible.

## 7. Receipt summary

| Item | Count | Verdicts |
|---|---|---|
| Roles | 5 | SUPPORTED 3 (R1, R2, R3) + SUPPORTED-with-context 1 (R4), WRONG 1 (R5), OVERSTATED 1 (R6). Total 6 rows; R1 and R2 are the same person. |
| Asks | 13 | SUPPORTED 8 (A1, A2, A4, A5, A8, A9, A10, A12), OVERSTATED 5 (A3, A6, A7, A11, A13) |
| Merges | 7 | UNCHECKABLE explicit identity; flag visible on all 7; evidence not shown on page for all 7; conflict on ryanB (M3); M6 and M2 strongest |
| KITT grouping | 4 | Andre WRONG; TL;DR count wrong; Darren OK; others OK |
| Sample | 27 | SUPPORTED 23, OVERSTATED 4 |
| Verbatim (automated) | 160 | 154 exact in cited file; 6 found in `~/squire/data/dashboard.json` |

Verdict for the gate: DO-NOT-SHIP on facts until the WRONG and OVERSTATED rows are fixed (R5, A3, A6, A7, A11, A13, the Erik "owned" line, the Andre KITT entry, the "Never quoted" lines, and the TL;DR count).

## What I tried to break

- Checked every role against its source file, not against the fact's `claim_plain`. That caught R5 (FF-044's `who` field invents "owners").
- Checked every ask against the source sentence, not the fact title. That caught A7 (the cited sentence does not name Erik) and A11 (Vince's own words).
- Checked KITT membership against speaker lines and the roster, not against `source_label` text. That caught Andre (the roster says he posted nothing).
- Checked merges by searching all of `SQ` and `TR` for both names. That found three pieces of evidence the page omits and the `ryanB` conflict.
- Searched for a source that ties `aluther` to the Slack user ID `U7E4AHA05`. Found none in the files read (M4).
- Tried to find a source that gives "Alex's segment" a surname. Found none (item 157).
- Could not open Slack's live permalinks (only local exports read). All Slack claims are verified against the local export only.
- Automated verbatim check is file-level for Slack and Confluence (the quote exists in the file, not necessarily at the cited line). Line-level for transcripts.
