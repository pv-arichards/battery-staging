# Check: MVP hooks (check_named_skills.py on UserPromptSubmit, check_commands_run.py on Stop)
Date 2026-11-02. Reviewer: fresh Sonnet helper, read-only. Source: hooks-build/research/source/hooks.md. claude --version 2.1.314 (desktop app 2.1.309); onFailure needs 2.1.295 (hooks.md:447).

Verdict: SAFE TO INSTALL. Blocking findings: none. Minor: 4 (below).

Evidence
- Unit tests: `python3 -I -m unittest discover -s .../battery-harness/tools` and the same under /usr/bin/python3 (3.9.6): 24 tests OK both.
- print calls: only the block JSON, the allow JSON, and `--text` / `--transcript` hand modes (check_named_skills.py:228-240, check_commands_run.py:145-154). Failure paths print one block JSON and return 0 (check_named_skills.py:234-238, check_commands_run.py:148-152). No exit 2 (hooks.md:798).
- Diff of settings.json vs proposed: exactly two added hook groups.
- Run as `bash -c "<command>"` with sample stdin: allow = empty stdout; missing skill = one block JSON; garbage stdin = block JSON, exit 0; Stop missing script = fallback JSON `{"decision":"block","reason":"check_commands_run.py did not run"}` (valid per json.tool), exit 0; missing transcript = block JSON. UPS missing script = exit 2 + stderr, which onFailure block turns into a blocked prompt (hooks.md:949).
- Works with PATH=/usr/bin:/bin (python3 found).
- Timing: UPS naming /handoff /supermatt:handoff, cold: 2.6-3.3 s (timeout 20). Stop on the 34 MB, 8797-line live transcript: 0.32 s (timeout 60).
- Blocked prompt keeps his text: hooks.md:1549 (default block message ends with the original prompt; applies to exit 2 too, so timeout/crash via onFailure keeps it).

Findings (minor)
1. Stop hook has no onFailure: a 60 s timeout fails open (hooks.md:784, 879). Run time 0.3 s so unlikely. Fix: add "onFailure":"block" to the Stop entry.
2. UPS reads any `/word` as a skill: "the /api route returns 404" and "/health" block the prompt (tested). Cost: resend. Fix: add an escape (skip `/word` inside inline backticks) or a known-route allow list.
3. Stop check is strict: a block with a `$ ` prompt, a `# comment` line, console output, or several lines run separately blocks (tested). No stop_hook_active check, so it re-blocks until the 8-continuation cap (hooks.md:2746). Fix: strip leading `$ ` and comment lines before matching; or skip when stop_hook_active.
4. Transcript may lag (hooks.md:734) and helper (sidechain) commands are not counted (check_commands_run.py:81): a command run just before the reply, or by a helper, can cause a false block. Cost: one extra turn. Fix: if stop_hook_active, also accept commands found in the subagents/ transcripts; accept lag as known.

Existing Stop hooks: run in parallel (hooks.md:398). stop-verify.sh honors stop_hook_active; the new one does not; independent, no conflict.
