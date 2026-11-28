Sent 2026-11-10 17:04:08 local (22:04:08 UTC) | model: sonnet | effort: medium | agent type: general-purpose | agent id: a664e0330c86a1f02 | started by helper a19d897168b8a2070 (file 05, depth 2) | finished flag in its meta file: True

Read-only research on local files. Do not edit, create, move or delete anything except the one notes file named below. No git commands. No web. Plain, nontechnical words. No emojis.

Goal: build a factual notes entry for each of 6 skill files (instruction files named SKILL.md), so a person can later pick which skill to use when finishing an HTML slide deck. The remaining job steps are: (a) judge the look of 78 slides in a browser at several window sizes, (b) fix front-end layout faults, (c) fix wording so it is plain and matches sources, (d) write tests that fail first, (e) split work into small pieces, (f) plan and review the plan, (g) separate reviewer who leaves a receipt, (h) research facts with proof, (i) ask the client questions as multiple choice, (j) challenge one's own drafts, (k) write a handoff, (l) keep the agent's context small and correct.

Read each file IN FULL (every line, using the Read tool; page with offset/limit if long; no skimming; no skipped section). Files (B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills):
1. B/interview-me/SKILL.md
2. B/jx-prompt-refining/SKILL.md   (also has a references/ folder: list file names, do not open)
3. B/jx-logic-refining-iteratively/SKILL.md
4. B/jx-logic-decision-matrix/SKILL.md   (has references/: list only)
5. B/jx-logic-reasoning-guide/SKILL.md
6. B/constraint-driven-development/SKILL.md   (has references/ and scripts/: list only; check that every script the SKILL.md tells the agent to run exists with ls)

For each skill write, in this exact layout (point to steps by the file's own heading names, never by line number):
### <n>. <name>
- Path: (full path)
- description: (the `description:` line quoted exactly, character for character)
- Serves: which of steps (a) to (l) it helps, with a short reason in the file's own words
- Required steps in order (quote or tie closely to the file's own heading names)
- Anything that must happen BEFORE work starts (quote exactly)
- Anything that must be true before work is called done (quote exactly; else "no done-list in the file")
- Tools, scripts, MCP servers, other skills or files it needs; check with ls/which whether each named file or command exists on disk
- Whether the file has a line `disable-model-invocation: true` (grep it)
- Anything in it that conflicts with these rules, only if you can quote it: (1) write tests that fail first; (2) never guess, every fact needs a source; (3) ask the client ONE multiple-choice question at a time, with each option carrying pros, cons and a fix per con; (4) the agent is not the client and must mark its own decisions "(mine)"; else "none found". Also say if its question rules differ from the others in this batch (for example interview-me vs the jx-query skill at B/jx-query/SKILL.md, which you need not read in full: just grep its "The shape of every question" lines).
- Size (wc -lc).
Mark anything you reasoned rather than read as "(inferred)". Facts only; do not rank or recommend.

Save your entries to /private/tmp/claude-501/-Users-andre-richardson--claude-spares-spare-D1ddDK/f8bf541e-d670-4ac4-bffa-9bcd9ee20a16/scratchpad/part_workflow_a.md (create it). Then call SubagentHandback with a short message: the notes path and a "Not done" list of every file you did not read in full and why ("none" if all six were read fully).
