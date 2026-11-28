# Check: jx-query and jx-prompt-refining path edits (2026-11-09)

Verdict: PASS
Blocking: 0
Checker: Sonnet helper, effort medium, read-only except this receipt.
Approved meaning (source: /Users/andre.richardson/.claude/plans/battery-skill-suite.md, last entry, "Map to Battery's files").

## Checks
- (A) PASS. `diff` of backups/*.before-2026-11-09-paths against the live files: jx-query changed only lines 8, 12, 27, 29, 31, 38, 53, 55, 66, 77, 79-81, 91, 93, 107, 122 (path text or "rulings line N" -> "laptop rulings line N"); jx-prompt-refining changed only lines 24, 33, 50-52. No other text changed.
- (B) PASS. `grep -rn dsvgf` over both skill folders: no match. (Other laptop leftovers, see F, are not /Users/dsvgf paths.)
- (C) PASS. Exist: /Users/andre.richardson/.claude/plans/battery-skill-suite.md; battery-harness/AGENTS.md; battery-harness/memory/jackson-prompts/ (holds README.md); battery-harness/memory/HANDOVER-*.md (8 files; newest by name HANDOVER-2026-11-09-1803.md). The handover path is written as a glob `HANDOVER-*.md` with the word "newest", matching the approval.
- (D) PASS. Front matter (name, description) is not inside any diff hunk in either file.
- (E) FLAG, not blocking. jx-prompt-refining proof-mark list: the two marks "Read input has: decision-rulings.md" and "Read input has: current-decisions.md" became one mark "battery-skill-suite.md". Dropping the separate current-decisions.md mark is the author's own choice (mine), not Jackson's. Jackson's approval named only "rulings -> the record"; it did not say to merge two files into one. Needs his yes or a note in the plan record. Same for the in-text change in item 1 (two rulings paths became one).

## F. Text that still assumes the laptop setup (listed, not fixed)
jx-query/SKILL.md:
- Line 3 (front matter) "the Armoury way"; line 38 "Armoury coordinator role ('Start new Armoury coordinator')"; line 46-47 and 123 (M4) message target "Start new Armoury coordinator"; coordinator/main-agent/helper levels throughout (lines 38-55, 63, 93, 107, 121-123).
- Line 93: "armoury-reviewer helper". No file named armoury* found under ~/.claude or jackson-richards (find, depth 5); battery-harness/.claude/agents has jx-*/station-* only. Helper does not exist here.
- Lines 8 and 12: citations now say the laptop file is "not on this Mac" (marked as approved).
- Line 107: "rulings file"; M3 (line 122) requires an edit to battery-skill-suite.md, a plan file outside the workspace (conflicts with AGENTS.md "Everything lives in the workspace").
- Mark lists refer to "checked by M2/M3" scripts: no evidence these scripts exist on this Mac (not searched).
- examples.md not diffed (no backup given); not read for laptop text.
jx-prompt-refining/SKILL.md:
- Item 10 and the Prompt record block: "coordinator can save it" in memory/jackson-prompts/ (folder has only README.md).
- Line 33 "standing rule ... AGENTS.md line ... recorded in the rulings file".
jx-prompt-refining/references/helper-brief.md (not in the edit scope, still laptop):
- Line 7 "decision-rulings.md, M140"; line 16 "decision-rulings.md, Whole-view mechanism"; line 18 "decision-rulings.md, M020 in Roun..." (decision-rulings.md is the laptop file).
- Not read in full: instruction-text.md.
