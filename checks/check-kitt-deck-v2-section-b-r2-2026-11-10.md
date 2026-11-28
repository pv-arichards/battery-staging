# Check (round 2): deck v2 section b ("2. What KITT is building, explained", 15 points), 2026-11-10

Checker: fresh Sonnet checker. Read in full: CHECKER_BRIEF.md, BRIEF.md (via the brief's rules), section_b.py (re-read after the fixes), section_b-trace.md (101 rows), section 2 of kitt-catch-up.html, the round 1 receipt, 5-docs.md and 1-squire-gaps.md (greps for ADR-0021, PROPOSED, System of record, Governance, write-and-record, Plain meaning).
check_part.py last line: `SUMMARY section b: 5 slides, 101 trace rows, 0 problems`

## Round 1 items: fixed / partly / not fixed
| Round 1 item | Status | Exact quote now on the slide | Why |
|---|---|---|---|
| b4 point 2 "Policy life cycle" held a copy of the shape/results text (blocking) | FIXED | `A policy goes through Draft, In review, Active, Paused and Retired; each change makes a new version. The page's naming rule: use "Policy Engine"; avoid "Rule Engine". (summary)` | Matches source `Draft, In review, Active, Paused, Retired; each change makes a new version.` and `Naming rule on that page: use ... avoid ...`; link L_GOV on the point and in sources. |
| Check 2: source point 11 (life cycle) missing (blocking) | FIXED | same as above | Now on b4. All 15 points are on slides (b1: 1-3, b2: 4-6, b3: 7-9, b4: 10-12, b5: 13-15). |
| b1 ADR / status PROPOSED dropped; trace out of step with slide (non-blocking) | FIXED | b1 terms: `("ADR-0021", "ADR = a written design decision (the catch-up page's wording); this one's status is PROPOSED")` | Source: `ADR-0021 (ADR = a written design decision; wording mine), is still marked PROPOSED` (kitt-catch-up.html section 1) and `ADR-0021 status is PROPOSED.` (5-docs.md). Trace now has rows for both. |
| b5 terms "Pass/Fail, warn-only" quote came from Governance in PI, link missing from b5 sources (non-blocking) | FIXED | b5 `sources`: `[L_S1, L_GOV, L_T1022, L_T1021]`; point 1 `"links": [L_S1, L_GOV]` | L_GOV is in the slide's sources and on the point. |
| b3 point 3 dropped "Plain meaning:" framing (non-blocking) | FIXED | `Its plain meaning, in the page's words: "When something happens or reaches a condition, then take an approved response."` | Framing restored. |
| Check 3: ADR had no entry (non-blocking) | FIXED | see ADR-0021 term above | |
| Check 3: many terms answered only "Not stated in the sources" (non-blocking) | PARTLY | b1: `("platform, capability, derived data, rule engines", "Not stated in the sources")`; b3: `("dependency rows, registered by type, database tables, walkthrough, commit, capability, TBD, enrichment, Teams transcript", "Not stated in the sources")`; b5: `("in-scope, story pages, policy object, evaluation, predefined, version tab, filters, demo, design walkthrough, screens (UI)", "Not stated in the sources")` | The brief allows this form, and "system of record", "governance", "authorization", "initiative/outcome" now carry source meanings. The words are still unexplained; the plain lines now cover the hardest ones in context. Non-blocking. |
| Judgement: quotes folded into point text with no plain line (blocking) | FIXED for every quote listed in round 1 except two small term gaps (see Check 3 below) | b1: `In everyday words: every change is saved in one ordered step, and each customer environment stands on its own.`; `In everyday words: it is not where calculations are kept.`; `In everyday words: it saves changes; rule engines and authorization (the page's "governance") sit on top.` b2: `In everyday words: anyone reading gets information from a copy, never from the main database that takes the changes.`; `In everyday words: replacing them is a later result, to be scheduled by separate decisions.` b3: `In everyday words: it checks information against policies that customers define.` b5: `In everyday words: every initiative (a work item) in scope should link to at least one valid outcome`; `In everyday words: Slice 1's screens end once the result of the check is shown.` | Every quote with a technical word now has a plain line directly after it. |

## Check 1: sentence-by-sentence (new or changed sentences since round 1; all unchanged sentences were matched in round 1 and re-read)
| Item | Verdict | Exact quote (source) | Why | Fix, severity |
|---|---|---|---|---|
| b1 plain "each customer environment stands on its own" | same meaning | `each tenant is standalone` | "standalone" retold as "stands on its own" | none |
| b1 plain "it is not where calculations are kept" | same meaning | `It is not the calculation store.` | | none |
| b1 point 3 "It is the route changes take to be saved" | same meaning | `It’s the write path, not the governance path.` | "write path" retold | none |
| b1 point 3 plain "(the page's "governance") sit on top" | same meaning | `Governance (rule engines, authorization) runs on top of it.` (5-docs.md) | | none |
| b2 plain "replacing them is a later result, to be scheduled by separate decisions" | same meaning | `a downstream consequence, sequenced by separate decisions` | "sequenced" retold as "scheduled"; "downstream" as "later" | none |
| b2 plain "never from the main database that takes the changes" | same meaning | `Reads are never served from the writing (primary) node` | "primary" retold as "main database" | none |
| b3 plain "it checks information against policies that customers define" | same meaning | `evaluates information against customer-defined policies` | | none |
| b3 point 3 "Its plain meaning, in the page's words:" | same meaning | `Plain meaning: "When something happens or reaches a condition, then take an approved response."` (5-docs.md) | | none |
| b4 point 2 (restored life cycle) | same meaning | `Draft, In review, Active, Paused, Retired; each change makes a new version.` | | none |
| b4 context "A team member also said these checks must be repeatable" | same meaning | `it has to be repeatable, deterministic every time.` | speaker Shawn Lacroix named on point 3, 2026-10-21 matches | none |
| b5 plain "every initiative (a work item) in scope should link to at least one valid outcome (the result it should serve)" | same meaning | `Every in-scope initiative should have one or more valid linked outcomes.`; `Initiative / Outcome: work item and the result it should serve` (5-docs.md) | | none |
| b5 plain "the policy only reads information; it changes nothing in the system it reads from" | same meaning | `policy reads only data and it doesn't change anything in the source system.` | | none |
| b5 context "each describe part of it" | no stated link, but only a summary of the three points on the slide | `Slice 1 in the 2026-10-22 demo:` | adds no cause or link | none |

## Check 2: nothing dropped
| Source point | Verdict |
|---|---|
| 1 What it is, 2 What it stores, 3 What it is not | on b1 |
| 4 Meant to replace, 5 Four steps, 6 Where data lives | on b2 |
| 7 Fact Reader/Writer (both links), 8 Related proposal, 9 Policy Engine | on b3 |
| 10 Shape and results, 11 Policy life cycle (now present), 12 Deterministic | on b4 |
| 13, 14, 15 Slice 1 (what, demo, where it stops) | on b5 |

All links of the section are on slides and in each slide's `sources`: ADR-0021 (b1, b2), Nebula plan and 2026-11-04 transcript (b3), ADR-0030 (b3), Governance in PI (b3, b4, b5), 2026-10-21 transcript (b4, b5), S1 - Policies (b5), 2026-10-22 transcript (b5). Missing: none.

## Check 3: words a new hire would still have to look up
| Item | Verdict | Exact quote | Why | Fix, severity |
|---|---|---|---|---|
| "stale" | no term | b4: `missing or stale` | the plain line says "out of date", so the meaning is given in context | optional: none needed, non-blocking |
| "source system" | no term | b5: `in the source system` | plain line says "the system it reads from" | none needed, non-blocking |
| "commit", "capability", "dependency rows" | "Not stated in the sources" | b3 terms | words stay unexplained; the brief allows the "Not stated" form | non-blocking |
| internal file name shown to the reader | odd | b1 terms: `"rule engines and authorization (from the Confluence notes, 5-docs.md)"` | a file name means nothing to a new hire | replace with "from the Confluence notes", non-blocking |

## Check 4: slide shape
All five slides: question title, context of 2-3 sentences ending "(summary)", 3 points, every point's link(s) in the slide's `sources` (verified by listing each point's links against `sources` counts: b1 1, b2 1, b3 4, b4 2, b5 4). Pass.

## Check 5
`python3 .../check_part.py b` -> `SUMMARY section b: 5 slides, 101 trace rows, 0 problems`

## What I tried to break
- Re-matched all 15 source points to slides; the missing point 11 is now present.
- Compared the b4 life-cycle card text to the source word for word; no copy left.
- Looked for a dropped PROPOSED hedge on ADR-0021 and ADR-0030; both are on the slides (b1 terms; b3 point 2 and terms).
- Confirmed the "ADR = a written design decision" wording exists in kitt-catch-up.html (section 1) before accepting it as sourced.
- Checked every plain line for added meaning (e.g. "scheduled" for "sequenced", "main database" for "primary node"); all same meaning.
- Re-checked speakers and dates: Shawn Lacroix 2026-10-21; Bhavin Patel 2026-10-21 and 2026-10-22; 2026-11-04 walkthrough. All match.
- Listed each point's links against `sources`; none missing.
- Remaining weakness found: only non-blocking term gaps and the exposed file name above.

## Result
PASS. Blocking: 0. Non-blocking: 3 (Not-stated terms list, "stale" / "source system" with no term, file name "5-docs.md" on a b1 term). Round 1 items: 8 fixed, 1 partly (Not-stated terms), 0 not fixed.

Not done: None. (Checked against local source files only; the Confluence and Teams pages themselves were not re-opened, so the source files' own accuracy is outside this check.)
