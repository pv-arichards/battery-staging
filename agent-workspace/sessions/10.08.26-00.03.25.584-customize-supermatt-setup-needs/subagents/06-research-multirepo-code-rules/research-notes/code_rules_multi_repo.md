# Code rules across several repos plus a knowledge vault (Claude Code, 2026-10-07)

Labels: [Sourced] opened this session; [Inference]; [Judgment]; [Unverified]. Read-only run; only this file written. Searches/fetches done: 8 doc pages, 1 git doc, 1 agents.md page, ~12 local shell/read calls.

## Source list

External (all fetched 2026-10-07)
- P4-1 https://code.claude.com/docs/en/memory
- P4-2 https://code.claude.com/docs/en/settings
- P4-3 https://code.claude.com/docs/en/skills
- P4-4 https://code.claude.com/docs/en/hooks
- P4-5 https://code.claude.com/docs/en/env-vars
- P4-6 https://code.claude.com/docs/en/permissions
- P4-7 https://agents.md
- P4-8 https://git-scm.com/docs/gitignore
- P4-9 https://code.claude.com/docs/en/settings-reference (fetched; only index rows visible, detail entries not reached)

Codebase (local)
- P4-10 /Users/andre.richardson/.claude/CLAUDE.md
- P4-11 /Users/andre.richardson/Documents/jackson-richards/CLAUDE.md
- P4-12 /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/global/README.md
- P4-13 /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/brocard/MANIFEST.md
- P4-14 /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/brocard/CLAUDE.md
- P4-15 /Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/AGENTS.md
- P4-16 /Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/CLAUDE.md
- P4-17 /Users/andre.richardson/Desktop/ajcode/pv-pros/sophie/CLAUDE.md
- P4-18 /Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/.git/info/exclude
- P4-19 /Users/andre.richardson/.config/git/ignore
- P4-20 /Users/andre.richardson/.claude/settings.json
- P4-21 /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/brocard/workflow/git-lifecycle.md
- P4-22 /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/brocard/workflow/pr-standards.md
- P4-23 /Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/rubrix/components/brocard/precedent/operational-rules.md

Skills (supermatt; base = "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/71a9b085-a3fe-470e-9c66-bfb486e4c918/3d8c2b82-a5b7-4a17-9d00-64f1ab179ad0/rpm/plugin_01G4ifaXWC3YNckQTe4sJrv4/skills")
- P4-30 <base>/tdd/SKILL.md
- P4-31 <base>/code-review/SKILL.md
- P4-32 <base>/code-review/STANDARDS.md
- P4-33 <base>/diagnosing-bugs/SKILL.md
- P4-34 <base>/pr/SKILL.md

---

## (a) How CLAUDE.md, .claude/rules, skills, hooks, settings load and rank across repos

### Takeaway
Instruction files are concatenated, not overridden; closer-to-cwd text is read last, but the docs promise no winner on conflict. Settings keys do have a strict precedence stack, and lists/hooks merge. `--add-dir` grants file access only; memory files need an env var, skills load automatically, and `additionalDirectories` in settings loads nothing.

### Cited Findings
- Scopes in load order, broadest to most specific: managed policy, user `~/.claude/CLAUDE.md`, project `./CLAUDE.md` or `./.claude/CLAUDE.md`, local `./CLAUDE.local.md`. "The table below lists them in load order, from broadest scope to most specific, so a project instruction appears in context after a user instruction." [Sourced] P4-1 (https://code.claude.com/docs/en/memory)
- "Claude Code loads `CLAUDE.md` and `CLAUDE.local.md` from your current working directory and every directory above it." "All discovered files are concatenated into context rather than overriding each other... content is ordered from the filesystem root down to your working directory... so instructions closer to where you launched Claude are read last. Within each directory, `CLAUDE.local.md` is appended after `CLAUDE.md`." [Sourced] P4-1
- Subdirectory CLAUDE.md files load on demand when Claude uses Read/Write/Edit on a file there, not at launch. [Sourced] P4-1
- Conflict rule: "if two instructions contradict each other, Claude may pick one arbitrarily." User vs project rules: "Neither set overrides the other: if a user rule and a project rule conflict, Claude may follow either one". CLAUDE.md "is delivered as a user message after the system prompt... no guarantee of strict compliance". [Sourced] P4-1
- To enforce rather than advise: "To block an action regardless of what Claude decides, use a PreToolUse hook instead." [Sourced] P4-1
- `.claude/rules/`: path scoping via YAML `paths:` frontmatter (example `paths: ["src/api/**/*.ts"]`). "Rules without a `paths` field are loaded unconditionally... Path-scoped rules trigger when Claude uses the Read, Write, or Edit tool on a file matching the pattern". [Sourced] P4-1
- User-level rules: `~/.claude/rules/` "apply to every project on your machine"; loaded before project rules. Rules in a symlinked dir pointing outside the working directory are treated as external imports: need one-time approval, then only rules without `paths` load; "To load shared rules without that approval, keep them in `~/.claude/rules/`". [Sourced] P4-1
- `@path` imports: relative or absolute, max depth four hops; user-scope files (`~/.claude/CLAUDE.md`, `~/.claude/rules/`) load imports without a dialog (except Cowork); an import in a project file resolving outside the working directory triggers an approval dialog. [Sourced] P4-1
- `claudeMdExcludes` skips ancestor/other CLAUDE.md or rules by absolute glob; settable at any layer; arrays merge. [Sourced] P4-1
- `--add-dir`: "By default, CLAUDE.md files from these directories are not loaded." Setting `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` "loads `CLAUDE.md`, `.claude/CLAUDE.md`, `.claude/rules/*.md`, and `CLAUDE.local.md` from the additional directory." Env-var row: "By default, additional directories do not load memory files." Can be put in the `env` block of `~/.claude/settings.json`. [Sourced] P4-1; P4-5 (https://code.claude.com/docs/en/env-vars)
- Access: `--add-dir`, `/add-dir`, or `additionalDirectories` in settings; "Files in additional directories follow the same permission rules as the original working directory". [Sourced] P4-6 (https://code.claude.com/docs/en/permissions)
- Skills from `--add-dir`: "Claude Code loads the skills in that directory's `.claude/skills/`, along with its `.claude/commands/` and `.claude/agents/`." "The `permissions.additionalDirectories` setting in `settings.json` grants file access only and loads none of these." [Sourced] P4-3 (https://code.claude.com/docs/en/skills)
- Skill locations and collisions: enterprise > personal > project on same name ("`/deploy` runs the personal one"); plugin skills are namespaced and always load; project skills load from cwd up to repo root; nested `.claude/skills/` load when Claude touches files there. [Sourced] P4-3
- Settings precedence, highest first: managed, command line `--settings`, project local `.claude/settings.local.json`, shared project `.claude/settings.json`, user `~/.claude/settings.json`. List keys such as `permissions.allow` merge across files instead of overriding. [Sourced] P4-2 (https://code.claude.com/docs/en/settings)
- Hooks: scopes are user, project, project-local, managed, plugin, skill, subagent. "Hook entries merge across settings levels rather than replacing each other"; "All matching hooks run in parallel." [Sourced] P4-4 (https://code.claude.com/docs/en/hooks)
- `/cd <path>` moves the primary directory and then applies the new dir's CLAUDE.md, project settings, hooks, skills, plugins; it "takes additional directories from the new directory's settings". [Sourced] P4-6
- Subagents and auto memory: main-conversation auto memory is not loaded into subagents. [Sourced] P4-1

### Inferences
- [Inference] Rule that matters most for a multi-repo workspace: launch directory decides what loads at start. A session started in `jackson-richards/` loads `jackson-richards/CLAUDE.md` plus `~/.claude/CLAUDE.md`; it does NOT load `pv-pros/*/CLAUDE.md` unless Claude reads a file there (subdirectory on-demand applies only to directories under cwd; pv-pros repos are siblings, not children) or `--add-dir` plus the env var is used. Basis: P4-1 load text above. Not tested live.
- [Inference] Precedence for personal vs company text is "last read, no guarantee". A personal rule cannot reliably beat a team rule on conflict; use a hook or wording that avoids overlap.
- [Inference] Hooks from an added directory: P4-4 excerpt gave no statement. Treat as not loaded until tested.

### Gaps
- Whether hooks and `.claude/settings.json` in an `--add-dir` directory load: the hooks page text fetched (first 100000 of 250538 chars) did not say; P4-9 detail entries for `additionalDirectories` were not reached (page 419k chars, only first 100k read). Fix: fetch hooks page offset 100000 and settings-reference further offsets, or test live.
- No live test run of load behavior (read-only brief).

---

## (b) Applying personal rules to company repos without committing files

### Takeaway
Three official mechanisms: user-scope files (`~/.claude/CLAUDE.md`, `~/.claude/rules/`, `~/.claude/skills/`) apply everywhere with zero repo footprint; `CLAUDE.local.md`/`settings.local.json` for per-repo personal text, kept out of git via `.git/info/exclude` or a global excludes file; or a separate directory pulled in with `--add-dir` plus the env var.

### Cited Findings
- `CLAUDE.local.md`: "For private per-project preferences that shouldn't be checked into version control, create a `CLAUDE.local.md` at the project root... Add `CLAUDE.local.md` to your `.gitignore`." The docs name `.gitignore`, not `.git/info/exclude`. [Sourced] P4-1
- Worktree caveat: a gitignored `CLAUDE.local.md` exists only in the worktree where created; docs suggest importing a home-directory file (`@~/...`) instead. [Sourced] P4-1
- `.claude/settings.local.json`: Claude Code writes `**/.claude/settings.local.json` into "your global git excludes file" (`core.excludesFile` if set, else `$XDG_CONFIG_HOME/git/ignore` or `~/.config/git/ignore`); files created by hand need manual ignoring. [Sourced] P4-2
- Git: `$GIT_COMMON_DIR/info/exclude` is for "Patterns which are specific to a particular repository but which do not need to be shared... (e.g., auxiliary files that live inside the repository but are specific to one user's workflow)". `core.excludesFile` is for patterns "a user wants Git to ignore in all situations"; default `$XDG_CONFIG_HOME/git/ignore` or `$HOME/.config/git/ignore`. Precedence: command line, `.gitignore`, `info/exclude`, `core.excludesFile`. [Sourced] P4-8 (https://git-scm.com/docs/gitignore)
- Exclude only hides untracked files. [Inference] from P4-8 wording about untracked-file patterns, not stated verbatim there; Fix: confirm with the "gitignore ... tracked files" paragraph if relied on.
- Local state, already in use on this machine: `/Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/.git/info/exclude` lines 7-8 contain `CLAUDE.local.md` and `.claude/`; lines 10-19 ignore agentic symlinks (`.agents`, `.codex`, `.github/agents`, `.github/prompts`, `.github/skills`, `.opencode`, `opencode.json`, `skills-lock.json`, `.playwright-cli/`) with the comment "ignored locally, stored in vault". [Sourced] P4-18
- Global ignore file `/Users/andre.richardson/.config/git/ignore` line 1: `**/.claude/settings.local.json`; `git config --global core.excludesFile` is unset (exit 1). [Sourced] P4-19 (command output)
- Contradiction to note: `.claude/` is excluded locally (P4-18:8), yet `git ls-files` shows only `AGENTS.md` and `CLAUDE.md` tracked in WLU, and `.claude/settings.json`, `.claude/skills/` exist on disk untracked. [Sourced] shell output. Effect: WLU's `.claude/` content is personal/local, not team-shared.
- Skills outside repos: personal skills at `~/.claude/skills/<name>/SKILL.md` "All your projects on this machine"; this machine has ~30 (e.g. `broker`, `jest-rtl-composer`, `coding-standard-review`). [Sourced] P4-3; local `ls /Users/andre.richardson/.claude/skills`
- Hooks that enforce personal rules without repo files: `~/.claude/settings.json` hooks, "All your projects, local to your machine". Current Stop hooks point at `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/hooks/*.sh` (`speak-style-gate.sh`, `stop-verify.sh`...), a path without `agentic/`. [Sourced] P4-20 lines 71-89, P4-4
- Memory of AGENTS.md vs local file: adding a `CLAUDE.local.md` to an AGENTS.md-only repo makes Claude stop reading AGENTS.md, unless `claude-md-and-agents-md` is set. [Sourced] P4-1 (see section (c))

### Inferences
- [Inference] Lowest-footprint placement for Andre's rules: `~/.claude/CLAUDE.md` + `~/.claude/rules/*.md` (with `paths:` globs like `**/pv-pros/web-lightning-ui/**` are NOT documented as supporting absolute paths; docs show repo-relative globs only). Fix: test a rule with an absolute-path glob before relying on it.
- [Inference] A separate "rules repo/vault" can reach company repos through `--add-dir <vault>` + `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` (set in `~/.claude/settings.json` `env`), or by `@/abs/path` import from `~/.claude/CLAUDE.md` (already done: `@RTK.md`, P4-10:177). Neither adds a file to a team repo.
- [Judgment] For "supermatt setup docs can point at them": pointer from team-facing docs is unnecessary; point from `~/.claude/CLAUDE.md` imports instead, so docs live with Andre.

### Gaps
- Whether `paths:` in user-level rules accept absolute path globs: not found in P4-1 text read; examples are relative only.

---

## (c) AGENTS.md convention and Claude Code handling

### Takeaway
agents.md: nearest file wins in the tree. Claude Code (v2.1.277+) reads AGENTS.md only when no CLAUDE.md or CLAUDE.local.md exists at or above cwd; if both exist, CLAUDE.md files only, unless CLAUDE.md imports `@AGENTS.md` or the setting is changed.

### Cited Findings
- agents.md: "A simple, open format for guiding coding agents"; "Agents automatically read the nearest file in the directory tree, so the closest one takes precedence"; "explicit user chat prompts override everything"; monorepos get an AGENTS.md per subproject. The page does not mention Claude Code or CLAUDE.md. [Sourced] P4-7 (https://agents.md; WebFetch summary, paraphrase-verified, not raw HTML)
- Claude Code table: AGENTS.md and no CLAUDE.md/CLAUDE.local.md at or above cwd: "Your `AGENTS.md`". Both present: "Your `CLAUDE.md` files only". CLAUDE.md that imports AGENTS.md: "Your `CLAUDE.md`, with `AGENTS.md` included through the import". [Sourced] P4-1
- `~/.claude/CLAUDE.md`, managed CLAUDE.md and `.claude/rules/` do not count for that check and keep loading. `CLAUDE.local.md` does count. [Sourced] P4-1
- Setting "Project instructions" values: `claude-md-or-agents-md` (default), `claude-md-and-agents-md`, `claude-md`, `managed-only`; set via `/config` or `pluginConfigs` under `cc-plugin-agents-md@builtin` in user/`--settings`/managed settings (ignored in project/local). [Sourced] P4-1
- AGENTS.md read through the setting differs from CLAUDE.md: no `InstructionsLoaded` hook; with `--add-dir` + env var, added dirs' "`AGENTS.md` doesn't load". [Sourced] P4-1
- Recommended bridge: `CLAUDE.md` containing `@AGENTS.md`; symlink `ln -s AGENTS.md CLAUDE.md` also works with Windows/edit caveats. [Sourced] P4-1
- Local instance: WLU `CLAUDE.md` is one line `@AGENTS.md` (P4-16:1), tracked in git; `AGENTS.md` has build/lint/style/commit rules (P4-15). [Sourced]

### Inferences
- [Inference] Because WLU's CLAUDE.md imports AGENTS.md, a session at WLU gets `~/.claude/CLAUDE.md` + WLU CLAUDE.md (+AGENTS.md via import) + any `CLAUDE.local.md`; adding `CLAUDE.local.md` there is safe (AGENTS.md still loads via import).

### Gaps
- Claude Code version on this machine not checked against v2.1.277. Fix: run `claude --version`.

---

## (d) What code rules exist on this machine and where they apply

### Takeaway
Global `~/.claude/CLAUDE.md` (scoped to WLU work) routes to the rubrix vault: brocard holds the TL's coding standard, broker is the skill that applies it. The jackson-richards workspace has its own research/citation rules. Only WLU (AGENTS.md/CLAUDE.md) and sophie (CLAUDE.md) carry in-repo rules.

### Cited Findings
- Global file declares scope: "User-wide defaults. Closer repo/file instructions beat this file. Code beats docs when they conflict." [Sourced] P4-10 lines 5-7. Note: official docs say conflicts are not deterministically resolved by closeness (see (a)), so line 6 is an instruction to Claude, not a load-order guarantee. [Inference]
- Scope line: "This laptop is currently scoped to web-lightning-ui (WLU) work." Reads in order: rubrix `global/README.md`, brocard `MANIFEST.md`, brocard `CLAUDE.md`. [Sourced] P4-10 lines 11-15
- Core rules in global file: TL authority ("`rbaumgardner93` is the final word on WLU code standards", line 81); "Precedent first - newest accepted local example wins" (82); "No precedent -> propose 2+ options" (83); "Smallest fitting change" (84); "Read target file before edit" (86); testing query priority `getByRole`... `getByTestId` (159); evidence labels `[VV]`/`[NV]` (47); vault-write receipts (33-38). [Sourced] P4-10
- Global file imports `@RTK.md` (line 177) and tells Claude to read `~/.claude/contract-enforcement.md` and `~/.claude/quality-over-speed.md` (171, 175); both files exist. [Sourced] P4-10; `ls /Users/andre.richardson/.claude`
- rubrix `global/README.md`: rubrix = governance system "to keep the agent operating to Jackson's standard", 3 components: brocard (TL coding-standard knowledge), broker (skill applying brocard taste in WLU work), council (cross-model adversarial review); config layer: hooks (deterministic Stop/PreToolUse gates), rule bodies, skill registry. "For coding standard -> invoke the broker skill (it dispatches brocard)." [Sourced] P4-12 lines 13-44. Note: README says "Jackson"; the global CLAUDE.md also calls the user Jackson; the brief says Andre. Not reconciled. [Gap]
- brocard `MANIFEST.md`: brocard is a reference library, not a skill ("cod is the body, tl is the mind", lines 15-19, 99); broker skill is the only thing that acts on WLU; 13 growth rules (lines 111-144); amendment process §12 (373-398); out of scope: modifying code outside brocard (251-257). [Sourced] P4-13
- brocard `CLAUDE.md`: purpose "build a working mental model of rbaumgardner93's (the TL's) taste" (line 3); dispatch table routes by situation to `learned-patterns/`, `antipatterns/`, `thinking/`, `architecture/dependency-direction.md`, `workflow/pr-standards.md`, `workflow/git-lifecycle.md`, `failures/catalog.md`, `precedent/*` (lines 46-70); "Before writing any code in the board slice or any pv-grid / PVDS work" read the topic file then check antipatterns (121-126). [Sourced] P4-14
- Where brocard applies: WLU only (board slice, pv-grid, PVDS). It is not a repo file; it loads only because `~/.claude/CLAUDE.md` tells Claude to read it. [Inference] from P4-10:11-15 and P4-14:121-126.
- jackson-richards `CLAUDE.md` (project, in this workspace): read `HANDOFF.md` first (line 3); use `deep-learn` skill + `PROFILE.md` for teach/explain requests (7); label every claim [Sourced]/[Inference]/[Judgment]/[Unverified] (8-14); separate checker agent leaves receipt in `checks/` (17); "Fail closed" (18); terse style (23-27). These are learning-workspace rules, not coding standards. [Sourced] P4-11
- WLU `AGENTS.md`: `pnpm build/test/lint/typecheck`; type imports; tabs width 4; `.jest.{js,ts}` suffix; "No need to add clearMocks... set up globally in `./jest.shared.config.js`" (line 23); slice-based architecture; commit messages "Single line, no body" and "No `Co-Authored-By:` or other attribution trailers" (lines 35-36). [Sourced] P4-15
- sophie `CLAUDE.md`: service architecture, config merge order, testing notes, authorization; not coding-style rules. [Sourced] P4-17 (read lines 1-12 and ~45-106)
- Global hooks in `~/.claude/settings.json` (lines 71+): Stop/permission hooks incl. rubrix `stop-verify.sh`, `speak-style-gate.sh`. Hook file dir listing exists at `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/rubrix/hooks/`. [Sourced] P4-20; `ls`. Note `agentic/rubrix/` and `rubrix/` both exist under the vault; the CLAUDE.md paths and hook paths differ. [Sourced] `ls`; Fix: confirm which is canonical before moving anything.
- No `~/.claude/rules/` directory exists. [Sourced] `ls` error.

### Per-repo inventory (/Users/andre.richardson/Desktop/ajcode/pv-pros/)
| Repo | CLAUDE.md | AGENTS.md | .claude/ | docs/agents/ | Notes |
|---|---|---|---|---|---|
| core-board-service | not found | not found | not found | not found | has `.remember/`; no `docs/` at all |
| automation-service | not found | not found | not found | not found | no `docs/` |
| dovetail | not found | not found | not found | not found | `docs/` exists (CONTRIBUTING.md, README.md, ...), no `agents/` |
| sophie | /Users/andre.richardson/Desktop/ajcode/pv-pros/sophie/CLAUDE.md (tracked in git) | not found | not found | not found | no `docs/`; has `.remember/` |
| web-lightning-ui | /Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/CLAUDE.md (tracked; `@AGENTS.md`) | /Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/AGENTS.md (tracked) | /Users/andre.richardson/Desktop/ajcode/pv-pros/web-lightning-ui/.claude/ (settings.json, settings.local.json, launch.json, skills/{prompt-optimizer,agent-harness-construction}, worktrees/; untracked) | not found (`docs/` has navigation.md, pendo, surveygizmo) | worktrees under `.claude/worktrees/*` each hold their own AGENTS.md and `.claude` |

Method: `find <repo> -maxdepth 4 \( -name CLAUDE.md -o -name AGENTS.md -o -name CLAUDE.local.md -o -name .claude -o -path '*/docs/agents' \)` excluding node_modules/.git, plus `ls -d`, plus `git -C <repo> ls-files`. No reads were denied. `CLAUDE.local.md` not found anywhere under Desktop/ajcode or Documents (depth 4). [Sourced] shell output

### Inferences
- [Inference] Only WLU and sophie have team-visible agent docs; three repos have none, so any rule Andre wants there must come from user scope or `--add-dir`.
- [Judgment] Because brocard is WLU-specific yet sits in the global file, applying it in sophie/core-board-service/automation-service/dovetail would be wrong; scope it with a path-scoped user rule or move the read-order to a WLU-only location. Fix: decide with Andre.

### Gaps
- Contents of `~/.claude/contract-enforcement.md`, `quality-over-speed.md`, `skills/broker/SKILL.md`, brocard `workflow/pr-standards.md` (read only by grep) were not fully opened. Anything about them is [Unverified].
- Who "Jackson" is vs Andre: not established.

---

## (e) supermatt skills: own standards, and conflicts with brocard

### Takeaway
Yes, all four state process standards; `code-review` states the most (smell baseline, severity, quote-the-line). One concrete conflict with a repo rule (commit message body); several tensions with brocard are plausible but unverified because brocard testing rules were read only by grep.

### Cited Findings
- tdd: own standards: tests verify behavior through public interfaces (line 17); anti-patterns tautological (36), change-detector, horizontal slicing; rules of the loop (40-): red before green (42), green is the affected seam (43), one slice at a time, mutate before you finish (45), refactoring not part of the loop. Reads glossary via `docs/agents/domain.md` (line 11). [Sourced] P4-30
- code-review: three axes Standards/Spec/Adversarial, two readers each, uses `codex`/`claude` peer CLI (lines 13-19); needs `docs/agents/issue-tracker.md` (21); Standards sources are repo docs such as `CODING_STANDARDS.md`/`CONTRIBUTING.md` (47) and "A documented repo standard overrides the baseline" (49). Finding rules: P0-P3, quote `file:line`, "Skip: anything a linter, formatter, or type checker enforces". STANDARDS.md: Fowler smell baseline, refactor check, test check; line 5 "The repo overrides." [Sourced] P4-31, P4-32
- diagnosing-bugs: own process: tight red-capable loop, 3-5 ranked hypotheses shown to user (115, 123), regression test before fix (154), hands off to `tdd`; checklist line 188: "The regression test and the fix are committed, and the commit message states the hypothesis that turned out correct". Uses `docs/agents/domain.md` (15). [Sourced] P4-33
- pr: prescribes PR body template: Summary (diagram), Evidence (before/after), Merge danger (door, blast radius) (lines 12-33, 158-170). [Sourced] P4-34
- Conflict found (verified both sides): diagnosing-bugs:188 asks the commit message to state the hypothesis (implies body), while WLU `AGENTS.md:35` says "Single line, no body" and brocard `workflow/git-lifecycle.md:23` format is `[type]: [short description] (LK:[id]) (#PR)`. [Sourced] P4-33, P4-15, P4-21
- Deference is built in: code-review lets a documented repo standard win (P4-31:49; P4-32:5), so brocard (if treated as repo standard) would override the smell baseline. [Sourced]
- brocard testing rules seen by grep only: remove manual `jest.clearAllMocks` (pr-standards:109), "Test constraints directly" (117), "Mock the store, not the infrastructure" (105), mock `getFormattedMessage` to return the key (operational-rules:46-56). [Sourced] P4-22, P4-23 (line-level grep hits)

### Inferences
- [Inference] Potential tension, not verified: tdd "mutate before you finish" and "red before green" add steps brocard's research-flow/PR rules do not mention; tdd's "avoid mocking internal collaborators" vs brocard "mock `getFormattedMessage` to return the key" (operational-rules:46-56) may collide. tdd's `mocking.md` was not opened. Fix: open `<base>/tdd/mocking.md` and brocard `workflow/pr-standards.md` fully before ruling.
- [Inference] The `pr` template could differ from the Planview PR template used by the user-installed `prep-pull-review` skill (listed in this session's skills); not opened. [Unverified]
- [Inference] code-review and tdd need `docs/agents/*`; none of the five repos has it (inventory above), so the skills' glossary/tracker steps would fail or ask the user to run `/setup-supermatt-skills` (P4-31:21). That setup would write into repos, which is the thing to avoid.
- [Inference] Attribution: WLU AGENTS.md:36 forbids `Co-Authored-By`, while this session's harness reminder asks for one on commits. Which wins is untested; per P4-1 the repo file is just context. [Judgment] Follow the repo file in WLU.

### Gaps
- Unopened: code-review ADVERSARIAL.md/VALIDATOR.md/SCRATCH.md, tdd tests.md/mocking.md/characterization.md, diagnosing-bugs BUG-CLASSES.md.
- "tdd, code-review, diagnosing-bugs, pr" skill dir names verified to exist; the brief's path was correct.

---

## Brief items verified or corrected
- Skills base path: correct, exists. [Sourced]
- "five repos under pv-pros": all five exist and have `.git`. [Sourced]
- Brief mentions `docs/agents/` as a possible location: not found in any of the five repos.
- Hook paths in settings use `.../jackson-dev/rubrix/hooks/` while CLAUDE.md paths use `.../jackson-dev/agentic/rubrix/`: both directories exist; note drift.
- `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD`: real and documented (P4-1, P4-5).
