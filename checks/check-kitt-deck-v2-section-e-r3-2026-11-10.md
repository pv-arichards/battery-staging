# Check (round 3, last): KITT deck v2, section e ("5. Progress so far (dated)", 16 points)

Checker: fresh Sonnet checker (medium), 2026-11-10. Read-only except this receipt (scratch scripts in the session scratchpad).
Files read: CHECKER_BRIEF.md, BRIEF.md, section_e.py (now 6 slides, e1-e6), section_e-trace.md, kitt-catch-up.html section 5 and section 9, sections 1-squire, 2-slack, 2-slack-gaps, 3-teams, 3-teams-gaps, 4-github, 4-github-gaps, 5-docs (by read and search), check_part.py, build.py (via render), the round 2 receipt.
Script last line (run this turn): `SUMMARY section e: 6 slides, 105 trace rows, 0 problems`

## Part A: round 2 items, one by one

| R2 item | Status | Exact quote now | Evidence |
|---|---|---|---|
| N1 (blocking). e2 10-21 "Other pages disagree" had no source links | FIXED | e2 point links: `Teams transcript of the weekly PM & KITT meeting, 2026-10-21` and `S1 - Policies page`; both also in e2 `sources` | The Teams URL is the one under the `### 2026-10-21, "Weekly - PM & KITT Dev Team"` heading of 3-teams.md (compared string by string); S1 - Policies page = 5-docs.md `Slice 1 (first build) has one policy`. Script: no "used but not in sources". |
| e7 thin reason not honest (blocking) | FIXED by removal | e6 now: `Four rows dated 11-05 to 11-10.`; no e7 exists | e6 holds 4 points (11-05/06, 11-06, 11-09, 11-10) and has no `thin_reason`. Measured fit: -109px at 2056x1329 for {Nebula, 11-09, 11-10}. |
| 4. e1 label "ADR-0021, the Fact Store design" | FIXED | `'label': 'ADR-0021 (Fact Store)'`, link name `ADR-0021 (Fact Store) page` | Source: `ADR-0021 (Fact Store) dated`. |
| Squire term "Not stated" | FIXED | e4: `('Squire', 'The page says it is built from Squire notes; SQ is the folder /Users/andre.richardson/squire')` | kitt-catch-up.html header: `Built 2026-11-10 from Squire notes` and `SQ = /Users/andre.richardson/squire`. |
| Roles of Shawn Lacroix, Josh Bush, Ryan Niemeyer, Ryan Baumgardner | PARTLY | e4: `'UI, API, stretch, Shawn Lacroix, Josh Bush, Ryan Niemeyer, Ryan Baumgardner', 'Not stated in the sources'` | e4 done. e3 (Ryan Niemeyer, Josh Bush, Shawn Lacroix in text and `by`) and e5 (Ryan Niemeyer, Josh Bush, Shawn Lacroix, Elijah Manor) carry no term for these names. Non-blocking. |
| S1-C, C2 not explained | FIXED | e1 terms: `'PROPOSED, Votes For, Topaz, story pages, S1-C, C2', 'Not stated in the sources'` | |
| e2/e3 reason claimed a "plain-words line" on every row | FIXED | e2/e3: `Each row carries a quote and who said it; a third row would not fit above the footer.` | e2 rows: quote + `by` each; e3 rows: quote + `by` each (checked in section_e.py). |
| e5 margin 17px / wording | FIXED (moot) | e5 is now `{11-01, 11-03, 11-04}`, 3 points, no thin_reason | Measured -16px at 2056x1329, -200px at 3440x1440 (fits, small margin). |
| thin_reason only a hidden attribute, no inventory | FIXED | trace file: `## Thin slides: reasons (Success criterion 2 inventory)` | Inventory exists. But two of its measured numbers are stale or untrue, see Part B. |
| N2 e7 term "merged" not explained | PARTLY (acceptable) | e6 terms: `'merged, primary keys, hardcoded policy, cards, KITT event contract', 'Not stated in the sources'` | Honest "Not stated" line now sits on the slide using the word. I found no everyday-words meaning in 4-github.md. Non-blocking. |
| Optional: Org Structure link in e5 sources for the "Arrow" term | NOT FIXED (optional) | e5 term: `('Arrow', 'A team named on the org page')`; e5 `sources` has no Org Structure link | Source for the term is 1-squire.md `Other teams named on the org page: ... Arrow`. Non-blocking. |

Round 2 counts: 2 blocking, both resolved. Of 8 non-blocking items: 6 fixed, 2 partly (roles; "merged"), 1 optional not done.

## Part B: thin slides (e2, e3, e4 have 2 points each)

Test I ran this turn: I added a third row to each thin slide (copying the real row, links added to `sources`) and measured pixels past the footer with the deck's own `build.render` and `check_part.OVER_JS`. Positive = does not fit. I also built every contiguous window of 3 and 4 rows from rows 10-16..11-10 (13 rows) with the e2 shell, at both sizes, to see whether any grouping gets all slides to 3+.

| Test | 3440x1440 | 2056x1329 |
|---|---|---|
| e2 + 10-22 row (next dated row) | -37 | +115 (does not fit) |
| e3 + 10-27 row (next dated row) | -65 | +147 (does not fit) |
| e4 + 11-01 ADR-0030 row (next dated row) | -200 | **-38 (fits)** |
| e4 + 11-03 row (what round 2 used) | -86 | +151 |
| e3 + 11-01 row (not adjacent) | -170 | +42 |
| e2 + 11-01 row (not adjacent) | -174 | -47 |
| e5 as {11-03, 11-04, 11-05/06} (what e5 becomes if 11-01 moves to e4) | -169 | **+14** |
| e6 as {Nebula, 11-09, 11-10} (what e6 becomes if 11-05/06 moves to e5) | -200 | -109 |
| Windows of 3 from 10-16 to 10-28 (starting 10-16, 10-21, 10-22, 10-26) | | all over (+115, +199, +89, +89) |

| Slide | Recorded reason (exact) | Verdict | Why |
|---|---|---|---|
| e2 | `Each row carries a quote and who said it; a third row would not fit above the footer.` | Honest | Both rows have quote + `by` (true). Next row overflows +115px at 2056x1329. No 3-row window that holds 10-16 fits. Fix: trace says "+89px", measured now +115; update the number (non-blocking). |
| e3 | `Each row carries a quote and who said it; a third row would not fit above the footer.` | Honest | Both rows have quote + `by`. Next row +147px (matches trace). Windows starting 10-22 and 10-26 both over by +89. |
| e4 | `Only two points fall on these dates; with a quote and speaker each, a third row would not fit above the footer.` | **NOT TRUE as written (blocking)** | The next dated row, ADR-0030 (11-01), fits on e4: -38px at 2056x1329, -200px at 3440x1440. Round 2's "+97px" used the 11-03 row, which is not the next row after 10-28 now that 11-01 sits on e5. The reason holds only if a row must also carry a quote and speaker, but the slide says "a third row would not fit", and one does. What does hold: moving 11-01 here leaves e5 with 2 rows, and a third (11-05/06) overflows by +14px. Fix (pick one): (a) move ADR-0030 to e4, then tighten e5 {11-03, 11-04, 11-05/06} by about 14px at 2056x1329 so all slides but e2/e3 reach 3 points (e6 would hold {Nebula, 11-09, 11-10}); or (b) keep the grouping and rewrite the reason with true numbers: "Moving the 11-01 page-update row here would leave 11-03 and 11-04 as the only rows on the next slide; adding 11-05/06 to those overflows by 14px at 2056x1329." Also fix the trace line `(checker measured +97px)`. |

Cross-check: in the best grouping my windows found, rows 10-16..10-26 cannot sit in any 3-row slide, so at least two thin slides are real (e2, e3); only e4 is avoidable.

## Part C: every sentence on the 6 slides (source quote, verdict)

Verdict key: SAME = same meaning; NOTE = same meaning with a non-blocking note.

### e1 "Which pages were dated in July and early October, and what state were they in?"
| Sentence | Source words | Verdict |
|---|---|---|
| context: three Confluence pages 2026-07-09, 2026-07-20, 2026-10-06; relation not stated | 5-docs.md `2026-07-09: ADR-0021 dated`; all three links are innotas.atlassian.net/wiki | SAME |
| ADR-0021: dated 2026-07-09, updated 2026-10-23, author Daniel Rubinstein, PROPOSED, 5 "Votes For" | 5-docs.md `2026-07-09: ADR-0021 dated (author Daniel Rubinstein); last updated 2026-10-23; status PROPOSED, 5 "Votes For".` | SAME |
| ADR-0008: search summary marks `Rejected — 2026-07-20`; page not opened | `marked "Rejected — 2026-07-20" in search summary ... (summary only, page not opened)` | SAME |
| S1 - Policies updated 2026-10-06, IN PROGRESS; story page summaries "NOT STARTED" | `page last updated 2026-10-06, status IN PROGRESS; the Slice 1 policy story pages show "NOT STARTED" in their summaries (dated 2026-10-06)` | SAME |
| S1-C summary "C2 - Policy Evaluation - Bhavin Patel DONE"; "The sources do not settle which is right." | 5-docs.md `Fix: open that page and the story pages to reconcile`; section 9 `Not reconciled.` | SAME |
| terms: ADR, Confluence, policy engine, Slice 1, Fact Store, Bhavin/Elijah roles | `Lead: Elijah Manor. Product manager: Bhavin Patel.`; `The Policy Engine checks information against customer-defined policies.`; `Slice 1 (first build)` | SAME |

### e2 "What was decided on 16 and 21 October?"
| Sentence | Source words | Verdict |
|---|---|---|
| context: two dated Slack posts; relation not stated | `2026-10-16: design team finished...`, `2026-10-21: Bhavin's decision:` | NOTE: the 10-21 row also rests on a Teams transcript and a Confluence page, so "Slack posts" undersells it. |
| title uses "decided"; the 10-16 row is "design finished" | `2026-10-16: design team finished the proposed policy-management design.` | NOTE: a finished design is not a decision. Fix: "What happened on 16 and 21 October?" |
| 10-16: design team finished the proposed policy-management design; quote by Bhavin Patel | 2-slack-gaps.md `Bhavin 10-16 10:36, "all set with the proposed design for policy management"` | SAME |
| 10-21: same day design walkthrough, weekly PM & KITT meeting, Slice 1 Figma section published | kitt-catch-up.html `Same day: design walkthrough, weekly PM & KITT meeting, and the Slice 1 Figma section published.` | SAME |
| "S1 - Policies page and the weekly meeting say one, Bhavin's post says two (see Part 3)" | section 9 `S1 - Policies: one policy, the Outcome Alignment Policy. Teams 2026-10-21: just consider there is only one policy.` / `Bhavin 2026-10-21: 2 Hardcoded policies for the slice 1` | SAME (now sourced) |
| plain line: two policies | 2-slack.md `initiative with no outcome, outcome with no initiatives` | SAME |
| terms KITT, Slice 1, initiative/outcome, PM, Slack channel | `Initiative / Outcome: work item and the result it should serve`; 2-slack.md `#2030-policy-engine-pm (... private)` | SAME |

### e3 "What did the team show and plan on 22 and 26 October?"
| Sentence | Source words | Verdict |
|---|---|---|
| context: weekly demo 10-22, to-do list 10-26 | kitt-catch-up.html `2026-10-26: Shawn Lacroix's back-end to-dos` | SAME |
| 10-22 text (demo screens, name "fact store", four branches hold the work) | `Weekly demo showed the policy screens built by KITT devs; team settled on the name fact store; Ryan Niemeyer posted four branches (Framework, Capabilities, policy-playground, Runtime) holding the work.` | SAME |
| quote `also, we're calling it the fact store` by Josh Bush | 2-slack-gaps.md `jbush 10-22 11:21`; 1-squire.md `Josh 10-22 "also, we're calling it the fact store"` | SAME |
| 10-26 to-dos and quote by Shawn Lacroix | `Shawn Lacroix's back-end to-dos: DynamoDB for the store, reader hits the database directly, policy APIs as a thin gateway wrapper, move policy evaluation to the new repo.`; `slacroix 10-26 10:20` | SAME |
| term: `Four code folders; the first two are back-end code (a guess)` | kitt-catch-up.html `Framework and Capabilities are back-end code ... the lane labels are marked guesses`; the four names appear as repos in 1-squire.md `KITT's five repos` | NOTE (new, non-blocking): the slide calls the same four names "branches" in the text and "code folders" in the term, and the page's term list says "branches ... Not stated". The source links names to repos only in the Squire repo list. Fix: `Four names; Framework, Capabilities, policy-playground and Runtime also appear as repos in Squire's list of KITT's five repos; Framework and Capabilities are back-end (a guess)`. |
| terms DynamoDB, the reader, gateway | `DynamoDB, S3, ElastiCache named as candidates`; `the Gateway sits in front of KITT reads`; `read and write doors to the Fact Store` | SAME |

### e4 "What was opened, and what was argued about, on 27 and 28 October?"
| Sentence | Source words | Verdict |
|---|---|---|
| context: first policy PR 10-27; dispute 10-28; relation not stated | kitt-catch-up.html `2026-10-28: Bhavin listed four Slice 1 checks` | SAME |
| 10-27: Ryan Baumgardner opened the first policy pull request; title "initial API and UI for policies" | `Ryan Baumgardner opened the first policy pull request (` ... `(no quote in the notes)`; 1-squire.md `posted the first pull request, "initial API and UI for policies", 2026-10-27 14:22. (SD/config.local.json:131)` | SAME |
| "The Squire notes give it no quote beyond its title." | `(no quote in the notes)` | NOTE: the source says the notes carried no quote for the file; "beyond its title" is the writer's reading. Fix: "The Squire notes carry no quote for it." Non-blocking. |
| 10-28: four checks (adds Forecast Cost Variance, Critical Resource Over-allocation); Elijah disputed 3 and 4; Bhavin said stretch, added after the UI walkthrough | 2-slack.md `Bhavin posted four policy checks as Slice 1 (adds Forecast Cost Variance, Critical Resource Over-allocation); Elijah disputed that 3 and 4 were ever in Slice 1, Bhavin said they are stretch and he added them after the UI walkthrough.` | SAME |
| terms Squire, pull request, Slice 1, roles | see Part A | SAME |

### e5 "What was written and discussed from 1 to 4 November?"
| Sentence | Source words | Verdict |
|---|---|---|
| context: page update 11-01, notes 11-03, meeting 11-04 | kitt-catch-up.html items | SAME |
| 11-01: ADR-0030 last updated, PROPOSED | `2026-11-01: ADR-0030 last updated, PROPOSED.` | SAME |
| 11-03: Ryan Niemeyer's notes (fact contracts (register, write, read, errors), snapshot id, policy run columns, whether to keep eventing, every 24 hours) | 2-slack.md `review fact contracts (register, write, read, errors), reading at a snapshot id, policy run columns, whether to keep eventing, run policy evaluation every 24 hours.` | SAME |
| 11-04: Josh Bush and Shawn Lacroix walked the enrichment team through the fact reader | 3-teams.md `Josh and Shawn walked the enrichment team through the Fact Store "fact reader"` | SAME |
| "Same day: the first Fact Store demo to another team"; quote by Elijah | `2026-11-04: ... first fact store demo to another team`; 2-slack-gaps.md `yes, this is the first time we have shown the fact store to any other team` | SAME |
| "a summary names Arrow and Enrichment, but the Slack message does not" | 2-slack-gaps.md `The "(Arrow, Enrichment)" detail in 2-slack.md is NOT in this message` | SAME (hedge kept) |
| terms: no term for ADR (used in label and link name), roles of Josh, Shawn, Ryan Niemeyer, Elijah | | NOTE: "ADR" is explained only on e1. Fix: add `('ADR', 'A written design decision (wording mine, in the source page)')` to e5 and the roles line. Non-blocking. |

### e6 "What was merged, planned and updated from 5 to 10 November?"
| Sentence | Source words | Verdict |
|---|---|---|
| context: four rows; "Not stated ... whether the dovetail screens call the Capabilities policy code" | 4-github-gaps.md `Not stated in any body: that the dovetail PI screens call the Capabilities policy code` | SAME |
| #104 (storage engine) and #64 merged 2026-11-06; #64 far from complete (no tests, primary keys not correct, hardcoded policy) | `merged 2026-11-06; PR #64 says it is far from complete (no tests, primary keys not correct, hardcoded policy).`; 4-github.md `#104 ... MERGED 2026-11-06` | SAME |
| Nebula plan: cards "NEW REQUESTS", unassigned, size 0; KITT event contract "may not exist yet" | 5-docs.md `2026-11-06: Nebula plan: all Insight Engine cards "NEW REQUESTS", "unassigned", "size 0"; KITT event contract "may not exist yet".` | SAME |
| 11-09: dovetail #10444 (policy grid) merged; #10531 (toolbar and filter) opened | `2026-11-09: dovetail PR #10444 (policy grid) merged; PR #10531 (toolbar and filter) opened.` | SAME |
| 11-10: Org Structure last updated | `2026-11-10: Org Structure page last updated.` | SAME |
| terms: Nebula "a team named on the Nebula plan page" | 5-docs.md `Nebula (Insight Engine, Ontology Mapping) depends on KITT ... [Nebula plan]`; 2-slack.md `Nebula team demo` | SAME |
| terms: Framework, Capabilities, dovetail "(guesses)"; policy grid etc. | `dovetail is front-end code (... lane labels are marked guesses ...)`; 4-github.md `adds the first toolbar and a working filter` | SAME |

## Check 2: nothing dropped
16 of 16 source points present: e1 3 (ADR-0021, ADR-0008, S1 Policies), e2 2 (10-16, 10-21), e3 2 (10-22, 10-26), e4 2 (10-27, 10-28), e5 3 (11-01, 11-03, 11-04), e6 4 (11-05/06, 11-06, 11-09, 11-10) = 16. Script: no `source link not used`. The extra link (S1-C page) is a correction from 5-docs.md, allowed.

## Check 3: words a new hire would have to look up
Non-blocking: e4 "Forecast Cost Variance", "Critical Resource Over-allocation", "policy checks" have no term (fix: add them to the "Not stated in the sources" line); e5 "ADR" and role names (above); e3 "wrapper", "policy APIs" (API is in the "Not stated" line).

## Check 4: structure
Question titles 6 of 6. Opening line 1-3 sentences ending "(summary)" 6 of 6. Points: e1 3, e5 3, e6 4; e2, e3, e4 have 2 each with a recorded reason (e4's reason is not true). Every point link is in its slide's `sources` (script).

## Other findings
| Item | Verdict | Why | Fix, blocking? |
|---|---|---|---|
| Trace point numbers | wrong labels | Trace rows say `e5 (P4): ADR-0030`, `e6 (P5): Nebula plan`, `e6 (P6): Org Structure`; by the header's own numbering (order of the 16 items) these are P10, P14 and P16; P4, P5, P6 already label the 10-16, 10-21 and 10-22 rows. | Renumber the three rows. Non-blocking |
| Trace inventory numbers | stale | `e2 ... (checker measured +89px)` (now +115 with this shell); `e4 ... (checker measured +97px)` (measured against the 11-03 row, not the next row 11-01, which fits). | Update with the numbers above. Non-blocking (the e4 one is part of the blocking e4 item) |

## What I tried to break
- Re-read all 16 source items against every sentence, with exact quotes from the section files; ran `check_part.py e` (0 problems).
- Compared the three Teams transcript URLs on the slides with 3-teams.md string by string (e2 = 10-21 Weekly PM & KITT, e3 = 10-22 Weekly Demo, e5 = 11-04 Factreader).
- Measured thin slides with the deck's own renderer at both sizes, using the next dated row, a non-adjacent small row, and every contiguous window of 3 and 4 rows, to see whether regrouping removes the thin slides.
- Looked for a hedge dropped on the S1-C conflict, the ADR-0008 summary-only status, "Arrow, Enrichment", "may not exist yet", and "(a guess)" labels: all kept.
- Checked that "Slack channel ... private" is sourced (2-slack.md marks each channel `private`).
- Checked whether the 10-21 quote speakers and the "weekly meeting says one" line are Bhavin Patel's words (3-teams.md: `Bhavin Patel: "just consider there is only one policy."`): yes.
- My own caveat: window tests used e2's title and opening line for the shell, so ±10px differences are possible for other slides; the e4 and e5 numbers above use their own shells.

## Result: FAIL

Counts: 1 blocking (e4 thin reason not true: the 11-01 row fits on e4). Non-blocking: 8 (roles on e3/e5, "merged"/Forecast terms, ADR term on e5, e3 "code folders" wording, e2 title "decided", e4 "no quote beyond its title", trace P-numbers, stale trace numbers). Round 2: 2 of 2 blocking fixed. 16 of 16 points present; script 0 problems; 6 of 6 slides pass fit at 3440x1440 and 2056x1329.

Not done:
- Did not open live Confluence, Slack, Teams or GitHub pages (read-only, no web); checked against the section files, kitt-catch-up.html and the deck code only.
- Did not rewrite any slide, so the +14px for e5 as {11-03, 11-04, 11-05/06} was not tried with tightened wording.
- Fit numbers come from Chromium at the two stated viewport sizes only; I did not test other screen sizes.
- Did not check the deck-v2-spec.md text this round beyond the Success criterion 2 wording quoted in the round 2 receipt (not re-opened).
