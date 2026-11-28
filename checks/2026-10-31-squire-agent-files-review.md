# Check: Squire agent files review (2026-10-31)

Reviewer: separate agent, did not write these files. Edited nothing except this receipt.
Skills used: `claude-md-management:claude-md-improver` (rubric), `supermatt:writing-for-agents`.
Root below = `pv-arichards/battery-harness/pv-engineering/squire-dashboard`.

## Verdict: FIX FIRST

Five false or failing lines must be fixed (all small). The Battery-rules copy is justified, and the drift test works.

## 1. Scores (improver rubric)

| File | Cmds /20 | Arch /20 | Gotchas /15 | Concise /15 | Current /15 | Action /15 | Total |
|---|---|---|---|---|---|---|---|
| `AGENTS.md` (via `CLAUDE.md`) | 18 | 17 | 14 | 11 | 11 | 14 | 85 (B) |
| `backend/AGENTS.md` | 17 | 18 | 13 | 11 | 15 | 14 | 88 (B) |
| `frontend/AGENTS.md` | 14 | 10 | 10 | 13 | 5 | 11 | 63 (C) |
| the three `CLAUDE.md` (`@AGENTS.md` only) | the documented pattern (record Q4); no score needed | | | | | | |

Average of the scored files: 79 (B).

## 2. Commands run (this session)

| Command | Result |
|---|---|
| `python3 -I -m unittest discover -s backend/tests` | PASS, 84 tests |
| `... -p test_app.py` | PASS, 20 tests |
| `node --test backend/site/tests/*.test.js` | PASS, 40/40 |
| `python3 -I -m unittest discover -s tools` | PASS, 26 tests (drift test included, not skipped) |
| `cd frontend && npm run build` | PASS ("built in 1.23s"; outputs only `dist/index.html`, so there is no `/home/` page) |
| `python3 -I tools/resume_note.py check` | FAIL, exit 1: RESUME.md differs in Generated, Session ID, prompt count and "Opened with". The note includes the live session, so `check` fails during any session after a new prompt. The SessionEnd hook in `.claude/settings.json` rebuilds it. |
| `npm test` (frontend/AGENTS.md:6) | FAIL: "Missing script" (no test script in `frontend/package.json`; the line says "once Vitest is set up") |
| Not run (as instructed): `./start.sh`, `npm run dev`, `npm run shots`/`contrast` (these need the dev server), any real refresh | - |

Safety: the backend tests run `refresh.py` only with `DASH_DIR` set to a temporary folder (`backend/tests/test_stage3.py:163-172`), so no real refresh runs.

## 3. Paths

All exist except these:
- `frontend/home/index.html`, `frontend/src/home/` (frontend/AGENTS.md:4). Missing. `git log --all` finds no history for them. `frontend/src` holds `App.tsx components data main.tsx motion styles`.
- `frontend/public/home/` (frontend/AGENTS.md:7). Missing. `public/` holds only `scene/`, which has `.jpg` files and no webp.
- The skills `jx-render-pixel-art` and `jx-research` are not in `~/.claude/skills`. They are in `battery-harness/.claude/skills/`, and this session listed both as available.
- A stray `web/` folder (holds only `.vite/`) is left over from the old plan (`docs/history/2026-10-31/STRUCTURE-PLAN.md:25`).

## 4. Writing-for-agents findings

- Duplication. The root file always loads, and each folder file loads when a file in its folder is touched. Each meaning below sits in two places:
  - Refresh warning: `AGENTS.md:56` and `backend/AGENTS.md:5`
  - Backend test commands: `AGENTS.md:66-67` and `backend/AGENTS.md:6`
  - .NET move (decision 47): `AGENTS.md:42` and `backend/AGENTS.md:7`
  - Frontend commands and port 5177: `AGENTS.md:69,71` and `frontend/AGENTS.md:6`
- `frontend/AGENTS.md:5` describes the code as it should be, but states it as how the code is now. No file in `frontend/src` cites react.dev, vite.dev, motion.dev or MDN (grep found 0 matches). Reword it as a rule.
- Negations. `backend/AGENTS.md:5` ("Never run...") comes with its positive ("Tests only"). `frontend/AGENTS.md:7` ("never serve the full-size PNGs") points at a path that does not exist. `AGENTS.md:57` ("no co-author") is a needed guardrail, because the tool otherwise adds those lines by default.
- Sprawl: none. The root file is 71 lines, well under the 200-line target (record Q1).
- Pointers: the table is clear. `tools/` row (`AGENTS.md:44`) does not mention the new drift test.

## 5. Clashes with other loaded files

- Name. `AGENTS.md:3` says to call him Jackson. `~/Documents/jackson-richards/CLAUDE.md` (it loads at start: before.jsonl and after.jsonl) says "Andre" throughout ("Talking to Andre", lines 3, 17, 21). Squire's own `docs/adr/README.md` and ADR 47 also say Andre.
- Source labels. Three schemes load together: `[VV]`/`[NV]` (`~/.claude/CLAUDE.md`), `[Sourced]`/`[Inference]`/`[Judgment]`/`[Unverified]` (jackson-richards/CLAUDE.md:8-14), and "name the source" (Battery rule).
- Fail closed (jackson-richards/CLAUDE.md:18) does not match the drift test's skip when Battery's file is missing (`tools/test_battery_rules.py:25-26`).
- No clash found between the Squire files and Battery's rules. The copy matches Battery's current file word for word (drift test passes).

## 6. Battery rules copy and drift test

- Justified. In both `before.jsonl` and `after.jsonl`, `battery-harness/CLAUDE.md` loads at start, but its `@AGENTS.md` include never shows up. Squire's own include does show up. The research record backs this: C5 (an import from outside the folder needs approval) and C6 (Codex reads from the Git root down, and Squire is its own Git root, as `git rev-parse` showed this session).
- One cost. Where that import has been approved, the rules load twice. This review session's context held Battery's AGENTS.md (an older version naming Andre, with 4 rules), which matches record C15. Accept the cost: the drift test keeps the two copies identical.
- The drift test works. I ran it on changed copies in the scratchpad. It catches a changed word, lost markers, extra blank lines and trailing spaces. It has one weakness: `battery_rules()` (lines 13-15) takes everything to the end of Battery's file. So if Battery adds any later `## ` section, the test fails and wrongly reports that Squire's copy drifted (shown by the same run).

## 7. Must-fix

1. `frontend/AGENTS.md:4`: replace with "Redesigned home: not built yet; it will follow `docs/reference/SPEC.md`."
2. `frontend/AGENTS.md:7`: replace with "Scene images are served from `public/scene/`; full-size originals in `design/source/` stay out of the build."
3. `AGENTS.md:43`: change "the redesigned home is at `/home/`" to "the redesigned home is planned (`docs/reference/SPEC.md`)".
4. `frontend/AGENTS.md:5`: replace with "Check every framework API you use against its official docs (react.dev, vite.dev, motion.dev, MDN) and cite the page in a code comment; code written before this rule has none yet."
5. `AGENTS.md:70`: replace with "Resume note: rebuilt by the SessionStart/SessionEnd hooks (`.claude/settings.json`); `python3 -I tools/resume_note.py check` passes only right after `write`, because the note includes the live session."

## 8. Nice-to-have

- Remove the duplicates in section 4. Keep the root lines and delete `backend/AGENTS.md:5-7` and the command parts of `frontend/AGENTS.md:6`. Or do the reverse, but pick one place for each.
- `frontend/AGENTS.md:6`: drop `npm test` until the script exists.
- `AGENTS.md:44`: add "the Battery-rules drift test".
- `tools/test_battery_rules.py:15`: cut at Battery's next heading: `body = re.split(r"\n## ", body)[0]`.
- Delete the stray `web/` folder, or list it in the table.
- The name and source-label clashes belong to jackson-richards/CLAUDE.md and the global file, not to Squire. Jackson decides which wins.

## Follow-up (re-check after fixes, 2026-10-31)

Verdict: FIX FIRST. One must-fix is left; it is a one-phrase cut.

Commands rerun:

| Command | Result |
|---|---|
| backend tests / single file | PASS, 84 / PASS |
| page tests | PASS, 40/40 |
| tools tests | PASS, 26 |
| `npm run build` | PASS ("built in 937ms") |
| `resume_note.py check` | PASS, exit 0. I did not run `write`, so I edited nothing in `private/`. |

What changed, against the must-fix list in section 7:
1. `frontend/AGENTS.md:4`: fixed except for the pointer (see the remaining must-fix below).
2. `frontend/AGENTS.md:6`: fixed; `public/scene/` exists.
3. `AGENTS.md:43`: fixed.
4. `frontend/AGENTS.md:5`: fixed; now a rule, and it says the old code has no citations yet.
5. `AGENTS.md:70`: fixed.

Nice-to-haves:
- Duplicates removed: backend refresh, test and command lines are gone; the decision-47 line is now only in `backend/AGENTS.md:5`; the frontend commands are only in the root file.
- `npm test` dropped.
- `tools/` row now names the drift test.
- `web/` is gone (`ls`: no such file).
- `jackson-richards/CLAUDE.md` now says Jackson at lines 1, 3, 17 and 21. The ADR files keep "Andre" on purpose, as word-for-word records. Accepted.

Drift test, re-probed with the same scratchpad copies:
- It still catches a changed word, lost markers, extra blank lines and trailing spaces.
- A later `## ` section added to Battery's file now passes, as it should.
- A missing Battery file now fails (it used to skip). That matches "fail closed".

Remaining must-fix:
- `frontend/AGENTS.md:4`: "and the build plan in `docs/history/2026-10-31/`" points at nothing. That folder holds only `STRUCTURE-PLAN.md`, which is a folder-layout draft marked "not applied" and still names `web/`, and `DECISIONS-before-split.md`. Grep found no "build plan" anywhere in `docs/`, `design/` or `private/`. Fix: cut the phrase, so the line reads "The redesigned home is not built yet; it will follow `docs/reference/SPEC.md`."

Nice-to-have:
- `AGENTS.md:70`: "passes only right after `write`" is too strong. It passed just now without `write`, after the hooks had rebuilt the note. Fix: "passes while the note is fresh (after `write` or a hook run); a new session makes it stale."

## Follow-up 2 (commit 90f8da7)

Verdict: SIGN-OFF. All four checks below were read from the commit itself, using `git show 90f8da7:<file>`. The working tree is clean.

1. `frontend/AGENTS.md:4` reads "The redesigned home is not built yet; it will follow `docs/reference/SPEC.md`." It no longer points to a build plan.
2. `AGENTS.md:70` now says `check` "passes while the note is fresh (after ... `write` or a hook run); a new session makes it stale." That matches the nice-to-have.
3. `python3 -I -m unittest discover -s tools`: PASS, 26 tests. The Battery-rules markers are still at `AGENTS.md:8` and `:37`.
4. The commit message has no co-author, Anthropic or "Generated with" lines (grep count: 0). The only matches for "claude" are the file name `CLAUDE.md`.

The commit touched 11 files and nothing under `private/`. `STRUCTURE-PLAN.md` is now marked "applied 2026-10-31 (commit 85f8774)", which matches that commit's subject, "Restructure Squire". `.gitignore` adds `.vite/`.

No must-fix left.
