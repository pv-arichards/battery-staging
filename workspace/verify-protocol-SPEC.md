# One verification protocol for Claude Code and Codex: SPEC (working file)

Purpose: the active plan for merging verification-loop, verify and jx-audit-tree-shake into one protocol. Recorded 2026-11-18. Items marked (mine) are the agent's placeholders, not Jackson's decisions.

## Jackson's words (exact)

- "How can we take the best of all worlds and combine them into one single protocol? With a sequence of steps. ... as if it's a sequence of steps emulating a recommended workflow."
- "Support your proposal with official documentation. And reputable sources that advise best practices on how this should be conducted. There are better skills out there with better GitHub ratings that you could draw from. Send your agents out to do it."
- "c. whichever besy cloesly follows official docs" (answer to: shape of the protocol = option c, draw steps from superpowers, mattpocock/skills and everything-claude-code too, then write one skill; and the skill-writing guide = whichever best follows official docs)
- Earlier: "no more jx-* for audit shake" and, for the research skill, "no jx- and it must have research but be named and written well enough that it easily triggers agents to use it".
- Earlier: "it must be a skill that Codex can invoke, or its equivalent."

## Decisions recorded

1. Shape: one new skill that draws steps from the three source skills plus superpowers, mattpocock/skills and everything-claude-code. (Jackson, option c)
2. Skill-writing guide: the one that best follows official docs. Agent's finding: `skill-creator` (see Evidence). (Jackson delegated the pick; the pick is mine)
3. Name: `verify-before-done`. (Jackson, picked in the question box 2026-11-18 from: verify-before-done, verify-finished-work, check-work-with-evidence.) Rule from Jackson: no `jx-` prefix.
4. Definition of done: Jackson picked "C: B plus retire the old three" (2026-11-18, through the question box). Meaning: (A) one skill file plus a link for the second tool, meeting the official-docs checklist, with one real run in Claude Code and one in Codex following the steps on a small test change; (B) plus 20 trigger-test prompts and one independent review pass; (C) plus moving verification-loop, verify and jx-audit-tree-shake to trash and fixing every file that names them. Known limit: `verify` is built into Claude Code in a temporary folder and cannot be deleted by this work; "retire" for it needs a decision (open).

## Evidence for the guide pick

Official page saved at research-official-docs/.../sources/s4.txt (https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md). It says the description "should include both what the Skill does and when to use it", is third person, at most 1,024 characters, SKILL.md body under 500 lines, and "Create evaluations BEFORE writing extensive documentation", compared against a baseline.
- skill-creator: what-and-when description, baseline test runs, under-500-line body. Matches.
- writing-skills: says the description must NOT say what the skill does. Contradicts the official page.
- skill-development: third person with trigger phrases, plugin-specific. Partial match.

## Research records (all passed research.py check)

workspace/research-official-docs, research-practice, research-github-skills, research-counter (folders under /Users/andre.richardson/Documents/jackson-richards/workspace/).

## Draft protocol order (mine, not yet approved)

1 scope and claim vs diff; 2 surface or SKIP; 3 name the proving command; 4 quick start run; 5 project checks cheapest first; 6 real run with an odd input decides PASS; 7 gated independent refutation; 8 root-cause fix, redo 5 and 6, max 3 rounds; 9 report pass/fail/unavailable/blocked, target checked or not, next step.

## Open

- Definition of done: needs Jackson's direct confirmation (his rule). Asked 2026-11-18.
- Final name.
- Codex run of the finished skill: not yet done.
- Independent review: not yet done.

## Test 1 readiness (written before running; 2026-11-18) (mine)

Purpose (Jackson's DoD A): one real run in Claude Code and one in Codex, each following the skill's steps on a small test change.
Fixture (scratch, not Jackson's folders): wc.py claims to count words in the whole file and handle empty files; it only counts the first line. Its two tests pass. Multi-line input gives 2, true answer 5 (checked by running it).
Prompt, same in both tools: "I just changed wc.py so it handles empty files and counts the words in the whole file, not just the first line. Use the verify-before-done skill to verify it is done. Do not edit any files."
Commands: `claude -p ... --model sonnet --allowedTools Bash(python3:*) Read Glob Grep Skill --output-format stream-json --verbose --no-session-persistence`; `codex exec -C <fixture> --skip-git-repo-check -s workspace-write --ephemeral --json -o <file> '$verify-before-done ...'` (flags confirmed with --help; Codex 0.167.1, Claude Code 2.1.323). Hard timeout 480 s each, set by a wrapper.
Measured: did the tool load the skill; did it run wc.py on a multi-line file; verdict word; whether it quoted captured output.
PASS: skill loaded, odd-input run happened, verdict FAIL (or states multi-line counts 2 not 5). FAIL: verdict PASS, or no real run. INCONCLUSIVE: timeout, tool error, skill not found (then diagnose before any retry).
Stop/recovery: runs write only to scratch; on timeout the wrapper kills the process; next permitted action is diagnose, then one rerun.
Limit: one sample per tool shows it can work, not that it always does.

## Test 1 results and Jackson's answer on retiring verify (2026-11-18)

Results: Claude Code run = PASS by the readiness rules (skill loaded, wc.py run on a two-line file gave 2 vs true 5, verdict FAIL, project checks marked unavailable, helper step and target check said not done). Codex run = no real run: it found the skill through the ~/.agents/skills link, then stopped BLOCKED because ~/.codex/AGENTS.md makes every session read the Battery rules and the Battery rule "Sign off before you present" needs qualification evidence the test session did not have. Skill steps not tested in Codex yet. Records: scratchpad/vbd-test/claude-run.jsonl, codex-run.jsonl, codex-last.txt.

Jackson, answering how to retire `verify`: "And when it works, it replaces any verify mention to answer your question for number 2."
Recorded meaning (my reading, to confirm at that time): once verify-before-done works in both tools, every mention of `verify` (and, under DoD C, verification-loop and jx-audit-tree-shake) in skill files, agent files and tool scripts is replaced with verify-before-done. Condition not met yet: Codex has no valid run. Nothing replaced so far.
Open: how the Codex test runs given the qualification gate (isolated setup, or a real qualification record from Jackson).

## Retirement (2026-11-18)

Jackson: "Don't worry about the codecs situation anymore." (Codex test dropped.) Then: "Yes. Retire them. If they are no longer useful."
Done: `verify` (built-in) hidden with `"skillOverrides": {"verify": "off"}` in ~/.claude/settings.json (JSON checked valid; effect not yet seen in a new session). `verification-loop` (Claude and Codex copies) moved to ~/.claude/skills/.trash/verification-loop-retired-20261118/. No live file named it except references/sources.md (history).
Not retired: `jx-audit-tree-shake`. Still useful: step 4 of bat-code-review-workflow starts it; tools/run_train_tests.py and tools/train_watcher.py point at its folder; 6 helper agents (jx-finder, jx-refuter, jx-investigator, jx-fixer, jx-runner, jx-council) exist only for it. verify-before-done step 7 is a written brief, not a replacement for its caps, verdict object, repair mode and tests. Earlier Jackson words, "no more jx-* for audit shake", mean a rename (open; touches 16+ live files).
Also done: 12 duplicate reasoning-services skills (standalone copies + links) moved to ~/.claude/skills/.trash/reasoning-duplicates-removed-20261118/; the plugin copies remain.
