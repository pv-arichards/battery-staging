# Review: Squire "For your information" (2026-11-04)
Verdict: FAIL (one real defect, one test hole; no cost risk)

## Results (run this turn)
- python3 -I -m unittest discover -s backend/tests: Ran 211, OK
- cd frontend && npx vitest run: 24 files, 409 tests passed
- npm run build: exit 0

## Findings
HIGH 1. backend/refresh.py:320 apply_for_andre: `merge_for_andre(dash.get("for_andre_fyi", []), r.get("fyi_items", []), started)` passes no andre_last. An FYI item already stored stays on the list for 14 days even after Jackson posts in that conversation. Demonstrated: stored FYI ts 100 in C1, andre_last C1=200, after apply_for_andre the item is still there. The open list (line 318) does drop such items. Collector only emits unanswered FYI (collect.py open_items), so this affects only items stored in an earlier run and answered since. Fix: pass andre_last (this run's, or the accumulated dash["andre_last"] built on lines 321-324, which is the better source because r["andre_last"] covers only the search window).
MED 2. backend/tests/test_fyi.py: no test for "he already answered -> not FYI". Mutation proof: changing collect.py `fyi = [i for i in open_items ...]` to `items.values()` leaves all 5 tests passing (restored, cmp verified). Also no test that apply_for_andre keeps for_andre / for_andre_answered / answered_count / not_request_count / andre_last unchanged (refactor claim is untested here; test_answered.py covers merge and do_for_andre only, not apply_for_andre).
LOW 3. Code behavior, no guard: a message answered by him in the same run is excluded from FYI (collect.py open_items filter); the same message answered in a later run stays (finding 1).
LOW 4. refresh.py:320 / collect.py: if is_request rules change, an old stored FYI and a new request can share a ts and appear in both lists (demonstrated: 1 in for_andre, 1 in for_andre_fyi). No cross-list dedupe. Items are also keyed by ts alone (existing behavior), so two channels with identical ts collide.
LOW 5. frontend/src/home/data/pages.ts:68-70: link goes through https(); a non-https link gives a null link and the item still shows, so "must link back" has no fallback. Backend links are always Slack https (collect.py:43 permalink, or Slack's link), so not reachable today.
LOW 6. Frontend test (pages.test.ts last test) checks one item; it does not check order or the empty-FYI case omits the heading (filter on line 72 does handle it).

## Checks answered
- Bots: "[BOT]" flag skipped before FYI (collect.py ~line 160), same as before. Other bot posts without the flag would show as FYI (unverified, no fixture).
- Cost: collect/refresh change only reshapes data already fetched; no new tool call. Nothing run that costs money.
- 14-day keep: merge_for_andre recent() applies; tested at test_fyi.py (old/new).
- Home count: needs_you only; FYI excluded (tested).
- Refactor of for_andre branch: HEAD already differs from the working tree in other uncommitted ways (andre_last accumulation, answered lists), so equality to HEAD cannot be shown; read line by line, state last_ts (refresh.py:437), answered_count, andre_last, not_request_count are all still written.

## Recheck (same day)
Verdict: PASS (one LOW citation error)
- Results this turn: backend 215 tests OK; vitest 24 files / 410 tests passed; npm run build exit 0.
- Finding 1 resolved by design: collect.py:182 marks every non-request item answered = not in open_items; refresh.py apply_for_andre accumulates andre_last first, then marks stored FYI answered when ts <= accumulated andre_last (sticky once true); pages.ts:68 passes answered through. Matches the client's rule (his-words-all.md:9732).
- Finding 2 resolved: new class FyiAnsweredStayLookingRead covers same-run reply, open not marked, later reply on stored item, and apply_for_andre leaving for_andre / for_andre_answered / answered_count / not_request_count / andre_last unchanged. My earlier mutation (open_items -> items.values()) is now intended behavior.
- LOW: citations in the code/test comments say his-words-all.md:9736; the quote is at line 9732 (line 9736 is an unrelated line). Fix: re-point to 9732 (open the target line, no offset script).
- Findings 3-5 of the first review remain open as LOW (no cross-list dedupe, https() null-link fallback, one-item frontend test); none blocks.
- Not re-verified: that WidgetPage sinks answered items within the FYI section (relies on existing answered handling; the frontend test checks the flag, I did not read WidgetPage).
