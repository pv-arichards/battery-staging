# Check (round 2): KITT deck v2, section h ("8. Documents to read first"), 2026-11-10

Checker: fresh Sonnet checker. Read-only except this receipt. Last line of `python3 check_part.py h`: `SUMMARY section h: 4 slides, 84 trace rows, 0 problems`.
Opened: CHECKER_BRIEF.md, BRIEF.md, section_h.py, section_h-trace.md, the round 1 receipt, kitt-catch-up.html (section 8 and section 1), sections/5-docs.md, 1-squire.md, 1-squire-gaps.md, 3-teams.md, 4-github.md.
Script test: every one of the trace's backtick quotes was matched (whitespace/quote-normalised) against the file the trace names: 0 misses.

## A. Round 1 items: fixed / partly / not fixed
| Round 1 item | Status | Exact quote now on the slide | Why |
|---|---|---|---|
| h2 Nebula: dropped "(inferred)" hedge (blocking) | fixed | `The plan marks several KITT dependencies "(inferred)".` | Source 5-docs.md: `The Nebula plan marks several KITT dependencies "(inferred)"`. |
| ADR term said "Not stated" (blocking) | fixed | `("ADR", "a written design decision (the catch-up page's wording)")` (h1, h2) | Source: `ADR = a written design decision; wording mine`. |
| gateway term "Not stated" | fixed | `Manpreet Kaur calls it "the front door, orchestrator and identity translator" (a paraphrase in Squire's glossary notes)` | Matches 1-squire-gaps.md, attributed. |
| h3 PR / Framework / Capabilities terms "Not stated" | partly fixed | `"pull request, a proposed code change (the catch-up page's wording)"`; `"back-end code (Squire's repo list; the page marks these labels as guesses)"`; but `('merged', 'Not stated in the sources (this slide says accepted, in everyday words)')` | PR and lane-label guess now sourced. The body text still says "accepted" where the source says "merged"; "accepted" has no source (writer's gloss, now disclosed in the term). Non-blocking. |
| h1 PlanviewOne term | fixed (kept as allowed) | `what Project 2030 rebuilds ("the PlanviewOne rebuild"); nothing more is stated in the sources` | Matches `Project 2030 (the PlanviewOne rebuild)`. |
| h3 Josh Bush "internally" read as "the team's" | fixed | `the fact reader as just the way to get data out of "the database that we have internally"` | Source wording quoted. Small wording change "interface" to "the way" remains (see B). |
| h3 Policy Mgmt: "Design" and "evaluation result" | partly fixed | `The design team showed the policy screens ...`; `as soon as the evaluation result displays` | "design team" fixed. "evaluation result" is kept word for word but still has no plain line; term says `UI / Mgmt / evaluation result: Not stated in the sources`. Non-blocking. |
| h4 "later attempt/check" time words | fixed | `Squire's research notes record a failed fetch with a "not found" error; the likely cause, a restricted page, is unconfirmed.` | Matches `404 NOT_FOUND` and `(unconfirmed)`; no time word. |
| Extra unused sources on h3 | fixed | h3 `sources` now lists only #104, #64 and the two transcripts | Squire file and Eric URL removed from h3. |
| Plain-language gaps ("this Mac", unused "Slack" term) | partly fixed | `Squire's research notes record that the file is not on the research machine.`; term `research machine ... the source says "this Mac"; which Mac: Not stated` ; no "Slack" term on h4 | Fixed for "this Mac" and "Slack". Bare words such as "storage engine", "commit", "read flow", "mapping step", "enrichment", "story pages" remain on slides, each marked "Not stated in the sources" (allowed by BRIEF). Non-blocking. |

Counts: fixed 7, partly 3, not fixed 0.

## B. New or remaining findings (all non-blocking)
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| h3 "accepted" for "merged" | added word | slide: `Two code changes that were accepted`; source: `merged fact store code` | A word with no source, swapped for the source word. | Say "merged" and keep the term line. |
| h3 Josh Bush "the way" | slight change | source 3-teams.md: `is like just the interface for getting the data from the database that we have internally` | "interface" became "the way". | Say "the interface for getting the data" and give "interface" a term. |
| Stale terms | housekeeping | h1 term `initiative / outcome`; h3 term `enrichment / interface / database` | h1 text has no "initiative" or "outcome". Terms for words not on the slide add noise. | Remove or use the words. |
| h1 Governance point | same meaning | `should give warnings and advice and should not stop work by itself` | Source: `First version only warns` / `should warn and recommend. It should not automatically block work`. | None. |

## C. Nothing dropped
| Item | Verdict | Why |
|---|---|---|
| 11 source points | all present | s8 points 1-4 on h1, 5-7 on h2, 8-10 on h3, 11 (three items) on h4. |
| Links | all present | All nine s8 URLs and the two extra h4 links appear; each point's links are in its slide `sources` (h1 4, h2 3, h3 4, h4 2). |

## D. Slide shape
Question titles on h1-h4: pass. Opening lines end "(summary)", 1-3 sentences: pass. Points: h1 4, h2 3, h3 3, h4 3: pass.

## E. check_part
`SUMMARY section h: 4 slides, 84 trace rows, 0 problems`

## What I tried to break
- Re-ran the quote match for all trace rows against named files (0 misses).
- Checked each of the 10 round 1 items against the current section_h.py text, not the trace.
- Searched 3-teams.md, 4-github.md and 1-squire-gaps.md for the wording behind "internally", "design", "merged", "not found", "this Mac".
- Looked for dropped hedges (draft, proposed, unconfirmed, inferred, far from complete): all present.
- Compared source-section list to slides for missing items or links.

## Result
PASS. Blocking 0, non-blocking 6 (3 partly-fixed items plus the 3 in B beyond the stale-term housekeeping). Not done: I did not re-open the Confluence/GitHub/Teams originals (links need login); checked against the repo's source files only.
