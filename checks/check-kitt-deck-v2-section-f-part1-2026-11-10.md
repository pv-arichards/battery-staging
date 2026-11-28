# Check: KITT deck v2, section f part 1 (slides f1a, f1b, f2, f3a, f3b, f4a, f4b), 2026-11-10

Checker: fresh Sonnet checker, read-only. Source section: "6. Last 30 days: 2026-10-11 to 2026-11-10" (47 points) in kitt-catch-up.html, plus reports/sections/2-slack.md, 2-slack-gaps.md, 3-teams.md, 3-teams-gaps.md, 5-docs.md, 5-docs-gaps.md, 1-squire.md. Slides: parts/section_f.py (as built after the SPLITS step), trace: parts/section_f-trace.md.
Part 2 of section f (f5a to f8b) is another checker's job. "Nothing dropped" (check 2) covers the whole section.

Result: FAIL (3 blocking findings, 13 non-blocking).

## Check 5: script output (run this session)

`python3 .../parts/check_part.py f` last line: `SUMMARY section f: 14 slides, 236 trace rows, 0 problems`

Extra scripts I ran: (a) every quote on my 7 slides found word for word in the source corpus (page text + all section files): all True. (b) every "text"/"plain" field and every opening line I read ends "(summary)" where present: yes. (c) every href in the source section 6 (39 distinct) appears among slide links or sources: none missing.

## Check 1: sentence by sentence (source words, verdict)

Verdict key: SAME = same meaning; ADDED = added meaning; NOSRC = no source.

### f1a (name and first backend work)
| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| Title "...the name and the first backend work?" | ADDED (word "first") | `Shawn Lacroix listed backend to-dos` | Source never says these are the "first" backend work. | Drop "first". Non-blocking |
| Opening line, 3 messages, #team-kitt, 10-22 to 10-26, "How they connect is not stated" | SAME | `#team-kitt (C0BLM0R93QW, private)` ; `2026-10-26` | Dates and channel match; "private Slack chat channel" is marked as the page's own wording. | None |
| Name: "The team settled on the name 'fact store'. Earlier names were 'mutation store' and 'master store'." | SAME | `The team settled on the name "fact store" (earlier "mutation store" / "master store").` | Matches. | None |
| Quote "also, we're calling it the fact store", by Josh Bush 2026-10-22 | SAME | `also, we're calling it the fact store` - jbush ; html "Josh Bush, 2026-10-22" | Matches. | None |
| Branches: "Ryan Niemeyer posted four branches, named Framework, Capabilities, policy-playground and Runtime, that hold the current fact store work." | SAME | `posted the four branches (Framework, Capabilities, policy-playground, Runtime) that hold the current fact store work.` | Matches. | None |
| plain: "Ryan was showing where the current fact store work sits, in four named branches." | SAME | `that hold the current fact store work` | Fine. | None |
| To-dos: "Shawn Lacroix listed backend to-dos: DynamoDB for the store, the reader hitting the database directly, policy APIs as a thin Gateway wrapper, and moving policy evaluation to the new repo." | SAME | `Shawn Lacroix listed backend to-dos: DynamoDB for the store, reader hits DB directly, policy APIs as a thin Gateway wrapper, move policy evaluation to the new repo.` | Matches. | None |
| plain: "the part that reads facts should get them straight from the database and not through gRPC" | SAME | `make the reader hit db directly and not grpc` | "the part that reads facts" is a retelling of "the reader"; gRPC is kept unexplained. | None |

### f1b (Policy Engine, next-week notes, estate id)
| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| Title / opening line | SAME | `#team-kitt` 2026-10-27 to 2026-11-05 | Dates match. | None |
| "Josh Bush described what the Policy Engine is responsible for, and added that it also creates schedules for running the rules." | SAME | `Josh Bush described what the Policy Engine is responsible for.` ; gaps: `Also, creating schedules for running them.` | "them" read as "the rules"; reasonable. | None |
| plain: "the Policy Engine makes the rules and keeps its own copies of the data" | SAME | `creating rules and making sure that we have local copies of the data` | Fine. | None |
| Ryan's notes sentence (fact contracts, snapshot id, policy run columns, eventing, 24 hours) | SAME | `Ryan Niemeyer's end-of-week notes for the next week: review fact contracts (register, write, read, errors), reading at a snapshot id, policy run columns, whether to keep eventing, run policy evaluation every 24 hours.` | Matches. | None |
| plain: "run the policy checks every 24 hours rather than have 'eventing' start a schedule" | SAME (close) | `policy evaluation - just run 24 hours instead of eventing initiating schedule` | "policy evaluation" became "policy checks"; "eventing start a schedule" is a reading of a terse note. Acceptable. | None |
| Estate id sentence (struck-through "tentant", "reportedly") | SAME | gaps: `Real text: "Sounds like ~tentant~ estate id is a no go from architecture". The word "tentant" is struck through.` | Hedge "reportedly"/"sounds like" kept. | None |
| "The earlier summary said the type was 'a maybe', but a later check found that phrase is not in this message. It comes from Ryan Niemeyer's 2026-11-03 notes..." | SAME | gaps: `The earlier "type was a maybe" claim is NOT in this message; it comes from Ryan's 11-03 notes ("estate, type in the identity (wait on architecture meeting on Tuesday)")` | Correction used. | None |
| Dropped detail "(tenant) in the fact identity" from the page bullet | DROPPED DETAIL | html: `architecture reportedly rejected estate id (tenant) in the fact identity` | The slide never says "in the fact identity" or ties estate id to tenant in the text (only in the term). | Add "in the fact identity" to the text. Non-blocking |

### f2 (how many policies)
| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| Title "...meant to have?" | SAME | html section 9: `Slice 1: how many policies` | Fine. | None |
| Opening line: three counts, "The sources do not settle it, and this deck does not either." | SAME | `Disagreements (both shown, none picked)` | Matches. Note: the page's own disagreement row also lists the Confluence page (`one policy, the Outcome Alignment Policy`), which is not on this slide (it is a section 9 source, not a section 6 source). | None |
| Card 1: "Bhavin Patel wrote that Slice 1 has two hardcoded policies: an initiative with no outcome, and an outcome with no initiatives." | SAME | `Slice 1 has two hardcoded policies: initiative with no outcome, outcome with no initiatives.` | Matches. | None |
| plain: "two policies fixed in advance ... one for each direction of the link" | ADDED (meaning of "hardcoded") | gaps: `We have to check both objects other way round, so two policies for two objects.` | "fixed in advance" is a meaning the sources do not give; the slide's own term says `hardcoded: Not stated in the sources`. Contradicts itself. | Either say "hardcoded (meaning not stated in the sources)" in plain, or tie it to the quote "there's no way to create a new one". Non-blocking |
| Card 2: "the team agreed to treat Slice 1 as one outcome-alignment policy for now. Action item: Bhavin to check with Erik Peterson about the other direction." | SAME | `The team agreed to treat slice one as one outcome-alignment policy for now.` ; `Action item (stated): Bhavin to check with Erik Peterson about the other direction.` | Matches. | None |
| Quote "just consider there is only one policy." by Bhavin Patel, Teams, 2026-10-21 | SAME | `Bhavin Patel: "just consider there is only one policy."` | Matches. | None |
| Card 3: "four policy checks ...; checks 3 and 4 are Forecast Cost Variance and Critical Resource Over-allocation." | SAME (number assignment from 1-squire.md) | 2-slack.md: `(adds Forecast Cost Variance, Critical Resource Over-allocation)` ; 1-squire.md: `checks 3 (forecast cost variance) and 4 (critical resource over-allocation)` | Numbering is sourced in 1-squire.md, but the trace cites only 2-slack.md. | Add the 1-squire.md row to the trace. Non-blocking |
| "Elijah Manor disputed that 3 and 4 were ever in Slice 1. Bhavin replied that they were not in Slice 1 and that he added them after the UI walkthrough meeting; Elijah had asked whether they were stretch goals." | SAME | gaps: `You are right 3 and 4 was not in slice 1 / I have added them after UI walkthrough meeting` ; `Are 3 & 4 more stretch goals, if we have bandwidth and that data is available?` | Correct use of the gaps file. But the page bullet says `Bhavin: stretch` and 2-slack.md says `Bhavin said they are stretch`; the gaps file shows it was Elijah who asked. The slide silently corrects this and the trace's "Corrections" list omits it. | Add a line to the trace corrections. Non-blocking |
| Axis "one, two or four" | SAME | html: `Pages disagree on one policy or two` ; `2026-10-28: four checks listed` | Fine. | None |

### f3a (Figma and walkthrough)
| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| Opening line: "dated 2026-10-19 to 2026-10-21 and all concern the design of the policy screens" | ADDED (mild) | `Elijah asked for the Figma comps ahead of the Wednesday policy-management meeting` | "all concern the design of the policy screens" is a link the sources do not state in so many words; also point 1 draws on a 2026-10-22 message, outside "10-19 to 10-21". | Say "Not stated in the sources" for the links, or widen dates to 10-22. Non-blocking |
| Point 1: Elijah asked for comps ahead of the Wednesday meeting; later check: 10-22 "our meeting yesterday" | SAME | gaps: `this POC is from before our meeting yesterday` | Correct. | None |
| Point 2: Kaitlin Noonan published the focused Slice 1 Figma section, "with notes on main screens, evaluations and states" | SAME | `published the focused Slice 1 section in Figma, with notes on main screens, evaluations, and states.` | Matches. | None |
| Point 3: "Design showed the policy screens; most of it is past Slice 1." + Elijah quote | SAME | `Design said most of it is beyond the first slice.` ; `Right, because it's hard-coded, there's no way to create a new one.` | Matches. plain "because the policy is fixed in advance" has the same "hardcoded" meaning issue as f2. | See f2 plain fix. Non-blocking |

### f3b (decision and demo)
| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| Title "What was decided after the walkthrough..." | ADDED (timing) | `Decision (stated): new versions, notify-when-complete, and create-policy are past slice one.` | That decision was made in the walkthrough meeting, not after it. | "What was decided at the walkthrough and the weekly meeting..." Non-blocking |
| Opening line: weekly meeting planned the next morning's demo; on 10-22 Bhavin showed screens at the weekly demo | SAME (link from dates) | `Demo plan for the next morning's PI weekly demo` ; `Bhavin showed the policy screens built by the KITT dev team` | The step "next morning's demo (said on 10-21) = the 10-22 Weekly Demo" is date arithmetic, not stated by a source. | Mark that link "(dates only)" or accept. Non-blocking |
| Decision / action items / open point sentence | SAME | `design to build a slice-one-only version plus a "future vision" section; Bhavin to try another policy example against a generic results grid; "Last synced" button to be removed.` ; `Open point (stated): policy IDs shown as prefixed text. ... Not settled.` | Hedge "not settled" kept. | None |
| Quote "No, this is not in the slice one." by Bhavin Patel | SAME | `Bhavin: "No, this is not in the slice one."` | Matches. | None |
| "In the weekly PM and KITT meeting the team decided to show what exists now at the next morning's PI demo; Bhavin records it and talks over it." | SAME | `Decision (stated): show what exists now; Bhavin records it and talks over it.` | Matches. | None |
| Quote "You show this and then you show the real thing later..." by Josh Bush | SAME | `Josh Bush on pacing: "You show this and then..."` | Matches. | None |
| "Bhavin showed the policy screens at the Portfolio Intelligence (2030) Weekly Demo." + unattributed thanks quote | SAME | `Portfolio Intelligence (2030) Weekly Demo` ; `Quote: "just a big thanks to Kit Dev team and the UI team..."` (no speaker) | Honest "speaker not named". | None |

### f4a (other teams and the Fact Store)
| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| Title "...first asked about or saw the Fact Store in October and early November?" | ADDED ("first") | `Another 2030 team (Aurora, Outcome management) says it depends on the fact store` | Sources do not say Aurora or Enrichment were the first to ask. Only the 11-04 demo is said to be "the first time". | Drop "first". Non-blocking |
| Aurora: "says it depends on the fact store and asked when it could read and write. The words are Viktor Gustafsson's, pasted by Elijah. Elijah added that some of the team could meet after the PI Weekly Demo" | SAME | `says it depends on the fact store and asked when it could read and write.` ; gaps: `Maybe some of us can sync after the PI Weekly Demo to discuss that` | Matches ("some of us" retold as "some of the team"). | None |
| Enrichment: "At the PI Weekly Demo, where KITT was not a presenter, the Enrichment team said it would meet KITT about the fact reader and policy governance." | SAME | `Sudheera Ravichettu said the enrichment team will meet KITT about the fact reader and policy governance.` | Matches. | None |
| KITT introduced: Ryan Niemeyer + quote | SAME | `Our team (KITT) is building the fact (mutation) store and policy functionality.` | Matches. | None |
| First demo: "Elijah Manor wrote that this was the first time...", Arrow/Enrichment now "unverified" | SAME | gaps: `The "(Arrow, Enrichment)" detail in 2-slack.md is NOT in this message and has no thread. Unverified` | Correction used, hedge kept. | None |

### f4b (Factreader contract discussion, Matrix demo)
| Item | Verdict | Exact quote (source) | Why | Fix |
|---|---|---|---|---|
| Opening line: 10-29 demo promised a meeting; the 11-04 discussion "is that meeting" | SAME | 3-teams.md: `That meeting is the 2026-11-04 Factreader contract discussion below.` | Sourced (3-teams.md). It does not say how the third point (Matrix demo) connects. | Add "How the Matrix demo connects is not stated in the sources." Non-blocking |
| "Josh Bush and Shawn Lacroix walked the Enrichment team through the fact reader." | SAME | `Josh and Shawn walked the enrichment team through the fact reader.` | Matches. | None |
| **"Josh's position was that KITT does not need enrichment from them at the moment, and that policies run on a 24-hour cadence."** | **ADDED (changed speaker)** | 3-teams.md: `Decision/position (stated): Josh Bush: "I don't think that we need enrichment from you at the moment." Policy evaluation runs on a schedule now: "policies are only being evaluated on a 24-hour cadence".` ; html: `Position: I don't think ... (Josh Bush); policies run on a 24-hour cadence.` | Only the "need enrichment" line is attributed to Josh. The 24-hour line has no named speaker in either source; the slide gives it to Josh. The trace row for this sentence cites only the cadence phrase and shows no speaker. | Split: "Josh Bush said ... The notes also record that policies run on a 24-hour cadence (speaker not named)." **Blocking** |
| Quote "I don't think that we need enrichment from you at the moment." | SAME | same | Matches. | None |
| "The plan described is a REST module per capability that the gateway loads. Dhiraj Kumar said the Matrix team owns ...; Josh said it was unsettled." | SAME | `the plan is a REST module per capability that the gateway loads; Dhiraj Kumar said Matrix owns the REST API, MCP tool and identity translation for initiatives; Josh said it was unsettled.` | Matches. | None |
| "Action items: the Enrichment team to talk to Daniel 'tomorrow', and another meeting once KITT knows what policy data needs enrichment." | SAME (detail dropped) | 3-teams.md: `enrichment team to talk to Daniel (architect) "tomorrow" and report back` | Drops "(architect)" and "report back"; "Daniel" is never explained anywhere on the slide. | Add a term: Daniel, "an architect, per the Teams notes". Non-blocking |
| Matrix demo sentence + "The notes do not say whether KITT people attended." | SAME | `Matrix gateway demo of a generic create/read/update/delete API calling the fact reader and writer` ; `PI Weekly Demo (attendee list not checked)` | Matches. | None |
| plain: "Priyanka explained why the Matrix team began with the first of two routes." | ADDED (mild) | `Quote: "So that's the reason why we wanted to go ahead with path 1 to start with." (Priyanka Ghosh).` | The sources never say Priyanka is on the Matrix team, nor that "we" = Matrix. | "Priyanka Ghosh explained why 'we' went with path 1 first (who 'we' is is not stated)". Non-blocking |

## Check 2: nothing dropped (whole section f, 47 points)

Method: listed every bullet and table row of section 6 (9 #team-kitt, 1 arch, 6 pm, 2 ux, 1 cat-key, 5 p1-pd-pm-all, 1 scotty, 14 Teams rows incl. calendar, 7 GitHub), matched each to a slide point, and compared all 39 distinct links against slide links and sources.

| Item | Verdict | Quote | Why | Fix |
|---|---|---|---|---|
| All 47 points have a slide point (slide points total 47) | PASS | n/a | f1a/f1b (6), f2 (3 for 4 source items), f3a/b (6), f4a/b (7), f5a/b (7), f6a/b (8), f7 (3), f8a/b (7). Slack arch, cat-key, scotty on f7; AgilePlace and weekly call on f6. | None |
| All source links present | PASS | n/a | Script: 0 of 39 distinct section-6 links missing. | None |
| PRs #10499, #10513, #10533, #10535 | LINK NOT AVAILABLE | `https://github.com/pv-platforma/dovetail/pull/10443 (same pattern for the other numbers)` | Source gives one link and a "same pattern" note; slide f8b links only #10443 and lists the others as text. This is Part 2 territory. | Optional: build the other four links by the same pattern. Non-blocking |
| Page's "stretch" attribution (`Bhavin: stretch`) | Not dropped, replaced by gaps text | see f2 | Not a missing item, but a silent correction. | See f2 fix |

No missing items found.

## Check 3: words a new hire would have to look up

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| f3b: "PI demo" | UNEXPLAINED ON SLIDE | `at the next morning's PI demo` | The term PI Weekly Demo is defined in section_f.py (T_PI) but the SPLITS filter dropped it from f3b: the terms printed for f3b are only Slice 1, future vision, UI/policy ID. The only expansion on the slide is "Portfolio Intelligence (2030) Weekly Demo" in point 3, which never says PI = that. | Keep T_PI in f3b terms. **Blocking** (rule: every team word gets its meaning on that slide) |
| f1b: "#team-kitt" | UNEXPLAINED ON f1b | `These three messages from #team-kitt are dated ...` | f1a explains it inline; f1b (opening line) does not and its term was dropped by the filter. | Add the "private Slack chat channel" wording or the term to f1b. (Grouped with the blocking item below) |
| f3b: "Last synced", "notify-when-complete", "create-policy", "prefixed text", "versions", "policy example" | UNEXPLAINED | `"Last synced" button to be removed` | The "Last synced button" term was dropped by the filter; the others have no term at all. | Add as `Not stated in the sources`. (Grouped below) |
| f4b: "Daniel" | UNEXPLAINED | `talk to Daniel "tomorrow"` | See check 1. | Add term. Non-blocking |
| f1a/f1b/f2/f4: "KITT", "Slack", "Teams", "PM", "backend", "database", "APIs", "wrapper", "demo" | UNEXPLAINED | e.g. `PM and KITT meeting` | "PM" is defined on f5a but not on f2/f3b/f4 slides that use "weekly PM and KITT meeting". "KITT" is not defined on these slides (may be defined in Part 1). | Add PM and KITT terms where used; add "backend"/"API"/"database" as "Not stated" or everyday wording. Non-blocking |
| f1a terms "policy-playground, Runtime: Not stated in the sources" | WRONG | html: `ps-p0/policy-playground (front end), ps-p0/Planview.Runtime ... The lane labels are marked guesses.` | The page does list both as KITT repos (policy-playground labelled front end, a marked guess). | Replace with "named as a KITT repo on Squire's list; policy-playground labelled front end (a guess)". Non-blocking |
| f4b: "24-hour cadence" term | OK | `evaluated every 24 hours or on demand` | Meaning drawn from a different meeting (10-22 demo) and flagged. | None |

Rule: for the blocking item B3 the fix list is: restore all dropped-but-used terms in each split slide. Cause: `_split` in section_f.py keeps a term only if the term's literal name (or a comma part) is a substring of point text/label/quote/plain/by; it ignores the opening line and any differently-spelled use ("PI demo" vs "PI Weekly Demo"; "hard-coded" vs "hardcoded"; "Last synced" vs "Last synced button").

## Check 4: structure per content slide

| Slide | Question title | Opening line 1-3 sentences, ends "(summary)" | 3+ points | Every point link in `sources` | Verdict |
|---|---|---|---|---|---|
| f1a | yes | 2 sentences, yes | 3 | yes | OK |
| f1b | yes | 2, yes | 3 | yes | OK |
| f2 | yes | 2, yes | 3 | yes (4 links) | OK |
| f3a | yes | 2, yes | 3 | yes (5 links) | OK |
| f3b | yes | 1, yes | 3 | yes | OK |
| f4a | yes | 2, yes | 4 | yes | OK |
| f4b | yes | 1, yes | 3 | yes | OK |

Other rule checks:
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| "A quote with a technical word gets a `plain` line" | FAIL on 7 quotes | f2 card 3 `In Slice 1 we have following Policies checks:` ; f3a pt2 `I've created the focused section for slice 1` ; f3b pt1 `No, this is not in the slice one.` ; f3b pt3 `...Kit Dev team and the UI team...` ; f4a pt1 `we have a very clear dependency on Fact Store.` ; f4a pt2 `we will have a meeting with Elijah and team for fact reader` ; f4b pt1 `I don't think that we need enrichment from you at the moment.` | These quotes carry technical or team words (Slice 1, UI, dependency, fact reader, enrichment) and have no "In everyday words" line. Also "Kit Dev team" vs "KITT" is not reconciled. | Add plain lines (they may say "meaning not stated in the sources" for enrichment). **Blocking** |
| Style choice | NOTE | styles used: numbered-process, four-column-process, comparison | Dated rows would suit `vertical-timeline` per the brief; the split code picks numbered-process whenever it is not a comparison. | Confirm with the spec; not a content error. Non-blocking |

## What I tried to break

- Looked up every quote on my 7 slides in the full corpus by script: all found, none altered.
- Traced each slide sentence to 3-teams.md and 2-slack(-gaps).md; found the changed-speaker case (f4b cadence) by reading the 3-teams.md sentence order against the html's "Position:" line.
- Checked every hedge: "reportedly", "unverified", "not settled", "(attendee list not checked)", "proposed in chat" all survived on my slides.
- Checked dates: 2026-10-19 (Mon), 10-21 (Wed), 10-22 (Thu), 11-04 (Wed). Consistent with "Wednesday policy-management meeting" and "our meeting yesterday".
- Compared what the page's own disagreement row says against f2: f2 omits the Confluence "one policy" side (belongs to section 9), and does not claim to be complete.
- Looked for dropped links with a script (39 of 39 present), and for links used on a point but missing from `sources` (none).
- Rebuilt the SPLITS output and diffed term lists against the pre-split slides: found the dropped-term bug (PI, #team-kitt, Last synced).
- Read all of 3-teams-gaps.md for anything that overturns f3a to f4b: nothing contradicts them; the "11-04 share with another team = Factreader meeting" is marked ⁱⁿᶠ there, and f4a does not assert it.

## Not done

- I did not open any live Slack, Teams or Confluence page; all checks are against the saved section files and the page text (those files themselves are only as good as their authors' reads).
- I did not check slides f5a to f8b sentence by sentence (the other checker's part), only their points and links for check 2.
- I did not render the slides to check fit; I relied on check_part.py's 0 problems.
- I did not verify the 5-docs.md term meanings against the live Confluence pages, only against the saved text.
