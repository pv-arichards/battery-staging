# Check receipt: five skill audits (2026-11-06)

Checker: separate helper, read-only. Reports checked one at a time against the saved raw files in `checks/2026-11-06-skill-audits/<name>/`. Mac claims checked read-only (grep, find, diff). No downloaded script was run. Some GitHub facts were re-fetched with read-only GET requests (API and raw files) because the reports saved no copy; those are marked "refetched".

Severity: BLOCKING = a false or unsupported statement the verdict or Jackson's later action could rest on. MINOR = wrong detail, conclusion unaffected.

## 1. git-guardrails.md  -> FAIL (1 blocking correction; verdict itself holds)

Confirmed against raw files: all SKILL.md line refs (8, 22-24, 30-35, 37-81, 83-85, 89-95), all script line refs (3-4, 6-16, 19, 20-21, 25), the 9 patterns, no network, exit 2, `git clean -df` and `git -C dir push` and `git  push` bypass reasoning (regex `git push` is a plain substring), jq-missing fail-open reasoning. repo.json: 315,783 stars, MIT, not archived, pushed 2026-11-05T10:40:01Z. lastcommit.json: sha 3216582, 2026-08-19. AGENTS.md:55 text and the 18 verbs (counted: 18). `~/.claude/settings.json` allows `Bash(git remote *)`, `Bash(git stash *)`, `Bash(git ls-remote *)` (lines 30, 32, 40). No Bash matcher in any hook there. 4 synced plugin copies exist (find). installed-skills line 411 and list_ab.md:9 match.

Findings:
1. BLOCKING. Section 2 says settings.json "already has hooks.PreToolUse with matchers AskUserQuestion and Write|Edit". False. PreToolUse has one entry, matcher `AskUserQuestion` (settings.json:103). `Write|Edit` appears in no settings file (grep of `~/.claude/settings.json`, project `.claude/settings.local.json`, battery-harness `.claude`). Fix: delete "and Write|Edit".
2. MINOR. Section 3 last bullet and section 5 say hooks.md:784 "NOT ESTABLISHED". It is establishable: `hooks-build/research/source/hooks.md:784` reads "Non-blocking error: your hook exits with any other code, or fails ... The action goes ahead, except for hooks whose failure blocks the action". Fix: cite it; this strengthens the fail-open point.
3. MINOR. Section 5 says on-disk copy vs GitHub "NOT CHECKED". Checked: scripts/block-dangerous-git.sh is identical; SKILL.md differs only in line 81 punctuation and an extra trailing "What comes next" section (suggests `/setup-pre-commit`) in the on-disk copy. Fix: state that.
4. MINOR. Section 4 "about 4 of 18 verbs": the patterns touch push, reset, branch, checkout, restore = 5 of the 18 (all partial). Fix: say 5, partially.
5. MINOR. Section 6 "latest commit 2026-10-31": neither repo.json nor lastcommit.json holds that date (grep). repo.json has pushed_at 2026-11-05. Fix: drop it or cite a source.

Verdict ADAPT INTO BATTERY follows from the evidence (clean and tiny, but covers few verbs, deny-only, fails open, unanchored).

## 2. automation-recommender.md  -> PASS

Confirmed: SKILL.md byte-identical to installed copy (diff, also references/ identical). Quotes and lines: read-only statement (line 11), web search (line 17), `Bash(git commit:*)` (line 286), `tools: Read, Glob, Grep, Bash` (line 4). tree.json lists exactly SKILL.md, 5 references, plugin.json, LICENSE, README, one PNG. commits.json: fc49e681 2026-05-28 and aecd4c85 2026-02-20 as stated. installed_plugins.json:140 lists `claude-code-setup@claude-plugins-official` v1.0.0, user, installed 2026-04-28. settings.json `enabledPlugins` (lines 147-151) has frontend-design, figma, reasoning-services only. Skill absent from this session's skill list. Cache install dir exists. memory.md:24 and best-practices.md:294 quotes exact. AGENTS.md is 115 lines. REJECT-as-root-fix follows (it prints suggestions only).

Findings:
1. MINOR. Section 4 says no file mentions enforcement; `references/hooks-patterns.md:3` says hooks "are ideal for enforcement and automation". The claim is about deny rules, exit 2, managed settings and rule conversion, which are absent; only the generic word appears. Fix: reword to "no deny rules, managed settings, exit 2 or rule-to-hook conversion".
2. MINOR. Verdict heading is hybrid ("REJECT ... (Optionally ADAPT)"). Fix: pick one label for the record; the body supports REJECT with a design idea noted.

## 3. claude-md-trimmer.md  -> FAIL (1 blocking unsupported citation; verdict itself holds)

Confirmed: SKILL.md lines 3-9, 20, 25, 28, 38, 39, 127, 135-158, 160-171, 173, 191 (no dry-run), 195 ("原样移动，禁止压缩"), 216 (symlink refusal), 324 (@import), 385 (soften emphasis), 399/448 (anti-pattern 6). Scripts: `write_bytes` on source (sink_sections.py:178), `'ab'` append (:164), backups `.bak.presink.<ts>` and `.bak.<ts>` (:149, :152), min snippet 200 (:82-83), "compressed replacement" (:34), symlink abort (:134-141), rollback (:194). Imports are stdlib only; no network calls (grep); tests use subprocess on own scripts; all four py files parse. LICENSE MIT 2025 daymade. McMillan arXiv 2605.10039 row exists (principles:39). memory.md:88 quote exact; `/doctor prompt-audit` at memory.md:94-98 ("nothing in your files changes until you ask"). claude-md-improver cache copy: 6028 bytes, tools include Edit, scoring /100, approval then Edit (lines 11, 68, 74, 138). Cowork copy path exists. `~/.claude/rules` does not exist (so "Battery rules are symlinked into ~/.claude" is not testable at that path; see 4).

Findings:
1. BLOCKING. Final "Unchecked" line: "`/doctor prompt-audit` ... needs Claude Code v2.1.283 or later per memory.md:92-98". No version appears in memory.md:92-98, and "283" appears nowhere in memory.md (grep). Fix: remove the version claim. Also, the installed CLI is `2.1.316` (`claude --version`), so the "version not checked" gap can be closed: the feature is documented in the bundled docs and the install is recent.
2. MINOR. Section (2) cites "SKILL.md:255" for "已被用户或现行权威推翻的旧规则". The sentence is line 254. Fix: 254.
3. MINOR. Section (4) uses the McMillan result as "disagrees with Anthropic" but omits the table's own limit: the test used a trivial annotation rule and "does not prove conditional authorization rules are unaffected" (principles:39). Fix: add that caveat; it weakens the disagreement.
4. MINOR. Section (3) "Battery's rules are symlinked into ~/.claude" was not re-verified (`~/.claude/rules` absent; the skills link is a separate mechanism per AGENTS.md:71). Fix: mark ⁱⁿᶠ or cite the link.
5. NOT CHECKED (no saved copy, not refetched): GitHub stats (1,517 stars, 232 forks), commit dates 2026-10-09 / 2026-09-24, version 1.2.0 to 1.2.1. Fix: save the API JSON beside the other raw files.

Verdict ADAPT INTO BATTERY follows (verbatim move and byte check are strong; compressed L1 restatement, emphasis softening, retire-by-authority and Chinese text conflict with Jackson's rules).

## 4. debug-my-harness.md  -> PASS (minor fixes)

Confirmed: saved SKILL.md is 57 lines; frontmatter `allowed-tools: Read, Glob, Grep`; description, four question types, five record kinds, Step 3 quote, "Do NOT fabricate" all exact. Refetched from zernie/vigiles: 15 stars, MIT, created 2026-03-27, pushed 2026-11-02, releases v41.1.0 (2026-11-02), v41.0.0 (2026-11-01); `skills/debug-my-harness/` holds only SKILL.md; SKILL.md last change 2026-08-05 with message "only reads the local flight-recorder ledger"; README:215 (`init ... adds CI`), :239 (devDependencies and symlinks `.claude/skills/<name>`), :244 ("Targets Claude Code and Codex"); safety.md:3 "INTERNAL / WIP", :29-33 no telemetry / no `fetch`; observe.ts "Append is best-effort", `cmd` field. Local: `checks/2026-11-06-root-causes.md` exists and its four roots match the mapping used; `check_commands_run.py` exists and is wired as a Stop command at `~/.claude/settings.json:85`. The client rule "Never pass it, warn only, or just observe" is in the project CLAUDE.md.

Findings:
1. MINOR. Section 1 quotes observe.ts as "The local, append-only ... ledger". The header says "The local, agent-readable "flight recorder" ledger". "append-only" is in SKILL.md:7, not the header. Fix: change the quote.
2. MINOR. skills.sh figures (1.5K installs, audit passes, first seen Jul 2) are unverifiable: page "not kept". Last-commit "#415" not checked. Fix: save the page text or mark ⁱⁿᶠ.
3. MINOR. Section 4 "the skill does not read CLAUDE.md" is accurate (Read/Glob/Grep on the ledger only), fine. Section 3 labels vendor no-network claim as unverified: correct and honest. Fix suggested by the report (grep package for fetch|http) stands.

Verdict ADAPT INTO BATTERY (idea only) follows: skill is inert without the vigiles ledger.

## 5. fix-root-causes.md  -> PASS (minor fixes)

Confirmed: both saved SKILL.md files identical (diff); refetched the vendor's `harness/pstack/claude-code/...` copy and `cmp` matches the saved file. All eight quoted bullets match SKILL.md lines 14-21; frontmatter `disable-model-invocation: true`, no allowed-tools. Refetched: cursor/plugins 15,532 stars, created 2026-01-23, pushed 2026-11-05, owner cursor, `/license` HTTP 404 and license null; `pstack/LICENSE` MIT, "Copyright (c) 2026 Lauren Tan"; `pstack/plugin.json` "license": "MIT"; SKILL last commit 2026-10-15 (#633, author lauren/poteto); README line 24 `/plugin marketplace add cursor/plugins`, line 30 `/pstack:setup-pstack` writes `~/.claude/rules/pstack-models.md`; folder contains only SKILL.md. Local: debugging-and-error-recovery is 196 lines, description and lines 147/181 quotes exact; the greps for legitimate, same fault, persisted, always-on find none.

Findings:
1. MINOR. Section 5 and verdict reason 3 say "fix every instance" is not stated in debugging-and-error-recovery. Line 147-149 says "Before editing a shared function, grep every caller: one fix in the shared code beats a patch at each call site". That is a related (not identical) idea. Fix: say "legitimate-state test and always-on signal are new; fix-every-instance is only partly covered (callers of a shared function, not same-fault sites)".
2. MINOR. skills.sh figures (5.5K installs, audits) not kept; unverifiable. Fix: save the text or mark ⁱⁿᶠ.
3. MINOR. Report status line says "UNCHECKED"; this receipt is the check. Fix: update the status line to point here once findings are applied.

Verdict ADAPT INTO BATTERY follows (safe, tiny, MIT via pstack, mostly overlaps an installed skill, two ideas new).

## Summary

| Report | Verdict | Blocking |
|---|---|---|
| git-guardrails | FAIL (fixable) | settings.json "Write\|Edit" matcher claim is false |
| automation-recommender | PASS | none |
| claude-md-trimmer | FAIL (fixable) | "v2.1.283 per memory.md:92-98" is not in the file |
| debug-my-harness | PASS | none |
| fix-root-causes | PASS | none |

All five ADOPT / ADAPT / REJECT verdicts follow from their evidence once the two corrections are made. Nothing was installed or run.
