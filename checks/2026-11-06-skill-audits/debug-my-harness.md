# Audit: zernie/vigiles @ debug-my-harness (2026-11-06)

Status: UNCHECKED (no separate agent has re-read this; no receipt).
Labels: ˢʳᶜ = opened or run this session. ⁱⁿᶠ = my reading. Nothing installed. Only writes: this folder.
Raw files: `debug-my-harness/SKILL.md` (fetched from GitHub API, repo zernie/vigiles, path `skills/debug-my-harness/SKILL.md`, 57 lines). The repo tree lists only that one file in `skills/debug-my-harness/` ˢʳᶜ, so the skill ships one file.
Page: https://skills.sh/zernie/vigiles/debug-my-harness (saved scratch, not kept): install `npx skills add https://github.com/zernie/vigiles --skill debug-my-harness`; 1.5K installs; 15 stars; first seen Jul 2, 2026; audits "Gen Agent Trust Hub Pass, Socket Pass, Snyk Pass" ˢʳᶜ.

## 1. What it does, step by step
Frontmatter: `allowed-tools: Read, Glob, Grep`. Description: "Diagnose why an agent harness misbehaved by reading the local flight-recorder ledger (.vigiles/runs.jsonl) ..." ˢʳᶜ
- Step 1 "Read the ledger": reads `.vigiles/runs.jsonl`; "If it's absent or empty, say so ... Do NOT fabricate records."
- Step 2 "Answer the specific question, evidence-first": four question types -> skill fire counts / sibling description collision; hook `allow` vs `observe` mode; subagent `allowed: false`; eval trend.
- Step 3 "Recommend a fix": "Prefer promoting an ignored-but-decidable rule from prose to a deterministic gate".
- Step 4 "Offer the next step": hand off to `edit-spec`, `strengthen`, `test-harness` (three other vigiles skills).
Record kinds it expects: hook, agent, skill, eval, capability-diff.
Key dependency: the ledger is written by the vigiles package, not by the skill. src/observe.ts header: "The local, append-only ... ledger ... every instrument ... appends a typed record here ... Append is best-effort" ˢʳᶜ. With no vigiles installed the file never exists and the skill's only output is "nothing recorded" ⁱⁿᶠ (follows from Step 1).

## 2. What it installs or changes
- The skill itself: nothing; it is read-only (Read, Glob, Grep). Commit message 2026-08-05 says it was checked "only reads the local flight-recorder ledger" ˢʳᶜ.
- `npx skills add` copies the SKILL.md into the agent's skills folder ⁱⁿᶠ (not run).
- The useful part needs `npx vigiles init`, which per README "Adds `vigiles` to `devDependencies` and links its skills into your repo ... `.claude/skills/<name>` -> `node_modules/vigiles/skills/<name>`", adds CI, a typed spec, compiled hooks ˢʳᶜ (README lines 215, 239). That is a large change to a repo; the skill alone does not do it.

## 3. Safety
- Skill: no network, no writes, no auto-run (tools Read/Glob/Grep only) ˢʳᶜ. Has `description` that lets the model auto-invoke it (no `disable-model-invocation`) ˢʳᶜ.
- vigiles package: README and docs/safety.md: "no telemetry, no analytics ... vigiles ships no HTTP client ... no `fetch` in the shipped source"; `vigiles eval` drives your own `claude` CLI ˢʳᶜ (vendor's own claim; I did not grep the source for fetch ⁱⁿᶠ). docs/safety.md is marked "INTERNAL / WIP" ˢʳᶜ.
- Ledger contents: hook commands (`cmd`) and reasons are written to `.vigiles/runs.jsonl` (kind `hook` has `cmd`) ˢʳᶜ; local file, ignored via `ensureLocalFilesIgnored` ⁱⁿᶠ (name only read).

## 4. Fit for the findings (checks/2026-11-06-root-causes.md, read in full)
- Claude Code: yes. README: "Targets Claude Code and Codex out of the box" ˢʳᶜ.
- Rules not enforced (root 1): Step 3's idea matches the finding: turn prose rules into gates. But the skill diagnoses a vigiles ledger; Battery's hooks (check_commands_run.py on Stop) do not write that ledger ⁱⁿᶠ. No fit without adopting vigiles.
- Rules with no single home (root 2): no. The skill does not read CLAUDE.md/AGENTS.md/memory.
- Sessions colliding (root 3): no. Ledger has no session/owner field in the record kinds listed ˢʳᶜ.
- Open decisions not listed (root 4): no.
- Conflict with client rule: ledger `mode: observe` ("shadow, never blocks") is exactly what J/CLAUDE.md forbids ("Never pass it, warn only, or just observe") ˢʳᶜ. The skill recommends flipping observe to enforce, which agrees, but the product ships an observe mode.

## 5. Overlap with installed skills
Descriptions read: jx-audit-tree-shake ("Audits finished work before it is reported ... independent helpers ... trace what survives to a root cause") ˢʳᶜ; agentic-harness:harness-review ("Assess an existing agentic harness - read-only ... drift between the files and the CLAUDE.md record ... validate that skills trigger and agents wire up") ˢʳᶜ; harness-designing:hd-review ("Reviews harness health (full) or targets one layer/file") ˢʳᶜ; agent-protocols:debugging-and-error-recovery ("Root-cause debugging. Use when a test fails ...") ˢʳᶜ; sdlc-assist:sdlc-debugging (found on disk only in plugins/.trash; description "Localises the cause of a bug ... before the short spec is written") ˢʳᶜ; harness-architect:audit (no SKILL.md found on disk; only the three auditor agent descriptions, which audit harness config coherence, anti-patterns, permissions) ⁱⁿᶠ.
- harness-review / hd-review / harness-architect auditors audit harness files statically. debug-my-harness differs: it reads a runtime ledger. That runtime-evidence angle is not in any of them as far as their descriptions show ⁱⁿᶠ.
- Not a duplicate of the code-debugging skills (different subject: harness behavior).

## 6. Reputation, last commit, license
- zernie/vigiles: MIT (repo + package.json) ˢʳᶜ; owner type User; 15 stars; created 2026-03-27; 3 contributors; last commit 2026-11-02 (#415); latest release v41.1.0 (2026-11-02), v41.0.0 (2026-11-01) ˢʳᶜ. This SKILL.md last changed 2026-08-05 ˢʳᶜ. Very rapid versioning; commits co-authored by Claude ⁱⁿᶠ (commit text).
- Small, single-maintainer project; skill install count 1.5K per skills.sh ˢʳᶜ.

## 7. Verdict: ADAPT INTO BATTERY (idea only; do not install)
Reasons:
1. The skill is useless without the vigiles ledger (Step 1), and adopting vigiles means a whole new toolchain (devDependency, spec, CI, compiled hooks) in a repo that has its own hooks ˢʳᶜ.
2. It addresses none of findings 2, 3, 4, and only the diagnosis half of finding 1.
3. Worth taking: (a) an append-only ledger of every check decision (allow/deny, enforce/observe, rule, reason) so "was the rule enforced?" is answered from evidence; (b) Step 3's "promote a repeated violation from prose to a gate"; (c) "do NOT fabricate records" on an empty ledger. Battery could add this to check_commands_run.py as a log line ⁱⁿᶠ.
4. Do not adopt the `observe` mode.
Open risk: vendor safety claims (no network) are unverified by me. Fix: grep the shipped package for `fetch|http` before any future vigiles install.

## 5-line summary
1. 57-line read-only skill (Read/Glob/Grep); reads `.vigiles/runs.jsonl` and recommends promoting prose rules to hooks.
2. Needs the vigiles npm package to create the ledger; skill alone finds nothing.
3. Safe by tools; vendor says no network/telemetry (unverified by me).
4. Fits finding 1 only (diagnosis); nothing for homes, collisions, open lists.
5. MIT, 15 stars, last commit 2026-11-02. Verdict: ADAPT INTO BATTERY (ledger idea only).
