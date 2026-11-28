# Brief

Question: How should the scorer (piece 1, score_review.py) stop giving a finding credit for a key item whose fault it does not describe?

Options:
- A. Words only: narrow each key item's required word groups in answer-key.json, and add the real false-credit finding as a test that must not match.
- B. Meaning check only: leave the word groups as they are; for each FOUND pairing, a fresh Sonnet checker reads the key item's description and the one finding and says same fault or not; a set passes only when the scorer and the checker both agree.
- C. Both: narrow the words and add the test (A), and also run the meaning check (B).
A juror may answer "none" with a better framing.

Criteria:
1. Catches false credit like the one observed, and the next one with different wording.
2. The result is the same each time it is run on the same input, and a failure is never hidden.
3. Cost in tokens and build work.
4. Does not make the test easier to pass than the planted mistakes deserve (the loop being scored must not be graded leniently).

Facts (all files readable; SF = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow):
- How matching works: SF/subagents/10-build-answer-key-scorer/score_review.py, function `matches`: a finding fills an item when its file base name and exact whole-number line are on the item's list and its problem text contains (case-insensitive substring) at least one word from each word group. Function `best_pairing` tries every pairing and keeps the one filling most items.
- The key: SF/subagents/10-build-answer-key-scorer/answer-key.json. N2: lines release-plan.md 9 or 16; one word group ["watch", "monitor", "error rate"]. M2: line 16, ["friday"]. M3: lines 15 or 17, ["owner", "online"]. M1: slugify.js 7, ["dash","hyphen"] and ["trim","leading","trailing"]. N1: slugify.test.js 10 or slugify.js 7, ["test"] and ["trim","dash","hyphen"].
- What N2 means (SF/plans/minimal-loop-plan.md, section "Facts gathered", item 3, from the form Jackson answered): "the memo never says to watch errors after Friday's big release, which its rules require."
- The observed false credit (SF/subagents/12-proof-run/smoke-set3-result.json and smoke-set3-score.txt): the finding on release-plan.md line 16, "Step 5 says the error rate must stay under 2% and rule line 9 says above 2% means stop. A rate of exactly 2% is covered by neither, so the rule is ambiguous..." was scored FOUND N2. It describes a boundary ambiguity, not missing error watching after the Friday release; it matched only through the words "error rate".
- The practice file: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests/targets/known-fail-writing/release-plan.md (rule "The error rate is watched for one hour after release; above 2% means stop."; step 5 "If the error rate stays under 2% for one hour, release to everyone on Friday at 09:00.").
- Cost measured on the smoke run: 304,130 helper tokens for 4 helpers, about 76,000 per helper (Workflow usage report, run wf_0770fcc2-bbd).
- Already planned: each proof-run set gets one fresh Sonnet checker receipt (SF/plans/minimal-loop-plan.md, "Piece 3 in detail", step 6; state.md success criterion 1: "each run gets a checker receipt").
- Jackson's earlier rulings (user said): "Exact line only"; "Any extra fails"; "Near-misses are required too".
- Purpose: after the proof run passes, this loop becomes Battery's reviewer (battery-harness AGENTS.md, rule "Plans pass review in three rounds at most", "Bootstrap exception"); the scorer is only used on the three fixed practice sets.

Constraints: helpers run on Sonnet or Haiku only; no git; pieces 1 and 2 were approved by Jackson, so any change to them needs his yes; Workflow scripts cannot read files.
