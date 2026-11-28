# Review receipt: Squire Focals ids and failed-state fixes
Date: 2026-11-04. Reviewer: fresh read-only helper. Verdict: PASS (small findings only).

## Checked
Read focalIds.ts, mapper.ts, pages.ts, useHomeData.ts, Dashboard.tsx, HomeApp.tsx, WidgetPage.tsx (done logic), including the later change (disagree id adds `why`).
- Ids match between mapper.ts:74-83 and pages.ts:69-90 for all six kinds (disagree incl. why, unbacked/unchecked, failed summary, line check, source, coverage).
- Home count: HomeApp onNavigate calls home.remap() when going to home; remap re-reads localStorage 'squire.done' (useHomeData.ts). Same key as WidgetPage DONE_KEY.
- Dashboard page branch uses pageName and shared FailedLabel; HomeApp passes pageName. Advisory failed/interrupted set in failuresOf. No caller uses an old signature (mapDashboard extra args default; Dashboard pageName optional).

## Commands
- `npx vitest run`: Test Files 21 passed (21); Tests 342 passed (342)
- `npm run build`: built in 1.02s, no errors; `npx tsc --noEmit -p .`: no output
- Mutations in a scratch copy (node_modules symlinked):
  - page failed shade removed: caught by "an open widget page also shows its failed state"
  - Advisory failed-refresh branch disabled: caught by mapper.test "a failed whole refresh shades Advisory..."
  - `why` dropped from disagree id: caught by "two disagreements on the same topic..."
  - done filter removed: caught by "flags marked done no longer count..." and the same-topic test
  - "never updated" replaced by '': NOT caught (341 pass)

## Findings
Serious: none.
Small:
1. No test covers the "never updated" label text in Dashboard.tsx (FailedLabel); mapper test only checks lastUpdated null.
2. focalIds.ts:5: two disagreements with same topic and same/empty `why` still share an id; and an id built from model-written `why` text changes if the wording changes on refresh, losing the Done mark.
3. Earlier-seen flaky: one scratch run showed clockMath.test failing (A294-296, timing, 5.7s); passed in real runs.
