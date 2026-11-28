# Piece 1b plan: re-review of the Q-a and Q-b edits (2026-11-10)

Scope: only the text changed since backups/minimal-loop-plan.md.before-2026-11-10-piece1b-r3 and ...-qaqb (both diffed against the current plan). Sources: his answers at the end of memory/jackson-answers-record.md; matrix-qa.md and matrix-qb.md in subagents/14-plan-scorer-change. Nothing edited except this receipt.

Result: BLOCKING 1

## Checks
1. Edits match his answers
   - Q-a "Same line also REPEAT" + fix "every REPEAT listed in the proof-run report": flow step 4 REPEAT bullet, 1b-2c tests and the Questions list now say exactly that. Matches. The leftover "EXTRA until Q-a" wording is gone everywhere.
   - Q-b "Second fresh checker (Recommended)": flow step 2, step 4 first bullet, 1b-4 and 1b-5 add a second checker on not_sure. The option's own text is not in the record, only the agent's reading (marked "(mine)": second says same gives credit; not_same or not_sure again gives none; both saved; same run; same cap). The plan attributes those details to "his Q-b". See N-1.
2. Contradictions: none with flow, Piece 3 step 7 ("no rerun without his yes") or the Piece 3 "Superseded" note. Q-b's held-back question stays open for step 7 as the record says.
3. Tests: Q-a covered (1b-2c both lines). Q-b partly covered, see N-2.
4. Cost line: not updated, see B-1.

## Findings
- B-1 BLOCKING: the cost line does not count the possible second checks. The "Cost" section still reads "1b-5: 4 pairs x 2 runs = 8 calls = about 608,000 tokens" and "Proof run, added per set: one call per new candidate pair". But 1b-5 now says "the cost line counts any second checks", which is false. A second check adds one call per not_sure pair, so 1b-5 can reach 16 calls (about 1,216,000 tokens at the plan's 76,000 per call) and each proof-run set can use up to twice its pairs (set 3: about 8 calls, about 608,000). Q-c puts the 608,000 figure to Jackson as the cost before it runs, so he would approve a number that is half the ceiling. Fix: state both figures (expected with no not_sure, and ceiling with every pair doubled), keep maxAgents counting the extra calls (already in 1b-4), and put the ceiling in Q-c.
- N-1 NON-BLOCKING: "his Q-b" is followed by details that come from the agent's reading in the answers record, not from his words. Fix: label them "(reading, mine)" or put the option's full text into the record.
- N-2 NON-BLOCKING: tests for the new Q-b behaviour are thin. 1b-4 covers first not_sure then second same (both saved), second not_sure no credit, and the cap. Missing: second not_same gives no credit; a first same or not_same starts no second call; receipts.py stores both answers and the deciding verdict (1b-3 lists no such test, and step 4's "deciding verdict" depends on that stored shape); a score test that first not_sure then second same gets credit, and second not_same does not (1b-2b says "each bullet of flow step 4" but names no such fixture). Fix: add these four tests to 1b-4, 1b-3 and 1b-2b.
- N-3 NON-BLOCKING: "every REPEAT is listed in the proof-run report" has no step that does it. Piece 3 step 5 saves the score output to a file and step 6's checker reads it, but neither says the report lists REPEATs. Fix: add a line to Piece 3 steps 5 and 6 (or the Effect on Piece 3 section) that the report lists every REPEAT line, and a check by script that the report holds each REPEAT line from the score output.
