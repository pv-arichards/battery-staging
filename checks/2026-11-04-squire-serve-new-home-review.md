# Review: Squire serves the new home (server.py, start.sh, test_serve_home.py)
Date 2026-11-04. Verdict: PASS with findings (no exploitable leak found; test gaps and one design risk).

## Commands run
- `python3 -I -m unittest discover -s backend/tests` -> Ran 200 tests, OK (0 failures, 0 errors).
- Live probe on port 8799 against the real folder (GET only, no /refresh): `/`, `/home`, `/home/` 200; `/%2e%2e/backend/server.py`, `/assets/..%2f..%2f..%2fbackend/server.py`, `/%252e%252e/AGENTS.md`, `/.git/config`, `/AGENTS.md`, `//etc/passwd`, `/data/../notes/RESUME.md`, `/data/%2e%2e/notes/RESUME.md` all 404; wrong Host -> 403. Server killed afterwards.
- `find frontend/dist -type l` -> none. `grep REFRESH_TOKEN` over dist, frontend/src, backend/site -> no match.

## Findings (most severe first)
1. MEDIUM, server.py:151 (+ `_safe_file` 125-135): `/data/<anything>.json` serves any .json under sq-private/data recursively (54 files incl. meetings/*/verified.json). Not new, matches contract ("sq-private/data/*.json"), but contract says `*.json` only top level; subfolders are also readable. Fix: if only 4 top-level files are needed, reject "/" in rel.
2. MEDIUM, design: serving all of frontend/dist means anything ever put in frontend/public/ (copied to dist by Vite) becomes readable. Today public holds only home/ and scene/ (images). Fix: keep a test that lists dist and fails on unexpected extensions, or serve from an allowlist.
3. LOW, server.py:150-151: `__REFRESH_TOKEN__` replacement is dead code now. No built html/js contains the string (grep above); the new page gets the token via GET /token (frontend/src/home/data). It is also a latent leak: any future html containing that string gets the token, and /home/menu-mock.html etc. are served with it. Fix: delete the replacement (lines 150-151).
4. LOW: dist/index.html (older design, inline `<script>` blocked by the CSP `default-src 'self'`, so its theme snippet won't run) and dist/home/menu-mock.html, menu-time-mock.html (no scripts, no http links) are reachable. No security problem (static, no secrets), but "no old page" intent is broken: vite.config.ts rollupOptions.input still builds `main` (index.html). Fix: remove `main` input / mocks from the build.
5. LOW, start.sh:8-9: if npm is not on PATH and /opt/homebrew/bin/npm is missing, `"$NPM" run build` fails with "command not found" and the `if !` branch exits 1 with the message (fails closed, correct). But npm here lives under an fnm path, so a launch with minimal PATH fails; message says "build's own message is above" which is true. Never starts server after failure (exit 1 precedes exec). Works from other folders (uses `${0:A:h}`).
6. LOW, 503 branch (server.py:177-179): `/home/index.html` missing gives 404, only `/`, `/home`, `/home/` give 503. Fine; note only.

## Test quality (test_serve_home.py)
- Could pass with a wrong implementation:
  - `test_paths_cannot_leave...`: 2 of 3 paths (`backend/server.py`, `config.example.json`) do not exist in the temp folder, so they return 404 even if traversal worked. Only the first path is meaningful. Fix: create those files in the temp dir.
  - `test_the_old_page_is_not_served`: passes if the server simply served nothing from backend/site; it does fail if site pointed at backend/site and app.js existed (ok), so it is acceptable.
  - No test for symlinks, dotfiles, sq-private/notes, `.git`, or `/home` (no slash), or that non-whitelisted extensions return 404.
  - `StartScriptBuildsFirst`: real behavior test (fake npm exits 1; checks nonzero exit, message, no "Squire is at"). Does not cover npm missing. Skips if /bin/zsh absent (not handled).
- No test that the token replacement is gone/needed.

## Contract checks
- Host/Origin guards, /token Sec-Fetch guard, POST /refresh token compare: unchanged in diff (verified by `git diff`).
- Only dist and sq-private/data reachable; realpath+commonpath blocks symlinks, `..`, `%2e`, double-encoding, dotfiles, backslash, NUL.
