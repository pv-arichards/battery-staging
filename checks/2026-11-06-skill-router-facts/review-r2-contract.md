# Round 2 review contract (draft 2) (adversarial)

Find what is wrong. Do not validate, do not summarize. Assume the author is overconfident. Report issues, or state explicitly that you found none after a thorough check.

Files:
- OUT = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router/ (spec.md, plan.md, review-checklist.md)
- Intent: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/intent/skill-router.md
- Record (the client's exact words and answers; record wins over the intent file): /Users/andre.richardson/.claude/plans/battery-skill-suite.md (router entries from line 228 to the end; earlier lines hold the approved success list, lines 43-74, and the core rule, line 91)
- Facts: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/ (env.md, battery.md, docs.md, earlier-work.md, probe-logging.md, probe-logs/, prototype.md)
- Saved Anthropic docs: /Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source/ and /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/sources/
- Battery rules: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md

Read your assigned FILE in full (every line) and your assigned checklist PART in review-checklist.md. Open every source you need to check a claim; quote bytes. Strictly read-only except writing your one findings file. No git writes, no settings changes, no live claude runs.

Each finding: severity (blocking / minor), the file:line in the reviewed file, the evidence (file:line you opened, or command output you ran), and a one-line fix. Rank blocking first.
Write findings to the path given in your prompt. Return: counts (blocking, minor) and the blocking list, one line each.

## Round 2 notes
- This is draft 2, rewritten whole after round 1 (round-1 receipts: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-review-r1-*.md; the drafter's map of fixes: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/draft2-selfcheck/findings-map.md). Confirm each round-1 blocking item in your part is truly fixed, then hunt for anything new.
- Things changed since draft 2 was written (2026-11-06), check the draft still holds: Jackson approved removing all rubrix hooks from ~/.claude/settings.json and rubrix pointers from ~/.claude/CLAUDE.md (done; backups in /Users/andre.richardson/Documents/jackson-richards/backups/rubrix-removal-2026-11-06/); Battery AGENTS.md gained rules at its end (rule is a requirement; Anthropic's advice wins with his approval; everything lives in the workspace; rubrix retired); his answer on add-on helpers that can't call skills is "Both" (refuse and tell him which helper got stuck; move work to Battery and built-in helpers; the refusal names the helper to use instead) — see the record's last ~30 lines.
- Write findings to the path in your prompt (r2 instead of r1).
