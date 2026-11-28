# Expert brief: how to build the battery harness well

Scope: advice only. Every claim carries a URL from the verified findings, a file path (with line) I read in battery-harness, or an [Inference] or [Unverified] label. Nothing in battery-harness was edited. One fact is recorded: Jackson said on 2026-10-22 that rubrix is being deprecated in favor of battery (memory file `rubrix-deprecated-for-battery.md`). Battery's other goals and done conditions are not known, so none are assumed; section 6 splits what to confirm from what to ask.

Labels: **[Sourced]** = verified finding with URL. **[Local]** = read from a battery file (or this session's skill list) this session, with file:line. **[Inference]** = my reasoning from named sources. **[Unverified]** = not opened or not checked; no claim relies on it. One label per claim.

---

## 1. The model: what a harness is

**Plain words first.** The model is the part that thinks. Everything around it is the harness: what it is told, which tools it can call, what it can see, what is saved between steps, and what checks its work. Claude Code is one harness. Battery is a second layer you put on top of it.

**The field's terms**
- Harness: "the layer around the model that provides the tools and manages the context the model sees." [Sourced] https://code.claude.com/docs/en/how-claude-code-works
- Agent = Model + Harness. Harness means everything except the model. Users can build an outer harness on top of the built-in one. [Sourced] https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html
- Battery is therefore an outer harness. [Inference] Scope it as that layer, not as a replacement for Claude Code's loop.
- The loop: gather context, take action, verify work, repeat. Verification is a stage of the loop, not an afterthought. [Sourced] https://www.anthropic.com/engineering/building-agents-with-the-claude-agent-sdk
- The loop's origin is ReAct: reasoning and actions interleaved. [Sourced] https://arxiv.org/abs/2210.03629
- Context engineering: the design unit is the whole set of tokens at each step (system prompt, tools, history, retrieved data), not only prompt wording. [Sourced] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Guides (feedforward, steer before acting) and sensors (feedback, check after acting). You need both: feedback-only repeats mistakes, feedforward-only never learns whether rules worked. [Sourced] https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html
- Harness plus model are evaluated together. [Sourced] https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents

**Parts of a harness, mapped to the above [Inference]:** (1) instructions and docs (guides), (2) tools and scripts, (3) state kept outside the context window, (4) checks and gates (sensors), (5) orchestration (who does which step), (6) a failure log and evals that tell you whether changes helped.

---

## 2. Design principles for battery, ranked by how much they matter

Ranking is my judgment from the findings. Rank 1 is first because it decides whether the rest is worth building.

1. **Define "done" and verification before writing more.** Without a check the agent can run, "looks done" is the only signal and you become the verification loop. [Sourced] https://code.claude.com/docs/en/best-practices. Agree testable criteria before coding (sprint contract). [Sourced] https://www.anthropic.com/engineering/harness-design-long-running-apps
2. **Separate the doer from the judge.** Agents grade their own work too generously; separating them is a strong lever. [Sourced] https://www.anthropic.com/engineering/harness-design-long-running-apps. Related failure to prevent: declaring the whole project done too early. [Sourced] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
3. **Must-happen rules go in hooks or scripts, not prose.** CLAUDE.md is context, not enforced configuration. [Sourced] https://code.claude.com/docs/en/memory. "never edit .env" in CLAUDE.md or a skill is a request, not a guarantee. [Sourced] https://code.claude.com/docs/en/features-overview. Hooks give deterministic control. [Sourced] https://code.claude.com/docs/en/hooks-guide
4. **Smallest high-signal context; add only from observed failures.** Smallest possible set of high-signal tokens. [Sourced] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. Simplest solution first, add complexity only when needed. [Sourced] https://www.anthropic.com/engineering/building-effective-agents. Start with a minimal prompt, then add instructions from failure modes found in testing. [Sourced] same context-engineering URL. Per-line test: "Would removing this cause Claude to make mistakes?" [Sourced] https://code.claude.com/docs/en/best-practices
5. **Keep state outside the conversation.** Notes persisted outside the window and re-read later. [Sourced] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. Compaction is lossy and can drop subtle critical context. [Sourced] same URL. A progress file plus git history lets a fresh session recover. [Sourced] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents. If tracking done-ness in a file, use JSON with a narrow edit contract; models corrupt JSON less than Markdown. [Sourced] same URL.
6. **Just-in-time loading with pointers.** Keep lightweight identifiers in context, load content when needed. [Sourced] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. Root file as a map: the quote "give Codex a map, not a 1,000-page instruction manual" is [Unverified]: I saw it only secondhand on the Adobe page (opened, https://opensource.adobe.com/ai-repo-harness-guide/READING/); the OpenAI original was not opened.
7. **Default to one agent; use subagents for read-only investigation and review.** Coding domains with shared context or many dependencies are a poor fit for multi-agent today. [Sourced] https://www.anthropic.com/engineering/multi-agent-research-system. Parallel writers make conflicting implicit decisions. [Sourced] https://cognition.com/blog/dont-build-multi-agents. If you ever parallelize, use hierarchy with a planner; flat peers became risk-averse. [Sourced] https://cursor.com/blog/scaling-agents. When you do delegate, each brief needs an objective, output format, tools/sources guidance, and task boundaries. [Sourced] https://www.anthropic.com/engineering/multi-agent-research-system. Return condensed summaries (often 1,000-2,000 tokens). [Sourced] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
8. **Set stop conditions and limits.** Stopping conditions such as a max iteration count; human checkpoints. [Sourced] https://www.anthropic.com/engineering/building-effective-agents. Early agents spawned 50 subagents for simple queries. [Sourced] https://www.anthropic.com/engineering/multi-agent-research-system. State when delegation is and isn't warranted. [Sourced] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
9. **Write for the current model.** Reduce shouting: replace "CRITICAL: You MUST use this tool when..." with "Use this tool when..." (scoped by the page to Opus 4.5/4.6). [Sourced] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Reduce old thoroughness pressure (scoped to 4.6). [Sourced] same URL. Give the reason behind a rule. [Sourced] same URL. Prefer heuristics over rigid rules, plus a few guardrails. [Sourced] https://www.anthropic.com/engineering/multi-agent-research-system. For Sonnet 5.5: at low and medium effort on long agentic tasks it is more likely to stop and check in; the page gives an offsetting clause, and a stop-and-report clause ("When the work the user asked for is done and checked, stop and report. Don't add features, tests, files, docs or refactors that weren't asked for."). Copy exact wording from source. [Sourced] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5
10. **Measure harness changes.** Grade outcomes, not the path. [Sourced] https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents. 20-50 tasks from real failures is a good start. [Sourced] same URL. Skills: write evals before extensive docs (at least three scenarios), run with and without the skill or against the previous version, trigger-test descriptions with about 20 queries including near-misses. [Sourced] https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, https://agentskills.io/skill-creation/evaluating-skills, https://agentskills.io/skill-creation/optimizing-descriptions. Test at the model each phase runs on. [Sourced] platform best-practices URL above.
11. **Design permissions on purpose.** Users accept 93% of prompts; alternatives are sandboxing or classifier-gated auto mode. [Sourced] https://www.anthropic.com/engineering/claude-code-auto-mode. Checkpoints undo local file edits only; remote actions (GitHub issues/PRs here) need permission rules. [Sourced] https://code.claude.com/docs/en/how-claude-code-works
12. **Write scripts for the agent as reader.** Test/check output short, one-line pass/fail, ERROR plus reason on one line. [Sourced] https://www.anthropic.com/engineering/building-c-compiler

**Caveats to hold on to**
- Resets vs compaction is model-specific; the source says a newer model removed the need for resets. Re-test per model. [Sourced] https://www.anthropic.com/engineering/harness-design-long-running-apps
- "Lost in the middle" (critical rules at start/end) is a 2023 study on older models; use as direction, not a measured size. [Sourced] https://arxiv.org/abs/2307.03172
- The "gotchas are highest value" claim is hedged "in many skills" by its source. [Sourced] https://agentskills.io/skill-creation/best-practices

---

## 3. Feature-to-job map for Claude Code

Chooser trigger from the docs: when you paste the same playbook a third time, capture it as a skill. [Sourced] https://code.claude.com/docs/en/features-overview

| Feature | Job | Limits and costs |
|---|---|---|
| CLAUDE.md (AGENTS.md via import) | Always-on facts and conventions. | Context, not enforcement; target under 200 lines; contradictions may be picked arbitrarily; @imports load at launch so they do not cut cost. https://code.claude.com/docs/en/memory. Importing AGENTS.md from CLAUDE.md is a documented pattern when a CLAUDE.md also exists; Claude Code reads AGENTS.md directly when there is no CLAUDE.md. Root file is re-injected after compaction. https://code.claude.com/docs/en/context-window |
| Rules (path-scoped, .claude/rules) | Conditional guidance. | Path-scoped rules and nested files are not guaranteed after compaction; must-keep rules go in the root file. https://code.claude.com/docs/en/context-window. Still advisory: rules are context, not enforced configuration. [Inference] from https://code.claude.com/docs/en/memory |
| Skills | Reusable playbooks loaded on demand. | Every listed skill costs description context every turn; combined description plus when_to_use truncated at 1,536 chars. https://code.claude.com/docs/en/skills. Body under 500 lines, references one level deep. https://code.claude.com/docs/en/skills, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. Not re-read on later turns; after compaction only the first 5,000 tokens of each recent skill are kept. https://code.claude.com/docs/en/skills. `disable-model-invocation: true` keeps side-effect skills out of context. https://code.claude.com/docs/en/features-overview |
| Subagents | Isolated context; return a condensed result. | Do not see conversation history, so the task text must stand alone. https://code.claude.com/docs/en/skills. Subagents can preload skills; skills can use `context: fork`. https://code.claude.com/docs/en/features-overview. Multi-agent poor fit for shared-context coding. https://www.anthropic.com/engineering/multi-agent-research-system |
| Hooks | Deterministic enforcement and gates. | Advisory text cannot do this job. https://code.claude.com/docs/en/hooks-guide. The findings do not cover hook edit safety; see gaps in section 5. |
| Output styles | Not covered by the verified findings. | [Unverified] No claim made. Fix: research it only if a done condition needs it. |
| Plugins | Package skills, subagents, hooks, MCP as one unit. | Use when you want that bundle. Enabled plugins add description context every turn; skills are namespaced and coexist with repo copies. https://code.claude.com/docs/en/plugins, https://code.claude.com/docs/en/features-overview. Single repo needs none yet. [Inference] |
| Dynamic workflows | A script holds the plan, loop and intermediate results; only the final answer returns to context. | No mid-run user input (sign-off means separate workflow runs); no import(), no direct shell from the script; 1,000 agents per run, 16 concurrent default. https://code.claude.com/docs/en/workflows |

---

## 4. Battery today against these principles

Files read this session: CLAUDE.md, AGENTS.md, docs/agents/{issue-tracker,triage-labels,domain}.md, `.claude/settings.local.json`, `implement/SKILL.md` and `ship-pr/SKILL.md` in full, `10x-team/SKILL.md` lines 10-32, 50-90, 255-275 and 415-470 plus searches for sub-agent, limit and effort terms, and headings, frontmatter and line counts for the other skills. Other role-skill bodies were not read in full; claims about them are limited to frontmatter and line counts. Paths below are relative to `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness`; skill files are under `.claude/skills/`.

**What it has [Local]**
- CLAUDE.md is one line, `@AGENTS.md`. AGENTS.md is 17 lines: tracker pointer, triage labels, domain-docs pointer, and "use these, not the plugin originals." Matches principles 4 and 6 (small root, pointers). Well inside the 200-line target. https://code.claude.com/docs/en/memory
- A defined ticket flow: seven phases (Brainstorming, Strategy, Design, Planning, Implementation, Verification, Delivery); tickets created from specs in `docs/specs/`; ticket PRs merge into `feature/<slug>`; feature branch merges to main only after Verification; phase state in `docs/progress/<feature-slug>.md`, not on tickets (docs/agents/issue-tracker.md lines 49-58). That is a state artifact design, matching principle 5.
- Skip rule: only Andre can skip a phase, recorded verbatim in the progress file (docs/agents/issue-tracker.md line 58; also 10x-team/SKILL.md line 470). A human checkpoint, matching principle 8.
- `implement` and `ship-pr` have `disable-model-invocation: true` (frontmatter line 5 of each); ship-pr waits for green CI before squash merge (ship-pr/SKILL.md lines 23-24). Matches the side-effect guidance. https://code.claude.com/docs/en/features-overview
- Domain doc rules with an ADR conflict flag (docs/agents/domain.md lines 49-53), and a rule to use glossary vocabulary.

**What is missing**
- Hook- or script-enforced sensors. Sensors exist, but only as prose: `implement` requires the repository's full required gate with checks and commit chained by `&&` so a red check stops the commit (implement/SKILL.md line 19), a QA sub-agent (line 23) and a code-review pass (line 25); `ship-pr` stops unless `docs/progress/<feature-slug>.md` records Verification complete and CI is green (ship-pr/SKILL.md lines 12, 24); 10x-team has HARD-GATE checklists before phase moves (10x-team/SKILL.md lines 12-31, 288-296, 343-352, 368-383, 404-413, 429-439). No hook or script enforces any of it: `.claude/` holds only `settings.local.json` (one key, `claudeMdExcludes`, line 2) and `skills/`. [Local] https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html
- Enforcement. "Use these, not the plugin originals" (AGENTS.md line 17) and "Only Andre can skip a phase" (issue-tracker.md line 58) are prose only. https://code.claude.com/docs/en/memory
- Independent judge, partly present. Fresh-context judges exist at two stages: 10x-team's spec "Fresh-agent check" spawns a sub-agent with a written brief (10x-team/SKILL.md line 265), and `implement` spawns a sub-agent to QA "in a fresh context" and then calls `supermatt:code-review` (implement/SKILL.md lines 23, 25). Phase 5 Verification itself is single-context: one agent "thinks as" QA Engineer and Security Engineer in turn (10x-team/SKILL.md lines 417-425). No hook enforces any judge. [Local] https://www.anthropic.com/engineering/harness-design-long-running-apps
- Failure log and evals. None in the files. [Local] https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Delegation briefs and return limits exist: 10x-team line 265 gives the sub-agent a report list and "Under 300 words"; `implement` line 23 names the QA sub-agent's inputs, what to withhold, and "report back without changing repository files". What I found absent by search (terms max, limit, iteration, budget, effort) in `implement`, `ship-pr` and `10x-team`: any cap on sub-agents spawned, any model or effort setting, and any cap on the QA-fix loop ("QA again until the verdict has no fail", implement/SKILL.md line 23). [Local] The other role skills' bodies were not searched.
- Written reasons are uneven. Rules in AGENTS.md line 17 and issue-tracker.md line 58 are bare mandates; some skill rules do give a reason (10x-team/SKILL.md line 87, implement/SKILL.md line 11). [Local] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices

**What is at risk**
- 10x-team/SKILL.md is 525 lines, over the 500-line guidance. [Local] https://code.claude.com/docs/en/skills. Phase sections (Phase 0 to 6) are natural split points with a load condition each; the Phase 2 ADR template also sits inside it. [Inference]
- 13 descriptions begin "You MUST use this" (12 role skills plus 10x-team). [Local] Docs say to soften such language for current models, and note it can overtrigger. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Roles are not user-only: the 12 role skills lack `disable-model-invocation`, so all 13 descriptions load every turn. [Local] https://code.claude.com/docs/en/skills
- Description overlap among sde, senior-engineer, staff-engineer (code, review, debugging). [Local] https://code.claude.com/docs/en/features-overview
- Plugin originals: if the 10x-Team and supermatt plugins stay enabled, their descriptions load alongside the repo copies; the AGENTS.md instruction is advisory. [Inference] https://code.claude.com/docs/en/features-overview. This session's skill list shows `10x-Team:*` and `supermatt:*` as installed here, so this overlap exists on this machine today. [Local]
- Role skills run 150-200 lines each; audit for thoroughness pressure and brittle step lists, since they were written for older models. [Inference] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Phase state in a progress file means cross-session recovery depends on that file being written. No script or hook enforces it. [Inference] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- 10x-team's state protocol is both a state design and a context cost. State lives in `docs/progress/<feature-slug>.md`, `docs/handoff/<feature-slug>.md`, and one `docs/decisions/<role>/` folder per role, each with an `_index.md` plus a per-feature file; every phase ends with a HARD-GATE to write these and commit (10x-team/SKILL.md lines 54-82, 18-31). At project start, for an existing feature, the agent reads every role folder's `_index.md` and matching feature file (12 roles), plus progress, handoff, specs and reviews (line 85). [Local] Cost grows with the number of features and roles. [Inference] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Remote GitHub actions (issue create, label, close, PR merge) cannot be checkpointed; ship-pr merges. [Local] https://code.claude.com/docs/en/how-claude-code-works
- Naming: battery files name Andre as the phase-skip authority and the person who starts `/implement` and `/ship-pr` (issue-tracker.md line 58; 10x-team/SKILL.md lines 81, 470). [Local] The parent workspace CLAUDE.md also says Andre, while the task and Jackson's global contract say Jackson. [Inference] These may be one person; confirm who owns battery decisions (section 6, Ask 1).
- Inherited skill files: license files are present; the findings say to audit bundled files of copied skills once and record it. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Rubrix is described as long contracts; the context-engineering acceptance test applies: carry over only lines that earn their place. [Inference] from report 02 lines 30 and 155 (the researcher's own reading; rubrix files were unreadable, report 04 line 12). https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- `ship-pr` treats "no CI" as green: Actions disabled means skip the watch and treat it as green, and no checks on the second look means the same (ship-pr/SKILL.md line 23). [Local] That conflicts with the workspace rule "fail closed" (jackson-richards/CLAUDE.md, Always section): a missing check passes instead of failing. [Inference]

---

## 5. Local skills to use while building, and gaps

From /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.22.26-battery-expertise/research/04-local-skill-inventory.md (355 skills examined). Paths are in that file; names below.

**Use**
- Elicit goals and done conditions: `grilling` (local, Jackson-edited), supermatt `grilling`, `wayfinder`.
- Write instruction files: supermatt `writing-for-agents` (primary standard for AGENTS.md and skills), `writing-great-skills`, superpowers `writing-skills` (TDD for skills).
- Evaluate skills: anthropic-skills `skill-creator` (evals, baselines, trigger tuning).
- Reference designs: `harness-setup` + `harness-review` (writer/reader split, drift checks), `hd:*` (five-layer frame, additive-only), `harness-init` (map not encyclopedia, ratchet), `agent-harness-construction` (if battery adds scripts or tools).
- Independent checking: `claims-verification` (receipt in `checks/`, Andre's rule), `verify` (loop-and-gate; fresh-context refuter), `fact-checking` (claim ledger), `jury` (blind votes on option decisions).
- Maintenance: supermatt `retro` (proposes environment fixes from transcripts), `harnesskit insights`.
- Hooks: `hook-development` (plugin-dev) and hookify `writing-rules`, as secondary sources. Project rule says hooks follow `hooks-build/research/source/`.
- Orchestration if flows become scripts: built-in `workflow-authoring`.
- Research grounding: supermatt `research`.

**Gaps and how to fill them** (from the inventory's gap list, fills are my proposals)
| Gap | Fill |
|---|---|
| Context-budget measurement of always-loaded files | Small script that counts lines and chars of AGENTS.md plus skill descriptions; check against the Jackson-set budget. |
| Rule-to-hook compiler with real-use tests | Write each hook from the official hooks docs, test by a scratch session that tries the forbidden action. |
| End-to-end test of the 7-phase flow | Hand-written scenarios plus a with/without baseline; skill-creator covers per-skill only. |
| Independent audit of instruction files with a receipt | New small skill modelled on `claims-verification`, scoped to AGENTS.md and skills. |
| Rubrix-to-battery migration ledger | Table of keep/drop/port per rubrix rule with reason, approved by Jackson per line. Rubrix skills were unreadable (broken symlinks). |
| Definition of done and a regression set for a harness | Answers to section 6, then 20-50 tasks from rubrix failures. |
| Verified model and effort right-sizing | Research ticket against the Sonnet 5.5 page above; test flows at the chosen effort. |
| Safe change procedure for hooks and settings | Backup, diff, scratch-session test, rollback note; hooks load at session start. |
| Reusable partition-right-size-audit-return workflow | Build from `workflow-authoring` plus `verify`. |
| Official-docs grounding for hooks/skills/plugins | Use supermatt `research` or context7 against code.claude.com. |

---

## 6. Done conditions: confirm, then ask

Plain words first: some questions the files already answer. Those are stated below as the current answer with the evidence, so Jackson only says yes or no. The rest are truly open.

### (a) Confirm: the files or recorded facts already answer these

C1. **Battery replaces rubrix.** Current answer: yes. Evidence: Jackson said on 2026-10-22 that rubrix is being deprecated in favor of battery (memory file `rubrix-deprecated-for-battery.md`). Yes/no? Which rubrix pieces migrate is still open (Ask 10).

C2. **Build in approved partitions.** Current answer: Jackson approves each build partition before the next is built on it. Evidence: memory file `build-in-vetted-partitions.md` (it names Andre as the approver). Yes/no?

C3. **Runs are supervised, with an AFK path for tickets labelled `ready-for-agent`.** Evidence: `implement` leaves the pull request open for a human to merge (implement/SKILL.md line 29); Andre starts `/to-tickets`, `/implement` and `/ship-pr` (10x-team/SKILL.md line 81); counter-signal: `ready-for-agent` means "ready for an AFK agent" (docs/agents/triage-labels.md line 11). Yes/no, and does the AFK path stay?

C4. **The 7 phases are forced in order, in prose today.** Evidence: "Every feature goes through every phase. Only Andre can skip one" (10x-team/SKILL.md line 470) and the HARD-GATE blocks (lines 12-31, 288-439). Yes/no? Whether to enforce mechanically is Ask 5.

C5. **State lives in `docs/progress/`, `docs/handoff/`, `docs/decisions/<role>/` and GitHub issues, one set per feature.** Evidence: 10x-team/SKILL.md lines 54-82; issue-tracker.md lines 49-58. Yes/no, keep as is?

C6. **Role skills are personas inside one session, and the "You MUST use this" descriptions are inherited.** Evidence: the "Think as ..." sections run in one context (10x-team/SKILL.md lines 276-448); this session's skill list shows the plugin originals (`10x-Team:cto`, `10x-Team:dba` and the rest) carrying the same wording. Yes/no? Whether to soften them is Ask 17.

C7. **Dynamic workflows are available on this setup.** Evidence: the research behind this brief ran as dynamic workflow run `wf_48bc609d-119` in this session, and `workflow-authoring` is listed in this session. Yes/no? Whether to convert the 7-phase flow is Ask 19.

### (b) Ask: open done conditions

Ordered so answers that remove other questions come first. A "removes" note names the questions an answer makes unnecessary or shapes.

1. **What is battery for beyond replacing rubrix, who runs it, and is it one repo or a team's?** (feature delivery on pv-arichards/battery, learning, personal or team; Jackson alone, Andre, a team.) Why: sets scope and size; sources say add complexity only when needed. Also settles Andre vs Jackson in the files (section 4, Naming). One repo and one user removes the plugin-packaging question (section 3, Plugins row) and narrows Asks 4 and 8.
2. **Are the vault and `session-memory` rules in Jackson's global CLAUDE.md in scope for battery or left behind?** Why: if out of scope, Ask 10 shrinks to repo rules only.
3. **What does done look like for battery itself?** (first end-to-end ticket shipped, rubrix retired, something else.) Why: evals, stop conditions and exit checks need a target to grade against. Shapes Asks 7, 11 and 12.
4. **Who judges changes to battery, and what receipt proves it?** The workspace rule says an independent agent leaves a receipt in `checks/` (jackson-richards/CLAUDE.md, Always section). Confirm that is the done condition for every battery change, or name the alternative. Why: principle 2, doer is not the judge.
5. **Which rules must hold every time?** (tests green, label state, no secrets, merge conditions, use repo copies not plugin originals, phases in order per C4.) Why: those become hooks or scripts, not prose. This list is the hook list. Depends on Asks 3 and 4.
6. **What should happen when a check cannot be established?** Example: `ship-pr` treats missing CI as green (ship-pr/SKILL.md line 23), while the workspace rule is fail closed. Why: decides whether that line in the edited copy changes. Depends on Ask 5.
7. **Stop conditions, human checkpoints per phase, and spend or iteration limits?** (cap on sub-agents spawned, cap on the QA-fix loop, token or cost ceiling.) Why: principle 8; none exist today (section 4, delegation). Depends on Ask 3.
8. **Permission policy for remote GitHub actions** (issue create, label, close, PR merge)? Why: checkpoints cannot undo them; `ship-pr` merges. Options: permission rules, sandbox, or leave prompts on. Depends on Ask 1 and C3.
9. **Which model and effort level will battery run at, and what cost and eval budget applies?** Why: Sonnet 5.5 effort calibration, subagent cost multiples, and eval runs that bill real model calls change the clauses and patterns chosen. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5, https://code.claude.com/docs/en/plugin-evals
10. **Which rubrix rules carry over, which were pain points, and can its recorded failures seed an eval set?** Why: migration is per-line; evals work best from 20-50 real failures; battery has no failure log. Depends on Ask 2.
11. **What rigor level for new battery skills?** `writing-skills` says no skill without a failing test first; `skill-creator` lets the user opt out of evals (report 04 line 35). Why: decides whether every skill needs evals. Depends on Ask 3.
12. **What is the eval pass threshold and baseline?** "Better than rubrix" needs a defined task set run through both and a bar to clear (report 01 line 32). Why: principle 10. Depends on Asks 10 and 11.
13. **What size budget for always-on context?** (lines or tokens.) Why: a hard number makes growth rules testable; official guide is under 200 lines.
14. **Do the 10x-Team and supermatt plugins stay enabled beside the repo copies?** Today both are enabled (section 4, at risk). Why: enabled originals still load descriptions and can collide. Answer first for Asks 15 to 17.
15. **How are upstream updates reconciled with battery's edited copies?** (report 04 line 162.) Why: AGENTS.md line 17 says use the edited copies; without a reconcile rule they drift. Depends on Ask 14.
16. **Audit of the inherited third-party skills: who does it, what is checked, and what does a fail mean?** Why: bundled files of copied skills should be audited once and recorded (section 4, Inherited skill files). Depends on Ask 14.
17. **Keep or soften the "You MUST use this" descriptions, and should role skills be auto-triggering, user-only, or subagents?** Why: sets context cost, routing collisions, and whether the doer/judge split is real. Depends on C6 and Ask 14.
18. **Which 5-10 jobs repeat enough to become named playbooks, and slash command or auto-trigger for each?** Why: sets the skill list and eval cases. Depends on Ask 17.
19. **Should the 7-phase flow become a workflow script?** Why: a script keeps the plan out of context but forbids mid-run input, so approval gates become separate runs. Depends on Asks 5 and 7.
20. **Are Korean-source skills (`harness`, `harness:evolve`, harness-architect) acceptable as references if translated?** (report 04 line 161.) Why: they are usable by Claude but readable by Andre only with translation. Independent of the others.

Not asked, because it is not in the findings: output styles. Add it only if a done condition needs it.
