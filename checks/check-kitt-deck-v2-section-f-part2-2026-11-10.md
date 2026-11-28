# Check: KITT deck v2, section f, part 2 (slides f5a, f5b, f6a, f6b, f7, f8a, f8b)

Checker: Sonnet, medium effort, 2026-11-10. Read-only except this file.
Scope: only slides f5a, f5b, f6a, f6b, f7, f8a, f8b (the other checker has f1a to f5a's earlier half and runs "nothing dropped"; I skipped check 2 as told).
Read in full: BRIEF.md, CHECKER_BRIEF.md, section_f.py, section_f-trace.md (rows for my slides), the s6 section of kitt-catch-up.html, and 2-slack.md, 2-slack-gaps.md, 3-teams.md, 3-teams-gaps.md, 4-github.md, 4-github-gaps.md, plus the term lines of 5-docs.md. Note: 3-teams.md was too large for one read, so I read it by search (lines on the 10-26, 10-28, 11-09 chats, the calendar-only block, the gaps block) and the head of the file; the other meeting sections of it are outside my slides.

Verdict labels: SAME = same meaning, ADDED = added/changed meaning, NOSRC = no source.
Result: FAIL (6 blocking, 11 non-blocking).

## Check 1: every sentence against its source

### f5a (What did other teams' demos and plans show that touches KITT's work?)

| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| f5a title | ADDED (non-blocking) | `#p1-pd-pm-all: Nebula demo on authorization checks for insights` | "touches KITT's work" is the writer's framing; no source says the skeleton-app group or the Nebula access plan touches KITT's work. | Retitle "What did other teams show or announce in #p1-pd-pm-all?" |
| f5a context | SAME | `Not stated` (links); dates 10-30, 11-03, 11-09 match the three rows | Honest "not stated". | None |
| Nebula text: "Chris Hennig demoed how the Nebula team plans to check access before showing insights: a system token, insights tagged with the entities they came from, and an insight shown only if the user can access all of them." | SAME (minor) | `Nebula team demo on authorization checks for insights; plan is a system token, tag insights with source entities, show only if user can access all.` | Meaning kept. "Chris Hennig demoed" is slightly stronger than the source (the quote is his message; the demo is "Nebula team"). | "At a Nebula team demo, Chris Hennig described ..." |
| Nebula quote | SAME | `only show someone an insight if they have access to all the entities that are tagged on it` | Slide quote is a true word-for-word prefix. | None |
| Skeleton text | SAME | `Chris Mobley announced a small cross-team group (Nov 4-13) to get a skeleton end-to-end application running.` | Matches. | None |
| Skeleton quote and by | SAME | `getting a "skeleton" application up and running by the end of next week` ... `(as shown in the Slack note)` | Matches the page. | None |
| Insight Engine text | SAME | `using embeddings to cut LLM calls for suggested initiative-outcome links` | Matches. | None |
| Insight Engine quote | SAME | `comparing embeddings of the outcomes and initiatives` (chris.hennig 11-09 09:14; video is by Nikita) | Quote and speaker match. | None |
| Insight Engine plain line: "...so it makes fewer calls to a language model when suggesting links" | SAME (minor) | same row | "so" reads as cause; the source says the demo uses embeddings "to cut LLM calls". Same meaning. | None |

### f5b (What questions did people raise on 2026-11-09 about initiatives and the Insight Engine?)

| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| f5b title | ADDED (non-blocking) | Daniel's and Chris's lines are statements, and Eric Totte's team-chat line is a finding | Not all four points are questions. | Retitle "What was said on 2026-11-09 about initiatives, the Insight Engine and InScope?" |
| f5b context: "Under Daniel Rubinstein's message, Chris Hennig replied that the Insight Engine will use Enrichment to fetch initiatives." | ADDED (non-blocking) | `the insight engine will be using enrichment to fetch the initiatives (indirectly through the ontology router), and the fact writer/reader to write/read the insights themselves` | The reply's second half (fact writer/reader for the insights) is dropped on the context AND the point. That half matters: it is the answer to Daniel's "Enrichment instead of Fact Reader". | Add "and the fact writer and reader to write and read the insights themselves". |
| Daniel point: "Daniel Rubinstein said Enrichment, not the Fact Reader, should supply initiatives." | ADDED, hedge dropped (BLOCKING) | `I think the intent was to use Enrichment instead of Fact Reader` (Daniel Rubinstein 11-09 09:45, 2-slack-gaps.md) | The real message is hedged ("I think the intent was"). The slide states a flat "should supply". The brief says to keep hedges. | "Daniel Rubinstein wrote that he thinks the intent was to use Enrichment instead of the Fact Reader." Add the quote. |
| Chris reply sentence | SAME (partial) | see context row | "indirectly through the ontology router" kept. | See context row |
| Shawn point | SAME | `Shawn Lacroix questioned whether the Insight Engine demo overlaps the policy engine's job` | Matches; author correction (Shawn, not Elijah) applied. | None |
| Ryan reply: "Ryan Niemeyer replied that he believes they know the Policy Engine will be involved in the real version." | SAME | `I do believe that they know the policy engine will be involved in the real version.` | Hedge "believes" kept. "they" is not said who (the source's side note says the Insight team). | Add "(the Insight team)" if the note is wanted. |
| Shawn quote | SAME | `Seems to be doing what the policy engine's job is?` | Matches. | None |
| Eric team-chat: "Eric Totte found that the meaning of Initiative.InScope is disputed between PMs." | ADDED, hedge dropped (BLOCKING) | `Think I've drilled down the Initiative.InScope mystery into PM's disagreeing and need to talk to each other.` (etotte 11-09 13:46, 2-slack-gaps.md) | The real message is tentative ("Think I've drilled down"); the slide says he "found". 2-slack.md's "found" is the digest's wording, and the gaps file shows the real text. | "Eric Totte wrote that he thinks he has traced the Initiative.InScope mystery to PMs who disagree and need to talk to each other." |
| "A later check found the five replies were about policy retention, not InScope." | SAME | `5 replies, all about policy retention, not InScope` | Matches. The link used (retention reply) is one of the five. | None |
| Eric PM-channel: "Eric Totte asked how InScope is defined for initiatives, and whether it is a user or system determined field." | SAME | `Eric Totte asked how InScope is defined for Initiatives (user or system field)` | Matches. | None |
| "...Bhavin saying the in-scope flag is managed at initiative level in the estate-level products" | SAME | `this 'in scope' flag or field is managed at initiative level in estate level products and it is managed there.` (Bhavin 12:31) | Matches. | None |
| "Eric said it will be a mapping that Nebula supplies, and Bhavin replied "Correct!"." | SAME (minor) | `in scope will be a mapping from the estate product; Nebula (ontology-mapping) will map it and give us the value to filter on.` ... `Bhavin 13:26: "Correct!"` | "from the estate product" dropped. The Eric (13:03) and "Correct!" (13:26) messages have no link on the slide; only the 12:31 message does. | Add "from the estate product"; add links p1794247413989739 and p1794248779143449 to the point and `sources`. |

### f6a (What do the meeting chats show about how the team plans its meetings?)

| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| f6a title | ADDED (non-blocking) | the Darren Martin and 10-26 points are not about planning meetings | Title fits two of four points. | Retitle "What did the 10-13 to 10-28 chats and requests say?" |
| f6a context | SAME | `Chat lines are not a record of what was decided aloud.` and `Transcripts not found for: Weekly PM & KITT Dev Team on 10-14, 10-28, 11-04; KITT Chat on 10-26, 11-02, 11-09` | Matches. The slide also keeps the Slack item (not a chat). | None |
| Weekly call text | SAME | `Bhavin Patel asked for a weekly 30-minute PM-Dev call (Wednesdays).` | Matches; "asked" keeps it as a request. | None |
| Weekly call quote | SAME | `30min weekly call PM-Dev on ongoing work and Q&A` | Matches. | None |
| 10-26 text: "...adding that the posts come "once we settle on any contracts"." | ADDED (BLOCKING) | `Looks like other teams are updating here, once we settle on any contracts, etc.` (Eric Totte 14:06 UTC, 3-teams-gaps.md) | The slide turns a loose line into a stated link: that other teams' posts come after contracts settle. The real line is open (it more likely means "we should post here once we settle contracts"). The slide has no quote to show the reader the real wording. | Quote the whole line and say "Eric Totte shared the Confluence folder where other teams are updating low-level designs, and wrote: ...". |
| Darren text and quote | SAME | `Darren said the data gap is a missing capability, not just missing data` / `We aren't missing just the data, we are missing the capability that provides it from the architecture.` | Matches. | None |
| Grooming text and quote | SAME | `Bhavin held off on a weekly grooming meeting` / `I will hold off on setting up the weekly grooming meeting for now, but let's keep the weekly team meeting on the schedule.` | Matches. | None |

### f6b (What do the later chats and the calendar show about tasks and meetings?)

| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| f6b context: "...dated 2026-11-04 to 2026-11-09." | ADDED, wrong (BLOCKING) | `Governance Quick Sync on 10-14, 10-21, 10-28 all cancelled`; `LearnKit` on 10-16, 10-23, 10-30, 11-06; `KITT Chat 11-02 and Weekly 10-14 and 11-04` | The calendar point lists dates from 10-14 to 11-06, outside the stated range. The title also says "later chats" while the calendar point is mostly earlier. | "The Slack task and chat lines are dated 2026-11-04 to 2026-11-09; the calendar listing covers dates from 2026-10-14." |
| f6b context: chat lines not a record | SAME | `Chat lines are not a record of what was decided aloud.` | Matches. | None |
| AgilePlace text: "KITT was tasked with knowledge transfer of AgilePlace information to a CIC team." | ADDED (non-blocking) | `we've been tasked (starting today) to help knowledge transfer agileplace information to the tean in the CIC who is taking over` | "to help" and "who is taking over" are dropped; the speaker said "we" (Elijah), and the page's "KITT" reading is the digest's. | "Elijah Manor wrote that "we've been tasked" to help with knowledge transfer ... to the CIC team taking over." |
| AgilePlace quote | SAME | `help knowledge transfer agileplace information` | Matches. | None |
| Dig into policy | SAME | `Elijah raised having someone dig into policy work` / `If we have bandwidth for someone to dig into policy stuff that would prob make Bhavin happy` | Matches; hedge kept. | None |
| Another meeting with Daniel | SAME | `Action item (proposed in chat, not agreed): Elijah offers to book another meeting with Daniel this week.` | Matches; hedge kept. | None |
| Calendar: cancelled x3 | SAME | `all three are marked cancelled in the calendar` | Matches. | None |
| Calendar: LearnKit | SAME | `weekly learning time, organizer Josh Bush; not project meetings` | Matches. | None |
| Calendar: no transcript x3 | SAME | `KITT Chat 11-02 and Weekly 10-14 and 11-04 with no transcript` | Matches. | None |
| Calendar: later-check sentence | SAME | `The 11-02 "KITT Chat" named in 3-teams.md did not appear in this listing ... I did not re-check it.` | Matches. | None |
| Calendar quote | SAME | `We have stuff to do. This was intended for when we didn't have stuff to do :)` | Matches; `by` says calendar text. | None |

### f7 (Which chat channels had nothing to report in this window?)

| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| f7 context: "Three Slack channels were checked..." | ADDED (non-blocking) | `No read errors on any of the 7 channels.` (2-slack.md Gaps) | Seven channels were checked; three of them had no work talk. The slide reads as if only three were checked. | "Of the seven Slack channels checked, three produced no work discussion in the window: ..." |
| #2030-policy-engine-arch | SAME | `No messages returned for 2026-10-11 to 2026-11-10 (empty result, no error).` | Matches. | None |
| #p1-kitt-cat-key text | SAME | `Only check-in chatter (greetings, lunch, out-of-office) in the window; no work topics.` | Matches; the list in brackets is dropped but the quote shows an example. | Optional: add "(greetings, lunch, out-of-office)". |
| #p1-kitt-cat-key quote | SAME | `Half day for flight to Chicago. Returning 10/21` (andre.richardson 10-14) | Matches. | None |
| #scotty text, first sentence | SAME | `No topic discussion in the window; only join notices and the channel being made public on 2026-10-22.` | Matches. | None |
| #scotty text, second sentence: "...Eric Totte saying Scotty counts against the monthly token budget." | ADDED (non-blocking) | `fyi - Scotty does factor into our monthly token budget.` (etotte 10-27 18:42, 2-slack-gaps.md) | "counts against" is the digest's paraphrase; the message says "factor into". | "...saying Scotty "does factor into our monthly token budget"." |
| #scotty quote | SAME | `made this channel *public*` (slackbot) | Matches. | None |
| f7 term "Slack channel: a private Slack chat channel" | ADDED, wrong (BLOCKING) | `## #scotty-ai-orchestration (C0C48SC94Q1, public)` | This slide's own third channel is public (and "made public" is the slide's point). The term says Slack channels are private. The page's "private" wording was for #p1-pd-pm-all. | Term: "a chat room in Slack; #2030-policy-engine-arch and #p1-kitt-cat-key are private, #scotty-ai-orchestration is public (2-slack.md)". |

### f8a (What proposed code changes touched the fact store?)

| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| f8a context | SAME | `0.14.2 (released 2026-11-06) is the first release with the storage engine (Planview.Framework.Storage.*, Framework #104) that the factstore domain builds on.` and `Neither #64 nor #104 names the other PR in its body.` and `both merged on 2026-11-06` | All three claims are stated. | None |
| #64 text: title, dates, approvers | SAME | `#64 "Initial factstore and early policy work" ... created 2026-11-05 - MERGED 2026-11-06` / `Approved by dmartin-planview, pv-rniemeyer, vrimkus.` | Matches. | None |
| #64: "far from complete: no tests, primary keys not correct, hardcoded policy" | SAME | `the PR says it is far from complete (no tests, primary keys not correct, hardcoded policy)` | Matches. | None |
| #64: pv-slacroix / Shawn Lacroix not confirmed | SAME | `Result: NOT CONFIRMED.` | Matches. | None |
| #67 text | SAME | `CLOSED, not merged (closed 2026-11-06)` / `fixes four Copilot review comments on #64` | Matches. | None |
| #104 text | SAME | `#104 "Add the storage engine for the fact store" ... created 2026-11-04 - MERGED 2026-11-06` / `the write path, the reader's server side, per-tenant id blocks and the DynamoDB metadata store` / `Approved by stp-pv, pv-rniemeyer, dmartin-planview.` | Matches. | None |
| f8a style numbered-process | ADDED (non-blocking) | no source orders these three changes | Numbers 1-2-3 suggest a sequence. | Use a style without step numbers, or order by created date and say so. |

### f8b (What proposed code changes touched the policy screens, and how much else happened?)

| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| f8b context: "The two dovetail changes are the first policy screens" | ADDED (non-blocking) | `the first policy screen in the dovetail repo (#10444) merged 2026-11-09` / #10531 `adds the first toolbar and a working filter` | Only #10444 is the first policy screen; #10531 adds the toolbar and filter. | "The first dovetail change is the first policy screen; the second adds its toolbar and filter." |
| f8b context: not stated how they connect | SAME | `Not stated in any body: that the dovetail PI screens call the Capabilities policy code` | Honest. | None |
| #10444 text | SAME | `first data model for policies, a local-only call to get all policies, and the first screen with the policy grid` / `dovetail does not say what serves port 49423` | Matches. | None |
| #10531 text | SAME | `#10531 "feat(PI): adds initial policy toolbar and filter" ... created 2026-11-09 - OPEN` | Matches. | None |
| Commits: label "Commits on the main branch" | ADDED (non-blocking) | `Commits on the default branch in the window` and `default branch is master` (dovetail, 4-github-gaps.md fourth pass) | The source says "default branch"; dovetail's is master, not main. | Label "Commits on each repo's default branch". |
| Commits: counts | SAME | `Capabilities 43 (1 by pv-slacroix), Framework 83 (1 by pv-slacroix); 4 commits touch projects/PI in dovetail (2 dawik, 1 pv-rbaumgardner, 1 PushkarChandPlanView)` | Matches. | None |
| Commits: 60 and 65 PRs | SAME | `Capabilities: 60 PRs ... Framework: 65 PRs ... Section 4 counted only team-member PRs.` | Matches. | None |
| Other authors | SAME (partial links) | `Other authors' dovetail PRs touching projects/PI (context, not named team members): #10443, #10499, #10513, #10533, #10535 (Outcome Tracking).` | Text matches. Only #10443 is linked; the page says the same link pattern holds for the others, so four numbers appear with no link. | Add links `https://github.com/pv-platforma/dovetail/pull/10499`, `/10513`, `/10533`, `/10535` to the point and `sources`. (The "nothing dropped" checker may also flag this.) |

## Check 2: nothing dropped

Skipped, as told (the other checker runs it). One note only: the four unlinked dovetail numbers above.

## Check 3: words a new hire would have to look up that the slide does not explain

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| f8a and f8b: login names | Missing term (BLOCKING) | `pv-slacroix`, `dmartin-planview`, `vrimkus`, `stp-pv`, `pv-rniemeyer`, `dawik`, `pv-rbaumgardner`, `PushkarChandPlanView`; "the login pv-slacroix" | The writer's term `("pv-slacroix and other logins", "GitHub user names; ...")` is in the full slide f8 but the split function dropped it: it filters terms by whole-phrase match and that phrase never appears in the text. The slides use these names with no meaning. | Fix `_split` so a term is kept if any comma part OR the lead word matches, or add the term by hand to f8a and f8b. |
| f8a: "approved", "created", "open", "closed" for a PR | Missing term (non-blocking) | `approved by dmartin-planview ...`, `still open` | Not explained anywhere on the slide. | Add term, "Not stated in the sources", or drop "approved by". |
| f8a: "storage engine", "fact reader" | Missing term (non-blocking) | `Add the storage engine for the fact store`, `the reader's server side` | "reader" is only partly covered ("reader's server side" Not stated); Fact Reader term from the other slides is not on f8a. | Add T_FACT_READER to f8a. |
| f8b: "API", "UI", "data model", "scaffolding", "feat(PI)" | Missing term (non-blocking) | `feat(PI): initial policy api and ui scaffolding with policy grid` | Titles are quoted with these words and none is explained. | Add one Not-stated term line for them. |
| f8a/f8b: "merged" term | Mild (non-blocking) | `("merged", "Not stated in the sources (comparison, mine: a change accepted into the finished copy)")` | Mixes "Not stated" with an invented meaning, which the brief forbids ("Never invent a meaning"). | "Not stated in the sources" only. |
| f5a: "entities", "tagged", "cross-team" | Missing term (non-blocking) | `insights tagged with the entities they came from` | Not explained. "insight" is marked Not stated but "entities" is not in terms. | Add "entities" to the Not-stated line. |
| f5a, f5b, f6a, f6b, f7: channel names | Missing term (non-blocking) | `#p1-pd-pm-all`, `#2030-policy-engine-pm`, `#team-kitt` | The channel names appear on points and labels with no term line (f1 has #team-kitt only). | Add a term for each channel, Not stated, or "a Slack chat channel". |
| f6a, f6b: "architecture", "Dev", "calendar only" | Missing term (non-blocking) | `the capability that provides it from the architecture`; label `Calendar only` | "architecture" is not in terms; "Calendar only" is not explained (meaning: a calendar event exists but no transcript or chat was found). | Add terms. |
| f5b: "mapping", "flag", "field", "overlap" | Missing term (non-blocking) | `a mapping that Nebula supplies` | Everyday words with a technical sense here; "mapping" not explained. | Add "mapping: Not stated in the sources". |

## Check 4: structure of each content slide

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Question titles | SAME | all seven titles end in "?" | Pass (f5a, f5b, f6a titles are loose fits, see Check 1; non-blocking). | See check 1 |
| Opening line 1-3 sentences, ending "(summary)" | Pass | each context ends "(summary)"; f5b has 2 sentences, f7 and f8a 2 sentences | Pass. | None |
| 3+ points | Pass | f5a 3, f5b 4, f6a 4, f6b 4, f7 3, f8a 3, f8b 4 | Pass. | None |
| Every link a point uses is in `sources` | Pass | scripted: every point link is in its slide's `sources` for all 7 slides | Pass. | None |
| Link targets exist in the source | Pass | scripted: every Slack, Teams chat, GitHub URL string was found in kitt-catch-up.html or a sections file; the three `file:` links (3-teams.md, 2-slack.md, 4-github.md) are local notes that exist | Pass. | None |
| Plain line for each quote with a technical word | Mostly pass | f6a Darren quote ("capability", "architecture") has no plain line; f7 scotty quote none needed | Non-blocking. | Add "In everyday words: ..." for the Darren quote. |

## Check 5: check_part.py

Command: `python3 /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/deck-v2/parts/check_part.py f`
Last line: `SUMMARY section f: 14 slides, 236 trace rows, 0 problems`
Note: the script passing does not catch the six blocking items above (hedges, a wrong date range, a private/public term, dropped login terms, an unstated link); it checks shape, links and fit only.

## What I tried to break

- Compared every sentence on all seven slides against the page section and the matching lines of 2-slack(+gaps), 3-teams(+gaps), 4-github(+gaps): found two dropped hedges (Daniel, Eric), one invented link (10-26 chat), one wrong date range (f6b), one wrong term (f7 private), and the dropped login terms (f8a/f8b).
- Looked for changed speakers: Shawn vs Elijah on 11-09 is applied correctly; Viktor/Elijah is not on my slides; "Chris Hennig" demo vs "video is by Nikita" - the slide does not name the demoer for the Insight Engine, OK.
- Looked for changed dates: all dates on f5-f8 match their sources (10-30, 11-03, 11-09, 10-13, 10-26, 10-28, 11-04, 11-09, 10-14, 10-22, 10-27, 11-05, 11-06, 11-04, 11-09).
- Checked every quote for exact words and truncation: all quotes are word for word from the source (trimmed ends only: Nebula quote, Q&A quote).
- Checked the "later check" corrections (5 replies about retention, Arrow/Enrichment not in the message, 60/65 PRs, 11-02 not re-checked, pv-slacroix not confirmed): applied correctly. The "(Arrow, Enrichment)" detail is not on my slides.
- Checked that the unresolved port 49423 claim is hedged: "not stated in the sources" - correct.
- Checked URLs by script against the page and the section files: all found.
- Rendered the split slides with Python (not the HTML) to see the terms each slide actually gets after `_split`: that is how I found the dropped login term.
- Looked for links between facts the source does not state: found only the 10-26 chat link; the f8a context link (#64 uses #104) and the "neither description names the other" are both stated in 4-github-gaps.md (second pass).
- Not tested: the visual fit of the slides (the script reports 0 problems; I did not open the rendered screens).

## Verdict

FAIL. Blocking: 6 (f5b Daniel hedge; f5b Eric hedge; f6a 10-26 invented link; f6b wrong date range; f7 term "Slack channel" private; f8a/f8b login terms dropped by `_split`). Non-blocking: 11 (f5a title, f5b title, f5b dropped reply half, f5b missing links on two messages, f6a title, f6b AgilePlace wording, f7 context "three channels", f7 "counts against", f8a numbered style, f8b "first policy screens" and "main branch" label, f8b four unlinked dovetail numbers, plus the term-gap group in Check 3 counted once).

Not done: visual check of the rendered slides at both screen sizes; check 2 (skipped by instruction, other checker); the other meeting sections of 3-teams.md (only the 10-26, 10-28, 11-09 chats and the calendar block were read, since only those feed my slides); the 5-docs.md terms were read only by search for the term lines used on my slides.
