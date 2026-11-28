# Round 1 review contract (adversarial)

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
