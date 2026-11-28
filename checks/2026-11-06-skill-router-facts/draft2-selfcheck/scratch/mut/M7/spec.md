# Spec: automatic skill router, first build (draft 2, 2026-11-06)

Reviewed by: nobody yet. "(mine)" marks my pick, not his; each pick is listed in plan.md Q1 or H9 for him to keep or change. Nothing is built or changed yet: plan.md Q1 asks whether Piece 0 may start.

## Path roots
- J = /Users/andre.richardson/Documents/jackson-richards
- B = J/pv-arichards/battery-harness
- OUT = B/docs/specs/2026-11-06-skill-router (spec.md, plan.md, review-checklist.md)
- I = B/docs/intent/skill-router.md (the confirmed intent)
- R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md (the record of his answers)
- F = J/checks/2026-11-06-skill-router-facts (facts gathered first; F/draft2-selfcheck/commands-run.txt holds every command run for this draft)
- P = /private/tmp/claude-501/router-spike (the practice folder; created by task 0.1 in plan.md)

## Words (plain meanings, used in plan.md too)
- **Check** (Claude Code calls it a hook): a small script Claude Code runs by itself at a set moment (I:8). **Prompt-time check**: runs when a prompt arrives. **Before-action check**: runs before each action and can refuse it. **After-action check**: runs after an action works. **Session-start check**: runs when a chat starts, resumes, is cleared or is compacted (shrunk to free space, I:13).
- **Fail closed**: when a check breaks, stop the action instead of letting it through (I:12). **Block setting** (`onFailure` "block"): a setting on a check; if the check crashes, runs too long, cannot start or prints an unreadable answer, Claude Code stops the action as if the check had refused it (F/docs.md:49).
- **Skill map**: B/tools/skill_map.json (none exists yet), the list of job types and the skills each needs (R:310). **Notebook**: the router's own file listing which skills each chat and helper has called. **Session log**: Claude Code's own saved record of a chat (a transcript in its docs).
- **Helper**: a second agent the main agent starts; Battery has 11 (F/battery.md:95-110). **Hand-back**: the tool a helper uses to send its report. **Tool loader**: the tool that loads other tools. **Preload**: a helper file's `skills:` list, which loads skills into the helper at start with no Skill call (F/docs.md:138).
- **Practice test**: a short, time-limited trial in a throwaway folder before anything is built (the research skill calls it a spike). **Sonnet, Haiku**: smaller models used for helpers (I:15).

## 1. Objective
- What: every prompt gets the right skill called automatically, and the agent cannot act until it is (I:20). His words: "You misunderstand. When I send a prompt, based upon what type of prompt I'm sending, as far as what I'm asking for, should signal and trigger automatically." and "There should be no manual invocation. It's automatic." (R:226)
- Why and test: the agent stays at senior level all session; every action rests on a skill or a source, and none means failure (I:27-29). The first build enforces "the skill was called"; proof of use is Later.
- Users: Jackson and every agent on this Mac. The router goes into user-level settings only after his yes on that settings change (I:33, I:75).
- First build, his decisions (R:307-311):
  - **Tell** on every turn (Q11, I:49): a prompt-time check names the fitting skills, from the skill map first and then from skill descriptions (Q2, I:40); a map miss is flagged to him so a route can be added (R:54).
  - **Basic lock** (Q1 "Both", R:247): every action is refused until the named skills are called. Always allowed (Q6, R:262): the Skill tool, the tools that reach him (question box, plan approval, pages, file sends), the tool loader, the helper hand-back. No retry limit (Q7, R:267). A fresh call is needed when a skill is missing (Q8, R:268); a chat start, resume, clear or compact resets the notebook.
  - **Tamper "Both"** (R:296): refuse writes and shell commands that touch the notebook, the router's scripts or settings files ; confirm each skill call in the session log before unlocking, and lock that log too. The router refuses the writes itself because Claude Code's own ConfigChange check only stops a settings edit applying to the running chat; the file on disk still changes (F/unlock-research/anthropic.md:216). Whether to lock the required skills' own files too is a question for him (plan.md H9).
  - **Helpers "Give them the tool"** (R:297): add the Skill tool to each of Battery's 11 helper files, one file per task, each tested; the router names the skill to each helper at start; each helper makes its own call.
  - **Plan-prep catch** ("Yes, catch it now", R:309): writing a plan stays locked until the three prep files exist: the answered-rulings sheet, the command results and the review checklist (R:89).
  - **Fail closed** with the block setting wherever it works; the only no-block case: "that skill checking script is the one exception where if the skill cannot be found, you don't block, you just tell me so I can fix it." (R:264). "Everything else is fail close." (R:264)
- First slice (Q14, I:52): his 7 always-use skills on every turn plus the "write a plan" job: reasoning-services:reasoning-guide, jx-research, agent-protocols:spec-driven-development, anthropic-skills:doubt-driven-development, agent-protocols:source-driven-development, bat-incremental-implementation, sdlc-assist:planning-and-task-breakdown (I:57). All 7 exist on disk and none is hidden from the agent (F/draft2-selfcheck/commands-run.txt). Because these 7 apply every turn, "no skill fits" cannot happen in the first build; only "skill cannot be found" can.
- Carried approvals (I:61-64) stay: the map flags misses (R:54), a missing skill is flagged at once (R:55), the map stays out of rules files (R:56), nothing is loaded twice (R:57), the core rule (R:91), his order "first, we need to know what we're enforcing to know how to enforce it" (R:97), and the shared path tied to hook events (R:107, later).
- Out of scope (Q4, R:251): turning off add-ons, more skill merges, work account setup (I:81).
- Held, not decided: what counts as a "new task" (R:292); the per-task re-call waits on his answer.

## 2. Commands
Run this session unless marked; output is in F/draft2-selfcheck/commands-run.txt. Version: `claude --version` (2.1.316), `python3 --version` (3.14.4), `jq --version` (jq-1.7.1-apple).
- Battery tests: `python3 -I /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/test_check_commands_run.py` (10 tests, OK) and `python3 -I /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/test_check_named_skills.py` (13 tests, OK). Not used as a baseline: test_check_merge.py (18 tests fail, parked, R:224).
- Name check by hand: `python3 -I /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/check_named_skills.py --text "/handoff /supermatt:handoff"` finds both. It blocks when a skill is missing, so its missing-skill branch must not be copied (R:264), and it is not wired as a check (B/AGENTS.md:75).
- Helper files still lacking the Skill tool (lists all 11 today, none when Piece 5 is done): `grep -L '^tools:.*Skill' /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/agents/*.md`
- Live run form, from inside a task's own folder: `claude -p "<prompt>" --setting-sources project --permission-mode acceptEdits --max-turns <N> --output-format stream-json --verbose --debug-file <log path> < /dev/null` (runs after task 0.3 creates it). The same form ran 3 times at N = 6, all exit 0 (F/probe-logging.md:4, :8). `--setting-sources project` keeps his own checks out (F/probe-logging.md:28). `< /dev/null` skips a 3-second wait (F/env.md:45). The practice test adds `--plugin-dir <folder>` (F/claude-help.txt:163), `--model sonnet` and `--effort low` (F/claude-help.txt:84); these model and effort flags (mine) are my choice; the permission-mode and turn-limit choices are as in the probe runs. The `timeout` command does not exist here (F/env.md:35).

## 3. Project structure
Real today:
- B/tools/: Battery's scripts with a test beside each (F/battery.md:8-10). B/.claude/agents/: the 11 helper files, each linked into ~/.claude/agents, so an edit is live in every chat at once (F/battery.md:93, the ls listing in commands-run.txt).
- Not in git: B/tools, B/GLOSSARY.md, B/.claude/agents, the new skills, and B/docs/{adr,ideas,ideation,intent,specs}; B/docs/agents is tracked (F/battery.md:135-136).
Planned, none exists yet:
- B/tools/skill_map.json (none exists): his path (R:310), read only by the router (Q12, I:50).
- Router scripts B/tools/skill_router_<verb>_<object>.py, each with test_skill_router_<verb>_<object>.py beside it; script names (mine) are set when each task is written.
- The notebook's folder: held (plan.md question H6).
- Practice test: P for all practice code; evidence is copied to J/checks/2026-11-06-skill-router-spike (created by task 0.14), because nothing needed may live only in a temporary folder (B/AGENTS.md:71).
- Checks are wired in P/<task>/proj/.claude/settings.json while practising; in ~/.claude/settings.json only after his yes (I:33, I:75).

## 4. Code style
One real sample, B/tools/check_named_skills.py lines 232-245 (a broken check blocks instead of letting the message through):
```
    try:
        data = json.load(sys.stdin)
        out = hook_output(data.get("prompt", ""), data.get("cwd") or os.getcwd())
    except Exception as e:  # fail closed: a broken check blocks rather than lets the message through unchecked
        print(json.dumps({"decision": "block",
                          "reason": f"check_named_skills.py failed ({type(e).__name__}: {e}); message stopped so nothing is skipped."}))
        return 0
    if out:
        print(json.dumps(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```
- Standard library only; run as python3 -I; end with `sys.exit(main())` (F/battery.md:24-26). Functions are lower_snake_case, constants UPPER_SNAKE (BUILT_IN, NOT_HIS in that file).
- Docstring: purpose, a `Why:` paragraph with a dated Jackson quote, how it is wired, then a `By hand:` line (F/battery.md:27). Router tests assert the python3 -I and `By hand:` text, as test_train_ledger.py does (F/battery.md:27).
- Tests put their own folder on the path first, because python3 -I hides it (the stand-in test without that line fails: commands-run.txt).
- A router script that refuses, or catches its own error, exits 2 and writes a plain reason on the error output; exit 2 blocks even when the printed answer is wrong (F/docs.md:32, :46). This exit-2 rule (mine) replaces the exit-0 JSON of the sample.
- Do not copy NOT_HIS, the list that skips helper reports and scheduled runs (F/battery.md:47): Q11 says those turns are covered.
- Names: verb plus object, component-prefixed (/Users/andre.richardson/.claude/CLAUDE.md:40); words stay plain (B/AGENTS.md:31).

## 5. Testing strategy
Python unittest, each test file run with python3 -I; saved real inputs F/probe-logs/*.jsonl and the prototype F/router-proto-copy/ are the starting material. His rule: "Whatever I agreed upon is what these tests are to ensure you have implemented." (B/AGENTS.md:47). Every test names its source; a test of my own choice says mine; each is written first and must fail until the ask is built. Ladder (R:293, "Practice folder first"; offline tests first is mine): offline tests, real runs in P, an app session in P by his click, then real sessions after his yes on the Mac-wide settings.
| Ask | Source | Test (fails first when the ask is missing) |
|---|---|---|
| Tell the 7 skills every turn, helper reports and scheduled turns included | Q1, Q11, Q14 | a prompt naming no skill, a helper-report prompt and a scheduled-turn prompt each get a note naming all 7 |
| Map first, then descriptions; pick told; miss flagged; map read only by the router | Q2, R:54, Q12 | in-map prompt: map pick; off-map prompt: description pick plus a miss flag; a script search finds only router scripts naming skill_map.json |
| Nothing loaded twice, note stays short | R:57, R:56 | second prompt after all 7 are called: no new demand; note under 10,000 characters (F/docs.md:20) |
| Refuse until called | Q1 | nothing called: every other action refused with a reason naming the missing skills; all called and confirmed: allowed |
| Always-allowed tools; no retry limit | Q6, Q7 | each allowed name passes; the 25-refusal test (mine): the 25th refusal in a row still refuses and the allowed names still pass |
| Reset; each helper owes its call | Q8 | after startup, resume, clear and compact the lock is back; a helper with no call is refused |
| Typed /skill counts once the session log shows it | R:276 (Later: proof), F/probe-logging.md:15 | typed skill, then an action: allowed only when the log row exists |
| Fail closed; skill-not-found tells, never blocks | R:264 | crash, too slow, bad output, missing script, killed process each block; a missing skill name gives a notice and no refusal |
| Tamper "Both" | R:296 | writes and shell commands naming notebook, scripts, settings or session log refused; a forged notebook line with no log row refused (G-3); ordinary commands pass |
| Empty required list; helper event without an agent id | G-1, G-2 (prototype attack, F/draft2-selfcheck/findings-map.md) | both refused; both pass wrongly on the prototype today |
| Helpers get the tool, the naming, and call themselves | R:297 | the grep in Commands lists none; the helper is told at start; no call, no action |
| Plan-prep catch | R:89, R:309 | plan write with a prep file missing: refused; all three present: allowed |
| First slice works end to end before anything is added | I:69 | Checkpoint C in plan.md |
| Per-task re-call | Q8 | HELD until his answer on "new task" (R:292) |

## 6. Boundaries
- Always: fail closed and tell Jackson at the top of the same reply, with what failed, the cause and options (B/AGENTS.md:75); name model and effort for every helper, Sonnet or Haiku (B/AGENTS.md:51); check each claim against a source opened this session (B/AGENTS.md:23); mark my own picks as mine (B/AGENTS.md:63); every rule he gives is a requirement (B/AGENTS.md:91); plain words (B/AGENTS.md:31); plan only to the next decision, three drafts at most (B/AGENTS.md:59); ask before building (B/AGENTS.md:39); never water down his request (B/AGENTS.md:35); a separate reviewer checks before I present (B/AGENTS.md:43); end every message with "Questions for you" (B/AGENTS.md:87).
- Ask first (his yes, per command): any git write (B/AGENTS.md:55); any settings change outside P, including the Mac-wide install (I:75); the settings files inside P are covered by his yes to Q1; each helper-file edit, since it is live everywhere (per-file yes (mine)); a helper on Opus (B/AGENTS.md:51); any step where Anthropic's advice differs from what he stated, e.g. permission deny rules for the tamper lock; I tell him so he can approve (R:301, B/AGENTS.md:95).
- Never: touch ~/.claude/settings.json before his yes (R:293); wire any rubrix rule, check or gate where it can steer or block an agent (B/AGENTS.md:103); block when a skill cannot be found (R:264); put work data in tracked files (I:76); present a decision of mine as his (B/AGENTS.md:63); treat a skill call as proof it was followed (F/docs.md:139); change his existing Mac-wide checks without his yes.

## 7. Later (not in the first build)
- Proof of every step (Q9 first half, Q10), and with/without tests per skill (Q9).
- The reply-end check and its Sonnet checker (Q15); the send-back limit raised ("Never let it through", R:290).
- The Anthropic clash: reply-end checks cannot fail closed (F/docs.md:49); goes to him for approval under R:301.
- The Unlock design: his 3 pinned options (R:299) and the research designs (F/unlock-research/anthropic.md:241-310, wider.md:148-225); his words: "get the skill router functional for agent use. then we can revisit enforcement after, if thats what youre asking me to decide right now. else, i still dont understand" (R:307).

- see B/tools/does_not_exist.py
