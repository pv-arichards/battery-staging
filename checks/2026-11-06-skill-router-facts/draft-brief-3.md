# Drafting brief: skill router spec.md and plan.md, DRAFT 3 (the last allowed; rewrite both whole)

J = /Users/andre.richardson/Documents/jackson-richards
B = J/pv-arichards/battery-harness
OUT = B/docs/specs/2026-11-06-skill-router/
F = J/checks/2026-11-06-skill-router-facts/
R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md (the record; it stays here by his answer "Nothing yet", so cite that answer where the plan departs from the workspace rule)

Draft 2 failed round 2 with 62 blocking items. This is the last draft. If it fails, we stop and tell Jackson. Rewrite both files whole.

## Read in full before writing
1. R from line 200 to the END. Every answer from 2026-11-06 is binding; the list below summarizes them and R wins any difference.
2. B/AGENTS.md in full. It has new rules at the end:
   - a rule is a requirement;
   - Anthropic's advice wins, with his approval;
   - everything lives in the workspace;
   - rubrix is retired;
   - small pieces;
   - every number needs a source;
   - no guess without a reason it could not be sourced.
   Cite rules by heading AND line, and re-check the line numbers. Another session also edits this file.
3. All nine round-2 receipts, J/checks/2026-11-06-skill-router-review-r2-*.md, and the nine round-1 receipts, J/checks/2026-11-06-skill-router-review-r1-*.md. Every finding is either fixed or listed as not applicable, with the reason, in F/draft3-selfcheck/findings-map.md.
4. OUT/review-checklist.md, OUT/spec.md and OUT/plan.md (draft 2, to be replaced). Also B/docs/intent/skill-router.md.
5. The facts:
   - F/env.md, battery.md, docs.md, earlier-work.md, probe-logging.md, prototype.md;
   - F/unlock-research/anthropic.md (the M2 table gives the correct fail-closed rule);
   - F/router-proto-attack-r2-copy/ (the round-2 attacks).
6. The CURRENT ~/.claude/settings.json (read-only). The rubrix hooks were removed today. Two Stop hooks remain; one of them, check_commands_run.py, can block a reply.
7. Skills, read in full:
   - sdlc-assist planning-and-task-breakdown: "/Users/andre.richardson/Library/Application Support/Claude/local-agent-mode-sessions/3cae0860-a21e-48c1-8f97-df33f58e8069/5b5b8580-af83-41cd-8518-616b0baf2269/rpm/plugin_015Jd5L2zjednqzPtpNHDtGL/skills/planning-and-task-breakdown/SKILL.md";
   - research-spike-and-poc (find it);
   - spec-driven-development: ".../plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/spec-driven-development/SKILL.md";
   - bat-incremental-implementation: B/.claude/skills/bat-incremental-implementation/SKILL.md.

## His decisions since draft 2 (quote each from R exactly)
- **Add-on helpers: "Both".** Add-on helpers that can't call skills are refused, and he is told which helper got stuck. Work moves to Battery and built-in helpers, and the refusal names the helper to use instead. This needs a mechanism and a failing test. How he is told must be a channel that reaches HIM: a deny reason goes to Claude, not to him (F/docs.md:30). Make the channel a Piece 0 item. Note that claude-code-guide and statusline-setup may lack the Skill tool, so never name those as the helper to use.
- **Tamper: "Anthropic's way + log".** Claude Code's built-in permission deny rules lock the router's files: scripts, notebook folder, settings files, tools/skill_map.json, and anything that can switch hooks off, such as disableAllHooks in any settings file. Keep the session-log confirmation. Piece 0 tests the deny rules against all 9 bypass tricks in the r2 G receipt, and each trick becomes a failing test. Writing the deny rules into settings is a settings change that needs his yes, so give it its own step.
- **Helper skills: "Anthropic's way".**
  - Each Battery helper lists its skills in its start-up `skills:` field (sub-agents.md:300). The router counts them once the HELPER'S OWN log shows they arrived. That log is the separate file `~/.claude/projects/<project>/<session>/subagents/agent-<id>.jsonl`, not the main log (sub-agents.md:1154; r2 C and G receipts).
  - The Skill tool is added only where a helper needs mid-task calls.
- **Helper skill lists: "A list per helper".** I draft one table: 11 rows, each helper's skills from its job, with the always-use skills that fit. He edits and approves it, and the helper-file edits follow the approved table. Make it a task with his review as the gate.
- **Extra locks: "Lock the 7 skills".** Deny rules cover the 7 always-use skills' files. There is no per-edit yes for helper files.
- **Plan job: "Add both".** The "write a plan" job requires the 7 always-use skills plus jx-prompt-refining and karpathy-guidelines, plus the prep-files lock.
- **Prep files: "Newest layout".** The review checklist sits beside plan.md in a B/docs/specs/<date>-<name>/ folder. The rulings sheet and the command results sit in J/checks/<date>-<name>-facts/. The router checks both places. Name the exact file names the check looks for. These are picks of mine: mark them (mine) and list them as a question.
- **Notebook: "Workspace, later".**
  - Now: ~/.claude/skill-router/sessions/<chat ID>.json, one per chat, covering its helpers by helper ID, locked by deny rules. Notebooks older than a set age are wiped at session start; the age is mine, listed as a question.
  - Later: it moves into the workspace once pv-agent-init exists.
- **Undo: "Only you".** He edits or removes the router in his own terminal. Before install, I write the exact steps, a copy of the old settings, and one script he runs.
- **Auto mode: "Yes, those runs only".** Auto mode is used only for the practice runs that test the hand-back and the other always-allowed tools, in the practice folder, with the router lock on.
- **Workflow helper: "Yes, one helper".** One small workflow-started helper in the practice folder, on Sonnet low.
- **"No clock", and "Nothing should be guessed ... without a justification as to why you could not source it."** The practice test has no time limit and ends when every item has a pass, pivot or stop answer. Drop every unsourced number: time estimates, run counts, sizes and limits. Each number left must carry a source, or a reason it can't be sourced plus ⁱⁿᶠ. Turn limits for runs are picks of mine; list them as a question, with the reason they can't be sourced.
- **Paths: "Keep full paths".** His user name in full paths is fine.
- **Workspace: "Nothing yet".** The record and the practice folder stay where they are. Cite this answer. All practice evidence is still copied into F before the end of each task, so nothing needed lives only in a temp folder.
- **H1 (what counts as a new task) stays held** until after the practice test.
- **The reply-end Anthropic clash** (Stop can't fail closed vs "Never let it through") is Later, together with proof of every step.

## Design fixes the receipts require (round-2 G and C, at least)
- Log confirmation must tie together the skill name, success, the agent (main chat or helper ID), and "after the last reset". One real call must not unlock 7 skills.
- The always-allowed list must include the page tool (Artifact) and the file-send tool (SendUserFile). Take the exact names of the "tools that reach him" from what a Piece 0 run actually offers, plus this session's names.
- G-1 vs the not-found rule: a required list that comes out empty because of a parse or argument failure is refused. A required skill that can't be found on disk is NOT a lock; he is told at the top of the reply (R:264). Test both.
- G-2: mark a helper by whether agent_id is present, never by agent_type alone. agent_type also appears for --agent and background main chats (hooks.md:746). Test both.
- Crash tests for EVERY script: recorder, reset, start-up credit, prompt-time check and before-action check. That means crash, timeout, bad output, missing script, missing file and killed process. Where a failure can't block, because onFailure has no effect on that event, the next before-action check must treat the missing record as "not called", and the reason it gives must say so.
- Rewrite section 5 (his existing checks) from the CURRENT settings, including that check_commands_run.py shares the send-back limit. Drop H3 and H7, which are answered.
- Practice runs also write session logs under ~/.claude/projects/. State that in Piece 0's footprint.
- U3 must split the cases the docs say block from the cases they say pass (hooks.md:941-947).

## Shape
- Follow the "Small pieces" rule:
  - one task = one small change or one practice item (U), one file where possible, a test that fails first, and one check command;
  - no "and" in task titles;
  - functions of at most 40 lines;
  - one file per review run.
  The checks per task must be concrete commands that were run, or marked "(runs after task N creates it)".
- The judge script is tested on a known-good and a known-bad fixture per item. NOT ESTABLISHED never counts as a pass.
- "Test unchanged" checks use a hash taken by a different owner before the builder starts, not cmp of copies the builder can edit.
- Plain words everywhere, his rule "non tech lang only". Every technical word is explained in the same sentence or in the Words list.
- Questions section: only real open decisions. Each is a short multiple-choice question with sourced options. Mark every pick of mine "(mine)" and keep the number of picks small. Use names, not codes: write "new-task question", not "H1".
- Roadmap: every step through to "first build running live in real sessions", in order. Each later step is one line naming what it waits on. Jackson's checkpoints sit between pieces.

## Self-check (fix the script first)
- Copy F/draft2-selfcheck/s1_s7_check.py to F/draft3-selfcheck/ and fix it until it catches all six faults the r2 F reviewer planted:
  - a wrong Needs entry;
  - a Needs loop;
  - a Check replaced by `true` plus the marker;
  - an unlisted (mine) pick;
  - a garbage Size;
  - an unsourced number.
  Add a mutation test for each fault, run them, and save the output.
- Then run the script on the draft until it exits 0, and save the output.

## Limits
- Write only OUT/spec.md, OUT/plan.md and files inside F/draft3-selfcheck/.
- No git, no settings changes, no live claude practice runs; read-only commands only.
- Do NOT use any outside service (no reasoning-services, devils-advocate, Glean or web tools) to red-team. Use the jx-logic-red-teaming-ideas skill's own steps locally, or skip it and say so.
- Return: paths, line counts, self-check results, mutation results, and the findings map.
