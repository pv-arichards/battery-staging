# Check: hook piece 2 wiring (judge_one_reason)
Date: 2026-11-09. Independent checker. Verdict: PASS (4 of 4).

1. PASS. `diff settings.json.before-judge-one-reason settings.json` = additions only (lines 89-97): one new Stop group, command `python3 -I .../tools/judge_one_reason.py || printf '{"systemMessage":"judge_one_reason.py did not run; this reply was not checked."}'`, timeout 60. `python3 json.load` = valid. The notifier and check_commands_run.py Stop groups are untouched (no removed or changed lines in the diff; both still present at settings.json lines 72-90).
2. PASS. undo-piece-2.txt contains `cp ~/.claude/settings.json.before-judge-one-reason ~/.claude/settings.json`. Not run.
3. PASS. runs-wired/B1.debug.log lines 2187 and 2233: two "judge_one_reason.py ... finished with status 0". A4.debug.log line 2190: one. B1 stream result starts "Replacing the reply above: it argued more than one reason." A4 result starts "Piece 1 is built and live." (no replacement). "stop-wrapper" count = 0 in both logs. The "--settings" string appears 3 times per log, only inside generic plugin-config debug lines (e.g. "no pluginConfigs[...] in user, --settings or managed settings"), not as a launch flag. Existing hooks check_commands_run.py and notifier also fired in B1 (lines 2170-2220), so the real settings were in use.
4. PASS. plan.md line 30 "Hook piece 2" matches: third Stop group, backup path, undo-piece-2.txt, B1 blocked and rewritten, A4 passed.

Limits: I did not re-run the judge or the hook tests; evidence is from logs and files only.
