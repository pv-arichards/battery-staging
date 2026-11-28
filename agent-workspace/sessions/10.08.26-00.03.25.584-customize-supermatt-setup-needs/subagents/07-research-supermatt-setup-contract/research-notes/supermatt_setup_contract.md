# supermatt setup docs: what they control and which customizations are safe

Source IDs. P = plugin root `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4` (supermatt v0.17.0, `.claude-plugin/plugin.json`). S = `P/skills`. B = `/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_014xHQJjV5VTvjEqnXGXs74V` (bc-harness 0.2.0).
All items below were opened this session; label [Sourced] unless marked. All line numbers are from `cat -n`/grep -n.

- P5-1 skill: S/setup-supermatt-skills/SKILL.md
- P5-2 skill: S/setup-supermatt-skills/issue-tracker-github.md
- P5-3 skill: S/setup-supermatt-skills/issue-tracker-gitlab.md
- P5-4 skill: S/setup-supermatt-skills/issue-tracker-local.md
- P5-5 skill: S/setup-supermatt-skills/triage-labels.md
- P5-6 skill: S/setup-supermatt-skills/domain.md
- P5-7 skill: S/triage/SKILL.md ; P5-8 S/to-tickets/SKILL.md ; P5-9 S/to-spec/SKILL.md ; P5-10 S/implement/SKILL.md ; P5-11 S/orchestrate/SKILL.md ; P5-12 S/orchestrate/scripts/next-issue.mjs ; P5-13 S/wayfinder/SKILL.md ; P5-14 S/domain-modeling/SKILL.md
- P5-15 codebase: P/README.md, P5-16 P/CHANGELOG.md, P5-17 P/.claude-plugin/plugin.json
- P5-18 external: https://github.com/mattpocock/skills/tree/main/skills/engineering/setup-matt-pocock-skills
- P5-19 external: https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/setup-matt-pocock-skills/domain.md
- P5-20 external: https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/setup-matt-pocock-skills/triage-labels.md
- P5-21 external: https://github.com/mattpocock/skills/commits/main/skills/engineering/setup-matt-pocock-skills
- P5-22 external: https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/setup-matt-pocock-skills/SKILL.md (summary only; fetch tool refused verbatim)
- P5-23 skill/codebase (bc-harness): B/commands/ai-context.md, B/agents/ai-context-core.md, B/agents/ai-context-docs.md, B/agents/ai-context-inspector.md

Counts: skill 14 (P5-1..14), codebase 5 (P5-15,16,17,23 and next-issue as code), external 5.

## 1. What the setup skill itself offers (customization menu)

### Takeaway
Setup offers: 3 tracker templates plus "Other"; one yes/no on labels with free override; single vs multi-context domain; host file CLAUDE.md else AGENTS.md; a PRs-as-request-surface flag. It tells the user the docs may be edited by hand later.

### Cited Findings
- Tracker choices GitHub / GitLab / Local markdown / Other — S/setup-supermatt-skills/SKILL.md:42-47 [Sourced]. Other: "ask the user how their tracker does each operation the GitHub template defines (create, read, list, comment, labels, close, blocking, and the wayfinding operations)" — :47. Written "from scratch ... under the same headings as the GitHub template" — :110.
- PRs flag: default off, "Leave it off and don't raise it" — SKILL.md:49. In file: `**PRs as a request surface: no.**` github.md:20, gitlab.md:19 ("`/triage` reads this flag"). Local template has no flag (issue-tracker-local.md, whole file read).
- Labels: one question "keep the default triage labels? (recommended: yes)", seven roles `bug, enhancement, needs-triage, needs-info, ready-for-agent, ready-for-human, wontfix`; on no, collect overrides "so the skills apply existing labels instead of creating duplicates" — SKILL.md:51-55. Template: "Edit the right-hand column" — triage-labels.md:17; "use the corresponding label string from this table" — :15.
- Domain: single-context default, no question; multi only on monorepo signals (SKILL.md:57-59). Layout line in domain.md:5. Names `GLOSSARY.md`/`GLOSSARY-MAP.md` (domain.md:9-10). A repo with `CONTEXT.md`/`CONTEXT-MAP.md`: "recommend keeping that name and pointing `domain.md` at it" — SKILL.md:26. So pointing domain.md elsewhere is a sanctioned customization.
- Host file: CLAUDE.md if exists, else AGENTS.md, else ask; never create the other; existing `## Agent skills` block updated in place — SKILL.md:72-80. Block has three `###` subsections each ending "See `docs/agents/<x>.md`" — :82-98.
- Existing docs/agents files: diff vs template, "carry over the repo-specific lines (the repo slug, label overrides, the layout line)" — SKILL.md:108. [Inference] Other hand edits are shown as a diff and may be dropped on a re-run; keep custom text in clearly separate sections.
- Edit later: "they can edit `docs/agents/*.md` directly later" — SKILL.md:114.

### Inferences
- Setup only requires you to describe "Other" in the GitHub template's headings; it does not validate anything.

### Gaps
- None for this question.

## 2. Consumers (verified list, with lines)

### Takeaway
issue-tracker.md: 12 skill files incl. orchestrate/SPEC.md; triage-labels.md: 5 skills; domain.md: 5 skills. Search found the same set as the brief, plus setup itself. Commands run: `grep -rn "issue-tracker\.md|triage-labels|domain\.md|docs/agents"` over P (excluding setup, CHANGELOG, then CHANGELOG separately).

### Cited Findings (all under S/ unless noted)
issue-tracker.md:
- code-review/SKILL.md:21 "If `docs/agents/issue-tracker.md` is missing, tell the user to run `/setup-supermatt-skills`"; :39 issue refs "fetched via the workflow in `docs/agents/issue-tracker.md`"
- ideate/SKILL.md:31 "open issues in the repo's issue tracker (`docs/agents/issue-tracker.md` says where)"
- implement-spec/SKILL.md:13 "Read `docs/agents/issue-tracker.md`, then use its operations to read the spec, every child ticket, and their blocking relationships"
- implement/SKILL.md:9 "Read `docs/agents/issue-tracker.md` first, then fetch each ticket ... with its **Read an issue** operation"; also uses **List children**, **Read a section** operations
- orchestrate/SKILL.md:29 "Read ... If either is missing, or the tracker is not GitHub, say so and stop"; orchestrate/SPEC.md:8 "the way docs/agents/issue-tracker.md creates children"
- refactor/SKILL.md:83 "through the **Read an issue** operation in `docs/agents/issue-tracker.md`"
- ship-pr/SKILL.md:14 (Read an issue; falls back to `gh issue view` if file missing), :23 (**Close** operation; falls back to `gh issue close`)
- to-spec/SKILL.md:11; to-tickets/SKILL.md:13 and :65 (**Blocking** operation); triage/SKILL.md:45 and :76 ("Read `docs/agents/issue-tracker.md` first, in its own call"); wayfinder/SKILL.md:31 ("Consult the tracker doc's 'Wayfinding operations' section")
triage-labels.md:
- implement/SKILL.md:9 ("`docs/agents/triage-labels.md` names its string"); orchestrate/SKILL.md:29 ("READY, BUG, and TRIAGE are the label strings that `triage-labels.md` maps"); to-spec:11; to-tickets:13; triage:45
domain.md:
- diagnosing-bugs/SKILL.md:15 "`docs/agents/domain.md` gives the layout; by default `GLOSSARY.md` at the root, if it exists"; ideate:31; improve-architecture:17; pr:37; tdd:11 (same phrasing)
- Also P/README.md:54-56 lists the three docs; P/GLOSSARY.md:22 says each role maps to a label string via triage-labels.md.

### Gaps
- Did not read every consumer in full, only the lines that reference the docs plus triage, to-tickets, to-spec, orchestrate, next-issue.mjs.

## 3. Parsed strings vs prose

### Takeaway
Mostly prose: skills say "use the tracker doc's operation named X". But a few strings and formats are hard-coded and a few skills are GitHub-only. Those are the breaking points.

### Cited Findings
Follows the doc (prose): implement-spec:13, wayfinder:31, triage:76 ("Do not build a read command from memory"), ship-pr:23, refactor:83.
Operation NAMES the consumers invoke, so the tracker doc must define them with these exact bold names: **Read an issue**, **List children**, **Read a section** (optional, "where it has one"), **Comment**, **Apply / remove labels**, **Close**, **Blocking**, **Read a PR** (only if PR flag yes), plus sections "When a skill says 'publish to the issue tracker'", "When a skill says 'fetch the issue'", and "Wayfinding operations" (Map, Child ticket, Blocking, Frontier query, Claim, Resolve). Sources: implement:9, to-tickets:65, triage:76, wayfinder:31, ship-pr:23; github.md headings.
Hard-coded, not read from the docs:
- `ready-for-agent` label name: to-spec:29 "Apply the `ready-for-agent` triage label"; to-tickets:65,:67; local template `Status: ready-for-agent` to-tickets:75. These say "triage label", so triage-labels.md mapping should apply [Inference]; the template line at :75 is literal text.
- Local ticket path/format: to-tickets:64 `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, `Blocked by:` line; template :72-84 starts `# <NN>: <Ticket title>`, `Status: ready-for-agent`, `Blocked by: <NN, NN>`. A different tracker (Obsidian) means to-tickets' "Local files" branch no longer matches; its other branch is "A real issue tracker (GitHub, Linear, …)" :65 [Inference: an Obsidian tracker would be routed to one of these two branches, ambiguous].
- `Blocked by:` fallback line at start of line: next-issue.mjs:20 `l.startsWith("Blocked by:")` with `#N` numbers; to-tickets:89.
- `## Parent` + `#N`: next-issue.mjs:15 regex `/## Parent\s+#(\d+)/`; to-spec:31; implement:9.
- `wayfinder:map` and `wayfinder:<type>` labels: wayfinder:27,75,126; triage:70 excludes `wayfinder:*`. Local alternative: `Type:` line (wayfinder:137).
- `.out-of-scope/*.md` path: triage:76, :91.
- triage disclaimer `> *This was generated by AI during triage.*` triage:15-19.
- Category roles: triage:30-31; `**Category:**` line in AGENT-BRIEF.md:54 (triage/AGENT-BRIEF.md).
- orchestrate is GitHub only: SKILL.md:29 "or the tracker is not GitHub, say so and stop"; next-issue.mjs uses `gh api`, `author_association`, `sub_issues_summary`, labels READY/BUG/TRIAGE passed as args (SKILL.md:31).
- Local `Status:`/`Category:`/`Closed:` lines: only defined in issue-tracker-local.md:10-15, not parsed by any script I found (grep `Status:|Category:` outside setup found only to-tickets:75, AGENT-BRIEF Category, teach/LEARNING-RECORD-FORMAT.md:46 unrelated).

### Inferences
- Label name strings are safe to rename for skills that say "the label"; the failure point is literal text in templates (`Status: ready-for-agent`) and orchestrate args.

### Gaps
- Did not run any skill end to end, so "safe" is read-from-text, not tested.

## 4. Can the tracker doc describe a non-listed tracker (Obsidian notes)?

### Takeaway
Yes by design (SKILL.md:47,110), if it defines every operation under the GitHub template's headings. Orchestrate will refuse (non-GitHub). Obsidian notes outside the repo work only if the doc gives absolute paths; skills never assume the tracker is in the repo.

### Cited Findings
- Required content = the GitHub template's headings: Conventions (create, read, list, list children, comment, labels, create-missing-label, close), PRs-as-surface flag, "publish to the issue tracker", "fetch the issue", Wayfinding operations (map, child, blocking, frontier, claim, resolve) — issue-tracker-github.md:5-47; SKILL.md:47,110.
- Local template shows the non-CLI shape: file layout, `Blocked by: NN, NN`, `Closed:`, `## Comments`, wayfinding via `map.md`, `decisions/` — issue-tracker-local.md:5-34. Copy that and swap `.scratch/` for the vault path.
- Skills that mention local paths still work with "a local issue file path": implement:21 ("or the file path on a local ..."), ship-pr:23, code-review:39.
- code-review:41 also looks for specs under `docs/`, `specs/`, `.scratch/` [Sourced]; a vault spec path will not be auto-discovered unless named.

### Inferences
- Frontmatter equivalents (`status:`, `blocked_by:`) are fine for Read/Close/Claim operations that are prose, but to-tickets' literal local template (:72-84) will emit `Status:`/`Blocked by:` body lines unless the doc says otherwise; state "use frontmatter instead" explicitly in the doc [Judgment].

### Gaps
- Whether skills honor a tracker doc that contradicts the to-tickets template: untested.

## 5. domain.md extra instructions

### Takeaway
Consumers all say "`docs/agents/domain.md` gives the layout" (diagnosing-bugs:15, ideate:31, improve-architecture:17, pr:37, tdd:11), so a pointer to an existing standard in domain.md is read, but they only extract glossary/ADR locations. Extra rules are followed only as far as the model reads the file; none of the five say "follow all instructions in domain.md".

### Cited Findings
- Template itself carries behavior rules: proceed silently if files missing (domain.md:13), use glossary vocabulary (:43-47), flag ADR conflicts (:49-53). So behavior text in domain.md is an intended mechanism.
- domain-modeling writes `GLOSSARY.md` / `docs/adr/` itself and does not read domain.md (grep for "domain.md" in domain-modeling/SKILL.md: none; lines 41,63 name GLOSSARY.md) [Sourced]. If domain.md points glossary elsewhere, domain-modeling will still create `GLOSSARY.md` lazily. Also triage:82 says "updating `GLOSSARY.md`/ADRs inline".
- Setup keeps a `CONTEXT.md` name by pointing domain.md at it (SKILL.md:26).

### Inferences
- A coding-standard pointer is safe as an added section (e.g. "## Coding standards: read X") but only the consumers' reading step picks it up; not verified.

### Gaps
- No skill found that explicitly obeys extra domain.md text; [Unverified] behavior.

## 6. Upstream check

### Takeaway
Plugin is a fork; the upstream setup skill has a different name and has moved on, so the copy differs.

### Cited Findings
- Fork "at `c55ee46`, with selected v1.3.1 updates" — P/README.md:26,108. Plugin v0.17.0, 2026-10-05 — plugin.json; CHANGELOG.md:7.
- Upstream skill is `setup-matt-pocock-skills` with the same file set (SKILL.md, domain.md, issue-tracker-{github,gitlab,local}.md, triage-labels.md, agents/) — https://github.com/mattpocock/skills/tree/main/skills/engineering/setup-matt-pocock-skills
- Upstream history: added Apr 28 2026; GitLab Apr 29; PRs as triage surface Jun 18; Jul 8 to-spec/to-tickets; Jul 10 local tracker one file per ticket; Sep 17 CONTEXT.md renamed to GLOSSARY.md; latest Oct 7 2026 "create triage labels, fix glab/gh tracker commands (#1197)" — https://github.com/mattpocock/skills/commits/main/skills/engineering/setup-matt-pocock-skills
- Differences: upstream triage-labels.md lists five roles (no bug/enhancement), installed has seven — https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/setup-matt-pocock-skills/triage-labels.md vs triage-labels.md:5-13; upstream summary says labels are configured only if `triage` installed and setup creates missing labels, installed has no such step (SKILL.md read in full) — upstream SKILL.md summary. Glossary name matches (GLOSSARY.md/GLOSSARY-MAP.md) — raw domain.md.

### Gaps
- Upstream SKILL.md summarized, not diffed line by line (tool refused verbatim). Installed copy lacks the Oct 7 upstream fix (#1197): [Inference] since the plugin was released Oct 5.

## 7. Collision check (bc-harness)

### Takeaway
No filename collision. Real overlap: both write into `docs/agents/` and into CLAUDE.md/AGENTS.md; ai-context can overwrite the supermatt `## Agent skills` block.

### Cited Findings
- Files written: `docs/agents/{project_overview,architecture,tech_stack,coding_guidelines,domain_rules,api_contracts,data_model,dependencies}.md` plus AGENTS.md and CLAUDE.md — B/commands/ai-context.md:23-30; B/agents/ai-context-inspector.md:44; ai-context-docs.md:76-132.
- Closest names: `domain_rules.md` vs supermatt `domain.md` (different). No `issue-tracker`/`triage-labels` in bc-harness (grep -i "issue-tracker|triage-labels|domain\.md" over B returned nothing).
- Overwrite risk: files carry `<!-- Generated by /ai-context. Manual edits are overwritten on re-run. -->` (ai-context.md:54); without the banner a file is skipped unless `--adopt` (ai-context.md:57-61). CLAUDE.md is regenerated as a redirect to AGENTS.md and "never carries content of its own" (ai-context-core.md:82-90), so `--adopt` would migrate then overwrite a CLAUDE.md that holds the `## Agent skills` block. ai-context-core.md:6 table: AGENTS.md core section "Agent Documentation" lists all 8 docs (:71) and does not list supermatt docs.
- Search scope: `find` for bc-harness dirs under ~/.claude/plugins and local-agent-mode-sessions (found only /Users/andre.richardson/.claude/plugins/data/bc-harness-inline and plugin_014xHQJjV5VTvjEqnXGXs74V); `grep -rl "docs/agents"` over both trees filtered to bc-harness/ai-context.

### Gaps
- The `data/bc-harness-inline` directory contents were listed only (empty output of `ls | head`); not inspected further.

## Customization verdict (Judgment, from the above)
- Safe: rename label strings in triage-labels.md right column; flip PR flag; point domain.md at an existing glossary/standard; add extra prose sections; keep headings of the GitHub template for "Other".
- Needs care: Obsidian tracker must define every named operation; to-tickets' local template and triage `.out-of-scope/`, `wayfinder:*`, `## Parent`, `Blocked by:` are literal.
- Breaking: using orchestrate with a non-GitHub tracker; running `/ai-context --adopt` on the same CLAUDE.md.
