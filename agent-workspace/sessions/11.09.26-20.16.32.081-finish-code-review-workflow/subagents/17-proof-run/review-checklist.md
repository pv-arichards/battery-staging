# Review checklist for "Proof run, draft 2" (written before review round 1, 2026-11-10)
1. Every step can run as written: commands, paths, set names, folder W3; nothing needs a Workflow script to read or write files.
2. The pass rule matches state.md success criterion 1 and Jackson's ask: a set passes only on score exit 0 AND loop complete true AND meaning complete true.
3. His limits are used exactly: loop maxAgents 10 per set; meaning maxAgents 2 x the pair count.
4. The scoring step uses --receipts (the 1b gate); the no-pairs path (set 1) works.
5. Each set gets a fresh Sonnet checker receipt; REPEAT lines are listed and script-checked.
6. Cost is stated from measured numbers, unknowns marked with the reason, before anything runs.
7. Every pick of the author's is marked (mine); every fact cites a source; no line-number pointers to changeable files.
8. Open decisions stay one line (meeting line, doubled not_sure rerun).
9. Nothing in draft 2 contradicts "Piece 1b in detail", section "Effect on Piece 3".
Checks run before round 1 (2026-11-10): all 18 named paths exist; set names match answer-key.json; pointer check (one known false alarm); no-pairs path in scratch: receipts.py creates {}, --candidates gives no pairs, scoring set 1 with no findings gives PASS, exit 0.
Added before round 2 (draft 4, 2026-11-10), for his newer answers:
10. Every answer of his is used exactly as recorded in memory/jackson-answers-record.md (trials, conflicts 2-4, meeting line); the two conflict 2 answers are flagged, not silently merged.
11. Stages A to D run in order, each with its stop rule; nothing in A to D or the trials can run before his approval; his option texts for conflicts 3 and 4 are met (set 1 has no reference run; about 9 to 10 verdicts for him; any "wrong" stops).
12. Trial naming (t<N>-) keeps trials from replaying each other's verdicts (receipts are keyed by finding text plus meaning.js version); 9 checker receipts in all.
13. Cost lines add up (check the arithmetic), separate measured from estimated, and state what effort high may change.
