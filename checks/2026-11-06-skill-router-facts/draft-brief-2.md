# Drafting brief: skill router spec.md and plan.md, DRAFT 2 (rewrite whole)

J = /Users/andre.richardson/Documents/jackson-richards
B = J/pv-arichards/battery-harness
OUT = B/docs/specs/2026-11-06-skill-router/
F = J/checks/2026-11-06-skill-router-facts/
R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md

Draft 1 failed round 1 with 42 blocking items. This is draft 2 of the 3 allowed. Rewrite both files WHOLE. Do not patch draft 1.

## Read in full before writing
1. R from line 200 to the end. Every answer from 2026-11-06 changes the scope:
   - "Name it + basic lock"
   - "Yes, catch it now"
   - "tools/skill_map.json"
   - tampering "Both"
   - helpers "Give them the tool"
   - "Never let it through"
   - "Practice folder first"
   - Unlock deferred: "get the skill router functional for agent use. then we can revisit enforcement after"
   - the Anthropic rule at R:301
   - "non tech lang only"
2. B/docs/intent/skill-router.md.
3. All nine round-1 receipts: J/checks/2026-11-06-skill-router-review-r1-*.md. Every blocking and minor finding must be fixed or explicitly listed as not applicable, with the reason.
4. OUT/review-checklist.md, which is the judge. Run S1-S7 on your draft by script before returning, and save the script and its output in F/draft2-selfcheck/.
5. F/env.md, battery.md, docs.md, earlier-work.md, probe-logging.md, prototype.md, and the attack receipt J/checks/2026-11-06-skill-router-review-r1-G-proto.md.
6. F/unlock-research/anthropic.md and wider.md. These are context for LATER pieces only. Sections 0.3 and M2 there give the correct fail-closed rule:
   - onFailure "block" works on every event except Stop, SubagentStop, TaskCompleted, TeammateIdle and async hooks;
   - it does what exit 2 does on that event.
7. Precedent: B/docs/specs/2026-11-05-copilot-wrapper/plan.md. Skills, read in full:
   - sdlc-assist planning-and-task-breakdown: `find "/Users/andre.richardson/Library/Application Support/Claude" -name SKILL.md -path '*planning-and-task-breakdown*'`, using the one under plugin_015Jd5L2zjednqzPtpNHDtGL;
   - agent-protocols research-spike-and-poc;
   - agent-protocols spec-driven-development.

## Scope of the FIRST BUILD (his decisions; do not widen or narrow)
- **Tell:** on every turn (Q11), a prompt-time check names the fitting skills.
  - Order: the map file B/tools/skill_map.json first, then skill descriptions (Q2).
  - A map miss is flagged to him so a route can be added.
  - First slice (Q14): his 7 always-use skills on every turn, plus the "write a plan" job.
- **Basic lock** (Q1 "Both"): every action is refused until the named skills are called.
  - Always allowed (Q6): the skill tool, the tools that reach him (question box, plan approval, pages, file sends), the tool loader, and the helper hand-back.
  - No retry limit (Q7).
  - A fresh call is required when a skill is missing and again on each new task (Q8). Session start resets on startup, resume, clear and compact. What counts as a "new task" is still OPEN (held for after the practice test).
  - A typed /skill must be recorded too: it fires UserPromptSubmit and UserPromptExpansion, not the skill tool's before-action check (F/probe-logging.md).
- **Tampering "Both":**
  - Refuse writes and shell commands that touch the router's notebook, scripts or settings files.
  - Confirm each skill call in the session's own log before unlocking, and lock that log too.
  - ConfigChange only stops a settings edit applying to the running session; it does not undo the file (anthropic.md M15).
- **Helpers "Give them the tool":**
  - Add the Skill tool to each Battery helper file in B/.claude/agents/, one file per task, each tested.
  - At helper start, the router names the skill to the helper (SubagentStart additionalContext, hooks.md:2568).
  - Each helper makes its own call (Q8).
  - Helpers that are not Battery's (built-in or add-on) have no settled answer. List this as an OPEN question with sourced facts (review C-plan, C-B4).
- **Plan-prep catch "Yes, catch it now":** writing a plan stays locked until the prep files exist: the answered-rulings sheet, command results and review checklist (R:89).
- **Fail closed everywhere** with onFailure "block" where it works. The ONLY no-block case is a skill that can't be found: tell him at the top of the reply (R:264).

## NOT in the first build (one line each, under "Later")
- Proof of every step (Q9, Q10).
- The reply-end check and its Sonnet checker (Q15).
- The send-back limit raise ("Never let it through").
- The Anthropic clash on the reply-end check: Stop can't fail closed. This goes to him for approval later under R:301.
- The Unlock design: his 3 pinned options plus the research designs.
- With/without tests (Q9).

## Shape (fixes for round-1 findings)
- **Plain words** everywhere. Explain each technical word in the same sentence at first use, or avoid it. His rule: "non tech lang only".
- **Every command named** must have been run, read-only or in a scratch folder, with its output saved in F/draft2-selfcheck/. Otherwise mark it "runs after task N creates it".
- **Piece 0 (practice test)** is written in full:
  - charter: question, success criteria, overall PROCEED/PIVOT/STOP rule, non-goals, timebox marked (mine);
  - tasks of at most about 5 files each, each with owner (model and effort), acceptance, a concrete verification command, dependencies, files and size;
  - risky items first;
  - the result-judging script is itself tested on known-good and known-bad fixture logs, and "NOT ESTABLISHED" never counts as a pass;
  - receipt checks grep a PASS line and a zero-blocking line.
- **What Piece 0 must settle** for the first build only:
  - the plugin-prefixed skill-name form;
  - what the agent sees on a refusal, and whether it then calls the skill;
  - onFailure "block" on the prompt-time check and on the before-action check (crash, timeout, bad output, missing script, killed process);
  - the always-allowed list, including whether the helper hand-back exists outside auto mode (tools-reference.md:53);
  - two actions at once (race);
  - session-start sources;
  - helper start-up naming via SubagentStart;
  - typed /skill recording;
  - session-log confirmation of a skill call;
  - the tamper locks;
  - the prototype attack cases G-1 (empty required list), G-2 (missing agent id) and G-3 (forged line) as failing tests.
- **Roadmap:** every step to "first build running live in real sessions", in order. Each later step is one line naming what it waits on. Checkpoints with Jackson fall between pieces. The roadmap ends with the app-session step and the Mac-wide step, each needing his yes.
- **Pre-mortem:** every one of the 17 prototype weaknesses (F/prototype.md) and every C-plan finding is guarded, tested in Piece 0, or listed as open with a fix.
- **His existing Mac-wide hooks** (F/env.md: 5 reply-end checks and a Write|Edit gate) are listed with how the router coexists. The Write|Edit gate belongs to rubrix, which is deprecated per his memory. The decision is his; list it as a question.
- **Questions section:** only real open decisions, each as a short multiple-choice question with sourced options and no defaults. Mark every author pick "(mine)" and keep picks few.

## Limits
- Write only OUT/spec.md, OUT/plan.md and F/draft2-selfcheck/.
- No settings, no git, no live practice runs (read-only commands only).
- spec.md under about 130 lines, plan.md under about 260.

Return: paths, line counts, S1-S7 results, and a table mapping each round-1 blocking finding to where it is fixed.
