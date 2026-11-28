# Check (round 2): KITT deck v2, section g ("7. What Squire was supposed to tell you about KITT"), 2026-11-10

Checker: Sonnet, medium effort. Read-only apart from this receipt. Read in full: parts/CHECKER_BRIEF.md, parts/BRIEF.md, parts/section_g.py (now 7 slides, g1-g7), parts/section_g-trace.md, source section 7 of kitt-catch-up.html (all 14 points), reports/sections/1-squire.md and 1-squire-gaps.md (the gaps file read in the parts that matter: header, the Baumgardner lines; its middle is long and was grepped), the round 1 receipt, and the real files for the g6 words (2026-11-04-glossary-and-scope-draft.md lines 165-177, /Users/andre.richardson/squire/PROMPT.md lines 6-7). Greps across kitt-catch-up.html and sections/*.md for "customer-defined", "write-and-record", "Our team (KITT)", "Baumgardner" and a few term words.

Result: FAIL (1 blocking, 9 non-blocking). Round 1's blocking item is fixed; one new blocking item found (a false "Not stated in the sources" on g6).

## Round 1 items: fixed / partly / not fixed

| # | Round 1 item | Status | Exact quote now on the slide | Why | Remaining fix |
|---|---|---|---|---|---|
| R1-1 | g6 "A draft description": Niemeyer's name on Squire's draft wording (BLOCKING) | FIXED | Point "Ryan Niemeyer's own words": quote "Our team (KITT) is building the fact (mutation) store and policy functionality." by "Ryan Niemeyer, 2026-10-30". Separate point "Squire's draft sentence": by "Squire's 2026-11-04 draft, citing Ryan Niemeyer" | The real Slack words (2-slack.md: `Quote: "Our team (KITT) is building the fact (mutation) store and policy functionality." - 2026-10-30`) are now apart from the longer draft sentence (draft file: `Team KITT is building the fact (mutation) store and policy functionality, pushing for something end to end ...`). Speaker and date kept | None |
| R1-2 | g6 "Approved" (1-squire.md) vs "pending" (draft file) | FIXED | "One research line calls it \"Approved short description\" and also says the draft is pending." | Matches 1-squire.md line 24: `Approved short description: building ...` and `that draft is marked as pending Jackson's final sign-off` | None |
| R1-3 | g1 "The focus is" vs "especially" | FIXED | "One page so you never miss your job. Most of all, what your team (KITT) is doing and planning." | "Most of all" is the same job as "especially" | None |
| R1-4 | g2 plain line "one place that gathers" | FIXED | "In everyday words: you wanted a wiki of everything KITT and Platform Foundations own, the team's code folders (repositories) with what each one is for, and the overall flow of the system's design. (summary)" | "One place" gone; wiki words are a source quote. Small leftover: "system architecture" retold as "system's design" (same meaning, but "design" is not in the source) | Non-blocking: say "system architecture" in the plain line or put it in terms |
| R1-5 | g4 "chat channels" | FIXED | "These points are Squire's sources for KITT: how it confirms the team, its Slack channels and a board." | "Slack channels" is the source's word (`Squire's Slack sources for KITT`) | None |
| R1-6 | g5 DM detail and speaker | FIXED | text "One note says the team is doing little in ps-p0 right now."; by "Ryan Baumgardner, direct message, 2026-10-27, as recorded in Squire's source map" | 1-squire-gaps.md line 41: `the team is "not really doing much in ps-p0 at the moment" (Ryan Baumgardner DM, 2026-10-27)` and `the files do not resolve it`. Both kept | None |
| R1-7 | g6 term "Fact Store": add the Confluence design-note link (ADR-0021) | NOT FIXED | Term now reads: "Renamed from \"mutation store\"; \"the one write-and-record system for platform data\"." | The quote is from 5-docs.md line 57 (`Fact Store: the one write-and-record system for platform data. [ADR-0021]`) but the slide does not say where it comes from and the page is not in `sources`. Same term on g7 | Non-blocking: add "(Confluence design note ADR-0021, Part 2 section 4)" and its link to the term and `sources` (or say "Squire notes and a Confluence design note") |
| R1-8 | g6 term "policy": was "added meaning" | PARTLY | "The Policy Engine \"evaluates information against customer-defined policies\"; what a policy is: not stated in the sources." | The Policy Engine quote is real (5-docs.md line 13). But "what a policy is: not stated in the sources" is false: see N1 | See N1 (blocking) |
| R1-9 | g5 "team-change watch" term had no slide text | PARTLY | Term: "team-change watch", "Squire's watch on changes in KITT's code folders (\"KITT's change watch\"). Not stated in the sources: more than that." | The term is now there, but the words "team-change watch" are not on any g5 sentence (the point says "Five KITT code folders (repositories), supplied by you on 2026-11-04"). A term for a word that is not on the slide | Non-blocking: say "Squire's team-change watch covers five KITT code folders" in the point, or delete the term and the trace row |
| R1-10 | g1 "refresh" had no term | FIXED | g1 terms: `("refresh", "Not stated in the sources")` | Present on g1 and g3 | None |
| R1-11 | g6 "config.local.json", "Policy Engine", "sign-off" had no term | PARTLY | g6 terms: "UI, API, backend, roadmap, config.local.json, the engines, search excerpt" and "policy, Policy Engine" | config.local.json and Policy Engine now have terms. "sign-off" (point text: "pending your final sign-off") still has none | Non-blocking: add ("sign-off", "Not stated in the sources") |
| R1-12 | Basic words (Slack, wiki, GitHub...) all "Not stated" | NOT CHANGED, accepted | e.g. g2 `("wiki", "Not stated in the sources")` | Brief allows "Not stated in the sources"; unchanged | None (non-blocking, as in round 1) |
| R1-13 | Trace file stale rows ("g5/g6" ids, term row with no slide term) | PARTLY | Trace row: "g6: Not stated in the sources: how the two connect." and "g5 Five code folders: The team-change watch covers five KITT code folders (repositories)..." | Rows 54-61 and 72 still describe older slide wording ("the two connect" where the slide now says "the three"; "The team-change watch covers..." no longer on the slide). Newer "(check fix)" rows are correct. check_part.py does not catch this | Non-blocking: delete or update the stale rows |

## New findings in round 2

### Check 1: sentences (only rows that are not "same meaning")

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| N1 g6 term "policy, Policy Engine" | FALSE "Not stated" (added error) | Slide: "what a policy is: not stated in the sources." Source: glossary draft (a file g6 itself links as L_DRAFT) table row 41: "Policy \| The rulebook a Decision is checked against: applies_to, predicate, effect (warn, block, escalate)." Also 1-squire.md line 62: `Policy ("applies_to, predicate, effect (warn, block, escalate)") (draft:70)` | The sources do say what a policy is. The slide tells the new hire they do not. (My round 1 fix proposed this exact wording; I had not opened the glossary draft's term table. Corrected here.) | Replace with the draft's words: `("policy", "\"The rulebook a Decision is checked against: applies_to, predicate, effect (warn, block, escalate).\" (glossary draft)")` and add terms for "Decision" and "applies_to, predicate, effect" as "Not stated in the sources" if they are not defined there. BLOCKING |
| N2 g6 context | added meaning | "Squire's notes record descriptions of KITT's work, each with a limit the notes state." | Point 1 (Niemeyer's own words) has no stated limit. Only the draft (pending) and the 10-29 description (text not quoted) have | Say "two of them with a limit the notes state" or "with the limits the notes state, where there are any". Non-blocking |
| N3 g6 "Squire's draft sentence" text | slight added meaning | "Squire's draft builds a longer sentence from that message" | Source says the draft's sentence cites that message (`Source cited: Ryan Niemeyer ...`). "Builds from" is a retelling of that | Say "Squire's draft has a longer sentence that cites that message". Non-blocking |
| N4 g6 plain line for the draft | drops words | "In everyday words: building the Fact Store and policy features, aiming to clear a path for others. (summary)" | Leaves out "end to end (UI to API to backend)" and the switch from "fact (mutation) store" to "Fact Store" rests on the term (1-squire.md line 62), not on this sentence | Add "from the screen to the back end" or keep "end to end"; non-blocking |
| N5 g7 term "Fact Store" | link not stated | g7 point: "Facts Mutation Store, Workflow Rule Engine, ..." vs term "Renamed from \"mutation store\"" | The slide's word is "Facts Mutation Store". Sources say "mutation store" was renamed "Fact Store" (1-squire.md line 62) but do not say "Facts Mutation Store" is the same item | Drop the g7 term or write "Not stated in the sources: whether 'Facts Mutation Store' is the Fact Store". Non-blocking |
| N6 g7 points | padding | "The items" / "Where they were read" / "What may be missing" | One source sentence is split in three points to reach 3+. Meaning kept, hedge ("may be more") kept | Accept, or merge the last two into one note and keep 3 points another way. Non-blocking |
| Everything else on g1-g7 (goal, M01, M06.3 quotes, meetings, wiki/GitHub/architecture quotes, Questions you could ask, page order, six widgets, KITT widget quote and "Open", 7 lanes counts, channel list, LeanKit URL, five repos and labels, roadmap items, "cut-off ... there may be more", "text not quoted in the research") | same meaning | Word-for-word matches to kitt-catch-up.html section 7 and 1-squire.md / 1-squire-gaps.md | Hedges and dates kept: "(summary)", "draft", "pending", "guesses", "Pending" (LeanKit), "Open", "no quote" for the lanes, "cut-off". Speakers kept | None |

### Check 2: nothing dropped (14 source points)

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| Points 1-3 (goal, M01, M06.3) | present | g1 | links PROMPT.md, REQUIREMENTS.md, ASKS-VERBATIM.md | None |
| Points 4-6 (meetings, also wanted, questions) | present | g2 | all eight "also wanted" items present; both links present | None |
| Points 7-9 (page order, six widgets and KITT widget, 7 lanes) | present | g3 | SPEC.md and widget-expectations.md linked | None |
| Points 10-13 (confirm team, Slack sources, five repos, LeanKit) | present | g4, g5 | LeanKit URL on g4; repos on g5 | None |
| Point 14 (KITT facts: Niemeyer sentence, 10-29 description, roadmap, cut-off) | present, split over g6 and g7 | g6, g7 | The 10-29 config.local.json description is on g6; roadmap items and cut-off on g7. "Team-change watch" label of point 13 is only in a g5 term (R1-9) | Non-blocking: see R1-9 |
| Links | present | all 12 `L_` links | Every point's link is in its slide's `sources` (g1 L_REQ/L_PROMPT/L_ASKS; g2 L_PROMPT/L_ADR26/L_ASKS/L_REQ; g3 L_REQ/L_WIDGET/L_SPEC; g4 L_PROMPT/L_REQ/L_LEANKIT; g5 L_REPOS/L_FROM_J/L_SRCMAP; g6 L_DRAFT/L_SLACK_PM; g7 L_DRAFT) | None |

Nothing from the 14 source points is missing.

### Check 3: words a new hire would have to look up

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| "Decision", "applies_to, predicate, effect" (if N1 is fixed with the draft's definition) | will need terms | n/a | They come in with the fix | Add as "Not stated in the sources" if undefined. Non-blocking |
| "sign-off" (g6) | no term | "pending your final sign-off" | A new hire may not know it | Add term. Non-blocking (R1-11) |
| Basic tool words (Slack, wiki, GitHub, board, LeanKit) | "Not stated in the sources" | terms lists | Honest, per the brief | None |

### Check 4: slide shape

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| Titles g1-g7 | pass | e.g. "What roadmap items do Squire's notes list for KITT?" | All are questions | None |
| Opening lines | pass | all end "(summary)", 1-2 sentences | "Not stated in the sources" used for links between points | N2 above for g6 |
| 3+ points | pass | g1 3, g2 3, g3 4, g4 3, g5 3, g6 3, g7 3 | | None |
| Links in `sources` | pass | see Check 2 | | None |

### Check 5: check_part.py

Last line (run this turn): `SUMMARY section g: 7 slides, 91 trace rows, 0 problems`

## What I tried to break

- Looked up each round 1 item by its new text on the slide, not by the trace's claim.
- Opened the glossary draft and 1-squire.md for the word "policy": found the definition that makes the new "not stated in the sources" false (N1).
- Searched "customer-defined", "write-and-record", "Our team (KITT)" across all sources: confirmed they exist in 5-docs.md, kitt-catch-up.html section 4 and 2-slack.md. The Niemeyer quote is not in section 7 of the HTML itself, but is in 2-slack.md line 36 and the trace names it correctly as a source of the HTML page (section 4 of the HTML).
- Looked for dropped hedges, changed speakers, changed dates: none beyond the findings above (Niemeyer vs Squire's wording is now split correctly).
- Checked g7 for an invented link between the previous slide and the roadmap: slide says "Not stated in the sources", which matches the HTML's "Separately".
- Quick greps for definitions of PVDS, Primacy, Dovetail, Platform Foundations, UX mock in all sources: found none, so "Not stated" holds for these as far as the search reached (a search of sections/*.md and the HTML only, not the Squire repos).
- Did not re-open every real Squire file; the paths were verified in round 1.

Verdict: FAIL (1 blocking: N1, false "Not stated in the sources" for what a policy is).

Not done: a full re-read of every real Squire file the points link to (only the glossary draft and PROMPT.md were reopened this round); a search of the Squire repos (not only the 11 section files and the HTML) for definitions of PVDS, Primacy, Dovetail, Platform Foundations; line-by-line check of every trace row (only g5, g6, g7 rows were compared with the slides).
