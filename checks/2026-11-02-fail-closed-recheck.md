# Check: fail-closed + handoff-skills work, second review, 2026-11-02

Reviewer: fresh Sonnet helper, read-only (no git writes, no settings changes; only this file written; scratch output in the session scratchpad). No private contents copied; private files cited by path.

## Verdict: FAIL (3 blocking, all small wrong facts in the handover; the 4 earlier blocking items ARE fixed)

## The 4 earlier blocking items
1. Overstated hook claim: FIXED. Battery `AGENTS.md` "Fail closed" rule now says "once it is installed as a hook (not yet ...)"; grep of all settings files finds no `check_named_skills` (hook truly not installed). Squire's copy is identical (diff of both rules: SAME) and Squire tools test (drift test) 26 OK.
2. Name pattern silent misses: FIXED for every case listed in review 1 (`(/x)`, backticks, bold, quotes, `/x's`, trailing `:`, `/10x-Team:x`, two colons, `./x`); each is in `test_names_in_markdown_and_punctuation_are_caught_not_skipped`. Battery tools tests: 13 OK. Hook timing: 2.4 s (hit), 3.3 s (block), 0.04 s (no names); was 5.8 s. Within the 30 s default (hooks.md:430, 1347). Hook JSON matches hooks.md "UserPromptSubmit decision control" (1380-1390); exit 2 blocks (hooks.md ~820).
3. Dirty state in handover: FIXED. HANDOVER line 96 now matches `git status` in battery-harness (3 changed, `tools/`, `.DS_Store`, 16 `jx-*` folders, `.enola/`, `jx-practice/`, `memory/`, `pv-engineering/`; last commit 199f636).
4. Stale his-words: FIXED. Fresh rebuild gives 995 messages and a diff against `sq-private/notes/his-words-all.md` (minus header) is empty.

## Blocking (new)
1. HANDOVER line 10 says "994 entries"; the file and line 87 say 995. Fix: change line 10 to 995.
2. HANDOVER line 38 claim "tested on 970 of his past messages ... blocks only 4 ... `/wayfinder` and `/design`" is not reproducible. Today (995 messages, 1456 paragraphs, in-process `check()`): 8 paragraphs block, 3 names: `design` (3), `wayfinder` (1), `verify` (4; code like `'/verify.php'`, a false block). Fix: restate with today's numbers and method, or mark unverified.
3. HANDOVER line 97 says the running server is `backend/server.py`. `pgrep` shows pid 14333 started Oct 29 from `.../squire-dashboard/app/server.py`, a path that no longer exists (restructure moved it to `backend/`), so it runs old code. Fix: write that, and that ports 8011/8017 belong to an unrelated observer (pids 2092/2003; true).

## Non-blocking
1. Silent misses remain at name edges: `_/handoff_`, `/handoff/`, `/handoff+/supermatt:handoff` and `/handoff:/supermatt:handoff` (second name dropped), `see:/handoff`. Fix: lookbehind only on `\w` and `/`; test each.
2. Silent skips by design: `os.path.exists("/"+name)` skips bare `/dev` (a real skill name here) and BUILT_IN skips `/status`, `/init`, `/review`, `/run`, `/plan` etc. without looking on disk. Fix: look on disk first; skip only if nothing found.
3. False blocks (loud): `</div>` gives `div`; `/README.md`, `'/verify.php'` give names. Fix: reject a name followed by `.\w`; drop closing tags.
4. Fail-open outside the script: syntax error or missing python exits 1/127, which hooks.md treats as non-blocking. Fix: when wiring, use `python3 -I <path> || exit 2`, and say so in the docstring and handover.
5. Unreadable `plugin.json` is only reported on a block (`UNREADABLE`); today it is empty. Fix: print it on every run.
6. Handover is 127 lines (council template: 80-120); it has no explicit "Blockers" line (what waits on him is in lines 85 and 87) and does not record the temp-copy path (the temp copy is identical today: `/var/folders/.../T/squire-HANDOVER-2026-11-02.md`). Council `memory/` path and `--tag` are not mentioned in the rule (the rule picks `sq-private/notes/` without saying it differs).

## Verified true
Rule "Ready to hand off or compact" matches `~/.claude/skills/handoff/SKILL.md` and the supermatt `skills/handoff/SKILL.md` (both `disable-model-invocation: true`; temp folder, absolute path, suggested skills, redaction, tailoring, recheck branch/worktree/processes/PR, one next action, authorization carried) and `agentic-council` `commands/handover.md` (template sections, "None", 80-120). Docs quote at https://code.claude.com/docs/en/skills.md line 903. Counts: 475 acceptance numbers; spec checks (speccheck5, quotecheck5, quotecheck-later, research-anum, privcheck) all 0; backend 84 OK; page 40 pass; Squire 26; Battery 13 (11+2); `RESUME.md` fresh; Squire git 36 entries, last commit 90f8da7; named paths and commands in HANDOVER and COMPACT-PROMPTS work (canvas source, plan 489 lines, `--text` and harvest commands). Front end (1 test, build) not rerun. Figma ids and the claude.ai canvas version not checkable here.
