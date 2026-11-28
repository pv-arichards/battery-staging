# Audit: cursor/plugins @ principle-fix-root-causes (2026-11-06)

Status: UNCHECKED (no separate agent has re-read this; no receipt).
Labels: ˢʳᶜ = opened or run this session. ⁱⁿᶠ = my reading. Nothing installed. Only writes: this folder.
Raw files: `fix-root-causes/SKILL.md` (from `pstack/skills/principle-fix-root-causes/SKILL.md`, 21 lines) and `fix-root-causes/SKILL.claude-code-harness-copy.md` (from `harness/pstack/claude-code/skills/principle-fix-root-causes/SKILL.md`). `cmp` says the two are byte-identical ˢʳᶜ. The skill folder contains only SKILL.md (tree listing) ˢʳᶜ.
Page: https://skills.sh/cursor/plugins/principle-fix-root-causes: install `npx skills add https://github.com/cursor/plugins --skill principle-fix-root-causes`; 5.5K installs; repo 15.5K stars; first seen May 24, 2026; audits Gen Agent Trust Hub Pass, Socket Pass, Snyk Pass ˢʳᶜ.

## 1. What it does, step by step
Pure instructions, no commands. Frontmatter: description "Apply when debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate."; `disable-model-invocation: true` (only runs when the user invokes it) ˢʳᶜ. Body "Pattern" list, quoted:
- "Reproduce first."
- "Ask 'why' at each step until the answer is a wrong decision in the code, not a consequence of an earlier one."
- "When stuck, instrument. Read the actual error and the actual state. Do not guess."
- legitimacy test: if the state may legitimately occur, handle it where it broke; "If the state should never exist, a check where it broke hides the bug. Find what produced the state."
- "When something fails only after a restart, suspect persisted state first: config files, caches, lock files, serialized state."
- "Check for the pattern, not just the instance. Find every place with the same fault and fix them all."
- "If a workaround needs a paragraph-long comment to justify it, the code is wrong."
- "If the deciding fact took a deep dig to find, propose the cheap, always-on signal that would have shown it at first look."

## 2. What it installs or changes
Nothing beyond copying SKILL.md ⁱⁿᶠ (not run). It is one of the "principles" in the pstack plugin (v0.15.36, MIT) which is normally installed as a whole (`/plugin install pstack@cursor-plugins`); pstack's `/setup-pstack` writes `~/.claude/rules/pstack-models.md` ˢʳᶜ (pstack README). Installing only this skill avoids that.

## 3. Safety
No `allowed-tools` line, so it inherits tools when invoked ˢʳᶜ; but the text contains no commands, no network, no writes, no auto-run, and `disable-model-invocation: true` stops auto-invocation ˢʳᶜ. Nothing to exfiltrate.

## 4. Fit for the findings (checks/2026-11-06-root-causes.md, read in full)
- Cursor or Claude Code: authored for Cursor's pstack, but the content has no Cursor-specific feature. Cursor's own repo ships a Claude Code copy: `harness/pstack/claude-code/skills/principle-fix-root-causes`, identical bytes, plus a `claude-code/plugin.json` and the README says "in claude code: /plugin marketplace add cursor/plugins" ˢʳᶜ. So the content transfers unchanged.
- Rules not enforced (root 1): no. It is itself prose that the model may skip; the client's findings cite Anthropic that prose is "context, not enforced configuration" (root-causes.md section b) ˢʳᶜ. Last bullet ("propose the cheap, always-on signal") does point toward checks/hooks ⁱⁿᶠ.
- No single home (root 2): no.
- Sessions colliding (root 3): partial idea only: "persisted state first: config files, caches, lock files" is a relevant debugging hint for stale-state problems ⁱⁿᶠ; no mechanism.
- Open decisions not listed (root 4): no.
- Method match: the client's root-cause document asks "why" per symptom down to a root and "fix that removes the cause"; this skill states that method in 8 lines ⁱⁿᶠ. Useful as the stated standard for the root-cause work, not as a fix for any root.
- Fit with client rules: "Do not guess" agrees with global NEVER GUESS ˢʳᶜ.

## 5. Overlap with installed skills
- agent-protocols:debugging-and-error-recovery (196 lines on disk): description "Root-cause debugging ... goes red on the failure before theorising, ranks falsifiable hypotheses, and ends with a regression test." Its text includes "Fix the root cause, not the symptom" (line 147) and checklist "Fix addresses the root cause, not just symptoms" (line 181) ˢʳᶜ. I grepped it for "legitimate", "same fault", "every place", "always-on", "persisted", "swallow" and found none ˢʳᶜ, so three of this skill's ideas are not stated there: the legitimate-state test for guards, fix-every-instance, and propose-an-always-on-signal.
- sdlc-assist:sdlc-debugging: "Localises the cause of a bug ... Four steps with exit criteria (reproduce, localise, explain, hand off)" (on disk only in plugins/.trash) ˢʳᶜ; I did not grep it for the same terms.
- jx-audit-tree-shake: "trace what survives to a root cause" (audit of finished work), different trigger ˢʳᶜ. harness-review / hd-review / harness-architect: static harness reviews; no overlap in method ⁱⁿᶠ.

## 6. Reputation, last commit, license
- cursor/plugins: owned by org `cursor`; 15,532 stars; repo created 2026-01-23; pushed 2026-11-05 (merge of "Add Tesla plugin") ˢʳᶜ. This SKILL.md last changed 2026-10-15 (#633, "restate four overspecified principles as reasoning, not rules"; author poteto / Lauren Tan) ˢʳᶜ.
- License: GitHub API reports none at repo level (HTTP 404 on /license) ˢʳᶜ. `pstack/LICENSE` is MIT, "Copyright (c) 2026 Lauren Tan", and `pstack/plugin.json` says `"license": "MIT"` ˢʳᶜ. So the skill's license is MIT through the pstack folder; the repo as a whole is not uniformly licensed ⁱⁿᶠ.

## 7. Verdict: ADAPT INTO BATTERY
Reasons:
1. Safe, tiny, MIT (via pstack), authored for Claude Code compatibility in the vendor's own repo ˢʳᶜ.
2. Mostly duplicates debugging-and-error-recovery, so a straight install adds little ˢʳᶜ.
3. Three ideas are new relative to that skill (legitimate-state test for guards, fix every instance, propose the always-on signal) ˢʳᶜ; these are worth folding into Battery's own root-cause wording. They also match the client's fix pattern ("remove the cause, not the symptom").
4. It will not fix any of the four roots by itself: it is prose, which the client's own findings say is skipped. Pair with a check if it becomes a rule.
Risk: copying the text means keeping MIT notice (Lauren Tan) ⁱⁿᶠ. Fix: keep an attribution line in Battery's version.

## 5-line summary
1. 21-line prose-only skill: reproduce, ask why, test if the bad state is legitimate, fix every instance, add an always-on signal.
2. Not Cursor-specific: the vendor ships a byte-identical Claude Code copy; content transfers.
3. No tools, network, writes or auto-run (`disable-model-invocation: true`).
4. Overlaps debugging-and-error-recovery; three ideas are new there; fixes none of the four roots by itself.
5. MIT via pstack (repo has no top-level license), 15.5K stars, last commit 2026-11-05. Verdict: ADAPT INTO BATTERY.
