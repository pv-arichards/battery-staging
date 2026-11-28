# Facts gate: Canopy (site/canopy.html)

Receipt by agent 16a-haiku-audit-facts-canopy, 2026-10-22. Gate: facts. Reviewer did not edit site files.

## TL;DR

**Verdict: FAIL. Do not ship the facts until the WRONG rows are fixed.**

- 17 WRONG rows: a conflict that is not a conflict, a quote that is not in any source, a claim with no source, and 3 queue claims that other sources contradict.
- About 40 OVERSTATED, placement, or note rows (section B): real facts with a hedge dropped, a relationship arrow or nesting that no source states, or a request written as a fact.
- ADR-0021 status PROPOSED is correct. The "no votes yet" claim is wrong (the confidence poll has names).
- Quotes are all real. All 121 cited quotes appear verbatim in their cited source. The problems are in what the panel says about them.
- Rendered page matches the generator data: 24 panes, 7 conflict cards, 0 mismatches (checked by script, `html_check.py`).

## Method

1. All 121 cited fact IDs (from `agents/11-sonnet-build-canopy/build_canopy.py`) are in `data/facts.json` with verify = "ok". Each `quote_verbatim` was searched, whitespace-normalized, in its source file (Squire research files under `/Users/andre.richardson/squire/research/`, or the transcript JSON line by id). Result: 121 of 121 found. For file sources, every quote is within 3 lines of the cited line number. Slack quotes are in the Squire file copy, not the live Slack link.
2. The panel text in `site/canopy.html` was compared with the node data in the generator. 0 mismatches.
3. Each of the 180 panel lines (what, does, depends, status, owner, plus the "no dependency" lines) was checked against its quote, and for relationship and context claims, against the transcript or source page around it.
4. ADR-0021 read in full metadata, status, votes, and poll sections (`squire/research/confluence/8657993850.md`).
5. The "not in our docs" queue items were searched in `data/facts.json` (all 1190 facts, including uncited ones).

Source links: Slack links are in `data/facts.json` `source_link`. Confluence pages: `https://innotas.atlassian.net/wiki/spaces/PSP0/pages/<id>`. Transcripts: `data/transcripts/<name>.json` by line id.

## A. WRONG (fix before ship)

| # | Panel location | Claim as on page | Verdict | Verbatim excerpt (source) | Fix |
|---|---|---|---|---|---|
| W1 | GraphMetadata: does; status; conflict card "gmeta" | "See the two sources that disagree about its dependencies"; "Sources disagree"; Conflict "GraphMetadata: dependency, or no dependencies?" | WRONG (not a conflict) | FG-015: "GraphMetadata and Calendar are foundation services with no upstream dependencies" (confluence 8593375236, service map). FG-045: "Foundational dependency for Calendar, Resource Load, and WorkPlan." (confluence 8594554901). Both can be true: it has no upstream deps and other services depend on it. | Delete the conflict card and the Conflict badge. Status: "Open question: does it have upstream dependencies? FG-015 says none." Keep the queued question. |
| W2 | Conflict "oneortwo", side b | Bhavin said "there is one policy for now" | WRONG quote | The phrase "there is one policy for now" is not in any source (grep, 0 hits). Transcript L0015: "just consider there is only one policy" (weekly PM KITT, 2026-10-21). Fact FC-015 text: "at this point, just consider there is outcome alignment policy." | Quote L0015 exactly: "just consider there is only one policy". Side a (FA-054 "DECISION: 2 Hardcoded policies...") is correct and stays. |
| W3 | Factstore: status | "confidence poll open, no votes yet" | WRONG | ADR table "Votes For / Against / Abstain" is empty (ADR L37-41), but the confidence poll row (L44-50) lists names: under 4 Confident "Matt Muyres, Darren Martin"; under 5 Champion "Daniel Rubinstein". FF-072 ("Under discussion - confidence poll open") is the template legend for PROPOSED (ADR L14), not this ADR's status. | "Formal votes table empty. Confidence poll lists three names (4 Confident: Matt Muyres, Darren Martin; 5 Champion: Daniel Rubinstein)." Cite ADR L44-50 with a fact ID (none exists yet). |
| W4 | Conflict "uiproto", side b; UI does line | "Elijah said some of the prototype is beyond slice one; Ryan described the prototype shown last Wednesday" and "(Ryan Baumgardner on the prototype)" | WRONG attribution | The word "prototype" is not said by Ryan or Elijah in these lines. FC-032 (Ryan): "what we showed last Wednesday"; FC-037 (Elijah): "even some of this is beyond. Slice one". Ryan does say "the policy playground we've had" (transcript L0069; no fact ID cites L0069). | Quote the real words. Add a fact ID for L0069 "policy playground". Drop "prototype" from Ryan and Elijah. |
| W5 | Team KITT: status | "the written scope was never read" | WRONG (no source) | grep for "never read": 0 hits. FA-214 is an AgilePlace card link (Elijah, 2026-10-20), described as "Card defining the team / deployment access (Planview.Capabilities)" (channel-docs-A L11). Nothing says the scope was unread. | Delete the clause. Status: "Scope is moving: the Unit of Work left on Oct 21 (FA-164)." |
| W6 | Portfolios: what, line 3 | "There, a Portfolios Project is called an Initiative." | WRONG | FG-108: "Portfolios stores the Project. The governance flow refers to the governed object as an Initiative." (confluence 8845590529 page "Rules and Policy Engine: Portfolios User Story") | "The governance flow calls the governed object an Initiative. Portfolios stores the Project." |
| W7 | Planview: depends "feeds" to PI | "Hands to" Portfolio Intelligence | WRONG (relation not stated) | FB-034 (Doug Neiner, 2026-10-22): "we're going to remove Ensemble, Planviewone, and PI from the dovetail mono repo". The only "hosting" line is in the same transcript, L0058-0059: "an application host that can support any number of features... Portfolio Intelligence being one of them". That is "hosted by", not "hands to". | Change to "hosted by an application host (Doug, transcript L0058-0059)". Cite that line. |
| W8 | Hero TL;DR, item 2 vs item 3 | "KITT's work is Policy, the Fact Store..., the Unit of Work and the UI." vs "The Unit of Work is leaving KITT" | WRONG (self-contradiction) | FA-164 (Josh): "We lost UoW responsibility". | Item 2: "KITT's work was Policy, the Fact Store..., the Unit of Work and the UI." Or drop the UoW from item 2. |
| W9 | Unit of Work: depends "needs" Team taking it | "Another team is taking it" (label "needs") | WRONG relation label | FA-142 (Elijah): "A team is coming over to take the Unit of Work". The other team takes it. The UoW does not "need" it. Team-taking-UoW node says "feeds" (correct) for the same fact. | Use the same arrow both ways, "taken over by" (team to UoW), and fix the UoW line. |
| W10 | Queue "ownui" (Who owns the UI updates) | "No source names an owner" | WRONG premise | FE-022 (Bhavin, 2026-10-05, PM transcript L0020): "It seems that Jessica owned the UI part here." FE-076 (Bhavin, L0117): "There's a UI is owner of this part design team". Both hedged. | Cite FE-022 and FE-076 as hedged leads. Keep the question open. |
| W11 | Queue "sor" (systems of record for PI) | "Only Portfolios is called a system of record, and only inside one proposed use case" | WRONG premise | FD-478 (Aaron Luther, 2026-09-28, PI architecture overview L0010): "the things that are specific to portfolio intelligence that we're terming facts are the system of record for PI." FD-453 (same person, L0007): "We're using Data Fabric initially as the system of record." | Rewrite the queue text and add FD-478 and FD-453. |
| W12 | Queue "datafabric" | "Named as the cross-tenant analytics home...; no definition" | WRONG premise | FD-101 (Darren Martin, 2026-09-22, placeholder 1 L0216): "data fabric, which is a six-hour snapshot in the shape of portfolios data." That is a description. | Cite FD-101 as a hedged description. Keep the owner question. |
| W13 | Queue "ownfs" (who owns building the Fact Store) | "...no later status or owner of the build found" | WRONG premise (weak) | FE-091 (Elijah Manor, 2026-10-05, updates on policy engine L0157): "we also own the mutation store as well, which is part of this, and also other teams need it". "We" is not named. | Cite FE-091 and ask who "we" is. |
| W14 | Queue "gmeta" | "Two Jun 18-19 pages disagree about it" | WRONG premise | See W1: the two lines do not contradict. | Reword the queue: "Does GraphMetadata have upstream dependencies?" with FG-015 and FG-045 as context. |
| W15 | Footer promise: every line "carries a footnote or says Not in our docs; question queued" | "No dependency is stated in our docs for this box." on outcomeTeams, portTeam, notif | WRONG (promise broken) | The line has no footnote and no queue link. | Add a queued question link on each, or a footnote to the fact that says the box has no dependency. |
| W16 | Architects (External architects) | "external architects" (Squire gloss); "Daniel Rubinstein wrote the architecture pages" | Unflagged conflict + WRONG | FG-030 (Metaverse exec summary L11): "Daniel Rubinstein, Chief Architect, Planview". "External" is Squire's word in team-kitt.md L5, not a speaker's. | Drop "external", or add a conflict card. Drop "wrote the architecture pages" (see O20). |
| W17 | Data Fabric / ADR-0021 (unflagged conflict) | ADR-0021 says Data Fabric is downstream OLAP | Unflagged conflict | FD-453 (Aaron Luther, 2026-09-28): "We're using Data Fabric initially as the system of record." vs ADR-0021 L172 (confluence 8657993850): "Snowflake / Data Fabric stays downstream OLAP; never authoritative." ADR was last modified 2026-10-02 (newer), so record both and do not resolve. No fact ID exists for ADR L172. | Add ADR L172 to `facts.json` with a fact ID, then add a Data Fabric conflict card. |

## B. OVERSTATED (fix)

| # | Location | Claim | Verdict | Excerpt | Fix |
|---|---|---|---|---|---|
| O1 | Planview: what, line 2 | "Shared or reusable code belongs in the Planview.Framework, Planview.Infrastructure and Planview.Gateway repos." | OVERSTATED (word "repos" added) | FA-002: "shared/reusable components belong in Planview.Framework, Planview.Infrastructure, Planview.Gateway" | Drop "repos". |
| O2 | PI: status "open" | "Phase 0 closing celebration was listed for Oct 15" as the status | OVERSTATED | FA-097: "Phase 0 (Portfolio Intelligence) Closing Celebration"; meetings.md L16: organizer "unknown", attendance "not read". A calendar listing is not a status. | Move to "What it does" or drop the status. |
| O3 | PI: depends "needs" AdaptiveWork; AdaptiveWork: depends "used_by" PI | "Portfolio Intelligence reads its configuration" | OVERSTATED | FF-040: "read AdaptiveWork configuration to discover what rules the customer already runs" (the policy data-mapping step, page S1-B L111) | Say "the policy data-mapping step reads AdaptiveWork configuration". Do not draw the PI arrow. |
| O4 | PI: depends "needs" Portfolios; Portfolios: depends "used_by" PI | "Portfolio Intelligence reads projects and funding" | OVERSTATED | FG-123: "Portfolios remains the system of record for the Projects and funding data used by this story." Not PI. | "The governance use case (proposed) uses Portfolios projects and funding." |
| O5 | PI: does "Hands to Slice 1"; Slice 1 "first build increment of Portfolio Intelligence" | "Hands to Slice 1" and "of Portfolio Intelligence" | OVERSTATED | FC-008 (Shawn, transcript L0010): "it says slice one is the first build increment." The sentence does not name PI or say "hands to". | "Slice one is the first build increment (Shawn, 2026-10-21, 'the overview' not named)." Drop the arrow or label it "as stated in overview". |
| O6 | Slice 1: does "Must prove..." | "Must prove the team can create or load, save, retrieve, display, activate and identify the policy" | OVERSTATED ("should" to "must") | FF-033: "The first technical slice should prove that the team can:" (S1-B L70). The list items after the colon were not checked word by word. [NV] for "retrieve, display, activate, identify". | Use "should". Quote the list items from L72-L80. |
| O7 | Slice 1: does "Each policy is evaluated every 24 hours" | Plural "each policy" | OVERSTATED (minor) | FB-019 (Bhavin, L0029): "we are evaluating the policy in a slice one, every 24 hour" | "The slice-one policy is evaluated every 24 hours. The first trigger is manual." |
| O8 | Slice 1: depends "needs" Ontology | "Epics C to F need the governed baseline" linked to the Ontology box | OVERSTATED (wrong target) | FF-038/039: "Nothing in Epics C–F can run without this stage." The stage is the whole S1-B baseline (Ontology, Mapping, Outcome, Policies). | Point the arrow at the S1-B baseline stage, not the Ontology box. |
| O9 | Slice 1: depends "feeds" Team KITT | "Team KITT works on it" | OVERSTATED | FA-121 (rniemeyer, "a meeting to discuss slice 1") and FA-057 (Elijah, "a few of us") do not name KITT. The channel topic line in team-kitt.md (L6) says the channel covers "Fact Store / Mutation Store 'slice 1'". | Cite the channel topic line and mark it as an inference. |
| O10 | Slice 1: owner | "Bhavin Patel is Primary owner of the S1 - Policies page" under Slice 1's "Who owns it" | OVERSTATED (placement) | FF-001: "Owner: Primary Bhavin Patel" is the Policies page owner, not Slice 1's owner. | "Owner of the S1 - Policies page (not Slice 1)". Slice 1's owner stays "?". |
| O11 | KITT: what, line 1 | "Eric Totte suggested KITT may be..." (hedge "may") | OVERSTATED (hedge word changed) | FA-039: "perhaps thats more platform enablement vs. capability teams" | Quote the hedge as "perhaps". |
| O12 | KITT: does, Policy UI | "Works on the Policy UI and the Policy work" | OVERSTATED | FC-075 (Ryan, L0145) names no team: "A container is going to be the grid and the filter and the details panel". FA-165 (darren.martin) only says "if we lose FS and Policy responsibility". | Cite FA-165 for Policy. Say "Ryan Baumgardner has been on the policy UI (FA-122)". |
| O13 | KITT: depends "needs" design | "Design comps (Figma) for the policy UI" as a KITT need | OVERSTATED (relation not stated) | FA-063 and FA-065 are Figma comps made by Design. No source says KITT needs them. | Drop "needs". Use "Design made Figma comps (FA-063, FA-065)". |
| O14 | KITT: depends "needs" architects; architects "feeds" KITT | "Architects answer questions in #team-kitt" | OVERSTATED (attribution) | FA-100 is Squire's own note: "Daniel/Aaron = external architects answering questions." (team-kitt.md L5). It is not a speaker. | Mark "Squire's note". |
| O15 | KITT: depends "needs" Team taking the UoW | "Another team is coming over to take the Unit of Work" | OVERSTATED (word "another" added; relation) | FA-142: "A team is coming over to take the Unit of Work" | Drop "another". Use the fix in W9. |
| O16 | Policy: depends "used_by" UI | "The UI shows policies" | OVERSTATED (request as fact) | FA-044 (Bhavin, 2026-10-20): "Asks for 5-min demo ... wants ... Policy page listing PI policies" | "Bhavin asked for a policy page (FA-044)." |
| O17 | Policy: owner | "Bhavin Patel is Primary owner of the S1 - Policies page." | SUPPORTED, but placement | FF-001 | No change to text. Note: it is the Policies page owner, not the Policy box owner. |
| O18 | Fact Store: what, line 2 | "ADR-0021 says the Mutation Store is Project 2030's authoritative fact system of record" | OVERSTATED (proposal written as settled) | ADR title (FF-075): "Establish the Mutation Store as Project 2030's authoritative..." ADR status is PROPOSED (ADR L29). | "ADR-0021 (PROPOSED) proposes the Mutation Store as..." |
| O19 | Fact Store: owner | "ADR-0021 author is Daniel Rubinstein" cited to FF-071 | Citation mismatch | FF-071's quote is the status row "| Status | PROPOSED |", not an author line. Author is at ADR L5 and L31. | Cite the author line. Add a fact ID for it. |
| O20 | Architects: does | "Daniel Rubinstein wrote the architecture pages and ADR-0021." | OVERSTATED (cites status row) | Authorship is in ADR metadata (L5 "Author: Daniel Rubinstein"). "Architecture pages" is not in any cited quote. | "ADR-0021 lists Daniel Rubinstein as author." |
| O21 | UI: what, line 1 | "The policy page: ... (Bhavin's demo ask)" | OVERSTATED (request as description) | FA-044 is a request. The demo (FB-008, FB-027) and FC-032 show part of it. | "Bhavin asked for X. The demo showed Y." |
| O22 | UI: status | "the team said it could not make all design updates by then" | OVERSTATED (hedge dropped; one speaker, not the team) | FC-043 (Elijah): "we probably don't have time to make all the updates that they just showed us before tomorrow." | "Elijah said they probably lack time for all design updates." |
| O23 | UI: does "(Ryan Baumgardner on the prototype)" | Ryan's name tied to the word "prototype" | OVERSTATED (see W4) | FC-032: "So this is generally what we showed last Wednesday" | "Ryan showed (last Wednesday)..." |
| O24 | Ensemble: depends "feeds" UI | "Top bar" | OVERSTATED (relation) | FC-075 (L0145): "the thing that encompasses us is going to be ensemble." "Encompasses", not "feeds". | Relabel as "encompasses". |
| O25 | Ensemble and Planview blue toolbar | Ensemble is "the top bar" (FC-074); UI runs in "the Planview blue toolbar" (FC-080) | Doubt (possible same object) | Ryan says "the bar... that's ensemble" (L0143) and, a few lines later, "the blue toolbar that we always show on Planview... that's the shell" (L0155). The page treats them as two things. | Ask Ryan whether these are one bar. Until then, show both as "possibly the same". |
| O26 | Outcome Teams: does | Shawn: "they do not understand where teams are or what the overall plan is" | WRONG attribution (listed as overstated here, it is a misquote) | FA-126 (Shawn, 2026-10-20): "I just don't feel like I understand where teams are at, what the plan is etc across the project" | "Shawn said he does not feel he understands where teams are or what the plan is." |
| O27 | UoW team: status | "Squire found no answers on who takes it or what moves" | OVERSTATED (scope dropped) | FA-071 (Squire): "NOT FOUND outside excluded channels." | Add "outside excluded channels". |
| O28 | Notifications: what, line 2 | "The first MVP never notifies an approver..." | OVERSTATED (label swap) | FF-118 says "P0.5 is warn-only: ... never notifies an approver on the user's behalf." "First MVP" is from a different page (Governance in PI, "the first MVP should warn and recommend"). P0.5 = MVP is not stated. | Use "P0.5 (warn-only) never notifies..." or cite the MVP page. |
| O29 | AdaptiveWork: does "rejects one database ... because it would re-create the monolith" | Single reason | OVERSTATED (partial reason) | FF-104 is the monolith reason only. ADR L138 also says "Rejected for tenant sharding + master directory." | Add the second reason. |
| O30 | Ontology: does; used_by OA | "Outcome Alignment reads it" | OVERSTATED | FG-131: "so the policies read a definite answer" (all policies, not OA alone) | "Policies read it (FG-131), including Outcome Alignment." |
| O31 | Ontology: does | "GraphMetadata owns the Work Breakdown Structure as an ontology graph." | OVERSTATED (placement) | FG-013 is about GraphMetadata, not the ontology. | Move it to GraphMetadata's box only. |
| O32 | Ontology: status | "The team held off moving the ontology code (Oct 1)" | OVERSTATED (condition dropped) | FA-001: "we have held off on moving the ontology code until we have clarity" | Keep "until we have clarity". |
| O33 | Nima: does, second clause | "does not decide whether a funding change exceeds a business band" cited to FG-119 only | Citation incomplete | FG-119 covers only "Nima provides access authorization." The second clause is FG-120 ("...business Authority and Tolerance band"). | Cite FG-120 too. Use "Authority and Tolerance band" wording. |
| O34 | Conflict "oneortwo", side a | "Shawn quoted the spec: two warn-only policies" | OVERSTATED | FA-200 (Shawn, dashboard.json L1775): "Two warn-only policies, POL-001 and POL-002, evaluated daily or on demand." It is Shawn's own words, not clearly a spec quote. | "Shawn wrote: ..." |
| O35 | Conflict "boundary" | Conflict card | NOT A CONFLICT as quoted (see section C) | | Move to open questions. |
| O36 | Legend and layout | "Dashed boxes are neighbors: things next to KITT that the docs name." "Solid boxes nest inside each other." | OVERSTATED (layout implies relation) | Only some neighbors are linked to KITT in a source. AdaptiveWork and Portfolios sit under Planview. Portfolios team, Ensemble and Outcomes teams sit under Slice 1. | Say "placement is layout, not a stated relation", or place only what a source ties. |
| O37 | Placement: Planview > PI nesting | PI sits inside Planview | OVERSTATED (relation) | The queue item "whatpv" says the Planview-PI relation is unknown. Doug (FB-034) says PI is hosted (W7). | Nest only if sourced. Otherwise place PI beside Planview. |
| O38 | Placement: KITT > Notifications, GraphMetadata, Data Fabric, Ledger, Nima, Detect, Ontology | Next door to KITT | OVERSTATED (relation) | No source ties these to KITT. Notifications: FA-172/173 (who owns it, unknown). GraphMetadata: no KITT link in any cited fact. | Move or re-label as "related to Policy, not KITT". |
| O39 | Kind labels (Company, Product, Slice, Team, Work, Neighbor) | Page categories | Note | No source gives these categories. They are page judgments, not facts. | Label them "page category". |
| O40 | Conflict "uiproto" side a and b; design status | Bhavin "all set" (FA-043, Oct 16) vs Elijah "probably don't have time" (FC-043, Oct 21) | Unflagged tension | Newer source (Oct 21) disagrees with older (Oct 16). | Record as a Doubt, not a conflict. |

## C. The 7 conflicts (each one checked)

| Conflict | Real? | Quotes correct? | Verdict and fix |
|---|---|---|---|
| oneortwo (one or two policies) | Yes | Side a: yes (FA-054 DECISION). Side b: NO (W2). | Keep. Fix side b (W2). Fix a-side "quoted the spec" (O34). |
| gmeta (dependency or none) | No | n/a | Remove (W1). |
| notif (who owns notifications) | Yes, but both sides are guesses | Yes (FA-172 "maybe catapult?", FA-173 "my money is an AW one") | Keep. Label both as guesses. |
| nima (competing engine or authorization only) | Yes | Yes (FF-046 WS3 "New Governance engine (Nima)" and FG-119/120) | Keep. Add FG-120 to side b (O33). |
| detect (where Detect sits) | Yes, a name used at both ends | Yes (FF-115, FF-117, FF-056) | Keep. Label as "same name at two points". |
| boundary (what KITT keeps) | No, as quoted: the sides are consistent. FA-149 (other team does sync; KITT builds new fact store) and FA-141/FA-192 ("part of mutation store goes to someone else... not sure where that stops") agree. Josh's line (FA-164) is about the UoW, not the fact store. | Mostly | Move to open questions (O35). |
| uiproto (is the demo a prototype) | Yes, a real tension between Bhavin (FB-028 "nothing is ... prototype") and the "policy playground" remark (L0069) | Side b: NO (W4) | Keep. Fix side b (W4). |

## D. ADR-0021 status

- **Holds.** Metadata L29 reads "Status | PROPOSED" and L31 reads "Author | @Daniel Rubinstein", date 2026-07-09 (L32). The page says PROPOSED. Nothing newer marks it ACCEPTED or REJECTED. The ADR was last modified 2026-10-02 (INDEX.md).
- The text "Under discussion - confidence poll open" is the template legend for PROPOSED (ADR L14), not a statement about this ADR. Cite the status line, not the legend (see W3).
- "No votes yet" is wrong for the poll (W3). The formal votes table is empty (L37-41).
- Fix: cite L29 for PROPOSED. Add a fact ID for it (none exists; FF-071 quotes the same row, which is good enough for the status word itself).

## E. "Not in our docs" queue items

| Key | Claim | Check | Verdict |
|---|---|---|---|
| whatpv | Planview, PlanviewOne, PI, 2030: docs only use the names | 39 hits in facts.json; mostly names. FB-034 and the L0058-0059 "application host" line give a partial relation. | Holds with note (partial answer exists: W7) |
| ownpi | Owner of PI overall | No owner hit (FD-314 is unrelated) | Holds |
| ownfs | Owner of the Fact Store build | FE-091 (Elijah): "we also own the mutation store" | WRONG premise (W13) |
| ownont | Owner of the ontology | No owner hit beyond the page (FG-013 is GraphMetadata) | Holds |
| ownledger | Owner of the Platform Ledger record | FF-014 only (the question itself) | Holds |
| detrec | What Detect and Recommend are | FF-115, FF-117, FF-056 only | Holds |
| gmeta | Two pages disagree | No (W1) | WRONG premise (W14) |
| ownui | Owner of the UI | FE-022, FE-076 (hedged) | WRONG premise (W10) |
| datafabric | No definition or owner | FD-101 defines it (W12) | WRONG premise |
| sor | Only Portfolios is an SoR | FD-478, FD-453 (W11) | WRONG premise |
| notif | No owner found | FA-172, FA-173 are guesses only; FC-121 is about shared components | Holds |

## F. Lines that were checked and hold

- Planview: depends on Ryan's blue toolbar (FC-080, transcript L0155 context), and "not in control" (FC-073, L0143).
- PI: weekly demo listing (FA-095; the Oct 22 demo was then held, so the listing is stale but not wrong); "build under governance capability" (FB-008); "Policy Engine" definition (FF-148); governance doc (FF-146); "Policy feature" built under governance (FB-008); "Slice 1 is the first step" (FB-010, L0020).
- Slice 1: "policy only reads data" (FB-013); "Team meeting, slice 1 of fact store" (FA-121, "Starting a meeting"); Epics C-F "need this stage" (FF-039, FF-038, wording only); status items (FF-020 "Erik NOT STARTED", heading "B1 - Ontology and Mapping"; FF-023 "Dominique DONE"; FF-025 "Policies - Bhavin DONE").
- KITT: "Weekly PM & KITT Dev Team" (FA-049); "moving to Planview.Capabilities" (FA-040); "builds new fact store" (FA-149); "lost UoW" (FA-164).
- Policy: definition (FF-121); engine (FF-148); "still in development" (FB-009); "Slice 1 does not block, change source, write back" (FF-010, wording "Slice 1 never" is minor); pass to Ledger and fail to Detect (FF-057, FF-056); Unknown not Pass (FF-159, FF-183); reads ontology (FF-021); Ledger records (FF-027); Ledger excluded from policy stories (FF-018 under "Not included as policy stories", S1 - Policies L66-67: holds).
- Outcome Alignment: POL-001 (FG-134); linked outcome check (FB-012, L0021); pass/fail (FB-023); Boolean (FB-017); one response type (FB-014); active only, versions (FB-020, FB-024, FB-026).
- Fact Store: aka mutation store (FA-019); correlation_id and UoW registration (FA-020, FA-021); single commit (FA-025); side effects (FA-026); analytics to Data Fabric (FF-103, ADR-proposed); facts cannot be removed (FA-146).
- UoW: registration (FA-021); snapshot_id (FA-022); no transaction for slice 1 (FA-069); "Eric does not think it blocks" (FA-151 with FA-151 context, L76 thread: "i dont think so (blocking)").
- UI: built on Pvds (FB-027; FB-008 has "fully built on Pvds component"); container (FC-075); Ensemble is outside team assembly (FC-079, L0154); "not in control" (FC-073).
- AdaptiveWork: data mapping reads AW config (FF-040, wording only); Metaverse (FG-032); HybridSolutions API/UI layer (FG-002, full sentence at L15).
- Portfolios: system of record (FG-123, "data used by this story"); "not a current feature" (FG-106 says the use case "does not describe a current Portfolios feature"; the page's "is not" is a small overstatement, fix: "does not describe a current feature"); no write-back (FG-124).
- Ontology: read-only access to Outcomes (FG-144, "them" = Outcomes); policy reads ontology (FF-021); PI wants links (FG-131).
- Data Fabric: authorization approach for first MVP (FF-151); receives fact events (FF-096).
- Nima: authority (FF-097); owns tuples/API (FF-101); permissions for fact store (ADR-proposed; the ADR consumes Nima's tuples, L94-96).
- Notifications: first example "Forecast cost is more than 10%..." (FF-043, Governance in PI page; wording "first concrete policy example" is from S1-B L127); "no owner agreed" (FA-172, FA-173).
- Portfolios team: joined call (FA-180); skill for Polaris submodule (FA-181).
- Design: "all set" (FA-043, Oct 16 quote); Wendy's Figma page (FA-063); Kaitlin's section (FA-065).
- Outcome teams: FA-125, FA-127 (wording OK).
- Ensemble: "top bar is Ensemble" (FC-074, L0143); "not part of our assembly" (FC-079, L0154).

## G. What I tried to break

- Quotes: searched every one in its cited file (121 of 121). Line numbers within 3 lines (file sources). Transcript line ids exact.
- Rendered page vs generator: 24 panes and 7 conflict cards compared line by line; 0 mismatches.
- Context: read the transcript lines around FC-015, FB-010, FB-028, FB-011, FC-032, FC-037, FC-043, FC-075, FC-079, FC-080, FB-008, FB-029, FB-034, FA-151 and the Squire file lines for FA-071, FA-100, FA-214, FF-001, FF-018, FF-020, FF-043, FF-046, FF-115, FF-118, FG-002, FG-015, FG-045, FG-120, FG-144, FA-039, FA-044.
- ADR-0021: status, votes, poll, author, governance line, rejected alternatives, ADR metadata.
- Queue items: grepped all 1190 facts for each key; found contradictions for ownfs, ownui, sor, datafabric (W10-W13).
- Did NOT do: a full word-by-word check of the FF-033 list items (O6, [NV]); a check of every FG-page paragraph beyond the quoted lines; checks on "Not in our docs" items for kitt, uow, who_uow, scope beyond grep (grep showed no owner hits, but I did not read those sources in full).

## Doubts and fixes

- Doubt: "retrieve, display, activate, identify" in Slice 1 (O6) is not checked. Fix: read S1-B L72-L85 and quote the list.
- Doubt: Ensemble and blue toolbar may be one object (O25). Fix: ask Ryan, then merge or keep both labelled.
- Doubt: "Who is 'we'" in FE-091 (W13). Fix: read FE-091's transcript context (PM updates Oct 5, L0150-0160) and name the team, or leave as a question.
- Doubt: the Data Fabric conflict (W17) rests on ADR L172, which has no fact ID. Fix: add the ADR line to facts.json (verify ok) before publishing the conflict card.
- Doubt: "Team KITT works on Slice 1" (O9). Fix: cite the team-kitt.md topic line or soften it.

## Verdict for gate

**FAIL.** Fix W1-W17 before ship. Then re-run this gate (facts) and the design and reader gates. Per the claims-verification rules, nothing here is UNCHECKED: this receipt exists. The fixes are not yet applied to the page, so the page is not yet clean.

Last line of defense: pick any row, open the link, and search the excerpt. It takes 10 seconds.
