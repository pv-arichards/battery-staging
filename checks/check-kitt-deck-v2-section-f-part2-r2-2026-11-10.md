# Check (round 2): KITT deck v2, section f, part 2 (slides f5a, f5b, f6a, f6b, f7, f8a, f8b)

Checker: Sonnet, medium effort, 2026-11-10. Read-only except this file. Round 2, second half.
Scope: only f5a, f5b, f6a, f6b, f7, f8a, f8b. Check 2 ("nothing dropped") skipped as told; the other checker runs it.
Read in full: CHECKER_BRIEF.md, BRIEF.md, section_f.py (as built after `_split`, printed by script), the round 1 receipt (check-kitt-deck-v2-section-f-part2-2026-11-10.md), the s6 section of kitt-catch-up.html, 2-slack.md, 2-slack-gaps.md, 4-github.md, 4-github-gaps.md; 3-teams.md and 3-teams-gaps.md read by search on the 10-26, 10-28, 11-09 chats, the calendar-only block and the gaps (lines 7-10, 49-75, 53, 64, 72, 75); 5-docs.md read by search for the term lines the slides use.
Scripted: every one of the 128 trace rows for these slides has its backticked source words found word for word in the file it names (0 not found).
Result: FAIL (1 blocking, new this round; all 6 round 1 blocking items are fixed).

## Round 1 items: fixed / partly / not fixed

Round 1 blocking items

| # | Round 1 item | Status | Exact quote now on the slide (or source) | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|---|
| B1 | f5b Daniel hedge dropped | FIXED | `Daniel Rubinstein wrote "I think the intent was to use Enrichment instead of Fact Reader".` (source, 2-slack-gaps.md: `I think the intent was to use Enrichment instead of Fact Reader`) | Hedge and speaker kept, word for word. | None |
| B2 | f5b Eric hedge dropped | FIXED | `Eric Totte wrote "Think I've drilled down the Initiative.InScope mystery into PM's disagreeing and need to talk to each other."` | The real tentative wording is quoted; no "found". | None |
| B3 | f6a 10-26 invented link | FIXED | `Eric Totte shared the Confluence folder where other teams post low-level designs.` with quote `Looks like other teams are updating here, once we settle on any contracts, etc.` and plain line `mentioned settling on contracts` | Text matches 3-teams-gaps.md line 9; the loose line is shown whole and not turned into a stated link. | None |
| B4 | f6b date range wrong | FIXED (small leftover, see N2) | `the calendar listing covers dates from 2026-10-14 to 2026-11-06` | Range now spans the calendar dates (10-14 Governance Quick Sync / Weekly, 11-06 LearnKit); title no longer says "later chats". | See N2 |
| B5 | f7 term said Slack channels are private | FIXED | `("Slack channel", "a Slack chat channel; #scotty-ai-orchestration is public, the other two are private")` | Matches 2-slack.md headers (arch private, cat-key private, scotty public). | None |
| B6 | login terms dropped by `_split` | FIXED | f8a and f8b terms: `pv-slacroix, dmartin-planview and the other logins` / `GitHub login names; matched to a person only where the profile shows it` | Source: 4-github.md `Logins matched to names only where the GitHub profile name shows it`. Printed the built slides: the term is on both f8a and f8b. | None |

Round 1 non-blocking items

| # | Round 1 item | Status | Exact quote now | Why | Fix |
|---|---|---|---|---|---|
| 1 | f5a title "touches KITT's work" | FIXED | `What did other teams show or announce in #p1-pd-pm-all?` | Framing removed. | None |
| 2 | f5a "Chris Hennig demoed" too strong | FIXED | `At a Nebula team demo, Chris Hennig described how access is checked before showing insights` | Matches `Nebula team demo on authorization checks for insights` plus his quote. | None |
| 3 | f5b title said "questions" | FIXED | `What was said on 2026-11-09 about initiatives, the Insight Engine and InScope?` | Fits statements and questions. | None |
| 4 | f5b dropped second half of Chris's reply | FIXED | `...and the fact writer and reader to write and read the insights themselves.` | Matches `the fact writer/reader to write/read the insights themselves`. | None |
| 5 | f5b two InScope messages had no link; "from the estate product" dropped | FIXED | `a mapping from the estate product that Nebula supplies, and Bhavin replied "Correct!"`; links now include `Eric's reply` and `Bhavin's Correct` and both are in `sources` | Scripted: all point links are in `sources`. | None |
| 6 | f6a title loose | FIXED | `What did the 10-13 to 10-28 chats and requests say?` | Fits the four points. | None |
| 7 | f6b AgilePlace wording ("KITT was tasked", dropped "to help") | FIXED | `Elijah Manor wrote that "we've been tasked (starting today)" to help with knowledge transfer of AgilePlace information to the team in the CIC who is taking over.` | Source: `we've been tasked (starting today) to help knowledge transfer agileplace information to the tean in the CIC who is taking over`. Same meaning, speaker kept. | None |
| 8 | f7 context read as if only three channels were checked | FIXED | `Of the seven Slack channels checked, three produced no work discussion in the window` | Source: `No read errors on any of the 7 channels.` | None (but see N1 for the rest of that sentence) |
| 9 | f7 "counts against" paraphrase | FIXED | `Eric Totte writing "fyi - Scotty does factor into our monthly token budget."` | Exact message (2-slack-gaps.md). | None |
| 10 | f8a numbered-process style | FIXED | style is `key-concept` for f8a and f8b (printed by script) | No step numbers now. | None |
| 11 | f8b "two dovetail changes are the first policy screens" | FIXED | `The first dovetail change is the first policy screen and the second adds its toolbar and filter` | Matches 4-github.md. | None |
| 12 | f8b "Commits on the main branch" label | FIXED | label `Commits on each default branch` | Source: `Commits on the default branch in the window`; dovetail default is master (4-github-gaps.md fourth pass). | None |
| 13 | f8b four unlinked dovetail numbers | FIXED | links `dovetail #10443`, `#10499`, `#10513`, `#10533`, `#10535`, all five in `sources` | Scripted. | None |
| 14 | Darren quote had no plain line | FIXED | `In everyday words: Darren wrote that what is missing is not only data but the capability, from the architecture, that provides it.` | Added. | None |

Round 1 term gaps (Check 3)

| # | Round 1 item | Status | Exact quote now | Why | Fix |
|---|---|---|---|---|---|
| 15 | login names on f8a, f8b | FIXED | see B6 | | None |
| 16 | "approved, created, open, closed" | FIXED | f8a/f8b term line `approved, created, open, closed, API, UI, data model, scaffolding, feat(PI), default branch, ...` / `Not stated in the sources` | Added. | None |
| 17 | f8b "API, UI, data model, scaffolding, feat(PI)" | FIXED | same term line | Added. | None |
| 18 | f5a "entities, tagged, cross-team" | FIXED (cross-team is plain English) | `insight, entities, tagged, mapping, flag, field, skeleton application, end-to-end, embeddings, system token` / `Not stated in the sources` | Added. | None |
| 19 | channel names with no term | FIXED | `#p1-pd-pm-all, #team-kitt, #2030-policy-engine-pm` / `private Slack chat channels (marked private in 2-slack.md)` on f5a, f5b; `#2030-policy-engine-pm, #team-kitt` on f6a, f6b | All three are marked private in 2-slack.md. | None |
| 20 | f6a/f6b "Calendar only", "Dev" | FIXED | `Calendar only` / `a calendar entry exists but no transcript or chat was read`; `PM-Dev call` / `PM is the product manager; Dev is Not stated in the sources` | Matches 3-teams.md heading `Calendar-only (no transcript, no chat read)`. | None |
| 21 | f6a "architecture" | NOT FIXED | quote `...the capability that provides it from the architecture.`; f6a terms have no "architecture" | Word still unexplained on f6a (f1a has it, f6a does not). | Add `("architecture", "Not stated in the sources")`. Non-blocking |
| 22 | f5b "mapping, flag, field" | FIXED | in the Not stated line of f5b | Added. | None |
| 23 | f8a "storage engine", Fact Reader | PARTLY | f8a terms have `write path, reader's server side, per-tenant id blocks` as Not stated, but no `storage engine`, no `fact store`, no Fact Reader | Printed the built slide: `fact store` (used 5 times on f8a) has no term on f8a; T_FACTSTORE and T_POLICY_ENGINE are never in f8's term list. | Add T_FACTSTORE, T_POLICY_ENGINE, `storage engine` to f8a. Non-blocking |
| 24 | "merged" term mixes Not stated with an invented meaning | NOT FIXED (relabelled only) | `("merged", "accepted into the shared code (our plain retelling)")` and trace row `term merged (our plain retelling; the source word is merged)` | The page uses "merged" with no definition (kitt-catch-up.html: `were both merged on 2026-11-06`). The brief says "Never invent a meaning." A disclosed own meaning is still an invented one. | `("merged", "Not stated in the sources")`. Non-blocking |

Round 1 count: 6 blocking, 6 fixed. Non-blocking: 24 rows (14 content rows, all fixed; 10 term rows: 7 fixed, 1 partly (23), 2 not fixed (21, 24)). Total: 21 fixed, 1 partly, 2 not fixed.

## Check 1: every sentence against its source (round 2 findings, slide by slide)

All sentences not listed below were re-read against 2-slack(+gaps), 3-teams(+gaps), 4-github(+gaps) and the page: SAME meaning. New findings only:

| Item | Verdict | Exact quote (source) | Why | Fix, blocking / non-blocking |
|---|---|---|---|---|
| f7 context: "...one held only join notices and its being made public." | ADDED / contradicted by gaps (BLOCKING, new) | `Jordi (jordi.boehme) posted a video "Scotty 01-HD 1080p.mov" 10-27 06:50, no text, with reactions (+1 x4, yeah, star-trek, clap, rocket). ... The channel has no other discussion in the window; the rest are join notices` (2-slack-gaps.md, #scotty-ai-orchestration) | The slide says the channel held ONLY join notices and the public notice. The gaps file, which the brief says to use where it corrects a point, shows a video post with reactions. "No topic discussion" (the page's wording, kept in the f7 point) stays true; the "only" in the context does not. | "...and one held no topic discussion: a join-notice stream, its being made public and one video post with no text." Blocking |
| f7 title "Which chat channels had nothing to report?" | ADDED (non-blocking) | same gaps lines; the #scotty point also carries a #team-kitt budget message | Title is stronger than the points (video post; budget message). | "Which chat channels had no work discussion in this window?" Non-blocking |
| f5a/f5b term "Insight Engine": `one of Nebula's areas on the org page` | WRONG SOURCE (non-blocking) | `Nebula (Insight Engine, Ontology Mapping) depends on KITT ... [Nebula plan]` (5-docs.md line 46) | The areas come from the Nebula plan, not the org page; 5-docs.md has no org-page line for Nebula. | "one of Nebula's areas on the Nebula plan page; nothing more stated". Non-blocking |
| f5b first point label: `Enrichment, not Fact Reader, for initiatives` | ADDED, hedge dropped in label (non-blocking) | `I think the intent was to use Enrichment instead of Fact Reader` | The point text hedges correctly; the label states it flatly. | Label "Daniel Rubinstein: the intent was Enrichment instead of Fact Reader". Non-blocking |
| f5b point 3 sentence: "the five replies were about policy retention, not InScope" | SAME | `5 replies, all about policy retention, not InScope` | Matches; but the word "retention" is unexplained (see Check 3). | See check 3 |
| f5b: "Eric said in scope will be a mapping from the estate product that Nebula supplies" | SAME (minor) | `in scope will be a mapping from the estate product; Nebula (ontology-mapping) will map it and give us the value to filter on.` | "supplies" retells "will map it and give us the value". Same meaning. | None |
| f6a grooming: "Bhavin held off on a weekly grooming meeting but kept the weekly team meeting." | ADDED (minor, non-blocking) | `I will hold off on setting up the weekly grooming meeting for now, but let's keep the weekly team meeting on the schedule.` | "let's keep" is a proposal; "kept" states it as done. The quote below it is exact. | "...and said let's keep the weekly team meeting on the schedule." Non-blocking |
| f6b context: "the calendar listing covers dates from 2026-10-14 to 2026-11-06" | ADDED (minor, non-blocking) | 3-teams-gaps.md line 64: `Calendar search returned only the first 25 events for 2026-10-11 to 2026-11-03 ... a second calendar query for "KITT" ... returned 11-04, 11-09, 11-11` | The range is computed by the writer from the entries on the slide; LearnKit's dates (10-16 to 11-06) are not on the slide, so a reader cannot see where 11-06 comes from, and the sources describe the listing's coverage differently. | "the calendar entries named here are dated from 2026-10-14 to 2026-11-06" and add the LearnKit dates. Non-blocking |
| f8b "all about Outcome Tracking" | SAME (page wording) | `Other authors' dovetail PRs touching projects/PI (context, not named team members): #10443, #10499, #10513, #10533, #10535 (Outcome Tracking).` | Page's parenthetical; only #10443 and #10499 have "Outcome Tracking" in their titles (4-github.md). Same as the page. | Optional: "listed on the page under Outcome Tracking". Non-blocking |

## Check 3: words a new hire would have to look up that the slide does not explain (new this round)

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| f5b: "policy retention" | Missing term (non-blocking) | `the five replies were about policy retention, not InScope` | Not in f5b terms. Source shows the thread asked about a retention period for policies (2-slack-gaps.md: `any idea what our retention period of policies should be?`). | Add `("retention", "Not stated in the sources")`. |
| f8a: "fact store", "storage engine", "primary keys", "hardcoded policy", "Policy Engine" (in #67 title) | Missing term (non-blocking) | `Initial factstore and early policy work`; `primary keys not correct, hardcoded policy`; `fix review findings on the fact store and policy engine` | None of these have a term on f8a (printed). | Add T_FACTSTORE, T_POLICY_ENGINE and a Not stated line for "storage engine, primary keys, hardcoded". |
| f6b: "Daniel", "bandwidth" | Missing term (non-blocking) | `make another meeting with Daniel`; `If we have bandwidth for someone to dig into policy stuff` | Daniel is defined on f4a only; "bandwidth" is workplace slang inside a quote with no plain line. | Add Daniel term (`an architect, per the Teams notes`, as on f4) and a plain line. |
| f6a/f6b/f5b quotes with technical words and no plain line | Missing plain (non-blocking) | `Seems to be doing what the policy engine's job is?` (f5b); `30min weekly call PM-Dev on ongoing work and Q&A` and the grooming quote (f6a); `help knowledge transfer agileplace information` (f6b) | Brief: "A quote with a technical word gets a plain line." | Add "In everyday words: ... (summary)" lines. |
| f6a: "PM-Dev call: PM is the product manager" | Unverified (non-blocking, ⁱⁿᶠ) | 5-docs.md line 7 says Bhavin is the team's product manager; no source expands "PM" in "PM-Dev" | Reasoning only. | Use "Not stated in the sources" for PM-Dev call. |

## Check 4: structure of each content slide (scripted, all seven)

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Question title | Pass | all seven titles end in `?` | f7 title is stronger than the content (see Check 1). | See above |
| Opening line 1-3 sentences, ends "(summary)" | Pass | all seven contexts end `(summary)`; two sentences each | | None |
| 3+ points | Pass | f5a 3, f5b 4, f6a 4, f6b 4, f7 3, f8a 3, f8b 4 | | None |
| Every point has a link; every link used is in `sources`, and no unused source | Pass | scripted: links-not-in-sources [] and extra-src [] for all seven | | None |
| Plain line for quotes with technical words | Fail (non-blocking) | see Check 3 | | See Check 3 |

## Check 5: check_part.py

Command: `python3 /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/deck-v2/parts/check_part.py f`
Last line: `SUMMARY section f: 14 slides, 280 trace rows, 0 problems`
Note: the script passing does not catch the blocking item above (an "only" the gaps file contradicts); it checks shape, links and fit.

## What I tried to break

- Went through the round 1 receipt row by row and printed the slides as built after `_split` (not just the `SLIDES` source) to see the real terms each slide gets; that is how I confirmed B6 is fixed and found that f8a still has no "fact store" term.
- Re-compared every sentence on the seven slides to the source files, again looking for dropped hedges, changed speakers and dates, and links between facts the source does not state. Found none besides the items listed.
- Scripted: all 128 trace rows (f5a to f8b) quote source words that exist in the file they name; no row points at a missing file.
- Looked for gaps-file corrections not applied: Shawn/Elijah (applied), "Arrow, Enrichment" (not on my slides), 60/65 PRs (applied), pv-slacroix not confirmed (applied), port 49423 unresolved (applied), the scotty video post (NOT applied: the blocking item), 11-02 KITT Chat not re-checked (applied).
- Checked that the three f8 dates, approvers and counts match 4-github.md (all match) and that `Neither description names the other` and the `0.14.2 ... first release with the storage engine` comment are both stated in 4-github-gaps.md (they are).
- Checked each term meaning against 5-docs.md / 1-squire.md / the page: tenant, metadata store, DynamoDB, Initiative/Outcome, Policy Engine, repo lanes, "wording mine" notes all match; "Insight Engine ... on the org page" does not; "merged" has no source meaning.
- Looked for any unlinked or extra source link on each slide (none).
- Not tested: the visual fit of the slides (the script reports 0 problems; I did not open the rendered screens); full read of 3-teams.md beyond the lines that feed my slides.

## Verdict

FAIL. Blocking: 1 (f7 context says the #scotty channel held "only" join notices and the public notice; the gaps file shows a video post). All 6 round 1 blocking items are fixed.
Round 1 items: 6 blocking fixed; of the 24 non-blocking/term rows, 21 fixed, 1 partly (f8a terms), 2 not fixed (f6a "architecture", "merged" meaning).
New non-blocking: 11 (f7 title; Insight Engine term source; f5b label hedge; f6a grooming "kept"; f6b calendar range wording; f5b "retention"; f8a missing terms; f6b Daniel/bandwidth; missing plain lines; PM-Dev unverified; f8b optional wording).

Not done: visual check of the rendered slides at both screen sizes; check 2 (skipped by instruction); a full read of 3-teams.md (only the lines feeding f6a, f6b were read, plus the gaps file by search); 5-docs.md read by search only for the terms these slides use.
