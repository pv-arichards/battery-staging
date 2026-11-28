# Receipt: Squire pieces 1a (no lost cost) and 1c (leftover AI processes), 2026-11-04

## 1a: every Claude call's cost is recorded the moment Claude reports it
- backend/runner.py: _record_spend / peek_spend / take_spend; success and failure both recorded once; no reported cost (timeout, no answer, unreadable, missing, NaN, negative) = unknown, never $0. backend/refresh.py: status.json cost_usd and unknown_cost_calls come from that record, in normal runs, crashes, interrupts and stop requests (SIGTERM handler; second stop ignored; old handler restored).
- stop_all(): a crash or stop ends every Claude call still running in worker threads, counts each as unknown, refuses new calls.
- Review history: round 1 found costs lost in 4 callers (root cause: cost travelled in return values) -> redesigned to record at the source. Round 2 found 3 holes in 1c and 6 in 1a -> fixed. Round 3 found SIGTERM leaving worker calls running, non-object stream lines, missing reset, second SIGTERM, handler not restored, untested program/time guards, ps language, group helpers after leader exit -> fixed test-first.
- Hand mutations: 28 guards removed one at a time; all caught (rounds 1-3), last 7 in workspace run of 2026-11-04 (see tracker).

## 1c: a Claude child left by a crashed refresh is stopped at the next refresh
- _spawn writes pid, program, start time (atomic; kills the child if the record cannot be written). cleanup_stale stops a group only if ps (LC_ALL=C) shows parent 1, the same program and a start within 5 s; then one more SIGKILL to the group.
- Measured 2026-11-04: a real `~/.local/bin/claude -p` shows in `ps -ww` with that full path, alone in its own group.
- Known limits: SIGKILL of refresh.py loses its in-memory cost record (status stays "running"; the server shows "interrupted"); its leftover children run until the next refresh. A per-call record on disk (piece 2, the database file) would close this.

Evidence: backend 136 tests OK; tools 75; page 40; front end 301 + build (before the round-3 fixes; re-run at report time).
STATUS: reviewed three rounds; round 3 fixes not re-read by a fourth reviewer.
