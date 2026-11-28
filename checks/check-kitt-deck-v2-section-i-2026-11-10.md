# Check: KITT deck v2, section i (9. Gaps and disagreements), 2026-11-10

Checker: fresh Sonnet checker. Files read: CHECKER_BRIEF.md, BRIEF.md, section_i.py, section_i-trace.md, source section 9 in kitt-catch-up.html, sections/1-squire.md, 1-squire-gaps.md, 2-slack.md, 2-slack-gaps.md, 3-teams.md, 3-teams-gaps.md, 5-docs.md, and the glossary draft (grepped).
check_part.py last line: `SUMMARY section i: 11 slides, 148 trace rows, 0 problems`

## Check 1: sentences vs source

| Item | Verdict | Exact quote | Why | Fix, blocking? |
|---|---|---|---|---|
| i11 card 2, "Left unread: ... ADR-0033 ..." | conflict not shown | glossary draft line 11: `Sources opened in full with Glean read_document this session: G1, G2, ADR-0030, ADR-0033, ...`; 5-docs.md: `ADR-0019 ... ADR-0033, ADR-0034: ... not opened` | The glossary draft (rows 58, 79, 80) uses ADR-0033 as read; the Confluence notes say unread. Slide shows only "unread". This is a real disagreement left out of a section about disagreements. | Add to the card: "Squire's glossary draft says it opened ADR-0033 in full; the Confluence research notes say it was not opened. Not reconciled." Add the glossary-draft link to i11 sources (already there). BLOCKING |
| i9 Teams card, later sentence | hedge dropped | 3-teams-gaps.md: `The 11-02 "KITT Chat" named in 3-teams.md did not appear in this listing ... I did not re-check it.` | Slide keeps the 11-02 KITT Chat in the "no transcripts" list, then says the later file still found none for "10-26 and 11-09" and says nothing about 11-02. Reader cannot tell the 11-02 meeting was not re-checked and did not appear in the fuller calendar listing. | Add: "The 11-02 KITT Chat did not appear in that fuller listing and was not re-checked." BLOCKING |
| i8, i9, i10, i11 context | added meaning | `Gaps (shown as gaps, not filled)`; Glean item: `unverified, not used as fact.` (no Fix) | "gives a fix for each" is false: the Glean digest item has no Fix in the source. | Say "gives a fix for most" or drop the clause on i11. BLOCKING (small) |
| i11 context | same words, wrong fit | `things it could not find or did not read` | Cards are "unapproved" and "unverified", not only unread. | Reword i11 context: "things that are unapproved, unread or unverified". Non-blocking |
| i2 card 3 plain line | added meaning | `2 Hardcoded policies for the slice 1` | "not set up by users" is not in the source; term "hardcoded" is also marked "Not stated" so the two disagree. | Use "built into the code" only, or mark the line as a guess. Non-blocking |
| i4 card 1 "design page ADR-0030" | minor added meaning | `ADR-0030 "describes a system that does not exist yet"` | Source does not call ADR-0030 a "design page"; follows from ADR = written design decision. | Say "ADR-0030 (a written design decision)". Non-blocking |
| i4 card 2 label/text | same meaning | `merged 2026-11-06 (storage engine)`; `describe the fact reader and write path` | OK. | none |
| i1, i3, i5, i6, i7, i8, i9 (other cards) | same meaning | traced; sampled quotes found in kitt-catch-up.html | Hedges kept: "(unconfirmed)", "(summary)", "pages read", "unverified". Dates and speakers match (Bhavin 10-21, Elijah 10-21, you 10-22). | none |
| i2 card 2 speaker "Bhavin Patel" | same meaning | 1-squire-gaps.md: `Quote: "just consider there is only one policy." (Bhavin Patel ...` | Source html does not name the speaker; the section file does. Trace names it. | none |
| i9 Slack card later sentence | same meaning | 2-slack-gaps.md lines 64, 103: Insight Engine threads read (6 and 7 replies) | OK. | none |

## Check 2: nothing dropped

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| 7 table rows | all present | Team list, Slice 1 policies, Fact Store built, store data, Unit of Work, Slice 1 status, Mutation vs Fact | i1, i2, i4, i5, i6, i3, i7 | none |
| 12 list items | all present | mission, KITT page, UoW, authors, to-dos, GitHub, Teams, Slack, glossary draft, not read in Squire, unread pages, Glean digest | i8 (3), i10 (3), i9 (3), i11 (3) | none |
| Links | all present | every href in section 9 plus glossary draft, ASKS-VERBATIM, source map, glean-review file | in `sources` | none |

## Check 3: words a new hire would look up

| Item | Verdict | Quote | Why | Fix, blocking? |
|---|---|---|---|---|
| "Teams" (look-up word c) | weak | `Slack, Teams: Not stated in the sources (the catch-up page names them as places it searched)` | Honest, but does not say what Teams is. No source says "Microsoft Teams" (grep found none). | Keep "Not stated" or ask Jackson whether wording of his own may be added and marked "wording mine". Non-blocking |
| "merged (accepted into the shared code)" (look-up word c) | acceptable | `accepted into the shared code (our retelling; the sources do not define the word)` | Retelling is flagged as ours in the terms and the inline gloss. Sound. | none |
| Lumen, Kafka, SSO, DMs, HLD/LLD, Matrix, Glean, SharePoint | not explained | each marked "Not stated in the sources" | Allowed by the rules; still look-ups. | Non-blocking |
| i2 plain for "hardcoded" vs term "Not stated" | inconsistent | see Check 1 | | Non-blocking |

## Check 4: structure

| Item | Verdict | Why |
|---|---|---|
| Question titles | pass | all 11 end "?" |
| Opening line ends "(summary)" | pass | all 11 |
| 3+ points | pass | all 11 have 3 |
| Links in `sources` | pass | check_part reports 0 problems |
| Opening lines repeated word for word on i1, i2, i4, i5, i6, i7 | note | They say how points connect ("both shown, none picked"); no false link. Non-blocking |

## Check 5: script

`SUMMARY section i: 11 slides, 148 trace rows, 0 problems`

## Items the writer left open

- (a) ADR-0033: NOT shown honestly. Slide i11 says only "unread". Glossary draft line 11 says opened in full, and rows 58, 79, 80 use it. See Check 1, blocking.
- (b) i9 Teams card: the 11-02 hedge is NOT on the slide. See Check 1, blocking.
- (c) "merged" is fine as glossed. "Teams" is honest but unexplained; non-blocking.

## What I tried to break

- Searched all section files for every date, name and quote on i2, i4, i6, i9 (found Bhavin speaker, Insight Engine reads, 11-02 hedge).
- Counted source items: 7 rows + 12 list items = 19, matches "19 points".
- Grepped "0033" across the glossary draft, 5-docs.md and the page: found the conflict.
- Compared "gives a fix for each" to each gap item: Glean item has none.
- Tried relative file links (squire/ASKS-VERBATIM.md, pv-arichards paths): resolve from S.
- Looked for Ledger HLD vs SDK/LLD conflict: not a conflict (different pages).

## Result

FAIL. Blocking: 3 (ADR-0033 conflict, 11-02 hedge, "fix for each" overclaim). Non-blocking: 6.

Not done: did not re-open every private file linked on slides beyond grep checks; did not render slides to view layout (relied on check_part.py fit result).
