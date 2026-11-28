# Review: Squire KITT back-end plain words (2026-11-04)

Checked: backend/refresh.py (explain_back_end, do_repos, refresh futures loop, WARN_ONLY), backend/runner.py (run_json, _record_spend), collect.py collect_repos keys, front-end plain handling (types.ts, pages.ts, mapper.ts, WidgetPage.tsx).

Commands (from project root):
- `python3 -I -m unittest discover -s backend/tests` -> Ran 190 tests, OK
- `cd frontend && npx vitest run` -> Tests 346 passed (346)
- `npm run build` -> built in 1.22s, no type errors
- Probe: explain_back_end with ask returning {"items": null} and {"items": 5} -> raises TypeError (string items and list answers are handled).

## Answers
1. Paid twice? No. refresh() passes dash.get("repos") (previous saved list); if the repos source fails, dash["repos"] is untouched so old sentences survive. Keys fine: sha is 7 chars, PR key includes number+title. A change whose answer failed/was omitted is paid again next refresh (intended retry; could repeat if the model keeps omitting it).
2. Thread safety OK: _record_spend uses a lock, every run_json call records spend (success, timeout, bad output).
3. Failure shows as a warning: gap text starts with "plain-word explanations" -> needs_warning true -> source partial; not in INCOMPLETE so the window never blocks; changes stay listed.
4. Titles go into the prompt unescaped but no tools are given to the call; output is rendered as React text (escaped). Parsing handles non-dict, wrong n, empty strings.
5. Front end: front-end lane ignores plain; missing plain falls back to title; build clean.

## Findings
Serious
- backend/refresh.py:245-252: `(out or {}).get("items", [])` iterated without a type check. {"items": null} or a number raises TypeError outside the try, pool.map re-raises, do_repos fails, the whole repos source is marked failed this run (new commits lost until next run) and the cost is already spent. Fix: `items = out.get("items") if isinstance(out, dict) else None; if not isinstance(items, list): items = []`, then add a test.
Small
- backend/refresh.py:268: explanation spend is not in res["cost"] (0.0), so refresh()'s "steps reported" total omits it; only the "cost: all calls" mismatch log line fires; status cost_usd is right (uses runner spend). Fix: return the spend difference or document.
- refresh.py:249: `plain` is not length-capped; fix: slice to ~300 chars.
- refresh.py:249: isinstance(True, int) lets n=true match 1; fix: exclude bool.

Verdict: FAIL until the serious finding is fixed (one-line fix plus test); everything else passes.

## Recheck (after fixes)
Read refresh.py:213-275. Items taken only if a list; `type(n) is int`; plain cut to 300; do_repos adds per-call reported costs (spent list) to res["cost"].
- unittest backend/tests: Ran 193 tests, OK (3 new)
- vitest: 346 passed (346)
- npm run build: built in 1.07s
Note (small): `float(cost or 0.0)` is outside the try; a non-numeric cost would raise. run_json returns a number, so unlikely.
Verdict: PASS
