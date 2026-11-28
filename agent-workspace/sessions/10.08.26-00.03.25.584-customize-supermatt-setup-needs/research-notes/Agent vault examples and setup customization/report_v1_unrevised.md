# Precedent exists for each vault component

No: "no example exists" cannot be verified, and every component has at least partial precedent. Per component: (1) cache-first vault with orphan checks and a mistake-to-rule loop: **examples found** [^4][^21][^45]; (2) measured evidence for memory-first retrieval and reflection: **partly found**, gains appear only with an outside check [^54][^56][^57]; (3) Claude-wrapping dashboard with markdown trackers and Slack/email briefs on React/TypeScript/.NET: **partly found**, no .NET-backed one [^64][^66][^70]; (4) team and training code under code rules across repos: **partly found**, mechanisms documented, no published whole example [^52][^83][^39]; (5) learning and wins tracking for promotion: **partly found**, outcomes only anecdotal [^77][^78]; (6) supermatt setup customization: **partly found**, read from skill text, never run [^11][^44]. The earlier claim, "no study measures a mixed code-and-knowledge root", was narrower than it sounded: it concerned one measurement, not whether examples exist, and the notes never saw that agent's query or searches [Unverified][^39].

## Public vaults already cover cache-first reads, orphan lint and mistake loops

Karpathy's gist sets the pattern: an `index.md` the model reads first, an append-only `log.md`, and orphan pages as one lint target, working without vector search at about 100 sources [Sourced][^45]. claude-obsidian (15.4k stars) reads `hot.md`, then the index, then a domain index, then pages [Sourced][^21][^46]; its orphan lint is a prose procedure the model runs every 10-15 ingests, asking approval before fixes [Sourced][^2]. Its query skill refuses to answer domain questions from training data when the vault lacks the answer [Sourced][^3]. obsidian-mind covers the job-growth side (brag doc, performance evidence, team notes) and uses hooks to block bad writes [Sourced][^47]. loop-and-gate-foundation is the mistake-to-rule example: a lesson becomes a rule change only after repeating in two or more reflections and passing a fresh-context verify step [Sourced][^5][^4]. One researcher reported that plugin "not found"; another read its skills, and the files open [Sourced][^4][^42].

The no-orphan guarantee is the leaky piece. The obsidian-notes script credits any inbound link, so two notes linking only to each other pass; the notes demonstrated this in a scratch folder [Sourced][^18][^19]. Its skill says lint counts only when a script run appears in the trace, "never by the reply" [Sourced][^1]. A walk from the root index that would catch this was **not found** in any project (searches: three WebSearch queries on Karpathy implementations, vault linters and index-versus-RAG benchmarks, plus each project's README and skills) [^39]. [Inference] A short reachability check would close the gap; nobody built or tested one [^39]. "Orphan" also has two meanings: no inbound links in one desktop-commander skill, none inbound or outbound in its sibling [Sourced][^6][^7]. Obsidian's CLI separates `orphans` from `deadends` but needs the app running [Sourced][^50].

Stale leads: `help.obsidian.md` now redirects to `obsidian.md/help` [Sourced][^50]; the installed claude-obsidian is v1.6.0 while GitHub shows v2.2.0 [Sourced][^20][^46]; a search summary said no CLI vault linter exists, yet bborbe/obsidian-lint is one [Sourced][^49].

## Measured gains need an outside check, and loading more can hurt

Reflection helps where something outside the model scores it. Reflexion reached 91.0% pass@1 on HumanEval against 80.1% for GPT-4, scored by unit tests and environment rewards [Sourced][^54]; ExpeL lifted HotPotQA from 28.0 to 39.0 [Sourced][^55]. Without labels, self-correction hurts: GPT-4 on GSM8K fell from 95.5 to 89.0 over two rounds [Sourced][^56]. Curation matters: storing every experience scored 55.48 against 70.95 for strict selection on one task [Sourced][^57]. [Inference] A mistake log therefore needs each entry tied to a failed test, blocked hook or Andre's correction, never the model's own verdict [^56]. Andre's early guard versions graded themselves with self-written fixtures [Sourced][^38].

Loading more is not free. Context files did not generally raise task success and added over 20% cost (Python only) [Sourced][^58]; another study found median runtime down 28.6% and output tokens down 16.6%, but on one agent, 124 small PRs, as an association [Sourced][^59]. Mem0 cut tokens per query from 26,031 to 1,764 yet scored 66.88 against 72.90 for full context, and a rival vendor disputes the benchmark [Sourced][^60][^61]. Anthropic's 39%, 29% and 84% figures come from internal evaluations with no stated baseline [Sourced][^62].

Instructions advise; hooks enforce. Anthropic's docs say CLAUDE.md carries "no guarantee of strict compliance" while hooks run regardless of what Claude decides [Sourced][^52][^53]. One single-author preprint reports 88.3% compliance with executable checks against 67.0% vanilla [Sourced][^63]. The obsidian-wiki test (n=2 per cell) went 81s to 19s and 44% to 83% correct on graph questions [Sourced][^48]; obsidian-mind saw an agent make zero vault calls until told to consult it, with no method given [Sourced][^47]. [Inference] That supports an explicit consult-first rule plus a hook [^48][^47].

**Not found:** a measurement of checking researched notes before re-researching (searched Anthropic's memory docs and the Mem0, Letta, AWM, Voyager, MemGPT, ExpeL and Generative Agents papers); an index-versus-grep benchmark on a small vault (arXiv 2605.15184 shows grep beating vectors, but on conversation memory); a measured hook- or skill-edit loop; an independent ContextCov replication; a controlled hooks-versus-CLAUDE.md study [Sourced][^40][^51].

## Dashboard parts exist separately; a .NET-backed one was not found

Markdown tracking has precedent: Backlog.md stores one markdown file per task with YAML frontmatter and ships a local Kanban and MCP server [Sourced][^64], and Anthropic's productivity plugin keeps a TASKS.md that its dashboard reads and writes [Sourced][^65]. Claude-wrapping UIs exist in React and TypeScript: opcode, whose troubleshooting requires `claude` on PATH, and claudecodeui [Sourced][^66][^67]. Stale leads: Vibe Kanban is sunsetting [Sourced][^68]; Beads moved to gastownhall and stores state in Dolt, not files [Sourced][^69]; claude-task-master's last push was April 2026 under MIT with Commons Clause [Sourced][^84]; "opcode formerly claudia" is unconfirmed [Unverified][^66].

The Agent SDK is Python and TypeScript only; other languages are told to run the CLI with `-p --output-format json` [Sourced][^70]. The official C# SDK is a Messages API client, not an Agent SDK [Sourced][^71]. Third-party products may not offer claude.ai login unless approved, nor use the name "Claude Code" [Sourced][^70]. A .NET-backed Claude dashboard was **not found** (search "C# .NET SDK for Claude Code CLI wrapper subprocess NuGet" returned only SDK wrappers) [^41].

For briefs, Slack's official MCP server needs a directory-published or internal app approved by an admin [Sourced][^72]; Anthropic-hosted Microsoft 365 connectors cannot do local OAuth from Claude Code [Sourced][^74]; Microsoft's Work IQ servers are preview and need a Copilot licence [Sourced][^73]. Locally, `daily-brief` reads `- [ ]` lines with due dates from vault files and `morning` pulls calendar, email and chat [Sourced][^8][^9]. Dataview reads frontmatter and `key:: value` fields, and Bases reads properties [Sourced][^75][^76]; [Inference] a body line `Status: open` would be missed by both [^75][^76]. Six published daily-brief examples surfaced in search but none was opened [Unverified][^41].

## Rules reach several repos by user scope, and Andre's files disagree twice

Claude Code concatenates instruction files, reads closer ones last, and says conflicting rules may be picked "arbitrarily" [Sourced][^52]. `--add-dir` loads that directory's skills but loads CLAUDE.md only when `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` is set [Sourced][^52][^83]. [Inference] A session in jackson-richards therefore never loads sibling pv-pros CLAUDE.md files [^52]. The global line "Closer repo/file instructions beat this file" is an instruction, not a guarantee [Inference][^26][^52]. No published example of this whole arrangement was searched for [Unverified][^39].

Of the five pv-pros repos, web-lightning-ui has CLAUDE.md (one line, `@AGENTS.md`), AGENTS.md and an untracked `.claude/` excluded locally [Sourced][^28][^30]; sophie has CLAUDE.md only [Sourced][^29]; core-board-service, automation-service and dovetail have none of the three [Sourced][^43].

The commit-message conflict is real on both sides: the diagnosing-bugs checklist wants the commit to state the winning hypothesis [Sourced][^10], while web-lightning-ui's AGENTS.md says "Single line, no body" and brocard's format is `[type]: [short description] (LK:[id]) (#PR)` [Sourced][^22][^23]. [Judgment] Follow the repo file in WLU; which instruction Claude obeys is not guaranteed [Inference][^52].

The naming anomaly: the global CLAUDE.md addresses "Jackson" (lines 19, 51-58) and so does the rubrix README, while this workspace's CLAUDE.md and the session user are Andre [Sourced][^26][^31][^27]. Who Jackson is was not established [Unverified][^43].

## Wins logs have practice precedent and no outcome evidence

Julia Evans' brag document lists projects with impact, collaboration, goals and a "What you learned" section, so wins and lessons can share one log [Sourced][^77]. Will Larson's promotion packet adds advocates and gaps, each with a remedy [Sourced][^78]. Signal AI's senior ladder offers three tags: impact, technical mastery, behavioural approach [Sourced][^79]. Evidence is anecdote: Evans says brag docs "definitely helped with promotions"; HackerOne's author reports no outcome [Sourced][^77][^81]. A study linking a wins log to promotion was **not found** (two searches: documenting accomplishments and promotion outcomes; Larson and brag documents) [^42]. The Di Stefano and Amabile studies were seen only in search summaries [Unverified][^42].

Local skills record learning, not wins: deep-learn and learning-planner have no impact or evidence-link field [Sourced][^16][^17], and EVIDENCE.md has no entry on work reflection [Sourced][^37][^42]. The Planview ladder was **not found** (search "Planview engineering career ladder levels software engineer senior") [^42]; progression.fyi now 301-redirects to a vendor page [Sourced][^80]; no Larson brag-document post was found [^42].

## Renames are safe; tracker swaps and --adopt break things

| Customization | Verdict | Reason | Source |
|---|---|---|---|
| Rename strings in triage-labels.md | Safe, one catch | Template says edit the right column; to-tickets and orchestrate hard-code `ready-for-agent` | [^32][^12][^13] |
| Flip PRs-as-request-surface | Safe | Setup defaults it off and allows change | [^11] |
| Point domain.md at an existing glossary | Safe | Setup sanctions it; domain-modeling still writes GLOSSARY.md and never reads domain.md | [^11][^15] |
| Add prose rules to domain.md | Probably safe | No skill found that obeys extra text [Unverified] | [^33][^44] |
| Describe an Obsidian tracker | Needs care | Must define every named operation; to-tickets emits `Status:` and `Blocked by:` body lines | [^34][^12] |
| Move `Blocked by:` or `## Parent` to frontmatter | Breaking | next-issue.mjs parses those literal strings | [^35] |
| Use orchestrate on a non-GitHub tracker | Breaking | It says so and stops | [^13] |
| Hand-edit the `## Agent skills` block | Safe from setup | Setup updates it in place | [^11] |
| Re-run setup after hand edits | Needs care | Only repo slug, label overrides and layout line are carried over [Inference] | [^11] |
| `/ai-context --adopt` on that CLAUDE.md | Breaking | Rewrites CLAUDE.md as a redirect | [^24][^25] |

Files with the ai-context banner are regenerated; without it they are skipped unless `--adopt`, which folds rules into AGENTS.md and rewrites CLAUDE.md as a redirect that "never carries content of its own" [Sourced][^24][^25]. Its preservation covers only `<tag>...</tag>` blocks, and the `## Agent skills` block is a plain heading [Sourced][^25][^11]; [Inference] it would be lost from CLAUDE.md. The two tools write different filenames in `docs/agents/`, so no collision [Sourced][^24][^44]. None of the five repos has `docs/agents/`, and code-review tells users to run setup when issue-tracker.md is missing, which writes into repos [Sourced][^43][^14]. The plugin is a fork at c55ee46; upstream's Oct 7 fix (#1197) is probably missing [Sourced][^36][^82].

## Open items

- Orphan rule: next check, run `vault_lint.py` on a three-note island fixture, then confirm a root-reachability walk flags it [^18].
- claude-obsidian v2.2.0: read the upstream changelog at that tag before copying a mechanism [^46].
- Index versus grep: ask the same ten questions of Andre's vault both ways and count tool calls and tokens [^48].
- Added directories: test live whether `--add-dir` loads hooks and settings; the docs read did not say [^43].
- Commit conflict and the "Jackson" name: ask Andre which wins and which name the global file should use [^26][^22].
- supermatt: run `/triage` on a throwaway repo with an Obsidian tracker doc and confirm each named operation resolves [^44].
- .NET: run `claude -p --output-format stream-json` with and without `--bare` to see whether claude.ai connectors load; ask IT about API-key auth [^41].
- Planview ladder and six daily-brief examples: ask the manager; open each article [^42][^41].

Judgment: the evidence-backed risks sit in enforcement, not storage. Self-labelled mistakes, orphan checks that miss islands, and advisory-only rules are each documented failures, so "proven structure" here means widely adopted, not benchmarked [^39][^56].

## Footnotes

### Skills
[^1]: [obsidian-notes SKILL.md:29-30,37,58](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_015ihPdgSXvtF5A9hozAxr19/skills/obsidian-notes/SKILL.md)
[^2]: [wiki-lint SKILL.md:12,20-29](/Users/andre.richardson/.claude/plugins/cache/claude-obsidian-marketplace/claude-obsidian/1.6.0/skills/wiki-lint/SKILL.md)
[^3]: [wiki-query SKILL.md:17-21,161-164](/Users/andre.richardson/.claude/plugins/cache/claude-obsidian-marketplace/claude-obsidian/1.6.0/skills/wiki-query/SKILL.md)
[^4]: [loop-and-gate improve SKILL.md:18-30](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01M4rkrY6qj9T2XAwJGoEjKr/skills/improve/SKILL.md)
[^5]: [loop-and-gate reflect SKILL.md:38-54](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01M4rkrY6qj9T2XAwJGoEjKr/skills/reflect/SKILL.md)
[^6]: [knowledge-base SKILL.md:165-177](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01Y2NkU2XtxLmeitTyCQSgMB/skills/knowledge-base/SKILL.md)
[^7]: [obsidian-vault SKILL.md:120-137](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01Y2NkU2XtxLmeitTyCQSgMB/skills/obsidian-vault/SKILL.md)
[^8]: [daily-brief SKILL.md:28-35](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_015Ecz4Hu8CtXC9qxRi9Yv36/skills/daily-brief/SKILL.md)
[^9]: [morning SKILL.md:20-41](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/skills-plugin/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/71a9b085-a3fe-470e-9c66-bfb486e4c918/skills/morning/SKILL.md)
[^10]: [diagnosing-bugs SKILL.md:188](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/diagnosing-bugs/SKILL.md)
[^11]: [setup-supermatt-skills SKILL.md:26,47,49,72-80,108](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/setup-supermatt-skills/SKILL.md)
[^12]: [to-tickets SKILL.md:64-75](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/to-tickets/SKILL.md)
[^13]: [orchestrate SKILL.md:29](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/orchestrate/SKILL.md)
[^14]: [code-review SKILL.md:21,49](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/code-review/SKILL.md)
[^15]: [domain-modeling SKILL.md:41,63](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/domain-modeling/SKILL.md)
[^16]: [deep-learn SKILL.md:135-143](/Users/andre.richardson/Documents/jackson-richards/.claude/skills/deep-learn/SKILL.md)
[^17]: [learning-planner SKILL.md:290-321](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01VvtuZnwbeCFqTfAosiYHwV/skills/learning-planner/SKILL.md)

### Codebase
[^18]: [vault_lint.py:284-294](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_015ihPdgSXvtF5A9hozAxr19/skills/obsidian-notes/scripts/vault_lint.py)
[^19]: [lintdemo/ scratch folder](/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/scratchpad/lintdemo/)
[^20]: [claude-obsidian plugin.json:1-12](/Users/andre.richardson/.claude/plugins/cache/claude-obsidian-marketplace/claude-obsidian/1.6.0/.claude-plugin/plugin.json)
[^21]: [claude-obsidian CLAUDE.md:40-46](/Users/andre.richardson/.claude/plugins/cache/claude-obsidian-marketplace/claude-obsidian/1.6.0/CLAUDE.md)
[^22]: [web-lightning-ui AGENTS.md:35-36](/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/AGENTS.md)
[^23]: [brocard git-lifecycle.md:23](/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/brocard/workflow/git-lifecycle.md)
[^24]: [ai-context.md:54-61](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_014xHQJjV5VTvjEqnXGXs74V/commands/ai-context.md)
[^25]: [ai-context-core.md:36,82-90](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_014xHQJjV5VTvjEqnXGXs74V/agents/ai-context-core.md)
[^26]: [global CLAUDE.md:5-7,19,51-58](/Users/andre.richardson/.claude/CLAUDE.md)
[^27]: [jackson-richards CLAUDE.md:1,17-19](/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md)
[^28]: [web-lightning-ui CLAUDE.md:1](/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/CLAUDE.md)
[^29]: [sophie CLAUDE.md:1-3](/Users/andre.richardson/Desktop/ajcode/pv-pros/sophie/CLAUDE.md)
[^30]: [web-lightning-ui .git/info/exclude:7-8](/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/.git/info/exclude)
[^31]: [rubrix global README.md:13-44](/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/global/README.md)
[^32]: [setup triage-labels.md:15-17](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/setup-supermatt-skills/triage-labels.md)
[^33]: [setup domain.md:5-13](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/setup-supermatt-skills/domain.md)
[^34]: [setup issue-tracker-github.md:5-47](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/setup-supermatt-skills/issue-tracker-github.md)
[^35]: [next-issue.mjs:15,20](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills/orchestrate/scripts/next-issue.mjs)
[^36]: [supermatt README.md:26,108](/Users/andre.richardson/Library/Application%20Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/README.md)
[^37]: [EVIDENCE.md:25-36](/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md)
[^38]: [SELF-AUDIT.md:6,11](/Users/andre.richardson/Documents/jackson-richards/hooks-build/SELF-AUDIT.md)
[^39]: [note vault_examples.md:239,249,257,331](/Users/andre.richardson/Documents/jackson-richards/research_notes/Agent%20vault%20examples%20and%20setup%20customization/vault_examples.md)
[^40]: [note memory_evidence.md:37,62,149-150](/Users/andre.richardson/Documents/jackson-richards/research_notes/Agent%20vault%20examples%20and%20setup%20customization/memory_evidence.md)
[^41]: [note dashboard_and_trackers.md:149-150,194,239](/Users/andre.richardson/Documents/jackson-richards/research_notes/Agent%20vault%20examples%20and%20setup%20customization/dashboard_and_trackers.md)
[^42]: [note learning_and_wins_trackers.md:80-81,146,173](/Users/andre.richardson/Documents/jackson-richards/research_notes/Agent%20vault%20examples%20and%20setup%20customization/learning_and_wins_trackers.md)
[^43]: [note code_rules_multi_repo.md:73,149-165](/Users/andre.richardson/Documents/jackson-richards/research_notes/Agent%20vault%20examples%20and%20setup%20customization/code_rules_multi_repo.md)
[^44]: [note supermatt_setup_contract.md:91,124,154-157](/Users/andre.richardson/Documents/jackson-richards/research_notes/Agent%20vault%20examples%20and%20setup%20customization/supermatt_setup_contract.md)

### External
[^45]: [Karpathy LLM-wiki gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
[^46]: [claude-obsidian repo](https://github.com/AgriciDaniel/claude-obsidian)
[^47]: [obsidian-mind repo](https://github.com/breferrari/obsidian-mind)
[^48]: [obsidian-wiki PR 175](https://github.com/Ar9av/obsidian-wiki/pull/175)
[^49]: [bborbe obsidian-lint](https://github.com/bborbe/obsidian-lint)
[^50]: [Obsidian CLI docs](https://obsidian.md/help/cli)
[^51]: [arXiv 2605.15184 grep study](https://arxiv.org/abs/2605.15184)
[^52]: [Claude Code memory docs](https://code.claude.com/docs/en/memory)
[^53]: [Claude Code hooks guide](https://code.claude.com/docs/en/hooks-guide)
[^54]: [Reflexion paper](https://arxiv.org/html/2303.11366)
[^55]: [ExpeL paper](https://arxiv.org/html/2308.10144)
[^56]: [Huang self-correction paper](https://arxiv.org/html/2310.01798)
[^57]: [Xiong memory-quality paper](https://arxiv.org/html/2505.16067v2)
[^58]: [Gloaguen AGENTS.md study](https://arxiv.org/abs/2602.11988)
[^59]: [Lulla AGENTS.md efficiency study](https://arxiv.org/abs/2601.20404)
[^60]: [Mem0 paper](https://arxiv.org/html/2504.19413)
[^61]: [Letta benchmark critique](https://www.letta.com/blog/benchmarking-ai-agent-memory)
[^62]: [Anthropic context-management post](https://claude.com/blog/context-management)
[^63]: [ContextCov preprint v2](https://arxiv.org/html/2603.00822v2)
[^64]: [Backlog.md repo](https://github.com/MrLesk/Backlog.md)
[^65]: [Anthropic productivity plugin README](https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/productivity/README.md)
[^66]: [opcode repo](https://github.com/winfunc/opcode)
[^67]: [claudecodeui repo](https://github.com/siteboon/claudecodeui)
[^68]: [Vibe Kanban shutdown post](https://www.vibekanban.com/blog/shutdown)
[^69]: [Beads repo](https://github.com/steveyegge/beads)
[^70]: [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview)
[^71]: [Anthropic C# SDK docs](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp)
[^72]: [Slack MCP server docs](https://docs.slack.dev/ai/mcp-server/)
[^73]: [Microsoft Work IQ docs](https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview)
[^74]: [Claude Code MCP docs](https://code.claude.com/docs/en/mcp)
[^75]: [Dataview metadata docs](https://blacksmithgu.github.io/obsidian-dataview/annotation/add-metadata/)
[^76]: [Obsidian Bases syntax](https://obsidian.md/help/bases/syntax)
[^77]: [Evans brag documents](https://jvns.ca/blog/brag-documents/)
[^78]: [Larson promotion packets](https://staffeng.com/guides/promo-packets)
[^79]: [Signal AI Senior II ladder](https://engineering.signal-ai.com/progression-fwk/senior_ii)
[^80]: [progression.fyi redirect target](https://careerminds.com/job-architecture)
[^81]: [HackerOne brag document](https://www.hackerone.com/engineering/brag-document)
[^82]: [upstream supermatt setup commits](https://github.com/mattpocock/skills/commits/main/skills/engineering/setup-matt-pocock-skills)
[^83]: [Claude Code skills docs](https://code.claude.com/docs/en/skills)
[^84]: [claude-task-master repo](https://github.com/eyaltoledano/claude-task-master)
