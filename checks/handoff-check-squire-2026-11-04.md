# Receipt: Squire handoff check, 2026-11-04

Checker: fresh Sonnet helper, medium effort, read-only (this file is the only write, plus the allowed refresh of `sq-private/notes/his-words-all.md` by the harvest script).
Project: `pv-arichards/battery-harness/pv-engineering/squire-dashboard`
Checked: `sq-private/notes/HANDOVER-2026-11-04.md` (89 lines) and `sq-private/notes/COMPACT-PROMPTS.md` (9 lines), both read in full.

## Result per item

| # | Item | Result |
|---|---|---|
| 1 | Every path named exists | PASS with one wording note (below) |
| 2 | Every "After" command runs | PASS |
| 3 | Quotes of Jackson appear letter for letter | PASS |
| 4 | Stated state matches now | PASS |
| 5 | Fresh agent can start piece 0a-1 from the handoff alone | PASS with gaps (below) |

## 1. Paths
All exist: AGENTS.md; the tracker `workspace/scratch/data-hookup-rootcause-2026-11-03.md` (has "## NOW" at line 3); `data-layer-design-DL1-2026-11-03.md`; `glean-tests-2026-11-03/`; the three `workspace/research/2026-11-03-*` folders; `tools/check_private.py`; `tools/test_check_private.py`; `sq-private/config.local.json`; `sq-private/notes/his-words-all.md`; `backend/collect.py`; `backend/tests/test_app.py`; `../../tools/harvest_his_words.py`; `../../.claude/skills/jx-research/SKILL.md` and `scripts/research.py`; `/handoff` and `/supermatt:handoff` (found by `check_named_skills.py`).
Wording note: the handover names `DL1-appendix-A-defects.md` and `DL1-appendix-B-asks.md` with no folder. They are in `workspace/scratch/` (the DL1 file is `data-layer-design-DL1-2026-11-03.md`, the appendices are `DL1-appendix-*.md`). Fix: write the folder.
Line pointers: `tools/check_private.py` lines 26-29 are the settings-file read that returns an empty list on failure (matches "fails open"). `backend/collect.py:44` holds the company Slack web address. `backend/tests/test_app.py` lines 74, 81 and 154 hold it too (the handover's "tests use example.slack.com" is the future target, not the current state).

## 2. Commands (run exactly as given, this session)
- `git status -sb`: ran, `## main...origin/main [ahead 2]`.
- `pgrep -fl server.py`: ran; shows pid 14333 (port 8787, old `app/server.py`), pid 90130 (port 8788, `backend/server.py`), and a zsh wrapper 90126.
- `pgrep -fl vite`: ran; pid 90179 (port 5177).
- harvest script: ran, "1429 messages; read 3 of 847 logs".
- `python3 -I -m unittest discover -s tools`: 26 tests OK.
- `python3 -I -m unittest discover -s backend/tests`: 84 tests OK.
- `node --test backend/site/tests/*.test.js`: 40 tests, 40 pass, 0 fail.
- `cd frontend && npx vitest run`: 301 passed, 19 test files passed.
- `cd frontend && npm run build`: built OK.
Note: the pgrep output also lists pid 2003 (plugin observer on 8017, as the handover says) and a wrapper shell; the handover's process list is accurate but a fresh agent should not read the wrapper as a second server.

## 3. Quotes (scripted)
Script pulled every quoted string from the handover and searched `his-words-all.md` plus the tracker.
- Found exactly: "Yes, amend it", "Yes, fade on failure", "red shading", "Lazy-load pages too", "The dash channel", "You can use it for one or two.", "rebuilding the data layer", "Yes, go lean", "overcomplicated", "One database file", "Perform tests to see how we can work around these issues."
- "Run whatever test you need to… as long as you are not doing damage or writing anything to anything public facing." found in two parts split at the ellipsis (both parts exact).
- Four quoted strings not found are not his words, so they are not in scope: "Say widgets, never cards" and "A timing or a count is not proof…" are AGENTS.md rule titles (the first is `Say "widgets", never "cards"` there); "you signed in on your own" and "README on GitHub has no work names" are the agent's own withdrawn claims. They are not marked as agent claims in quotation form, a small clarity gap.
- Question ids QB4 and QU1 each appear twice in the tracker. Cost figures $0.717 and $0.367 appear in the tracker; 182 s not separately checked.

## 4. State
- Branch main: matches. HEAD 90f8da7: matches. Ahead of origin/main by 2 (`git rev-list --count`): matches. origin/main is 545c085: matches.
- Uncommitted entries: 50 (`git status --short | wc -l`): matches.
- Test counts: tools 26, backend 84, page 40/0, front end 301 in 19 files, build passes: all match.
- Process ids 14333, 90130, 90179 and observer 2003: match. Repository privacy ("isPrivate true") not rechecked (no network allowed): unchecked.

## 5. Can a fresh agent start piece 0a-1?
Yes for the first test (a temporary repo with a planted fake term, run "all", expect it reported). Gaps found:
1. The "company-terms key" does not exist yet. `sq-private/config.local.json` keys are: `_about`, `andre`, `slack_channels`, `slack_channels_left_out`, `vips`, `confluence_spaces`, `transcript_corrections`, `kitt_focus`, `aliases`. The handover names neither the key name nor its shape. Fix: state the proposed key name and shape (marked "mine") or tell the agent to propose it.
2. The two company terms are not stated; the design draft says only "plus two company terms". Fix: say where to read them from (private notes or config), in `sq-private/`, not in the tracked handover.
3. The "all" mode does not exist; `tools/check_private.py` `main` handles only `staged` and `range` (lines 111-117). Fine, it is the task, but the command-line shape (`all`) is not stated beyond the word. Acceptable.
4. "Done: ... today's real count above 0" gives no way to run the real count without printing work names. Fix: say the count is printed as a number only.
5. "Allowlist KITT/Glean": the handover does not say where allowed aliases live (`aliases` key in config exists; `docs/reference/ALIASES.md` is untracked). Fix: point to the `aliases` key.
6. Appendix paths have no folder (see item 1).

Overall: usable as is; gaps 1, 2 and 5 are worth one line each before compacting.
