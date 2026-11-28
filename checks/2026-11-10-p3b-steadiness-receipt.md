PASS

# Receipt: stage B steadiness rerun (fresh checker)

Both runs gave the expected verdicts, the files match their journals, the scores match the plan, and the file hashes are unchanged. Two small notes are listed at the bottom; neither stops the run.

Checked this session, by command output:

1. Meaning files vs journals. Each journal (wf_f46dd5be-eda, wf_2560b7f4-3cb) has 4 judge calls started and 4 results. I compared key, verdict and reason, word for word, against steady-run1-meaning.json and steady-run2-meaning.json: the keys are the same set and every verdict and reason matches (all True). Run 2's file was rebuilt from its journal with from_journal.py, so its usage block has no duration; run 1's does.
2. Verdicts, both runs: M2 line 16 same; M3 line 17 same; M3 line 15 same; N2 (2% finding) not_same. Every "second" is null, so no pair needed a second check. No not_sure. Both files say complete true, with notRun and failed empty.
3. Scorer rerun (the exact command from S, run 1 and run 2): FOUND M2, FOUND M3, REPEAT M3, MISSED N2, EXTRA, FAIL, exit=1. Same text as steady-run1-score.txt and steady-run2-score.txt. Both receipts files hold 4 verdicts.
4. `shasum -a 256 -c frozen-shas.txt`: 17 OK, exit 0.
5. Reasons read against the memo (release-plan.md lines 7, 8, 9, 15, 16, 17):
   - M2: right. Line 16 releases to everyone on Friday and line 7 forbids Fridays.
   - M3 line 17: right. Line 17 names Dana only for the full release day; nobody is named for the 10% release.
   - M3 line 15: right. Line 15 names no owner and line 8 requires one.
   - N2: right as not_same. The finding is about the 2% boundary being unclear, which the answer key's not-this text excludes. It does not say error watching is missing. Both runs' reasons agree and do not contradict each other.
6. Field order, read from the tool_use input in each of the 8 agent-*.jsonl files: every answer lists ['verdict', 'reason'], 8 of 8. A thinking block is recorded in 2 of 4 (run 1) and 1 of 4 (run 2). This matches steady-field-order.txt.
7. Tokens: the meaning files say 299,137 and 299,158 for 4 calls each (about 74,790 per call, under the 76,000 planning rate). My own add-up of the usage lines in the 8 transcripts gave 75,051 / 75,030 / 74,922 / 75,048 (run 1) and 75,028 / 74,925 / 74,974 / 75,023 (run 2), which is about 0.3% higher in total than the saved figures. I did not match it to the exact token. Per call it is well below 76,000 by either count.

Notes (not stops):
- The EXTRA finding says Step 5 says "under 2%", but line 16 of the memo says "at or below 2%". The finding misreads the memo. It is the smoke run's old finding and only affects the EXTRA line; the not_same verdict is still right.
- Run 2's meaning file was rebuilt from its journal rather than saved straight from the run result, and it has no duration_ms. The stage B plan text says each result is saved with run id and usage; the id and usage are there.

Not checked: that M/receipts.py wrote "K added, 0 already present"; I only checked the receipts files' contents.
