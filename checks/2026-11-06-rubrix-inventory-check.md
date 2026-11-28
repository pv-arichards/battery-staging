# Check receipt: rubrix inventory (2026-11-06)

Report checked: checks/2026-11-06-rubrix-inventory.md. Read-only; only this receipt written.

## Verdict: FAIL

The core is accurate: all three Stop hooks and the PreToolUse gate, their settings.json lines, their script behavior, the CLAUDE.md line numbers, the four command symlinks and the nine broken skill symlinks all check out. It fails the "find everything" standard because one live class of steering file was missed: auto-memory files for the WLU and jackson-dev projects. It also carries two false or loose claims.

## Confirmed (opened this session)

- settings.json:81 speak-style-gate, :85 len-backstop, :89 stop-verify, :128 gauntlet-gate. Entry ranges 79-82, 83-86, 87-90, 123-131 are exact. outputStyle "Jackson Voice" at :181.
- stop-verify.sh: header 3-5, grep at line 25, block JSON at 28, loop guard at 17-20. Matches the report.
- len-backstop.sh: log-only, stderr over 200 words. Matches.
- speak-style-gate.sh: form check logs only (message at line 47). The Follow-up/fix pairing check at 52-56 blocks. Matches.
- gauntlet-gate.sh: header 3-20, WLU scope at 47-50, RUBRIX_OFF at 30, exit-2 block. current-plan.md has "Cortex" 6x and "AGENTS.md" 3x, so the gate currently allows. Card LK 2468776793 confirmed.
- ~/.claude/CLAUDE.md: 73 lines. Every cited line (11-14, 16, 22, 25, 30, 39-42) is a rubrix or brocard hit. No other hits exist.
- ~/.claude/commands: exactly 4 symlinks (brocard-capture-rule, broker-worklog-status, init-card, rubrix-plan), targets as stated.
- ~/.claude/skills: 9 rubrix symlinks to `agentic/wlu/rubrix/...` are broken (that folder does not exist). caveman-compress is also broken and is not rubrix. Matches.
- output-styles/rubrix-voice.md is a symlink to rubrix/prism. WLU settings.local.json:115 "Rubrix Voice" and :54 rules-engine allow rule confirmed. ~/.claude/hooks has no rubrix-rules-engine.sh.
- WLU CLAUDE.md and AGENTS.md: 0 hits. jackson-dev/CLAUDE.md 27, instructions.md 8, rubrix/.claude/CLAUDE.md 8042 bytes. Matches. jackson-richards CLAUDE.md and engineer-direction CLAUDE.md: 0.
- Nothing rubrix in live ~/.claude/skills or agents (followed symlinks) or in Battery .claude/skills|agents.
- Quotes: lines 2841, 3633, 8692, 8849, 9692 exist with the stated dates. Quotes at 2402, 2407, 2281, 2330, 2446 exist with the stated dates. "rubrics should not be anywhere..." is not in his-words-all.md (grep "rubrics": no match), as the report says. 9725 is assistant text, as the report says.

## Findings

1. MEDIUM, MISSED live path: rubrix-steering auto-memory files that load as rules.
   - Location: `~/.claude/projects/-Users-andre-richardson-Desktop-ajcode-pv-pros-web-lightning-ui/memory/` (17 files with rubrix hits: MEMORY.md, feedback_rubrix_scope.md, feedback_precedent_first_enforcement.md, feedback_qq_at_all_times.md, project_brocard_broker.md, feedback_evidence_only_no_memory_basis.md, and others) and `-Users-andre-richardson-Desktop-ajcode-obsidian-jackson-dev/memory/` (5 files: MEMORY.md, project_rubrix_sole_user.md, feedback_locked_council_seat_names.md, feedback_component_logs.md, feedback_read_canon_before_asking.md).
   - Evidence: `grep -rli rubrix ~/.claude/projects | grep /memory/`. The report's Section D lists only the jackson-richards memory files, and B2 covers only the WLU `CLAUDE.local.md`. The report's exclusion rule covers transcripts, not memory files, and MEMORY.md loads at session start.
   - Effect: steers agents started in WLU or the vault, same class as B2.
   - Fix: add to B2 and the ranked list at item 6 or 7. Decide archive or edit with Jackson's yes.
2. LOW, FALSE claim: B2 says "`AGENTS.md:71` also matches the grep (a handoff pointer)". `grep -n -i rubrix AGENTS.md` returns only lines 113 and 115. Line 71 is handoff text with no rubrix. Fix: delete that sentence.
3. LOW, wrong word: Section D calls `~/.claude/hooks/{stop-verify,sentinel-vv,speak-style-vv-inject}.sh` "copies". They are symlinks to `jackson-dev/rubrix/hooks/`. Still unwired, so the conclusion (inert) holds. The `stop-verify.sh` one is the same file that settings.json:89 runs by its vault path. Fix: say "symlinks to the same vault scripts".
4. LOW, count: WLU `CLAUDE.local.md` has 15 matching lines (22 occurrences), not "16 hits". Fix: state 15 lines.
5. LOW, attribution: F lists line 8849 as "His words", but the text is the assistant's question ("About 63% ...") and his words are only the answer "Move to WLU (Recommended)". The B1 ruling reference is therefore his choice of the recommended option. Also, the "no double-firing hooks" wording is at 2402, not 2407 (2407 holds only "Reading is right"). Fix: split question from answer and fix the line pointers.
6. LOW, missed inert paths (not auto-loaded): `~/.claude/plans/*.md` (6 files), `~/.claude/context-mode/sessions/*-events.md` (2), `~/.claude/backups/2026-10-22-reset/{CLAUDE.md,settings.json}`, `~/.claude/backups/.claude.json.backup.*`, `jackson-richards/.claude/handoffs/predecessor-context-6356eff2-2026-11-04.md`, `battery-harness/.enola/facts.jsonl` (2 hits, derived data), `jackson-richards/memory/squire-work-order.md:17` ("Similar to the old R..."). Fix: list under D as inert.
7. INFO: Battery `memory/HANDOVER-2026-11-06-0139.md:132` records "his rubrix Write|Edit gate vs the router" as still open for Jackson. The report calls it historical; it is a live open decision tied to A4. Fix: cross-reference in A4.

## Blocking list

Only finding 1 blocks PASS (an incomplete inventory against the "anywhere it can steer" rule). Findings 2-7 are corrections.

## Missed live path into agents not in the report

Finding 1 only (WLU and jackson-dev auto-memory). The settings.json hooks, CLAUDE.md, commands, skills and output-styles were all complete. No further live hook wiring exists: only the 4 settings.json entries reference rubrix.
