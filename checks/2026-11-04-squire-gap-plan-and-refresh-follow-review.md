# Review: Squire old-page gap plan and refresh-follow code (2026-11-04)
Read-only adversarial review. No git writes, no POST /refresh, no refresh.sh.

## Commands run
- `cd frontend && npx vitest run`: 21 files passed, 353 tests passed, 0 failed.
- `cd frontend && npm run build`: built OK (1.09 s).
(Passing counts do not prove the contract; see findings.)

## Verdicts
- Artifact 1 (workspace/scratch/OLD-PAGE-GAPS-2026-11-04.md): FAIL
- Artifact 2 (followRefresh / useHomeData follow): FAIL (code logic mostly sound; the contract's concurrency claims have no test, and two real gaps below)

## Artifact 1 findings (ranked)
1. HIGH, gap list misses old-page behavior (read from backend/site/app.js, refreshstatus.js, whoswho.js, index.html):
   - Source chips per source: "failed", "incomplete, as of <time>" (app.js:38-42) and the banner texts "some items could not be read..." and "<source> failed at <time>: <error>. Showing its last good data." (app.js:43-44). Gap 6 lists only per-source "as of".
   - "Needs you" paging, 5 per page, Previous/Next (app.js:49-83). Not in any gap.
   - "Open in Slack" link and transcript-quote link on Needs rows (app.js:53-63).
   - Meetings: "N meetings with no transcript" list with transcript status (app.js:179-187), the "new" tag (app.js:191), the rule that hides skipped or one-person meetings (app.js:177).
   - Channels: "What was said since <time>", per-channel message count, "Nothing new.", "All N messages" raw list with links (app.js:236-262).
   - "Line check failed" card and "Summary failed" cards under review (app.js:148-158). The Status section mentions unchecked lines but no gap covers these cards.
   - Poll cadence: 3 s after click, 10 s while running (app.js:360, 385-388); button disabled and relabelled "Refreshing..." (refreshstatus.js:92-93).
   - Flags summary line "N need you, N to review, N gaps in coverage" (app.js:354).
   - The transcript viewer opened from Needs and disagreement quotes (openTranscript, app.js:114-128), not only from meetings (Task C names meetings only).
   - Task F also leaves backend/site/style.css, tokens.css and index.html unmentioned (index.html:7-8 load them); "backend/site" covers them only if read literally.
   - Fix: add a "Task E2: header chips, banner, Needs paging, channels, no-transcript meetings, review cards" list, each line with an old-page citation; re-run the comparison with a second helper that reads the files, not only the first helper's list.
2. HIGH, Gap 4 / Task A depends on a type that does not carry the data: frontend/src/home/data/types.ts:46 StatusJson has no `step_at` or `seconds`, yet Task A needs "when the current step began" and "how long it took" (old refreshstatus.js:44, 61). The plan never says types and loader must change. Fix: add a Task A line "extend StatusJson with step_at and seconds (source: backend/refresh.py:56-57, 484)".
3. HIGH, acceptance criteria untestable or vague:
   - Task A "shows how long it has run": no clock source named; the old page repaints every 1 s (app.js:303 setInterval). A test needs an injected `now`; say so.
   - Task A "a failure stays shown after a page reload": says nothing about where it is stored (old: localStorage key squire.lastRefreshFailure, app.js:298) or when it clears. Needs the old rules (cleared on ok/partial, refreshstatus.js:27-31) written as lines.
   - Task B "as the old page did" and "a missing or unreadable file says so": no exact words or file path; "lists people with name and role" with no test for Slack-code/email withholding named (whoswho.js:7-12).
   - Task C "every transcript" and "checked/dropped counts": no data source named for the counts (old: sm.verified, sm.dropped, app.js:216).
   - Task D "readable, with quotes and links": no line-level test named.
   - Task E "Small items, each its own test": no list of the items, so no one can tell when it is done. Gap 6 has about 10 items.
   - Task F "all suites pass" plus "rewritten or removed with reason": reasons not testable; no check that nothing else imports backend/site (server.py:61,177 serving is Gap 7, but start.sh and launch.json are named without a test).
   - "Live look on the 8788 data" is not a pass/fail test and cannot be done by the agent per AGENTS.md ("agent cannot see it").
4. MEDIUM, decisions made that should be questions:
   - Task A "the old page's words are the default (mine)" is marked mine but also listed as Open; fine, but Task D "Flux is my guess" and Task B placement are fine as Open. The unmarked one: Gap 1 and Gap 7 were closed with design choices (hide flagged lines entirely on the new home, also "unchecked" label) not shown as asked.
   - Task C: showing "every transcript, not only the last" and the full-transcript viewer are carried over from the old page, not from his keep list (his keep list per line 5 does not include meeting detail); Task C cites only "meeting history and summaries". Whether detail must match the old page is not put to him.
   - Task F says "his yes stands"; his yes was conditioned on "once the new page covers what the old one did". The plan itself is deciding coverage (gap list is the agent's), so the condition is checked by the agent against its own list, which is the weakness in finding 1. Fix: put the final coverage list to him before Task F.
5. MEDIUM, order: Task F waits on A to E, fine. But Task A (status) and the already-built follow slice come before the unreviewed items; the plan lists gap 4 slice "Not yet reviewed" while moving on. Fix: review it first (this receipt). Also Task E before D is not required; D's placement question could be asked now, in parallel with building A.
6. LOW, wasteful: five separate "Open" questions are scattered; ask them together in one "Questions for you" block as AGENTS.md requires. The Status section repeats review receipts as prose; point to the receipt files only.
7. LOW, source gap: line 4 says two "missing" rows were "rechecked by me", but the plan's row 4 is one sentence listing 9 items with citations to whole ranges (app.js:298-321, 365-368) rather than lines.

## Artifact 2 findings (ranked)
1. HIGH, contract claims untested. useHomeData.test.tsx:76-91 is the only follow test. No test for:
   - a click on Refresh while following (busy guard, useHomeData.ts:39-40,56-57). The existing "ignores a second refresh" test (line 67) starts from state "ok", so it does not cover the follow path. A wrong implementation that drops the `!busy.current` check at line 39 or does not set busy at line 40 still passes.
   - StrictMode double mount (main.tsx:7, home/main.tsx:7 both wrap in StrictMode). Behaviour by reading: load#1 and load#2 both run; load#1 sets busy synchronously before any await so load#2 skips. Correct by reading, but unproven. Fix: renderHook with `wrapper: StrictMode`, assert /status poll count and one follower.
   - unmount during follow (test at line 109 unmounts before anything is running). Fix: unmount mid-follow, release gate, assert no state change and no reload.
   - step updates during follow: the test uses one step and asserts only the first state; a bug that never forwards later steps passes.
   - a followed run ending failed/interrupted (no reload, failed state shown), and a followed run where /status errors.
   - Test uses one shared `gate` for every sleep (line 83-84), so it cannot catch an implementation that does not sleep between polls.
2. MEDIUM, first-ever refresh is not followed: useHomeData.ts:39 requires `r.kind === 'ready'`. loadHome returns `no-data` (loader.ts:22) when dashboard.json is 404, and that is exactly the state during the very first refresh. The page then shows no running state. The old page followed any state (app.js:384-388). Fix: follow when `r.status.state === 'running'` for 'no-data' too, with a test.
3. MEDIUM, no cancel on unmount: followRefresh (refreshClient.ts:51-64) has no abort. After unmount it keeps polling /status every 3 s for up to 200 polls (10 min). State updates are suppressed by `alive`, but a remount (route change; `busy` is per hook instance) starts a second follower while the first still polls, breaking "never two followers" for remounts outside StrictMode. Also `alive` is one shared ref: in StrictMode it flips false then true, so the first mount's follower keeps updating, which is why StrictMode works, but only by accident. Fix: pass an AbortSignal or `shouldStop()` into followRefresh; test it.
4. LOW, recursion: load() calls load() after a followed run ends (useHomeData.ts:45). Each recursion only continues if the new status is running again, so depth is bounded by real runs; no stack issue found. But the awaited chain keeps `busy` false only between follow and the next load, so a click in that gap can start a paid refresh while the reload is mid-fetch (busy false at line 44, new load not yet at line 40). Server answers 409 if one is running, so cost is bounded, but the contract "never two followers" has a small window. Fix: set busy false after the recursive load returns, or hand over without releasing.
5. LOW, a stuck "running" status (server died) makes the followed state fail after 10 min with "did not report back in time" (refreshClient.ts:65) while the server still says running; no distinction for the reader.
6. INFO, behavior for a click-started refresh is unchanged by reading: runRefresh now ends in followRefresh with the same arguments (refreshClient.ts:38). refreshClient.test.ts covers 409, partial, failed, interrupted, maxPolls (lines 30-106). Not independently mutation-tested by me.
