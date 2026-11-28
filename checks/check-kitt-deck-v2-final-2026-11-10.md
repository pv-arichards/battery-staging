# Final check: KITT catch-up deck v2 (78 slides), 2026-11-10

Checker: fresh Sonnet (medium), read-only except this file. S = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions
Deck: S/reports/deck-v2/kitt-catch-up-slides.html (current: a fresh `build.render(build.SLIDES)` equals the file byte for byte, checked this run).
Slide map: source ids (c7, d2 ...) to deck ids. c7=s1-16, d2=s1-20, d6=s1-24, d7=s1-25, e4=s2-6, e5=s2-7, e6=s2-8, f1a=s2-9, f4a=s2-14, f4b=s2-15, f5a=s2-16, f5b=s2-17, b3=s1-7, "Part 0 Where to start"=s0-3, "Part 1/2/3 What is still unknown"=s1-27 / s2-30 / s3-18.
Method: read the full rendered text of all 78 slides (dump of the HTML), read all of `kitt-catch-up.html`, ran a script that checks every backticked source phrase in all 9 trace files against the file it names (result: every phrase found; 3 apparent misses were HTML tags inside the phrase or a trimmed file name, all confirmed present by grep), then opened the sections / gaps files and the glossary draft for each risky sentence.

## Check 1. Last-round edited slides vs sources

| Item | Verdict | Exact quote | Why | Fix | Blocking? |
|---|---|---|---|---|---|
| c7 (s1-16) Arrow card, "In that transcript KITT said ..." | Over-attributed | `In that transcript KITT said "we have not had any discussions about the fact reader consuming enrichment directly"` | The quote exists (5-docs-gaps.md, "Fact Reader does not call Enrichment"). But the same file says "speaker tags were removed in my text cleanup, so who said each line is not certain". Only the research note's later line calls it "KITT's answer". | Say "In that transcript someone from the KITT side (speaker not recorded) said ..." or "a line in that transcript says". | Non-blocking |
| c7 Arrow card, "Two notes differ" | Added reading | `Two notes differ. The Live doc puts enrichment beside the Fact Reader.` | Source rows: "enrichment sits beside the Fact Reader" and "Enrichment (Arrow) is used by Gateway and Policy Governance hosts, not by the Fact Reader". The research file itself says the HLD "fits" the transcript; it never says the Live doc conflicts. | Change to "Two notes say different things about where Enrichment sits" with "(our reading)", or list the two statements without the word differ. | Non-blocking |
| c7 other sentences (Matrix, Cerebro, Elijah's 2026-11-04 message, "does not name Arrow", draft v0.4, two files disagree on Ledger HLD) | OK | `Real text: "yes, this is the first time we have shown the fact store to any other team"` | Each matches 2-slack-gaps.md / 5-docs-gaps.md / 5-docs.md rows. | None | n/a |
| d2 (s1-20) Mutation Store, "fax store", Fact Reader/Writer cards | OK | `The overview slide set quoted here, updated 2026-09-28, does not say whether Fact Store has fully replaced the old name.` | Matches 5-docs-gaps.md lines on the 2026-09-28 deck ("Whether Fact Store has fully replaced it is not stated"). | None | n/a |
| d6 (s1-24) | OK | `calls a policy "The rulebook a Decision is checked against"` | Glossary draft row for Policy; Scotty "I found no page that defines" confirmed. | None | n/a |
| d7 (s1-25) | OK | `gives meanings to eight of them: seven on the next slide, the Consistency Orchestrator on this slide` | Counted: BRE, WRE, Policy Governance, Consistency Orchestrator, Onetology, Service Fabric, Dovetail, PVDS = 8; Scotty none. "distributed cache" and "holds a query until..." confirmed in 5-docs-gaps.md. | None | n/a |
| e4 (s2-6) | OK | `Elijah disputed that checks 3 and 4 were ever in Slice 1.` | 2-slack.md row. | None | n/a |
| e4 term vs e5 term, "storage engine" | Clash/weak | e5: `storage engine: The part behind the Fact Store that holds the data (change #104 summary)` | Source (4-github.md): "the write path (change sets, history, outbox), the reader's server side, per-tenant id blocks, and the metadata store on DynamoDB". "holds the data" is not in it. Also f8a, s3-5, s3-10 say "storage engine: Not stated". | Use the source wording on e5, or "Not stated" everywhere. | Non-blocking |
| e5 (s2-7), e6 (s2-8) | OK | `a summary names Arrow and Enrichment, but the Slack message does not` | Matches the 2-slack-gaps.md correction. | None | n/a |
| f1a (s2-9) | Soft clash | `The team settled on the name "fact store". Earlier names were "mutation store" and "master store".` | Matches 2-slack.md summary row, but see Check 2 clash 3 (rename stated flat here, unsettled on d2/i7). | Prefix "The research note says". | See clash 3 |
| f4a (s2-14), f4b (s2-15) body text | OK | `the 2026-11-04 Factreader contract discussion is that meeting (per the Teams notes)` | 3-teams.md: "That meeting is the 2026-11-04 Factreader contract discussion below." Josh quote is attributed to Josh in 3-teams.md (note 5-docs-gaps.md says speakers unsure; the deck keeps "(speaker not named)" only for the 24-hour line). | Optional hedge on Josh attribution. | Non-blocking |
| f4a/f4b "Words on this slide" | Wrong sense | f4b rendered text: `Fact Reader, Enrichment: read and write doors to the Fact Store; Enrichment: beside the Fact Reader in the read flow` | The glossed word list reads as if Enrichment is a door and the Fact Reader is a read-and-write door. Built from section_f.py line 282 term `("Fact Reader, Fact Writer, Enrichment", "read and write doors ...; Enrichment: ...")` after the merge in build.resolve_terms. | Split into two terms: "Fact Reader: the read door" and "Enrichment: beside the Fact Reader in the read flow; nothing more stated". | Blocking |
| f5a (s2-16), f5b (s2-17) | OK | `A later check found the five replies were about policy retention, not InScope.` | 2-slack-gaps.md: "5 replies, all about policy retention, not InScope". All names/dates match. | None | n/a |
| Frame s0-3 "Where to start" | OK with 1 nit | `Section 8 of the catch-up lists 11 points to read first. These are its first three` | Matches section 8. Footer lists "section 9" though nothing from section 9 is used; lists ADR-0021 twice. | Drop "section 9"; merge duplicate link. | Non-blocking |
| Frame s1-27 / s2-30 / s3-18 | Minor wording | s2-30: `On 2026-10-28 Elijah said he did not remember 3 or 4 being part of the story` | Sourced (2-slack-gaps.md: "I don't remember 3 or 4 being part of the story") but the other slides (s2-6, s2-11, s3-8) say "Elijah disputed that 3 and 4 were ever in Slice 1". | Use one wording on all four slides. | Non-blocking |
| b3 (s1-7) | OK with 1 nit | `a related proposal describes extra work at save time` | "extra work" is the deck's retelling; source says "Capture enrichment at the commit through registered packages". The ADR-0030 "ten open questions all owner TBD" is also easy to confuse with Eric Totte's page "ten open questions" on s1-14. | Say "work done at the moment of saving"; optionally add "(a different page from Eric's)" . | Non-blocking |
| e2 (s2-4) plain line | Unattributed | `In everyday words: Slice 1 has two policies, "initiative with no outcome" and "outcome with no initiatives".` | Same slide says other pages say one. Source is Bhavin's post only. | "In everyday words: Bhavin's post says Slice 1 has two policies ...". | Non-blocking |

## Check 2. Cross-section clashes

| Item | Verdict | Exact quote | Why | Fix | Blocking? |
|---|---|---|---|---|---|
| 1. PlanviewOne explained in opposite directions | CLASH | s1-3 body: `Project 2030, the rebuild of PlanviewOne`; s1-3 words: `PlanviewOne: the rebuild that Project 2030 is (catch-up page)`. Also s1-10, s3-14. s0-3, s3-3, s3-18: `PlanviewOne: what Project 2030 rebuilds` | Source: "Project 2030 (the PlanviewOne rebuild)"; spec line 24 says "the rebuild of PlanviewOne". Glossary.py key `planviewone` meaning "the rebuild that Project 2030 is" is the wrong way round; it contradicts the s1-3 body on the same slide. | Change glossary.py `planviewone` meaning to "the product Project 2030 rebuilds (\"the PlanviewOne rebuild\")" and use one wording on all 6 slides. | Blocking |
| 2. Squire explained four ways | CLASH | s1-4: `Squire: your own catch-up tool, whose notes are one of the sources`; s1-10/s1-12/s1-18: `its goal was "one page so he never misses his job"`; s1-20/s1-25/s2-6: `SQ and SD: two folders ... Squire is not defined`; s3-6/10/12/16/17: `Not stated in the sources (the catch-up page calls its research files "Squire notes")`; s2-23: `The projects these notes come from` | Same word, 5 meanings, one saying "not defined" while s1-4 defines it. | One standard term, e.g. "Squire: the tool this catch-up replaces; its goal was 'one page so he never misses his job' (REQUIREMENTS.md); its notes are the 'Squire notes' used here", used or referred to on every slide. | Blocking |
| 3. Mutation Store to Fact Store rename: settled vs unsettled | CLASH | Settled: s1-3 words `Mutation Store: the earlier name for the Fact Store ("now called fact store") (draft)`; s2-5 `The team settled on the name "fact store"`; s2-9 `Earlier names were "mutation store" and "master store"`; s2-28 words `Fact Store: Renamed from "mutation store"`. Unsettled: s1-19/s1-20 `The Confluence pages read do not state that Fact Store is its new name`; s2-29; s3-13 whole slide; s3-17 `Glean ... claiming Slack renamed Mutation Store to Fact Store. Unverified; not used as fact.` | A new hire reads "renamed" in Part 1/2 and "unsettled" in Part 3. The rule is to show disagreements, not settle them. | Reword the four settled places to "Slack: the team is calling it the fact store" and point to s3-13. | Blocking |
| 4. "Jackson" vs "you" for the same person and event | CLASH | s1-18: `Jackson said he does not know which team`; s3-12: `You answered the next day that you did not know which one.` Also s1-10 `Jackson's own list` vs s2-23 `Your first message`; s1-13 `"my senior" by Jackson` vs s3-16 `your senior (Ryan B)` | Same event, two forms of address. | Pick one (deck title says "Your team", so "you") and apply to Parts 1 and 3. | Non-blocking |
| 5. Pages "left unread" | Partial clash | s3-17: `Left unread: ADR-0019, ADR-0020, ADR-0002 ...`; s3-18: `Later notes: ADR-0019, ADR-0020, ADR-0002 and the Enrichment HLD were read.` | The correction appears only on s3-18; s1-26 and s2-29 already use ADR-0020 content. | Add the later note to s3-17 or point to s3-18. | Non-blocking |
| 6. Slice 1 policy count | Consistent, minor | s1-4: `whether Slice 1 has one policy or two`; s2-11/s3-8: `one, two or four` | s1-4 leaves out the four-check list. Counts, dates and speakers otherwise agree on s1-9, s1-24, s2-4, s2-11, s2-30, s3-3, s3-8. | s1-4: "one policy, two, or a later list of four". | Non-blocking |
| 7. "merged" | Consistent | `merged: Not stated in the sources` on s1-4, s2-7, s2-21, s3-5, s3-10 | Same meaning (none) everywhere; but "PR" is explained and "merged" never is, so a new hire cannot read "merged". | Add "merged: a proposed code change that has been accepted into the main code (not stated in the sources)" only if sourced; else leave. | Non-blocking |
| 8. Fact Store, KITT, dates | Consistent | e.g. `the one write-and-record system for platform data`; KITT = lead Elijah Manor, PM Bhavin Patel on every slide | Fact Store wording varies in strength (s1-3 "the one place where information is saved and kept" vs "every platform write goes through") but not in meaning. Dates for the Slack rename (10-22), Ryan quote (10-30), merges (11-06, 11-09), Org page (11-10) agree everywhere. | None | n/a |
| 9. "storage engine" defined on e5 only | Clash | see Check 1 | | | Non-blocking |
| 10. How Elijah's 10-28 statement is worded | Clash | see Check 1 (frame) | | | Non-blocking |

## Check 3. "Words on this slide" as rendered, 15 slides read in full

Slides: s0-3, s1-3, s1-4, s1-10, s1-16, s1-20, s1-24, s2-5, s2-7, s2-9, s2-12, s2-14, s2-15, s2-23, s3-14 (all 78 were read, these 15 are the ones with findings or key terms).

| Item | Verdict | Exact quote | Why | Fix | Blocking? |
|---|---|---|---|---|---|
| s1-3, s1-10, s3-14 PlanviewOne | Wrong sense | `PlanviewOne: the rebuild that Project 2030 is` | See Check 2 clash 1. | glossary.py | Blocking |
| s1-3 Mutation Store | Settles a disputed point | `the earlier name for the Fact Store ("now called fact store") (draft)` | See clash 3. glossary.py key `mutation store`. | "the area name on the org page; the draft says it is now called Fact Store; Confluence pages do not confirm". | Blocking (grouped with clash 3) |
| s2-14, s2-15 Fact Reader, Enrichment | Wrong sense | `Fact Reader, Enrichment: read and write doors to the Fact Store` | See Check 1. | Split the term. | Blocking |
| s2-12 POC | Possible wrong sense | `POC: "proof of life": a working test of the whole design through a single workflow` | Glossary row 5 defines POC for the end-to-end architecture. Elijah's Slack line "this POC is from before our meeting yesterday" is about the policy-management designs, so the architecture sense may not fit. Draft also says "POC / Proof of Concept"; the deck drops the second name. | "POC: short for proof of life or proof of concept (draft); what Elijah meant here is not stated". | Non-blocking |
| s2-9, s2-10, s3-9 policy evaluation | Sense shift | `policy evaluation: Policy Governance's Policy Eval part turns policy facts into checks that can be run, and runs them (draft)` | On s2-10 Ryan's note uses "policy evaluation" as an activity run every 24 hours; on s3-9 "Policy Evaluation" is a story page title (C2). The draft meaning is one named part. | Add "(the draft's meaning of a part of Policy Governance; here used for the act of running checks)". | Non-blocking |
| s2-7 storage engine | Wrong-ish sense | `holds the data` | See Check 1. | | Non-blocking |
| s1-20 Squire | Wrong/contradicting | `Squire is not defined` | Clash 2. | | Blocking (grouped) |
| s2-10 repo | Stray term | `repo: a shared code folder` listed on a slide whose text has no "repo" | Harmless extra, but a word the slide does not use. | Remove from f1b terms. | Non-blocking |
| s0-3, s1-16, s1-24, s2-15, s2-23, s3-14 other terms | OK | e.g. `Decision: the only writer: a signed, scoped, atomic changeset (draft)`; `identity translation: ... (proposed, not yet built) (draft)` | Meaning in the right sense for the slide. | None | n/a |

## Check 4. Screenshots at 2056x1329 against pictures 3 and 4

Opened: picture-3-layout-lecture-deck.webp, picture-4-layout-minimal-process.png, and screens s0-1, s1-4, s1-6, s1-10, s1-16, s2-3, s2-9, s2-11, s2-15, s2-17, s2-25 (11). Screens were made 07:31-07:32, the HTML at 07:32:59, so current.

| Item | Verdict | Exact quote | Why | Fix | Blocking? |
|---|---|---|---|---|---|
| s2-9, s2-15 numbered cards | Cramped | numerals "1 2 3" sit on the card's top edge, touching the date title ("3 / 2026-11-05"); card bottoms end ~9px above the "Words on this slide" block | Picture 4's numerals sit above the card with clear space; here they collide with the card edge and heading. | Add top padding to `.steps3 .point` or raise the numeral; add a gap above `.terms`. | Non-blocking |
| s2-17 (four-column) | Tight | second card's bottom is ~10px above the terms line; columns of unequal height | Not overlapping, no text cut. | Same gap fix. | Non-blocking |
| s1-6, s2-25 (main + side cards) | Unbalanced | large empty area under the left card while the right stack runs to the terms | Matches picture 4 "Objective" only loosely; looks unfinished. | Stretch the main card to full height or move a point left. | Non-blocking |
| s1-10 (comparison) | Gap | large empty band between axis box and terms | Fine, not broken. | None needed. | Non-blocking |
| s2-11, s2-3, s1-4, s1-16, s0-1 | OK | | No overlap, no clipped text; dark title slide and light content slides consistent with pictures 3 and 4. s2-11 terms block is 8 lines of 20px text, dense but inside the slide. | None | n/a |

No slide was broken, overlapped or cut off in the 11 viewed. The 3440x1440 screens were not opened (not asked).

## Check 5. test_slice.py --full

Command: `python3 S/reports/deck-v2/tests/test_slice.py S/reports/deck-v2/kitt-catch-up-slides.html --full`

`SUMMARY: 10 passed, 0 failed`

(Includes test_text_contrast: 2231 text items at 4.5:1 or more; test_fits_at_his_sizes; test_no_errors_no_internet.) These tests do not check meaning, so they could not see the clashes above.

## What I tried to break

- Rebuilt the deck in memory and compared with the file: identical, so the screenshots and HTML match the sources files.
- Ran every trace-file phrase against its named file (all 9 traces): none invented. The traces prove the phrase exists, not that the retold sentence keeps its meaning; I read the retold sentences for c7, d2, d6, d7, e4-e6, f1a, f4a, f4b, f5a, f5b, frame, b3 against the section files and found the issues above.
- Hunted for names, dates and counts told two ways: Ryan Niemeyer 10-30 quote, rename Slack 10-22, merge dates, Slice 1 counts, Votes For, ten teams, 15 story pages, eight people in Squire's group, member lists of the org page: all agree.
- Compared the glossary draft rows (BRE, WRE, POC, Policy, Unit of Work, WBS) with the deck: WBS is not defined in the draft (deck correct); POC sense is the open doubt.
- Looked for a Squire definition, PlanviewOne direction, Mutation/Fact Store, merged, storage engine, policy evaluation, stretch, capability across all slides (clashes 1 to 3, 9).
- Checked that the Arrow card's quotes carry the right speaker: the research file says speakers are uncertain.

## Verdict

Blocking: 4 groups (PlanviewOne wrong way round; Fact Reader/Enrichment term; rename stated as settled vs unsettled; Squire explained several ways) = 6 line items counting grouped term rows.
Non-blocking: 17.
OK items: 9.

**FAIL**

## Not done

- 3440x1440 screenshots not opened (only 2056x1329 as asked).
- Section files other than those named (b1-b2, b4-b5, c1-c6, c8-c9, d1, d3-d5, d8, e1-e3, f1b-f3b, f6-f8, g, h, i) were read in rendered form and cross-read for clashes, but their sentences were not re-checked word for word against sources (they have section receipts).
- Slack/Teams originals were not re-opened; sources are the research files and the catch-up page, as asked.
- Whether Elijah's "POC" meant proof of life, proof of concept or something else: no source found; needs Jackson or Elijah.
