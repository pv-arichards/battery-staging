# Adversarial review: Squire refresh status in the new home (2026-11-04)

Verdict: FAIL (no money-costing or crash bug; three false/lost-view defects and one untested leak guard)

Read: backend/site/refreshstatus.js, backend/site/app.js 295-325 and 365-382, frontend/src/home/data/{refreshStatus,refreshClient,useHomeData,types,pages,mapper,freshness}.ts, shell/WidgetContent.tsx, the tests.

## Commands (this turn, in frontend/)
- npx vitest run: 24 files, 400 passed, exit 0
- npx vitest run --coverage: 400 passed, COVEXIT=0; refreshStatus.ts 97.56 stmts / 86.86 branch; useHomeData.ts 95.5 stmts; WidgetContent.tsx 100 stmts / 96.66 branch
- npm run build: built OK, BUILDEXIT=0 (exit shown is of tail, output ends "built in 1.11s")
- Mutations in scratch copy (.../scratchpad/review, node_modules symlinked): M1 remove saveFailure -> caught; M3 drop r.reason -> caught; M4 failure line drops message -> caught; M5 stop 1 s tick -> caught; M2 remove clearInterval cleanup -> SURVIVED (399 pass).
- Probe tests (scratch only) P1-P4 below printed real rendered text.

## Port check
Every string and branch in refreshStatus.ts matches refreshstatus.js (KINDS, MARKS, elapsed, headline/lines per kind, failureLine, nextFailure). Only intended change: gap pointer. Verified: pages.ts:96 has a "Checks and coverage" section on Focals (pages.ts:179), and no "Flags" section exists in src/home. The claim holds.
Tiny drift: `??` replaces `||` (refreshStatus.ts 20-ish: `status.finished ?? null`, `sourceNames[k] ?? k`, `dash.generated ?? status.finished`); an empty-string value behaves differently. Low.

## Findings (most severe first)

1. MEDIUM, false view: a refused/failed start shows an OLD server failure instead of the real reason. WidgetContent.tsx:49-55 (statusForWords). If the server's last status is `failed` from an older run and a click fails to start (403, no token), `server.state === 'failed'` so the reason in `refresh.reason` is dropped. Probe P1: widget says "The refresh stopped with an error: OLD sign-in expired" for a click that failed with "did not start (code 403)". Fix: prefer refresh.reason when refresh.phase is failed and the server's failure is older than the click (or when finished/started predate it).
2. MEDIUM, lost old line: a click-started run that ends `interrupted` shows "Refresh failed / The refresh stopped with an error: The refresh stopped before it finished." (probe P2) because refreshClient.ts maps interrupted to phase failed and statusForWords (line 54) only passes through a server `failed`. Old page showed "Refresh was interrupted" and "It stopped before it finished. Press Refresh to run it again." That line and headline do not appear on screen after a click. Same file line 54 should also pass through server `interrupted`.
3. MEDIUM, old behavior lost: old click failure was fed to nextFailure and remembered until a refresh finishes (app.js:380-381 renders a synthetic failed status). New: a refused start sets only refresh.phase failed; nothing goes to localStorage/lastFailure (useHomeData.ts only stores from onStatus). So the next run does not show "The last refresh failed at ...: did not start". Contract said "failure remembered until a refresh finishes". No test covers it.
4. LOW-MEDIUM, "Finished" vs "Most recent refresh" disagree: after a click run ends, onStatus sets server ok with the new `finished`, but dash is reloaded afterwards (useHomeData.ts load()). Until then, and forever if the reload fails, the widget shows "Finished <new>" beside "Most recent refresh: <old dash.generated>" and "Last refreshed <old>" (probe P4). refreshStatus.ts uses `dash.generated ?? status.finished`; for a just-finished run prefer status.finished.
5. LOW, missing line at click time: old page set started=now at click, so "Started ..." showed at once; new synthetic running (WidgetContent.tsx:52) has started undefined until a poll reports a step (refreshClient.ts:60 passes started only when st.step). Probe P3: only "Still working" and "No step-by-step updates". Fix: set started in runRefresh when it calls onState({phase:'running'}).
6. LOW, `mark` never shown: describeRefresh returns MARKS ("In progress", "Done", ...) but Refresh() in WidgetContent.tsx:61-88 does not render view.mark. Old page showed it as a visible pill (index.html:18, style.css:82). The old test "state is never carried by color alone" passes while the mark is invisible. Also the old aria-announce/aria-busy is gone (aria-live on headline only). Decide with Jackson whether mark is one of "all lines".
7. LOW, duplicate-key risk: WidgetContent.tsx:86 `key={l}`; two identical lines (e.g. two sources mapped to the same name) give a React duplicate-key warning and dropped row.
8. LOW, stale failed state sticks: refresh.phase failed (e.g. "did not report back in time") stays after the run later ends ok, because statusForWords prefers it over a server `ok`. Persists until the next click.
9. TEST GAP: M2 survived. Nothing proves the 1 s interval is cleared on unmount or when the run ends (WidgetContent.tsx:64-68). Code looks correct (cleanup returned), so no confirmed leak, but the guard is unproven. Add a test that unmounts and checks vi.getTimerCount() is 0.
10. TEST NOTE: scratch copy ran 399 pass + 1 skipped vs 400 in repo; not investigated (likely a file I did not copy). Not a defect of the artifact.

## Not found
- Nothing on load costs money: load() only GETs; followRefresh only GETs /status; POST /refresh only inside runRefresh via the button (useHomeData.ts refresh, WidgetContent onClick).
- Old tests were ported, not weakened; the deleted one is the old-page code fingerprint (intended). The gap-pointer test was updated to the new string and asserts the old one is gone.
- Failure persistence key squire.lastRefreshFailure matches old (app.js:295).

## Recheck (adversarial, after the author's fixes)

Verdict: FAIL (one new MEDIUM the change created; all first-review findings otherwise fixed or rightly left)

### Commands (this turn, in frontend/)
- npx vitest run: 24 files, 406 passed, exit 0
- npx vitest run --coverage: 406 passed, COVEXIT=0; refreshStatus.ts 97.56 stmts / 87.87 branch; useHomeData.ts 95.65 / 92.72
- npm run build: built OK, BUILDEXIT=0
- Scratch copy (scratchpad/rc, node_modules symlinked): probe test and mutations M1-M8.

### First-review findings
1. Old failure shown for a refused start: FIXED (data/useHomeData.ts refresh() records the failure via onStatus; test "a refused start shows its own reason..." fails without it, M2 caught).
2. Interrupted shown as failed: FIXED (fromServer + server status wins; test "ends interrupted" exists; not hit by a mutation I ran, but the refreshClient fromServer path is covered by the "followed refresh that fails" test).
3. Click failure not remembered: FIXED (lastFailure assertion in the same test; M2 caught).
4. "Finished <new>" vs "Most recent refresh <old>": RIGHTLY LEFT, only if the reload fails.
5. Missing "Started" at click: FIXED (useHomeData.ts click sets running+started; M1 caught by 3 tests).
6. Mark not shown: FIXED (M6 caught by "the old page mark shows...").
7. Duplicate keys: FIXED (key={i}). No test fails on key={l}: M8 failed 32 tests only because my sed also hit other keys, so it proves nothing. UNTESTED.
8. Stale failed sticks: FIXED (server status now replaces; M3 caught by 5+ tests).
9. Interval leak untested: FIXED (M7 caught by "the once-a-second redraw stops...").

### Remaining findings
1. MEDIUM (new, caused by the change), frontend/src/home/data/useHomeData.ts:56-60 with shell/WidgetContent.tsx:49-52. On the follow-on-open path (page opens while a run is on record as running) the page never records a failure it sees itself. If /status then fails (server stopped) or the 200 polls time out, followRefresh returns failed without fromServer, but load() does not call onStatus. status.server stays {state:'running'}; statusForWords prefers server, so the widget says "Refreshing..." forever and the button stays disabled (view.busy) until a page reload. Probe (scratch, real hook): after the status fetch throws, status = refresh {phase:'failed', reason:'The data server is not running.'}, server {state:'running', started:'r1'}. Before the change the phase would have shown the failure. Same shape as refresh() lines 80-82, which has the fix; load() lacks it. Fix: after followRefresh in load(), `if (end.phase==='failed' && !end.fromServer) onStatus({state:'failed', error:end.reason, finished:new Date().toISOString()})`, plus a test (follow path + unreachable status ends not busy and shows the reason).
2. LOW, test gap: mutation M5 (let an old terminal status that has not started a new run through onStatus in refreshClient.ts followRefresh, the `!sawRunning && st.started === before.started` branch) SURVIVED: 406 pass. The "old status read while waiting never replaces it" test passes with old status polls because the synthetic running is replaced only by a terminal-of-old status in the first poll... in practice the guard is unproven. Fix: a refreshClient.test.ts case asserting onStatus is not called for a poll equal to before.
3. LOW, test gap: M4 (pass the pre-click status to onStatus) is caught only by two HomeApp tests, not by a refreshClient unit test. Acceptable but fragile.
4. LOW, key={i} (WidgetContent.tsx:~86) has no test (see 7 above). Low risk; fix by a test with two identical source lines and a console.error spy.

### Checked, no problem found
- Page opened with an old failed status and no click: shows that failure (old page did the same); a click replaces it with running at once.
- Run started elsewhere while the page idles: nothing polls (no cost); a click gets 409 and follows it; not a regression.
- StrictMode: busy ref blocks a second follower (test "development mode opening the page twice" exists).
- "Last refreshed" (dash.generated) vs words (status.finished) can differ until the reload; same known limit as 4.
- Claims with a test that fails without the code: click-running (M1), failed-record (M2), prefer-server (M3), pre-click not passed (M4, HomeApp tests only), mark (M6), timer cleanup (M7). Without a failing test: old-terminal guard (M5), key={i}.
