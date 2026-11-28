Verdict: BLOCKING (2 items)

Reviewed: loop.js (W2 folder, 196 lines). Ran test_loop.js (21/21 pass) and a scratch probe (/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/686910ba-7219-4132-ab7f-c0a939d66fde/scratchpad/probe.js) through the practice harness.

Spec compliance:
- Met (checked by reading loop.js): one Haiku/low finder per target (112-123, FINDER line 10); context-file findings dropped and logged (104); non-target and non-integer-line findings to failed (105-106); exact-repeat drop, capitals ignored, group by file+line (126-138); one Sonnet/medium checker per group (172-183); quote vs real line knocks down (152); repeats and knocked left out of findings (160-170); two faults on one line both kept (prompt line 81, verdict handling 149-155); notRun wording "not run: helper limit reached" (9, 90); complete false on notRun or failed (195); maxAgents refused before any call (48-53, 185); result shape matches score_review.py (where.path/where.line/problem).
- Brief self-contradiction: none found that changes an outcome.
- Choices beyond the brief (implementer's report): quote compared after trim (loop.js:142) - lenient, only whitespace; a repeat of a knocked finding goes to failed (167-168), so a legitimate "p2 repeats p1, p1 knocked" run reads complete:false (probe confirmed). Fail-closed, so not blocking, but a fix is to knock the repeat down when its target is knocked.
- Cannot verify from this file: that the real runtime accepts model strings 'haiku'/'sonnet', the extra `prompt`/`phase` options (93), top-level await/return, or the real `parallel` behaviour.

Code quality:
BLOCKING 1. Empty or missing targets pass as a complete, clean run. loop.js:186 `targets: args.targets || []`, 195 `complete = notRun.length===0 && failed.length===0`. Probe: args with no targets, a typo key (`target`), or `targets: []` each returned {"findings":[],...,"complete":true} with zero helper calls. Piece 1 scores empty findings on a known-pass set as PASS, so a mistyped call passes. Fix: after requireCap, throw (zero calls) when targets is not a non-empty array of text, or context is not an array.
BLOCKING 2. A target or context name absent from `files` hides a failure. finderPrompt calls numbered(input.files[name]) (60, 64, 71) with undefined, which throws inside the parallel thunk (113-114), outside call()'s try. Probe: targets ['a.js'], files {} returned complete:true, failed [], no calls. The harness's parallel swallowed the throw (code even guards `r || []` at 122), so the missing file never reaches failed. Same hole for checkers via checkerPrompt (82). Fix: validate up front, before any call, that every target and context name is in files with an array of text lines; throw otherwise.

Non-blocking: the single-run problem text (not in `failed`) "finding on a file that is not a target" also covers a malformed finding (105), a mislabel only.
