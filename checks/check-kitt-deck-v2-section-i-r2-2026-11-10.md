# Check (round 2): KITT deck v2, section i (9. Gaps and disagreements), 2026-11-10

Checker: fresh Sonnet checker. Files read: CHECKER_BRIEF.md, BRIEF.md, round 1 receipt, section_i.py (full), section_i-trace.md (grepped), 5-docs.md, 3-teams-gaps.md, glossary draft (grepped), kitt-catch-up.html (grepped).
check_part.py last line: `SUMMARY section i: 11 slides, 166 trace rows, 0 problems`

## Round 1 items

| Round 1 item | Status | Exact quote now on the slide / in the source | Why |
|---|---|---|---|
| 1. ADR-0033 conflict (blocking) | FIXED | i11 card 2: `Squire's glossary draft says it opened ADR-0033 in full; the Confluence research notes say it was not opened. Not reconciled.` Sources: glossary draft line 11 `Sources opened in full with Glean read_document this session: G1, G2, ADR-0030, ADR-0033, ...`; 5-docs.md `ADR-0033, ADR-0034: governance/identity neighbours; not opened` | Both sides shown. Glossary draft link is in the card's links and i11 sources. |
| 2. 11-02 hedge on i9 Teams (blocking) | FIXED | i9 Teams card: `KITT Chat 11-02 did not appear in it and was not re-checked.` Source 3-teams-gaps.md: `did not appear in this listing ... I did not re-check it.` | Same meaning. |
| 3. "gives a fix for each" overclaim (blocking) | FIXED | i11 context: `gives a fix for two of the three`. i8, i9, i10 keep "each with a fix"; I checked every card on those slides has a "Fix:" (i8 3, i9 GitHub/Teams/Slack 3, i10 3). | Glean card has none, and the slide now says two of three. |
| 4. i11 context "could not find or did not read" (non-blocking) | FIXED | `These are three things that are unapproved, unread or unverified.` | Matches the cards. |
| 5. i2 card 3 "not set up by users" (non-blocking) | FIXED | `two policies built into the code` and plain line `two checks built into the code` | Added phrase removed. Residual (non-blocking): term `hardcoded` still says "Not stated in the sources" while the slide retells it as "built into the code"; the retelling is not marked as ours. Fix: mark it "(our retelling)" or keep the quote word with its term. |
| 6. i4 "design page ADR-0030" (non-blocking) | FIXED | `ADR-0030 (a written design decision)` | Added meaning removed. |
| 7. "Teams" unexplained (non-blocking) | NOT FIXED (left as allowed) | `Slack, Teams: Not stated in the sources` | No source defines it; rules allow this. Fix: ask Jackson whether his own wording may be added and marked "wording mine". |
| 8. Lumen, Kafka, SSO, DMs, HLD/LLD, Matrix, Glean, SharePoint not explained (non-blocking) | NOT FIXED (left as allowed) | each `Not stated in the sources` | Same rule. |
| 9. Opening lines repeated on i1, i2, i4 to i7 (note) | PARTLY | i1, i2, i4, i5, i6, i7 contexts are now each worded for their slide (e.g. `A Slack message says the team calls it the Fact Store, while ...`) | Not word for word any more. No false link. |

## New-text checks (round 2)

| Item | Verdict | Quote | Why |
|---|---|---|---|
| i9 Slack later sentence | same meaning | `A later file shows the threads were read afterwards; Josh, Darren and DMs are still not checked.` | Matches 2-slack-gaps.md per round 1. |
| i11 Ledger term | ok, not re-opened | `append-only record of decisions (Cerebro team)` | Was in round 1 scope as passing; I did not re-verify the source wording this round. |
| Structure | pass | all 11 titles end "?", all open with "(summary)", all 3 points, 0 problems | check_part.py |
| Nothing dropped | pass | 19 source points present (unchanged from round 1) | |

## What I tried to break

- Re-grepped "0033" in the glossary draft and 5-docs.md and compared to the slide wording.
- Re-read 3-teams-gaps.md for the 11-02 sentence and compared word for word.
- Counted "Fix:" on every card of i8, i9, i10 against the "each with a fix" claim.
- Looked for added meaning in the new i11 and i9 sentences.
- Checked the trace file has rows for the new sentences (lines 166, 167, 170, 175).

## Result

PASS. Blocking: 0. Non-blocking open: 3 (hardcoded term vs plain line; Teams unexplained; other look-up words marked "Not stated").

Not done: did not render slides to view layout (relied on check_part.py fit result); did not re-open every private linked file beyond greps; did not re-verify the Ledger term source.
