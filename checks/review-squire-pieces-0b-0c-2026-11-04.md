# Receipt: Squire pieces 0b and 0c, 2026-11-04

## 0b: every Claude call bills the signed-in login
- Change: backend/runner.py _clean_env() strips KEY_VARS and the families ANTHROPIC_*, CLAUDE_CODE_USE_*, CLAUDE_CODE_OAUTH_*; used by both process starts (_run, run_json).
- Source for the list: "Authentication precedence", https://code.claude.com/docs/en/authentication.md, quoted word for word by a Haiku web-fetch helper 2026-11-04 (items 1-6 rank above /login).
- Tests: backend/tests/test_billing_env.py (red first: summary path inherited the keys). Hand mutations: env removed from read path, from summary path, filter removed: all caught.
- Reviewer: fresh Sonnet, read-only. No defect; its test fixes applied (key list read from runner, static check that every process start passes env=_clean_env()).
- Found while testing: this Mac's shell has ANTHROPIC_BASE_URL and CLAUDE_CODE_OAUTH_SCOPES set (names only; values not read). Both are now stripped for Squire's children.
- NOT verified: that a real run bills the login (needs a real refresh); managed (organization) settings could still set a key helper (docs: managed settings sit above --setting-sources).

## 0c: file paths named inside messages are never read
- Change: backend/runner.py SAVED_RE anchored at the start of a tool result (format measured from this Mac's session logs: offset 0 in all samples); _read_saved reads only inside the run's own Claude folder (realpath + commonpath); a note whose file cannot be read is a gap, never the short preview; backend/collect.py records a transcript read failure (other than "not found") as a gap.
- Tests: backend/tests/test_saved_output.py (12 tests, red first). Hand mutations: folder check, link resolving, start anchor, preview fallback: all caught.
- Reviewer: fresh Sonnet, read-only. Found: transcript failure not a gap, null-byte crash, no unwrap test; all fixed test-first. Its "is_error with the note" question answered by evidence: 28 real samples, is_error false in all.
- NOT verified: that headless runs save under ~/.claude/projects/<run folder>/ (measured only from interactive sessions). If wrong, every large result becomes a visible gap, not a leak.

Evidence now: backend 102 tests OK.
STATUS: reviewed; the two items above are open until the first real refresh.
