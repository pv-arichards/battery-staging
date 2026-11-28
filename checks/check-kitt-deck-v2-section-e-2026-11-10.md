# Check: KITT deck v2, section e ("5. Progress so far (dated)", 16 points)

Checker: fresh Sonnet checker, 2026-11-10. Files read: BRIEF.md, section_e.py, section_e-trace.md (cut to source column), kitt-catch-up.html section 5, and 1-squire, 2-slack, 2-slack-gaps, 3-teams, 4-github, 5-docs (+gaps) by search/read. Script line: `SUMMARY section e: 5 slides, 76 trace rows, 0 problems`.

## Check 1: sentence-by-sentence (only rows with a finding; every other sentence = same meaning, matched in the trace)

| Item | Verdict | Exact quote | Why | Fix, blocking? |
|---|---|---|---|---|
| e2 point "Fact Reader meeting and first demo": "the first Fact Store demo to another team (Arrow, Enrichment)" | added meaning (source itself flags it unverified) | 2-slack-gaps.md: `The "(Arrow, Enrichment)" detail in 2-slack.md is NOT in this message and has no thread. Unverified; drop it or find its source.` | Slide states the parenthesis as fact. BRIEF says use the gaps correction and say so in the trace; trace row does not mention it. The quote itself is real ("yes, this is the first time we have shown the fact store to any other team"). | Drop "(Arrow, Enrichment)" from the text, or write "a summary names Arrow, Enrichment; the Slack message does not". Blocking |
| e3 point 2021-10-21 plain line: "Elijah Manor said 'there's no way to create a new one'" | no source on this slide's links | 3-teams.md: `Elijah Manor: "Right, because it's hard-coded, there's no way to create a new one."` (2026-10-21 Teams "Policy Mgmt. – UI Walkthrough" transcript) | The quote comes from a Teams transcript that is not in the point's links or the slide `sources` (only two Slack links). Reader cannot find it. | Add the 2026-10-21 transcript link (3-teams.md) to the point and to `sources`, or drop the Elijah clause. Blocking |
| e3 point 10-16: quote "all set with the proposed design for policy management" with empty `by` | speaker missing | 2-slack-gaps.md: `p1792161409966769 (Bhavin 10-16 10:36, "all set with the proposed design for policy management")` | Text says "The design team finished"; reader will think the design team said the quote. Speaker is Bhavin Patel. | Set `by` to "Bhavin Patel, 2026-10-16". Non-blocking |
| e1 label "ADR-0021, the Fact Store design" / title "design pages" | same meaning (small widening) | `ADR-0021 (Fact Store) dated` | "design" comes from the "ADR = a written design decision (wording mine)" gloss; S1 - Policies is not described as a design page. | Title "Which pages were dated...". Non-blocking |
| e4 title/context "What plans did the team write down" / "Three plans" | added meaning | `Bhavin listed four Slice 1 checks; Elijah disputed ...` | The 10-28 row is a dispute over scope, not a plan. | Retitle "What did the team post from 26 October to 3 November?" and "Three rows". Non-blocking |
| e2 term "Nebula, Insight Engine": "a team named on the org page"; term "enrichment team, Arrow": "named on the org page" | no source (wrong page) | 5-docs.md: `Nebula (Insight Engine, Ontology Mapping) depends on KITT ... [Nebula plan]`; `Arrow team (Ingestion, Arrow Flight; Enrichment) ... [Live doc]` | Cited pages are the Nebula plan and the Live doc, not the org page. I could not find either team on the org page in the section files. | Say "a team named on the Nebula plan page" / "named on the Live doc" and add those links. Non-blocking |
| e3 "see Part 3" | unchecked | `Pages disagree on one policy or two; see section 9.` | Source says section 9; the Part number is the deck's mapping, which I did not find in a file I opened. `ⁱⁿᶠ`. | Confirm section 9 is Part 3 in the roadmap, or write "see Gaps and disagreements". Non-blocking |
| e5 term "Squire's settings file (config.local.json)" | added meaning | `SD/config.local.json (no quote in the notes)` | Source never calls it a "settings file". File exists at the path used (verified with ls). | Call it "Squire's config.local.json file". Non-blocking |

All other sentences match their trace rows (dates, statuses, names, hedges "PROPOSED", "summary only", "may not exist yet", "(a guess)", "Not reconciled" kept).

## Check 2: nothing dropped

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| 16 source points (ADR-0021, ADR-0008, S1 Policies, 10-16, 10-21, 10-22, 10-26, 10-27, 10-28, 11-01, 11-03, 11-04, 11-05/06, 11-06, 11-09, 11-10) | all present | n/a | e1: 3, e2: 4, e3: 3, e4: 3, e5: 3 = 16 | None |
| Links: all 22 section links | present in point links and `sources` | n/a | Added S1-C link (from 5-docs, a correction) is extra, allowed. | None |
| Quote "Rejected — 2026-07-20", "NOT STARTED" | present (text) | n/a | | None |

## Check 3: words a new hire would look up

| Item | Verdict | Exact quote | Why | Fix, blocking? |
|---|---|---|---|---|
| KITT (e2 "KITT event contract", e3 "weekly PM & KITT meeting", "KITT devs") | not in `terms` on those slides | n/a | Per-slide terms rule | Add ("KITT", "the team: lead Elijah Manor, PM Bhavin Patel ..." from kitt-catch-up section 4). Non-blocking |
| Fact Store on e1 (label and title) | not in e1 `terms` | n/a | It is in e2/e3 terms only | Add the same term to e1. Non-blocking |
| Squire (e5 "Squire notes", "Squire's repo list") | not explained on e5 | n/a | | Add term with the meaning from kitt-catch-up. Non-blocking |
| Bhavin Patel, Elijah Manor, S1-C, C2 | role not given on slide | n/a | Bhavin is "product manager" only via term "PM" | Add roles from the source (lead / product manager). Non-blocking |
| ADR-0021 vs "Votes For" etc. | listed as "Not stated in the sources" | n/a | Acceptable under the brief | None |

## Check 4: structure

| Item | Verdict | Why |
|---|---|---|
| Question titles | pass (5 of 5) | |
| Opening line 1-3 sentences ending "(summary)" | pass; each uses "Not stated in the sources" for links | |
| 3+ points | pass (3,4,3,3,3) | |
| Every link a point uses is in `sources` | pass; but Elijah quote (e3) needs its Teams link, see check 1 | |

## Check 5: script

`SUMMARY section e: 5 slides, 76 trace rows, 0 problems`

## Judgement: eight quotes with empty "by"

I count 6 empty `by` lines in section_e.py (e2 Nebula, e3 10-16, e3 10-22, e4 10-26, e4 10-28, e4 11-03), not 8; the other two may be in another section. Verdict on these 6:
- Clearly credited: e4 10-26 ("Shawn Lacroix's back-end to-dos"), e4 10-28 ("Bhavin posted four policy checks"), e4 11-03 ("Ryan Niemeyer's notes"), e2 Nebula ("On the Nebula plan page ... It says", page is the speaker). Fix (optional, non-blocking): copy the name and date into `by` so the quote card shows it.
- Weak: e3 10-22. Text says 'settled on the name "fact store" (Josh Bush)'; the quote is Josh Bush's (1-squire.md: `Josh 10-22 "also, we're calling it the fact store"`), but "(Josh Bush)" after "the team settled" can read as the team's decision by Josh. Set `by` to "Josh Bush, 2026-10-22". Non-blocking.
- Wrong: e3 10-16 (see check 1): the quote speaker (Bhavin) is not named anywhere. Set `by`. Non-blocking.

## What I tried to break
- Matched every dated row against the section 5 `<li>` text and the section files by grep (ADR statuses, vote count, dates, branch names, 24 hours, "stretch", PR numbers, merge dates).
- Compared each Slack quote with 2-slack-gaps.md "confirmed" lines: found the Arrow/Enrichment correction not applied.
- Searched 3-teams.md for the Elijah "no way to create" quote: found it is from a different source than the linked ones.
- Checked who said "all set with the proposed design" (Bhavin) and "also, we're calling it the fact store" (Josh Bush).
- Checked term sources (Nebula, Arrow, gateway, storage engine, dovetail, DynamoDB) against 5-docs, 4-github and kitt-catch-up; found the "org page" attribution unsupported.
- Confirmed the local file path in e5 exists (ls).
- Not confirmed: "Part 3" numbering; the e1 S1-C "DONE" conflict was read only through summaries (source is summary-only).

## Result: FAIL

Counts: 2 blocking, 9 non-blocking findings; 16 of 16 points present; script 0 problems.

Not done:
- Did not open the live Confluence/Slack/Teams/GitHub pages (read-only checker, no web); verification is against the section files and kitt-catch-up.html only.
- Did not confirm the "Part 3" numbering in the roadmap.
- Did not find the two other empty-`by` quotes the caller mentioned (I count 6 in section e).
