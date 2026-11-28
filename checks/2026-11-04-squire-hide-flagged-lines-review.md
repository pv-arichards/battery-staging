# Review: hide flagged lines (Squire home)
Date 2026-11-04. Verdict: PASS for the implementation (matches old page behavior); tests are weaker than they look (fix before relying on them).

Commands (frontend/): `npx vitest run` -> 21 files passed, 351 tests passed, 0 failed. `npm run build` -> built OK (vite, 1.14s).
Note: `git diff` shows nothing for these files because frontend/src/home is untracked; files were read directly.

## Coverage vs old page (backend/site/app.js)
Old filtered 4 places: meeting summary+decisions (233), channel digest (259), earlier-refresh digest (277); set built at 356 (exact string match, any verdict).
New: meeting Summary+Decisions (WidgetPage.tsx:67), KITT fallback items (pages.ts:144), Flux note (pages.ts:110), KITT lane latest (mapper.ts:138). Earlier-refresh digests: new home never renders `history` (grep: none), so nothing leaks.
Backend check covers only channel digests (now + history) and meeting decisions/summary (backend/review.py:57-97). Other places: Advisory (mapper.ts ~183-186: counts only, no line text), Primacy needs_you (not checked by the backend, old page did not filter), Flux message list (raw messages, old "All N messages" unfiltered), Itinerary rows (subject only), Focals (must show flagged lines, correct). No unfiltered leak found.

## Findings
1. MEDIUM, tests can pass with wrong code. pages.test.ts:157-166 flags BOTH digest lines and expects empty/absent output, so an implementation that always returns note null / zero KITT items passes. No test keeps an unflagged line visible on Flux or KITT pages. Fix: flag one of two lines and assert the other is still in the note and KITT items.
2. MEDIUM, WidgetPage.test.tsx:132-150 never flags an action_items or open_questions line, so an implementation that hides all kinds passes. Old page filtered only summary and decisions (app.js:233). Fix: flag an action item text and assert it still shows.
3. LOW, mapper.test.ts:217 covers only "first flagged, second shows". Missing: all lines flagged -> latest null; flagged line in later position; no `flags` at all; empty or non-string flag text. Fix: add those cases.
4. LOW, fail-open when the line check fails (backend/refresh.py:467 keeps the old `exaggerated` list, `lines_check_failed: true`): new, unchecked lines show as normal facts. Old page did the same, so parity, but it conflicts with "no unbacked claim as fact". Fix: when `flags.lines_check_failed` is true, mark digest lines "not checked" or add a note (needs Jackson's decision).
5. LOW, matching is exact string equality (same as old page). A flagged text that differs by whitespace from the displayed line will not hide it. Parity, so not a regression; no test documents it. Fix: either keep and add a test stating exact-match, or trim both sides (diverges from old page).
6. LOW, MeetingSummary silently shows nothing if every Summary/Decisions line is flagged (WidgetPage.tsx:68). Fix: show "N lines are under Focals" or similar.
7. NIT, pages.ts:110 calls flaggedTexts(dash) once per channel inside flatMap; WidgetPage.tsx:129 builds a new Set each render. Harmless (no effect dep uses it; filtering is at render time, correct) but compute once.

React check: no effect depends on the flag set; filtering at render time means a flag change applies without refetch. Correct.
