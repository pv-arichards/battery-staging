# Review: Squire old-page gap plan draft 2 and refresh-follow code (2026-11-04)
Adversarial, read-only (mutations ran in a scratch copy of frontend/, never in the repo). No git writes, no POST /refresh, no refresh.sh.

## Commands run
- `cd frontend && npx vitest run`: 21 files passed, 362 tests passed, 0 failed.
- `cd frontend && npm run build`: built OK (1.16 s).
- `npx vitest run --coverage` (scratch copy): all tests pass but exit fails: "Coverage for branches (89.1%) does not meet src/home/shell/*.tsx threshold (90%) for WidgetPage.tsx".
- Mutation runs (scratch copy, 16 mutations): results under Artifact 2.

## Verdicts
- Artifact 1 (workspace/scratch/OLD-PAGE-GAPS-2026-11-04.md): FAIL
- Artifact 2 (followRefresh / useHomeData follow): FAIL (narrowly: code is sound; two claims have no failing test, one is a weak assertion)

## Draft-1 findings: handled?
- Missing items: PARTLY. Rows 10-13, 16-19, 22, 25-26 added; still missing items below (A1-A8).
- StatusJson type change: HANDLED (Task A names step_at, seconds, finished; refresh.py:56-57, 483-484, 536-537 verified).
- Vague acceptance: PARTLY. Task A is now concrete but wrong in one place and incomplete (A1, A2); Tasks B, D, E still lean on "the old page's words" with no strings (A9).
- Decisions as questions: PARTLY (A3, A4, A6).
- Order and questions in one place: PARTLY (A7).
- Task F scope: PARTLY (A5).

## Artifact 1 findings (ranked)
1. HIGH, Task A asserts words the old page does not use. Rows 5 and Task A write "Refresh complete (with warnings)"; the old page says "Refresh complete, with warnings" (refreshstatus.js:47) and its mark is "Done, with warnings" (refreshstatus.js:7). The plan also says "Words: the old page's". A test written from the plan fails against the stated source. Fix: copy the strings by script from refreshstatus.js.
2. HIGH, Task A "done when" leaves out rows it claims. No line for row 2 (button label "Refreshing…", refreshstatus.js:77-78), row 7 (interrupted: "It stopped before it finished. Press Refresh to run it again."; never-run: "Not refreshed yet / Press Refresh to collect your data", refreshstatus.js:67-75), finished box's failed/incomplete source lines and coverage-gap line (refreshstatus.js:51-58), "No successful refresh is recorded" (refreshstatus.js:33), the remembered-failure line shown in the running and never-run boxes (refreshstatus.js:45, 74). Rows 2, 7 and half of 5 have no test line, so "done" cannot be tested.
3. HIGH, conflict with the client's earlier words and spec not surfaced. spec.md:414, 561-563 (A94-A96): the refresh control shows start, run time, finish and failure reason; the step name does NOT show; failure adds "try Refresh again". His keep list (his-words-all.md:4446-4456) says "visible current refresh step"; his words at his-words-all.md:9755-9756 say "Refresh shows its step, start, run time, finish and reason" and "Advisory doesn't get the page of its own. The home screen is its page." The plan defaults to the old page's words and does not show him these three that disagree. The AGENTS.md rule "Use his earlier answer ... if conflicting, show both" applies. Question 2 (where) is partly answered by his-words-all.md:9755-9760 (home screen / Advisory), yet is asked again with a default.
4. HIGH, Task E asserts the old page's words for rows the client has since changed, unasked. Row 16 "already replied" note: he said answered requests "Sink to bottom" (WidgetPage.tsx:92) and mapper.ts:44 deliberately builds only the "did not ask" half; row 12 summary sentence vs per-widget counts and Advisory's three lines (his-words-all.md:9755); row 22 vs the One-on-ones section (pages.ts:150). The plan never asks "carry over or drop?" per row, though the contract allows him to drop. Fix: one question listing rows 11, 12, 16, 22 with both versions.
5. HIGH, Task F "done when" is not a script test and misses real references. The grep covers only md/py/json and ends "finds only history notes" (a judgment). Live references I found by grep: code comments citing deleted app.js lines in frontend/src/home/data/mapper.ts (lines 53, 99 and others), freshness.ts, refreshClient.ts:2,47, shell/WidgetPage.tsx (comment citing app.js:233), data/README.md; tests backend/tests/test_serve_home.py:113-115 and test_stage3.py:73,86; README.md, AGENTS.md, backend/AGENTS.md; docs/adr/0039, 0043; docs/history. AGENTS.md says line references are re-pointed by hand. Fix: a script that greps every text file except docs/history and docs/adr and expects zero hits; list the .ts/.tsx comment re-points as a task.
6. MEDIUM, Task 0 facts are stale. Plan lists Feedback.tsx:23, WidgetContent.tsx, WidgetPage.tsx:102/107/162, HomeApp.tsx:56-57/96 as the failure. Current run: the only threshold failure is WidgetPage.tsx branches 89.1% < 90%; Feedback.tsx and HomeApp.tsx are not in the report. Task 0 is also the agent's own ordering choice and not marked "(mine)". Fix: re-run, quote output, mark mine or ask.
7. MEDIUM, rows missing or wrongly described.
   - No row for the lines-check card text: old "…Lines that failed earlier stay hidden." (app.js:148-152) vs new "Line check failed. No line has been checked this time." (pages.ts:87, mapper.ts:82); no row for the old "unchecked" label or SOURCE_NAMES mapping on "Summary failed" (app.js:29, 153-158).
   - No row for the summary-load error: old "Could not load this summary: <message>" (app.js:243) vs new "The summary could not be loaded." (WidgetPage.tsx:62).
   - Row 22 says the Itinerary has no "new" tag, but Advisory Interim shows the "new" mark from run_started (mapper.ts:182, data/README.md:26). The table does not say where it is covered.
   - Row 23 and Task C omit "Transcript recorded <time>" for multi-transcript meetings (app.js:229) and the Open questions section (app.js:200).
   - Row 1 "COVERED (WidgetContent.tsx:58-63)" names a Refresh button; the old header title "Squire" and the status words "No data yet. Click Refresh." (app.js:354) are not checked in the new code.
   - Verified true: rows 15, 21, 24, 27 MISSING (no whos-who, history, transcript, why_now, questions_to_ask in frontend/src outside tests); row 11 staleNote built (freshness.ts:23) never shown; row 16 hidden note built (mapper.ts:44-48) never shown; refresh.py cites correct.
8. MEDIUM, questions. Q5 (Gemini second opinion) would send repo content, possibly sq-private material, off the Mac; the question does not say what leaves. AGENTS.md "Helpers run on Sonnet or Haiku" covers helpers, not outside tools; ask with the data-leaving fact stated. Q3 asks how the panel opens although Decision 48 line 14 ("A side panel, open from any page") already fixes it; only the control is open, so reword. The "Yes." to "May I delete the old page now…" (plan line 8) is not found in his-words-all.md by my search (grep for "old page now" and "uncommitted line" returned nothing; the nearest is his-words-all.md:9679 "There should no longer be an old page if it got replaced."). Unverified, so mark ⁱⁿᶠ or rebuild his-words with the harvester and quote it.
9. MEDIUM, "done when" still vague for B, D, E. Task E "asserting the old page's words for that row" gives no strings (E1-E11 need the exact text from the table's file:line). Task B omits "Nothing is shown here until the local file sq-private/data/whos-who.json exists." (app.js:329), "Role not stated by the source" (whoswho.js:41), the summary format (whoswho.js:46-51). Task D gives no exact words ("Earlier refreshes (N)", app.js:272). Risks line "screenshot of the real page" is not a pass/fail check.
10. LOW, choices not marked "(mine)": the Task order, grouping E1-E11, storing the failure under the old storage key, "the old page's words" default. Heading is "Questions for Jackson"; AGENTS.md says "Questions for you". Answered-bullet is unnumbered inside a numbered list.

## Artifact 2 findings (ranked)
No bugs found in useHomeData.ts:33-65 or refreshClient.ts:46-72 by reading. Contract check, each by mutation in a scratch copy:
- Follows on open, running with step (also with no data yet): M13 (drop initial running state) fails 6+ tests; M5 (drop no-data) fails the first-ever test. KILLED.
- Never calls /token or /refresh while following: M2 and M7 fail the click tests. KILLED.
- One follower under StrictMode: M1 (drop busy check in load) fails "development mode opening the page twice". KILLED.
- Closing the page stops polling: M3 (drop stop) and M9 (drop stop check) fail. KILLED.
- Click during the follow or the reload: M4 (release busy before reload) fails "a click while the data reloads". KILLED.
- Click-started behavior unchanged: M10, M11, M12 fail the existing runRefresh tests. KILLED.
Survivors (no test fails without the code):
1. MEDIUM, M16: removing `busy.current = false` (useHomeData.ts:49, the release after a followed run) passes all 36 tests. A bug that leaves Refresh dead after a followed refresh ends (done or failed) is untested. Fix: test that after a followed run finishes, a click starts exactly one /refresh.
2. LOW, M15: replacing `if (alive.current)` in onState (useHomeData.ts:44) with `true` passes all tests; coverage also shows line 44 branch uncovered. The "no state change after the page closes" claim for followed state has no test. Fix: unmount mid-follow, release, assert the last status is unchanged (renderHook result is stale after unmount, so spy on setState via a render counter or a sibling component).
3. LOW, weak assertion: useHomeData.test.tsx:146 allows one extra /status call after unmount (`toBeLessThanOrEqual(before + 1)`); a mutation that checks stop only after the fetch would pass. Fix: assert `toBe(before)`.
4. LOW, design gap, not a test hole: the reload after a followed run runs `load()` with busy still held (useHomeData.ts:48), so if another refresh is running at that moment the inner load shows no follow. Bounded by the 409 on the server; note only.
Counts: 16 mutations run, 13 killed, 3 survived or weak (M15, M16, plus line 146 assertion). Existing test count in scope: useHomeData.test.tsx 6 follow tests plus 12 older; refreshClient.test.ts 2 followRefresh tests.

## Counts
- Artifact 1: 4 HIGH, 4 MEDIUM, 2 LOW (10 findings).
- Artifact 2: 1 MEDIUM, 3 LOW (4 findings).
- Suites: vitest 362/362; build OK; coverage floor FAILS (WidgetPage.tsx branches 89.1% < 90%).
