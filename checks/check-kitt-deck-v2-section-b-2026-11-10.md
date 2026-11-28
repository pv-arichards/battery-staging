# Check: deck v2 section b ("2. What KITT is building, explained", 15 points), 2026-11-10

Checker: fresh Sonnet checker. Read: CHECKER_BRIEF.md, BRIEF.md, section_b.py, section_b-trace.md, section 2 of kitt-catch-up.html, sections/5-docs.md, 1-squire-gaps.md and greps over sections/. check_part.py last line: `SUMMARY section b: 5 slides, 84 trace rows, 0 problems`.

## Check 1: sentence-by-sentence (points that carry a finding; all other sentences matched their source phrases, same meaning)
| Item | Verdict | Exact quote | Why | Fix, severity |
|---|---|---|---|---|
| b4 point 2 "Policy life cycle" | NO SOURCE (wrong content) | slide text repeats "One generic policy shape: ID, name, type... Pass, Warn, Noncompliant, Conditional and Unknown, and 'The system should not report a false pass...'" ; source is `Draft, In review, Active, Paused, Retired; each change makes a new version. Naming rule on that page: use "Policy Engine"; avoid "Rule Engine".` | The card labelled life cycle holds a copy of the shape/results text. | Replace with the life-cycle stages, new-version rule and naming rule, blocking |
| b1 terms (trace rows) | trace claims sentences not on slide | trace: `ADR = a written design decision; wording mine`, `ADR-0021 status is PROPOSED.` | b1 terms has no ADR entry and the slide never says the page is PROPOSED (1-squire-gaps.md: ADR-0021 status `PROPOSED`). Dropped hedge; trace out of step with slide. | Add ADR term and "status PROPOSED" to b1 context or terms; fix trace, non-blocking |
| b5 terms "Pass/Fail, warn-only" | link not in slide sources | `should warn and recommend. It should not automatically block work` (5-docs.md, Governance in PI) | Quote comes from the Governance in PI page; b5 `sources` lacks it. | Add L_GOV to b5 sources, non-blocking |
| b3 point 3 | minor | source: `Plain meaning: <q>When something happens...</q>` | slide drops "Plain meaning:" framing; the quote is shown as the page's words. Same meaning. | none needed, non-blocking |

## Check 2: nothing dropped (15 source points)
| Source point | Verdict | Why | Fix, severity |
|---|---|---|---|
| 1 What it is | on b1 | ok | none |
| 2 What it stores | on b1 | ok | none |
| 3 What it is not | on b1 | ok | none |
| 4 Meant to replace | on b2 | ok | none |
| 5 Four steps | on b2 | ok | none |
| 6 Where data lives | on b2 | ok | none |
| 7 Fact Reader/Writer | on b3 | ok, both links | none |
| 8 Related proposal | on b3 | ok | none |
| 9 Policy Engine what it is | on b3 | ok | none |
| 10 Shape and results | on b4 | ok | none |
| 11 Policy life cycle | MISSING | stages Draft/In review/Active/Paused/Retired, "each change makes a new version", naming rule "Policy Engine"/"Rule Engine" appear nowhere on any slide | add to b4 point 2 (see check 1), blocking |
| 12 Deterministic | on b4 | ok | none |
| 13-15 Slice 1 | on b5 | ok | none |
All links of the section (ADR-0021, Nebula, 2026-11-04, ADR-0030, Governance in PI, 2026-10-21, S1 - Policies, 2026-10-22) are on slides and in `sources`.

## Check 3: words a new hire would have to look up
| Item | Verdict | Exact quote | Why | Fix, severity |
|---|---|---|---|---|
| Terms marked "Not stated in the sources" used in body text | unexplained | b1: "platform", "capability", "derived data", "write path", "governance"; b2: "primary node", "systems of record"; b3: "commit", "capability", "TBD", "dependency rows"; b5: "in-scope", "story pages", "evaluation" | "Not stated in the sources" tells the reader nothing; the brief allows it, but a new hire still cannot read the sentence. | Where the page itself gives a meaning (e.g. 5-docs.md System of record: `the place treated as the true copy`), use it; keep the rest as allowed, non-blocking |
| ADR | no entry | b1 link name "(ADR-0021)" | never explained on b1 | add term (source: 5-docs/kitt-catch-up wording mine), non-blocking |

## Check 4: slide shape
All five slides: question title, context ending "(summary)", 3 points, every used link is in `sources`. Pass. Exception: b4 point 2 is a duplicate card (see check 1).

## Check 5
`python3 .../check_part.py b` -> `SUMMARY section b: 5 slides, 84 trace rows, 0 problems` (script does not detect the duplicate b4 content or the missing point 11).

## Judgement asked: quotes folded into point text, no "In everyday words" line
Verdict: FAIL against the brief rule "A quote with a technical word gets a plain line". Only b4 point 1 and b5 point 2 keep a plain line. Quotes whose technical words are NOT explained on their slide:
| Slide / quote | Unexplained words | Fix (blocking) |
|---|---|---|
| b1 "each tenant is standalone" | standalone | plain line or term |
| b1 "It is not the calculation store." | calculation store (term says Not stated) | plain line |
| b1 "It’s the write path, not the governance path." | write path, governance (Not stated) | plain line |
| b2 "a downstream consequence, sequenced by separate decisions" | downstream, sequenced (no term at all) | plain line |
| b2 "Reads are never served from the writing (primary) node" | primary node (Not stated) | plain line |
| b3 "evaluates information against customer-defined policies" | evaluates (Not stated) | plain line |
| b4 "false pass ... missing or stale" | stale (no term) | plain line already present, but add "stale" meaning |
| b5 "policy reads only data and it doesn't change anything in the source system" | source system (no term) | plain line present; add term |
| b5 "as soon as the evaluation result displays, slice one stop" | evaluation (Not stated), no plain line | plain line |
| b5 "Every in-scope initiative..." | in-scope (Not stated), no plain line | plain line |
Quotes fully covered by terms: "single write pass", "metadata store plus many tenant-sharded relational data stores", "Emit an absolute-value fact event", "package/outbox/relay", "repeatable, deterministic".

## What I tried to break
- Matched every point of the section against slide text and links; found point 11 missing.
- Compared the b4 card text against the source (found the copy).
- Opened 5-docs.md and greps of all section files for ADR-0021 status, policy life cycle, naming rule, warn-only quote; found PROPOSED hedge not shown.
- Checked every link in the source section against slide `sources`; all present (the three Teams links resolve to three different meetings; 10-21 slide link is shared by two points, as in source).
- Looked for changed speakers/dates: Shawn Lacroix 10-21, Bhavin Patel 10-21 and 10-22 all match.
- Ran check_part.py; it passes despite the defects, so it is not enough.
