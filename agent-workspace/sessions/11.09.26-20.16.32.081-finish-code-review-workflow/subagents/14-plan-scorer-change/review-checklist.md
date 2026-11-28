# Review checklist for "Piece 1b in detail" (written before draft 1, 2026-11-10)
1. Every rule in Jackson's approved reading is in the plan: words floor; must-not-match test from the smoke 2% finding; meaning check against approved fault text; veto only; verdict saved tied to exact inputs and replayed; missing/broken check fails; repeat rule; checker run twice on smoke findings before trusted.
2. Meaning is settled before the final pairing (candidates = word match AND meaning yes).
3. No step needs a Workflow script to read or write files.
4. Every model call names model and effort, Sonnet or Haiku only.
5. Each file is one piece with a test that fails first; functions at most 40 lines.
6. Every pick of the author's is marked (mine); every fact cites a source opened this session; no line-number pointers to changeable files.
7. Cost of every real model run is stated before it runs, from the measured 76,000 tokens per helper.
8. Exit codes stay: 0 pass, 1 fail, 2 unreadable; a missing receipt can never give exit 0.
9. Steps that depend on an unanswered decision stay one line.
