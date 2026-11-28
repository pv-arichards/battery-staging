Verdict: PASS

Scope: round 2, group 6b fixes t6d2, t6f2, t6f3, t6e2 on piece-1-goal-sources.md. Fresh checker, read-only, no git.

## Checked and correct (opened this session)
- Diffs (backups in order): t6d2-scope to t6f2-cache changes line 21 only; t6f2-cache to t6f3-refresh changes line 27 only; t6f3-refresh to t6e2-adr changes line 27 only; t6e2-adr to t6a2-mine changes line 25 only. One line each.
- Blocking 1 fixed. Live line 21 now reads "the team-list check (the check that compares the config's team list with these seven names; wording and name mine, used only in this prompt)". Marked mine, and the false "matches" claim is gone. record.md line 9 confirms the name was made up in the prompt.
- Blocking 2 fixed. Live line 27 quotes MDN whole: "A cache (web cache or HTTP cache) is a component that stores HTTP responses temporarily so that it can be used for subsequent HTTP requests as long as it meets certain conditions." Exact match to record.md line 12 (Q1) and the saved copy sources/s1.html.
- Blocking 3 fixed. Live line 27 says squire-dashboard README.md line 8 "says only" "Press **Refresh** on the page to update it"; "handler" is the Glean author's word. README line 8 is "3. Press **Refresh** on the page to update it. Stop the server with Ctrl-C." (substring exact). ~/Downloads/squire-contribution-digest-feasibility.md line 5 does say "the Refresh handler".
- Blocking 4 fixed. Live line 25 now quotes only "One decision per file in this folder, numbered", cited docs/adr/README.md line 3. Exact: line 3 begins with that text. "ADR" expansion removed.
- No new problem: the live file differs from the t6a2 backup only at line 16 (later, out of scope); the other quoted text on lines 21, 25, 27 is unchanged. "team-list check" appears once in piece files; no "scope check" left in piece-*.md.

## Blocking
None.

## Non-blocking
- Lines 21 and 27 still hold long parentheticals inside long sentences. Fix: split each into a short sentence when the wording is next touched.
