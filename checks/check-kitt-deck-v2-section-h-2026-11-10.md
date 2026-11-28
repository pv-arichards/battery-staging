# Check: KITT deck v2, section h ("8. Documents to read first"), 2026-11-10

Checker: fresh Sonnet checker. Read-only except this receipt. Last line of `python3 check_part.py h`: `SUMMARY section h: 4 slides, 77 trace rows, 0 problems`.
Source files opened: kitt-catch-up.html (section 8, section 1, section 4), sections/5-docs.md, 5-docs-gaps.md, 4-github.md, 4-github-gaps.md, 3-teams.md, 1-squire-gaps.md, plus BRIEF.md, section_h.py, section_h-trace.md.

## Check 1: sentence by sentence
| Item | Verdict | Exact quote | Why | Fix, blocking? |
|---|---|---|---|---|
| h2 point 1 (Nebula) text + quote + plain | added meaning (dropped hedge) | 5-docs.md: `The Nebula plan marks several KITT dependencies "(inferred)" and says: "Confirm with KITT before starting so we do not build against a moving shape."` | The slide gives the quote but drops that the plan itself marks several KITT dependencies "(inferred)". A new hire reads "what another team needs from KITT" as firm. | Add: "The plan marks several KITT dependencies '(inferred)'." Blocking |
| h2 terms: ADR | no source meaning claimed, but source has one | kitt-catch-up.html s1: `ADR = a written design decision; wording mine` | Slide says "Not stated in the sources" (h1 and h2). The source page states a meaning (marked wording mine). | Set ADR to "a written design decision (the source page's own wording)". Blocking (false "Not stated") |
| h2 terms: gateway | same | 1-squire-gaps.md: `Gateway: Manpreet Kaur calls it "the front door, orchestrator and identity translator" (glossary line, paraphrase)` | Slide says "Not stated in the sources". | Use that meaning, attributed. Non-blocking |
| h3 terms: PR / Framework / Capabilities | same | kitt-catch-up.html s1: `PR (pull request, a proposed code change; wording mine)`; `Framework and Capabilities are back-end code ... the lane labels are marked guesses` | Slide says "Not stated". Also "accepted = merged" is the writer's gloss, not a source meaning. | Use the s1 wording; mark the lane label as a guess. Non-blocking |
| h1 term: PlanviewOne | partly sourced | kitt-catch-up.html s1: `Project 2030 (the PlanviewOne rebuild)` | Source ties the name to the rebuild; "Not stated" is close but PlanviewOne is also the Confluence space. | Keep, or add "named as the rebuild of Project 2030". Non-blocking |
| h3 Josh Bush point | added meaning (small) | 3-teams.md: `the interface for getting the data from the database that we have internally` | "the team's own database" reads "internally" as "the team's". | Say "the database that we have internally". Non-blocking |
| h3 Policy Mgmt point | added meaning (small) | 3-teams.md: `Design showed the policy screens`; `as soon as the evaluation result displays, slice one stop` | "Design" is a team name; a new hire may read it as a verb or noun. "evaluation result" became "result of a check". | "The design team showed"; keep "evaluation result" with a plain line. Non-blocking |
| h4 Eric Totte / Josh Bush / slice-1 points | same meaning | 1-squire-gaps.md: `404 NOT_FOUND ... Likely personal-space page restricted from the connector account (unconfirmed)`; `only index lines exist locally`; `the file itself is NOT on this Mac` | Hedge "unconfirmed" kept. "A later attempt/check" is the writer's time word; sources do not date the attempts. | Say "Squire's research notes record a failed fetch". Non-blocking |
| h1 points 1-4, h1 context | same meaning | kitt-catch-up.html: `the design of the Fact Store (Confluence, status PROPOSED, updated 2026-10-23)`; `should warn and recommend. It should not automatically block work` | Dates, status, hedges kept. | None |
| h2 points 2-3, h3 point 1 | same meaning | 5-docs.md: `Gateway sits in front of KITT reads`; `first work on the fact store and policy; the PR says it is far from complete`; 4-github.md `MERGED 2026-11-06` | Matches, including "draft diagram", "not stated as KITT". | None |

## Check 2: nothing dropped
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| 11 source points | all present | s8 list items 1-11 | 1-4 on h1, 5-7 on h2, 8-10 on h3, 11 (3 items) on h4. | None |
| Links | all present | the 9 s8 URLs | All on slides; two Teams links and PR links match the source byte for byte (checked by grep). | None |
| Extra links | non-blocking | h4 Eric URL | Comes from 5-docs-gaps.md, not s8. Fine. h3 `sources` lists the Squire file and Eric URL, which no h3 point uses. | Remove the two from h3 sources. Non-blocking |

## Check 3: words a new hire would look up
| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| Plain-language gaps | non-blocking | "storage engine", "commit", "read flow", "mapping step", "enrichment", "story pages", "Mgmt", "this Mac", "platform" (inside the Fact Store meaning) | Marked "Not stated in the sources" as the brief allows, but the slide text still uses them bare. | Keep the marks; reword "this Mac" to "the research machine"; drop unused term "Slack" from h4. Non-blocking |

## Check 4: slide shape
| Item | Verdict | Why |
|---|---|---|
| Question titles | pass | h1-h4 all questions |
| Opening line ends "(summary)", 1-3 sentences | pass | all four |
| 3+ points | pass | h1 4, h2 3, h3 3, h4 3 |
| Every point link in `sources` | pass | h1, h2, h3, h4 |

## Check 5
`SUMMARY section h: 4 slides, 77 trace rows, 0 problems`

## What I tried to break
- grep of every trace quote against its named file (all found except wording-mine terms handled above).
- Searched all of sections/*.md and the HTML for each "Not stated" term; found ADR, gateway, PR, repo, Slack, PlanviewOne partly stated.
- Searched for hedges near each quoted fact: "(inferred)" found and missing.
- Compared both Teams URLs and PR URLs byte for byte with the source.
- Checked who said what and dates (2026-11-04, 2026-10-21, 2026-11-06, 2026-11-01, 2026-10-23, 2026-10-16, 2026-10-06 all match).
