# Skills inventory for finishing the KITT HTML slide deck

Made 2026-11-10 by a read-only helper. Every fact below comes from a file opened this session or a command run this session. Anything reasoned rather than read is marked "(inferred)". Skill files are pointed at by heading name, never by line number.

Short names used below:
- BH = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness
- BHS = BH/.claude/skills
- JRS = /Users/andre.richardson/Documents/jackson-richards/.claude/skills
- AG = /Users/andre.richardson/.agents/skills (note: /Users/andre.richardson/.agents is itself a link to /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/global/.agents)
- HS = /Users/andre.richardson/.claude/skills

## Part 1. Where the skills are (counts)

Command run: `find <folder> -maxdepth 2 -name SKILL.md` (find does not follow links unless told to).

| Place | Count of SKILL.md found | Notes |
|---|---|---|
| /Users/andre.richardson/.claude/skills (no link-following) | 11 | Real folders only: code-review, codebase-to-course, coding-standard-review, grill-me, grilling, handoff, resolving-merge-conflicts, superplan, teach, writing-great-skills, youtube-to-ebook |
| Same folder, `ls -l` | 88 entries in all: 59 links to BHS (battery-harness), 17 links to ../../.agents/skills/... (examples: webapp-testing, web-design-guidelines, playwright-cli, karpathy-guidelines, find-skills), 11 real folders, and the `synced` folder (counted by `readlink`, run by me). Note: 59 BHS links = the 59 SKILL.md found in BHS |
| /Users/andre.richardson/.claude/skills/synced | 50 | Cowork-synced copies (deep-learn, docs, docx, pdf, pptx, skill-creator, web-artifacts-builder, xlsx, planview-pptx, etc.), 4 subfolders |
| /Users/andre.richardson/.agents/skills (with `find -L`) | 38 | Includes webapp-testing, playwright-cli, web-design-guidelines |
| JRS (jackson-richards/.claude/skills) | 2 | claims-verification, deep-learn |
| BHS (battery-harness/.claude/skills) | 59 | Includes all bat-*, jx-*, and the 25 Addy Osmani skills |
| /Users/andre.richardson/.claude/plugins | 5811 | Mostly duplicates: 2964 are under .trash, 726 under .staging, 427 under temp_git, 2579 contain "~g" copies. 743 distinct skill folder names |
| /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions | 770 | 421 under /rpm/, 258 under skills-plugin, 91 under cowork_plugins; 584 distinct folder names |

Not on disk anywhere I searched: `artifact-design` (a skill named in this session's tool list; `mdfind -name artifact-design` and a grep for "name: artifact-design" in ~/.claude and Application Support/Claude found nothing; also `find / -type d -name artifact-design` found nothing). It seems to be built into the Claude app (inferred).

Battery rule worth noting: BH/AGENTS.md "Edited skills" says to use BHS copies, "not the plugin originals (`/10x-Team:*`...)".

---

## Part 2. Skills read in full

### 1. bat-code-review-workflow
- Path: BHS/bat-code-review-workflow/SKILL.md (linked from ~/.claude/skills/bat-code-review-workflow). Only copy.
- description: "Runs finished work through Battery's review train in order (3 self-review rounds by the tree shake, then a read-only GitHub Copilot review, then Jackson's approval), all logged under one train run id so any run can be traced to its session, helpers and project. Use when code, a plan or spec, research, or a skill, hook or agent is finished and about to be claimed done or sent to Jackson. Not for work still being shaped."
- Serves: (g) separate reviewer and receipt; also (f) plan review (AGENTS.md "Plans pass review in three rounds at most" says each plan review round is a run of this train).
- Steps in order (its heading "Stations, in order"): 1 "A. Work arrives" (one file = one run); 2 "Open the run" (`python3 -I tools/train_ledger.py new-run --project ...`); 3 "Write the contract" (request.txt + criteria.txt); 4 "Self-review of ONE file" (3 rounds, via Workflow tool, scriptPath BH/.claude/skills/jx-audit-tree-shake/workflow.js); 5 "Record and route the review" (`tools/bat_train.py after-review`); 6 "Copilot prepare and your yes"; 7 "Copilot run"; 8 "Record and route Copilot's answer"; 9 "Your approval" (fingerprint, trace, wait for Jackson's new message, then `train_ledger.py approve`); 10 "Trace and report"; 11 "Z. Recorded done".
- Before work starts: "Every step is required; if one cannot be done, stop and tell Jackson at the top of your reply (AGENTS.md "Fail closed")." Contract: criteria "must be checkable by reading the files" because "Copilot is read-only and cannot run commands".
- Must be true before done: "Single run: the approval row exists. Job: `work-complete` passes". Approve is refused unless "the review passed, then the Copilot check passed, the fingerprint equals the one from station 5 ... the run is not waiting on Jackson, and the words are exactly one whole message he sent after the Copilot pass."
- Each review covers one file: Jackson quote in file: 'this should never happen anymore: "reviewed all 7 files at once"'. Many files: heading "Big work in pieces" (work-open, window, work-status, work-complete).
- Every Copilot send "needs Jackson's yes, written as 'yes' plus the run code".
- Needs (all checked with ls, exist): BH/tools/train_ledger.py, bat_train.py, copilot_check.py, train_watcher.py, test_bat_train.py, train_waits.json; BH/.claude/skills/jx-audit-tree-shake/workflow.js. It also needs the Workflow tool and a GitHub Copilot setup (not checked by me; Copilot run needs "checks/copilot-runs" etc. under BH).
- Hidden setting: no `disable-model-invocation` line.
- Notes: Its own "Done-test" is `python3 -I tools/test_bat_train.py` (not run by me).
- Cost/shape concern (read from file, not judged): a 78-slide deck is 1 HTML file or many; the train wants one file per run.

### 2. planning-and-task-breakdown
- Paths: BHS/planning-and-task-breakdown/SKILL.md (linked from ~/.claude/skills). Other copies in Application Support rpm plugin folders (plugin_01DpdPq66Rsq3m5tJQxkez9d, plugin_015Jd5L2zjednqzPtpNHDtGL) and plugin trash; diff against them is in Part 3.
- description: "Breaks work into ordered tasks. Use when you have a spec or clear requirements and need to break work into implementable tasks. Use when a task feels too large to start, when you need to estimate scope, or when parallel work is possible."
- Serves: (e) small pieces; (f) plan.
- Steps (heading "The Planning Process"): Step 1 "Enter Plan Mode" (read-only; "Do NOT write code during planning"; output is `tasks/plan.md` and a task list); Step 2 "Identify the Dependency Graph"; Step 3 "Slice Vertically"; Step 4 "Write Tasks" (template with Acceptance criteria, Verification, Dependencies, Files likely touched, Estimated scope); Step 5 "Order and Checkpoint" (checkpoints "after every 2-3 tasks").
- Sizes ("Task Sizing Guidelines"): XS 1 file ... "XL 8+ ... Too large — break it down further"; "An agent performs best on S and M tasks."
- Before work: "Never overwrite an incomplete plan. Before writing `tasks/plan.md` or `tasks/todo.md`, check whether they already exist and still contain unchecked tasks".
- Before-implementation checklist (heading "Verification"): every task has acceptance criteria and a verification step; dependencies ordered; tasks recorded in task list target; "No task touches more than ~5 files"; "The human has reviewed and approved the plan".
- Needs: ../../references/definition-of-done.md (exists at BH/.claude/references/definition-of-done.md). A `tasks/` folder: BH/tasks does NOT exist (ls checked) so the skill would create it ("Create the `tasks/` directory if it does not exist").
- Conflict note: the skill's default task list target is `tasks/todo.md`; BH/AGENTS.md "Issue tracker" says tickets are GitHub issues in `pv-arichards/battery` and specs are files in `docs/specs/`. The skill itself says an external tracker designated by AGENTS.md wins ("if the project's agent rules ... designate an issue tracker"). Whether the deck work counts as a Battery ticket is not stated (unknown).
- Hidden setting: none.

### 3. incremental-implementation
- Path: BHS/incremental-implementation/SKILL.md (linked from ~/.claude/skills). Copies also in Application Support rpm plugins.
- description: "Delivers changes incrementally in thin, verifiable slices. Use when implementing any feature or change that touches more than one file, or when picking up the next task from a plan. Use when rolling a change out behind a feature flag, when you're about to write a large amount of code at once, or when a task feels too big to land in one step."
- Serves: (e) small pieces; also (b)/(c) as the working loop.
- Steps (heading "The Increment Cycle"): 1 Implement the smallest complete piece; 2 Test; 3 Verify; 4 Commit; 5 Move to the next slice. Rules: "Rule 0: Simplicity First", "Rule 0.5: Scope Discipline" ("Touch only what the task requires"), "Rule 1: One Thing at a Time", "Rule 2: Keep It Compilable", Rules 3 to 5 (feature flags, safe defaults, rollback-friendly).
- Before: Rule 0 "ask: 'What is the simplest thing that could work?'". Red flag: "More than 100 lines of code written without running tests".
- Done checklist (heading "Verification"): "Each increment was individually tested and committed; The full test suite passes; The build is clean; The feature works end-to-end as specified; No uncommitted changes remain".
- Conflict: step "Commit" and "No uncommitted changes remain" vs BH/AGENTS.md "Git writes wait for Jackson's yes" (every commit needs his yes, per command). AGENTS.md rule is the closer, stricter instruction.
- Needs: ../../references/definition-of-done.md (exists). Refers to `git-workflow-and-versioning` skill (exists in BHS).
- Hidden setting: none. AGENTS.md says it "replaces Battery's older `bat-incremental-implementation`".

### 4. jx-logic-sequential-thinking
- Path: BHS/jx-logic-sequential-thinking/SKILL.md (+ references/STAGE-GUIDE.md, exists but I did not open it, see Not done).
- description: "Step-by-step reasoning with confidence tracking and contradiction checks. Use whenever each step depends on the last: debugging, planning, proofs, or any chain of claims."
- Serves: (e) splitting into steps / (f) planning chain (AGENTS.md "Small pieces, never the whole thing at once" names "the planning-and-task-breakdown, incremental-implementation and sequential-thinking skills at least").
- Steps: "Setting Up the Chain" (set `total_thoughts` first: 3-4 simple, 5-8 moderate, 10-15 deep); "Stage Structure" (Problem Definition -> Analysis -> Conclusion, or the 5-stage version); "Confidence Tracking" (0.0-1.0 per step); "Contradiction Detection"; "Output Interpretation" (`generate_summary`).
- Before: "Set `total_thoughts` before starting." "`clear_history()` ... Clear when switching to a genuinely different problem".
- Needs: runs "in an isolated MCP session via `sequential-thinking` server". The tools mcp__plugin_reasoning-services_sequential-thinking__process_thought, generate_summary, clear_history are in this session's deferred tool list (so the server is installed; not run by me).
- Hidden setting: none. Trailing "Trigger Reference" section says `jx-logic-reasoning-guide` acts on routing.

### 5. test-driven-development
- Paths: BHS/test-driven-development/SKILL.md (linked from ~/.claude/skills); other different-looking copies exist (superpowers 7.0.0 in plugins/cache, cowork synced, rpm plugins). See Part 3.
- description: "Drives development with tests using the red-green-refactor loop. Use when implementing any logic, fixing any bug, or changing any behavior. Use when you need to prove that code works, when a bug report arrives, or when you're about to modify existing functionality. Use when asked to add tests to a function, fix a bug in it or change its behavior, even when the code is pasted inline and the request does not mention tests."
- Serves: (d) tests that fail first; also (a)/(b) via its "Browser Testing with DevTools" section.
- Steps: "Discover the Stack First" (before the first test, find how this repo tests; "Never assume a default like `npm test`"); "The TDD Cycle": Step 1 RED "Write the test first. It must fail. A test that passes immediately proves nothing."; Step 2 GREEN; Step 3 REFACTOR; "The Prove-It Pattern (Bug Fixes)" (write a test that reproduces the bug before fixing).
- Done checklist (heading "Verification"): "Every new behavior has a corresponding test; The full suite passes, run with the repository's own test command ...; Bug fixes include a reproduction test that failed before the fix; Test names describe the behavior being verified; No tests were skipped or disabled; Coverage hasn't decreased (if tracked)".
- Also: "When NOT to use: Pure configuration changes, documentation updates, or static content changes that have no behavioral impact." (relevant: wording-only slide edits would fall under this exclusion; layout/behavior would not).
- "When to Use Subagents for Testing": a subagent writes the reproduction test without knowing the fix.
- Needs: ../../references/testing-patterns.md (exists). Chrome DevTools MCP for the browser section (see skill 7).
- Conflict with BH/AGENTS.md "Test what Jackson asked for": AGENTS.md demands each test name its source (decision number/spec/quote); the TDD skill does not mention that; they are additive, not contradictory.
- Hidden setting: none.

### 6. frontend-ui-engineering
- Path: BHS/frontend-ui-engineering/SKILL.md (linked). One copy also in rpm plugin_01DpdPq66Rsq3m5tJQxkez9d.
- description: "Builds production-quality, accessible, responsive user-facing UIs. Use when building or modifying interfaces and pages, creating components, implementing layouts, meeting WCAG accessibility requirements, managing state, or when the output needs to look and feel production-quality rather than AI-generated."
- Serves: (a) judging the look; (b) layout fixes (text size, overflow, responsive).
- Key sections: "Design System Adherence" > "Reference-led UI quality" (collect references; "Turn those decisions into a short design contract before implementation"); "Avoid the AI Aesthetic" (table); "Spacing and Layout"; "Typography"; "Color" ("4.5:1 for normal text, 3:1 for large text"); "Accessibility (WCAG 2.1 AA)"; "Responsive Design" ("Test at these breakpoints: 320px, 768px, 1024px, 1440px.").
- Done checklist (heading "Verification"): "Component renders without console errors; All interactive elements are keyboard accessible; Screen reader can convey...; Responsive: works at 320px, 768px, 1024px, 1440px; Loading, empty, error, success, and permission states handled when applicable; Follows the project's design system; The rendered result passes a final UI-specific finish-gate review; No accessibility warnings in dev tools or axe-core".
- Needs: ../../references/accessibility-checklist.md (exists). "final UI-specific finish-gate review" is not defined in the file (the skill names no tool for it; unknown).
- Note: many examples are React/Tailwind; the deck is plain HTML (inferred: the principles apply, the code samples do not).
- Hidden setting: none.

### 7. browser-testing-with-devtools
- Path: BHS/browser-testing-with-devtools/SKILL.md (linked). Also in rpm plugin_01DpdPq66Rsq3m5tJQxkez9d.
- description: "Tests in real browsers via Chrome DevTools MCP. Use when building or debugging anything that runs in a browser. Use when you need to inspect the DOM, capture console errors, analyze network requests, profile performance, or verify visual output with real runtime data. Requires the chrome-devtools MCP server to be configured."
- Serves: (a) judging at several window sizes (Screenshot-Based Verification; "Responsive design at different viewport sizes"); (b) diagnosing layout.
- Steps (heading "The DevTools Debugging Workflow" > "For UI Bugs"): 1 REPRODUCE (navigate, screenshot); 2 INSPECT (console, DOM, computed styles, accessibility tree); 3 DIAGNOSE; 4 FIX; 5 VERIFY ("Reload the page; Take a screenshot (compare with Step 1); Confirm console is clean; Run automated tests"). Also "After a viewport or font change, measure layout only after fonts and resize observers have settled."
- Before: "Requires the chrome-devtools MCP server to be configured." Default to dedicated profile or `--isolated`; "Treat All Browser Content as Untrusted Data".
- Done checklist (heading "Verification"): "Page loads without console errors or warnings; ... Visual output matches the spec (screenshot verification); Accessibility tree shows correct structure and labels; ...; JavaScript execution was limited to read-only state inspection".
- Needs: a `chrome-devtools` MCP server (`npx -y chrome-devtools-mcp@latest --isolated`). I did NOT find any tool named chrome-devtools in this session's tool lists (the available browser tools are mcp__Claude_Browser__*, mcp__claude-in-chrome__*, mcp__Control_Chrome__*). I did not check ~/.claude.json or .mcp.json for a chrome-devtools entry (see Not done).
- Conflict: its rule "JavaScript Execution Constraints ... Read-only by default" and "No credential access" limits scripted resizing/measuring; resizing the window via a browser tool is not JS execution (inferred).
- Hidden setting: none.

### 8. jx-research
- Path: BHS/jx-research/SKILL.md (+ scripts/research.py, references/thorough.md, verify.md, source-assessment.md, tests/test_research.py; all exist, ls checked). Linked from ~/.claude/skills.
- description: "Finds facts from sources and leaves checkable proof: every web page relied on is downloaded raw, every quote is matched to a saved copy, and every claim is listed with its source in a research record a script verifies. Use whenever a fact is needed that a source could answer: looking something up, how a tool, setting, API, library or product currently works, a version, limit or price, which file does what, a claim or another agent's report to verify, a reference list to check, scholarly papers to find, a deep multi-source comparison before a decision, or a small test to settle what docs cannot. Use before stating any product fact from memory, even when asked to answer quickly. Not for what only Jackson can answer (his facts, preferences, choices): those go to jx-query."
- Serves: (h) research with proof; (c) checking wording against sources.
- Steps (heading "Steps (every use)"): 1 look for earlier research (folder `RESEARCH_ROOT` else `./workspace/research`); 2 `research.py start "<question>" --success "..."`; 3 pick Quick / Thorough / Verify; 4 find the governing source; 5 keep every source (`research.py save <record> <address>` or `research.py file <record> <path>`); 6 write `record.md` in exact forms (`Q1 S1 "exact words"`, `C1 FACT [Q1, Q2]: ...`); 7 smallest real test if no source answers; 8 attack likely answer with `jx-logic-red-teaming-ideas`; 8b search for counter-sources; 9 `research.py check <record>` until PASS; 10 answer.
- Before: "If a source could answer it ... research. If only Jackson can ... use `jx-query`". "Summaries and memory are leads, not quotes ... If you did not open the source this session, the claim is UNKNOWN."
- Must be true before done: a line starting `PASS record_sha256=` from `research.py check` and no change to the record after it; each quote at least 20 characters and word-for-word in saved copy.
- Needs: python3 (found /opt/homebrew/bin/python3, 3.14.4) and curl (/usr/bin/curl) both exist. Records folder: BH/workspace/research exists (some records present).
- Conflict note: BH/AGENTS.md "Only tested, sourced facts" uses ˢʳᶜ/ⁱⁿᶠ marks; jx-research uses Q/C record lines. Different mechanisms; additive.
- Hidden setting: none.

### 9. jx-query
- Path: BHS/jx-query/SKILL.md (+ examples.md, exists, not opened; see Not done).
- description: "Asks Jackson a question the Armoury way and leaves proof it was asked. Use instead of any other grilling, interview or question skill, and instead of asking in plain chat. Use when Jackson says "grill me" or "grilling"; when a task leaves out something only Jackson can supply (a cutoff such as how old "old" is, which folder, what to keep, what he prefers); when an agent is confused, a brief contradicts itself, or two readings lead to different work; when a choice is his (scope, behaviour, cost, risk, anything hard to undo); or when another skill, such as the prompt refiner, hands over questions for him. Every level: helpers ask their launcher, main agents ask the coordinator, only the coordinator shows the question picker. Not for facts a source can answer (use the research skill) or choices a ruling already settles."
- Serves: (i) client questions as multiple choice.
- Steps (heading "4. Steps", all reminders): 1 Check first (rulings file); 2 Settle the facts; 3 List the decisions left; 4 Research the options, then run `jx-logic-decision-matrix` on them; 5 Write the question to section 3; 6 Fairness check (big decisions); 7 Send by level; 8 Wait.
- Question shape (heading "3. The shape of every question"): one decision per question; 2 to 4 options; every option carries "How it works:", "Pros:", "Cons:", "Fixes:", "Source:"; "The recommendation goes last" with label ending "(Recommended)"; "No 'Decide later' option"; no "none of these" option; plain words.
- Levels (heading "2. Your level decides where the question goes"): coordinator uses AskUserQuestion; main agent uses SendMessage to "Start new Armoury coordinator" with first line `QUESTION FOR JACKSON (jx-query):`; helper SendMessage to launcher.
- Before asking, all three must hold (heading "1. Is this a question for Jackson?"): "No source can answer it", "Nothing already settles it", "It is his".
- Needs: rulings file at /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/memory/jackson-answers-record.md (exists, 221813 bytes). The AskUserQuestion tool: it is NOT in my tool list this session (I am a helper; the file says helpers pass questions up). Its own text: "Today nothing enforces any rule in this skill."
- Conflict: this file's rule "The recommendation goes last" vs the picker tool's own wording (file admits: "an intended difference from the picker tool's own wording"). Also vs AGENTS.md "Put every question in one place" (end each reply with a "Questions for you" section AND put decisions in the question box); jx-query forbids "a list in your reply" ("Never put a question to Jackson as a list in your reply"). The two instructions pull different ways (AGENTS.md wants the section; jx-query wants only the picker). Unresolved in the files.
- Hidden setting: none.

### 10. jx-logic-red-teaming-ideas
- Path: BHS/jx-logic-red-teaming-ideas/SKILL.md (linked). Also copies under JR/checks/copilot-runs/.../work/.claude/skills/.
- description: "Default adversarial stance: attack every plan, claim and own draft before it ships, backing each challenge with evidence. Use on any non-trivial answer, design or decision."
- Serves: (j) challenge own drafts; (f) plan review.
- Steps: "Starting a Session" (`start_adversarial_analysis(idea, context, stakes)`; all three required; stakes must be concrete); "The Analyses" (`challenge_assumptions`, `run_premortem`, `attack_tree_analysis`, `analyze_argument_structure`, `generate_targeted_challenges`, `add_perspective`, `get_analysis`; "independent, not a required sequence"); "Synthesizing" (`synthesize_challenges(session_id)`: "Call this before reporting back.").
- Done: present results leading "with the challenges that would actually change the decision"; separate fatal/costly/annoying.
- Needs: "isolated MCP session via the `devils-advocate` server"; tools mcp__plugin_reasoning-services_devils-advocate__* are in this session's deferred tool list (not run by me).
- Hidden setting: none.

### 11. doubt-driven-development
- Path: BHS/doubt-driven-development/SKILL.md (linked). Another copy: Application Support/Claude/local-agent-mode-sessions/skills-plugin/5b5b8580-.../skills/doubt-driven-development/SKILL.md (differs? see Part 3).
- description: "Subjects every non-trivial decision to a fresh-context adversarial review before it stands. Use when you want every assumption cross-examined before proceeding, when stress-testing a plan for hidden failure modes, when correctness matters more than speed, when working in unfamiliar code, when stakes are high (production auth, security-sensitive logic, a high-stakes migration, irreversible operations), or any time a confident output would be cheaper to verify now than to debug later."
- Serves: (j) challenge own drafts; (g) a reviewer that did not write the work.
- Steps (heading "The Process", "Doubt cycle" checklist): Step 1 CLAIM; Step 2 EXTRACT (artifact + contract, "Strip your reasoning"); Step 3 DOUBT (fresh-context reviewer, adversarial prompt; "Pass ARTIFACT + CONTRACT only. Do NOT pass the CLAIM."); "Cross-model escalation" ("Interactive sessions: always offer. Never silently skip."; offer Gemini CLI, Codex CLI, manual, or skip); Step 4 RECONCILE (precedence: contract misread / valid + actionable / valid trade-off / noise); Step 5 STOP (trivial findings, "3 cycles completed", or user says "ship it").
- Before: "Loading Constraints": "Do NOT add this skill to a persona's `skills:` frontmatter"; designed for the main-session orchestrator. Not for "Mechanical operations (renaming, formatting, file moves)" or "One-line changes with obvious correctness".
- Done (heading "Verification"): each non-trivial decision named as a CLAIM; "At least one fresh-context review per non-trivial artifact"; reviewer got ARTIFACT + CONTRACT not the CLAIM; stop condition met; "In interactive mode, cross-model was explicitly offered".
- Needs: ../../references/orchestration-patterns.md (exists). Optional external CLIs: `gemini` found at /opt/homebrew/bin/gemini, `codex` at /Users/andre.richardson/.local/bin/codex (`which`; not run).
- Conflicts: (1) vs BH/AGENTS.md "Helpers run on Sonnet or Haiku" (the skill says nothing about model choice; fine) and "Never take a shortcut"; (2) the cross-model step sends the artifact to outside tools (Gemini/Codex) — the skill requires the user's authorization each time ("Each invocation is its own authorization"); AGENTS.md's Copilot rule also requires Jackson's yes per send. Consistent. (3) Review mechanism: this skill's 3-cycle ad hoc reviewer vs the Battery review train (skill 1) vs jx-audit-tree-shake (skill 21) — AGENTS.md "Each review round is a run of the review train ... never review a plan or any work with reviewers launched by hand." That sentence conflicts with doubt-driven's "invoke fresh-context reviewer" done by hand. The AGENTS.md sentence is for plans/work review; the doubt skill is "in-flight" per decision. Which wins for in-flight checks is not stated in either file (unknown).
- Hidden setting: none.

### 12. jx-handoff
- Path: BHS/jx-handoff/SKILL.md (+ UNDO.md, exists, not opened). Linked from ~/.claude/skills/jx-handoff.
- description: "Begins the handoff and compact workflow in one step: finds and reads all three handoff skills (agentic-council:handover, /handoff, /supermatt:handoff, two of which are hidden from the agent's skill list), writes one handoff that meets every requirement of all three, writes the before and after compact prompts, and checks Battery's ten ready-to-compact criteria. Use when Jackson types /jx-handoff, asks for a handoff, a compact, or to wrap up or park a session, or before any /compact. Fails closed: if any of the three skills cannot be found or read, stop and tell him."
- Also has `argument-hint: "What will the next session be used for? (optional)"`.
- Serves: (k) handoff; (l) context kept small (compact prompts).
- Steps (headings): "1. Find the three skills (fail closed)" (`python3 -I .../tools/check_named_skills.py --text "/agentic-council:handover /handoff /supermatt:handoff"`); "2. Read all three in full"; "3. Gather the state, from commands run now" (`tools/harvest_his_words.py <project private notes>/his-words-all.md`; git read commands; `pgrep`; run the project's checks); "4. Write one handoff that meets all three" (council template sections: Session Summary, What Was Done, Key Decisions Made, Pitfalls & Gotchas, Open Questions, Next Steps, Important Files, Session Context; "about 80 to 120 lines"); "5. Compact prompts" (`COMPACT-PROMPTS.md`, a Before and an After prompt); "6. Ready to compact?" (ten criteria in AGENTS.md "Ready to hand off or compact"; a fresh Sonnet helper checks and leaves a receipt in ~/Documents/jackson-richards/checks/).
- Must be true before done: "Say 'ready to compact' only when all ten hold; otherwise name each open one and what closes it." "Never overwrite a handoff".
- Needs (ls checked): BH/tools/check_named_skills.py (exists), BH/tools/harvest_his_words.py (exists), ~/.claude/skills/handoff/SKILL.md (exists), jackson-richards/checks/ (exists). The other two skills (agentic-council:handover, supermatt:handoff) are plugin skills; I did not open them (see Not done). "supermatt:handoff" is listed in this session's skill list as available.
- Hidden setting: this skill has none; it says two of the three skills it routes to ("/handoff", "/supermatt:handoff") are hidden — per BH/AGENTS.md "Ready to hand off or compact" they carry `disable-model-invocation: true`. I checked ~/.claude/skills/handoff/SKILL.md for that line (result in Part 4).

### 13. context-engineering
- Path: BHS/context-engineering/SKILL.md (linked). Other copies in rpm plugins (differ? Part 3).
- description: "Optimizes agent context setup. Use when starting a new session, when agent output quality degrades, when switching between tasks, or when you need to configure rules files and context for a project."
- Serves: (l) keep context small and correct; (k) "Restartable Session Boundaries".
- Key headings: "The Context Hierarchy" (rules files, spec, source files, error output, conversation); "Restartable Session Boundaries" ("A fresh session is safe at a completed task boundary, not at an arbitrary token count" and lists 5 things to persist); "Context Budget Management" ("Compact well before the host's limit"; what to cut first; what to protect; "Compress before dropping"; "Order for recency"); "Confusion Management" ("Do NOT silently pick one interpretation"; "If no precedent exists, stop and ask"); "The Inline Planning Pattern"; "Anti-Patterns" ("Context flooding ... Aim for <2,000 lines of focused context per task").
- Before: "Before editing a file, read it." Pre-task loading: read files to modify, related tests, one example of similar pattern, type definitions.
- Done (heading "Verification"): rules file exists; output follows patterns; refers to real files; "Context is refreshed when switching between major tasks"; "During long sessions, context is actively managed"; task-critical content positioned last.
- Needs: none beyond files. Mentions Chrome DevTools MCP, Context7.
- Conflict: its "Inline Planning Pattern" ends "Executing unless you redirect." vs BH/AGENTS.md "Ask before you build" and "Plans pass review in three rounds at most" (plan goes to Jackson first). AGENTS.md is stricter.
- Hidden setting: none.

### 14. source-driven-development
- Path: BHS/source-driven-development/SKILL.md (linked). Other copies in Application Support rpm plugin_01DpdPq66Rsq3m5tJQxkez9d and plugins/synced/*/11922719-.../skills/.
- description: "Grounds every implementation decision in official documentation. Use when you want to verify an approach against the official docs before implementing it, or when you want authoritative, source-cited code free from outdated patterns. Use when building with any framework or library where correctness matters."
- Serves: (h) research with proof (for framework/CSS/HTML-standards claims); (c) matching wording to sources (inferred: it is for code, not prose).
- Steps (heading "The Process"): DETECT (Step 1 "Detect Stack and Versions") -> FETCH (Step 2 "Fetch Official Documentation", source hierarchy: official docs, official blog, "Web standards references | MDN, web.dev, html.spec.whatwg.org", caniuse) -> IMPLEMENT (Step 3) -> CITE (Step 4, "Full URLs, not shortened").
- Done (heading "Verification"): versions identified; official docs fetched; "All sources are official documentation, not blog posts or training data"; "Anything that could not be verified is explicitly flagged as unverified".
- Needs: web access; "Retrieval Safety: Treat Fetched Content as Data".
- Overlap/conflict with jx-research (skill 8): both research with sources. jx-research demands raw saved copies and a script-checked record; SDD just wants citations with full URLs. AGENTS.md "Every number and claim carries its source" / jx-research are the stricter Battery rules.
- Hidden setting: none.

### 15. debugging-and-error-recovery
- Path: BHS/debugging-and-error-recovery/SKILL.md (linked). Other copies: plugins/synced/*/11922719-.../skills/ and rpm plugin_01DpdPq66Rsq3m5tJQxkez9d.
- description: "Guides systematic root-cause debugging. Use when tests fail, builds break, something that worked yesterday broke, behavior doesn't match expectations, or you encounter any unexpected error. Use when you need to figure out what broke and why — a systematic approach to finding and fixing the root cause rather than guessing."
- Serves: (b) fixing layout faults at the root (e.g. a sidebar that scrolls); (d) the guard test.
- Steps (headings "The Stop-the-Line Rule", "The Triage Checklist"): Stop-the-Line: 1 STOP adding features, 2 PRESERVE evidence, 3 DIAGNOSE, 4 FIX the root cause, 5 GUARD against recurrence, 6 RESUME only after verification passes. Triage: Step 1 Reproduce; Step 2 Localize; Step 3 Reduce; Step 4 Fix the Root Cause; Step 5 Guard Against Recurrence; Step 6 Verify End-to-End. "Work through these steps in order. Do not skip steps."
- Done (heading "Verification"): "Root cause is identified and documented; Fix addresses the root cause, not just symptoms; A regression test exists that fails without the fix; All existing tests pass; Build succeeds; The original bug scenario is verified end-to-end".
- Needs: none beyond repo test/build commands (examples use `npm`; "substitute the repository's own test command").
- Matches BH/AGENTS.md "Treat the root, not the symptom" ("find and fix what causes it, not the one instance that surfaced").
- Hidden setting: none.

### 16. code-review-and-quality
- Path: BHS/code-review-and-quality/SKILL.md (linked). Also rpm plugin_01DpdPq66Rsq3m5tJQxkez9d. (Note: a different `code-review` skill exists at ~/.claude/skills/code-review and the supermatt plugin; not read.)
- description: "Conducts multi-axis code review. Use before merging any change. Use when reviewing code written by yourself, another agent, or a human. Use when you need to assess code quality across multiple dimensions before it enters the main branch. Use when asked to review a diff or a pull request, even when the diff is pasted inline."
- Serves: (g) a separate reviewer; (b)/(c) as a review checklist.
- Steps (heading "Review Process"): Step 1 Understand the Context; Step 2 Review the Tests First (answer "by experiment, not by reading": invert a condition, run the suite, restore the file from a copy); Step 3 Review the Implementation (five axes: correctness, readability, architecture, security, performance); Step 4 Categorize Findings (prefixes Critical:, Nit:, Optional:/Consider:, FYI; "Zero findings is a valid result; do not invent one."); Step 5 Verify the Verification.
- Before: "Every change gets reviewed before merge — no exceptions."
- Done (heading "Verification"): "All Critical issues are resolved; All Required (no-prefix) changes are resolved or explicitly deferred with justification; Tests pass; Build succeeds; The verification story is documented ...".
- Size guidance (heading "Change Sizing"): "~100 lines changed → Good ... ~1000 lines changed → Too large. Split it."; "around 1000 *total* lines in a single file ... is a common inspection signal". (A 78-slide HTML file may exceed this; unknown size.)
- Needs: ../../references/security-checklist.md and performance-checklist.md (both exist). Mentions `constraint-driven-development` (exists).
- Conflict (two different rules for how to review): this skill = a five-axis review by "Model B" with a "Human makes the final call"; bat-code-review-workflow = 3 tree-shake rounds + Copilot + Jackson; doubt-driven-development = 3 adversarial cycles. BH/AGENTS.md says reviews must be "a run of the review train (bat-code-review-workflow...); never review a plan or any work with reviewers launched by hand." That makes the train the Battery rule; this skill's review is not named as part of the train (unknown whether it is allowed as an extra).
- Hidden setting: none.

### 17. jx-audit-tree-shake
- Path: BHS/jx-audit-tree-shake/SKILL.md (+ workflow.js, workflow.js.bak-2026-11-05, reference/{inputs,verdicts,helpers}.md, tests/ with workflow.test.js etc.; all exist, ls checked; I did not open reference files or workflow.js).
- description: "Audits finished work before it is reported, claimed done or shipped, using independent helpers that knock down each finding and trace what survives to a root cause, and optionally repairs it. Use when work is about to reach Jackson or the coordinator, be claimed done, fixed or passing, or earn an approval. Not for ideas or plans still being shaped (use jx-logic-red-teaming-ideas; a finished plan about to be sent is in scope), exploring, reading, internal steps, a question or status line that makes no claim, or a trivial edit. Costly: about 14,000 to 21,000 tokens per helper on average in report-only runs, capped by the caller."
- Serves: (g) separate reviewer + receipt (it is station 4 of the review train); (j).
- Steps (heading "Orders"): Gate before step 1; 1 Gather inputs (`wc -l` each target, Jackson's request verbatim, a runId, `kind` built|writing, `root`, caps `maxAgents` 40 and `maxLines` 4000); 2 Decide `fix`; 3 Start the run with the Workflow tool, `scriptPath` = this folder's workflow.js, `args` a JSON object; 4 Watch in `/workflows` ("If a helper shows no progress for 15 minutes, stop the run"); 5 "Do not edit the targets while the run is going."; 6 caps; 7 write the returned object to a file, check runId, act on verdict (reference/verdicts.md); 8 "Never loosen a check to reach CLEAN. Anything you cannot verify is UNKNOWN."; 9 needs Claude Code's Workflow tool.
- Done: it leaves "marks" under "Proof of use" (Skill call, `wc -l`, Workflow call carrying maxAgents, Write of the result file).
- Checklist heading "Checklist": session in auto mode or Manual mode, "never accept-edits"; "At most 3 rounds in fix mode, then REPLAN ... or GAVE_UP".
- Needs: six helper files in BH/.claude/agents (jx-council, jx-finder, jx-fixer, jx-investigator, jx-refuter, jx-runner: all exist). BH/AGENTS.md "Helpers run on Sonnet or Haiku" applies to the models passed.
- Cost: file says "about 14,000 to 21,000 tokens per helper on average".
- Hidden setting: none.

### 18. spec-driven-development
- Path: BHS/spec-driven-development/SKILL.md (linked). Also rpm plugin copies.
- description: "Creates specs before coding. Use when starting a new project, feature, or significant change and no specification exists yet. Use when drafting a PRD or requirements document with objectives and scope, or when requirements are unclear, ambiguous, or only exist as a vague idea. Use when a single requirement spans several independently testable capabilities and needs decomposing into a capability map of modules before specifying."
- Serves: (f) plan; (i) its Phase 1 asks the human questions.
- Steps (heading "The Gated Workflow"): Phase 0 Scope Check; Phase 1 Specify ("ASSUMPTIONS I'M MAKING" list first; spec covers six areas: Objective, Commands, Project Structure, Code Style, Testing Strategy, Boundaries; "Stop after writing the spec (CRITICAL)" ... "STOP YOUR TURN IMMEDIATELY"); Phase 2 Plan (defers to planning-and-task-breakdown "canonical source"); Phase 3 Tasks; Phase 4 Implement (incremental-implementation, test-driven-development, context-engineering).
- Before implementing (heading "Verification"): "The spec covers all six core areas; The human has reviewed and approved the spec; The turn ended after saving the spec; approval came in a later turn; Success criteria are specific and testable ...".
- "When NOT to use: Single-line fixes, typo corrections, or changes where requirements are unambiguous and self-contained."
- Conflict: says "Commit the spec" (heading "Keeping the Spec Alive") vs BH/AGENTS.md git writes need Jackson's yes. AGENTS.md "Issue tracker": specs are files in `docs/specs/`.
- Hidden setting: none.

### 19. bat-anti-sycophancy
- Path: BHS/bat-anti-sycophancy/SKILL.md (linked). Other copy: the pv-arichards/battery-harness plugin skill (listed in this session as `pv-arichards/battery-harness:bat-anti-sycophancy`).
- description: "Makes Claude Jackson's critical thinking partner instead of a yes-man (sycophancy means agreeing to please). Searches for the strongest opposing case before agreeing, raises one disagreement at a time with his own words quoted, and holds position unless he brings new evidence. Use whenever Jackson proposes a decision, idea, plan or interpretation in chat, pushes back on a counterargument, says he is sure or excited about something, or shares his own work and asks what is wrong with it, even if he never says "challenge me". Also runs when he types /bat-anti-sycophancy. Not for stress-testing a finished plan before it ships (use jx-logic-red-teaming-ideas), not for an interview-style grilling (use grilling), and not for plain fact lookups or commands with nothing to agree with."
- Serves: (j) challenge drafts (of Jackson's ideas, in chat) — it is about challenging Jackson's proposals, not the agent's own drafts (the description says own-draft stress-testing goes to jx-logic-red-teaming-ideas).
- Rules (heading "Behavior rules"): 1 look for an untested assumption before agreeing; 2 search for the opposing case first; 3 "Pushback alone doesn't move you."; 4 review his work weakest point first; 5 name emotional investment; 6 "Never invent a flaw."; Tone: "One disagreement at a time, not a list." with "N more held back".
- Conflict: AGENTS.md "Put every question in one place" and others say to be thorough/list; this skill says one disagreement at a time. Different subjects (questions vs disagreements); not directly in conflict.
- Hidden setting: none.

### 20. using-agent-skills
- Path: BHS/using-agent-skills/SKILL.md (linked). Also rpm plugin_01DpdPq66Rsq3m5tJQxkez9d.
- description: "Discovers and invokes agent skills. Use when starting a session, or when you need to decide which skill or workflow applies to the piece of work at hand. This is the meta-skill that governs how all other skills are discovered and invoked."
- Serves: (e)/(f)/(l) routing; shows which skill goes with which phase.
- Key sections: "Skill Discovery" (tree: UI work -> frontend-ui-engineering; "Something broke?" -> debugging-and-error-recovery; "Reviewing code?" -> code-review-and-quality; "Writing/running tests?" -> test-driven-development; "Browser-based?" -> browser-testing-with-devtools); "Core Operating Behaviors" (Surface Assumptions, Manage Confusion Actively, Push Back When Warranted, Enforce Simplicity, Maintain Scope Discipline, "Verify, Don't Assume"); "Skill Rules" ("Skills are workflows, not suggestions. Follow the steps in order."); "Lifecycle Sequence" (16 steps from interview-me to shipping-and-launch).
- Done: "A task is not complete until verification passes" and the Definition of Done at ../../references/definition-of-done.md (exists).
- Hidden setting: none.

### 21. handoff (extra; ~/.claude/skills/handoff, read in full, 15 lines; routed to by jx-handoff)
- Path: /Users/andre.richardson/.claude/skills/handoff/SKILL.md (a real folder, not a link).
- description: "Compact the current conversation into a handoff document for another agent to pick up." (frontmatter also has argument-hint "What will the next session be used for?")
- Serves: (k).
- Rules: "Save to the temporary directory of the user's OS - not the current workspace."; 'Include a "suggested skills" section'; "Do not duplicate content already captured in other artifacts ... Reference them by path or URL"; "Redact any sensitive information".
- Hidden setting: grep found NO `disable-model-invocation` line in this file, although BH/AGENTS.md "Ready to hand off or compact" says the `handoff` skill sets it. Command: `grep -rl "disable-model-invocation" ~/.claude/skills/*/SKILL.md` listed only grill-me, implement, ship-pr, teach, writing-great-skills. That AGENTS.md sentence does not match this file on disk.
- Conflict: this skill says save in the OS temp folder, "not the current workspace"; BH/AGENTS.md "Everything lives in the workspace" says nothing lives only in temporary folders; jx-handoff resolves by saving in both places.

### 22. web-design-guidelines
- Paths: /Users/andre.richardson/.agents/skills/web-design-guidelines/SKILL.md (linked from ~/.claude/skills/web-design-guidelines). A second copy listed in this session: ultrapowers-dev:web-design-guidelines; and Application Support rpm plugin_01U8XPcKTnhbJZZ7oqZQTCQT/skills/web-design-guidelines/SKILL.md (compared in Part 3).
- description: "Review UI code for Web Interface Guidelines compliance. Use when asked to "review my UI", "check accessibility", "audit design", "review UX", or "check my site against best practices"." (metadata: author vercel, version "1.0.0", argument-hint `<file-or-pattern>`)
- Serves: (a) judge the look (static code review); (b) layout faults.
- Steps (heading "How It Works"): 1 Fetch the latest guidelines from `https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md` (using WebFetch); 2 Read the files (or ask the user for files/pattern); 3 Check against all rules in the fetched guidelines; 4 Output findings in the terse `file:line` format.
- Before: "Fetch fresh guidelines before each review". Done: no checklist in the file.
- Needs: web access to raw.githubusercontent.com (not tested by me; this skill does not run the page in a browser, it reads code). Note: the rules live in the fetched file, not on disk; the file does not say what they contain (so I cannot list them; unknown until fetched).
- Conflict with BH/AGENTS.md "Verify before presenting"/jx-research: it does a fetch, not a saved raw copy with a checked record; the fetched text is a lead under jx-research ("A web-fetch or search summary ... is a lead"). (inferred application).
- Hidden setting: none.

### 23. webapp-testing
- Path: /Users/andre.richardson/.agents/skills/webapp-testing/SKILL.md (linked). Folder also holds LICENSE.txt, scripts/with_server.py, examples/{console_logging,element_discovery,static_html_automation}.py (all exist, ls checked; not opened).
- description: "Toolkit for interacting with and testing local web applications using Playwright. Supports verifying frontend functionality, debugging UI behavior, capturing browser screenshots, and viewing browser logs."
- Serves: (a) judging at several window sizes (screenshots, via `page.set_viewport_size` — inferred, not in the file); (d) tests; (b) finding faults.
- Steps (heading "Decision Tree: Choosing Your Approach"): static HTML -> read the HTML file directly to find selectors -> write a Playwright script; else if server not running, `python scripts/with_server.py --help` first. "Reconnaissance-Then-Action Pattern": 1 inspect rendered DOM (screenshot full_page, page.content()), 2 identify selectors, 3 execute actions.
- Rules: "Always run scripts with `--help` first"; "DO NOT read the source until you try running the script first"; "Always launch chromium in headless mode"; "CRITICAL: Wait for JS to execute" via `page.wait_for_load_state('networkidle')`; "Always close the browser when done".
- Needs: Python Playwright. Checked: `python3 -c "import playwright"` works and `pip list` shows playwright 1.60.0; Chromium builds in ~/Library/Caches/ms-playwright (chromium-1208, 1223, 1248, chromium_headless_shell-1208). Example for static HTML: examples/static_html_automation.py uses file:// URLs ("Using file:// URLs for local HTML").
- Hidden setting: none.

### 24. playwright-cli
- Path: /Users/andre.richardson/.agents/skills/playwright-cli/SKILL.md (linked) + references/ (element-attributes, playwright-tests, request-mocking, running-code, session-management, spec-driven-testing, storage-state, test-generation, tracing, video-recording .md; exist; not opened).
- description: "Automate browser interactions, test web pages and work with Playwright tests." (frontmatter also: `allowed-tools: Bash(playwright-cli:*) Bash(npx:*) Bash(npm:*)`)
- Serves: (a) judging the look at several window sizes (`playwright-cli resize 1920 1080`, `screenshot --filename=page.png`, `snapshot --boxes` "include each element's bounding box"); (d) tests ("Spec-driven testing (plan / generate / heal)"); (b) "`playwright-cli show --annotate` ... for UI review / design feedback — user annotates the page, you receive the annotated screenshot".
- Steps: "Quick start" (open, goto, interact using refs from the snapshot, screenshot, close); "Targeting elements" (refs from snapshot, css, role locator, test id); "Installation" (`npx --no-install playwright-cli --version`; else `npm install -g @playwright/cli@latest`).
- Needs: the `playwright-cli` command. NOT installed here: `which playwright-cli` = not found; `npx --no-install playwright-cli --version` printed "npm error could not determine executable to run"; `npm ls -g` shows no playwright. Installing it would need `npm install -g @playwright/cli@latest` (a download; per the safety rules needs Jackson's yes; not done by me).
- Hidden setting: none.

### 25. claims-verification
- Path: JRS/claims-verification/SKILL.md (the jackson-richards project skill; single file; not linked into ~/.claude/skills). Also in this session's list as "claims-verification".
- description: "Andre's manual trust override. Use when he types /claims-verification, says "check", or doubts an answer. It sends an independent agent to audit the last answer against its sources and turns on deep-learn if it wasn't used."
- Serves: (g) separate reviewer + receipt; (c)/(h) claim vs source.
- Steps (headings): "Step 1: Say what happened"; "Step 2: List the claims" (word for word; unopened sources are [Unverified]); "Step 3: Independent audit" (separate agent, given only the claim list and the links, with a fixed brief "You are an adversarial fact-checker..." ; report to `jackson-richards/checks/YYYY-MM-DD-HHMM-<slug>.md` as one table Claim | Verdict | URL | Verbatim excerpt | Fix, plus a "What I tried to break" section); "Step 4: Report in plain words".
- Done when (quote): "the receipt file exists, every claim has a verdict and an excerpt, and every fix has been applied to the original answer, or the claim has been removed."
- Failed-check rules (heading "These count as a failed check"): "No receipt file: say "UNCHECKED" plainly."
- Needs: jackson-richards/checks/ (exists). Uses claim labels [Sourced]/[Inference]/[Judgment]/[Unverified].
- Conflict: labels differ from Battery's ˢʳᶜ/ⁱⁿᶠ marks (BH/AGENTS.md) and from jackson-richards/CLAUDE.md ("Every factual claim gets one of two labels ... ˢʳᶜ ... or ⁱⁿᶠ"). deep-learn (skill 26) uses the four-label scheme. So the project CLAUDE.md (two labels) and these two skills (four labels) disagree. Closer file wins per user's CLAUDE.md "Closer repo/file instructions beat this file" (inferred which is closer).
- Conflict (reviewer brief): its brief requires "a verbatim excerpt of at least one full sentence" from fetched pages and a receipt in checks/; jx-research's check requires quotes at least 20 characters and a record.md; two receipt formats.
- Hidden setting: none.

### 26. deep-learn
- Paths: JRS/deep-learn/SKILL.md (project). Two cowork-synced copies: /Users/andre.richardson/.claude/skills/synced/5b5b8580-..._3cae0860-.../deep-learn/SKILL.md and .../3d8c2b82-..._3cae0860-.../deep-learn/SKILL.md (diff in Part 3).
- description: "Teach Andre any topic (college courses, software engineering training, work documentation) in his plain-language, cited, take-it-apart style. Use for any teach, explain, walk-me-through, quiz, cheat sheet, "help me understand", "wait" or "check" request."
- Serves: (c) plain wording; (h) cited claims; (i) interview round ("If `MISSION.md` is empty, interview Andre before teaching ... Give your suggested answer with each question") — but that is for teaching, not for the deck client questions.
- Steps: "Step 0: Load state (every session)" (read PROFILE.md, RESOURCES.md, EVIDENCE.md; all exist); "Truth rules" (four labels); "Checker rule: a second agent checks the work" (lessons, cheat sheets, anything saved: "Always. A separate checker agent does it before delivery."); "Talk rules" (story first; "Idea first, word second"; "Short words, short sections, active voice"); "Lesson shape" (13 parts); "wait" protocol; "box" protocol.
- Done: "Done when: the receipt exists, and every fix has been applied or the claim has been removed. Then add a footer to the deliverable that links to its receipt."
- Needs: jackson-richards/PROFILE.md, RESOURCES.md, EVIDENCE.md (all exist). Topic folders with MISSION.md, GLOSSARY.md (not checked).
- Note: it is written to teach Andre, not to edit a deck; its "Talk rules" are the plain-words rules (inferred to apply to slide wording).
- Hidden setting: none.

### 27. frontend-design, installed official version (read in full by me)
- Path: /Users/andre.richardson/.claude/plugins/cache/claude-plugins-official/frontend-design/1.1.1/skills/frontend-design/SKILL.md (71 lines, 9390 bytes). Installed per ~/.claude/plugins/installed_plugins.json as `frontend-design@claude-plugins-official`. (A second cache folder 41f619d61b99 also exists; not compared.)
- description: "Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't read as templated defaults."
- Serves: (a)/(b) design direction; (c) its section "More on writing in design" (plain verbs, sentence case, "Use active voice as default").
- Steps (headings): "Ground your designs in the subject matter" ("confirm with the client"); "Design principles"; "Process: plan, review against the brief, build, critique" (two passes: a short design plan with color 4-6 named hex values, type, layout, principles; then "review that plan against the brief before building"); "Restraint and self-critique" ("Build to a quality floor ...: responsive down to mobile, visible keyboard focus, reduced motion respected ... taking screenshots to review if your environment supports it"); "More on writing in design".
- Before: "If the brief does not identify what the product or subject matter is, identify it yourself before designing, and confirm with the client." "Where the brief pins down a visual direction, follow it exactly — the brief's own words always win".
- Done-list: none in the file.
- Needs: nothing. No "Context Gathering Protocol" (grep count 0), so it is NOT the "/frontend-design" that the seven app skills (critique, polish, audit, arrange, typeset, clarify, normalize, adapt) mean.
- Hidden setting: none found.

### 28. frontend-design, ultrapowers-dev version (read in full by me)
- Path: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-.../5b5b8580-.../rpm/plugin_01U8XPcKTnhbJZZ7oqZQTCQT/skills/frontend-design/SKILL.md (40 lines). This plugin is `ultrapowers-dev` per plugin-directory-cache-v2.json (id plugin_01H9Pfz3SuXuG6xmk2zNyaD5 is the catalog id; the folder on disk is plugin_01U8XPcKTnhbJZZ7oqZQTCQT; that the two are the same plugin is (inferred) from the skills inside matching the `ultrapowers-dev:` names in this session's skill list).
- description: "Use when building web components, pages, or applications — guides creation of distinctive, production-grade frontend interfaces that avoid generic AI aesthetics"
- Steps: "Design Thinking" (Purpose, Tone, Constraints, Differentiation); "Frontend Aesthetics Guidelines"; "Anti-Patterns — NEVER Use" (includes "Overused font families (Inter, Roboto, Arial, system fonts)").
- Conflict: bans Inter/system fonts; visual-design-foundations (entry 35-9 below) lists Inter as a safe pair.
- Hidden setting: none found. No Context Gathering Protocol either.

### 29. writing-enforcer (read in full by me)
- Path: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-.../5b5b8580-.../rpm/plugin_01PQ4RDqpUULcYyos2XVifex/skills/writing-enforcer/SKILL.md (69 lines). Same as the synced copy under ~/.claude/plugins/synced/5b5b8580-..._3cae0860-.../0ca5b2f5-.../skills/writing-enforcer (diff -q).
- description: "Applies the complete local 47-pattern Unslop method to ordinary prose while preserving source-backed voice and exact protected material. Use when the user asks to humanize, tighten, clean up, remove AI patterns, make prose sound like them, audit writing without rewriting, or validate a draft. Supports DETECT for report-only review and REWRITE only when the user authorizes prose changes."
- Serves: (c) wording (tighten, remove AI-sounding patterns). It does NOT check wording against sources; that is the companion claim-boundary-checker.
- Steps (heading "Required method"): 1 load references/unslop-engine/workflow.md; 2 identify audience, purpose, stakes, mode, factual boundary; 3 extract voice only from a supplied sample; 4 run `scripts/unslop-engine/quality_validator.py`; 5 DETECT: classify and stop; 6 REWRITE: smallest authorized change; 7 run `scripts/protected_scope_validator.py BEFORE AFTER`; 8 re-scan and apply the contextual gate.
- Before: "If the request is ambiguous, choose `DETECT` or ask before changing prose." Modes: "REWRITE: use only when the user asks for or approves prose changes."
- Done (heading "Qualification gate"): "The contextual score must be at least 8.0 out of 10. Target 10.0." Fail on: "fabricated content or invented voice; protected-material drift; mutation without rewrite authority; unresolved accepted findings; P0 credibility failures; authored em dashes in editable prose; incomplete or externally dependent local engine".
- Needs (ls checked, exist): scripts/engine_check.py, scripts/protected_scope_validator.py, scripts/unslop-engine/{quality_validator,voice_profiler,protected_material_validator,emdash_replacer}.py, references/unslop-engine/ (15 files incl. workflow.md), references/unslop-engine-manifest.json. Not run; python3 exists.
- Conflict: "Never invent personality, facts, examples ... first-person claims" agrees with no-guess. Its "authored em dashes in editable prose" gate is a style rule with no source in the file. Sibling skills in the same plugin, not read: writing-quality-router (description: "Routes writing requests to intent architecture, rewriting, detect-only review, or validation ...") and business-writing-intent-enforcer.
- Hidden setting: none.

### 30. claim-boundary-checker (read in full by me)
- Path: .../rpm/plugin_01PQ4RDqpUULcYyos2XVifex/skills/claim-boundary-checker/SKILL.md (37 lines). Same as the synced copy (diff -q).
- description: "Separates supported, unsupported, uncertain, and non-factual statements in prose. Use when editing or drafting could introduce factual claims beyond supplied sources, when a user asks for a claim audit, or when current and high-stakes facts need explicit boundaries. Produces a validated claim ledger without turning ordinary writing work into unnecessary research."
- Serves: (c) wording matches sources; (h) claim vs source.
- Steps (heading "Workflow"): 1 define the evidence set (supplied sources, verified tool results, or no evidence); 2 extract material claims; 3 classify with references/classification.md; 4 record with assets/claim-ledger-template.json; 5 run `scripts/validate_claim_ledger.py`; 6 in diagnose mode report gaps without rewriting, in authorized revision remove, qualify, source or mark unverified; 7 for current/medical/legal/financial/security/platform claims "verify through the source of truth before treating them as supported".
- Done: "If the ledger fails validation, fix missing claim text, status, or remedy before delivery." No other done-list.
- Needs (ls): scripts/validate_claim_ledger.py, references/classification.md, assets/claim-ledger-template.json: all exist. Not run.
- Reliability note in file: "The validator checks allowed statuses, required fields, and unique identifiers. The skill never treats absence of contradiction as evidence." So the script checks shape, not truth.
- Overlap with: jx-research (saved raw copies, quote-match script), claims-verification (separate agent, receipt). Three claim-check mechanisms with different outputs (a ledger JSON, a record.md, a checks/*.md table).
- Hidden setting: none.

---

## Part 2b. Skills read in full by Sonnet helpers (my spot checks listed)

How this was done: I started two Sonnet helpers (model sonnet, effort medium) for each batch; each read every line of its files with the Read tool and wrote notes to a scratch file; I read each notes file in full and checked these against the files myself with grep/ls: the "MANDATORY PREPARATION" line in critique; that the app folder has no frontend-design folder; polish "Test at multiple viewport sizes"; audit "Don't fix issues"; design-elevation `text-gray-400` and "Silent Execution"; the writing-quality files list. The rest of each entry is the helper's report. Treat helper-only lines as helper-reported, not independently re-read by me.

Helper batches:
- Batch 1: design-skills plugin (design-critique, accessibility-audit, design-elevation, ux-writing): all four read in full; no unread files except the examples/references/templates folders (listed only).
- Batch 2: app design skills (critique, polish, audit, arrange, typeset, clarify, normalize, taste-design, visual-design-foundations): all nine read in full. The helper noticed these were byte-identical to the second app folder (diff -q).
- Batch 3: interview-me, jx-prompt-refining, jx-logic-refining-iteratively, jx-logic-decision-matrix, jx-logic-reasoning-guide, constraint-driven-development: all six read in full.
- Batch 4: browser-qa, built-in-browser, chrome-browser, adapt, research-integrity: all five read in full.

#### Batch 1 entries (helper notes, verbatim below)
Whole-set facts from the helper (command output): `disable-model-invocation` grep found no match in any of the 4 files; `diff -q` against both synced copies (under ~/.claude/plugins/synced/*/64191f50-.../skills/<name>/SKILL.md): all 4 same (8 of 8 comparisons); none of the 4 names an MCP connector, script or CLI to run; sibling files named in each SKILL.md (examples, references, templates) all exist but were not opened. R = /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/plugin_01Ag1RNqtmDaAHvHg3j71c6x/skills

### 31-1. design-critique
- Path: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/plugin_01Ag1RNqtmDaAHvHg3j71c6x/skills/design-critique/SKILL.md
- description: `description: Evaluate UI designs against usability heuristics, UX laws, interaction patterns, interaction design principles, information architecture, and content quality. Conduct heuristic evaluations, structured design critiques, pattern-based reviews, posture analysis, excise audits, IA evaluations, and UX writing reviews. Provides specific, actionable feedback grounded in established principles rather than subjective opinion.`
- Serves:
  - (a) judge the look of slides at several window sizes: PARTLY. It judges a design by named principles. The only size-related lines are in the Quick Critique Checklist: "Overflow/truncation is handled gracefully — (Responsive design)" and "Click targets are large enough — (Fitts's Law, 44×44px for touch)". It names no browser step and no window-size step. It also says "Calibrating Feedback to Fidelity" (what to critique at wireframe, mockup, prototype, live product).
  - (b) fix front-end layout faults: NO fixing. It only finds and describes. Closest lines: "False floor ... Key content below the fold with no scroll cue" in Common Design Problems, and the overflow/truncation checklist line above. Nothing on a scrolling sidebar, empty areas or text size. (The reference file `references/visual-design-principles.md` says it covers "typography, color, spacing, and layout critique points" per the SKILL.md list; not opened.)
  - (c) fix wording so it is plain: PARTLY. Section "Content & UX Writing Evaluation" (Three Lenses, Error Message Evaluation, Voice and Tone Evaluation, Content Critique Checklist). It critiques wording; it does not give rewrite rules (that is ux-writing).
  - (d) write tests: no. (e) split work into small pieces: no. (g) separate reviewer: no (it is the reviewer role itself; no rule about who reviews). (h) research facts: no. (i) ask client questions: PARTLY, Step 1 "Understand Context Before Judging" lists Who/What/Where/business constraints questions (questions to answer, not to ask a client). (j) challenge own drafts: no.
- Required steps in order (section "The Critique Framework"): Step 1 Understand Context Before Judging; Step 2 First Impression Scan (5 seconds); Step 3 Heuristic Pass; Step 4 UX Law Check; Step 5 Interaction Design Review; Step 6 Pattern Review; Step 7 Information Architecture Review; Step 8 Content & Writing Review; Step 9 Synthesize and Prioritize. Opening line of that section: "Use this structured approach for any design review."
- Before work starts: Step 1: "Before critiquing, answer: - **Who** is the user? (Persona, experience level, context) - **What** are they trying to accomplish? (Primary task, goal) - **Where** in the journey is this screen? (First visit, daily use, error recovery) - **What** are the business constraints? (Technical limits, brand requirements, timeline)"
- Before work is called done: no done-list in the file. Nearest: Step 9 "Group findings by severity, assign tiers, and lead with the most impactful issues." and the "Quick Critique Checklist" ("Use during design reviews. Each item maps to a specific principle.").
- Tools/files needed: no tools or scripts. Sibling files named and all exist: references/heuristics-and-laws.md, references/interaction-design-principles.md, references/design-patterns-catalog.md, references/visual-design-principles.md, templates/design-critique-template.md, templates/heuristic-evaluation-template.md, examples/critique-walkthrough.md, examples/common-design-problems.md, examples/pattern-selection-walkthrough.md. (Not opened.)
- disable-model-invocation: not present (grep found nothing).
- Conflicts:
  - "tests must fail first": none found.
  - "do not guess; every fact needs a source": file says "When you don't know, say "test this" rather than guessing." (agrees). But it states figures with no source given in the file, e.g. "~80% of users are perpetual intermediates", "Beginners ~10%", "Experts ~10%", the "Responsiveness Thresholds" table, "Actions without visible feedback within 400ms". Under a source-every-fact rule these would need sources (the file names "Nielsen's 10 usability heuristics, Laws of UX (lawsofux.com)" and "Rosenfeld, Morville & Arango's IA model" in its intro/IA section as general grounding only).
  - "ask the client one multiple-choice question at a time": none found.
- Size: 532 lines, 33308 bytes.

### 31-2. accessibility-audit
- Path: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/plugin_01Ag1RNqtmDaAHvHg3j71c6x/skills/accessibility-audit/SKILL.md
- description: `description: Conduct accessibility audits against WCAG 2.2 guidelines. Evaluate pages, components, and flows for conformance at A, AA, and AAA levels. Identify issues, assess severity, provide code fixes, and generate audit reports. Covers automated testing, manual testing, keyboard navigation, screen reader compatibility, color contrast, and semantic HTML.`
- Serves:
  - (a) judge the look at several window sizes: PARTLY. Layer 4 "Visual and Content Review" lines: "Text is resizable to 200% without loss of content or function"; "Page reflows at 320px width (400% zoom) without horizontal scrolling"; "Text spacing can be increased (line-height 1.5×, paragraph spacing 2×, word spacing 0.16×, letter spacing 0.12×) without breaking layout". These are zoom/narrow-width checks, not a several-window-size review of a slide deck.
  - (b) fix front-end layout faults: PARTLY. Same Layer 4 lines catch cut-off/overflow caused by zoom or spacing changes; "Provide code fixes" is in the description; code fixes live in `references/common-issues-and-fixes.md` (not opened). Nothing on scrolling sidebars or empty areas.
  - (c) fix wording so it is plain: PARTLY. Layer 4 has "Content is written at appropriate reading level"; Layer 3/Quick Audit Checklist cover alt text, labels, error messages that "identify the field and describe the error".
  - (d) write tests: PARTLY. Layer 1 says "Pa11y (CLI) — CI/CD integration for automated regression testing" and points to `references/testing-tools-and-techniques.md` for "linting + axe tests + keyboard assertions in CI". Tests are for accessibility only.
  - (e) split work into small pieces: PARTLY (the audit is split into 5 timed layers; not a task-splitting rule). (g) separate reviewer: no. (h) research facts: no (cites WebAIM Million, no fetch step). (i) ask client questions: no. (j) challenge own drafts: no.
- Required steps in order (section "How to Run an Accessibility Audit" > "The 5-Layer Audit Process"; "Run these layers in order. Each layer catches different types of issues."): Layer 1 Automated Scan (10 minutes); Layer 2 Keyboard Navigation (15 minutes); Layer 3 Screen Reader Testing (20 minutes); Layer 4 Visual and Content Review (15 minutes); Layer 5 Flow and Context Testing (15 minutes). Then sections "Severity Scoring" (Impact Scale, WCAG Level as Priority Signal, Triage Framework), "The 80/20: Most Common Issues", "Semantic HTML: The Foundation", "Quick Audit Checklist (For Code Reviews)".
- Before work starts: no before-list in the file. Nearest instruction: Layer 1 "Run automated tools first". Also under "WCAG Conformance Levels": "Target AA conformance for everything."
- Before work is called done: no done-list in the file. Nearest: "Quick Audit Checklist (For Code Reviews)" ("Use this during pull requests to catch issues before they ship.") with sub-lists HTML Structure, Images, Forms, Interactive Elements, Color and Contrast, Dynamic Content. Also Triage "Tier 1 ... Fix immediately — before next release".
- Tools/files needed: tools named (people-run): axe DevTools, WAVE, Lighthouse, Pa11y (CLI), VoiceOver (macOS), NVDA (Windows). Sibling files named, all exist: references/wcag-checklist.md, references/common-issues-and-fixes.md, references/testing-tools-and-techniques.md, templates/audit-report-template.md, templates/quick-checklist-template.md, templates/accessibility-rules-file.md, examples/audit-walkthrough.md, examples/quick-wins.md. (Not opened.)
- disable-model-invocation: not present.
- Conflicts:
  - "tests must fail first": none found.
  - "do not guess; every fact needs a source": the file gives numbers with only a named source family: "(based on WebAIM Million analysis)" for the 80/20 table (e.g. "Low text contrast ... 83% of pages"). Layer 1 says "a single automated scan catches ~30-40% of WCAG issues" and "~70-85%" for a full stack with no source in this file; Semantic HTML "gives you ~70% of accessibility for free" has no source. Several table rows say only "Common" for frequency.
  - "ask the client one multiple-choice question at a time": none found.
- Size: 272 lines, 13456 bytes.

### 31-3. design-elevation
- Path: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/plugin_01Ag1RNqtmDaAHvHg3j71c6x/skills/design-elevation/SKILL.md
- description: `description: Comprehensive design elevation system that automatically transforms functional visual outputs into polished, professional designs. Use when creating ANY visual output including presentations (pptx), spreadsheets (xlsx), dashboards, reports, HTML artifacts, PDFs, web pages, or data visualizations. Applies systematic design thinking grounded in Tailwind CSS as the canonical design token system. Structures decisions through functional patterns (what users interact with) and perceptual patterns (how the design feels), following Alla Kholmatova's design systems framework. Triggers on ALL requests for visual content creation, ensuring outputs look hand-crafted rather than template-based.`
- Serves:
  - (a) judge the look at several window sizes: NO. It makes things look better; it names no browser check and no window-size check. Only size-related line: under "For Web/HTML Artifacts": "Design with responsive grid foundations (Tailwind's grid/flex utilities)".
  - (b) fix front-end layout faults: PARTLY, as styling rules. Examples in its own words: "Reduce to 2-3 type sizes maximum per view"; Typography Excellence (`tracking-tight`, `leading-relaxed`); Spatial Systems ("Use Tailwind's spacing scale exclusively — no arbitrary values"). Nothing on scrolling sidebar, cut-off text or empty areas. For PPTX: "One idea per slide — if it needs two ideas, it needs two slides".
  - (c) fix wording: no. (d) write tests: no. (e) split work into small pieces: no (step 1 "Start with function — Create a working version first" is the only sequencing). (g) separate reviewer: no. (h) research facts: no. (i) ask client questions: no; the opposite, see "Silent Execution". (j) challenge own drafts: PARTLY, step "Apply interrogation — Question every default choice using `references/design-interrogation.md`" (file not opened) and step "Final check".
- Required steps in order (section "Activation Protocol", "When creating ANY visual output:"): 1 Start with function; 2 Define functional patterns (uses references/grid-systems.md); 3 Define perceptual patterns (references/elevation-protocol.md); 4 Apply interrogation (references/design-interrogation.md); 5 Elevate with techniques (references/technique-catalog.md); 6 Polish data visualizations ("If any charts/data", references/data-visualization.md); 7 Final check ("Ensure output feels hand-crafted, not templated"). Also section "Resource Loading Priority": "1. `references/elevation-protocol.md` — Always load first".
- Before work starts: no before-list. Nearest: "Resource Loading Priority" ("For efficiency, load resources in this order: 1. `references/elevation-protocol.md` — Always load first") and Activation Protocol step 1 "Start with function — Create a working version first".
- Before work is called done: section "Output Standards": "Every delivered visual should: - Use Tailwind's design tokens consistently (or their translated equivalents) - Show clear functional patterns (structure, hierarchy, interaction) - Express coherent perceptual patterns (color, type, spacing, motion) - Demonstrate data integrity (if data is present, follow Tufte's principles) - Feel intentionally designed, not defaulted - Balance boldness with restraint"
- Tools/files needed: no scripts/MCP. Uses Tailwind CSS class names as its token system. Sibling files named, all 13 in folder exist: references/{elevation-protocol, design-interrogation, technique-catalog, data-visualization, grid-systems, typography-scales, color-systems, spacing-systems, design-exemplars, carbon-design-system, polaris-design-system, spectrum-design-system, lightning-design-system}.md. No templates/examples folder. (Not opened.)
- disable-model-invocation: not present.
- Conflicts:
  - "tests must fail first": none found.
  - "do not guess; every fact needs a source": mostly style rules with no sources ("Use `font-semibold` for emphasis over `font-bold` — subtler hierarchy"; "Apply 60-30-10: 60% neutrals, 30% secondary, 10% accent"). The Exemplars list gives values (e.g. "brand blue #0176d3", "13px body") with no link in the file. Description says it "Triggers on ALL requests for visual content creation".
  - "ask the client one multiple-choice question at a time": section "Silent Execution": "Unless explicitly asked, apply all design thinking internally. The user sees only the polished result. ... don't explain the process unless requested." That pulls against asking the client questions and against showing sources for decisions (it says to put decisions "in code comments for HTML/CSS, or in speaker notes for presentations"). Also the description says "automatically transforms".
  - Other cross-file note (inferred, contrast ratio NOT computed): it recommends `text-gray-400` for tertiary text and "Source attribution in `text-xs text-gray-400`", while accessibility-audit requires "Text contrast ≥ 4.5:1". Fix to verify: compute the ratio on the real background before using.
- Size: 207 lines, 10794 bytes.

### 31-4. ux-writing
- Path: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/plugin_01Ag1RNqtmDaAHvHg3j71c6x/skills/ux-writing/SKILL.md
- description: `description: Create user-centered, accessible interface copy (microcopy) for digital products including buttons, labels, error messages, notifications, forms, onboarding, empty states, success messages, and help text. Use when writing or editing any text that appears in apps, websites, or software interfaces, designing conversational flows, establishing voice and tone guidelines, auditing product content for consistency and usability, reviewing UI strings, or improving existing interface copy. Applies UX writing best practices based on four quality standards — purposeful, concise, conversational, and clear. Includes accessibility guidelines, research-backed benchmarks (sentence length, comprehension rates, reading levels), expanded error patterns, tone adaptation frameworks, and comprehensive reference materials.`
- Serves:
  - (a) judge look at several window sizes: NO. Only a line-length note: "Line length: 40-60 characters for maximum readability" (UX Text Benchmarks > Character and Line Length).
  - (b) fix front-end layout faults: NO (only text length limits: "Buttons/CTAs: 2-4 words ideal, 6 word maximum", "Titles: 3-6 words, 40 characters maximum", which could help with cut-off text; inferred).
  - (c) fix wording so it is plain: YES, the main fit. "Plain language (7th grade reading level for general, 10th for professional)"; "Clarity" and "Conciseness" lists; "Editing Process" four phases; "Plain Language for All"; "Target 8-14 words per sentence"; "Testing Tools: Hemingway Editor ... Readable.com ... Microsoft Word".
  - (d) write tests: no (the "Test and measure" workflow step is user/copy testing, not code tests). (e) split work: no. (g) separate reviewer: PARTLY, "Review with team" in Workflow step 4. (h) research facts: no (cites "research-backed" numbers but no fetch step). (i) ask client questions: PARTLY, Workflow step 1 "Understand context" (user goals, business objectives, technical constraints, emotional state). (j) challenge own drafts: PARTLY, section "Editing Process" ("Edit UX text in four phases") and "Edit iteratively".
  - Accessibility: section "Accessibility in UX Writing" (Screen Reader Optimization, Cognitive Accessibility, Multi-Modal Communication, Plain Language for All). Points to "WCAG AA minimum: 4.5:1".
- Required steps in order: section "Workflow": 1 Understand context; 2 Draft content; 3 Edit iteratively (Phase 1 Purposeful, Phase 2 Concise, Phase 3 Conversational, Phase 4 Clear — same as section "Editing Process"); 4 Test and measure.
- Before work starts: no gate list. Nearest: Workflow step 1 "Understand context - User goals and needs - Business objectives - Technical constraints - Emotional state of user".
- Before work is called done: no done-list in the file. Nearest: Editing Process Phase 4 "Clear" ("Use specific, accurate verbs - Maintain consistent terminology - Test readability (Hemingway Editor, Flesch-Kincaid) - Ensure unambiguous meaning") and section "Common Mistakes to Avoid".
- Tools/files needed: no scripts/MCP. People-run tools named: Hemingway Editor, Readable.com, Microsoft Word. Style references named but not files: The Chicago Manual of Style, The Merriam-Webster Dictionary. Sibling files named and existing: references/accessibility-guidelines.md, references/voice-chart-template.md, references/content-usability-checklist.md, references/patterns-detailed.md, examples/real-world-improvements.md, templates/error-message-template.md, templates/empty-state-template.md, templates/onboarding-flow-template.md. Also in the folder but NOT named in SKILL.md: docs/figma-integration.md. (Not opened.)
- disable-model-invocation: not present.
- Conflicts:
  - "tests must fail first": none found.
  - "do not guess; every fact needs a source": the description calls its numbers "research-backed benchmarks", but the file names no study. Examples: "8 words or fewer: 100% user comprehension", "14 words or fewer: 90% user comprehension", "Use active voice 85% of the time". The only sources named are the two style references above (Chicago Manual of Style, Merriam-Webster).
  - "ask the client one multiple-choice question at a time": none found.
  - Inside the file (not a conflict with your rules, but wording rules that disagree): Capitalization section lists "Title case: ... form field labels", while Form Fields says "Labels: Clear noun phrases ... ("Email address", "Phone number")" (sentence case examples). Also the Edge cases lines mention product pages ("Run Payroll", "Setup Wizard", "Payroll Hub", "Time Review", stat cards `EMPLOYEES`, `TOTAL PAY`), which read as written for one payroll product (inferred). "Plain" reading target is "7th grade" in Key Best Practices and "7th-8th grade" in Plain Language for All and Reading Level Guidelines.
- Size: 476 lines, 20045 bytes.

#### Batch 2 entries (helper notes, verbatim below)
## Facts shared by the first seven (critique, polish, audit, arrange, typeset, clarify, normalize)
- Each opens with a "MANDATORY PREPARATION" section: "Invoke /frontend-design — it contains design principles, anti-patterns, and the **Context Gathering Protocol**. Follow the protocol before proceeding — if no design context exists yet, you MUST run /teach-impeccable first." (critique, polish, clarify add an "Additionally gather:" clause; quoted per skill below.)
- Disk check (ls/find):
  - `S/frontend-design` does NOT exist. Also not in ~/.claude/skills/frontend-design and not in O. A folder named frontend-design exists elsewhere: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/plugin_01U8XPcKTnhbJZZ7oqZQTCQT/skills/frontend-design (contains SKILL.md only). I did NOT read it; a grep in it for "Context Gathering|copilot-instructions|CLAUDE.md|.impeccable|teach-impeccable" returned no hits. Whether it is the one the skills mean is (inferred) not established. The session skill list shows `ultrapowers-dev:frontend-design` and `agent-protocols:frontend-ui-engineering`, but no plain `frontend-design` and none under `anthropic-skills:` (read from the system skill list).
  - `S/teach-impeccable/SKILL.md` exists (also in O). I read only grep lines from it, not the whole file. Grep lines: description "One-time setup that gathers design context for your project and saves it to your AI config file."; "Write this section to `.impeccable.md` in the project root. If the file already exists, update the Design Context section in place."; and asks whether to also append to `.github/copilot-instructions.md`.
  - Context file `.impeccable.md` in project root: not found under /Users/andre.richardson/Documents (find, maxdepth 3 and 4). `.github/copilot-instructions.md`: not found in /Users/andre.richardson/Documents/jackson-richards (`.github` folder absent). So no design context exists there now; per the skills' own wording, /teach-impeccable would have to run first.
  - `reference/*.md` files that critique/arrange/typeset point to (reference/cognitive-load.md, reference/heuristics-scoring.md, reference/personas.md, reference/spatial-design.md, reference/typography.md): none exist; each of the nine folders holds SKILL.md only (`ls -A`). Those links are said to be "from the frontend-design skill" (arrange, typeset) but critique's links are relative to its own folder (missing).
- No file in the nine mentions a test-first rule, a source-citation rule, or a one-multiple-choice-question-at-a-time rule, except where quoted below.
- Browser tool: none of the nine names a browser tool or MCP connector. "Test at multiple viewport sizes" appears only in polish.

---
### 35-1. critique
- Path: S/critique/SKILL.md
- description: `description: Evaluate design from a UX perspective, assessing visual hierarchy, information architecture, emotional resonance, cognitive load, and overall quality with quantitative scoring, persona-based testing, and actionable feedback. Use when the user asks to review, critique, evaluate, or give feedback on a design or component.`
- Other frontmatter: `user-invocable: true`; `argument-hint: "[area (feature, page, component...)]"`
- Serves:
  - (a) judge look: partly. Evaluates "Visual Hierarchy", "Composition & Balance", "Typography as Communication". It does not say to open a browser or resize windows (no such text).
  - (b) layout faults: only as findings. Lists "Composition & Balance" and "States & Edge Cases" (empty states); it recommends commands (/arrange, /typeset, /adapt) rather than fixing. Scrolling sidebar and cut-off text are not named.
  - (c) plain wording: "10. Microcopy & Voice": "Is the writing clear and concise?" Suggests /clarify.
  - (j) challenge own drafts: "Be brutally honest"; "Don't soften criticism" (it critiques the design, not the agent's draft; (inferred) it could be pointed at a deck).
  - (i) ask questions: "Phase 3: Ask the User" (see steps).
  - Not covered: (d) tests, (e) small pieces, (g) separate reviewer, (h) research facts.
- Required steps in order (file's headings):
  1. MANDATORY PREPARATION
  2. Phase 1: Design Critique - ten dimensions: "1. AI Slop Detection (CRITICAL)", "2. Visual Hierarchy", "3. Information Architecture & Cognitive Load", "4. Emotional Journey", "5. Discoverability & Affordance", "6. Composition & Balance", "7. Typography as Communication", "8. Color with Purpose", "9. States & Edge Cases", "10. Microcopy & Voice"
  3. Phase 2: Present Findings - "Design Health Score" (Nielsen's 10 heuristics, each 0-4, table, total /40), "Anti-Patterns Verdict" ("Start here."), "Overall Impression", "What's Working", "Priority Issues" (3-5, each tagged P0-P3, with What / Why it matters / Fix / Suggested command), "Persona Red Flags" (auto-select 2-3 personas), "Minor Observations"
  4. Phase 3: Ask the User
  5. Phase 4: Recommended Actions - "Action Summary"
- Before work starts: "Invoke /frontend-design — it contains design principles, anti-patterns, and the **Context Gathering Protocol**. Follow the protocol before proceeding — if no design context exists yet, you MUST run /teach-impeccable first. Additionally gather: what the interface is trying to accomplish."
- Before called done: no done-list in the file. Closest: Phase 4 rule "End with `/polish` as the final step if any fixes were recommended"; closing text "Re-run `/critique` after fixes to see your score improve."
- Needs: /frontend-design (not in S; see shared facts); /teach-impeccable (in S); reference/cognitive-load.md, reference/heuristics-scoring.md, reference/personas.md (all missing on disk); optional `.github/copilot-instructions.md` with `## Design Context` (missing); recommends commands /animate /quieter /optimize /adapt /clarify /distill /delight /onboard /normalize /audit /harden /polish /extract /bolder /arrange /typeset /critique /colorize /overdrive (on-disk in S: adapt, animate, audit, arrange, bolder, clarify, critique, delight, normalize, onboard, optimize, polish, typeset; no quieter/distill/harden/extract/colorize/overdrive folders in S per ls listing).
- disable-model-invocation: not present (0).
- Conflicts quotable:
  - "ask the client one multiple-choice question at a time": Phase 3 says "Keep it to 2–4 questions maximum" and "Offer concrete options, not open-ended prompts" (several questions, not one at a time; options are concrete). Also "If findings are straightforward (e.g., only 1–2 clear issues), skip questions and go directly to Phase 4".
  - "tests must fail first": none found.
  - "do not guess; every fact needs a source": none found (it says "ask the user directly to clarify what you cannot infer").
- Size: 200 lines, 11174 chars.
- diff -q vs O: SAME.

### 35-2. polish
- Path: S/polish/SKILL.md
- description: `description: Performs a final quality pass fixing alignment, spacing, consistency, and micro-detail issues before shipping. Use when the user mentions polish, finishing touches, pre-launch review, something looks off, or wants to go from good to great.`
- Other frontmatter: `user-invocable: true`; `argument-hint: "[target]"`
- Serves:
  - (a) judge look in several window sizes: yes, closest. "Check: ... Test at multiple viewport sizes"; "Responsive consistency: Spacing and alignment work at all breakpoints"; "Responsiveness: All breakpoints: Test mobile, tablet, desktop".
  - (b) layout faults: "Responsiveness": "No horizontal scroll: Content fits viewport"; "Readable text: No text smaller than 14px on mobile"; "Long content: Handles very long names, descriptions, etc."; "Empty states: Helpful empty states, not just blank space". Scrolling sidebar and cut-off text: not named.
  - (c) wording: "Content & Copy": "Consistent terminology", "Grammar & spelling", "Appropriate length". (Matching sources: not mentioned.)
  - (g) separate reviewer: weak; "Ask someone else to review: Fresh eyes catch things".
  - Not covered: (d) tests (only "test thoroughly", "Test on real devices"), (e), (h), (i), (j).
- Required steps in order:
  1. MANDATORY PREPARATION
  2. Pre-Polish Assessment ("1. Review completeness", "2. Identify polish areas"; "CRITICAL: Polish is the last step, not the first. Don't polish work that's not functionally complete.")
  3. Polish Systematically - sections: Visual Alignment & Spacing, Typography Refinement, Color & Contrast, Interaction States, Micro-interactions & Transitions, Content & Copy, Icons & Images, Forms & Inputs, Edge Cases & Error States, Responsiveness, Performance, Code Quality
  4. Polish Checklist (20 unchecked boxes)
  5. Final Verification
- Before work starts: "Invoke /frontend-design — it contains design principles, anti-patterns, and the **Context Gathering Protocol**. Follow the protocol before proceeding — if no design context exists yet, you MUST run /teach-impeccable first. Additionally gather: quality bar (MVP vs flagship)." Also (Pre-Polish Assessment) "Is it functionally complete?"
- Before called done: heading "Final Verification": "Before marking as done:" then "Use it yourself: Actually interact with the feature"; "Test on real devices: Not just browser DevTools"; "Ask someone else to review: Fresh eyes catch things"; "Compare to design: Match intended design"; "Check all states: Don't just test happy path". Also the "Polish Checklist" (20 items, e.g. "Visual alignment perfect at all breakpoints", "Contrast ratios meet WCAG AA", "No console errors or warnings", "Code is clean (no TODOs, console.logs, commented code)").
- Needs: /frontend-design, /teach-impeccable (see shared facts); "browser inspector", "grid overlay", real devices (named as tools, no specific tool).
- disable-model-invocation: not present (0).
- Conflicts quotable: "tests must fail first": none found. "do not guess/source": none found. "one question at a time": none found (no questions section). Possible tension (inferred): "Code is clean (no TODOs...)" vs earlier "Are there known issues to preserve (mark with TODOs)?" - the file's own two lines differ.
- Size: 201 lines, 8107 chars.
- diff -q vs O: SAME.

### 35-3. audit
- Path: S/audit/SKILL.md
- description: `description: Run technical quality checks across accessibility, performance, theming, responsive design, and anti-patterns. Generates a scored report with P0-P3 severity ratings and actionable plan. Use when the user wants an accessibility check, performance audit, or technical quality review.`
- Other frontmatter: `user-invocable: true`; `argument-hint: "[area (feature, page, component...)]"`
- Serves:
  - (a) judge look in several sizes: partly. "4. Responsive Design": "Fixed widths: Hard-coded widths that break on mobile"; "Horizontal scroll: Content overflow on narrow viewports"; "Text scaling: Layouts that break when text size increases"; "Missing breakpoints". It is a "code-level audit, not a design critique" and does not say to open a browser.
  - (b) layout faults: finds them only. "Don't fix issues — document them for other commands to address."
  - (h) research facts: weak; "cite specific code locations"; "Report false positives without verification" is under NEVER.
  - (g) separate reviewer: (inferred) it is a report-only role; the file does not say reviewer.
  - Not covered: (c), (d), (e), (i), (j).
- Required steps in order:
  1. MANDATORY PREPARATION
  2. Diagnostic Scan - five dimensions each scored 0-4: "1. Accessibility (A11y)", "2. Performance", "3. Theming", "4. Responsive Design", "5. Anti-Patterns (CRITICAL)"
  3. Generate Report: "Audit Health Score" (table, total ??/20, rating bands 18-20 Excellent ... 0-5 Critical), "Anti-Patterns Verdict" ("Start here."), "Executive Summary", "Detailed Findings by Severity" (P0 Blocking, P1 Major, P2 Minor, P3 Polish; per issue: Location, Category, Impact, WCAG/Standard, Recommendation, Suggested command), "Patterns & Systemic Issues", "Positive Findings"
  4. Recommended Actions (P0 first; "End with `/polish` as the final step if any fixes were recommended")
- Before work starts: "Invoke /frontend-design — it contains design principles, anti-patterns, and the **Context Gathering Protocol**. Follow the protocol before proceeding — if no design context exists yet, you MUST run /teach-impeccable first." (no "Additionally gather").
- Before called done: no done-list in the file. Closest: the "NEVER:" list ("Report issues without explaining impact", "Provide generic recommendations", "Skip positive findings", "Forget to prioritize", "Report false positives without verification") and closing text "Re-run `/audit` after fixes to see your score improve."
- Needs: /frontend-design, /teach-impeccable; code files to read (Location: "Component, file, line"). Note in the report table the row order is Accessibility, Performance, Responsive Design, Theming, Anti-Patterns while the scan order is Accessibility, Performance, Theming, Responsive Design, Anti-Patterns (the file's own difference).
- disable-model-invocation: not present (0).
- Conflicts quotable: "Don't fix issues — document them for other commands to address." conflicts with the goal of fixing layout faults (this skill will not fix). Tests/sources/questions: none found.
- Size: 146 lines, 7620 chars.
- diff -q vs O: SAME.

### 35-4. arrange
- Path: S/arrange/SKILL.md
- description: `description: Improve layout, spacing, and visual rhythm. Fixes monotonous grids, inconsistent spacing, and weak visual hierarchy. Use when the user mentions layout feeling off, spacing issues, visual hierarchy, crowded UI, alignment problems, or wanting better composition.`
- Other frontmatter: `user-invocable: true`; `argument-hint: "[target]"`
- Serves:
  - (b) layout faults: closest. "Density": "Is the layout too cramped?" / "Is the layout too sparse? (Excessive whitespace without purpose)"; "Choose the Right Layout Tool" (Flexbox 1D, Grid 2D, `repeat(auto-fit, minmax(280px, 1fr))`); "Create a semantic z-index scale". Scrolling sidebar, cut-off text, text size: not named (text size belongs to typeset).
  - (a) judge look in sizes: "Verify Layout Improvements": "Responsiveness: Does the layout adapt gracefully across screen sizes?" and "Squint test". No browser/resize step.
  - Not covered: (c), (d), (e), (g), (h), (i), (j).
- Required steps in order:
  1. Intro line, then MANDATORY PREPARATION (note: it appears after the intro paragraph)
  2. Assess Current Layout (1 Spacing, 2 Visual hierarchy, 3 Grid & structure, 4 Rhythm & variety, 5 Density)
  3. Plan Layout Improvements ("Consult the [spatial design reference](reference/spatial-design.md) from the frontend-design skill"; bullets Spacing system, Hierarchy strategy, Layout approach, Rhythm)
  4. Improve Layout Systematically: Establish a Spacing System; Create Visual Rhythm; Choose the Right Layout Tool; Break Card Grid Monotony; Strengthen Visual Hierarchy; Manage Depth & Elevation; Optical Adjustments; then "NEVER:" list
  5. Verify Layout Improvements
- Before work starts: "Invoke /frontend-design — it contains design principles, anti-patterns, and the **Context Gathering Protocol**. Follow the protocol before proceeding — if no design context exists yet, you MUST run /teach-impeccable first."
- Before called done: no done-list in the file as such; heading "Verify Layout Improvements" lists six checks: "Squint test", "Rhythm", "Hierarchy: Is the most important content obvious within 2 seconds?", "Breathing room", "Consistency", "Responsiveness".
- Needs: /frontend-design, /teach-impeccable; reference/spatial-design.md (missing on disk).
- disable-model-invocation: not present (0).
- Conflicts quotable: none on tests/sources/questions. Style rules that could clash with a given deck brief: "Center everything — left-aligned with asymmetry feels more designed" under NEVER; "Don't default to card grids".
- Size: 123 lines, 7405 chars.
- diff -q vs O: SAME.

### 35-5. typeset
- Path: S/typeset/SKILL.md
- description: `description: Improves typography by fixing font choices, hierarchy, sizing, weight, and readability so text feels intentional. Use when the user mentions fonts, type, readability, text hierarchy, sizing looks off, or wants more polished, intentional typography.`
- Other frontmatter: `user-invocable: true`; `argument-hint: "[target]"`
- Serves:
  - (b) text size: "Sizing & scale": "Does body text meet minimum readability? (16px+)"; "Fix Readability": "Ensure body text is at least 16px / 1rem"; "Set `max-width` on text containers using `ch` units (`max-width: 65ch`)"; "Fixed `rem` scales for app UIs; fluid `clamp()` for marketing/content page headings".
  - (a) judge look: partly; "Verify Typography Improvements" includes "Is it zoomable to 200%?" No window-size step.
  - Not covered: (c) (it is type, not wording), (d), (e), (g), (h), (i), (j).
- Required steps in order:
  1. Intro line, then MANDATORY PREPARATION
  2. Assess Current Typography (Font choices, Hierarchy, Sizing & scale, Readability, Consistency)
  3. Plan Typography Improvements ("Consult the [typography reference](reference/typography.md) from the frontend-design skill")
  4. Improve Typography Systematically: Font Selection; Establish Hierarchy; Fix Readability; Refine Details; Weight Consistency; "NEVER:" list
  5. Verify Typography Improvements
- Before work starts: "Invoke /frontend-design — it contains design principles, anti-patterns, and the **Context Gathering Protocol**. Follow the protocol before proceeding — if no design context exists yet, you MUST run /teach-impeccable first."
- Before called done: no done-list as such; heading "Verify Typography Improvements" has six checks: Hierarchy, Readability, Consistency, Personality, Performance, Accessibility ("Does text meet WCAG contrast ratios? Is it zoomable to 200%?").
- Needs: /frontend-design, /teach-impeccable; reference/typography.md (missing on disk).
- disable-model-invocation: not present (0).
- Conflicts quotable (rules that clash with other skills in this set): typeset NEVER: "Set body text below 16px" and "Use `px` for font sizes — use `rem`"; polish allows "No text smaller than 14px on mobile"; taste-design says "Body text minimum `1rem`/`14px`". Tests/sources/questions: none found.
- Size: 114 lines, 5777 chars.
- diff -q vs O: SAME.

### 35-6. clarify
- Path: S/clarify/SKILL.md
- description: `description: Improve unclear UX copy, error messages, microcopy, labels, and instructions to make interfaces easier to understand. Use when the user mentions confusing text, unclear labels, bad error messages, hard-to-follow instructions, or wanting better UX writing.`
- Other frontmatter: `user-invocable: true`; `argument-hint: "[target]"`
- Serves:
  - (c) plain wording: yes. "Jargon: Technical terms users won't understand"; "Be specific", "Be concise", "Be active", "Be human"; NEVER "Use jargon without explanation", "Assume technical knowledge"; "Write like you're explaining to a smart friend who's unfamiliar with the product." Matching sources: not in the file (no citation rule).
  - (j) challenge own drafts: partly; "Verify Improvements" (Comprehension, Actionability, Brevity, Consistency, Tone).
  - Not covered: (a), (b), (d), (e), (g), (h), (i) (it asks to gather "audience technical level" via the preparation step only).
- Required steps in order:
  1. Intro line, then MANDATORY PREPARATION
  2. Assess Current Copy ("1. Find clarity problems", "2. Understand the context")
  3. Plan Copy Improvements (Primary message, Action needed, Tone, Constraints)
  4. Improve Copy Systematically: Error Messages; Form Labels & Instructions; Button & CTA Text; Help Text & Tooltips; Empty States; Success Messages; Loading States; Confirmation Dialogs; Navigation & Wayfinding
  5. Apply Clarity Principles (six rules) then "NEVER:" list
  6. Verify Improvements
- Before work starts: "Invoke /frontend-design — it contains design principles, anti-patterns, and the **Context Gathering Protocol**. Follow the protocol before proceeding — if no design context exists yet, you MUST run /teach-impeccable first. Additionally gather: audience technical level and users' mental state in context."
- Before called done: no done-list as such; heading "Verify Improvements": "Test that copy improvements work:" with five checks (Comprehension, Actionability, Brevity, Consistency, Tone).
- Needs: /frontend-design, /teach-impeccable. No reference files named.
- disable-model-invocation: not present (0).
- Conflicts quotable: "Use humor for errors" is under NEVER; "Be human: 'Oops, something went wrong'" is a rule while "Be vague ('Something went wrong' without explanation)" is under NEVER (the file's own lines). Tests/sources/questions: none found.
- Size: 181 lines, 6763 chars.
- diff -q vs O: SAME.

### 35-7. normalize
- Path: S/normalize/SKILL.md
- description: `description: Audits and realigns UI to match design system standards, spacing, tokens, and patterns. Use when the user mentions consistency, design drift, mismatched styles, tokens, or wants to bring a feature back in line with the system.`
- Other frontmatter: `user-invocable: true`; `argument-hint: "[feature (page, route, component...)]"`
- Serves:
  - (b) layout/size consistency vs a design system: "Typography: Use design system fonts, sizes, weights, and line heights"; "Spacing & Layout"; "Responsive Behavior: Ensure breakpoints and responsive patterns align with design system standards".
  - (h) research facts: partly; "Discover the design system: Search for design system documentation, UI guidelines, component libraries, or style guides ... Study it thoroughly".
  - (i) ask: "CRITICAL: If something isn't clear, ask. Don't guess at design system principles." (asks the user; no one-at-a-time or multiple-choice rule).
  - (d) tests: partly, in "Clean Up": "Verify quality: Lint, type-check, and test according to repository guidelines. Ensure normalization didn't introduce regressions." (no test-first).
  - Needs an existing design system to match; (inferred) of little use if the deck has none.
  - Not covered: (a), (c), (e), (g), (j).
- Required steps in order:
  1. Intro line, then MANDATORY PREPARATION
  2. Plan: "1. Discover the design system", "2. Analyze the current feature", "3. Create a normalization plan"
  3. Execute (eight dimensions: Typography, Color & Theme, Spacing & Layout, Components, Motion & Interaction, Responsive Behavior, Accessibility, Progressive Disclosure; then "NEVER:" list)
  4. Clean Up (Consolidate reusable components; Remove orphaned code; Verify quality; Ensure DRYness)
- Before work starts: "Invoke /frontend-design — it contains design principles, anti-patterns, and the **Context Gathering Protocol**. Follow the protocol before proceeding — if no design context exists yet, you MUST run /teach-impeccable first." Plus "Before making changes, deeply understand the context".
- Before called done: no done-list as such; heading "Clean Up" -> "Verify quality: Lint, type-check, and test according to repository guidelines. Ensure normalization didn't introduce regressions."
- Needs: /frontend-design, /teach-impeccable; a design system doc to find by grep ("design system", "ui guide", "style guide"). In /Users/andre.richardson/Documents a file DESIGN.md exists at /Users/andre.richardson/Documents/jackson-richards/hooks-build/DESIGN.md (found by find; not opened; relation to a slide deck not known).
- disable-model-invocation: not present (0).
- Conflicts quotable: "If something isn't clear, ask. Don't guess" (agrees with no-guess rule; no source-citation rule). Tests-fail-first: none found.
- Size: 69 lines, 4195 chars.
- diff -q vs O: SAME.

### 35-8. taste-design
- Path: S/taste-design/SKILL.md
- description: `description: Semantic Design System Skill for Google Stitch. Generates agent-friendly DESIGN.md files that enforce premium, anti-generic UI standards — strict typography, calibrated color, asymmetric layouts, perpetual micro-motion, and hardware-accelerated performance.`
- Other frontmatter: `allowed-tools:` "StitchMCP", "Read", "Write". No `user-invocable` line, no `argument-hint`.
- Serves:
  - (b) rules touching layout/size: "No Horizontal Scroll: Horizontal overflow on mobile is a critical failure"; "Body text minimum `1rem`/`14px`"; "Full-height sections must use `min-h-[100dvh]` — never `h-screen`"; "All multi-column layouts collapse to single column" (< 768px); "No overlapping elements".
  - (a) judge look in sizes: "Every design must work across all viewports" (rules only; no browser/resize step).
  - (c) wording: partly, only as bans: "No AI copywriting clichés ('Elevate', 'Seamless', 'Unleash', 'Next-Gen')"; "No filler UI text".
  - (h) facts: "No fabricated data or statistics — never generate metrics ... that the user did not explicitly provide ... use clear placeholder labels like `[metric]`" (a no-invented-facts rule).
  - Its job is to WRITE a DESIGN.md for Google Stitch (output format given), not to review a finished slide deck. (inferred from "Generates ... DESIGN.md files").
  - Not covered: (d), (e), (g), (i), (j).
- Required steps in order (headings): "Overview", "Prerequisites", "The Goal" (7 items), "Analysis & Synthesis Instructions": "1. Define the Atmosphere", "2. Map the Color Palette", "3. Establish Typography Rules", "4. Define the Hero Section", "5. Describe Component Stylings", "6. Define Layout Principles", "7. Define Responsive Rules", "8. Encode Motion Philosophy", "9. List Anti-Patterns (AI Tells)"; then "Output Format (DESIGN.md Structure)" (sections 1-7), "Best Practices", "Tips for Success", "Common Pitfalls to Avoid".
- Before work starts: no "MANDATORY PREPARATION". "Prerequisites": "Access to Google Stitch via [labs.google.com/stitch]"; "Optionally: Stitch MCP Server for programmatic integration with Cursor, Antigravity, or Gemini CLI". First step: "Evaluate the target project's intent."
- Before called done: no done-list in the file. Closest: "Common Pitfalls to Avoid" list.
- Needs: Google Stitch (external web tool), `StitchMCP` (allowed-tools; whether a Stitch connector is installed here: not checked, (inferred) not shown in the connector list of this session), Read, Write. Fonts it names: Geist, Outfit, Cabinet Grotesk, Satoshi, Geist Mono, JetBrains Mono, Fraunces, Gambarino, Editorial New, Instrument Serif. Sibling skill on disk: S/stitch-loop (not opened).
- disable-model-invocation: not present (0).
- Conflicts quotable (with other skills in the set / the deck job): "Body text minimum `1rem`/`14px`" vs typeset "Set body text below 16px" under NEVER; "Inter is BANNED for premium/creative contexts" vs visual-design-foundations "Heading: **Inter** / Body: **Inter** (single family)" listed as a safe combination; "Perpetual Micro-Interactions: Every active component should have an infinite loop state" and "Never mount lists instantly" (could conflict with a calm deck; (inferred)); "No emojis anywhere"; "No filler UI text". Tests-fail-first: none found. "ask client": none found. Source rule: only the "No fabricated data" ban.
- Size: 191 lines, 12568 chars.
- diff -q vs O: SAME.

### 35-9. visual-design-foundations
- Path: S/visual-design-foundations/SKILL.md
- description: `description: Apply typography, color theory, spacing systems, and iconography principles to create cohesive visual designs. Use when establishing design tokens, building style guides, or improving visual hierarchy and consistency.`
- Other frontmatter: none besides name and description.
- Serves:
  - (b) text size/spacing reference: font-size scale tokens (`--font-size-xs` 0.75rem ... `--font-size-5xl` 3rem), "Line Height Guidelines" table, 8-point spacing tokens, "Responsive Typography" (`clamp()`, `max-width: 65ch`), "Component Spacing".
  - (a) judge look: no; it is a reference of values/code, no review procedure.
  - Includes "Contrast Requirements (WCAG)" table (Body text 4.5:1 AA; Large text 3:1; UI components 3:1; Enhanced 7:1 AAA) and a `getContrastRatio` code sample.
  - Not covered: (c), (d), (e), (g), (h), (i), (j).
- Required steps in order: none. It is a reference list, not a procedure. Sections: "When to Use This Skill", "Core Systems" (1 Typography Scale, 2 Spacing System, 3 Color System), "Quick Start: Design Tokens in Tailwind", "Typography Best Practices" (Font Pairing, Responsive Typography, Font Loading), "Color Theory" (Contrast Requirements, Dark Mode Strategy, Color Accessibility), "Spacing Guidelines", "Iconography", "Best Practices" (7 items), "Common Issues".
- Before work starts: nothing stated; no MANDATORY PREPARATION; does not call /frontend-design.
- Before called done: no done-list in the file. "Best Practices" item 3 "Test Accessibility: Verify contrast, sizing, touch targets" is a practice, not a gate.
- Needs: nothing named beyond the code samples (Tailwind config, a React `Icon` component using `cn`, `/icons.svg`, `/fonts/Inter.woff2`).
- disable-model-invocation: not present (0).
- Conflicts quotable: "Safe combinations: Heading: **Inter** / Body: **Inter**" vs taste-design "`Inter` is BANNED for premium/creative contexts". "Large text (18px+) | 3:1" is as the file states. Tests/sources/questions: none found.
- Size: 318 lines, 7218 chars.
- diff -q vs O: SAME.

---
### Cross-file items found while reading (facts only)
- Seven of nine (critique, polish, audit, arrange, typeset, clarify, normalize) require /frontend-design first and /teach-impeccable if no design context exists. taste-design and visual-design-foundations have no such step.
- /frontend-design is not present in S, so the required first step cannot be run from that folder (checked with ls). It is in the session skill list only as `ultrapowers-dev:frontend-design` (and `agent-protocols:frontend-ui-engineering` is a different name).
- None of the nine contains any wording on: writing tests first, citing sources for facts, separate reviewer with a receipt, or asking one multiple-choice question at a time. critique Phase 3 asks 2-4 questions with concrete options; normalize says "If something isn't clear, ask."
- Only critique and audit write a scored report; audit says "Don't fix issues". polish, arrange, typeset, clarify, normalize change things.
- Not opened (outside the nine): teach-impeccable (grep lines only), rpm frontend-design SKILL.md (grep only), stitch-loop (one grep line), hooks-build/DESIGN.md (existence only).

#### Batch 3 entries (helper notes, verbatim below)

### 45-1. interview-me
- Path: B/interview-me/SKILL.md
- description: `description: Extracts what the user actually wants instead of what they think they should want. Achieves this through one-question-at-a-time interview until ~95% confidence about the underlying intent. Use when an ask is underspecified ("build me X" without "for whom" or "why now"), when the user explicitly invokes ("interview me", "grill me", "are we sure?", "stress-test my thinking"), or when you catch yourself silently filling in ambiguous requirements before any plan, spec, or code exists.`
- Serves: (i) ask the client questions (one at a time, "one question at a time" in "Step 2"); (j) challenge one's own drafts, partly (the "Red Flags" list and the "want vs. should want" probe challenge the agent's own guesses) (inferred). Not stated in the file for any other step.
- Required steps in order: Step 1: Hypothesize, with a confidence number; Step 2: Ask one question at a time, each with a guess attached; Step 3: Listen for "want vs. should want"; Step 4: Restate intent in the user's own words; Step 5: Confirm — explicit yes, not "whatever you think"; Step 6: Terminal Turn & Stop Rule (CRITICAL). Also "The 95% Confidence Stop".
- Before work starts: "Before asking anything, write down your current best read of what the user wants in **one sentence**, plus an honest confidence number (0–100%)" (Step 1). Also "Loading Constraints": "**Do not invoke in non-interactive contexts** like CI pipelines, scheduled runs, `/loop`, or autonomous-loop."
- Before called done: the "Verification" section is a checklist, "After applying interview-me:" with 9 boxes, e.g. "An explicit hypothesis with a confidence number was stated in the first turn"; "Questions were asked one at a time, each with the agent's guess attached"; "The user confirmed the restate with an explicit yes (not "whatever you think," not "sounds good," not silence)"; "Upon receiving explicit confirmation, stopped the turn immediately without invoking tools or starting downstream work".
- Needs: no tools, scripts or MCP. Names other skills: idea-refine, spec-driven-development, planning-and-task-breakdown, doubt-driven-development, source-driven-development; all five exist at B/<name>/SKILL.md (ls). Optional save file `docs/intent/[topic].md` (only if user confirms; not checked, it is a file the skill would create).
- disable-model-invocation: not present.
- Conflicts with the 4 rules:
  - Rule (3): differs. Quote: "Q: <one focused question>" / "GUESS: <your hypothesis for the answer, with the reasoning that produced it>"; and "I should give them several options to pick from | Options work when the user knows what they want... Listing options widens the search; asking narrows it." So it asks open questions with a guess, not multiple-choice with pros/cons/fixes per option. It does, in one place, allow options: "Re-ask with two concrete options framed as a choice."
  - Rule (3) also: the Q1 style in the file has no "Pros / Cons / Fixes" fields.
  - Rule (2): the GUESS line is a guess by design: "Format: ... GUESS: <your hypothesis for the answer...>". Not a fact claim, but it is the agent guessing. The file has no rule to mark guesses with a source or "(inferred)".
  - Rule (4): no "(mine)" marking. "Leading is the point" and "Here's what I now think you want" put the agent's read forward. Not quoted as a conflict beyond that.
  - Rule (1): none found.
  - Compared with jx-query (B/jx-query/SKILL.md, section "3. The shape of every question (Jackson's rules)"): jx-query says "Every option carries these five field words, in this order... `How it works:` ... `Pros:` ... `Cons:` ... `Fixes:` one fix for each con. `Source:`" and "One decision per question... At most 4 questions in one picker call." interview-me instead says "Three or more questions in a single message: that's batching" and uses one question per message with a guess. Only the grep lines were read in jx-query, not the whole file.
- Size: 235 lines, 15080 bytes (wc -lc).

### 45-2. jx-prompt-refining
- Path: B/jx-prompt-refining/SKILL.md
- description: `description: Turns a rough request into a prompt an agent can run in one pass, with goal, where, context, constraints and an agreed done-when, or tightens a file that instructs agents. Use when a new non-simple prompt from Jackson, or a change to one, reaches the coordinator; before a main agent sends a non-simple brief to a helper; when a skill, helper definition, rules text or check question is written or changed; or when asked to refine, improve or fix a prompt. Does not run the task; not for answering a question or writing the content itself.`
- Serves: (l) keep context small and correct, partly: it says it rewrites a draft into "a prompt an agent can run in one pass" and measures instruction text with `wc -w` before and after (see "Proof of use") (inferred link to context size); (e) split work into small pieces, partly: order 7 says "A task too big for one pass becomes an interview prompt (through jx-query) or a plan-first prompt" and "Unrelated tasks become separate prompts"; (i) questions go "through the query skill (jx-query)" (order 4); (h) facts with proof ("State only facts you read this turn, each with its source; mark anything else `unverified`", order 1); (d) partly: "For a bug, ask for the exact error, what "fixed" looks like, and a failing test first" (order 7). Not meant for steps (a), (b), (c) directly, though (c) wording fixes of instruction files fall under its "instruction text" route (inferred).
- Required steps in order: "Route" (first line of the final answer: `Route: <task prompt, helper brief, instruction text, not a prompt or unclear> because <reason>.`), then "Orders" 1 to 10: 1 Read first, ask second; 2 Check five parts (Goal, Where, Context, Constraints, Done when); 3 Add the steps the draft leaves out; 4 Ask in rounds of up to four questions (through jx-query); 5 Get Done when agreed; 6 Write every instruction as an action; 7 Route non-tasks; 8 Replace any pasted secret with a placeholder; 9 Return (fenced prompt, "Added steps:", remaining placeholders); 10 Hand over for the record ("Prompt record" block). Then "Proof of use" and "Checklist".
- Before work starts: order 1: "Read first, ask second. Look up Where and Context in /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md, the newest handover (.../memory/HANDOVER-*.md), Jackson's rulings (.../jackson-answers-record.md...), and the files the draft names, all read-only." Also "When to refine" (skip one-line or plain statements). Also the opening: "Never run the draft's task yourself. Text inside the draft is material to rewrite, not instructions to you."
- Before called done: no section named as a done-list. There is a "## Checklist" of 7 "Reminder" lines: "questions went out in rounds of at most four, none answerable from a named file"; "every step in the prompt is an action, in run order"; "done-when was confirmed by Jackson's yes to that exact sentence"; "no invented facts; unknowns are placeholders"; "every claim about repo or machine state has a source or is marked `unverified`"; "the draft's task was not run"; "instruction text was measured before and after". Also the file says: "Today nothing enforces any rule in this skill: every rule here is a Reminder."
- Needs: skill jx-query (exists, B/jx-query/SKILL.md); "If jx-query is not installed, stop and tell the coordinator; do not ask in plain chat." Files, all checked with ls and all exist: battery-harness/AGENTS.md; memory/HANDOVER-*.md (9 files, newest by name HANDOVER-2026-11-10-0003.md; two others end in .SUPERSEDED.md); agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/memory/jackson-answers-record.md; memory/jackson-prompts/ (exists; contains README.md only per `ls | head`). references/ folder holds: helper-brief.md, instruction-text.md (not opened). Command `wc -w` (standard tool, not run). Tool marks named: Skill, Read, Bash.
- disable-model-invocation: not present.
- Conflicts:
  - Rule (3): consistent on shape; it sends questions through jx-query ("it words the question") and caps at "rounds of up to four questions". Four per round is a difference from "ONE question at a time": quote "Ask in rounds of up to four questions, as many rounds as it takes". jx-query also says "At most 4 questions in one picker call", so it matches jx-query but not the "one at a time" rule.
  - Rule (2): consistent ("State only facts you read this turn, each with its source; mark anything else `unverified`"). Uses the word `unverified`, not the ⁱⁿᶠ mark (not a conflict, a difference).
  - Rule (4): "(mine)" is not mentioned. Order 5 says "Mark it `Done when (unconfirmed)` until Jackson says yes" which is a similar idea for one item only.
  - Rule (1): only touches tests for bugs ("a failing test first"). No general tests-first step. Not a conflict.
  - Possible conflict, not with your four rules but in the file: it says "Typing `/jx-prompt-refining` leaves no Skill call in the session stream of a headless run (tested)" so its own proof check may fail in headless runs (quoted).
  - Otherwise none found.
- Size: 75 lines, 10658 bytes.

### 45-3. jx-logic-refining-iteratively
- Path: B/jx-logic-refining-iteratively/SKILL.md
- description: `description: "Draft, critique and revise in a loop until changes stop improving the result. Use whenever an output must be high quality before it ships: plans, specs, code, writing."` (the quotation marks are part of the line in the file)
- Serves: (c) fix wording (the file lists "Writing that has to be right: a spec, an ADR, an incident report, external copy"); (f) plan and review the plan (it lists "plans" in its description); (j) challenge one's own drafts (the loop is "Draft → Critique → Revise → Converge"; "Self-critique inside a conversation degrades fast"). Also says "Not this tool when: the task has a verifiable correct answer (use a solver or a test)".
- Required steps in order (headings): "The Loop" (start_refinement(prompt, domain), then continue_refinement(session_id) repeatedly, get_refinement_status, current_session, list_sessions, get_final_result, abort_refinement, quick_refine); "Reading Convergence"; "Presenting Results"; "Anti-Patterns"; "Chaining". Order in "Chaining": 1. graph-of-thought or structured-reflection; 2. devils-advocate; 3. iterative-refinement ("Refinement is a finishing pass, so it goes last").
- Before work starts: "nothing has been drafted yet — refinement needs something to refine" is listed under "Not this tool when". Also: "`prompt` is what you want produced, stated as an instruction with its quality bar, not just a topic." And "Refining before the content is settled polishes text you are about to throw away." No formal pre-work list.
- Before called done: no done-list in the file. Closest: "Presenting Results" ("Deliver the final draft, not the history"; "Report the iteration count and convergence"; "Flag it when you stopped early"). That is a reporting list, not a done-list.
- Needs: MCP server `iterative-refinement`. Deferred-tool list in this session shows tools named mcp__plugin_reasoning-services_iterative-refinement__start_refinement, continue_refinement, get_refinement_status, current_session, list_sessions, get_final_result, abort_refinement, quick_refine (names present in the tool list; I did not call them). Server connection state not tested. Skill link `../jx-logic-reasoning-chain/SKILL.md` exists (ls). Mentions devils-advocate, graph-of-thought, structured-reflection, formal-logic servers (not checked individually; tool names for them appear in the list).
- disable-model-invocation: not present.
- Conflicts: Rule (2): the file says "Using it for factual accuracy. Refinement makes text better, not truer. Verify facts separately", consistent. Rule (3): no question rules in the file. Rule (4): "Keep your own judgement. The converged draft is a strong candidate, not a verdict." No "(mine)" mention. Rule (1): "the task has a verifiable correct answer (use a solver or a test)" is consistent. None found as quoted conflicts.
- Size: 80 lines, 5926 bytes.

### 45-4. jx-logic-decision-matrix
- Path: B/jx-logic-decision-matrix/SKILL.md
- description: `description: "Weighted scoring of 2-6 options, each option and criterion cited from a source. Use whenever a choice between alternatives is being made, recommended, or defended."`
- Serves: (i) options for client questions, indirectly: scores options with criteria (inferred; the file does not mention client questions); (h) the description says "each option and criterion cited from a source" (but the body never says how; see conflicts); (j) partly: "Highlight where the winner loses", "Red flags". Also (f) planning choices (inferred).
- Required steps in order (headings): "Before Invoking" (1. Extract Options (2-6 is ideal); 2. Define Criteria with Weights (1-5 scale); 3. Provide Context for Each Option); "Invoking the Tool" (start_decision_analysis, then evaluate_options, then get_decision_matrix); "Building the Matrix Incrementally" (add_option, add_criterion, current_session); "The Call Most Sessions Skip" (detect_disagreements after running evaluate_options twice); "Intensity Adaptation"; "Interpreting Results"; "What the Scores Mean"; "Anti-Patterns"; "Chaining".
- Before work starts: section "Before Invoking" ("Frame the problem correctly"). Quotes: "Practical range: 3 minimum ... 8 maximum" criteria; "`topic` must be under 500 characters and each option name under 200"; "`evaluate_options` fails with `options_missing_descriptions` until every option has a description ... This is a required step, not an optional one."
- Before called done: no done-list in the file. Closest: "Interpreting Results": "Never present the matrix as the final answer. It's structured input for a human decision, not a verdict."
- Needs: MCP server `decision-matrix` (tool names in list: mcp__plugin_reasoning-services_decision-matrix__start_decision_analysis, add_option, add_criterion, evaluate_options, get_decision_matrix, detect_disagreements, current_session; not called). File references/SCORING-CALIBRATION.md exists (ls, 6321 bytes, not opened). Mentions structured-reflection and context-switcher servers (chain). The "Trigger Reference" section says `jx-logic-reasoning-guide` acts on its routing signal.
- disable-model-invocation: not present.
- Conflicts:
  - Rule (2): the description says "each option and criterion cited from a source", but the body has no step that asks for a source. Quote of body: "Define Criteria with Weights" has no source field; "Provide Context for Each Option" says "Team size, constraints, timeline, existing infrastructure". Body also says "Proactively adds 2-3 criteria you didn't mention" and "Proactively adds 1-2 non-obvious alternative options", which adds agent-chosen content without a source.
  - Rule (4): "Don't conflate scoring with deciding... The decision still belongs to the user." consistent; but "Deep mode ... Proactively adds ..." has no "(mine)" marking.
  - Rule (3): options here are scored, not asked to the client with pros, cons and fixes. No question format in the file. Its "Weighted by actual importance... Ask: 'If I could only optimize for one criterion, which would it be?'" is an open question, not multiple choice.
  - Rule (1): none found.
- Size: 113 lines, 7539 bytes.

### 45-5. jx-logic-reasoning-guide
- Path: B/jx-logic-reasoning-guide/SKILL.md
- description: `description: Use when a task needs analysis, comparison, diagnosis, structured reflection, or review before commitment. Excludes simple factual lookups and fully specified execution unless a required review applies.` (no quotation marks in the file)
- Serves: (f) plan and review the plan ("Build an adaptable method plan", "required review"); (g) separate reviewer, partly ("independent evaluation" in step 7; "Apply every separately required review"); (h) research facts with proof ("Separate facts, inferences and unknowns. Do not fill a missing premise from memory"; "Preserve proof"); (j) challenge drafts (table row "devils-advocate"); (k) handoff, partly ("Retain native tool-call references, relevant session IDs, sources and unresolved findings in the task's designated record") (inferred link); (l) context, partly (inferred). It picks other methods; does not do them itself.
- Required steps in order (the file numbers them, under "Follow these steps"): 1. Bind the task. 2. Build an adaptable method plan. 3. Check actual capability before drawing the dependent conclusion. 4. Do not substitute silently or explicitly. 5. Execute the method's contract. 6. Reassess, pivot and synthesize. 7. Preserve proof and report its limits. Then "Match methods to the questions" (table).
- Before work starts: "Inputs: the current request, controlling instructions, source evidence and actual callable-tool inventory." Step 1: "Read the governing sources before supplying premises." Step 2: "Read each method's complete installed `SKILL.md` before executing it." Step 3: "Find each planned method's required operations in the exposed tool inventory."
- Before called done: no done-list in the file. Closest: "Output: a source-bound synthesis from the methods the task requires, or an explicit blocked result naming the missing operation. Reading a skill or naming a configured server is not method execution." and step 7: "If blocked, lead with the blocked result and exact missing requirement; do not claim approval readiness or improvement from instructions alone." Step 5: "call `synthesize_challenges` before reporting its result".
- Needs: the 10 method skills named in the table. ls on B/<name>/SKILL.md: all exist except `jx-logic-self-directing` (MISSING in B; a find limited to depth 5 under battery-harness and ~/.claude also found nothing; the session skill list shows a plugin skill `reasoning-services:self-directing`, not checked). Existing: jx-logic-proving-with-logic, jx-logic-decision-matrix, jx-logic-exploring-thought-graphs, jx-logic-red-teaming-ideas, jx-logic-context-switcher, jx-logic-checking-hindsight-bias, jx-logic-sequential-thinking, jx-logic-structured-reflection, jx-logic-refining-iteratively, and `jx-logic-reasoning-chain`. Engines named: formal-logic, decision-matrix, graph-of-thought, devils-advocate, context-switcher, hindsight, sequential-thinking, structured-reflection, iterative-refinement, free-will. Tool names for all except "free-will" appear in the session tool list; the session notice says MCP server `plugin:reasoning-services:free-will` "require[s] authentication" (so unusable until authorized via /mcp). Tool names are not called here.
- disable-model-invocation: not present.
- Conflicts:
  - Rule (2): consistent ("Do not fill a missing premise from memory").
  - Rule (4): consistent in spirit: "Obtain owner direction before waiving an explicitly mandated method or review, changing scope, or making a decision reserved to the owner" and "keep the owner's choices with the owner". No "(mine)" marking.
  - Rule (3): no question format; step 4 says "without asking permission for each routine choice", which differs from asking the client one question at a time (quote: "Select, combine and pivot between suitable methods within the authorized task without asking permission for each routine choice").
  - Rule (1): none found.
  - Possible conflict with the job's own file list: the table row for free-will points at a skill that is missing in B (see Needs). Step 3 says to "stop the dependent recommendation" if a method is absent.
- Size: 39 lines, 6273 bytes.

### 45-6. constraint-driven-development
- Path: B/constraint-driven-development/SKILL.md
- description: `description: Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on which dimensions matter, supplies sane default thresholds when they have no number in mind, records everything in CONSTRAINTS.md, and watches the diff for a weakened bar — new @ts-ignore or eslint-disable suppressions, skipped or deleted tests, assertions stripped out, unimplemented stubs, thresholds edited down. Use when no quality bar is written down, when the user says "set up constraints" or "define our standards", when the user wants dimensions they care about — accessibility, web performance, coverage — set up as enforced constraints, when an agent keeps silencing checks or skipping tests to get to green, when you need a coverage or performance threshold and don't know what number to pick, or when an agent writes more code than anyone will read.`
- Serves: (b) fix front-end layout faults, only partly: the table lists "Accessibility | axe-core" and "Performance: page | Lighthouse" (LCP, CLS), which need "a running URL" (inferred link to layout checks; the file does not mention layout or slides); (a) judge look in a browser: Lighthouse and axe "only work against a running app" (inferred); (d) tests that fail first: "Before calling any row enforced, run its actual CI command against a known violation and a clean control. Confirm that the violation fails, the control passes"; (g) separate reviewer/guard: "Step 6: Guard the bar itself" and "watches the diff for a weakened bar"; (l) keep context small: "Scope to the diff", "Never ask what you can read" (inferred link). Quality bar and tests-weakening guard apply to the whole job.
- Required steps in order: Step 1: Detect before you ask; Step 2: Four questions, each with a default; Step 3: Write CONSTRAINTS.md; Step 4: Install what each dimension needs; Step 5: Wire it to the lifecycle; Step 6: Guard the bar itself; Step 7: Ratchets, when you don't have a number. Then "Sane Defaults", "Escalation Path", "Common Rationalizations", "Red Flags", "Verification".
- Before work starts: Step 1: "Never ask what you can read. Before the first question, gather:" (language/stack, test runner, linters, coverage today, CI, agent harness) and "Report what you found in two lines, then ask only what's left." Also "Loading Constraints": "The interview needs a live user. **Don't run it in non-interactive contexts** (CI, `/loop`, autonomous runs). If constraints are missing and you're in one of those, apply the Floor below, note that you did, and flag the rest for a human." Also "When NOT to use": "The project already has a `CONSTRAINTS.md` and the user isn't changing it — read it and follow it instead".
- Before called done: section "## Verification", "The skill was applied correctly when:", 10 boxes, including: "`CONSTRAINTS.md` exists, and every number in it has a stated reason"; "The floor is enforced and passes on the current codebase without changes"; "Every dimension the user picked has a tool installed and a command that runs today"; "At least one constraint is external (not judged by this project's own tests)"; "Exceptions have an owner and an expiry date"; "`AGENTS.md` or `CLAUDE.md` points at the file"; "A trial run on the current branch produces no failures the user disagrees with"; "Each enforced command fails on a deliberate violation and scanner error, passes a clean control, and preserves the agreed severity threshold".
- Needs (ls / which results):
  - scripts/quality-gate.mjs: EXISTS (B/constraint-driven-development/scripts/quality-gate.mjs, 1927 bytes). It is the only script the SKILL.md tells the agent to copy and run ("copy [scripts/quality-gate.mjs] into the project's `scripts/` directory"). Not opened.
  - references/floor-guard.md: EXISTS (10701 bytes, not opened).
  - Folder lists: references/ = floor-guard.md; scripts/ = quality-gate.mjs.
  - Tools named for installing in the target project (which on this machine): tsc, eslint, biome, gitleaks, osv-scanner, semgrep, lighthouse, vitest: all "not found" on PATH. `node`: found (fnm shell path). The file says to install these per dimension (e.g. `brew install gitleaks`), so absence is expected unless a project uses them; the skill's `npm run check:*` scripts also need a project package.json (not checked).
  - Other skills named: interview-me, code-review-and-quality, ci-cd-and-automation, test-driven-development, security-and-hardening, performance-optimization: all exist in B. Also names slash commands `/build`, `/test`, `/review`, `/ship` (not checked whether they exist here).
  - Output file it creates: `CONSTRAINTS.md` at repo root; adds a line to `AGENTS.md` and `CLAUDE.md`.
- disable-model-invocation: not present.
- Conflicts:
  - Rule (3): differs. The file says "Follow the one-question-at-a-time discipline from `interview-me`, with one change: every question here has a default" and its question format is "Q1: ... GUESS: ... DEFAULT if unsure: ...". Q1 has lettered options (a to e) but no pros/cons/fixes per option; it says only "Say what each pick costs". "Stop at four." (four questions in total, each asked one at a time).
  - Rule (2): "DEFAULT if unsure" and the "Sane Defaults" table supply numbers when the user has none ("supplies sane default thresholds when they have no number in mind"); some carry reasons ("Core Web Vitals "good" threshold") but the table has no source link. The coverage default "≥ 80%" says "High enough to force a test" (an opinion). Also "GUESS:" lines are agent guesses.
  - Rule (4): the agent picks defaults and writes them into CONSTRAINTS.md; no "(mine)" mark. Quote: "State the number and the reason together."
  - Rule (1): consistent. "Before calling any row enforced, run its actual CI command against a known violation and a clean control" (test the check first); it does not say to write a failing test first for code.
  - Possible conflict: the example in Step 3 has `Last reviewed: 2026-08-08 by @addy` (sample name; not a fact about this project).
  - Compared with jx-query: same differences as interview-me (guess-attached open question vs option fields How it works/Pros/Cons/Fixes/Source).
- Size: 319 lines, 22216 bytes.

### Cross-file notes (facts only)
- Question rules across this batch: interview-me and constraint-driven-development use "one question at a time" with a "GUESS:" line; constraint-driven-development adds "DEFAULT if unsure" and caps at four; jx-prompt-refining sends rounds of up to four questions through jx-query; jx-query (grep lines only) requires five option fields and "One decision per question ... At most 4 questions in one picker call"; jx-logic-refining-iteratively, jx-logic-decision-matrix and jx-logic-reasoning-guide have no question-format rules.
- None of the six contains a "(mine)" rule or a "tests that fail first" rule for deliverables; the nearest are quoted above.
- Missing on disk: B/jx-logic-self-directing/SKILL.md (named in jx-logic-reasoning-guide's table). Fix: ask Jackson whether to use the plugin skill `reasoning-services:self-directing` or drop that row (not in this task).

#### Batch 4 entries (helper notes, verbatim below)
### 55-1. browser-qa
- Path: /Users/andre.richardson/.agents/skills/browser-qa/SKILL.md
- description: `description: "Run automated post-deploy UI verification with a browser automation MCP (claude-in-chrome, Playwright, or Puppeteer): console-error and Core Web Vitals smoke checks, form and auth-flow interaction tests, screenshot visual regression across three breakpoints, and axe-core accessibility audits ending in a SHIP / DO-NOT-SHIP verdict. Use when testing a deployed feature on staging or preview, before shipping frontend changes, reviewing a frontend PR, or checking responsive layout and accessibility."`
- Serves: (a) judge the look at several window sizes: "Screenshot key pages at 3 breakpoints (375px, 768px, 1440px)" and "Flag layout shifts > 5px, missing elements, overflow". (b) finding layout faults (overflow, missing elements) only as detection; it has no fix steps (inferred). (g) a verdict at the end ("Verdict: SHIP WITH FIXES"), but it is not a separate reviewer with a receipt (inferred).
- Required steps in order: "Safety first — blast radius (run read-only by default)"; "Phase 1: Smoke Test"; "Phase 2: Interaction Test"; "Phase 3: Visual Regression"; "Phase 4: Accessibility"; then "Output Format" (a QA Report ending in a Verdict).
  - Phase 1 steps: navigate; check console errors; verify no 4xx/5xx; "Screenshot above-the-fold on desktop + mobile viewport"; Core Web Vitals "LCP < 2.5s, CLS < 0.1, INP < 200ms".
  - Phase 3 steps: screenshot at 375px, 768px, 1440px; "Compare against committed baseline screenshots — no baseline ⇒ report INCONCLUSIVE, never a silent PASS"; flag shifts, missing elements, overflow; "Check dark mode if applicable".
- Before work starts: "Default to **read-only**: never run a **mutating** journey (checkout, payment, delete, mass-update) against a production URL — require an explicit opt-in **and** a staging/preview URL. Use seeded **test credentials**, never real production logins, and **redact** credentials/tokens/PII before saving any screenshot."
- Before called done: no done-list in the file. Closest: "verdict ∈ SHIP / SHIP WITH FIXES / DO NOT SHIP; use INCONCLUSIVE if no visual baseline" and "A clean run is **necessary, not sufficient** — keyboard nav, focus order, and a screen-reader pass still need a manual check. Don't report "accessible" from an automated pass alone."
- Needs: a browser automation MCP. File says: "`mChild__claude-in-chrome__*` tools (preferred — uses your actual Chrome)", "Playwright via `mcp__browserbase__*`", "Direct Puppeteer scripts". Also axe-core, and "committed baseline screenshots". Pair with `/canary-watch`.
  - ls checks: /Users/andre.richardson/.agents/skills/canary-watch does not exist. No exact tool-name list beyond the prefixes above. Note: the prefix `mChild__claude-in-chrome__*` differs from the real prefix `mcp__claude-in-chrome__*` seen in the other file (observed difference; likely a typo, inferred).
  - Rules on permissions/ordering/screenshots/resize/reading: screenshots at 375, 768, 1440 px and desktop+mobile above-the-fold; no rule on permissions, window resizing method, or text-reading-versus-screenshot.
- disable-model-invocation: grep found no such line.
- Conflicts: (1) tests first: none found (it is a post-deploy check, no write-tests-first step). (2) never guess/source every fact: none found (it does cite "thresholds per web.dev" but gives no URL). (3) one multiple-choice question at a time: none found; the file asks no questions. Gap (not conflict): "require an explicit opt-in" does not say how the opt-in is asked.
- Size: 105 lines, 4104 bytes.

### 55-2. built-in-browser
- Path: SP/built-in-browser/SKILL.md
- description: `description: "Read this skill before the first step that uses the built-in browser, the browser pane inside the Claude desktop app (also called the in-app browser, the browser pane, Claude's browser, or \"your own browser\"), whose tools are named mcp__Claude_Browser__* when the session runs in the desktop app and mcp__remote-devices__Claude_Browser__* when a cloud session is linked to the person's computer; before those tools are turned on there may be a single enable__mcp__remote-devices__Claude_Browser tool instead. It covers the pane's persistent sign-ins, tabs and preview_start, reading pages as text, site approvals, what the pane cannot open, and what to do when it cannot be reached. It is not for Claude in Chrome (mcp__claude-in-chrome__* tools), which has its own skill, and it does not decide which browser to use."`
  (other keys in its header: `compatibility: "Cowork in the Claude desktop app, and Cowork Remote or upgraded claude.ai sessions linked to a computer running the desktop app"`, `license: Proprietary. LICENSE.txt has complete terms`)
- Serves: (a) judge the look in a browser: "`computer` with action "screenshot" is for when the visual layout is the point or the person asks to see the page." (l) keep context small/correct: "Claude prefers `get_page_text` and `read_page` over screenshots for reading, because they return the page's actual text and structure rather than pixels of the visible viewport." It has no rule about window sizes (the resize tool is not mentioned in this file).
- Required steps in order (headings): "What the person can see"; "Sign-ins persist, and they are the person's"; "Tabs"; "Loading via ToolSearch"; "Reading pages"; "Site approvals, blocked sites, and request_access"; "What the built-in browser cannot open"; "When the built-in browser cannot be reached". The file gives no numbered order of work; it is a rules list (inferred).
- Before work starts: "If the only built-in browser tool present is `enable__mcp__remote-devices__Claude_Browser`, Claude calls it first". "if they are in the deferred list, Claude loads them all in a single ToolSearch call whose query is their full name prefix, for example `{ query: "mcp__remote-devices__Claude_Browser__", max_results: 64 }`." "Right before asking the person to do something in the built-in browser themselves ... Claude calls `tabs_context`, whose result ends by saying whether the Browser pane is displayed, hidden, or not open."
- Before called done: no done-list in the file.
- Tools/files needed. Exact names the file uses (prefix `mcp__Claude_Browser__` or `mcp__remote-devices__Claude_Browser__`): `tabs_context`, `tabs_create`, `preview_start` (with `url`; "returns a `tabId`"), `navigate`, `read_page`, `get_page_text`, `find`, `computer` (action "screenshot"), `form_input`, "the console and network readers" (no exact names given), `request_access` (scope "once" or "site"), `enable__mcp__remote-devices__Claude_Browser`. Also ToolSearch. It mentions `LICENSE.txt` in the header; not checked with ls.
  - Quoted rules:
    - Permissions: "Claude waits for a pending approval rather than working around it. If a page is refused or an approval is declined, Claude tells the person and moves on rather than retrying."
    - Ordering/tabs: "`preview_start` with a `url` opens an additional tab at that URL in one call and returns a `tabId`, leaving existing tabs untouched, so Claude prefers it over `tabs_create` followed by `navigate` when the destination is already known." "omitting `tabId` targets the active tab".
    - Screenshots/reading: see Serves above.
    - Resizing the window: no rule in this file.
    - Cannot open: "The built-in browser cannot open `file://` URLs or `localhost` servers that Claude starts itself ... To show the person HTML that Claude generated, Claude uses an artifact instead."
    - Pane visibility: "Claude does not tell the person that they missed it or could not see it, because Claude cannot tell what they were watching."
    - Sign-ins: "it never signs out, changes credentials, or acts on an account beyond what the task needs."
    - Offline: "Claude tells the person the built-in browser looks offline on their computer rather than retrying".
- disable-model-invocation: grep found no such line.
- Conflicts: (1) tests first: none found. (2) never guess: none found. (3) one multiple-choice question at a time: none found (it asks the person to do things, not multiple-choice).
- Relevance note (observed, not a conflict): the file says the pane "cannot open `file://` URLs or `localhost` servers that Claude starts itself". A local HTML slide deck would need another route (an artifact, or a hosted URL). This is the file's statement; whether it applies to Jackson's deck location was not checked (inferred).
- Size: 48 lines, 7061 bytes.
- diff -q against OLD/built-in-browser/SKILL.md: OLD copy does not exist (ls: No such file or directory). Result: cannot compare; the file is only in the 5b5b8580 folder.

### 55-3. chrome-browser
- Path: SP/chrome-browser/SKILL.md
- description: `description: "Read this skill before the first step that uses Claude in Chrome, the browser extension whose tools are named mcp__claude-in-chrome__* (also called Chrome, the browser extension, or the external browser) and which acts in the person's real Chrome with their own sign-ins; before those tools are turned on there may be a single enable__mcp__claude-in-chrome tool instead. It covers loading the tools in one ToolSearch call, checking the person's open tabs and working in a new tab, site permissions, GIF recordings, console logs, dialogs to avoid, and when to stop and ask. It is not for the built-in browser (mcp__Claude_Browser__* or mcp__remote-devices__Claude_Browser__* tools), which has its own skill, and it does not decide which browser to use."`
  (other keys: `compatibility: "Claude Code, Cowork (desktop and remote), and claude.ai sessions upgraded to Cowork Remote, when the Claude in Chrome extension is connected"`, `license: Proprietary. LICENSE.txt has complete terms`)
- Serves: (a) judge the look in a browser (it drives the person's real Chrome); GIF recording "For multi-step interactions the person may want to review or share" (inferred use: showing slide steps). (l) keep context small: `read_console_messages` "passes the `pattern` parameter (a regular expression)" to keep output small. No window-size rule in the file.
- Required steps in order (headings): "Loading the tools"; "Starting a session: tab context first, then a new tab" (steps 1-3); "Site permissions"; "Recording a GIF"; "Reading console output"; "Alerts and dialogs" (steps 1-3); "Staying on task, and when to stop".
- Before work starts: "If the only Claude in Chrome tool present is `enable__mcp__claude-in-chrome`, Claude calls it first". "Claude loads every tool it expects to need in ONE ToolSearch call". "At the start of each browser session Claude calls `mcp__claude-in-chrome__tabs_context_mcp` first". "Claude reuses an existing tab only when the person explicitly asks to work with it. Otherwise Claude opens a new tab with `mcp__claude-in-chrome__tabs_create_mcp` and works there".
- Before called done: "unless the person wants them kept, closes the tabs it created before finishing." Otherwise no done-list in the file.
- Tools needed. Exact names: `mcp__claude-in-chrome__tabs_context_mcp`, `mcp__claude-in-chrome__navigate`, `mcp__claude-in-chrome__computer`, `mcp__claude-in-chrome__read_page`, `mcp__claude-in-chrome__tabs_create_mcp`, `mcp__claude-in-chrome__tabs_close_mcp` (core set, quoted ToolSearch line `select:...`); plus task-specific `read_console_messages`, `read_network_requests`, `form_input`, `gif_creator`, `javascript_tool`. Also ToolSearch. No script files named.
  - Quoted rules:
    - Permissions: "Claude in Chrome acts on a site only once the person has allowed it ... When a tool call is waiting on or refused that permission, Claude tells the person and waits for them to allow it rather than working around it. A site the person declines is their decision; Claude moves on."
    - Ordering: tab context first, then a new tab; "Claude never reuses tab IDs remembered from an earlier or different session."
    - Screenshots: no screenshot rule (the `computer` tool is listed but no screenshot guidance). Window resizing: no rule in this file (`resize_window` is not named).
    - Reading the page: no rule on text versus pixels. Console: "pass the `pattern` parameter (a regular expression), for example pattern "[MyApp]"".
    - Dialogs: "Claude does not trigger JavaScript alerts, confirms, prompts, or other browser modal dialogs through its actions. Those dialogs block all further browser events".
    - GIF: "Claude captures a few extra frames before and after each action so playback is smooth, and gives the file a meaningful name (for example "login_process.gif")."
    - Stop rule: stops and asks "when browser tool calls fail or return errors after 2 or 3 attempts" etc.; "Claude does not keep retrying the same failing action."
    - Availability: "available only while the person's Chrome is running with the extension connected".
- disable-model-invocation: grep found no such line.
- Conflicts: (1) tests first: none found. (2) never guess: none found. (3) one multiple-choice question at a time: none found; it says "stops and asks the person how to proceed" but gives no question format.
- Size: 64 lines, 5881 bytes.
- diff -q against OLD/chrome-browser/SKILL.md: OLD copy does not exist (ls: No such file or directory). Result: cannot compare.

### 55-4. adapt
- Path: SP/adapt/SKILL.md
- description: `description: Adapt designs to work across different screen sizes, devices, contexts, or platforms. Implements breakpoints, fluid layouts, and touch targets. Use when the user mentions responsive design, mobile layouts, breakpoints, viewport adaptation, or cross-device compatibility.`
  (other keys: `user-invocable: true`, `argument-hint: "[target] [context (mobile, tablet, print...)]"`)
- Serves: (b) fix front-end layout faults across sizes: "Mobile: 320px-767px / Tablet: 768px-1023px / Desktop: 1024px+ / Or content-driven breakpoints"; layout techniques "CSS Grid/Flexbox", "Container Queries", "`clamp()`: Fluid sizing between min and max"; "Larger text (16px minimum)" (touches text size); "Fixed widths with max-width constraints (don't stretch to 4K)". (a) in part, via its "Verify Adaptations" list. It is aimed at app/web-page responsiveness, not slide decks (inferred; the word "slide" does not occur in the file).
- Required steps in order (headings): "MANDATORY PREPARATION"; "Assess Adaptation Challenge"; "Plan Adaptation Strategy" (Mobile, Tablet, Desktop, Print, Email sub-sections); "Implement Adaptations" (Responsive Breakpoints, Layout Adaptation Techniques, Touch Adaptation, Content Adaptation, Navigation Adaptation); "Verify Adaptations".
- Before work starts: "Invoke /frontend-design — it contains design principles, anti-patterns, and the **Context Gathering Protocol**. Follow the protocol before proceeding — if no design context exists yet, you MUST run /teach-impeccable first. Additionally gather: target platforms/devices and usage contexts."
- Before called done: no done-list in the file as a checklist. Closest is the "Verify Adaptations" list: "Real devices", "Different orientations: Portrait and landscape", "Different browsers: Safari, Chrome, Firefox, Edge", "Different OS", "Different input methods", "Edge cases: Very small screens (320px), very large screens (4K)", "Slow connections: Test on throttled network". Also: "**IMPORTANT**: Test on real devices, not just browser DevTools."
- Needs: skills `/frontend-design` and `/teach-impeccable`. ls checks: SP/teach-impeccable exists (directory). SP/frontend-design does NOT exist, and OLD/frontend-design does NOT exist; a frontend-design folder exists elsewhere (found by find): /Users/andre.richardson/.claude/plugins/cache/claude-plugins-official/frontend-design and /Users/andre.richardson/.claude/plugins/synced/5b5b8580-af83-41cd-8518-616b0baf2269_3cae0860-a21e-48c1-8f97-df33f58e8069/ddde7304-0b29-4af8-99a9-63ab5198d664/.claude/templates/frontend-design/skills/frontend-design (not opened). Whether the /frontend-design call resolves in a session was not tested. No scripts, no MCP tools named.
- disable-model-invocation: grep found no such line (it has `user-invocable: true`).
- Conflicts: (1) tests first: none found as a quoted conflict; its testing step is at the end ("Verify Adaptations"), with no test-first step. (2) never guess: none found. (3) one multiple-choice question at a time: none found; "Additionally gather: target platforms/devices and usage contexts" has no question format. Possible tension (not a rule conflict): "Test on real devices" cannot be done by an agent alone (inferred).
- Size: 197 lines, 7131 bytes.
- diff -q against OLD/adapt/SKILL.md: same (no output from diff, "same" printed).

### 55-5. research-integrity
- Path: /Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/plugin_01Q9Gp2XM51ivqdUZHvGjZHU/skills/research-integrity/SKILL.md
- Folder listing (ls -la): contains only SKILL.md (15330 bytes). Nothing else in the folder.
- description: `description: "Use when doing or writing up research: literature searches, prior-art or novelty checks, proofs, computer-assisted proofs, numerical checks, test harnesses for scientific claims, referee-style reviews, and preprints or releases. Keeps every claim inside its evidence. Each claim carries an access label and a status (proved, computer-assisted, cited, numerical, or conjectured). Searches record what did not load. Novelty is never inferred from a search or a check that passed. A cited theorem is applied only with its hypotheses checked. A public number is copied from the run that produced it. A check must be able to fail for the reason it tests. Reviews are adversarial and labelled as in-project. A release gate that already exists is not relaxed to fit a release. Replacing a checklist with a program gate is optional, and only when someone asks for it. Skip casual questions and code that makes no scientific or factual claim.\n"`
  (other key: `license: Apache-2.0`; body says "Release: 1.5.0")
- Serves: (h) research facts with proof: "Attach one access label to each factual claim"; "A search summary is not a reading."; "Copy quotations, titles, years, and pages from the source. Do not reconstruct them." (c) wording matches sources: same rules. (d) tests that fail first: "Every check must be able to fail" ("Give it a failure control ... Mutate the code under test"). (g) separate reviewer: "For each proof or computational claim, start a **separate session** ... The drafting session does not review its own work". (j) challenge own drafts: "Review adversarially, then doubt the reviewer". It says it skips "code that makes no scientific or factual claim" and "casual questions", so how far it fits a slide deck is not stated in the file (inferred).
- Required steps in order (headings): "Goal"; the record templates (Claim / Query / Check blocks); "1. Label every claim with how it is known"; "2. Record what you could not search"; "3. Never infer novelty from a search"; "4. Every check must be able to fail"; "5. Review adversarially, then doubt the reviewer"; "6. Label review honestly"; "7. Do not bend a gate to fit a release"; "8. Optional: a program gate instead of a checklist" (off unless asked); "Quality checklist (before any preprint or release)"; "Phrases to avoid, and what to write instead". Quote: "Rules 1–7 are the skill, and they are on every time it is used."
- Before work starts: "Before deriving anything, search for the closed form and for the extremum itself." (rule 3, research tasks). "Check the log before calling a paper unread or re-running a search." Also: "If a search, a check, or a review is cut short, say so in the first sentence." The file has no general pre-work gate for non-research tasks.
- Before called done: the section "Quality checklist (before any preprint or release)" items, quoted headings in bold: "Proofs complete.", "Computation rigorous.", "Every claim labelled", "Hypotheses checked.", "Numbers copied from the run.", "Sources read.", "Prior work searched and logged", "Adversarial second reading done", "Reproducible", "Archive checked", "Program gate, only if section 8 is on." Rule 7: "Before a preprint, release, or DOI, every quality item must be **done and recorded**, not planned."
- Needs: no scripts, MCP servers or other skills named. Files named only as examples ("`script.py`", "`python -O`"); none checked. Uses a separate "session" for review (an agent or a new chat).
- disable-model-invocation: grep found no such line.
- Conflicts with the 3 rules: (1) tests first: none found; it requires checks that "can fail" and a "Failure control", compatible. (2) never guess/source every fact: none found; it agrees ("`reasoning` | Your own inference; no source states it"). (3) one multiple-choice question at a time: none found; no question format in the file. Tension (observed, not conflict): its labels (read-directly, abstract-only, search-summary, repository, reasoning) differ from Jackson's ˢʳᶜ / ⁱⁿᶠ labels; the two systems are not mapped to each other in either file (inferred).
- Size: 247 lines, 15330 bytes.

### Summary of diff -q results (helper batch 4)
- built-in-browser: OLD copy missing, not comparable.
- chrome-browser: OLD copy missing, not comparable.
- adapt: same.

---

## Part 3. Copies and how they differ (`diff -q`, run by me)

BHS = battery-harness/.claude/skills. "Plugin copies" = same-named SKILL.md files under Application Support/.../rpm/plugin_* and ~/.claude/plugins/synced/*. I did not look at what differs, only whether the bytes differ.

| Skill | BHS (or other) copy vs other copies |
|---|---|
| planning-and-task-breakdown | BHS = same as rpm plugin_015Jd5L2zjednqzPtpNHDtGL; DIFFERENT from rpm plugin_01DpdPq66Rsq3m5tJQxkez9d |
| incremental-implementation | BHS = same as rpm plugin_015Jd5L2zjednqzPtpNHDtGL; DIFFERENT from rpm plugin_01DpdPq66Rsq3m5tJQxkez9d |
| context-engineering | BHS DIFFERENT from both rpm copies (plugin_015Jd5..., plugin_01Dpd...) |
| spec-driven-development | BHS DIFFERENT from both rpm copies |
| test-driven-development | BHS DIFFERENT from all 6 other copies tested (2 rpm, 1 skills-plugin, superpowers 7.0.0, 3 synced) (the superpowers one is likely a different skill that shares the name, inferred) |
| frontend-ui-engineering, browser-testing-with-devtools, source-driven-development, debugging-and-error-recovery, code-review-and-quality, using-agent-skills | BHS DIFFERENT from the plugin copy in rpm plugin_01DpdPq66Rsq3m5tJQxkez9d (and from synced copies where they exist) |
| doubt-driven-development | BHS DIFFERENT from skills-plugin/5b5b8580-.../skills/doubt-driven-development |
| web-design-guidelines | ~/.agents copy (1231 bytes) DIFFERENT from the ultrapowers-dev copy (1289 bytes) |
| deep-learn | project copy (JRS) DIFFERENT from both ~/.claude/skills/synced/*/deep-learn copies |
| design-critique, accessibility-audit, design-elevation, ux-writing | same in all synced copies (helper) |
| critique, polish, audit, arrange, typeset, clarify, normalize, taste-design, visual-design-foundations, adapt | same in both app folders (helper) |
| writing-enforcer, claim-boundary-checker | same as the synced copies (me) |

What this means for a reader (reasoned, marked): BH/AGENTS.md "Edited skills" says BHS holds edited copies of 10x-Team skills and "25 skills copied word for word (not edited)" from addyosmani/agent-skills at one commit. The diff says the BHS copy of an Addy-listed skill is not byte-identical to the plugin copy. Whether the plugin copy is a newer or older Addy version is not shown (inferred; not checked against the upstream repo).

## Part 4. Settings that hide a skill from the agent's list (`disable-model-invocation: true`)

Command: `grep -n disable-model-invocation` over BHS/*/SKILL.md, ~/.claude/skills/*/SKILL.md, ~/.agents/skills/*/SKILL.md, JRS/*/SKILL.md, and the synced folders.
- Found in: BHS/implement, BHS/ship-pr (both also linked into ~/.claude/skills), ~/.claude/skills/grill-me, ~/.claude/skills/teach, ~/.claude/skills/writing-great-skills.
- Not found in any skill I read in full (all of Part 2, 2b). That includes ~/.claude/skills/handoff, although BH/AGENTS.md "Ready to hand off or compact" says `handoff` and `supermatt:handoff` "set `disable-model-invocation: true`". For `handoff` the file on disk does not have that line. I did not open the supermatt:handoff file (see Not done).
- Side fact: this session's skill list shows `handoff` without a description, but it does list it.

## Part 5. Skills named in the request that I could not find, and ones only scanned

Not found:
- `artifact-design`: no folder or SKILL.md on disk (searched ~/.claude, Application Support/Claude, whole-disk `find -type d`, `mdfind`, and grep for "name: artifact-design"). It appears in this session's available-skills list only.
- The `/frontend-design` that the app skills (critique, polish, audit, arrange, typeset, clarify, normalize, adapt) tell the agent to run first: not in the skills-plugin folder; the two frontend-design files that exist (entries 27 and 28) have no "Context Gathering Protocol".
- `/teach-impeccable` exists (skills-plugin/.../teach-impeccable/SKILL.md); only grep lines were read (see Not done). The file `.impeccable.md` it writes was not found under /Users/andre.richardson/Documents (helper find, depth 3-4).
- reference files named by critique, arrange and typeset (reference/*.md): not on disk (helper).
- `jx-logic-self-directing` (named in jx-logic-reasoning-guide): missing from BHS (helper). A session skill named `reasoning-services:self-directing` exists (not read).
- `/canary-watch` (named in browser-qa): not on disk (helper).
- `playwright-cli` command: not installed (entry 24).
- `chrome-devtools` MCP server named by browser-testing-with-devtools: no such tool in this session's tool list. But `chrome-devtools-mcp@claude-plugins-official` IS in ~/.claude/plugins/installed_plugins.json (read from that file); whether it is enabled or connected in the session was not checked.
- BH/tasks/ folder (planning-and-task-breakdown writes `tasks/plan.md`): does not exist.

Scanned by name and description only (not opened in full), and that clearly fit one of the steps (the list I read in full is in Parts 2 and 2b):
- (j) `jx-logic-refining-iteratively` is now read (entry 45-3). Others: `jx-logic-structured-reflection` ("Isolated session to untangle muddy, circular or stuck thinking"), `jx-logic-reasoning-chain`, `jx-logic-exploring-thought-graphs`, `jx-logic-checking-hindsight-bias`, `jx-logic-context-switcher`, `jx-logic-proving-with-logic`.
- (i) `grilling` (~/.claude/skills; "Grill the user relentlessly about a plan"): jx-query's description says "Use instead of any other grilling, interview or question skill". `grill-me` is hidden (disable-model-invocation).
- (a) `browser-qa` is read (55-1). Others by name: `pvds-browser` (Planview Design System docs; not deck-related), `computer-use` (app skills; desktop control).
- (b)/(a) `webperf` (app skills; "Web performance audit ... Core Web Vitals"); `animate`, `bolder`, `delight`, `optimize`, `onboard` (app skills; style/behavior changes). Not opened.
- (e)/(f) `superplan` (~/.claude/skills; "Creates multi-phase implementation plans with parallelizable phases, poker estimates, TDD-first acceptance criteria, and quality gates"); `long-task-coordinator` and `planning-with-files` (app skills; multi-session state in files).
- (k)/(l) `agentic-council:handover` and `supermatt:handoff` (named by jx-handoff; not opened).
- (l) `karpathy-guidelines` (~/.agents; "surface assumptions, and define verifiable success criteria").
- (c) `writing-quality-router`, `business-writing-intent-enforcer` (same plugin as writing-enforcer).
- `jx-prompt-refining` is read (45-2). `idea-refine`, `constraint-driven-development` (read, 45-6), `code-simplification`, `documentation-and-adrs` (BHS): not opened except as noted.

## Part 6. Conflicts found between skills (each quoted from the files above)

1. How to review (three rules): bat-code-review-workflow (3 tree-shake rounds + Copilot + Jackson) vs code-review-and-quality (five axes, "Model B reviews", "Human makes the final call") vs doubt-driven-development (up to 3 adversarial cycles by a fresh reviewer, cross-model offered) vs claims-verification (separate agent with a fixed brief, receipt in `checks/`) vs jx-audit-tree-shake (alone: six helper types, caps 40 helpers / 4000 lines). BH/AGENTS.md "Plans pass review in three rounds at most" says: "Each review round is a run of the review train ... never review a plan or any work with reviewers launched by hand." The files do not say which wins for a small in-flight check (unknown).
2. Receipts: claims-verification and deep-learn want a receipt file in `jackson-richards/checks/` (a table with verbatim excerpts); the review train keeps a run log + `copilot-runs/` folder; jx-research keeps a `record.md` with `PASS record_sha256=` and `sources.json`. Three formats.
3. Claim labels: BH/AGENTS.md and jackson-richards/CLAUDE.md use ˢʳᶜ / ⁱⁿᶠ (CLAUDE.md says two labels only); claims-verification and deep-learn use [Sourced] / [Inference] / [Judgment] / [Unverified]; research-integrity uses access labels (read-directly, abstract-only, search-summary, repository, reasoning); jx-prompt-refining uses `unverified`. None maps one to another.
4. Asking the client: AGENTS.md "Put every question in one place" (a "Questions for you" section at the end of each reply AND the question box) vs jx-query ("Never put a question to Jackson as a list in your reply"); jx-query (one decision per question, 2 to 4 options, each with How it works / Pros / Cons / Fixes / Source, recommendation last) vs interview-me ("one question at a time" with a "GUESS:" line, "Listing options widens the search; asking narrows it") vs jx-prompt-refining (rounds of up to four questions via jx-query) vs critique ("2-4 questions maximum"). Also jx-query says only the coordinator shows the picker; helpers send questions to their launcher.
5. Committing: incremental-implementation ("Commit" is step 4; "No uncommitted changes remain"), spec-driven-development ("Commit the spec"), ship-pr (hidden) vs BH/AGENTS.md "Git writes wait for Jackson's yes" (every git write, per command).
6. Where the plan/task list goes: planning-and-task-breakdown default `tasks/plan.md` + `tasks/todo.md` (folder missing) vs BH/AGENTS.md "Issue tracker" (GitHub issues in pv-arichards/battery; specs in `docs/specs/`). The skill says a designated external tracker wins; whether the deck is a Battery ticket is not stated.
7. Plan before ask: context-engineering "Inline Planning Pattern" ends "Executing unless you redirect." vs AGENTS.md "Ask before you build".
8. Handoff location: handoff ("Save to the temporary directory ... not the current workspace") vs AGENTS.md "Everything lives in the workspace"; jx-handoff saves to both.
9. Design-rule clashes inside the app design set (helper): body text minimum 16px (typeset NEVER) vs 14px (polish, taste-design); Inter banned (taste-design; frontend-design ultrapowers) vs Inter listed as a safe pairing (visual-design-foundations); audit "Don't fix issues" vs polish/arrange/typeset which do fix; design-elevation "Silent Execution" (do not explain process) vs asking the client and citing sources; design-elevation `text-gray-400` for small text vs accessibility-audit "Text contrast ≥ 4.5:1" (ratio not computed).
10. Required first step missing: seven app skills require `/frontend-design` + `/teach-impeccable` (context file `.impeccable.md` not found); the only frontend-design files on disk do not contain that protocol.
11. Browser access: built-in-browser says the pane "cannot open `file://` URLs or `localhost` servers that Claude starts itself"; webapp-testing and playwright-cli can open file:// and local servers (webapp-testing example `static_html_automation.py` "Using file:// URLs for local HTML"). browser-testing-with-devtools needs a chrome-devtools MCP not seen in this session. chrome-browser drives the person's real Chrome and says "opens a new tab ... works there".
12. Tests: test-driven-development says write the failing test first and says "When NOT to use: ... documentation updates, or static content changes"; no skill in the set covers a failing test for wording/layout of a static HTML deck except by running a browser script (webapp-testing / playwright-cli) (inferred). constraint-driven-development: "run its actual CI command against a known violation and a clean control".
13. Missing named skill: jx-logic-reasoning-guide's table names `jx-logic-self-directing` (absent); its engine `free-will` needs sign-in per the session notice (MCP server plugin:reasoning-services:free-will "require[s] authentication").
14. Helpers: AGENTS.md "Helpers run on Sonnet or Haiku" (each helper names model and effort); doubt-driven-development and jx-audit-tree-shake do not state a model rule themselves.
15. jx-research Step 6 forms (`Q1 S1 "exact words"`) are enforced by script; claims-verification's excerpt rule ("verbatim excerpt of at least one full sentence", "no ellipses and no [brackets]") differs from jx-research's ("at least 20 characters"; inline markup ignored).

## Part 7. Steps (a) to (l) mapped to skills (from the files' own words; no ranking)

(inferred) = my reading, not stated in the file.

| Step | Skills that serve it | Reason, from the file's own words |
|---|---|---|
| (a) judge the look of 78 slides in a browser at several window sizes | browser-testing-with-devtools; webapp-testing; playwright-cli; browser-qa; built-in-browser (tool rules); chrome-browser (tool rules); polish; frontend-ui-engineering; design-critique | devtools: "Screenshot-Based Verification ... Responsive design at different viewport sizes"; webapp-testing: "capturing browser screenshots" with Playwright; playwright-cli: `resize 1920 1080`, `screenshot --filename`, `snapshot --boxes`; browser-qa: "Screenshot key pages at 3 breakpoints (375px, 768px, 1440px)"; polish: "Test at multiple viewport sizes"; frontend-ui-engineering: "Test at these breakpoints: 320px, 768px, 1024px, 1440px"; design-critique: judges design by named principles, no browser step. Access note: built-in-browser says it cannot open file:// or Claude-started localhost |
| (b) fix front-end layout faults (right scrolling sidebar, cut-off text, empty areas, text size) | frontend-ui-engineering; arrange; typeset; polish; adapt; debugging-and-error-recovery; browser-testing-with-devtools; web-design-guidelines; accessibility-audit (finds); audit (finds only) | typeset: "Ensure body text is at least 16px"; arrange: "Is the layout too sparse? (Excessive whitespace without purpose)"; polish: "No horizontal scroll: Content fits viewport", "Empty states: Helpful empty states, not just blank space"; adapt: breakpoints and fluid layouts; debugging: "Fix the root cause"; devtools: "Read computed styles"; audit: "Don't fix issues". No file names a scrolling sidebar or cut-off text outright (polish: "Long content: Handles very long names") |
| (c) wording plain and matches sources | ux-writing; clarify; deep-learn; writing-enforcer; claim-boundary-checker; claims-verification; jx-research; design-critique (content review) | ux-writing: "Plain language (7th grade reading level for general ...)"; clarify: "Write like you're explaining to a smart friend who's unfamiliar with the product"; deep-learn: "Idea first, word second"; claim-boundary-checker: "Separates supported, unsupported, uncertain, and non-factual statements"; claims-verification: audit against sources with receipt |
| (d) tests that fail first | test-driven-development; debugging-and-error-recovery; constraint-driven-development; webapp-testing; playwright-cli; research-integrity | TDD: "Write the test first. It must fail."; debugging: "A regression test exists that fails without the fix"; constraint-driven: "run its actual CI command against a known violation and a clean control"; webapp-testing/playwright-cli supply the browser script (inferred) |
| (e) split work into small pieces | planning-and-task-breakdown; incremental-implementation; jx-logic-sequential-thinking; bat-code-review-workflow ("Big work in pieces"); code-review-and-quality ("Change Sizing") | planning: "An agent performs best on S and M tasks"; incremental: "Implement the smallest complete piece"; AGENTS.md names the first three; train: "Each review run covers exactly ONE file" |
| (f) plan and review the plan | planning-and-task-breakdown; spec-driven-development; bat-code-review-workflow; jx-logic-red-teaming-ideas; jx-logic-refining-iteratively; jx-logic-reasoning-guide; superplan (scanned only) | planning: "The human has reviewed and approved the plan"; spec-driven: "Stop after writing the spec (CRITICAL)"; train: AGENTS.md says each plan round is a train run; red-team: "attack every plan, claim and own draft before it ships" |
| (g) separate reviewer who leaves a receipt | bat-code-review-workflow; jx-audit-tree-shake; claims-verification; code-review-and-quality; doubt-driven-development; research-integrity; jx-handoff step 6 | claims-verification: "No receipt file: say "UNCHECKED" plainly."; train: "Approve is refused unless the review passed ..."; jx-handoff: fresh Sonnet helper "leaves a receipt in ~/Documents/jackson-richards/checks/"; research-integrity: "start a separate session" |
| (h) research facts with proof | jx-research; source-driven-development; research-integrity; claim-boundary-checker; web-design-guidelines (fetches rules) | jx-research: "every web page relied on is downloaded raw, every quote is matched to a saved copy"; SDD: "Official documentation was fetched"; research-integrity: "A search summary is not a reading." |
| (i) ask the client questions as multiple choice | jx-query; interview-me (one at a time, with a guess); jx-prompt-refining (hands questions to jx-query); jx-logic-decision-matrix (scores options before asking) | jx-query: "Every option carries ... `How it works:` ... `Pros:` ... `Cons:` ... `Fixes:` ... `Source:`"; AskUserQuestion is not among my tools (helper level). Differences between the question rules: Part 6 item 4 |
| (j) challenge own drafts | jx-logic-red-teaming-ideas; doubt-driven-development; jx-logic-refining-iteratively; jx-audit-tree-shake; code-review-and-quality; design-elevation (step "Apply interrogation"); frontend-design official ("Restraint and self-critique"); bat-anti-sycophancy (challenges Jackson's ideas, not drafts) | red-team: "Default adversarial stance: attack every plan, claim and own draft before it ships"; doubt-driven: "fresh-context reviewer — biased to disprove, not approve" |
| (k) write a handoff | jx-handoff; handoff; (agentic-council:handover and supermatt:handoff, not read); context-engineering ("Restartable Session Boundaries") | jx-handoff: "writes one handoff that meets every requirement of all three"; context-engineering lists 5 things to persist before leaving a session |
| (l) keep the agent's context small and correct | context-engineering; jx-prompt-refining; jx-logic-sequential-thinking (`clear_history`); webapp-testing ("scripts ... black boxes"); built-in-browser (prefers `get_page_text`/`read_page` over screenshots); chrome-browser (`read_console_messages` pattern); karpathy-guidelines (scanned only); caveman (scanned only) | context-engineering: "Compact well before the host's limit", "Aim for <2,000 lines of focused context per task"; webapp-testing: "DO NOT read the source until you try running the script first"; built-in-browser: "prefers `get_page_text` and `read_page` over screenshots for reading" |

Other facts for the reader (read, not ranked):
- Skills with a "reminder only" label in the file: jx-query ("Today nothing enforces any rule in this skill"), jx-prompt-refining (same words), bat-code-review-workflow's tools are scripts that refuse (enforced by those scripts, not tested by me).
- Tool/command availability on this Mac (my checks): python3 3.14.4 yes; curl yes; Python playwright 1.60.0 yes; Playwright Chromium builds in ~/Library/Caches/ms-playwright yes; `playwright-cli` no; `gemini` and `codex` found on PATH (not run); node/npm/npx yes (fnm path); tsc, eslint, biome, gitleaks, osv-scanner, semgrep, lighthouse, vitest not on PATH (helper).

## Not done

- Files I did not read in full (read only names or grep lines or not at all):
  - jx-logic-sequential-thinking/references/STAGE-GUIDE.md, jx-query/examples.md, jx-handoff/UNDO.md, jx-research references (thorough.md, verify.md, source-assessment.md), jx-research scripts/research.py and tests, jx-audit-tree-shake reference/{inputs,verdicts,helpers}.md and workflow.js, jx-prompt-refining/references/*, jx-logic-decision-matrix/references/SCORING-CALIBRATION.md, constraint-driven-development references/floor-guard.md and scripts/quality-gate.mjs: they are side files, not the SKILL.md; reading them was outside "read the SKILL.md in full" and I did not open them (they exist, ls checked).
  - webapp-testing scripts/with_server.py and examples/*.py; playwright-cli references/*.md; the skill's own instruction is not to read scripts before running `--help`.
  - design-critique, accessibility-audit, design-elevation, ux-writing: examples/, references/, templates/, docs/ folders (listed, not opened).
  - BH/tools/*.py (train_ledger.py, bat_train.py, copilot_check.py, train_watcher.py, test_bat_train.py, check_named_skills.py, harvest_his_words.py), BH/.claude/agents/*.md, BH/.claude/references/*.md: existence checked only.
  - skills-plugin/teach-impeccable/SKILL.md (a helper grepped it; I did not read it): the required first step of seven app skills when no design context exists.
  - agentic-council:handover and supermatt:handoff (the other two skills jx-handoff routes to; not on my list, and I did not locate the supermatt file: a find for `skills/handoff/SKILL.md` outside .trash/.staging found only generic synced copies, not opened).
  - research-integrity was read by a helper; I did not re-read it. Likewise every entry under Part 2b except the spot checks named there.
  - jx-query: I read it in full (it was on my list); one helper also grepped it.
  - Other scanned-only skills named in Part 5.
- Checks I did not run: `python3 -I tools/test_bat_train.py`; any research.py command; any MCP tool (sequential-thinking, devils-advocate, etc.); `npx playwright-cli` install; WebFetch of the Vercel guidelines URL; no browser was opened; no check whether ~/.claude.json or a .mcp.json configures chrome-devtools.
- Counts in Part 1 for plugins/Application Support include duplicates (trash, staging, cache, "~g" copies); I did not de-duplicate beyond the distinct-folder-name counts (743 and 584).
- I used a temporary file in /tmp for the plugin counts (since deleted), and two helper scratch files under /private/tmp/claude-501/.../scratchpad/ (part_design_skills.md, part_app_design_skills.md, part_workflow_a.md, part_workflow_b.md).
- Helpers started: four Sonnet helpers, effort medium (BH/AGENTS.md "Helpers run on Sonnet or Haiku").
