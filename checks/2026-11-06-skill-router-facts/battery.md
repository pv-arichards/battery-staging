# Battery facts for skill-router plan (read-only, gathered 2026-11-06)

B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness

## 1. B/tools/

`ls -la tools/` + `wc -l tools/*` (line counts):
bat_train.py 192 | check_commands_run.py 162 | check_merge.py 421 | check_named_skills.py 245 | copilot_check.py 926 | copilot_models.json 11 | harvest_his_words.py 296 | run_train_tests.py 38 | test_bat_train.py 230 | test_check_commands_run.py 84 | test_check_merge.py 2610 | test_check_named_skills.py 127 | test_copilot_check.py 1176 | test_harvest_his_words.py 503 | test_run_train_tests.py 91 | test_train_ledger.py 475 | test_train_watcher.py 544 | train_ledger.py 384 | train_watcher.py 338. Dirs: .harnesskit/, __pycache__/, fixtures/. Total 8853.

How each test is run (`grep -n "python3 -I|Run:|__main__" tools/test_*.py`):
- test_bat_train.py:2 "Run: python3 -I tools/test_bat_train.py"
- test_copilot_check.py:5 "Run:  python3 -I tools/test_copilot_check.py   (from battery-harness; `-m unittest` does not work under -I)"
- test_train_ledger.py:3 "Run:  python3 -I tools/test_train_ledger.py   (from battery-harness)"
- test_train_watcher.py:6 "Run: python3 -I tools/test_train_watcher.py"
- test_check_merge.py:15 "Run: cd tools && python3 -m unittest test_check_merge -v" (differs; runs the script via subprocess, line 14)
- test_check_named_skills.py, test_check_commands_run.py, test_harvest_his_words.py, test_run_train_tests.py: no Run line in grep; each ends with `if __name__ == "__main__":` (test_check_named_skills.py:126, test_check_commands_run.py:83, test_harvest_his_words.py:502). Suite runner tools/run_train_tests.py:10-14 runs every test as `[sys.executable, "-I", tools/<name>]`.

Ran (cwd = B):
- `python3 -I tools/test_check_commands_run.py 2>&1 | tail -5` -> `Ran 10 tests in 0.006s` / `OK` (0.1 s total).
- Also `python3 -I tools/test_check_named_skills.py 2>&1 | tail -5` -> `Ran 13 tests in 4.795s` / `OK`.
Fastest pick: test_check_commands_run.py.

Code style (tools/check_named_skills.py:22-27, tools/check_commands_run.py:26-29, tools/train_ledger.py:35-44, tools/run_train_tests.py:4-6):
- stdlib only (imports: functools, glob, json, os, re, sys; train_ledger adds argparse, fcntl, secrets, subprocess, tempfile). No third-party imports seen.
- argparse: used in train_ledger.py (line 35, class Parser(argparse.ArgumentParser) line 60). NOT used in check_named_skills.py (hand-parses sys.argv, lines 224-225) nor check_commands_run.py (no argparse import).
- exit codes: `sys.exit(main())` (check_named_skills.py:245, check_commands_run.py:162, train_ledger.py:384). check_named_skills --text returns 1 if missing else 0 (line 231); hook mode always returns 0 and prints a block-decision JSON on failure (lines 235-238). train_ledger: failures print BLOCKED and exit 1 (train_ledger.py:8-9). run_train_tests.py:2-3: exits 0 only when all pass.
- header: module docstring giving purpose, a "Why:" paragraph with dated Jackson quote + doc URL / spec reference, how it is wired, then a "By hand:" line with the run command. Test header has "Run: python3 -I tools/test_x.py". test_train_ledger.py:463-468 asserts the source contains "python3 -I" and a "By hand:" line (spec "Code style": stdlib only, run as python3 -I, has "By hand:" line, precedent check_named_skills.py).
- fail closed is the stated principle (check_named_skills.py:6-13, :235).

Style sample, tools/check_named_skills.py:1-21 (verbatim):
```
"""Find every skill Jackson names in a message (`/name` or `/plugin:name`) and refuse to go on if one cannot be found.

Why: on 2026-11-02 Jackson named `/handoff` and `/supermatt:handoff`; both were on this Mac, but their files set
`disable-model-invocation: true`, which "removes the skill from Claude's context entirely"
(https://code.claude.com/docs/en/skills, "Hide individual skills"). The agent said "not available" and moved on.
Jackson: "when things like this happen, i must be notified immediately. fail closed on everything should be applied
everywhere. let nothing silently fail."

Run as a Claude Code UserPromptSubmit hook (it reads the hook's JSON on standard input):
  - every named skill found: it adds a note for the agent with each skill's file, and says which ones are hidden from
    the agent's skill list, so the agent reads that file and follows it;
  - any named skill not found, or this script itself fails: it blocks the message and shows Jackson why, with his
    message text, so nothing is lost (fail closed).
Wired as a UserPromptSubmit command hook with `"onFailure": "block"`, so a crash or timeout blocks the prompt
(hooks.md:949). A failure inside the script prints the block decision as JSON and exits 0 (hooks.md:806).
UserPromptSubmit also fires for helper reports, scheduled tasks and other sessions' messages (hooks.md:1474-1477);
those are not Jackson's words, so prompts that carry those wrappers are skipped (NOT_HIS).
Hook output format: hooks.md "UserPromptSubmit decision control" (hooks-build/research/source/hooks.md).

By hand:  python3 -I tools/check_named_skills.py --text "use /handoff and /supermatt:handoff"
"""
```
Note: it is already a UserPromptSubmit hook script (reads JSON on stdin, emits additionalContext). It is a precedent for a router hook. NOT ESTABLISHED: where it is wired (no B/.claude/settings.json exists; see 4). Not searched in ~/.claude/settings.json or plugin hooks.

## 2. tools/check_named_skills.py

What it does (docstring :1-21; code :160-241): extracts `/name` / `/plugin:name` tokens from text (NAME regex :43, names_in :47-59; code fences stripped :44,:50), finds each on disk, reports found/missing. Hook mode (stdin JSON, key "prompt", "cwd") returns additionalContext listing each skill file (hook_output :194-220) or a block decision when any is missing (:204-209). Prompts starting with helper/system wrappers are skipped (NOT_HIS :189-191, checked in first 400 chars :195). Built-in commands (BUILT_IN :31-38) pass.

Arguments (main :223-241): only `--text <words...>` (joins args[1:], :225-226). No argparse; `--help` is NOT a flag: running `python3 -I tools/check_named_skills.py --help` fell through to stdin-JSON mode and printed `{"decision": "block", "reason": "check_named_skills.py failed (JSONDecodeError: Expecting value: line 1 column 1 (char 0)); message stopped so nothing is skipped."}`, exit 0. So `--text` is the only manual flag.

Exit codes: `--text`: 1 if any missing else 0 (:231). Hook mode: always 0 (:238, :241); block is conveyed in JSON on stdout.

How it finds a skill (find :131-151):
- name with ":" -> plugin lookup: plugin_roots (:75-94) globs plugin.json under ~/.claude/plugins/cache|marketplaces|synced and ~/Library/Application Support/Claude/local-agent-mode-sessions (:78-83); plugin_skill_files (:110-123) maps skills/*/SKILL.md and commands/*.md by folder name and frontmatter name (lowercased).
- bare name -> skill_dirs (:97-106): ~/.claude/skills, ~/.claude/commands, and .claude/skills + .claude/commands from cwd up to home; looks for <dir>/<name>/SKILL.md or <dir>/<name>.md (:144-147); then bundled skills under /private/tmp/claude-*/bundled-skills and ~/.claude/bundled-skills (:128, :148-150).
- hidden = frontmatter `disable-model-invocation: true` (:183).
- The match is by file existence only; it does not read skill content beyond the first 4000 bytes of frontmatter (:65).

Command run (cwd = B), exit code 0, full output:
```
found  /reasoning-services:reasoning-guide: /Users/andre.richardson/.claude/plugins/cache/reasoning-services-marketplace/reasoning-services/2.4.0/skills/reasoning-guide/SKILL.md
found  /jx-research: /Users/andre.richardson/.claude/skills/jx-research/SKILL.md
found  /agent-protocols:spec-driven-development: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/spec-driven-development/SKILL.md
found  /anthropic-skills:doubt-driven-development: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/5b5b8580-af83-41cd-8518-616b0baf2269/3cae0860-a21e-48c1-8f97-df33f58e8069/skills/doubt-driven-development/SKILL.md
found  /agent-protocols:source-driven-development: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/source-driven-development/SKILL.md
found  /bat-incremental-implementation: /Users/andre.richardson/.claude/skills/bat-incremental-implementation/SKILL.md
found  /sdlc-assist:planning-and-task-breakdown: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/planning-and-task-breakdown/SKILL.md
```
(Raw output also saved at /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/6a295511-9676-48bc-b11f-ba98021582dc/scratchpad/cns.out. R above = "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions".)

Per-skill (path, `wc -l`, steps). Counts by `grep`; "numbered" = lines matching `^[0-9]+\. `, "Step heads" = headings containing "step", "checklist" = `- [ ]` lines (all of the file / under the Verification heading).
1. reasoning-services:reasoning-guide: .../reasoning-services/2.4.0/skills/reasoning-guide/SKILL.md, 86 lines. No steps: 0 numbered, 0 step headings, 0 checklist. Structure is "## Decision Tree" (line 10), "## Anti-Patterns" (47), "## Key Principle" (70), "## Output Handling" (74), "## Trigger Reference" (80).
2. jx-research: /Users/andre.richardson/.claude/skills/jx-research/SKILL.md (symlink -> B/.claude/skills/jx-research), 85 lines. "## Steps (every use)" (line 16) has 10 numbered steps (1-10) plus an unnumbered-lettered 8b (line 36) = 11 items. Each tagged "(reminder)" or "(enforced)". 0 checklist.
3. agent-protocols:spec-driven-development: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/.../plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/spec-driven-development/SKILL.md, 200 lines. No "Step" headings; 4 phases under "## The Gated Workflow" (line 22): Phase 1 Specify (34), Phase 2 Plan (131), Phase 3 Tasks (143), Phase 4 Implement (161). 15 numbered lines in file (includes sub-lists). "## Verification" (192) has 5 checklist items (6 in whole file).
4. anthropic-skills:doubt-driven-development: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/.../skills/doubt-driven-development/SKILL.md, 192 lines. 5 "### Step" headings under "## The Process" (39): Step 1 CLAIM (50), 2 EXTRACT (59), 3 DOUBT (69), 4 RECONCILE (125), 5 STOP (136). "## Verification" (183) has 9 checklist items (14 in whole file). 10 numbered lines total.
5. agent-protocols:source-driven-development: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/.../plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/source-driven-development/SKILL.md, 194 lines. 4 "### Step" headings under "## The Process" (27): Step 1 Detect Stack and Versions (38), 2 Fetch Official Documentation (63), 3 Implement Following Documented Patterns (97), 4 Cite Your Sources (122). "## Verification" (183) has 8 checklist items.
6. bat-incremental-implementation: /Users/andre.richardson/.claude/skills/bat-incremental-implementation/SKILL.md (symlink -> B/.claude/skills/bat-incremental-implementation), 245 lines. "## The Increment Cycle" (21) has 5 numbered items (lines 36-40: Implement, Test, Verify, Commit, Move to next slice). Also "## Increment Checklist" (199) 7 checklist items and "## Verification" (237) 5 items (12 checklist total). Rules 0, 0.5, 1-5 are headed "### Rule" not steps.
7. sdlc-assist:planning-and-task-breakdown: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae.../rpm/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/planning-and-task-breakdown/SKILL.md, 257 lines. 5 "### Step" headings under "## The Planning Process" (22): Step 1 Enter Plan Mode (24), 2 Dependency Graph (35), 3 Slice Vertically (57), 4 Write Tasks (79), 5 Order and Checkpoint (106). "## Verification" (242) has 8 checklist items (27 checklist lines in file including plan-template boxes).

## 3. Agents

`ls -la B/.claude/agents ~/.claude/agents`: B/.claude/agents has 11 regular files (not links). /Users/andre.richardson/.claude/agents has 11 symlinks, each -> /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/agents/<same name> (jx-council, jx-finder, jx-fixer, jx-investigator, jx-refuter, jx-runner, station-build, station-challenge, station-check, station-plan, station-research). No other files in ~/.claude/agents.

Frontmatter as written (`awk` over first `---` block, plus `sed -n 1,12p`). Every file has `model: sonnet`; station-* also `effort: medium`.
| file | name | tools | skills | model |
|---|---|---|---|---|
| jx-council.md | jx-council | Read, Grep, Glob | (none) | sonnet |
| jx-finder.md | jx-finder | Read, Grep, Glob | (none) | sonnet |
| jx-fixer.md | jx-fixer | Read, Grep, Glob, Edit, Write | (none) | sonnet |
| jx-investigator.md | jx-investigator | Read, Grep, Glob | (none) | sonnet |
| jx-refuter.md | jx-refuter | Read, Grep, Glob | (none) | sonnet |
| jx-runner.md | jx-runner | Read, Bash | (none) | sonnet |
| station-build.md | station-build | Read, Grep, Glob, Write, Bash | agent-protocols:incremental-implementation; karpathy-guidelines | sonnet |
| station-challenge.md | station-challenge | Read, Grep, Glob | (none) | sonnet |
| station-check.md | station-check | Read, Grep, Glob, Bash | code-review | sonnet |
| station-plan.md | station-plan | Read, Grep, Glob, Write | agent-protocols:spec-driven-development; sdlc-assist:planning-and-task-breakdown; karpathy-guidelines | sonnet |
| station-research.md | station-research | Read, Grep, Glob, Write, Bash | jx-research; agent-protocols:source-driven-development | sonnet |

ALL 11 list `tools` and NONE lists the `Skill` tool. So none of them can invoke a skill by tool; the 4 with a `skills:` field (station-build, station-check, station-plan, station-research) preload skills via frontmatter instead. NOT ESTABLISHED: whether preloaded `skills:` works without the Skill tool (not checked against docs this turn).
Note: station-build lists `agent-protocols:incremental-implementation`, not `bat-incremental-implementation`.

## 4. Settings

- B/.claude/settings.json: does NOT exist (`ls: .claude/settings.json: No such file or directory`).
- B/.claude/settings.local.json: exists (99 bytes), full content:
```
{
  "claudeMdExcludes": [
    "/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md"
  ]
}
```
No hooks in either. Hooks configured at B level: none. NOT ESTABLISHED: hooks in ~/.claude/settings.json, plugin hooks, or jackson-richards/.claude (not checked, outside the scope asked).

## 5. Git (read-only)

`git -C B branch --show-current` -> `chore/setup-supermatt-10x`
`git -C B log --oneline -3`:
```
199f636 fix(skills): push feature branch, route tickets through implement and ship-pr, gate merge on verification, add licences
cfa66ee chore(skills): add edited 10x and supermatt skill copies, supermatt setup docs, agent instructions
7b8f161 first commit
```
`git -C B status --short`: modified ` M AGENTS.md`, ` M README.md`, ` M docs/agents/issue-tracker.md`; untracked: .DS_Store, .claude/agents/, .claude/handoff-nudge-state.json, .claude/handoffs/, .claude/skills/{bat-code-review-workflow,bat-incremental-implementation,jx-audit-tree-shake,jx-handoff,jx-logic-checking-hindsight-bias,jx-logic-context-switcher,jx-logic-decision-matrix,jx-logic-exploring-thought-graphs,jx-logic-proving-with-logic,jx-logic-reasoning-chain,jx-logic-reasoning-guide,jx-logic-red-teaming-ideas,jx-logic-refining-iteratively,jx-logic-sequential-thinking,jx-logic-structured-reflection,jx-prompt-refining,jx-query,jx-render-pixel-art,jx-research}/, .claude/workflows/, .enola/, .harnesskit/, GLOSSARY.md, docs/adr/, docs/ideas/, docs/ideation/, docs/intent/, docs/specs/, jx-practice/, memory/, pv-engineering/, tools/.
Consequence: tools/, GLOSSARY.md, .claude/agents/ and the new skills are all UNTRACKED (not in any commit).

## 6. GLOSSARY.md

`grep -n -i "router\|gate\|hook\|skill map" B/GLOSSARY.md` -> only one line:
`18:One stage of a train, with an entry gate and an exit gate.`
(That is inside the "station" entry context; it is not an entry for gate.) No entry for router, hook or skill map. GLOSSARY.md is untracked (see 5).
