# Check: /jx-handoff (2026-11-02), fresh reviewer, Sonnet, effort high

Verdict: FAIL (one blocking finding, F1). No git writes or settings changes made. Written: this receipt and the dry-run files in the scratch folder `.../scratchpad/jx-handoff-dryrun/` (HANDOVER-2026-11-02-dryrun.md, COMPACT-PROMPTS.md).

## 1. Requirement coverage (jx-handoff = SKILL.md lines)
Source: handover.md (H), /handoff (S), /supermatt:handoff (M).
| Req | Status | Where |
|---|---|---|
| H `--tag LABEL` parse (handover.md 21-24) | MISSING | argument-hint is only the next-session purpose (line 4, 13) |
| H path memory/HANDOVER-<date-time>.md (26-33) | COVERED, partly | 46 (date only for Squire; time only in the "elsewhere" case) |
| H branch + last 5 commits (39-42) | COVERED | 32, 41 |
| H 80-120 lines; 8 template sections, "None" (48-92, 109) | COVERED | 38; sub-fields Decision/Context/Rationale as "context and reason"; table form of Important Files and the title line not stated |
| H "Handover saved: <path>" + one sentence (94-102) | COVERED | 46 |
| H real reflection, never blank; do not ask what to include; skip if trivial (106-111) | MISSING | no line |
| H suggest (never auto-run) at session-end signals (113-121) | MISSING as a rule; trigger words only in description (line 3) |
| S save to OS temp dir, not workspace (8) | COVERED, partly | 46 (copy in temp; primary is in the workspace; the disagreement is stated) |
| S/M suggested-skills section (10, 11) | COVERED | 42 |
| S/M pointers not copies (12, 13) | COVERED | 43 |
| S/M redact secrets, personal data (14, 19) | COVERED | 43 |
| S/M arguments tailor the doc (16, 21) | COVERED | 13, 44 |
| M tell absolute path (9) | COVERED | 46 |
| M hidden-skill /name per host (11) | COVERED, partly | 42 (only "/name") |
| M objective, decisions, failed attempts, blockers, stops, authorization (15) | COVERED | 40 |
| M end with one concrete next action (15) | COVERED | 44 (template ends with Session Context, so "end with" is loose) |
| M repo, branch, commit, dirty state (17) | COVERED | 32, 41 |
| M check tied to tested state incl. config/environment; current vs earlier (17) | COVERED | 41, 34 (environment not named) |
| M missing checks stay incomplete (17) | COVERED | 34 |
| M tell next agent to recheck mutable state (17) | COVERED | 41 |

## 2. Dry run (cwd squire-dashboard, CLAUDE_SKILL_DIR=~/.claude/skills/jx-handoff)
- Step 1: exit 0, three found lines. The `../../..` path resolves through the symlink to Battery's root. OK.
- Step 3: harvest OK (997 messages); git 4 commands OK; pgrep see F4.
- Checks: tools tests 26 OK; backend tests 84 OK; page tests 40 pass; the five spec checks and chatquotecheck 0 problems; `resume_note.py check` exit 1 (stale hash for AGENTS.md; F5).
- Steps 4, 5 done in scratch (handover 65 lines, under the 80-120 target because it describes a short review).
- Step 6 criteria judgeable by command: 1 yes, 3 mostly. Not judgeable as written: 2, 4, 5, 6 (helper skipped), 8, 9 (pgrep cannot see helper agents), 10 ("active plan" not identified). 7 only by grep.

## 3. Fail closed
`... /supermatt:handoffx`: two found lines, `MISSING /supermatt:handoffx`, exit 1. Also `/agentic-council:handoverx`: MISSING, exit 1. No arguments: exit 2 with a stated error. Pass.

## 4. Rules and quote
Battery AGENTS.md line 71 and Squire AGENTS.md line 59 (copy) name /jx-handoff; Squire line 111 too. Quote "either make one skill i invoke ... begin the workflow" occurs once in his-words-all.md (line 6922), exact; "fail closed on everything ... silently fail." exact (line 6909); the two other quotes in the rule exact. Drift test (`python3 -I -m unittest discover -s tools`): 26 tests OK.

## Findings
Blocking
- F1: step 4 writes `sq-private/notes/HANDOVER-<date>.md`; today's file already exists (134 lines), so a literal run overwrites it silently, against "let nothing silently fail". Fix: add "if the file exists, read it first and write HANDOVER-<date>-<HHMM>.md; never overwrite".
Non-blocking
- F2: no rule for trivial sessions, not asking what to include, or suggest-not-auto-run (handover.md 106-121). Fix: add one line each to step 4.
- F3: `--tag` dropped. Fix: say `--tag LABEL` in $ARGUMENTS goes into the title comment, or ask Jackson to drop it.
- F4: `pgrep -fl server.py` matches claude-observer.py (dot wildcard); it also found a stale old-layout process (pid 14333, `app/server.py`, file no longer exists). Fix: `pgrep -fl 'backend/server\.py'`; add "list helpers you started from this conversation" since pgrep cannot see them.
- F5: step 3 does not name the project checks; `resume_note.py check` fails until `resume_note.py write` is run. Fix: point to the Squire AGENTS.md "Check your work" list and the spec-checks README; say a failing check blocks "ready".
- F6: step 6 criteria 2, 4, 5, 8, 10 have no command. Fix: name the file or command for each (for example active plan path, `find` of /tmp for needed files).
- F7: step 4 lacks the title line, the Important Files table form, and the temp path being outside the workspace for Squire. Fix: add the template title line and "table" wording.
