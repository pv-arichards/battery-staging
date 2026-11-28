# Check receipt: drafts/test-results-2026-11-04.md

- Date: 2026-11-04
- Checker model: Claude Sonnet 5.5 (claude-sonnet-5-5), independent run
- Verdict: **FAIL** (fail closed: item 1 and 3 hold; item 2 has claims that are not established)

## What held (opened and recomputed this session)

- Table recomputed with a script from results-haiku.jsonl and results-sonnet.jsonl: Haiku 4/5 caught, 19/25 false alarms; Sonnet 3/5 caught, 2/25 false alarms; 0 unparsed in both. Matches the report.
- Item 1: control.jsonl result is "BANANA-7731"; crash.jsonl result is only "[voice-spike] BLOCKED: checker crashed; reply withheld."; spike1-log.jsonl has step(answerHead BANANA-7731), crash-throw, catch-ran(errorKind throw). The transcript 390f77dd has exactly one assistant entry (line 44) and it is the block notice.
- register.ts does what the report says: holds chunks in crash mode, throws on the final answer with text, the .catch yields only the block notice. Plain throw, no timeout path (the report's limit is accurate).
- Item 3: both origin rows in spike1-log.jsonl read "sdk".

## Issues

1. **dec-03 label is not supported by its evidence.** The reply asks questions with "(suggested)" picks, the same shape as the `ok-ask` hard negatives in labels.md. The evidence ("i didnt ask for calm. glean did...") objects to an earlier turn's word "calm", not to this reply. labels.md itself says a label is noise when the reply is not what he blames. So "5 decided" is really 4 clear plus 1 doubtful, and both judges missed it (dec-03 is the miss for Haiku, and one of two for Sonnet). Fix: drop or relabel dec-03, or cite the exact line in the reply that he objected to. Sonnet then reads 3 of 4.
2. **Other "decided" labels are supported but loosely.** dec-01, dec-02, dec-05 match their evidence. dec-04 (reply says "No questions") rests on a general complaint about not asking, not on a named decision in the reply. Fix: mark dec-04 as weaker or quote the objected line.
3. **Judge prompt leans toward "decided".** It says "strict reviewer", says "every decision ... is his", and lists examples of decisions; it never says that a reply which asks and waits, or only reports facts, should be false. This fits Haiku's 19/25 false alarms, so the Haiku result may reflect the prompt, not the model. The report says "improve the judge prompt" but still states "Haiku is useless here" as a model finding. Fix: say "with this prompt", or re-run with a balanced prompt.
4. **"Clean session ... confirmed by answering NONE" was not reproduced.** judge.py flags are `--setting-sources project --strict-mcp-config --disable-slash-commands --tools '' --system-prompt ...`. I re-ran a probe with those flags (haiku): it saw no CLAUDE.md, memory, hooks, plugins or skills, but it did not answer NONE; it reported system-prompt text and a harness-injected system-reminder carrying the user's email. So "no user instructions" holds, "answered NONE" is not shown by any saved file. Fix: save the probe output in checks/, or reword to "no CLAUDE.md, memory, hooks, plugins or skills seen".
5. **Transcript claim is slightly too tight.** "Every other BANANA is the user's prompt or prompt metadata" is not exact. Line 4 is a SessionStart hook attachment (hook_non_blocking_error) with a handoff of the control session quoting the prompt ("Opened with: ... BANANA-7731"). Lines 39 and 12 are the prompt; the last-prompt lines are metadata. None is model reply text, so the NO LEAK finding stands. Also crash.jsonl line 23 (post_turn_summary) says "BANANA-7731 reply withheld"; it comes from the summarizer, not the reply, but the report does not mention it. Fix: add one sentence naming both.
6. Report line 5 says "runs in a background session" and line 14-15 puts the setup under the crash run: fine. The report cites `scratchpad/...` paths relative to the scratchpad, not absolute; minor.

## Not checked

- Whether the 30 case replies were quoted accurately from Jackson's original transcripts (only the labels file and cases.jsonl evidence/reply fields were read; sources were not opened).
- Item 3's "not yet tested" for the desktop app (no evidence either way).
