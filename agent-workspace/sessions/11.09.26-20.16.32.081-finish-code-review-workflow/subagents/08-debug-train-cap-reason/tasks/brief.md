# Brief: debug the review script's false reason at the helper limit
Asked by Jackson (2026-11-10): "root it out and find skills that will show you how to remedy"; his pick "Both, supermatt's loop as frame (Recommended)" (answers record). Frame: supermatt diagnosing-bugs, with superpowers systematic-debugging inside its cause step.
Bug: when the helper limit (maxAgents) refuses a root or fix call, the result says the helper "returned nothing usable".
Done when (phase 1): one command, already run, goes red on this exact symptom. No change to workflow.js without Jackson's yes (it is a locked train file).

## Phase 1 to 4 results (2026-11-10)
- Loop: `node red_cap_reason.test.js` (this folder). Red 3 of 3 runs: cap 6 gives "no root was found: the investigator returned nothing usable" with no root helper started; cap 7 gives "the fixer returned nothing usable" with no fix helper started. Under a second per run.
- Chain (workflow.js): gate() line 77 refuses at the cap -> call() line 88 returns null (callOnce returns out null) -> callFixer() line 101 returns null -> rootOne() line 635 and fixCause() lines 791-792 treat that null as a helper that answered badly and write "returned nothing usable".
- Hypothesis H1 (ranked first): call()/callOnce() return the same null for "refused at the cap" and "helper gave nothing usable". Prediction: a separate "not run: helper limit reached" result checked in rootOne and fixCause turns the loop green and keeps the existing C10 cap tests green. Other hypotheses checked: the text is written only on those two null paths (grep of the two messages: lines 635, 795, 994), so no other source.
- Fix not applied: workflow.js is a locked train file; needs Jackson's yes, then a reviewed copy and copy-back.
