# Piece 1 findings R1-1, R1-6, R1-27 (reads): helper report, key facts as returned
Helper: Sonnet, medium, read-only, session dbd0ca46, 2026-11-10. UNCHECKED.
## R1-1 stands
- Glean server instructions (loaded in session; copies only in session logs): "If a user asks about a document they cannot access, results will be empty - this is expected behavior, not an error."
- Slack, Teams, GitHub, Confluence empty/filtered behaviour: UNVERIFIED (no docs opened; github and atlassian plugins need /mcp sign-in).
- Squire precedent: squire-dashboard/workspace/scratch/DL1-appendix-A-defects.md line 141 (X12) "records 'incomplete' and shows it; never 'nothing new'"; old Squire app/refresh.py line 60 INCOMPLETE tuple, lines 216-238 per-source ok/partial, line 246 partial state; old Squire README.md line 8 red banner.
- Proposed: reachable = opened read-only, content matches what the prompt names, quote kept as proof; empty/filtered/error/cut short/mismatch = NOT READ, reported at top of stop 1 with method, time, exact answer.
- QUESTION FOR JACKSON: is NOT READ a reason under "not reachable" or a third mark? Read-only test call per source in stop 1?
## R1-6 stands
- `cd /Users/andre.richardson/squire && find . \( -name .git -o -name node_modules \) -prune -o -type f -print | wc -l` = 184 files, 42 folders, 4,494,832 bytes (2026-11-10). Folder is live; re-count at read time.
- Proposed: save the file list first; report "opened N of M"; unopened-file functions NOT READ; never complete unless N = M or Jackson rules files out.
- QUESTION FOR JACKSON: all 184 files (incl. 11 .vtt, 9 .pyc, logs) or only code, docs, config?
## R1-27 partly
- Guard = battery-harness/tools/train_watcher.py (message line 548; allowed_roots lines 113-128; DEFAULT_READ_ROOTS line 86); wired only in the six jx-* agent files (e.g. .claude/agents/jx-refuter.md lines 8-25); not in any settings.json; bat-code-review-workflow SKILL.md line 101.
- Helper (not jx) read old Squire and Downloads with no block. Main-agent permission prompt: UNVERIFIED.
- QUESTION FOR JACKSON: approve a permission prompt for those reads, or copy old Squire into the paperwork folder first?
