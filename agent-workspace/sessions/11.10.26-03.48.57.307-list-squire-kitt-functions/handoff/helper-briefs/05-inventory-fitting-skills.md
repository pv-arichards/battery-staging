Sent 2026-11-10 16:53:07 local (21:53:07 UTC) | model: sonnet | effort: high | agent type: general-purpose | agent id: a19d897168b8a2070 | finished flag in its meta file: True

Read-only research on local files. Do not edit, create, move or delete anything except your one notes file. No git write commands. No web.

Goal: build a factual inventory of the "skills" (instruction files named SKILL.md) installed on this Mac that fit the job of finishing an HTML slide deck. The job's remaining steps are: (a) judge the look of 78 slides in a browser at several window sizes, (b) fix front-end layout faults (a right-hand scrolling sidebar, cut-off text, empty areas, text size), (c) fix wording so it is plain and matches its sources, (d) write tests that fail first, (e) split work into small pieces, (f) plan and review the plan, (g) have a separate reviewer check work and leave a receipt, (h) research facts with proof, (i) ask the client questions as multiple choice, (j) challenge one's own drafts, (k) write a handoff, (l) keep the agent's context small and correct.

Step 1. Find the skills. Run:
find /Users/andre.richardson/.claude/skills /Users/andre.richardson/Documents/jackson-richards/.claude/skills /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills -maxdepth 2 -name SKILL.md 2>/dev/null | sort
Also run: find /Users/andre.richardson/.claude/plugins "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions" -name SKILL.md 2>/dev/null | sort   (plugin and app skills; there will be many).
Report the counts for each place. Note that ~/.claude/skills entries may be links; `ls -l` shows where each points.

Step 2. Read IN FULL (every line, not a skim) the SKILL.md of each of these, wherever it is found (search by folder name; if two copies exist say which paths and whether they differ by `diff -q`):
bat-code-review-workflow, planning-and-task-breakdown, incremental-implementation, jx-logic-sequential-thinking, test-driven-development, frontend-ui-engineering, web-design-guidelines, webapp-testing, browser-testing-with-devtools, playwright-cli, jx-research, jx-query, jx-logic-red-teaming-ideas, doubt-driven-development, claims-verification, jx-handoff, context-engineering, source-driven-development, debugging-and-error-recovery, code-review-and-quality, jx-audit-tree-shake, spec-driven-development, deep-learn, bat-anti-sycophancy, using-agent-skills.
Also read in full these plugin/app skills if found (search the two plugin places for a folder of this name): design-critique, accessibility-audit, design-elevation, ux-writing (design-skills plugin); critique, polish, audit, arrange, typeset, clarify, normalize, taste-design, visual-design-foundations, frontend-design (ultrapowers-dev), writing-enforcer, claim-boundary-checker (writing-quality), artifact-design.
Then scan the names and one-line descriptions (the "description:" line at the top of each file) of ALL other skills found in step 1 and list any other that clearly fits steps (a) to (l), and read those in full too.

Step 3. For each skill read, record in the notes:
- name, full path(s), and the "description:" line quoted exactly
- which of steps (a)-(l) it serves
- its required steps in order, each quoted or closely tied to the file's own heading names (point by heading name, never by line number)
- anything it says must happen BEFORE work starts and anything it says must be true before work is called done (quote exactly)
- any tool, script or other file it needs, and whether that file exists on disk (check with ls)
- any setting that hides it from the agent's skill list (a line `disable-model-invocation: true`)
- any conflict between two skills (for example two different rules for how to review)
If a skill named above cannot be found, say so and list where you searched.

Step 4. End the notes with a table: step (a)-(l) → the skills that serve it → the one-line reason, from the file's own words. Do not rank or recommend; facts only. Mark anything reasoned rather than read as "(inferred)". Plain, nontechnical words.

Save notes to /Users/andre.richardson/Documents/jackson-richards/research_notes/KITT deck handoff status/skills_inventory.md
End your final message with a "Not done" list: every file you did not read in full and why.
