# Check (round 3, last): KITT deck v2, section g ("7. What Squire was supposed to tell you about KITT"), 2026-11-10

Checker: Sonnet, medium effort. Read-only apart from this receipt. Read in full: parts/CHECKER_BRIEF.md, parts/BRIEF.md, parts/section_g.py (7 slides, g1-g7), the round 2 receipt, source section 7 of kitt-catch-up.html (all 14 points, extracted by script from `<section id="s7">`), the trace rows for g5-g7. Opened for the claims on g5-g7: the glossary draft (`.../squire-dashboard/sq-private/notes/2026-11-04-glossary-and-scope-draft.md`, 184 lines: lines 6, 30, 69-71, 99, 107-109, 125-126, 129, 139-140, 165-177), kitt-repos.json, sources-from-jackson.md, source-map-2026-10-29.md (lines 8-20), config.local.json (kitt_focus `_about`), reports/sections/1-squire.md, 1-squire-gaps.md, 5-docs.md (lines 55-58), 2-slack.md (line 36).

Result: FAIL (2 blocking, 7 non-blocking). Round 2's blocking item (false "what a policy is: not stated") is fixed. The same kind of error is still on g7: "Not stated in the sources" for words that the glossary draft (the file g7 links) defines.

## Round 2 items: fixed / partly / not fixed

| # | Round 2 item | Status | Exact quote now on the slide | Why | Remaining |
|---|---|---|---|---|---|
| N1 | g6 "what a policy is: not stated" (BLOCKING) | FIXED | g6 term "policy, Decision": `Policy: "The rulebook a Decision is checked against: applies_to, predicate, effect (warn, block, escalate)". Decision: "The only writer. A signed, scoped, atomic changeset." (glossary draft)` | Draft table row 41: `Policy \| The rulebook a Decision is checked against: applies_to, predicate, effect (warn, block, escalate).` Row 40: `Decision (Change Decision) \| The only writer. A signed, scoped, atomic changeset.` Word for word. The slide drops "(Change Decision)", which does not change the meaning | None |
| N2 | g6 context "each with a limit" | FIXED | `Squire's notes record descriptions of KITT's work; two have a stated limit.` | Limits: draft pending, 10-29 text not quoted. Point 1 has none, so "two" is right | None |
| N3 | g6 "builds a longer sentence from that message" | FIXED | `Squire's draft has a longer sentence citing that message` | Draft line 172: `Source: Slack message by Ryan Niemeyer, #p1-pd-pm-all, 2026-10-30` | None |
| N4 | g6 plain line drops "(UI to API to backend)" | PARTLY | `In everyday words: building the Fact Store and policy features, pushing for something end to end that can clear a path for others. (summary)` | "(UI to API to backend)" is still dropped and "end to end" is still unexplained in the plain line (the quote above it holds the explanation). "Fact Store" now rests on the term | Non-blocking: write "end to end (from the screen to the back end)" |
| N5 | g7 term "Facts Mutation Store" link to Fact Store | PARTLY, and the new wording is now false | `Not stated in the sources: whether it is the same as the Fact Store.` | See B1: the glossary draft line 140 does state it | See B1 |
| N6 | g7 three points split one sentence | NOT CHANGED, accepted | `The items` / `Where they were read` / `What may be missing` | Meaning and hedge kept | None |
| Check 3 | terms "Decision", "applies_to, predicate, effect", "sign-off" | FIXED | g6 terms: `policy, Decision` and `sign-off, applies_to, predicate, effect, atomic, UI, API, backend, config.local.json` -> `Not stated in the sources` | Present. ("atomic" is inside the Decision definition and also listed "Not stated": fine, it is not explained) | None |
| R1-7 | g6 "Fact Store" term: ADR-0021 | FIXED | `Renamed from "mutation store"; "the one write-and-record system for platform data" (ADR-0021).`; `sources` now holds L_ADR21 | 5-docs.md line 57: `Fact Store: the one write-and-record system for platform data. [ADR-0021](https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850)`; link matches. 1-squire.md line 62: `Fact Store (renamed from "mutation store"...` | None |
| R1-9 | g5 "team-change watch" had no slide text | FIXED | `Squire's team-change watch covers five KITT code folders (repositories), supplied by you on 2026-11-04` | HTML: `Team-change watch, five KITT repos, supplied by you on 2026-11-04`. Term row now has a sentence to attach to | None |
| R1-11 | g6 "sign-off" no term | FIXED | see Check 3 row above | | None |
| R1-13 | Trace: stale rows | MOSTLY FIXED | Rows for g5/g6 now match the slides (e.g. `g6: Not stated in the sources: how the three connect.`) | Row 103 (g7 term Facts Mutation Store) still carries the false "not stated" (B1) | Fix with B1 |

## Check 1: every sentence on g5, g6, g7 against its source

| Item | Verdict | Exact quote (source) | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| g5 title, context | same meaning | HTML: `Team-change watch, five KITT repos, supplied by you on 2026-11-04` | Question title; "one note that conflicts with the list" = 1-squire-gaps.md line 41 `This conflicts with the ps-p0 repos Jackson listed on 2026-11-04; the files do not resolve it.` | None |
| g5 point "Five code folders" | same meaning | HTML: `ps-p0/Planview.Framework (back end), ps-p0/Planview.Capabilities (back end), ps-p0/policy-playground (front end), ps-p0/Planview.Runtime, pv-platforma/dovetail projects/PI (front end).` | List word for word, date kept. "Squire's" added to "team-change watch": 1-squire.md line 20 `Team change watch: five KITT repos` is Squire's note | None |
| g5 same point, Runtime label | added gap vs the linked file | kitt-repos.json: `"repo": "ps-p0/Planview.Runtime", ... "lane": "back end"` | The page the slide links labels Runtime "back end"; the HTML and slide leave the label off. Not a wrong statement, but the labels are shown for four of five | Non-blocking: add "(back end)" to Runtime, or note "no label shown on the catch-up page" |
| g5 "The labels are guesses" | same meaning | HTML: `The lane labels are marked guesses.`; kitt-repos.json `lane = a guess, shown as a guess (Decision 48).` | "lane" retold as "back end and front end labels"; the "lane" term is on g3 | None |
| g5 "A conflicting message" | same meaning | source-map-2026-10-29.md line 19: `The team is "not really doing much in ps-p0 at the moment" (GitHub organization ps-p0).` Row date 2026-10-27, `Slack DM, Ryan Baumgardner` | "doing little" = "not really doing much"; speaker, DM, date kept; "files do not resolve it" kept | None |
| g5 terms | one "Not stated" is false | draft table row 88: `Dovetail \| "A front end component integration infrastructure. It allows applications, written in React using Typescript, to be quickly and easily embedded into other Planview applications."` | g5 term line `back end, front end, ps-p0, pv-platforma, dovetail, projects/PI -> Not stated in the sources` covers "dovetail". The draft (a Squire file) defines Dovetail. The draft is not linked on g5, so non-blocking | Non-blocking: split "dovetail" out with the draft's words and add the draft to g5 `sources` |
| g6 title, context | same meaning | HTML: `Squire's notes also record, as KITT facts:` | "two have a stated limit" supported | None |
| g6 point 1 "Ryan Niemeyer's own words" | same meaning | 2-slack.md line 36: `Quote: "Our team (KITT) is building the fact (mutation) store and policy functionality." - 2026-10-30`; speaker `Ryan Niemeyer introduced KITT to other devs` | Real Slack words, speaker and date kept, not mixed with the draft wording | None |
| g6 point 1, plain line | missing | Brief check 4 / rule: `A quote with a technical word gets a plain line` | The quote has "fact (mutation) store" and "policy functionality" and has no `plain` line (point 2 has one) | Non-blocking: add `In everyday words: his team is building the Fact Store and policy features. (summary)` |
| g6 point 2 "Squire's draft sentence" | same meaning, with one source gap | HTML: `a draft that is pending your sign-off`; 1-squire.md line 24: `that draft is marked as pending Jackson's final sign-off at :177`; draft line 172: `Team KITT is building the fact (mutation) store and policy functionality, pushing for something end to end (UI to API to backend) that can unblock a path for others.` | Quote word for word from the draft. BUT draft line 177 does not say "pending sign-off". It says: `Fix still open: open the spreadsheet in SharePoint before this goes to Jackson as final.` (about the roadmap spreadsheet). The words "pending ... sign-off" are the research notes' reading of that line | Non-blocking: say "pending, per the research notes: the draft says a check is still open before it goes to you as final" |
| g6 point 2 "Approved short description" | same meaning | 1-squire.md line 24: `Approved short description: building ...` | Real draft file has no word "Approved" (grep: only line 177 matches "final"). The slide says "One research line calls it" and also says pending: honest | None |
| g6 point 3 | same meaning | HTML: `a 10-29 description you approved is in SD/sq-private/config.local.json (text not quoted in the research)`; config.local.json kitt_focus `_about`: `approved by Andre on 2026-10-29` | Date and "approved" kept; no quote added | Non-blocking: the HTML links only the draft file, so config.local.json is not linked; adding its link would help the reader |
| g6 terms "Fact Store", "policy, Decision" | same meaning | see Round 2 table | | None |
| g7 title, context, 3 points | same meaning | HTML: `Separately, Squire's notes list roadmap items for KITT (Facts Mutation Store, Workflow Rule Engine, Business Rule Engine, Business Rules / Workflow Rules / Policy, Write Back - Policy), read from a cut-off search excerpt.`; draft line 174: `(read as a search excerpt, which was cut off, so KITT may have more items)` | Five items word for word; cut-off and "may be more" hedge kept | None. (B1 covers the context line) |
| **B1** g7 term and context: "Facts Mutation Store" | **FALSE "Not stated"** | draft line 140: `"Mutation Store" versus "Fact Store". The Org page (2026-11-04) and the TechnicalRoadmap (2026-11-03) say "Mutation Store" / "Facts Mutation Store". ... So the team uses "Fact Store" now; the Org page and roadmap have not caught up.` | The file g7 itself links says the roadmap's "Facts Mutation Store" is the older name for the Fact Store. Slide says `Not stated in the sources: whether it is the same as the Fact Store.` and the context says `Not stated in the sources: how these items connect to the descriptions on the previous slide.` (the previous slide names the "fact (mutation) store") | **BLOCKING.** Term: `("Facts Mutation Store", "The glossary draft says the roadmap and the org page say \"Mutation Store\" / \"Facts Mutation Store\" and \"have not caught up\" with the team's newer name \"Fact Store\" (draft, 'Mutation Store versus Fact Store'). Another research file calls this \"appears to be ... ⁱⁿᶠ\" (5-docs.md line 58): not confirmed.\")`. Change the context to say the draft links the roadmap item to the Fact Store name, with the 5-docs.md hedge. Update trace row 103 |
| **B2** g7 terms "roadmap, the engines" | **FALSE "Not stated"** | draft row 6: `Roadmap \| The durable sequence: the intended progression of capabilities that carries the POC and MVP toward the longer-term vision.` Row 71: `BRE (Business Rule Engine) \| "Evaluates rules, returns approve or reject. Same engine, different rule sets": mutation rules in the Governed Mutator, customer policies in Policy Governance.` Row 87: `WRE (Workflow Rule Engine) \| ADR-0020 title: "Adopt a Workflow Rule Engine for PlanviewOne, Riding Over ADR-0019's Business Rule Engine."...` | Slide term line `roadmap, the engines, Write Back - Policy, search excerpt -> Not stated in the sources` covers words the draft defines. (Row 6 "Roadmap" is the glossary's meaning of the word; the g7 items come from a spreadsheet called TechnicalRoadmap, so say "glossary draft's meaning") | **BLOCKING** (same class as round 2 N1). Split into `("roadmap", "<row 6 words> (glossary draft)")`, `("Business Rule Engine", "<row 71 words> (glossary draft)")`, `("Workflow Rule Engine", "<row 87 first sentence> (glossary draft)")`; keep `Write Back - Policy, search excerpt` as "Not stated in the sources" (grep of the draft found no "Write Back" definition) |

## Check 2: nothing dropped (source section 7, 14 points; g5-g7 are points 12-14)

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Point 12 (five repos, labels guesses) | present | g5 | List and "marked guesses" present | None |
| Point 13 (LeanKit, `Pending:`) | present on g4 (not in scope of g5-g7 but seen) | `Still pending: the LeanKit board https://planview.leankit.com/board/2537253766 feeds Primacy.` | Unchanged | None |
| Point 14 (Niemeyer sentence in draft pending, 10-29 description, roadmap items, cut-off) | present | g6, g7 | All four parts present; the HTML's single link (the draft) is on g6 and g7 | None |
| Links g5-g7 | present | g5 `sources`: L_REPOS, L_FROM_J, L_SRCMAP; g6: L_DRAFT, L_SLACK_PM, L_ADR21; g7: L_DRAFT | Every link a point uses is in that slide's `sources` (L_SLACK_PM on g6 point 1, L_ADR21 in the term and `sources`) | None |

Nothing from the 14 source points is missing. (g1-g4 were not re-read line by line this round, only as far as round 2 findings; the check_part.py run covers them mechanically.)

## Check 3: words a new hire would have to look up (g5-g7)

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| "Decision", "applies_to, predicate, effect" | explained / listed | g6 terms | Decision defined; applies_to, predicate, effect listed as "Not stated in the sources" (they sit inside the policy definition, which is itself unexplained jargon) | Non-blocking, accepted |
| "end to end" in the g6 plain line | not explained there | `pushing for something end to end that can clear a path for others` | The quote above has "(UI to API to backend)" | Non-blocking (N4) |
| "Business Rule Engine", "Workflow Rule Engine", "roadmap" (g7) | listed as "Not stated" but defined in the draft | B2 | | Blocking (B2) |
| "dovetail" (g5) | same | see Check 1 | | Non-blocking |
| Basic tool words (Slack, ps-p0, back end...) | "Not stated in the sources" | terms lists | Honest | None |

## Check 4: slide shape (g5-g7)

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Titles | pass | `Which code folders does Squire watch for KITT?` / `What do Squire's notes record as the description of KITT's work?` / `What roadmap items do Squire's notes list for KITT?` | Questions | None |
| Opening lines | pass | each ends `(summary)`, 1-2 sentences | g6 and g7 name the missing link as "Not stated"; g7's is wrong (B1) | B1 |
| 3+ points | pass | g5 3, g6 3, g7 3 | | None |
| Links in `sources` | pass | see Check 2 | | None |

## Check 5: check_part.py

Last line (run this turn, `python3 .../deck-v2/parts/check_part.py g | tail -1`): `SUMMARY section g: 7 slides, 89 trace rows, 0 problems`

## What I tried to break

- Opened the glossary draft's term table and searched it for every term on g5-g7 (policy, Decision, Fact Store, roadmap, BRE, WRE, Dovetail, PVDS, Write Back, Platform Foundations). Found the definitions that make three "Not stated" lines false or partly false (B1, B2, g5 dovetail). Found none for "Write Back".
- Looked for "pending", "sign-off", "Approved" in the draft itself: only line 177 matches and it is about the spreadsheet check. The slide keeps the research notes' wording, so I list it as a non-blocking source gap, not a slide error.
- Compared kitt-repos.json with the HTML list: the Runtime label differs.
- Checked each quote's speaker and date against 2-slack.md, source-map and 1-squire-gaps.md: Niemeyer 2026-10-30, Baumgardner DM 2026-10-27: both right.
- Searched all sections/*.md for the g7 link claim between the roadmap's "Facts Mutation Store" and the Fact Store: 5-docs.md line 58 says only "appears to be its newer name ⁱⁿᶠ"; the draft line 140 says it plainly. The sources differ in strength, so B1's fix quotes both.
- Counted: 3 g5 points, 3 g6, 3 g7; the HTML's `(text not quoted in the research)` and `cut-off` hedges are both on the slides.

Verdict: FAIL (2 blocking: B1, B2). Counts: round 2 items 11 (8 fixed, 2 partly, 1 not changed and accepted); findings now 2 blocking, 7 non-blocking.

Not done: a line-by-line re-read of g1-g4 sentences (round 3 was scoped to g5-g7; only check_part.py and the round 2 results cover them); the Squire repo files beyond the ones listed above (the 1-squire-gaps.md middle section was grepped, not read in full); an open of the ADR-0021 Confluence page itself (no access; 5-docs.md and the draft line 177 "seen only as search text" are the limit); the PVDS definition at draft row 91 is out of g5-g7 scope but contradicts g2's `("UX mocks, custom components, PVDS", "Not stated in the sources")`: someone should check g2.
