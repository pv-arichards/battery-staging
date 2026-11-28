# Start Here fact audit (06a, Haiku 5.5, adversarial)

Scope: site/index.html footnotes [1]-[14] plus un-footnoted factual sentences. Sources opened in this run: team-kitt.md, 2030-policy-engine-pm.md, meetings.md, confluence/INDEX.md (Squire); M/weekly and demo JSON (data/transcripts); not yet opened: questions.html, the prep brief (see Not checked).
Status: COMPLETE for index.html footnotes 1-14 and un-footnoted sentences. refs-data.js and references.html are NOT yet fixed; fixes are proposed only.

## Footnote table

| fn | page sentence (index.html) | source (exact location) | verdict | fix |
|---|---|---|---|---|
| 1 | TL;DR 1 + Q1 + script: "KITT's Policy page was shown at the PI Weekly Demo: one built-in rule, results, versions." | demo JSON L0018 00:04:16 ("it's a work in progress"), L0020 00:04:54 ("we are predefining the policy called outcome alignment"), L0035 results, L0036-L0041 versions | SUPPORTED (hedge dropped) | Replace refs-data.js ref 1 quote "[quote pending...]" with L0020 text, status [Sourced], label "Demo 00:04:16-00:12:28 (cue L0018-L0050)". Add "still a work in progress" to TL;DR 1. Say "predefined" not "built-in" to match source. |
| 2 | TL;DR 2: "On Oct 21 KITT lost the Unit of Work to an unnamed team." | team-kitt.md L69 (Elijah 09:07): "A team is coming over to take the Unit of Work" (exact). "lost" is Josh's word, L89 | OVERSTATED | "On Oct 21 Elijah wrote that a team is coming over to take the Unit of Work. Josh wrote, \"We lost UoW responsibility...\"" Keep "unnamed" (no team named in L68-L76, L89). |
| 3 | TL;DR 2 + Q2: "Josh wrote that KITT lost it." | team-kitt.md L89 (Josh 10:51): "We lost UoW responsibility, so we need to invent some new stuff to care about" (exact) | SUPPORTED | None beyond fn2 attribution. |
| 2+3 | Q2: "What KITT still owns in the Fact Store is unclear: no source in this site says." | team-kitt.md L76 (Eric 09:38): "that team will modernize [sync], we'll build this new fact store"; L91 (Darren 10:54): "if we lose FS and Policy responsibility we can go back..." | WRONG (sources do bear on it; they conflict) | "Eric wrote 'we'll build this new fact store' (09:38); Darren wrote 'if we lose FS and Policy responsibility...' (10:54). The sources conflict on what KITT owns in the Fact Store; not settled." |
| 4 | TL;DR 3, Q3, Q05: "Bhavin wrote two hard-coded policies in Slack" | 2030-policy-engine-pm.md L38 (Squire note of Slack 12:56): "2 Hardcoded policies for the slice 1. POL1 - Initiative with no outcome. POL2 - Outcome with no initiatives" (exact) | SUPPORTED | Optional: add "(posted after the 11:30-12:00 meeting)" so the order is visible. Note: the note's "DECISION:" label is Squire's, not in the quote; do not call it a decision on the page. |
| 5 | Q3: "Today's demo showed one." (ref "Demo 00:05:12") | demo JSON L0020 (00:04:54; next cue L0021 starts 00:05:13). 00:05:12 is not a cue start. L0024 (00:06:01): "The response at this point, we have just one." | SUPPORTED (content); ref entry STALE | Replace ref 5 quote "[quote pending]" with L0020 exact text; label "Demo 00:04:54 (cue L0020)"; status [Sourced]. Fix TL;DR 3 to also cite [8]. |
| 6 | Script: "Nobody has been named to own the UI updates for Wendy's new design yet" | M/weekly L0223 (00:25:32, Elijah): "Okay, well, going forward, we could start making changes. Not by tomorrow, but based on the stuff that Wendy had done to what Ryan has." | OVERSTATED | "Wendy's new design" is not in the source (source: "the stuff that Wendy had done"). Rewrite: "Elijah said the team 'could start making changes' based on what Wendy had done, 'not by tomorrow'. No owner was named in the transcript segment L0223-L0236." Attribute to Elijah, not the team. |
| 7 | Script (same clause) | M/weekly L0225 (00:25:44, Elijah): "Sounds like there's some, there's still some questions, but there's enough changes that seem solid that we can update those." | OVERSTATED (dropped hedge) | Quote in full: "there's still some questions, but there's enough changes that seem solid that we can update those." Ref 7 quote field must be the full sentence, not the fragment. |
| 8 | Q3 + Q05: "the same day said in the meeting to consider only one" | M/weekly L0015 (00:03:32, Bhavin): "just consider there is only one policy." (exact) | SUPPORTED | Optional: keep "at this point" from L0015 for the hedge. |
| 9 | Q02: "Elijah asked this on Oct 21 and only Eric answered; he thinks not." | team-kitt.md L75 (Elijah 09:37, exact). Log lists "key replies" only; jbush posted at 09:38 about the storage engine (not an answer). | OVERSTATED ("only Eric answered" not verifiable from a key-replies log) | "Elijah asked this on Oct 21. Eric answered at 09:38 that he does not think so." Drop "only". |
| 10 | Q02: "he thinks not" | team-kitt.md L76 (Eric 09:38): "i dont think so (blocking)... that team will modernize [sync], we'll build this new fact store" (exact) | SUPPORTED | None. Note Eric's first clause "probably worth asking upwards" is omitted; acceptable. |
| 11 | Q04: "Elijah opened a LeanKit card titled \"defining our team\" on Oct 20" | team-kitt.md L44 (Elijah 11:57 Oct 20): "in prep for it I created this PR [LeanKit card 2525750680] (defining our team)" (exact). Index channel-docs-B.jsonl L7 titles it "AgilePlace card defining team"; channel-docs-A.jsonl L11 "AgilePlace card 2525750680" | OVERSTATED (title not confirmed; vendor name conflicts) | "Elijah wrote on Oct 20 that he created 'this PR [LeanKit card 2525750680] (defining our team)'. Sources name it differently (LeanKit in the message, AgilePlace in the index); the exact title is not confirmed." |
| 12 | Q04: "but the card was never read." | 2030-policy-engine-pm.md L50: "NOT READ | ... LeanKit card; Slice 1 doc itself" (this is Squire's read log) | OVERSTATED | "Squire did not open the card." (The note records only what Squire read, not whether anyone read it.) |
| 13 | Before you read: "Not reachable: the Oct 20 and Oct 21 Fact Store meetings. They were not on your calendar, so no transcript was found." | meetings.md L21: "NOT on Andre's calendar" (exact, Oct 21); L22: Oct 20 "not on calendar/chats. NOT retrieved." Source hedge: Andre is "evidently not a member/attendee" | OVERSTATED (hedge "evidently" dropped) | "They are not on your calendar or Teams chats (Squire search, 2026-10-22), so no transcript was retrieved." |
| 14 | Before you read: "Eric's Fact Store Confluence page returned a 404 to our tools." | confluence/INDEX.md L5 (exact): "FAILED: 404 NOT_FOUND on page+comments (2 attempts)". Author column: "Eric Totte (sharer)" | OVERSTATED (Eric shared it; source does not say he owns it) | "The Fact Store Confluence page Eric shared returned a 404 to our tools." |

## Un-footnoted factual sentences

| page sentence | where | verdict | fix |
|---|---|---|---|
| "It does not see: live Confluence or Glean. Nothing here was refreshed from them." | Before you read | UNCHECKABLE | No source in this run covers Glean. Confluence copies are dated 2026-10-22 (confluence/INDEX.md L1-L5), so "nothing refreshed" needs a source. Fix: footnote confluence/INDEX.md and state the exact fetch date; drop Glean or footnote it. |
| "It sees: a local copy of the Squire research, plus today's PI Weekly Demo." | Before you read | SUPPORTED by file (data/transcripts/2026-10-22-pi-weekly-demo.json exists; replaced with machine copy per agents/04v-haiku-demo-integrity/output.md) but CONTRADICTED by refs 1 and 5 ("transcript is not saved locally") | Fix refs 1 and 5 (see fn1, fn5). |
| "Built from the checked 1-on-1 prep brief." | footer | UNCHECKABLE [NV] | Brief file not opened in this run. Fix: footnote the brief path or remove the line. |
| "All questions" / "Each is queued with its sources on the Questions page." | Top questions | [NV] | questions.html not opened in this run. Fix: separate check of questions.html. |

## Gaps (sentences the sources do not cover, or cover only in part)

- TL;DR 3 "Slice 1 scope is still moving" cites [4][5] only; [8] (the meeting "only one policy") is the conflicting half and is missing. Fix: add [8].
- Q2 "unclear" wording: conflict between Eric (fn10) and Darren/Josh (fn3, L91). Fix: record as a conflict (see row 2+3).
- Ref link labels "W/team-kitt.md", "W/2030-policy-engine-pm.md", "W/meetings.md", "M/weekly" are shorthand; actual paths are under ~/squire/research/week-2026-10-15/ and data/transcripts/. Fix: show the real path in each ref label.

## Totals

- Footnotes checked: 14 (plus one combined sentence row for fn 2+3: 15 table rows).
- SUPPORTED: 6 (fn 1, 3, 4, 5, 8, 10). Several need a stale reference entry fixed (fn 1, 5).
- OVERSTATED: 8 (fn 2, 6, 7, 9, 11, 12, 13, 14).
- WRONG: 1 sentence (Q2 "no source in this site says").
- UNCHECKABLE: 1 un-footnoted sentence (Glean / Confluence refresh); [NV]: 2 (footer brief, questions.html).
- Conflicts recorded, not resolved: Fact Store ownership (Eric vs Darren/Josh); one-vs-two policies (Bhavin in the 11:30-12:00 meeting, weekly L0015 at 00:03:32; Bhavin Slack post at 12:56, after the meeting).

## Not checked

- questions.html, the 1-on-1 prep brief, and other pages (out of scope for this run).
- Full Oct 21 weekly transcript for the "nobody named" absence claim (only L0223-L0236 and a keyword sweep of owner/Wendy terms were read).
- The full #team-kitt thread for "only Eric answered" (only the key-reply log was available).
