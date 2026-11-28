# Rubrix removal check, 2026-11-06

Verdict: PASS (one note, not a failure)

1. settings.json: valid (jq -e . passes), 0 "rubrix" matches. jq -S diff vs settings.json.before shows only 4 removed hook entries: gauntlet-gate.sh (Write|Edit matcher), speak-style-gate.sh, speak-style-len-backstop.sh, stop-verify.sh. No additions; all other hooks present.
2. CLAUDE.md diff: changes are only (a) rubrix "Full:" / "Rubrix model:" / registry pointers cut from the 4 verification rules, pre-mortem, Ask-never-assume, Self-describing names, Document-every-folder, Keep-canon-lean; (b) council Auditor line deleted; (c) TL Authority line deleted; (d) source-mark line lost only "— not to brocard content". Rule text before each pointer is byte-identical. 0 "rubrix" left.
3. MOVED.tsv: 38 rows. 38/38 sources gone, 38/38 destinations present. 14 symlinks preserved as symlinks (4 commands, 9 skills, rubrix-voice.md); 24 regular files (2 rules, 22 memory).
4. Live-load grep (settings*.json, CLAUDE.md, commands, output-styles, agents): no rubrix. skills top level: no rubrix-named entries; no new broken links except the pre-existing dangling ~/.claude/skills/caveman-compress -> ../../.agents/skills/caveman-compress (not in MOVED, not rubrix, outside scope, target missing). Leftover outside scope but inert: ~/.claude/rubrix-gates/ (gauntlet-gate.sh, rubrix-log.sh, current-plan.md); no hook references it now.
5. `claude --version` prints 2.1.316 (Claude Code); settings parse accepted. No session started.
