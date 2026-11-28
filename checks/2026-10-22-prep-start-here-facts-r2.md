# Start Here fact audit, round 2 (06a2, Haiku 5.5, adversarial)

Scope: site/index.html (round 2), site/references.html, site/assets/refs-data.js. Every footnote [1]-[22] and every Words entry, plus un-footnoted factual sentences. Sources opened in this run: Squire team-kitt.md, 2030-policy-engine-pm.md, 2030-policy-engine-arch.md, meetings.md, channel-docs-A.jsonl, confluence/INDEX.md and 8657993850.md, 8773369857.md, 8823668737.md; data/transcripts/2026-10-22-pi-weekly-demo.json and 2026-10-21-weekly-pm-kitt-dev-team.json; data/facts.json, facts-a.json, facts-g.json; the drafts brief. Line numbers are as read in this run.

TL;DR: Round 2 fixed most round-1 items, but 1 sentence is WRONG (meeting time in the kicker), 2 Words entries are WRONG in part (Unit of Work, PI), 1 citation is WRONG in order (Slack vs meeting), 1 added word is WRONG ("reportedly"), and 7 claims are OVERSTATED. Nothing here has been fixed yet; fixes are proposed only.

## Verdict table, footnoted claims

| # | Page sentence (index.html) | Source checked | Verdict | Verbatim excerpt (source) | Fix |
|---|---|---|---|---|---|
| [1] | TL;DR 1, script, Q1: "still in development" | demo JSON L0018 (00:04:16) | SUPPORTED | "it's a work in progress. So it's still in development." | None. |
| [1] | TL;DR 1, script, Q1: "one predefined rule, results and versions" | [1] quotes L0018 only, which says nothing about one rule, results or versions. L0020 says the rule; L0035 results; L0036 versions | OVERSTATED (citation) | L0020: "we are predefining the policy called outcome alignment"; L0035: "these are the results."; L0036: "One policy can have a different version." | Keep [1] for "still in development". Cite L0020 (ref 8) for "one predefined rule". Add refs for L0035 and L0036 for "results" and "versions". |
| [1] | "this morning's PI Weekly Demo" | meetings.md: demo set for 10:00 ET; no source says the time it was held | UNCHECKABLE (un-footnoted time) | none | Footnote the 10:00 ET schedule, or say "today's". |
| [2] | TL;DR 2, script, Q2: "a team is coming over to take it" (Elijah, Oct 21) | team-kitt.md L69 (09:07 ET) | SUPPORTED (paraphrase, Elijah's own words) | "A team is coming over to take the Unit of Work" | None. |
| [3] | TL;DR 2, Q2: Josh "We lost UoW responsibility." | team-kitt.md L89 (10:51 ET) | SUPPORTED, but the period inside the quote cuts the sentence short | "We lost UoW responsibility, so we need to invent some new stuff to care about" | Write "We lost UoW responsibility…" so the cut is marked. |
| [2] | script: "With the Unit of Work reportedly moving to another team" | team-kitt.md L69, L75, L89 | WRONG (added word) | L69: "A team is coming over to take the Unit of Work" | "reportedly" is not in any source. Both lines are first-hand statements by team members. Delete "reportedly", or write: "Elijah wrote that a team is coming over to take the Unit of Work." |
| [4][5] | TL;DR 2 and Q2: "Sources conflict on what KITT owns in the Fact Store" | team-kitt.md L76 (09:38 ET) and L91 (10:54 ET) | OVERSTATED (framing) | L76: "we'll build this new fact store"; L91: "if we lose FS and Policy responsibility we can go back to doing something that adds value." | Eric states a plan. Darren states a conditional worry. Neither says who owns the Fact Store now. Use: "Eric wrote 'we'll build this new fact store' (09:38). Darren wrote, conditionally, 'if we lose FS and Policy responsibility…' (10:54). Neither says who owns the Fact Store now. Unresolved." |
| [4][5] | Q2 quotes (Eric and Darren) | L76, L91 | SUPPORTED (exact substrings) | as above | None beyond the framing fix. |
| [3] | script: "I'm not clear what KITT still owns in the Fact Store" | cited to [3], which is Josh's Unit of Work line | WRONG (mis-cited) | [3] is L89, not Fact Store | Cite [4][5] for the Fact Store point. |
| [6] | TL;DR 3, Q3, Q05: "two hard-coded policies" in Slack | 2030-policy-engine-pm.md L38 (12:56 ET) | SUPPORTED | "2 Hardcoded policies for the slice 1. POL1 - Initiative with no outcome. POL2 - Outcome with no initiatives" | None. |
| [7] | Q3, Q05: "said in the meeting to consider one" | weekly JSON L0015 (00:03:32) | SUPPORTED, hedge dropped in quote | "at this point, just consider there is only one policy." | Quote the full sentence, keeping "at this point,". The ref 7 quote drops it. |
| [6][7] | Q3 answer: "Bhavin wrote two hard-coded policies in Slack, then said in the meeting to consider one" | Oct 21 weekly meeting 11:30 ET (FA-094, meetings.md); Slack post 12:56 ET (pm.md L38) | WRONG (order) | the meeting came first; the Slack post came after it | "Oct 21: in the 11:30 weekly, Bhavin said 'at this point, just consider there is only one policy' (00:03:32). At 12:56 he posted 'two Hardcoded policies' in Slack." |
| [9][10] | script: Elijah "could start making changes" from "the stuff that Wendy had done"; "there's still some questions" | weekly JSON L0223, L0225 | SUPPORTED | "going forward, we could start making changes." / "there's still some questions" | Optional: keep "Not by tomorrow" (L0223), a hedge the page drops. |
| [9] | script: "No owner was named in that discussion" | weekly JSON L0223-L0236 | OVERSTATED | L0236 (Bhavin): "I will connect with Kathleen and Wendy, maybe once they finish with other team" | Bhavin named himself to connect with Kathleen and Wendy for a second, more detailed UI round (L0236). Nobody said who will make the changes (L0223-L0225). The ref 9 label "(no owner named through L0236)" is wrong and must change. A whole-transcript scan for owner words found no other candidate. |
| [11] | Q02: Elijah asked "if another team does unit of work does that block us?" (Oct 21) | team-kitt.md L75 (09:37 ET) | SUPPORTED | "if another team does unit of work does that block us?" | None. |
| [4] | Q02: Eric replied "i dont think so (blocking)." | team-kitt.md L76 | SUPPORTED, with a changed ending | "i dont think so (blocking)... that team will modernize [sync]" | Write "i dont think so (blocking)…" so the cut is marked. Eric's "probably worth asking upwards" is dropped; acceptable. |
| [12] | Q04: Elijah "this PR [LeanKit card 2525750680] (defining our team)" (Oct 20) | team-kitt.md L44 (11:57 ET, Oct 20) | SUPPORTED | "in prep for it I created this PR [LeanKit card 2525750680] (defining our team)" | None. |
| [13] | Q04: "The index calls it an AgilePlace card; the sources conflict on the name." | ~/squire/research/channel-docs-A.jsonl L11 (not the week folder; the ref link path is correct) | SUPPORTED | "title":"AgilePlace card 2525750680" with url https://planview.leankit.com/card/2525750680 | None. |
| [14] | Q04: "Squire couldn't open the card." | 2030-policy-engine-pm.md L50 | OVERSTATED | "NOT READ" ... "LeanKit card" | "couldn't" implies a failed attempt. Source says it was not read. Use: "Squire did not read the card." |
| [15] | Before you read: "Pages are copies fetched 2026-10-22." | confluence/INDEX.md L1 | SUPPORTED (title line only) | "Confluence fetch index (2026-10-22)" | None. |
| [16] | Before you read: "Oct 20 and Oct 21 Fact Store meetings. Not on your calendar or Teams chats…" | meetings.md L21 covers Oct 21 only. The Oct 20 half is at meetings.md L22 | SUPPORTED for Oct 21; OVERSTATED (citation) for Oct 20 | L21: "NOT on Andre's calendar"; L21: "Andre is evidently not a member/attendee"; L22: "not on calendar/chats. NOT retrieved." | Add L22 to ref 16, or cite it separately. |
| [17] | Before you read: "the Fact Store Confluence page Eric shared (error 404, page not found)" | confluence/INDEX.md L5 | SUPPORTED | "FAILED: 404 NOT_FOUND on page+comments (2 attempts)"; author column "Eric Totte (sharer)" | None. |
| [18] | Words, Slice 1: "So that's a slice one. That's the first step." | demo JSON L0020 | SUPPORTED | "So that's a slice one. That's the first step." | Optional: a sourced definition exists (facts-a.json FA-236, collector note from channel-docs-A.jsonl L33: "Slice 1 = first build increment of Portfolio Intelligence (quoted from a spec)"). Label it as a collector note. |
| [19] | Words, Policy: Erik Peterson's page, "Policy is the rulebook…" | confluence/8773369857.md L28 (INDEX: Erik Peterson, last modified 2026-08-20) | SUPPORTED | "Policy is the rulebook: what it applies to, the condition, and the effect." | None. |
| [20] | Words, Outcome Alignment policy: "every initiative you have the linked outcome." | demo JSON L0021 (L0020 says "which checks that") | SUPPORTED | "every initiative you have the linked outcome." | None. |
| [21] | Words, Fact Store / Mutation Store: "aluther calls them the same thing" | 2030-policy-engine-arch.md L26 (2026-10-08 00:52) | SUPPORTED | "FACT STORE (aka mutation store) order of operations, 11 steps (below)" | None. |
| [22] | Words, Mutation Store: "the Mutation Store decision record says:" | confluence/8657993850.md L2 and status lines: Status PROPOSED, Date 2026-07-09 | OVERSTATED | "Establish the Mutation Store as Project 2030's authoritative fact system of record and single write substrate" (status: PROPOSED) | This is a proposal, not a decision. INDEX: "Under discussion - confidence poll open". Use: "the Mutation Store proposal (ADR-0021, status PROPOSED) says:". Quote is exact. |

## Verdict table, Words entries ("Not in our docs" terms)

| Term | Verdict | Evidence | Fix |
|---|---|---|---|
| KITT | OVERSTATED | No definition found. Hedged descriptions exist: pm.md L17 (Eric, 10:25): "perhaps thats more platform enablement vs. capability teams" (replies to Bhavin's "no KITT here ???", so the referent is inferred, [NV]); FA-040 (pm.md L18): "as far as i know, our work will migrate to Planview.Capabilities repo" | Say: "No definition in our docs. Hints only, hedged: Eric's 'more platform enablement vs. capability teams' (pm.md L17); his work moving to Planview.Capabilities (pm.md L18)." Q10 stays. |
| PI / Portfolio Intelligence | WRONG (partial) | The acronym is expanded in confluence/8823668737.md L873: "Build **one** simple Portfolio Intelligence (PI) page or panel". FF-146 (facts-f.json): "This document defines the governance model and Policy Engine capability for Portfolio Intelligence." No fact id for the expansion. | Split: "PI = Portfolio Intelligence (Governance in PI doc, L873). Governance model and Policy Engine for it: FF-146." Keep "PI Weekly Demo" as not defined. |
| PI Weekly Demo | SUPPORTED | No definition. FA-095 and FA-097 use "Portfolio Intelligence (2030) Weekly Demo" as a meeting name only. | None. Q11 stands. |
| Unit of Work | WRONG (partial) | FA-021 (2030-policy-engine-arch.md L27): "Fact Writer registers unit of work in cache -> Mutator Orleans grain" and FA-022: "snapshot_id assigned in the unit-of-work registry". The term is defined as a runtime concept in the engine, not the team workstream. | Split the entry: "Engine sense: FA-021, FA-022 (a unit of work is registered in cache; snapshot_id is assigned in its registry). Team sense: not in our docs (Q12)." The current bare "Not in our docs" is wrong for the term name. |
| Fact Store / Mutation Store | OVERSTATED (see [22]) | "aka" link is supported by [21]. "decision record" is wrong. | See [22]. |
| LeanKit | SUPPORTED | No definition. FA-042 and FA-138 use it as a card reference only. | None. |
| Squire | SUPPORTED | No definition found. | None. |
| Confluence | SUPPORTED | No definition found. | None. |
| Glean | SUPPORTED | No definition found. confluence/8773369857.md L12 ("Updated by Glean on August 13, 2026") is usage, not a definition. | None. |
| Elijah, Josh, Eric, Bhavin, Wendy | SUPPORTED | Searched facts-a, facts-e, facts-f, facts.json for job-title words near each name. No role stated. Not exhaustive. | None. Q14 stands. |

## Un-footnoted factual sentences

| Sentence | Where | Verdict | Fix |
|---|---|---|---|
| "Start here · Thu Oct 22, 4:00 meeting" | kicker | WRONG | The brief (drafts/2026-10-22-elijah-1on1-prep.md, line 1) says "Thu 2026-10-22, 3:00–3:25pm ET". meetings.md L14 / facts.json FA-096 say "set for Oct 22 at 15:00". Change to "3:00 meeting" and footnote FA-096. |
| "Brief: drafts/2026-10-22-elijah-1on1-prep.md" | footer | SUPPORTED (file exists) | The brief's 3:00 time conflicts with the kicker. Fix the kicker (above). |
| "It sees: … plus today's PI Weekly Demo." | Before you read | SUPPORTED, not footnoted | data/transcripts/2026-10-22-pi-weekly-demo.json exists. Footnote it. |
| "Policy was demoed this morning" | script | UNCHECKABLE | Scheduled 10:00 ET (meetings.md; FA-095). No source gives the held time. Footnote FA-095, or say "today". |
| "Only source-backed meanings are shown." | Words intro | Not checked as a verdict | Note: the UoW and PI entries show no meaning at all, so this line is true only if those entries are fixed as above. |
| "Not settled." / "Unresolved." | Q3, Q2 | Judgment | Fine as judgment, since the cited sources conflict. |

## Other checks

- refs-data.js vs references.html: quotes and labels match for refs 1-22. Ref 9 label is wrong (see the table). Ref 13 path is correct.
- Transcript links: site/transcripts/2026-10-22-pi-weekly-demo.html exists and contains id L0018. Not checked: other anchors.
- questions.html anchors q01, q02, q04, q05, q10-q14 all exist.
- Round-1 items: "reportedly" added (new, WRONG); "Eric/Darren conflict" reframed (OVERSTATED); "no owner named" still OVERSTATED; "only Eric answered" dropped (OK); "built-in" changed to "predefined" (OK); "Glean" moved out of scope note (OK).

## Totals

- Footnote cites checked: 22 refs (40 index cites).
- SUPPORTED: refs 1 (main quote), 2, 3, 4, 5, 6, 7 (quote), 8, 9, 10, 11, 12, 13, 15, 17, 18, 19, 20, 21.
- OVERSTATED: refs 1 (citation), 4/5 (framing), 9 (owner claim), 14, 16 (Oct 20 citation), 22 (decision), plus Words KITT.
- WRONG: "reportedly" (added word); Q3 Slack/meeting order; script's [3] citation for the Fact Store; kicker "4:00" time; Words PI (partial); Words Unit of Work (partial).
- UNCHECKABLE: "this morning" demo time (un-footnoted).
- Not checked: questions.html prose (only anchors checked); the other 8 transcript pages.

## What I tried to break

- Compared each quote as an exact substring of its source line (grep, then JSON cue text). Ellipses marked as joins.
- Checked each line number against the cited line, not a nearby line.
- Checked hedges ("evidently", "at this point", "probably", "could", "Not by tomorrow") against the source text.
- Checked the Eric (L76) vs Darren (L91) lines in full context (team-kitt.md L76, L91).
- Searched the weekly transcript for owner words (own, owner, take, I'll, will take, Wendy, Kathleen, Ryan, Alex). The only candidate was L0236.
- Searched facts.json, facts-a, facts-g, facts-f and the Confluence folder for definitions of KITT, PI, Portfolio Intelligence, Unit of Work, LeanKit, Squire, Confluence, Glean and job titles.
- Checked the kicker time against the brief and FA-096.

## Doubts (each with a fix)

- Doubt: referent of Eric's "perhaps thats more platform enablement vs. capability teams" (pm.md L17) is inferred from the preceding "no KITT here ???". Fix: quote it with its reply context, or label the referent as inferred.
- Doubt: "Unit of Work" engine sense (FA-021/022) may or may not be the same thing as the team's "UoW responsibility". Fix: keep the split in the Words entry, and leave the link to the team sense to Q12.
- Doubt: "No owner was named" relies on the transcript as saved (data/transcripts/2026-10-21-weekly-pm-kitt-dev-team.json, 240 cues). Fix: none needed beyond the L0236 correction; the file is the saved copy.
