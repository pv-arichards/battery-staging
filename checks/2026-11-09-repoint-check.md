# Check receipt: repoint of line-number pointers to AGENTS.md rule names

Verdict: PASS
Blocking count: 0
Non-blocking notes: 4 (listed at the bottom)

Checker: Sonnet helper, effort medium, read-only except this file. No git writes.
Date: 2026-11-09
Backups checked: /Users/andre.richardson/Documents/jackson-richards/backups/repoint-2026-11-09/ (17 files; router spec.md and plan.md live at battery-harness/docs/specs/2026-11-06-skill-router/)
Method: scripts run this session (scratchpad chk.py, wd.py, map.py) plus direct file reads. Every claim below comes from that output.

## (A) Only pointer text changed: PASS
- Line counts of backup and live file are equal for all 16 pointer files (no insert or delete).
- Word-level diff of all 55 changed lines (every file except AGENTS.md): each changed segment is one of these pointer edits:
  - `AGENTS.md:<n>` (or `AGENTS.md:<a>-<b>`, `, :<n>`, `(line 61)`) replaced by `AGENTS.md rule "<heading>"`, `AGENTS.md rules "<h1>", "<h2>"`, or `Squire AGENTS.md section/rule "<name>"`.
  - The old parenthetical heading `("<old heading>")` that followed a number dropped, because the name is now the pointer itself.
  - The old renamed heading words replaced by the new heading words (`drafts` to `rounds`; "No guess without a reason it could not be sourced" to "Only tested, sourced facts").
- No other wording changed. Prefixes (`B/`, `battery-harness/`, backticks) kept.
- Edge cases read by eye: review-round-1.md line 119 keeps the `(line 182)` that points at a different file (correct); hook-research.md line 112 now reads `` `battery-harness/AGENTS.md` rule "Rubrix is retired" `` (backtick placement fine).
- Restart review-checklist.md (two helpers): lines 5, 28, 29 are the only changes, all pointer changes.
- AGENTS.md: see (E).

## (B) Named headings exist: PASS with note
- Script collected every quoted name after `AGENTS.md rule/rules/section` in all battery-harness .md files (excluding .git, memory, .enola) and compared to the `#` headings of the current rules files.
- Battery names: all exact matches to a heading in battery-harness/AGENTS.md, including "Issue tracker", "Plans pass review in three rounds at most", "Only tested, sourced facts", "Rubrix is retired", "Put every question in one place".
- Squire names: "Squire: agent map", "Before you start", "Git writes wait for Jackson's yes" all exact headings in pv-engineering/squire-dashboard/AGENTS.md (lines 1, 125, 41).
- Note 1 (prefix, not full heading): "Small pieces" (router plan.md 5 places, router spec.md 2 places) and "Anthropic's advice wins" (router spec.md line 115) are the start of the real headings "Small pieces, never the whole thing at once" and "Anthropic's advice wins, with Jackson's approval". The old parentheticals were cut the same way, so this copies the old text; a script looking for the exact heading would miss them. Fix: replace with the full heading in those 8 places.

## (C) Mapping right for the date: PASS with note
Layouts rebuilt from backups/AGENTS.md.before-2026-11-09-questions (current-morning layout, "Addy Osmani skills" at 19, Helpers 53, Git 57, Plans 61, client 65) and the same minus 4 for lines after 22 (the Nov 2 to Nov 9 layout: Helpers 49, Git 53, Plans 57, client 61; this matches the facts given and the body-line pointers :51 :55 :59 :63).
- Script mapped every old number in 54 pointer changes (Battery pointers only) to the heading above it in the layout implied by the file, then compared to the new name:
  - Old layout, all match: router spec.md and plan.md (Nov 6), bat-code-review-workflow spec/task_plan/todo, bat-anti-sycophancy hook-research.md, copilot-wrapper review-checklist, copilot-secondary, skill-map-research brief and review-round-1, restart plan-draft-1.
  - New layout, all match: restart plan.md (all 8 pointers on line 31 plus lines 3, 42, 43, 61, 81), plan-draft-2.md (lines 25, 37, 51, 70), restart review-checklist.md (lines 28, 29). Restart plan.md has every pointer checked, as asked.
- hook-research.md (dated Nov 9 but written on the old layout): grep for "hook" in the rules file hits exactly old-layout lines 75 and 115, which are "Fail closed; nothing fails silently" and "Rubrix is retired". The mapping is right.
- Renames: ":119" to "Only tested, sourced facts" and ":59" to "...three rounds at most" are correct.
- Note 2 (Squire pointers, layout not provable): alias-pieces-2026-10-31.md `:73` was mapped to Squire section "Before you start". In the oldest Squire layout I could open (backups/squire-AGENTS.md.before-2026-11-09), line 73 is "Put every question in one place", and "Before you start" is at line 125. Its content fits (the last bullet there says "Commits and pushes wait for Jackson's yes", line 137), and `:41` = "Git writes wait..." matches that layout. The Oct 31 Squire layout is not in the 10-31 tar backup (no AGENTS.md inside) and the repo has no git history, so the layout on Oct 31 is ⁱⁿᶠ. Fix: Jackson or the author confirms from memory or a transcript, otherwise leave as is (content match, non-blocking). data-hookup-rootcause `:3` to "Squire: agent map" is right (line 3 of the Squire file is the Confluence sentence).

## (D) Remaining AGENTS.md:<n> pointers: PASS
`grep -rnE "AGENTS\.md:[0-9]"` over battery-harness .md files (excluding .git, memory, .enola) finds exactly one hit: pv-engineering/squire-dashboard/sq-private/notes/his-words-all.md line 11254 (`AGENTS.md:78`, Jackson's saved words, left on purpose).
- Note 3 (outside the stated grep, not edited by this job): non-.md files still hold the pattern (docs/specs/2026-11-03-skill-map-research/prep/spike/station-map.json lines 20, 79, 105, 147, 167; sq-private/tools/spec-checks/quotecheck-later.py and quotecheck5-docs.py line 9; his-words-all.md.cache.json). Likely data and check scripts that read lines on purpose. Not judged. Fix: leave, or decide per file.
- Note 4 (other line-number forms the grep pattern does not catch): checks/addy-skills-install-receipt.md lines 26 and 68 ("AGENTS.md line 19", "line 21"); workspace/research/2026-11-09-how-can-agents-be-made-to-split-work-int/record.md line 96 ("AGENTS.md line 111"). Receipts and research records state a point-in-time fact. Fix: leave as dated records, or widen the new check to `AGENTS\.md[^a-z]{0,25}lines? [0-9]` and decide.

## (E) New rule "Point to rules by name": PASS
- `diff` backup AGENTS.md vs live: only lines 128-131 added (blank line, heading "### Point to rules by name", blank line, the paragraph). Nothing else differs. Heading at live line 129.
- The quote "updating so that we're not keeping old references that confuses you on how to do your job." appears word for word in /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/memory/jackson-answers-record.md line 393 (inside a longer quote of his; the rule quotes the tail exactly). The pick text "Update all, add a check" also appears in that file (1 match).

## Summary
Blocking: none. Fix before relying on a script check: Note 1 (use the full headings for "Small pieces" and "Anthropic's advice wins" in router plan.md and spec.md).
