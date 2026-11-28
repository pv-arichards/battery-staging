# Check: KITT deck v2, section g ("7. What Squire was supposed to tell you about KITT"), 2026-11-10

Checker: fresh Sonnet checker. Read-only apart from this receipt. Files read in full: parts/BRIEF.md, section_g.py, section_g-trace.md, source section 7 of kitt-catch-up.html, sections/1-squire.md, sections/1-squire-gaps.md (plus greps across all 11 files in reports/sections/ for each claim). I also opened the real Squire files the points link to (PROMPT.md line 7, 2026-11-04-glossary-and-scope-draft.md lines 170-177) and confirmed every linked file path exists.

Result: FAIL (1 blocking, 9 non-blocking).

## Check 1: sentence-by-sentence (only rows that are not plain "same meaning" are listed in full; all other sentences were checked and are same meaning)

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| g6 point "A draft description": quote and `by: Ryan Niemeyer, 2026-10-30` | CHANGED SPEAKER (added meaning) | Slide: "the fact (mutation) store and policy functionality, pushing for something end to end (UI to API to backend) that can unblock a path for others." Source (2-slack-gaps.md): "real text 'Our team (KITT) is building the fact (mutation) store and policy functionality.'" Source (the draft file, line 172): "Team KITT is building the fact (mutation) store and policy functionality, pushing for something end to end ... Source: Slack message by Ryan Niemeyer" | The long sentence is Squire's own draft wording. Niemeyer's real Slack message stops after "policy functionality." The slide puts the "pushing for something end to end..." words in his mouth. | Set `by` to "Squire's draft sentence, built from Ryan Niemeyer's 2026-10-30 Slack message" and add Niemeyer's real words ("Our team (KITT) is building the fact (mutation) store and policy functionality.") as the quote, or mark the longer text as Squire's draft. BLOCKING |
| g6 point text vs 1-squire.md | Source files disagree, slide silent | 1-squire.md line 24: "Approved short description: building ..." vs the same line "that draft is marked as pending Jackson's final sign-off" and HTML: "a draft that is pending your sign-off" | The slide follows the HTML ("draft ... waiting for your sign-off"), which matches the draft file. The word "Approved" in 1-squire.md is not shown. No wrong claim, but the point is unclear to a reader who sees the other file. | Optional: add "(the research notes also call it 'approved short description'; the draft file marks it pending)". Non-blocking |
| g1 point "The goal" text | Slight added meaning | "especially what his team (KITT ...) is doing and planning" | "The focus is" retells "especially"; close but not the same word. | Use "Most of all, what your team (KITT) is doing and planning." Non-blocking |
| g2 plain line ("you wanted one place that gathers ...") | Added meaning (weak) | Only trace: file name `0026-he-wants-one-place-to-see-the.md`; 1-squire.md line 12: "Wants "who is who" and a glossary, "a wiki of everything team KITT and Platform Foundations own"..." | "One place" rests on the file name only; no sentence in the research files says it. | Drop "one place that gathers" or write "you wanted a wiki of everything KITT and Platform Foundations own, the team's code folders ... and the overall flow of the system's design". Non-blocking |
| g4 context "its chat channels" | Added meaning | Source: "Slack sources for KITT: #team-kitt ..." and "via the context discussed in the channels" | "chat" is not in the source, and the slide's own term says Slack/channel are "Not stated in the sources". | Say "its Slack channels". Non-blocking |
| g5 point "A conflicting message" | Dropped detail | Source (1-squire-gaps.md line 41): "the team is "not really doing much in ps-p0 at the moment" (Ryan Baumgardner DM, 2026-10-27)" | Slide drops "DM" and "the team is", and does not say the line comes from Squire's summary file (source-map), not a direct message text. | Set `by` to "Ryan Baumgardner direct message, 2026-10-27, as recorded in Squire's source map" and text to "One note says the team is doing little in ps-p0 right now". Non-blocking |
| g6 term "Fact Store" | Source not on slide | 5-docs.md line 57: "Fact Store: the one write-and-record system for platform data. [ADR-0021]" | Meaning is sourced, but the Confluence link is not in this slide's `sources`; combined with "renamed from mutation store" (1-squire.md line 62). | Add "(Confluence design note ADR-0021, in Part 2 section 4)" to the term. Non-blocking |
| g6 term "policy" | Added meaning | "evaluates information against customer-defined policies" | The source says what the Policy Engine does, not what a policy is. "Policy Engine" itself is not explained. | Reword the term: "Not stated in the sources what a policy is; the Policy Engine 'evaluates information against customer-defined policies'", and add "Policy Engine" to the term. Non-blocking |
| All other sentences (g1 goal quote, first-message quote, M06.3 quote, g2 meetings, wiki/GitHub/architecture quotes, Questions you could ask, g3 page order, six widgets, "Team lanes -> KITT", widget quote, 7 lanes, g4 channel list, hub, LeanKit URL, g5 five repos and labels, g6 roadmap items, cut-off) | same meaning | Each matches the HTML section 7 or 1-squire.md / 1-squire-gaps.md word for word (quotes verified by grep) | Hedges kept: "(summary)", "draft", "pending", "marked guesses", "text not quoted", "cut-off ... may be more", "Pending", "Open". Dates and speakers kept except the g6 row above. | None |

## Check 2: nothing dropped (14 source points)

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| Points 1-3 (goal, first message, M06.3) | present | g1 | Links PROMPT.md, REQUIREMENTS.md, ASKS-VERBATIM.md present | None |
| Points 4-6 (meetings, also wanted, questions) | present | g2 | All eight "also wanted" items and both links present | None |
| Points 7-9 (page order, naming, widget, 7 lanes) | present | g3 | SPEC.md and widget-expectations.md linked | None |
| Points 10-12 (confirm team, Slack, five repos) | present | g4, g5 | "Team-change watch" label is dropped (the slide just says "Five KITT code folders"). The trace still lists a term "team-change watch" that is not on the slide. | Add "KITT's change watch" term or fix trace row. Non-blocking |
| Points 13-14 (LeanKit, KITT facts) | present | g4, g6 | config.local.json is named but not linked (the HTML cites only the draft file, so same as source) | None |
| Gaps-file items (Baumgardner line, "a guess") | present | g5 | Correct use of gap correction | None |

No source point or link is missing.

## Check 3: words a new hire would have to look up

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| Slack, channel, hub, LeanKit, board, Primacy, widget, PVDS, glossary, wiki, GitHub, repository back end/front end, roadmap | explained as "Not stated in the sources" | terms lists | Honest per the brief, but the reader gets no meaning for the most basic words (Slack, wiki, GitHub). | Where the catch-up page gives a "wording mine" gloss (repo = shared code folder), keep it; for the rest accept the "Not stated" label. Non-blocking |
| "refresh" (g1 text) | no term on g1 | "constantly able to refresh and get update[d] information" | Defined only on g3. | Add to g1 terms. Non-blocking |
| "config.local.json", "Policy Engine", "sign-off" (g6) | no term | g6 text | File and product names are not explained. | Add terms ("Not stated in the sources" is fine). Non-blocking |

## Check 4: slide shape

| Item | Verdict | Exact quote | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| Titles g1-g6 | pass | e.g. "Which code folders does Squire watch for KITT?" | All are questions a new member would ask | None |
| Opening lines | pass | all end "(summary)", 1-3 sentences | Links stated only where the source states them; "Not stated in the sources" used for the rest | None |
| 3+ points | pass | g1 3, g2 3, g3 4, g4 3, g5 3, g6 3 | | None |
| Every used link in `sources` | pass | g1-g6 | Checked each point's link(s) against the slide `sources` list | None |
| File paths | pass | `file:../../../../../squire/` and `file:../../../pv-arichards/...` | Resolve from S to /Users/andre.richardson/squire and the squire-dashboard folder; all 11 linked files exist | None |

## Check 5: check_part.py

Last line: `SUMMARY section g: 6 slides, 80 trace rows, 0 problems`

## What I tried to break

- Grepped all 11 section files and the HTML for every quote on the slides (found the g6 mismatch this way, via 2-slack-gaps.md line 33 versus 1-squire.md line 24).
- Opened the real PROMPT.md and the glossary draft to confirm "Confirm this via the context discussed in the channels" and the draft-sentence wording.
- Looked for dropped hedges (draft, pending, guess, cut-off, text not quoted): all kept.
- Looked for changed dates and speakers: only g6 (above) and the g5 DM detail.
- Looked for invented links between facts: none found; each "Not stated" claim is true of the sources.
- Checked every linked file exists on disk.
- Trace file: found stale row ids ("g5/g6") and a term row with no slide term, non-blocking.

Verdict: FAIL (1 blocking: g6 attribution).
