# helper-briefs

Purpose of this folder: the exact brief (the written instructions) that the pickup session f8bf541e sent to each helper agent it started on 2026-11-10, so a new helper of the same kind can be started with the same words (a finished helper is never continued); plus open-not-done-items.md, part 2 of the table of open "Not done" items (part 1 is the last section of the handoff S/handoff/HANDOVER-2026-11-10-pickup.md). Each file holds one brief, word for word, under one first line giving the time sent, the model, the effort and the helper's id. The briefs were pulled by script from the session's own record (the transcript file /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/f8bf541e-d670-4ac4-bffa-9bcd9ee20a16.jsonl, every call of the tool named "Agent") ˢʳᶜ. Times: local = UTC minus 5 (the same rule as in the pickup folder's how-sources-were-read.md ˢʳᶜ).

There are 34 briefs. Files 01 to 25 are the 25 helpers the main agent started: all model "sonnet", effort "high" ˢʳᶜ (first line of each file; counted by script: 25 high, 9 medium). Files 26 to 34 are 9 helpers that other helpers started (four by the skills-inventory helper, file 05, and five by the refresh helper, file 20): all model "sonnet", effort "medium" ˢʳᶜ; their briefs were pulled from those two helpers' own records (/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/f8bf541e-d670-4ac4-bffa-9bcd9ee20a16/subagents/agent-<id>.jsonl, every call of the tool named Agent) and the parent is named in each file's first line ˢʳᶜ. The round 2 receipt said all nine came from helper 05; their meta files name the parents: four and five ˢʳᶜ. I searched the 23 briefs of round 1 for words like password, key and token: each hit is an instruction telling the helper not to copy one; no brief holds a real secret ˢʳᶜ. Files 24 to 34 were not searched that way (24 and 25 are the round 2 check and this fix; 26 to 34 are the nine small readers); fix: search them the same way before any is shared outside this Mac.

Short names: S = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions ; P = S/reports/deck-v2/pickup-2026-11-10 ; NOTES = "/Users/andre.richardson/Documents/jackson-richards/research_notes/KITT deck handoff status" ; CHECKS = /Users/andre.richardson/Documents/jackson-richards/checks

Rule for using a file here: a finished helper is never continued. To work an open item, start a NEW helper from the brief for its kind plus the one item, and have it write to a NEW notes file at S/research-notes/open-items-<topic>.md (mine, a placeholder until Jackson answers the handoff's Open Questions 8(c)), never overwriting. When a saved brief is reused, its "Save notes to" line must be replaced with the new path, so a finished notes file is never overwritten. Never run two copies of one helper at once (both would write the same file).

| File | What that helper was for | What it wrote |
|---|---|---|
| 01-read-handoff-plans-tasks.md | Read the old handoff, plans and tasks of the earlier session | NOTES/plans_tasks_handoff.md |
| 02-find-last-messages-and-actions.md | Find the last things said and done in the earlier session | NOTES/last_messages_and_actions.md |
| 03-inspect-deck-build-state.md | Inspect how far the deck was built | NOTES/build_state.md |
| 04-write-final-report.md | Join the three notes above into the pickup report | /Users/andre.richardson/Documents/jackson-richards/reports/KITT deck handoff status.md |
| 05-inventory-fitting-skills.md | List the installed skills that fit finishing the deck | NOTES/skills_inventory.md |
| 06-extract-recorded-mistakes.md | List every mistake agents are recorded as having made for Jackson (25 kinds) | NOTES/recorded_mistakes.md |
| 07-research-long-task-guidance.md | Read Anthropic's pages on long tasks, with saved copies | NOTES/anthropic_long_task_guidance.md, NOTES/sources/ and a record at /Users/andre.richardson/Documents/jackson-richards/workspace/research/2026-11-10-what-does-anthropic-official-guidance-sa/record.md |
| 08-fresh-check-of-finish-plan.md | Separate checker of the finish plan, round 1 (FAIL, 11 blocking) | CHECKS/check-kitt-deck-v2-finish-plan-r1-2026-11-10.md |
| 09-recheck-receipt-section-e.md | Recheck an old failing receipt: section e | P/receipts-recheck/section-e.md |
| 10-recheck-receipt-section-f-part-1.md | Recheck: section f, part 1 | P/receipts-recheck/section-f-part1.md |
| 11-recheck-receipt-section-f-part-2.md | Recheck: section f, part 2 | P/receipts-recheck/section-f-part2.md |
| 12-recheck-receipt-section-g.md | Recheck: section g | P/receipts-recheck/section-g.md |
| 13-recheck-receipt-frame-slides.md | Recheck: the frame slides | P/receipts-recheck/frame.md |
| 14-recheck-receipt-word-list.md | Recheck: the shared word list | P/receipts-recheck/word-list.md |
| 15-recheck-receipt-whole-deck.md | Recheck: the whole-deck receipts | P/receipts-recheck/whole-deck.md |
| 16-map-how-sources-were-read.md | Record how each source was first read and up to when | P/how-sources-were-read.md |
| 17-fresh-check-of-fix-1.md | Separate checker of fix 1, round 1 (FAIL) | CHECKS/check-kitt-deck-v2-pickup-fix1-2026-11-10.md |
| 18-round-2-check-of-fix-1.md | Separate checker of fix 1, round 2 (PASS) | CHECKS/check-kitt-deck-v2-pickup-fix1-r2-2026-11-10.md |
| 19-read-glean-plugin-in-full.md | Read the Glean plugin and every way this Mac reaches Slack, Confluence, Teams and GitHub (finished; the note ends with a "Not done" list) | NOTES/glean_and_sources_on_disk.md |
| 20-map-existing-refresh-machinery.md | Map Squire's existing refresh code and Jackson's repeat-routine skills (finished; the note ends with a "Not done" list) | NOTES/existing_refresh_machinery.md |
| 21-write-handoff-and-compact-prompts.md | Write the first version of the handoff, the compact prompts and the state brief | the three pickup files in S/handoff/ |
| 22-resume-test-of-handoff-round-1.md | Fresh checker tried to resume from the handoff alone (FAIL, 11 blocking) | CHECKS/check-kitt-deck-v2-pickup-handoff-r1-2026-11-10.md |
| 23-fix-handoff-gaps-round-1.md | Fix the 11 blocking and the non-blocking items of that check | the changed files named in its brief |
| 24-resume-test-of-handoff-round-2.md | Fresh checker tried to resume from the fixed handoff alone, round 2 (FAIL, 5 blocking, 14 smaller) | CHECKS/check-kitt-deck-v2-pickup-handoff-r2-2026-11-10.md |
| 25-fix-handoff-gaps-round-2.md | Fix the 5 blocking and the smaller items of the round 2 check (this very fix) | the changed files named in its brief, and files 24 to 34 and open-not-done-items.md here |
| 26-depth2-read-design-skills-plugin-skills.md to 29-depth2-read-browser-and-research-skills.md | Four readers of skill files, started by helper 05 (skills inventory); model sonnet, effort medium | their reports went to helper 05, which folded them into NOTES/skills_inventory.md |
| 30-depth2-read-skills-batch-a.md to 34-depth2-read-skills-batch-d2.md | Five readers of skill files, started by helper 20 (refresh machinery); model sonnet, effort medium | their reports went to helper 20, which folded them into NOTES/existing_refresh_machinery.md |
| open-not-done-items.md | not a brief: part 2 of the table "Every open Not done item" (82 rows with tags) | made by the round 2 fix helper |

The "What it wrote" column comes from each brief's own "save to" line ˢʳᶜ; I did not re-open every output file to confirm its contents; I confirmed with ls that every output file named in items 1 to 22 exists ˢʳᶜ (items 23 and 25 are fixes of the handoff; 24 wrote the receipt, which exists). For items 26 to 34 the "went to helper 05 or 20" statement is my reading of their parent relation ⁱⁿᶠ (reason: I did not open the parents' notes to see how each report was used; fix: open NOTES/skills_inventory.md and NOTES/existing_refresh_machinery.md). The ids of the two research helpers whose notes are open items: refresh-machinery helper a9f66491525c8a415 (file 20), Glean helper a283b41f2b78e7a3e (file 19); both meta files say finished true ˢʳᶜ.
