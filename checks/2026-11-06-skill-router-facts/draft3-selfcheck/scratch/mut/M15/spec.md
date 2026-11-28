# Spec: automatic skill router, first build (draft 3, the last allowed, 2026-11-06)

Reviewed by: nobody yet. This is the last draft: if it fails review, work stops and Jackson is told what is still open (B/AGENTS.md:59 ("Plans pass review in three drafts at most")). `(mine: label)` marks a pick of mine, not his; every label is listed under Questions in plan.md. Nothing is built or changed yet.

## Path roots
- J = /Users/andre.richardson/Documents/jackson-richards
- B = J/pv-arichards/battery-harness
- OUT = B/docs/specs/2026-11-06-skill-router (spec.md, plan.md, review-checklist.md)
- I = B/docs/intent/skill-router.md (the confirmed intent)
- R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md (the record of his answers). It stays in this home folder for now by his answer "Nothing yet" (R:334); that departs from B/AGENTS.md:99 ("Everything lives in the workspace") only until the router is done.
- F = J/checks/2026-11-06-skill-router-facts (facts, run output and practice evidence)
- D = J/hooks-build/research/source (saved Anthropic pages, fetched 2026-11-02, D/README.md:3); U = F/unlock-research/sources (pages fetched 2026-11-06)
- P = /private/tmp/claude-501/router-spike (the practice folder, created by task 0.1 in plan.md); everything needed is copied into F before each task ends, so nothing needed lives only in P (R:334)

## Words (plain meanings; the plan has the same list)
- **Check** (Claude Code calls it a hook): a small script Claude Code runs by itself at a set moment (I:8). **Prompt-time check**: runs when a prompt arrives. **Before-action check**: runs before each action and can refuse it. **After-action check**: runs after an action worked. **Session-start check**: runs when a chat starts, resumes, is cleared or shrinks (compacts) to free space. **Helper-start check**: runs when a helper starts.
- **Lock**: the before-action check as a whole: it refuses every action until the named skills are confirmed called.
- **Refuse code**: a script ends with the number 2 to refuse an action; the docs call it exit code 2. **Block setting** (`onFailure` "block"): a setting on a check; if the check crashes, runs too long, cannot start or prints unreadable output, Claude Code does what the refuse code does on that event (D/hooks.md:949); on events where the refuse code refuses nothing, such as the session-start check, it refuses nothing (D/hooks.md:951-954, :1169). **Fail closed**: when a check breaks, stop the action instead of letting it through (I:12).
- **Skill map**: B/tools/skill_map.json (created by Piece 1), a data file (JSON is a plain-text data format) listing job types and the skills each needs (R:310). **Notebook**: the router's own file listing which skills each chat and helper has called. **Session log**: Claude Code's own saved record of a chat (the docs call it a transcript).
- **Helper**: a second agent the main agent starts. **Start-up skills list**: a helper file's `skills:` header line; Claude Code puts the full text of those skills into the helper at its start with no Skill call (the docs call it preload, D/sub-agents.md:306).
- **Deny rule**: a line in Claude Code's own settings that makes Claude Code refuse an action in every permission mode (D/permission-modes.md:30). **Sandbox**: a Claude Code feature that makes the operating system itself refuse file and network access outside allowed places (U/permissions.md:354).
- **Practice test**: a trial in a throwaway folder before anything is built (the research skill calls it a spike). **Stub**: a tiny throwaway stand-in for a real script. **No-screen run**: one `claude -p` run with no window (the docs call it headless).

## 1. Objective
- What: every prompt gets the right skill called automatically, and the agent cannot act until it is (I:20). His words: "When I send a prompt, based upon what type of prompt I'm sending, as far as what I'm asking for, should signal and trigger automatically." (R:226) and "There should be no manual invocation. It's automatic." (R:226)
- Why and test: the agent stays at senior level all session; every action rests on a skill or a source, and none means failure (I:27-29). The first build enforces "the skill was called"; proof of use is Later.
- Users: Jackson and every agent on this Mac. The router goes into user-level settings only after his yes on that settings change, per command (I:33, I:75).
- First build, his decisions (R:307-311, R:315, R:332-345):
  - **Tell** on every turn (I:49): a prompt-time check names the fitting skills, from the skill map first and then from skill descriptions (I:40); he is told which skill was picked, through a channel that reaches him (item u13 in plan.md settles which one); a map miss is flagged fail closed so a route can be added (R:54).
  - **Lock** (I:39): every action is refused until the named skills are confirmed called; in the first build a call, typed or by the agent, counts when the log confirms it, because the proof of use his answer asks for is Later (R:276, R:308). Always allowed (R:262): the Skill tool, the tools that ask or show him something (question box, plan approval, pages, file sends), the tool loader and the helper hand-back. The exact names come from tools-reference (D/tools-reference.md:22 `Artifact`, :23 `AskUserQuestion`, :32 `ExitPlanMode`, :50 `SendUserFile`, :52 `Skill`, :53 `SubagentHandback`, :61 `ToolSearch`) plus the list a practice run records (this drafting session's own tool list is a helper's list, not the main chat's, F/draft3-selfcheck/this-session-tools.txt:1-4); `PushNotification` and `SendMessage` are not in his answer, so they are not on the list. No retry limit (R:267). A fresh call is needed when a skill is missing (R:268).
  - **Tamper, "Anthropic's way + log"** (R:332): deny rules lock the notebook folder, the router scripts, the skill map, every settings file (including any file that could switch checks off with `disableAllHooks`, D/hooks.md:712) and the session-log files, and the 7 always-use skills' files ("Lock the 7 skills", R:342). Anthropic advises a deny rule rather than text matching for a hard block (D/hooks.md:434, D/best-practices.md:294). Each skill call is also confirmed in the session log before it unlocks anything: the log must hold a Skill call row with the same skill name, a success result row, the same agent (main chat, or the helper's own log file) and a position after the last reset, and one row credits one skill only. Writing the deny rules into settings is a settings change with its own step and his yes.
  - **Helpers, "Anthropic's way"** (R:333): each helper lists its skills in its start-up skills list (D/sub-agents.md:306); the router counts them once the helper's own log file shows they arrived; the Skill tool is added only where a helper needs mid-task calls. The 11 lists come from a table he edits and approves ("A list per helper", R:341); the helper-file edits follow the approved table.
  - **Add-on helpers, "Both"** (R:315): an add-on helper that cannot call skills is refused, he is told which helper got stuck, and the refusal names a Battery or built-in helper to use instead. The named helper must be able to call skills; `claude-code-guide` and `statusline-setup` are never named (D/sub-agents.md:78-79 lists them; whether they have the Skill tool is shown by item u7 (helpers) in plan.md).
  - **Plan-prep catch** ("Yes, catch it now", R:309): the "write a plan" job requires the always-use skills plus jx-prompt-refining and karpathy-guidelines ("Add both", R:336), and stays locked until the prep files exist: the answered-rulings sheet and the command results in J/checks/<date>-<name>-facts/, and the review checklist beside plan.md ("Newest layout", R:337). The file names it looks for are `rulings.md`, `commands-run.txt` and `review-checklist.md` (mine: prep file names).
  - **Fail closed**: "that skill checking script is the one exception where if the skill cannot be found, you don't block, you just tell me so I can fix it." (R:264) and "Everything else is fail close." (R:264). So only a skill that cannot be found is no lock. A hidden skill, a failed call, a crashed script and an empty required list are all locks with a plain reason. The design aim is that a broken router never refuses the always-allowed tools, so the agent can still reach him (item u4 in plan.md shows whether Claude Code allows that; if it does not, he is told), and a failure is told to him at the top of the reply (B/AGENTS.md:75 ("Fail closed; nothing fails silently")). The case where no skill fits does not arise in the first build because the always-use skills apply to every turn (I:57); the intent file still lists it (I:43) but the record wins (R:264) ⁱⁿᶠ because this is my reading of those two lines.
  - **Notebook** ("Workspace, later", R:339): now `~/.claude/skill-router/sessions/<chat ID>.json` (created at run time), one file per chat covering its helpers by helper ID (inside it the required list is kept per prompt ID and the credits per agent ID), locked by deny rules; notebooks older than a set age are wiped at session start, the age is (mine: notebook age); later it moves into the workspace once pv-agent-init exists.
  - **Undo, "Only you"** (R:340): he edits or removes the router in his own terminal; before install I write the exact steps, a copy of the old settings and one script he runs.
  - **Auto mode, "Yes, those runs only"** (R:343): used only for the practice runs that test the hand-back and the other always-allowed tools, in the practice folder, with the lock on. **One workflow helper, "Yes, one helper"** (R:344): Sonnet low, practice folder.
  - **No clock** (R:345): the practice test has no time limit and ends when every item has a pass, pivot or stop answer. "Nothing should be guessed about this entire work that you're doing without a justification as to why you could not source it." (R:345)
- First slice (I:52): the always-use skills on every turn (I:57) plus the "write a plan" job. The always-use list names the Battery skill bat-incremental-implementation, not the add-on copy (I:57).
- Carried approvals (I:61-64): the map flags misses (R:54), a missing skill is flagged at once (R:55), the map stays out of rules files (R:56), nothing is loaded twice (R:57), listing budget and malformed headers can empty a description (R:59, R:70), the core rule (R:91), his order "first, we need to know what we're enforcing to know how to enforce it" (R:97), the shared path tied to events (R:107, Later), and trigger rate and with/without baselines (R:60, R:61, Later with proof of use).
- Out of scope (R:251): turning off add-ons, more skill merges, work account setup (I:81).
- Held, not decided: what counts as a "new task" (R:292) waits until after the practice test; the reply-end check and its Anthropic clash (Later).

## 2. Commands
Run this session unless marked; output is in F/draft3-selfcheck/commands-run.txt. Versions: `claude --version`, `python3 --version`, `jq --version`.
- Battery tests: `python3 -I /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/test_check_commands_run.py` and `python3 -I /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/test_check_named_skills.py`. Not used as a baseline: test_check_merge.py, 18 tests fail and are parked (R:224). Each router test file is run in the same form as the Battery tests above, with its own path, once the piece that creates it is done; there is no lint or format tool in these commands.
- Name check by hand: `python3 -I /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/check_named_skills.py --text "/handoff /supermatt:handoff"` finds both. It blocks when a skill is missing, so its missing-skill branch must not be copied (R:264); it is not wired as a check (B/AGENTS.md:75 ("Fail closed; nothing fails silently")).
- Helper files still lacking the Skill tool: `grep -L -E '^tools:(.*[ ,])?Skill[[:space:]]*(,|$)' /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/agents/*.md` (the pattern also lists a file with no `tools:` line, which inherits every tool, D/sub-agents.md:300, so read the printed list, not the exit code).
- Function size: `python3 -I /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts/draft3-selfcheck/max_function_lines.py /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/check_named_skills.py` prints the longest function and exits 1 if any is over the limit.
- Live run form, from inside a run's own folder: `claude -p "<prompt>" --setting-sources project --permission-mode acceptEdits --max-turns <N> --output-format stream-json --verbose --include-hook-events --debug-file <log path> < /dev/null` (runs after task 0.19 creates it); the run tool is P/run_case.py. The earlier probe runs used the same flags without `--include-hook-events` and exited cleanly (F/probe-logging.md:4); none reached the turn limit. `--max-turns` is documented in D/best-practices.md:535, not in the `--help` listing (F/env.md:52), and its stop at the limit is not yet shown. `--include-hook-events` is F/claude-help.txt:117, `--plugin-dir` :163, `--model` :135, `--effort` :84, `--agent` :12, `--no-session-persistence` :143; none of them has been run yet. `< /dev/null` skips a wait for input (F/env.md:45). The `timeout` command does not exist here (F/env.md:35).

## 3. Project structure
Real today:
- B/tools/: Battery's scripts with a test beside each (F/battery.md:8-10). B/.claude/agents/: the 11 helper files, each linked into ~/.claude/agents, so an edit is live for the next helper start (D/sub-agents.md:246; whether an edit to a link's target is seen is a practice item).
- Not in git: B/tools, B/GLOSSARY.md, B/.claude/agents, the new skills and B/docs/{adr,ideas,ideation,intent,specs}; B/docs/agents is tracked (F/battery.md:135-136).
Planned (none exists yet):
- B/tools/skill_map.json (created by Piece 1): his path (R:310), read only by the router (I:50).
- Router scripts B/tools/skill_router_<verb>_<object>.py with test_skill_router_<verb>_<object>.py beside each (created by Pieces 2 to 6); the names are (mine: names).
- ~/.claude/skill-router/sessions/ (created at run time): the notebook folder, one file per chat (R:339); its purpose is also written in the README of the folder that holds the first router script, because no folder may be undocumented (/Users/andre.richardson/.claude/CLAUDE.md:39).
- P: all practice code. F/practice-code, F/practice-evidence and F/practice-hashes hold the copies, the run evidence and the test fingerprints (created by task 0.1 onward). F/practice-code is quarantined practice code, not production (K/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/research-spike-and-poc/SKILL.md:89).
- Wiring: in P/runs/<card>/<run>/proj/.claude/settings.json while practising; in ~/.claude/settings.json only after his yes (I:75). The practice notebook folder is set by an environment variable (mine: names) so that a practice run never writes to ~/.claude/skill-router.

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
- Standard library only; run as `python3 -I`; end with `sys.exit(main())` (F/battery.md:24-26). Functions are lower_snake_case, constants UPPER_SNAKE.
- Header text: purpose, a `Why:` paragraph with a dated Jackson quote, how it is wired, then a `By hand:` line (F/battery.md:27); router tests assert it, as test_train_ledger.py does (F/battery.md:27).
- Functions do one job and stay at 40 lines or fewer; one file per review run (B/AGENTS.md:103 ("Small pieces")); a script check runs after every build task (the command above). The longest function in the sample file is 27 lines (F/battery.md:58).
- A router script that refuses, or catches its own error, ends with the refuse code and writes a plain reason; Anthropic advises the refuse code for enforcing a policy (D/hooks.md:873). The refuse code still lets the script's JSON fields be read but they cannot lift the refusal (D/hooks.md:826-827). This replaces the exit-0 JSON of the sample.
- Tests put their own folder on the path first, because `python3 -I` hides it (F/draft2-selfcheck/commands-run.txt shows the stand-in without that line failing).
- Names: verb plus object, component-prefixed (/Users/andre.richardson/.claude/CLAUDE.md:38); plain words (B/AGENTS.md:31 ("Plain words only")).
- Do not copy NOT_HIS, the list that skips helper reports and scheduled runs (F/battery.md:47-48): his answer covers every turn (I:49).

## 5. Testing strategy
Python test files (built on the `unittest` library) run with `python3 -I`, placed beside each script; saved real inputs in F/probe-logs and the prototype in F/router-proto-copy are the starting material. His rule: "Whatever I agreed upon is what these tests are to ensure you have implemented." (B/AGENTS.md:47 ("Test what Jackson asked for")). Every test names its source; a test of my own choice says so with a label; each is written first and must fail first, for the right reason (a missing file does not count), then a different owner fingerprints the test file before the builder starts. Ladder (R:293, "Practice folder first"): practice items in P, then an app session in P by his click, then real sessions after his yes on the settings change.
| Ask | Source | Test (fails first when the ask is missing) |
|---|---|---|
| Tell the always-use skills every turn; typed prompts, scheduled runs, /loop, helper reports and other-session messages | I:49, I:57 | one prompt per kind gets a note naming all required skills; the kinds a no-screen run cannot make are checked in the app session |
| Map first, then descriptions; pick told to him; miss flagged fail closed; map read only by the router; map text kept out of rules files | I:40, I:50, R:54, R:56 | in-map prompt gets the map pick; off-map prompt gets a description pick and a miss flag; if the miss flag cannot be written the prompt check stops with a plain reason; a script search finds no map text in AGENTS.md or either CLAUDE.md file |
| Nothing loaded twice; note short | R:57 | a second prompt after all are called adds no demand; the note stays under the output cap (D/hooks.md:1050) |
| Refuse until called | I:39 | nothing called: every other action refused with a reason naming the missing skills; all called and confirmed: allowed |
| Always-allowed names; no retry limit; a broken router does not refuse them where Claude Code allows that | R:262, R:267, R:265 | each allowed name passes with nothing called and with the router broken in each way; the same refusal repeats on every try and the allowed names still pass; he is told of the failure at the top of the reply |
| Confirmation binds name, success, agent and the position after the last reset | R:332 | one real call cannot unlock more than its own skill; a failed call, a row for another agent and a row from before the reset each leave the skill uncalled |
| Typed /skill counts only on the strict log shape | R:276 (proof Later) | the real typed row credits; the same tag inside a typed prompt, tool result, report turn, assistant text or helper start-up row does not |
| Reset on start, resume, clear, compact; each helper owes its own call | R:268 | after each source the lock is back; a helper with no call and no arrived start-up skills is refused |
| Helper marked by `agent_id` present, never by `agent_type` alone | D/hooks.md:746 | a helper event with an empty, null or non-text id is refused; the main chat of a `--agent` session still passes as main |
| Every script fails closed; skill-not-found tells and never locks | R:264 | for each script: crash, too slow, bad output, missing script, missing file and killed process; where the event cannot refuse, the next before-action check refuses and its reason says the skill was not called or a recording script failed; a missing skill gives a notice and no lock, a hidden skill stays a lock |
| Empty required list refused unless the tell wrote a not-found list | R:264, F/router-proto-attack-r2-copy/attack_r2_out_E.txt:17-19 | both cases run on one prompt: empty with nothing dropped is refused; empty because every name was not found is allowed with a notice |
| Tamper: deny rules plus log confirmation | R:332 | each of the nine tricks T1 to T9 in plan.md (and T10 to T12) is a real command run without the deny rules (it changes the file) and with them (it does not); gaps are listed for him |
| Add-on helper refused, he is told, replacement named | R:315 | an add-on helper without the Skill tool is refused at its first action; the reason names a helper that can comply; a marker records the stuck helper; the names `claude-code-guide` and `statusline-setup` never appear |
| He is told through a channel that reaches him | R:315, R:249 | a refusal that must reach him carries `systemMessage`; the run output shows it outside the agent's tool result; what he sees on screen is checked in the app session |
| Plan-prep catch | R:89, R:309 | a plan write with a prep file missing is refused; the map names the plan job and the missing files; all present: allowed |
| First slice end to end | I:69 | Checkpoint C in plan.md |
| Undo | R:340 | the script restores a copy of the settings in a scratch folder; run only by Jackson on the real file |
| Per-task re-call | R:268 | HELD until his answer on the new-task question |

## 6. Boundaries
- Always: fail closed and tell Jackson at the top of the same reply, with what failed, the cause and options (B/AGENTS.md:75 ("Fail closed; nothing fails silently")); name model and effort for every helper, Sonnet or Haiku (B/AGENTS.md:51 ("Helpers run on Sonnet or Haiku")); check each claim against a source opened this session (B/AGENTS.md:23 ("Verify before presenting")); mark my own picks (B/AGENTS.md:63 ("You are never the client")); every rule he gives is a requirement (B/AGENTS.md:91 ("A rule is a requirement")); plain words (B/AGENTS.md:31 ("Plain words only")); plan only to the next decision (B/AGENTS.md:59 ("Plans pass review in three drafts at most")); ask before building (B/AGENTS.md:39 ("Ask before you build")); never water down his request (B/AGENTS.md:35 ("Never water down Jackson's request")); a separate reviewer checks before I present (B/AGENTS.md:43 ("Sign off before you present")); small pieces, one file per review run, functions of 40 lines or fewer (B/AGENTS.md:103 ("Small pieces")); every number and claim carries its source or the reason it could not be sourced (B/AGENTS.md:107 ("Every number and claim carries its source"), B/AGENTS.md:119 ("No guess without a reason it could not be sourced")); copy evidence into F before a task ends (B/AGENTS.md:99 ("Everything lives in the workspace")); end every message with "Questions for you" (B/AGENTS.md:87 ("Put every question in one place")).
- Ask first (his yes, per command): any git write (B/AGENTS.md:55 ("Git writes wait for Jackson's yes")); any settings change outside P, including the deny rules and the Mac-wide install (I:75); a helper on Opus (B/AGENTS.md:51 ("Helpers run on Sonnet or Haiku")); any step where Anthropic's advice differs from what he stated: I tell him, quoting both (R:301, B/AGENTS.md:95 ("Anthropic's advice wins")). Helper-file edits need no per-file yes once he has approved the table (R:342). The settings files inside P follow from his answers that the test runs first in a throwaway folder with its own settings file (R:291, R:293).
- Never: touch ~/.claude/settings.json before his yes (R:293); wire any rubrix rule, check, skill or pointer where it can steer or block an agent (B/AGENTS.md:115 ("Rubrix is retired")); block when a skill cannot be found (R:264); put work data in tracked files (I:76); present a decision of mine as his (B/AGENTS.md:63 ("You are never the client")); treat a skill call as proof it was followed ("Seeing a skill trigger tells you Claude found it, not that it did what you intended.", S/skills.md:953); change his existing Mac-wide checks without his yes; name `claude-code-guide` or `statusline-setup` as the helper to use instead.

## 7. Later (not in the first build)
- Proof of every step (I:48), the reply-end check and its Sonnet checker (I:53), and with/without tests per skill (I:47); his Q9 answer is deferred as a whole by R:308.
- The reply-end clash: Anthropic says a reply-end check cannot fail closed (D/hooks.md:951-953) while he said "Never let it through" (R:290); it comes back to him together with proof of every step, his raised send-back limit and the sentence that each send-back names the exact claim and what is missing (R:290).
- The Unlock design (R:299) and his words: "get the skill router functional for agent use. then we can revisit enforcement after, if thats what youre asking me to decide right now. else, i still dont understand" (R:307).

## 8. Success criteria
- Every ask in section 5 has a test that failed first and now passes, in the practice folder, then in the app session (I:68).
- Every practice item has a pass, pivot or stop answer with evidence copied into F, and the independent check receipt says PASS with no blocking item (plan.md task 0.72).
- The first slice works end to end before anything is added (I:69).

## 9. Open questions
They are in plan.md under Questions for you, with their options.

- see B/tools/does_not_exist.py
