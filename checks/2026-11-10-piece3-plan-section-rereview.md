# Re-review: "Piece 3 in detail" of minimal-loop-plan.md (2026-11-10)

Scope: the fix diff between backups/minimal-loop-plan.md.before-2026-11-10-piece3-fixes and the current plans/minimal-loop-plan.md (diff run this session), plus the new entries at the end of memory/jackson-answers-record.md. No file changed except this receipt.

## Findings

- B1 ADDRESSED. The plan now points to subagents/10-build-answer-key-scorer/fault-descriptions.md. `ls` of that folder shows fault-descriptions.md and no -draft file.
- B2 ADDRESSED. Step 4 now reads "each with a maxAgents not yet decided (mine: open question for Jackson)". The cost bullet reads "for maxAgents 8 per set, a number of mine". No "agreed" remains in the section.
- B3 ADDRESSED. The opening now says "Task text (note: written by the agent as the after-compact prompt; Jackson pasted it as his first message after the compact, 2026-11-10)". The answers record's last entry says the same, with the same quoted words ("...Then plan piece 3, the proof run: ... Give a cost estimate first.").
- NB1 old estimate not flagged as superseded: ADDRESSED. The token bullet now ends "SUPERSEDED by the smoke run: about 76,000 per helper (see 'Smoke run result')".
- NB2 "2.7 times": ADDRESSED. Now "2.7 to 3.8 times". Check: 76,000/27,800 = 2.73 and 76,000/20,000 = 3.8. The measured figure is 304,130 / 4 = 76,032.
- NB3 injection wording: ADDRESSED. Now "about 20,000 tokens, of which 37,909 characters are the injected CLAUDE.md and AGENTS.md instructions". research-notes/review-train-cap-root-2026-11-10.md point 7 has this wording ("Of that, 37,909 characters are the CLAUDE.md and Battery AGENTS.md instructions injected").
- NB4 smoke problems 1 and 2 had no ruling recorded: ADDRESSED. The plan now carries a "Rulings on the smoke run's two problems" line. Problem 2 matches the answers-record entry "Scorer: same item = repeat (Recommended)". Problem 1 matches the record (jury run 2 verdict, 2% flaw fixed, fault descriptions approved, scorer change not approved, the "option C" question unanswered). subagents/13-jury-false-credit/run2-verdict.md has "Verdict: Reframe" and the veto-only meaning check.
- NB5 "3 quotes" wording: ADDRESSED. Now "all 3 Sonnet checkers' quotes matched". The helpers were 1 Haiku finder plus 3 Sonnet checkers, which gives 4 helpers.

## New errors from the fix diff

None found in the changed text. Arithmetic in the changed lines checks out. The 8 and 24 call totals give about 610,000 and about 1,820,000 at 76,000 per call, which is correct.

Observations, not errors:
- The section heading still says "draft 1 ... not yet reviewed". That is true until review ends.
- The plan's quote is lower-case "plan piece 3" and starts mid-sentence; the record's version has "Then plan piece 3". It is a trimmed start, not a change of words.

## New answers-record entries the fixes rely on

- The first-message-after-compact entry marks the text as an agent-written "After" prompt, with "(pasted; ... note)". It supports the B3 fix.
- The "Scorer: same item = repeat (Recommended)" entry is present, with a correction that the scorer change is not yet approved.
- The "Fault text" entry is present, with "M1 and N1,M2,M3,N2" and the approved file path fault-descriptions.md.
- The "Fix the practice file" and "Step 5: at or below 2% (Recommended)" entries are present.
- All entries rest on the exact words quoted in the plan.

Result: all addressed, 0 open.
