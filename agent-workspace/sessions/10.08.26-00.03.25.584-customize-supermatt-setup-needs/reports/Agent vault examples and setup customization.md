# Examples now cover every vault component

The earlier "no example found" statement was wrong or too broad: verified examples now exist for components 1-3 (root-reachability checks [^60][^61], measured correction-to-enforcement loops [^70][^71], .NET-backed Claude Code web UIs [^87][^88]) and partial ones for 4-6 (a published multi-repo-plus-Obsidian workspace [^97]); Jackson is Andre, with the surname spelled Richards and Richardson [^33][^34]. Per component: (1) cache-first vault with orphan checks and a mistake-to-rule loop: **examples found** [^26][^4][^60]; (2) measured evidence for memory-first retrieval and reflection: **examples found**, each with limits [^66][^68][^81]; (3) Claude-wrapping dashboard with markdown trackers and briefs on React/TypeScript/.NET: **examples found** [^84][^89][^87]; (4) team and training code under code rules across repos: **partly found**: the workspace shows several codebases plus an Obsidian vault under workspace-level AGENTS.md and CLAUDE.md, not per-repo rules or user-scope precedence [^97][^63][^54]; (5) learning and wins tracking for promotion: **partly found**, practice yes, outcomes only anecdotal [^105][^106]; (6) supermatt setup customization: **partly found**, read from skill text, never run [^15][^53].

Still not found, narrowed to what the checkers could not locate (each tested by the not-found receipt [^54]): a pure-grep arm in a small-vault benchmark; sw30labs compares four arms on 89 markdown files, none plain grep (three searches) [^83][^54]. A measurement of an agent consulting a personal research-notes vault before re-researching; the nearest are MERMAID, Saha and a four-query wiki-versus-RAG comparison (four searches; semantic-cache and staleness studies not searched) [^82][^81][^77][^54][^50]. A controlled hooks-versus-CLAUDE.md compliance study; the nearest are an uncontrolled internal audit and a rule-coverage study (four searches) [^79][^80][^54]. An independent ContextCov replication (three searches plus Semantic Scholar's seven citing papers) [^78][^54]. Planview's actual ladder text (four searches) [^54]. Any outcome study linking a wins log to promotion (six searches) [^54]. Per-repo rules and user-scope precedence in a published workspace [^97][^54].

## Public vaults cover cache-first reads, orphan lint and mistake loops

Karpathy's gist sets the pattern: an `index.md` the model reads first, an append-only `log.md`, and orphan pages as one lint target, working without vector search at about 100 sources (the author's impression, not a measurement; past that "you want proper search") [Sourced][^55]. claude-obsidian (15.4k stars) ships a suggested CLAUDE.md snippet that has the model read `hot.md`, then the index, then a domain index, then pages (as of v1.6.0) [Sourced][^26][^56]; its orphan lint is a prose procedure run every 10-15 ingests or weekly, asking approval before fixes [Sourced][^2], and its query skill refuses to answer domain questions from training data [Sourced][^3]. obsidian-mind covers the job-growth side, with a brag doc that aggregates wins per quarter with links to evidence notes, and hooks that validate writes and block misplaced memory files [Sourced][^57]. loop-and-gate-foundation is the mistake-to-rule example: a proposal is applied if the lesson repeated in two or more reflections or was marked REPEAT SIGNAL, is concrete, and survives a fresh-context verify step [Sourced][^4]; reflections carry a Lesson and a Proposed change [Sourced][^5]. One researcher reported that plugin "not found"; another read its skills, and the files open [Sourced][^4][^51].

Root reachability is covered elsewhere: siclaw's `selfcheck.py` walks links from `index.md` and returns pages unreachable from it [Sourced][^60]; spec-claude-code's `wiki.go` does the same and reports orphans [Sourced][^61]. The obsidian-notes script, by contrast, credits any inbound link, so two notes linking only to each other pass, and so does a self-link, in my own run of the copied fixture [Sourced][^23][^24]. Its skill says a lint is proven by a script run in the trace or a written INDEX.md, never by the reply [Sourced][^1]. [Inference] Whether either walk catches the islands in the copied fixture is untested [^48]. "Orphan" has two meanings: no inbound links in one desktop-commander skill, none inbound or outbound in its sibling [Sourced][^6][^7]. Obsidian's CLI separates `orphans` from `deadends`, talks to the running app, and launches it if closed [Sourced][^62].

Stale leads: `help.obsidian.md` now redirects to `obsidian.md/help` [Sourced][^62]; the installed claude-obsidian is v1.6.0 while GitHub shows v2.2.0 [Sourced][^25][^56]; a search summary said no CLI vault linter exists, yet bborbe/obsidian-lint is a dead-link checker [Sourced][^59]; a third-party listing seen in search gave about 10.4k stars against 15.4k on GitHub [Unverified][^48].

## Measured gains need a feedback signal, and loading more can hurt

Reflection helps where a feedback signal exists. Reflexion reached 91.0% pass@1 on HumanEval against 80.1% for GPT-4, but its coding loop used model-written unit tests, and on MBPP it scored 77.1 against 80.1 [Sourced][^66]. ExpeL lifted HotPotQA success from the ReAct baseline of 28.0% to 39.0% [Sourced][^67]. On reasoning benchmarks without labels, self-correction hurt: GPT-4 on GSM8K fell from 95.5 to 89.0 over two rounds [Sourced][^68]. Storing every experience scored 55.48 against 70.95 for strict selection on the synthetic RegAgent task, and add-all also lost on the other three tasks [Sourced][^69]. [Inference] A mistake log should tie each entry to a pre-existing or human-written test, a blocked hook or Andre's correction, never the model's own verdict [^68][^66]. Andre's early guard versions (v0.1 to v0.3) were tested against fixtures Claude wrote itself [Sourced][^46][^47].

Measured correction-to-enforcement loops exist as preprints. TRACE mines user corrections and compiles them into runtime checks; on simulated ClawArena tasks held-out violations fell from 100.0% to 37.6% in-distribution and to 2.0% out-of-distribution [Sourced][^70]. EvoSkill edits skills from failure analysis and keeps only those that improve held-out validation performance [Sourced][^71].

Loading more is not free. Context files did not generally raise task success and raised cost over 20% on average; LLM-generated files cost +20-23%, developer-written up to +19% (Python only) [Sourced][^72]. Another study found median runtime down 28.6% and output tokens down 16.6%, on one agent, 124 small PRs, as an association, with median total tokens slightly higher [Sourced][^73]. Mem0's (vendor-authored) memory tokens were 1,764 against 26,031 for full context, with a score of 66.88 against 72.90, and Letta disputes Mem0's reported comparison and questions the benchmark's value [Sourced][^74][^75]. Anthropic's 39% and 29% come from an internal evaluation set, the 84% from an unspecified 100-turn evaluation, and the baseline is undefined [Sourced][^76].

Instructions advise; hooks run deterministically only on events they attach to. Anthropic's docs say CLAUDE.md carries "no guarantee of strict compliance", while hooks run regardless of what Claude decides, though matching is best-effort [Sourced][^63][^64]; hooks can also fail open, as Andre's v0.4 guard review found [Sourced][^50]. An uncontrolled internal audit of 166 sessions reports 25-40% compliance for prose rules and about 95% for blocking hooks [Sourced][^79]. One single-author preprint reports 88.3% compliance with executable checks against 67.0% vanilla, scored by its own oracle post-hoc, with resolution rates close (57.3% against 53.0%); the paper itself says broader validity needs replication [Sourced][^78]. On consulting memory: Saha measured 0 voluntary memory operations in 114 turns and found 39% of intra-session re-reads re-buy content [Sourced][^81]; obsidian-mind saw zero vault calls until told to consult it, with no method given [Sourced][^57]. [Inference] That supports an explicit consult-first rule plus a hook [^81][^57]. Adjacent: stored evidence cut fact-checking tool calls from 1,840 to 948 [Sourced][^82]. The obsidian-wiki test (n=2 per cell, graph questions) went 81s to 19s, though one run ignored the tool and wrongly declared a page isolated; its stated cause was index routing, not consult-first [Sourced][^58].

## Dashboard parts exist, including .NET-backed Claude Code web UIs

Markdown tracking has precedent: Backlog.md keeps one markdown file per task, with YAML frontmatter in its own task files, plus a local Kanban and MCP server [Sourced][^84][^85], and Anthropic's productivity plugin keeps a TASKS.md that board and file keep in sync [Sourced][^86]. MoYuCode runs Codex and Claude Code through a web interface on an ASP.NET Core 10 Web API with React 19 and TypeScript [Sourced][^87]; WebCode is built on Blazor Server and .NET 10 [Sourced][^88]. NuGet wrappers for the CLI also exist [Sourced][^49]. Also, opcode (React/TypeScript, needs `claude` on PATH) and claudecodeui (React, TypeScript per GitHub's language API; how it invokes Claude is unverified) [Sourced][^89][^91][^92]. Stale leads: Vibe Kanban is sunsetting, community-maintained [Sourced][^93]; Beads moved to gastownhall and keeps authoritative state in Dolt, with JSONL only as an export [Sourced][^94]; claude-task-master's last push was 2026-04-28 and its licence is MIT with Commons Clause [Sourced][^96][^95]; "opcode formerly claudia" is confirmed by the v0.2.0 release note [Sourced][^90].

The Agent SDK is Python and TypeScript only; other languages are told to run the CLI with `-p --output-format json` [Sourced][^98]. The official C# SDK is a Messages API client, not an Agent SDK [Sourced][^99][^98]. Third-party products may not offer claude.ai login unless approved, nor use the name "Claude Code" [Sourced][^98]; whether a purely local personal tool counts is unverified [Unverified][^49]. For briefs, Slack's MCP server needs a directory-published or internal app [Sourced][^100]; Anthropic-hosted Microsoft 365 connectors cannot do local OAuth from Claude Code [Sourced][^102]; Work IQ is preview and needs a Copilot licence [Sourced][^101]. Locally, `daily-brief` reads `- [ ]` lines with due dates and `morning` pulls calendar, email and chat [Sourced][^8][^9]. Dataview reads frontmatter and `key:: value` fields, Bases reads properties [Sourced][^103][^104]; [Inference] a body line `Status: open` would be missed by both, from pages read, not an exhaustive check [^103][^104]. Six published daily-brief examples were seen only in search [Unverified][^49].

## Rules reach several repos by user scope, and the names resolve

A published workspace matches the shape: one parent folder with `repos/` project folders marked "codebase", `notes/` as the Obsidian vault, and workspace-level AGENTS.md and CLAUDE.md [Sourced][^97]. It does not show per-repo rules or precedence [Sourced][^54]. Claude Code concatenates instruction files, reads closer ones last, and says conflicting rules may be picked "arbitrarily" [Sourced][^63]. `--add-dir` loads that directory's skills, but CLAUDE.md only when `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` is set [Sourced][^63][^65]. [Inference] A session in jackson-richards does not load sibling pv-pros CLAUDE.md files at start unless `--add-dir` plus the variable is used; not tested live [^63][^52]. The global line "Closer repo/file instructions beat this file" is an instruction, not a guarantee [Inference][^31][^63].

Of the five pv-pros repos, web-lightning-ui has CLAUDE.md (`@AGENTS.md`), AGENTS.md and an untracked, locally excluded `.claude/` [Sourced][^36][^38]; sophie has CLAUDE.md only [Sourced][^37]; core-board-service, automation-service and dovetail have none of the three [Sourced][^52].

The commit-message conflict is conditional: the diagnosing-bugs checklist wants the commit to state the winning hypothesis [Sourced][^10], while web-lightning-ui's AGENTS.md says "Single line, no body" [Sourced][^27]; a one-line subject can carry a short hypothesis, so they clash only if it needs more [Inference][^28]. The second clash is firmer: AGENTS.md line 36 forbids `Co-Authored-By` trailers, while this session's attribution instruction asks for one [Sourced][^27][^52]. [Judgment] Follow the repo file in WLU (the notes' judgment concerned the trailer; extended here). [Inference] Which instruction Claude obeys is not guaranteed [^63][^52].

The naming anomaly resolves: the global CLAUDE.md addresses "Jackson" on 15 lines and so does the rubrix README [Sourced][^31][^35]; the vault's rubrix CLAUDE.md says "Jackson (Andre Richards) at Planview", and git's `user.name` is Andre Richardson [Sourced][^33][^34]. This workspace's CLAUDE.md names Andre [Sourced][^32].

## Wins logs have practice precedent and no outcome evidence

Julia Evans' template has Projects (with impact), Collaboration and mentorship, and "What you learned" sections [Sourced][^105]; [Inference] wins and lessons can share one log [^51]. She found it more useful for reflection than promotion, though it "definitely helped with promotions" [Sourced][^105]. No dedicated Larson brag-document post was found [Unverified][^51]. His promotion-packet guide is Staff-level: advocates get one sentence on what they value, gaps get how you would address each, and the packet should start early "much the way they might use a brag document" [Sourced][^106]. Signal AI's Senior II page (2023) has three headings: Influential Impact, Technical Mastery, Behavioural Approach [Sourced][^107]; [Inference] they could serve as tags. HackerOne's author reports no outcome [Sourced][^109].

Outcome evidence is not found (see above); adjacent work shows self-ratings anchoring manager scores, not wins logs [Sourced][^110]. progression.fyi now 301-redirects to a vendor page [Sourced][^108]. A Planview "Career Framework" is named on a third-party page that gives no level text [Sourced][^111]. The Di Stefano and Amabile studies were seen only in search summaries [Unverified][^51]. Local templates show no impact or evidence-link field in deep-learn or learning-planner, and supermatt teach has only an optional Evidence line [Inference][^21][^22][^51]; EVIDENCE.md, read across headings E1-E13, has no work-reflection entry [Sourced][^45].

## Renames are safe; tracker swaps need care

| Customization | Verdict | Reason | Source |
|---|---|---|---|
| Rename strings in triage-labels.md | Safe [Inference: untested] | Skills name roles and the template maps role to label string, so a rename is followed wherever a role name appears; `Status: ready-for-agent` sits inside to-tickets' local ticket template | [^39][^40][^17][^16][^18] |
| Flip PRs-as-request-surface | Safe | Setup defaults it off in the GitHub and GitLab templates (local has none) and allows change | [^15] |
| Point domain.md at an existing CONTEXT.md or glossary | Safe | Setup sanctions the older CONTEXT.md name; domain-modeling writes GLOSSARY.md and a grep found no read of domain.md | [^15][^20] |
| Add prose rules to domain.md | Probably safe [Unverified] | Skills read domain.md only as a layout pointer | [^41][^10][^11][^12][^13][^14][^53] |
| Describe an Obsidian tracker | Needs care [Inference] | Define every named operation; orchestrate stops unless the tracker is GitHub; to-tickets emits `Status:` and `Blocked by:` lines in local-files mode, native blocking or a fallback line in tracker mode | [^42][^16] |
| Move `Blocked by:` or `## Parent` to frontmatter | Needs care | next-issue.mjs parses those strings but also uses native GitHub dependencies; it is GitHub-only | [^43] |
| Use orchestrate on a non-GitHub tracker | Breaking | It says so and stops | [^18] |
| Hand-edit the `## Agent skills` block | Safe only outside the block | Setup updates the block's contents in place; only surrounding sections are protected | [^15] |
| Re-run setup after hand edits | Needs care | Only repo slug, label overrides and layout line are carried over [Inference] | [^15] |
| `/ai-context --adopt` on that CLAUDE.md | Needs care [Inference] | Adopt migrates rules into AGENTS.md and rewrites CLAUDE.md as a thin redirect; setup accepts the block in either file | [^30][^15] |

Files with the ai-context banner are regenerated; without it they are skipped unless `--adopt` [Sourced][^29]. Preserved foreign blocks are only `<tag>...</tag>` regions, and the `## Agent skills` block is a plain heading [Sourced][^30][^15]; [Inference] it would leave CLAUDE.md, possibly migrated into AGENTS.md. The two tools write different filenames in `docs/agents/` [Sourced][^29][^15]. None of the five repos has `docs/agents/`, and code-review tells users to run setup when issue-tracker.md is missing, which writes into repos [Sourced][^52][^19][^15]. The plugin is a fork at c55ee46 with selected v1.3.1 updates [Sourced][^44]; upstream's Oct 7 fix (#1197) [Sourced][^112] may be missing [Inference][^53].

## Open items

- Reachability: run the siclaw and spec-claude-code walks on the `lintdemo_evidence` fixture; confirm both flag a, b and c [^24].
- claude-obsidian v2.2.0: read the changelog at that tag before copying a mechanism [^56].
- Index versus grep: same question set by index, plain grep and vectors; count tool calls and tokens [^83].
- Consult-first: seed a vault with one known answer; compare web calls with and without a SessionStart injection hook [^81].
- `--add-dir`: test live whether hooks and settings load [^52].
- Commit conflicts: ask Andre which instruction wins in WLU, then test one scratch commit [^27].
- Name: ask which name and surname spelling the global file should use [^31].
- supermatt: run `/triage` and `/ai-context --adopt` on throwaway copies [^53].
- .NET: test `claude -p` with and without `--bare` for connectors; read how MoYuCode and WebCode call Claude [Unverified][^49].
- Ask the manager for the Planview Career Framework; open the six daily-brief articles; the Leanpub "CLAUDE.md Under Test" trials were seen only in a search summary [Unverified][^54].

Judgment: the evidence-backed risks sit in enforcement, not storage: self-labelled mistakes, island-blind orphan checks and advisory-only rules are documented failures, while correction-to-check loops have measured, if simulated, support [^68][^70].

## Footnotes

### Skills
[^1]: [obsidian-notes:24,60](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_015ihPdgSXvtF5A9hozAxr19/skills/obsidian-notes/SKILL.md)
[^2]: [wiki-lint:12,20-29](/Users/andre.richardson/.claude/plugins/cache/claude-obsidian-marketplace/claude-obsidian/1.6.0/skills/wiki-lint/SKILL.md)
[^3]: [wiki-query:164](/Users/andre.richardson/.claude/plugins/cache/claude-obsidian-marketplace/claude-obsidian/1.6.0/skills/wiki-query/SKILL.md)
[^4]: [loop-and-gate improve:18-30](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01M4rkrY6qj9T2XAwJGoEjKr/skills/improve/SKILL.md)
[^5]: [loop-and-gate reflect:47-53](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01M4rkrY6qj9T2XAwJGoEjKr/skills/reflect/SKILL.md)
[^6]: [knowledge-base:168](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01Y2NkU2XtxLmeitTyCQSgMB/skills/knowledge-base/SKILL.md)
[^7]: [obsidian-vault:122](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01Y2NkU2XtxLmeitTyCQSgMB/skills/obsidian-vault/SKILL.md)
[^8]: [daily-brief:28,34](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_015Ecz4Hu8CtXC9qxRi9Yv36/skills/daily-brief/SKILL.md)
[^9]: [morning:20,34-35](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/morning/SKILL.md)
[^10]: [diagnosing-bugs:15,188](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/diagnosing-bugs/SKILL.md)
[^11]: [tdd:11](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/tdd/SKILL.md)
[^12]: [pr:37](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/pr/SKILL.md)
[^13]: [ideate:31](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/ideate/SKILL.md)
[^14]: [improve-architecture:17](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/improve-architecture/SKILL.md)
[^15]: [setup-supermatt-skills:25-26,47,49,72-85,108](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/setup-supermatt-skills/SKILL.md)
[^16]: [to-tickets:13,64-76](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/to-tickets/SKILL.md)
[^17]: [to-spec:11,29](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/to-spec/SKILL.md)
[^18]: [orchestrate:29](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/orchestrate/SKILL.md)
[^19]: [code-review:21](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/code-review/SKILL.md)
[^20]: [domain-modeling:41,63](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/domain-modeling/SKILL.md)
[^21]: [deep-learn:135-143](/Users/andre.richardson/Documents/jackson-richards/.claude/skills/deep-learn/SKILL.md)
[^22]: [learning-planner:301-316](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01VvtuZnwbeCFqTfAosiYHwV/skills/learning-planner/SKILL.md)

### Codebase
[^23]: [vault_lint.py:284-296,318,331,357-358](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_015ihPdgSXvtF5A9hozAxr19/skills/obsidian-notes/scripts/vault_lint.py)
[^24]: [lintdemo_evidence/lint_output.txt:1-8](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/research-notes/Agent%20vault%20examples%20and%20setup%20customization/lintdemo_evidence/lint_output.txt)
[^25]: [claude-obsidian plugin.json:3](/Users/andre.richardson/.claude/plugins/cache/claude-obsidian-marketplace/claude-obsidian/1.6.0/.claude-plugin/plugin.json)
[^26]: [claude-obsidian CLAUDE.md:40-46](/Users/andre.richardson/.claude/plugins/cache/claude-obsidian-marketplace/claude-obsidian/1.6.0/CLAUDE.md)
[^27]: [web-lightning-ui AGENTS.md:35-36](/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/AGENTS.md)
[^28]: [brocard git-lifecycle.md:23](/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/brocard/workflow/git-lifecycle.md)
[^29]: [ai-context.md:23-30,54-61](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_014xHQJjV5VTvjEqnXGXs74V/commands/ai-context.md)
[^30]: [ai-context-core.md:28-40,77-90](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_014xHQJjV5VTvjEqnXGXs74V/agents/ai-context-core.md)
[^31]: [global CLAUDE.md:6,19,51-68 (15 lines)](/Users/andre.richardson/.claude/CLAUDE.md)
[^32]: [jackson-richards CLAUDE.md:1,3,17,21](/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md)
[^33]: [rubrix/.claude/CLAUDE.md:3-4](/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/.claude/CLAUDE.md)
[^34]: [~/.gitconfig:4 (user.name)](/Users/andre.richardson/.gitconfig)
[^35]: [rubrix README.md:13-44](/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/global/README.md)
[^36]: [web-lightning-ui CLAUDE.md:1](/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/CLAUDE.md)
[^37]: [sophie CLAUDE.md:1-3](/Users/andre.richardson/Desktop/ajcode/pv-pros/sophie/CLAUDE.md)
[^38]: [web-lightning-ui .git/info/exclude:7-8](/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/.git/info/exclude)
[^39]: [setup triage-labels.md:15-17](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/setup-supermatt-skills/triage-labels.md)
[^40]: [issue-tracker-local.md:10](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/setup-supermatt-skills/issue-tracker-local.md)
[^41]: [setup domain.md:5-13](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/setup-supermatt-skills/domain.md)
[^42]: [issue-tracker-github.md:5-47](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/setup-supermatt-skills/issue-tracker-github.md)
[^43]: [next-issue.mjs:10,17,20,47](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/orchestrate/scripts/next-issue.mjs)
[^44]: [supermatt README.md:26,108](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/README.md)
[^45]: [EVIDENCE.md:25-191 (E1-E13 headings)](/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md)
[^46]: [SELF-AUDIT.md:6,11](/Users/andre.richardson/Documents/jackson-richards/hooks-build/SELF-AUDIT.md)
[^47]: [HANDOFF.md:174](/Users/andre.richardson/Documents/jackson-richards/HANDOFF.md)
[^48]: [vault_examples.md:197,201,262](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/subagents/03-research-agent-vault-examples/research-notes/vault_examples.md)
[^49]: [dashboard_and_trackers.md:95,149-150,185-186,194](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/subagents/05-research-dashboard-tracker-examples/research-notes/dashboard_and_trackers.md)
[^50]: [memory_evidence.md:37,145,162](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/subagents/04-research-agent-memory-evidence/research-notes/memory_evidence.md)
[^51]: [learning_and_wins_trackers.md:47,80-81,94,118-119,126,140,146,150](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/subagents/08-research-learning-promotion-trackers/research-notes/learning_and_wins_trackers.md)
[^52]: [code_rules_multi_repo.md:73,149-165,187,198](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/subagents/06-research-multirepo-code-rules/research-notes/code_rules_multi_repo.md)
[^53]: [supermatt_setup_contract.md:91,124,138,147](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/subagents/07-research-supermatt-setup-contract/research-notes/supermatt_setup_contract.md)
[^54]: [not-found receipt:12-26](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/subagents/15-probe-missing-example-claims/verification-receipts/2026-10-07-2319-not-found-claims.md)

### External
[^55]: [Karpathy LLM-wiki gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
[^56]: [claude-obsidian repo](https://github.com/AgriciDaniel/claude-obsidian)
[^57]: [obsidian-mind repo](https://github.com/breferrari/obsidian-mind)
[^58]: [obsidian-wiki PR 175](https://github.com/Ar9av/obsidian-wiki/pull/175)
[^59]: [bborbe obsidian-lint](https://github.com/bborbe/obsidian-lint)
[^60]: [siclaw selfcheck.py:2515-2530](https://github.com/scitix/siclaw/blob/main/kbc/platform/pod/selfcheck.py#L2515-L2530)
[^61]: [spec-claude-code wiki.go:19,108-125](https://github.com/protonspy/spec-claude-code/blob/main/internal/validate/wiki.go#L108-L125)
[^62]: [Obsidian CLI docs](https://obsidian.md/help/cli)
[^63]: [Claude Code memory docs](https://code.claude.com/docs/en/memory)
[^64]: [Claude Code hooks guide](https://code.claude.com/docs/en/hooks-guide)
[^65]: [Claude Code skills docs](https://code.claude.com/docs/en/skills)
[^66]: [Reflexion paper](https://arxiv.org/html/2303.11366)
[^67]: [ExpeL paper](https://arxiv.org/html/2308.10144)
[^68]: [Huang self-correction paper](https://arxiv.org/html/2310.01798)
[^69]: [Xiong memory-quality paper](https://arxiv.org/html/2505.16067v2)
[^70]: [TRACE preprint 2606.13174](https://arxiv.org/abs/2606.13174)
[^71]: [EvoSkill preprint 2603.02766](https://arxiv.org/abs/2603.02766)
[^72]: [Gloaguen AGENTS.md study](https://arxiv.org/html/2602.11988)
[^73]: [Lulla efficiency study](https://arxiv.org/abs/2601.20404)
[^74]: [Mem0 paper](https://arxiv.org/html/2504.19413)
[^75]: [Letta benchmark critique](https://www.letta.com/blog/benchmarking-ai-agent-memory)
[^76]: [Anthropic context-management post](https://claude.com/blog/context-management)
[^77]: [Knowledge Compounding preprint 2604.11243](https://arxiv.org/abs/2604.11243)
[^78]: [ContextCov preprint v2](https://arxiv.org/html/2603.00822v2)
[^79]: [beekhof hooks gist](https://gist.github.com/beekhof/3b0c70b7c3b2f3cbff1287d4ffcde445)
[^80]: [arXiv 2608.23550 CLAUDE.md rules](https://arxiv.org/abs/2608.23550)
[^81]: [Saha preprint 2607.20972](https://arxiv.org/abs/2607.20972)
[^82]: [MERMAID preprint 2601.22361 (HTML)](https://arxiv.org/html/2601.22361)
[^83]: [sw30labs wiki-vs-rag](https://github.com/sw30labs/.github/wiki/wiki-vs-rag.stub)
[^84]: [Backlog.md repo](https://github.com/MrLesk/Backlog.md)
[^85]: [Backlog.md task file](https://raw.githubusercontent.com/MrLesk/Backlog.md/main/backlog/tasks/back-208%20-%20Add-paste-as-markdown-support-in-Web-UI.md)
[^86]: [Anthropic productivity plugin README](https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/productivity/README.md)
[^87]: [MoYuCode README:178,184](https://github.com/AIDotNet/MoYuCode/blob/main/README.md)
[^88]: [WebCode README_EN.md:19](https://github.com/shuyu-labs/WebCode/blob/main/README_EN.md)
[^89]: [opcode repo](https://github.com/winfunc/opcode)
[^90]: [opcode v0.2.0 release](https://github.com/winfunc/opcode/releases/tag/v0.2.0)
[^91]: [claudecodeui repo](https://github.com/siteboon/claudecodeui)
[^92]: [claudecodeui languages API](https://api.github.com/repos/siteboon/claudecodeui/languages)
[^93]: [Vibe Kanban shutdown post](https://www.vibekanban.com/blog/shutdown)
[^94]: [Beads repo](https://github.com/steveyegge/beads)
[^95]: [claude-task-master repo](https://github.com/eyaltoledano/claude-task-master)
[^96]: [claude-task-master API pushed_at](https://api.github.com/repos/eyaltoledano/claude-task-master)
[^97]: [Agentic PM workspace post](https://agenticpm.substack.com/p/claude-code-obsidian-ai-second-brain)
[^98]: [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview)
[^99]: [Anthropic C# SDK docs](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp)
[^100]: [Slack MCP server docs](https://docs.slack.dev/ai/mcp-server/)
[^101]: [Microsoft Work IQ docs](https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview)
[^102]: [Claude Code MCP docs](https://code.claude.com/docs/en/mcp)
[^103]: [Dataview metadata docs](https://blacksmithgu.github.io/obsidian-dataview/annotation/add-metadata/)
[^104]: [Obsidian Bases syntax](https://obsidian.md/help/bases/syntax)
[^105]: [Evans brag documents](https://jvns.ca/blog/brag-documents/)
[^106]: [Larson promotion packets](https://staffeng.com/guides/promo-packets)
[^107]: [Signal AI Senior II ladder](https://engineering.signal-ai.com/progression-fwk/senior_ii)
[^108]: [progression.fyi redirect target](https://careerminds.com/job-architecture)
[^109]: [HackerOne brag document](https://www.hackerone.com/engineering/brag-document)
[^110]: [Harvard Gazette on self-appraisals](https://news.harvard.edu/gazette/story/2025/12/why-self-appraisals-may-not-be-best-way-to-judge-job-performance/)
[^111]: [Built In Planview career page](https://builtin.com/company/planview-inc/faq/career-growth-development)
[^112]: [upstream setup-skill commits](https://github.com/mattpocock/skills/commits/main/skills/engineering/setup-matt-pocock-skills)
