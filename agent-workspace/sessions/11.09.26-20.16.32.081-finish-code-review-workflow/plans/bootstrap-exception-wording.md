# Draft: exception to "Plans pass review in three rounds at most" (not in AGENTS.md; waits for Jackson's yes)

Proposed place: one paragraph at the end of that rule in /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md.

Proposed text:

> **Bootstrap exception.** While the review train cannot finish a run, the minimal review loop is built without train review: instead, its plan, code and tests are checked by one fresh Sonnet reviewer, who leaves a receipt in checks/, and then by Jackson's own read of the receipt and the file before the next piece starts. This covers that one build only. It ends when the loop passes its proof run: 3 practice sets run side by side; it finds every planted mistake and near-miss on the exact line, raises no false alarm on the correct set, and each run gets a checker receipt (state.md success criterion 1). From then on, the minimal loop is the reviewer this rule names, and this paragraph is removed. (Jackson, 2026-11-10: "Bootstrap on planted mistakes (Recommended)".)

Sources: the rule's own words, AGENTS.md "Plans pass review in three rounds at most"; the proof run text, state.md success criterion 1 ("The trial passes"); his pick, the answers record (newest entry).
Reviewer: his pick "Sonnet reviewer plus your read (Recommended)" (2026-11-10). Open: his yes to put this exact paragraph into AGENTS.md.
