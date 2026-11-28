# Handoff check, 2026-11-02 (Squire home-screen proof)

Checked by: one agent, Haiku 5.5, default effort. Read-only except this receipt. No git. No Figma, browser or claude.ai calls. The harvester was not run (its file was confirmed to exist). Scratch scripts sit in the session scratchpad.

Files checked: `sq-private/notes/HANDOVER-2026-11-02.md`, `sq-private/notes/COMPACT-PROMPTS.md`, the top of `sq-private/notes/HANDOFF.md`, the "Added 2026-11-02" section of `TASTE.md` (jackson-richards folder), the the "working rules (Squire)" and "Before you start" sections of `AGENTS.md`, and the specs part of `docs/README.md`.

Timing note: `docs/specs/2026-10-31-home-screen-proof/spec.md` and `sq-private/notes/his-words-all.md` were both rewritten at 23:30 while this check ran. Spec Acceptance lines went from 467 (first read) to 475 (second read). Results below are as read at each step. Re-run the checks before sign-off.

## Overall: FAIL (fixable)

Four items fail: the harvester command in two places, a contradiction about questions per message, a stale spec pointer in AGENTS, and a receipt the handover does not name. Fixes are listed per item. Nothing is lost; each fix is a text edit.

## Item 1: every file path and command named exists and runs

| # | Check | Result | Evidence |
|---|---|---|---|
| 1.1 | Spec checks run (from squire-dashboard) | PASS | `speccheck5-docs.py`: PROBLEMS 0. `quotecheck5-docs.py`: 0. `quotecheck-later.py`: 0. `research-anum-check.py`: missing numbers 0 (it lists cited lines; the 68 cited lines were not judged here). `privcheck.py` on spec.md and spec-later.md: 0 private words. |
| 1.2 | Harvester file exists | PASS | `sq-private/tools/harvest-his-words.py` exists (not run). |
| 1.3 | Harvester usage in the docs | FAIL | `COMPACT-PROMPTS.md` ("rebuild it first with sq-private/tools/harvest-his-words.py") and `sq-private/tools/spec-checks/README.md` line 8 give no output path. The script writes to `sys.argv[1]` (line 36), so the bare command crashes after reading transcripts. Fix: append `sq-private/notes/his-words-all.md` in both places, as HANDOVER Next Step 2 and AGENTS "Search his words" already do. |
| 1.4 | Every path named in HANDOVER | PASS | All full paths exist. Short forms (`spec-later.md`, `interaction-design.md`, `design-canvas/`) resolve to the files named in the same line. |
| 1.5 | Paths in AGENTS "working rules" and "Before you start" | PASS, with one NV | Existing: `docs/reference/ALIASES.md`, `tools/check_private.py`, `workspace/research/figma-features.md`, both design research files, the skill file at `../../.claude/skills/jx-research/SKILL.md`. NV: `research.py` (AGENTS line 98) was not found under `~/.claude/skills/jx-research`. Fix: give the exact path to `research.py`, or delete "run its research.py by hand" if the skill has no such file. |
| 1.6 | Read-order trap in `HANDOFF.md` (2026-10-29 section) | FAIL | Its read order names about 14 paths that do not exist: `DECISIONS.md`, `design/inspo-2026-10-29.md`, `design/higgsfield-prompts.md`, `design/SQUIRE-DESIGN-STANDARD.md`, `design/scene/SPEC.md`, `design/background-prompt-draft.md`, `design/background-prompt-cyber-v1.md`, `design/reference-visual-teardown.md`, `web/`, `app/`, `site/`, `STATUS-FOR-GLEAN.md`, `battery-harness/AGENTS.md`, `battery-harness/memory/HANDOVER-2026-10-30-0534.md`. The top line says the newest handover wins, so the risk is limited. Fix: put a banner above the 2026-10-29 section, "History: these paths were moved or removed. Do not follow this read order," or cut that section. |
| 1.7 | Older `TASTE.md` rows (outside the Added section) | FAIL, minor | `squire/HANDOFF.md` does not exist. `ref-sonnen-circkel.jpg` is named without a folder and was not found. Fix: correct the path or mark the row as removed. The Added section's paths all exist (PASS). |
| 1.8 | `docs/README.md` specs and other paths | PASS | The five teardown files are in `docs/how-to/` and `docs/explanation/`. The history folders are `docs/history/2026-10-29` and `docs/history/2026-10-31`. |
| 1.9 | Canvas "version 11" (HANDOVER) | NV | `canvas.json` and `Main.dc.html` carry no version number. Fix: write the version into `canvas.json` (title or a field), or cite only the plan line B481, which says "canvas v11". |
| 1.10 | Canvas URL and Figma file key (HANDOVER) | NV | Not opened in this read-only check. Fix: a later check with the browser pane signed in, or a Figma read through the session. |
| 1.11 | Acceptance count in HANDOVER ("~470") | PASS, approximate | File now has 475 lines ending in an `[A###]` tag. Fix: state the exact count with `grep -c` at the time the handover is written. |

## Item 2: every quote attributed to the user is an exact substring of his-words-all.md or of the cited build-plan line

Method: every straight or curly quote of 10+ characters in the five sections was split on ellipses. Each part was checked, after normalising quote marks and whitespace (case kept), against the whole of his-words-all.md and against the build-plan lines. 31 quotes were checked.

| # | Source | Result | Evidence |
|---|---|---|---|
| 2.1 | AGENTS working rules, six quotes | PASS | All six are exact in his-words. Plan lines 455, 456, 459 and 461 contain the matching text. |
| 2.2 | AGENTS "Before you start", two quotes | PASS | Plan lines 96 and 102 contain them exactly. |
| 2.3 | HANDOVER "I'm not handicapped", "two distinct things" | PASS | Both exact in his-words and plan lines 459 and 461. |
| 2.4 | HANDOVER and COMPACT labels in quote marks ("working rules (Squire)", "Use his earlier answer", "Squire home proof") | PASS as labels | These are headings, not his words. Fix (minor): drop the quote marks so no reader takes them as quotes. |
| 2.5 | TASTE Added section: B464, B465, B474, B478, B480 | PASS | Each quote is in its cited plan line and in his-words. |
| 2.6 | TASTE Added section: F126 "on either side of the circle icon" | PASS | Plan line 298 (F126 entry) and line 479 contain it exactly. |
| 2.7 | TASTE Added section: B472 quotes ("Either the daytime view ...", "they should glide there, not snap ...", "the click with the ripples is overlong ...", "It should be emboldened or fill in the search bar ...") | FAIL | All four are verbatim in plan line 472. None is fully in his-words-all.md at 23:22; only the first clause of the glide quote and no other part was present. The file was rewritten at 23:30 and "overlong" now appears once, so this must be re-run. Fix: re-run the harvester with the output path, re-check these four quotes, and if any stays missing, cite plan line 472 as the only source and say so in the row. |
| 2.8 | TASTE Added section: chat timestamps (2026-10-29T18:40, 2026-10-29T22:34, 2026-10-30T08:04, 2026-10-30T22:02, 2026-10-31T19:48, 2026-11-02T02:34, 2026-11-02T02:36) | PASS for existence, NV for binding | Each timestamp exists as a header in his-words-all.md. The message-to-quote binding was checked for one quote only (22:34). Fix: none needed unless disputed. |
| 2.9 | Message count: HANDOVER "965 entries", plan line 15 "958 entries", plan line 9 "754 messages" | NV | The three numbers disagree and the count was not reproduced. Fix: have the harvester print its message count, and quote that printed count in the handover. |

Quote-check summary: 31 checked; 27 exact; 4 are headings or labels (2.4 family, not his words); the B472 quotes (2.7) are the only real gap.

## Item 3: nothing in the handoff contradicts AGENTS.md or the spec

| # | Check | Result | Evidence and fix |
|---|---|---|---|
| 3.1 | "one form for anything truly open" (HANDOVER) vs AGENTS "Ask before you build": one question per message | FAIL | AGENTS line 27 (Battery rule, copied) says one question per message. Fix: change the handover line to "one question per message, as AGENTS 'Ask before you build' says; a form only when the user asks for one." |
| 3.2 | AGENTS names `docs/reference/SPEC.md` as "the current design spec" (table row, and "Before you start" line 95), while `docs/README.md` line 13 and the handover say the spec in `docs/specs/2026-10-31-home-screen-proof/` is newer where they differ | FAIL | Fix: in AGENTS line 95 add "and `docs/specs/2026-10-31-home-screen-proof/spec.md` (newer where they differ)"; in the table row, add the same pointer. |
| 3.3 | Type rule inside the spec: D58 "Type is sans-serif only" (spec line 893) vs Cinzel (a serif face) for page names and band numerals (spec lines 704, 736; his recorded picks S142 "Roman Latin numeral style font" and S153 "Lettering typeface: Cinzel"; TASTE row 25) | FAIL, a conflict to bring to the user | Per the "use his earlier answer" rule, both quotes go to him. Fix: scope D58 to reading text in the spec and cite S153 for lettering, or ask the user with both quotes. |
| 3.4 | HANDOVER: "intuitive-design.md (17 principles + pointer)" | FAIL | The file has 18 numbered principles (lines 19 to 36). Fix: change "17" to "18". "interaction-design.md (19 + pointer)" is correct (file says 19, plus P20 as a pointer). |
| 3.5 | HANDOVER: "Open Questions: none"; Next Step 3 "check the last helper's report" | FAIL | The helper's receipt is `checks/2026-11-02-independent-read-2.md` (written 23:21, before the spec's 23:30 rewrite). It lists open real problems: the A463 ripple trigger, outer-band lines 249 and 250, canvas-version numbers at lines 423 and 1057/1058, the research-file headers, and his-words stopping at 03:08. Fix: name that file in Next Step 3, list its open items, and re-check the A-numbers, because the spec changed after the receipt. |
| 3.6 | Accessibility is out (HANDOVER, AGENTS) vs spec | PASS | Spec mentions accessibility only in exclusion lines (58, 156, 433). "screen reader": 0 hits. |
| 3.7 | Refresh fetches nothing; music bar pauses on leaving Zen (marked mine); dock dropped; dashboard rows 504/549/594 and band 536 | PASS | Spec lines 98, 310 (Refresh); 851 (pause, marked "mine, common sense"); 112 (dock dropped, B182); 574 and 667 (504/549/594 and 536). |
| 3.8 | Canvas version 11 (B481) | PASS against the plan | Plan line 481 says "canvas v11". The file check is in 1.9. |
| 3.9 | "Esc" for Zen exit (HANDOVER: not possible in the canvas) | NV | The spec's "Esc" hits were not checked one by one. Fix: a grep of the spec for "Esc" near "Zen" before sign-off. |

## Item 4: the read order lets a fresh agent resume

| # | Check | Result | Evidence and fix |
|---|---|---|---|
| 4.1 | COMPACT "After" read order: HANDOVER, AGENTS, TASTE, build plan from line 455, rebuild words, spec checks | FAIL as written, PASS after fixes | Step 3 gives the harvester with no output path (1.3). Fix as in 1.3. Plan line 455 is the first tail item (verified). |
| 4.2 | HANDOVER read order (Next Steps 1 to 6) | PASS, with fixes 3.4 and 3.5 | Paths and commands exist. The receipt is not named (3.5). |
| 4.3 | Spec-checks README: "curly-quoted chat quotes are checked against his-words-all.md" | FAIL | None of the five scripts checks curly quotes. `quotecheck5-docs.py` and `quotecheck-later.py` match straight quotes only. Spec line 442 uses curly quotes that no script reads. Fix: add a curly-quote checker against his-words-all.md, or delete the sentence from the README and from the handover's "all must report 0" claim. |
| 4.4 | Could a fresh agent resume? | PASS after fixes 1.3, 1.6 and 3.5 | Without the fixes, the harvester step crashes and the handover points at an unnamed helper report. |

## Problems and fixes, in order

1. Harvester usage missing the output path in COMPACT-PROMPTS and in spec-checks README (1.3). Fix: add `sq-private/notes/his-words-all.md`.
2. HANDOVER "one form for anything truly open" conflicts with the one-question rule in AGENTS (3.1). Fix: use the one-question rule.
3. AGENTS still calls `docs/reference/SPEC.md` the current spec (3.2). Fix: add the `docs/specs` pointer, "newer where they differ."
4. HANDOVER names no receipt and says no open questions, but the second independent read lists open items (3.5). Fix: name `checks/2026-11-02-independent-read-2.md`, list its open items, re-check A-numbers.
5. B472 quotes are not in his-words-all.md (2.7). Fix: re-run the harvester with the output path and re-check.
6. Spec-checks README claims curly-quote checking that no script does (4.3). Fix: add the checker or remove the claim.
7. Type conflict in the spec: D58 "sans-serif only" vs Cinzel lettering (3.3). Fix: bring both quotes to the user.
8. HANDOVER "17 principles" should read 18 (3.4). Fix: edit the number.
9. HANDOFF.md 2026-10-29 read order names about 14 missing files (1.6). Fix: add a history banner or cut the section.
10. Older TASTE rows: `squire/HANDOFF.md` and `ref-sonnen-circkel.jpg` missing (1.7). Fix: correct or mark removed.
11. AGENTS `research.py` path not located (1.5). Fix: give the exact path.
12. Message count 965 / 958 / 754 disagrees (2.9). Fix: harvester prints the count; handover quotes it.
13. Canvas version 11 not recorded in the canvas files (1.9). Fix: record it in `canvas.json`.

## Not verified (NV) in this check

- Canvas URL and Figma file key (1.10): not opened.
- Canvas version 11 in the file (1.9): not recorded in the file.
- Message-to-quote binding for the 08:04 and 02:34/02:36 chat timestamps (2.8).
- The 68 research A-number lines, which the script lists but this check did not judge line by line (1.1, 3.5).
- Esc handling in the spec (3.9).

## Questions for you

1. Type conflict (item 3.3): keep Cinzel for the page names and band numerals, and limit "sans-serif only" to reading text? Suggested default: yes, because his recorded picks S153 and S142 name Cinzel. Answer yes or no.
