# Receipt: red-team of evidence-first-design.md (draft 1)
Date 2026-11-02. Reviewer: Sonnet, high effort. Read-only except this file. Method: jx-logic-red-teaming-ideas SKILL.md read; its devils-advocate MCP server not used (not available here), so premortem and assumption challenge done by hand. Checked: design file (36 lines), tools/ listing (check_commands_run.py, check_named_skills.py, harvest_his_words.py exist). Not checked: hooks docs claims (design's fetched docs not re-fetched), whether last_assistant_message holds the full reply.

## Fatal
1. Claims and evidence are never bound. Haiku extracts "claims" and matches them to log excerpts; paraphrase, unextracted sentences, and a claim that merely resembles a log entry all pass. Fix: bind at write time. Every factual sentence carries a tag [E#n], [mine], [question] or [unchecked]; a script checks that E#n resolves, that a quoted span is a substring of the raw logged result, and that any file it cites still has the same hash. An untagged factual sentence is a deterministic block, no model.
2. Only the final message is checked. Text between tool calls, Write/Edit content, commit messages and subagent prompts reach Jackson or the record unchecked, and last_assistant_message coverage is unverified (design's own open fact). Fix: read the whole turn from transcript_path; run the same script on Write/Edit/Agent inputs in PreToolUse.
3. Evidence laundering. A log entry proves a tool ran, not that the claim is true. A subagent's report, or the agent's own earlier Write, becomes "evidence". Fix: type entries primary (command output, file bytes) versus secondary (agent reports, own writes); secondary never supports a fact.

## Costly
4. Root cause is asserted, not shown ("writes first" is the agent's own [NV] inference). Rules existed and were broken, so a deeper cause is no binding between prose and evidence plus finish-pressure. Fix 1 is the cure; the rest is plumbing.
5. Mid-turn "checks" are only logging (step 2) and a voluntary draft (step 3). Draft can differ from the final send. Fix: hash the draft; Stop checks the final text, not "what changed".
6. Judge leniency and format: log holds hash or short excerpt, which a judge cannot read. Fix: store full results; require the judge to quote the supporting span, script verifies the span.
7. Staleness: per-session log lets turn-1 evidence cover a turn-20 claim after files changed. Fix: per-turn log plus hash re-check.
8. Fail-closed on UserPromptSubmit: a crashing or timed-out script (30 s) can block or erase Jackson's message. Fix: that hook fails visible (inject a warning), never drops the prompt.
9. False blocks: opinions, recommendations, plans, and "I don't know" get flagged. Fix: tags above exempt [mine]/[unchecked]; but then [mine] becomes the dodge, so cap its use to labelled decisions and list them under Questions.
10. Loops and cost: a block costs a whole model turn; the 8-cap resets on tool calls. The 3-block limit is good. Add a cheap fast path: replies with no factual sentences skip the model call.
11. His-words quote check lags: current-turn messages are not in the harvested file yet. Fix: read the live transcript for quotes.

## Minor
12. Log growth (per-turn files, delete after the turn). 13. Haiku default-model wording: the design cites live docs, fine.

## What holds
PostToolUse logging is deterministic. Script-first, model-second order is right. Counting repeated blocks and ending with a visible failure note fails closed. Sources are cited.
