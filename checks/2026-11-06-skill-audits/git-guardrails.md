# Audit: mattpocock/skills @ git-guardrails-claude-code (2026-11-06)

Not installed. Raw files saved in `git-guardrails/`: `SKILL.md` (95 lines), `block-dangerous-git.sh` (25), `openai.yaml` (3), `repo.json`, `lastcommit.json`.
Source: https://raw.githubusercontent.com/mattpocock/skills/main/skills/misc/git-guardrails-claude-code/ (3 files shipped; list from GitHub tree API, saved tree removed after reading).
I did NOT run the script (the permission classifier denied executing downloaded code). Behavior below is from reading it, labeled as such.

## 1. What it does
Instruction-only skill that tells the agent to set up one PreToolUse hook (git-guardrails/SKILL.md:8). Steps: ask scope, project or global (SKILL.md:22-24); copy the script to `.claude/hooks/` or `~/.claude/hooks/` and chmod +x (:30-35); merge the hook into settings.json (:37-81); ask about pattern edits (:83-85); test with `echo '{"tool_input":{"command":"git push origin main"}}' | <script>`, expect exit 2 (:89-95).
Script (block-dangerous-git.sh:3-4) reads the hook JSON, extracts `.tool_input.command` with jq. Loops a fixed list (:6-16) and runs `grep -qE` of each pattern on the command (:19). On a match: stderr "BLOCKED ... The user has prevented you from doing this." and `exit 2` (:20-21). Otherwise `exit 0` (:25).

## 2. What it would install or change
- Copies `block-dangerous-git.sh` to `~/.claude/hooks/` (global) or `<project>/.claude/hooks/`.
- Adds ONE settings.json entry: event `PreToolUse`, matcher `Bash`, command `~/.claude/hooks/block-dangerous-git.sh` (SKILL.md:61-79). Merge, not overwrite (:81).
- Blocked (substring regex on the command): `git push`, `git reset --hard`, `git clean -fd`, `git clean -f`, `git branch -D`, `git checkout \.`, `git restore \.`, `push --force`, `reset --hard` (script :7-15).
- Allowed: everything else, including commit, add, rm, mv, switch, merge, rebase, tag, stash, config, worktree, gc, reflog expire, `git reset` without --hard, `git checkout <file/branch>`, `git restore <file>`.
- Your settings.json already has `hooks.PreToolUse` with matchers `AskUserQuestion` and `Write|Edit` (/Users/andre.richardson/.claude/settings.json); a `Bash` matcher would be a new entry in that array.

## 3. Safety
- Network calls: none in SKILL.md or the script (only cat, echo, jq, grep). Verified by reading all 25 lines.
- Deletes/rewrites: the script itself deletes nothing. The skill's steps write one file and edit settings.json (user-confirmed scope step).
- Automatic execution: the hook runs on every Bash tool call once installed.
- Fail-open risks (from reading, not run): (a) needs `jq`; if jq is missing, COMMAND is empty, nothing matches, exit 0, so every git command passes silently. (b) Not anchored: `git -C dir push`, `git  push` (two spaces), `git --no-pager push` do not match "git push". (c) `git clean -df` (flags reversed) does not match "git clean -f" or "git clean -fd" by reading. (d) False positives: any command containing the text "git push" (e.g. echo, commit message) is blocked. Unrun; suggest testing before trust.
- Anthropic docs check: hooks.md:784 (cited in /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/sources/claudecodehq-sweep/deep/list_ab.md) says a crashing hook lets the action proceed unless set to block. I did not re-open hooks.md this session: NOT ESTABLISHED here.

## 4. Fit with "Git writes wait for Jackson's yes"
Rule (battery-harness/AGENTS.md:55): commit, add, rm, mv, branch, switch, checkout, merge, rebase, reset, restore, tag, stash, config, worktree, gc, reflog expire, push all need his yes per command; read-only git needs none.
- Covered by this skill: push, reset --hard, branch -D, a few clean/checkout ./restore . forms (about 4 of 18 verbs, partially). 
- NOT covered: commit, add, rm, mv, switch, merge, rebase, tag, stash, config, worktree, gc, reflog expire, soft reset, file-level checkout/restore, branch create/rename. Gap is most of the rule.
- Wrong mechanism: it is a blocklist that hard-denies (exit 2). His rule is "ask, then proceed on yes". A hook returning a permission decision of "ask" would fit; this one denies with no path to yes except editing the script.
- stash gap: /Users/andre.richardson/.claude/settings.json allows `Bash(git stash *)` (allow list), so stash (including drop/pop/clear) runs with no prompt and is not blocked by this skill either. Guardrails would not close it. Fix needs removing that allow entry or an "ask" hook; both are settings changes for Jackson's yes.
- Also allowed there: `Bash(git remote *)`, `Bash(git ls-remote *)` (remote add/set-url/remove are writes under his rule).

## 5. Overlap with installed skills
- The skill is ALREADY on disk (4 synced plugin copies), e.g. /Users/andre.richardson/.claude/plugins/synced/5b5b8580-af83-41cd-8518-616b0baf2269_3cae0860-a21e-48c1-8f97-df33f58e8069/1f453c67-fcd8-42de-be6e-6e0c0da2b01d/skills/git-guardrails-claude-code/SKILL.md; listed at battery-harness/docs/specs/2026-11-03-skill-map-research/prep/installed-skills-2026-11-04.txt:411 and noted "Already have" at sources/claudecodehq-sweep/deep/list_ab.md:9. Whether the on-disk copy equals the GitHub version: NOT CHECKED (no diff run).
- Not in ~/.claude/skills (grep for the name found nothing there). No hook for it exists in settings.json (no Bash matcher).
- Related: hookify-guardrails (list_ab.md:5-12, verdict maybe), hook-development, `agent-protocols:git-workflow-and-versioning` (listed skill, not opened; NOT ESTABLISHED whether it guards).

## 6. Repo reputation (GitHub API, git-guardrails/repo.json, fetched 2026-11-06)
315,783 stars; MIT license; not archived; last push 2026-11-05T10:40:01Z; latest commit 2026-10-31. This skill's last change: 2026-08-19 (git-guardrails/lastcommit.json, sha 3216582).

## 7. Verdict: ADAPT INTO BATTERY (do not adopt as-is)
- Reasons: clean, no network, tiny, auditable (25 lines); but covers ~4 of 18 verbs in his rule, hard-denies instead of asking, fails open without jq, unanchored regex bypasses (-C, double space).
- Adaptation: reuse the pattern (PreToolUse, matcher Bash, read `.tool_input.command`) and write a Battery hook that parses the git subcommand, treats his 18 write verbs as "ask" (permissionDecision ask), allows read-only verbs, and fails closed/loud if jq or parse fails. Remove `Bash(git stash *)`, and review `git remote *`, from settings.json allow list (needs his yes). Test with real commands, including bypass forms.

## Summary
1. Reads stdin JSON, regex-blocks 9 patterns (push, reset --hard, clean -f, branch -D, checkout/restore .), exit 2; no network.
2. Installs one PreToolUse/Bash hook plus script in ~/.claude/hooks or project .claude/hooks.
3. Misses most of his 18-verb rule; deny-only, not ask; fails open without jq; unanchored.
4. `Bash(git stash *)` allow in settings.json stays a hole either way; already installed on disk, not wired.
5. MIT, 315,783 stars, active. Verdict: ADAPT INTO BATTERY.
