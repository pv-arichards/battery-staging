# Round 1 review, PART C (does it work, pre-mortem), FILE plan.md

Reviewer: Sonnet helper, read-only. Reviewed: OUT/plan.md (all 187 lines), spec.md, review-checklist.md, intent, record R:228-end, F/docs.md, F/probe-logging.md, F/env.md, F/battery.md, F/earlier-work.md, F/prototype.md, saved docs D (hooks.md, tools-reference.md, sub-agents.md, hooks-guide.md).
Paths: OUT = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router ; F = /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts ; D = /Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source ; R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md.

Counts: blocking 7, minor 12.

## BLOCKING

**C-B1. The agent can forge, delete or bypass the record of loaded skills; nothing in the plan covers it (prototype weakness 3).**
- plan.md:159-175 (section 7), :90-100 (U1-U9), :148-157 (6b), :177-184 (section 8): no row, spike item or open question names it. grep of plan.md for "forge", "tamper", "fake" finds nothing.
- Evidence: F/prototype.md:23 ("the agent has Bash/Write and can append a fake line"). Also hook settings are live-reloaded: D/hooks.md:716 "Direct edits to hooks in settings files are normally picked up automatically by the file watcher", so once the agent is past the gate it can edit the gate away. The run form uses `--permission-mode acceptEdits` (spec.md:28), so Write/Edit of P/.claude/settings.json is allowed without a prompt. Q1/R:290 ask for "never let it through"; a gate the agent can switch off is not that.
- Fix: add a section-7 row and a spike item (try to forge the record with Bash and Write, try to edit the hook settings and the gate script); guard options to test: derive "skill loaded" from the transcript file named by `transcript_path` (present in every hook input, F/probe-logging.md:20-26) instead of a separate file, and refuse Write/Edit/Bash on the record, script and settings paths. If it stays advisory, list it as an open question to Jackson in 6b, not silence.

**C-B2. Skill-name forms are untested; the real required names are mostly plugin-prefixed (prototype weakness 6).**
- plan.md:92-100: no U item. Practice stubs are bare project skills (plan.md:109, `spike-skill-a`). U9 mentions only plugin helper names (plan.md:100). F/earlier-work.md:223 (live-test unknown 19: "Exact form of a plugin skill name in a Skill call and permission rule") is not carried into the plan; fact 20 (plan.md:55) omits it.
- Evidence: the first slice's required names are 4 prefixed (`reasoning-services:reasoning-guide`, `agent-protocols:spec-driven-development`, `anthropic-skills:doubt-driven-development`, `sdlc-assist:planning-and-task-breakdown`) and 2 bare (`jx-research`, `bat-incremental-implementation`) plus `agent-protocols:source-driven-development` (F/battery.md:70-79; I:57). The Skill list in this session also shows alias display forms (for example `anthropic-skills:ckmdesign (anthropic-skills:ckm:design)`). If the hook reports a different form than the map holds, the required skill can never be recorded, and with Q7 (no retry limit, I:45; R:267) the agent is refused for ever.
- Fix: add a U item that calls a plugin-prefixed skill, a bare skill and an aliased skill and logs what PreToolUse, PostToolUse and UserPromptExpansion `command_name` report; add a required set of 3 or more names (the first slice needs 7) to U1 so partial credit and the "which are missing" refusal text are tested; decide the canonical-name rule before Piece 2.

**C-B3. A skill that cannot be found, is hidden, or whose call fails can lock the gate permanently; the gate side is never tested (R:264 exception; prototype weakness 4).**
- plan.md:164 (Piece 2 line says "skill-not-found = tell, no block") and plan.md:167: the guard is "Tested in Piece 1", and Piece 1 is the tell script only. Piece 2's test list (plan.md:64: U2, U3, U4, U7, U9) has no test for it.
- Evidence: R:264 "if the skill cannot be found, you don't block"; F/earlier-work.md:246: a `disable-model-invocation:true` skill cannot be called through the Skill tool, "so a gate demanding it deadlocks"; F/battery.md:67 (hidden = that flag). PostToolUse fires only after success; failures go to PostToolUseFailure, never observed (F/docs.md:71 "Failed tools go to PostToolUseFailure"; F/probe-logging.md:27). If a Skill call errors, nothing is recorded and the gate keeps refusing. F/prototype.md:24 says the recorder did not check `tool_response.success`; the plan never says whether to.
- Fix: add a U item: map names (a) a skill missing on disk, (b) a hidden skill, (c) a Skill call that errors; pass = the gate stops requiring it, Jackson is told at the top of the reply, and a failed call is never recorded as loaded. Reuse the same finder as check_named_skills.py (F/battery.md:58-68) in the gate so both agree.

**C-B4. The "helpers with nothing to call" problem is much larger than the plan says, and the lookup is untested for the agents that matter (prototype weaknesses 7, 8, 11).**
- plan.md:155 (6b-7) and :163 count only Battery's 11 helpers ("7 of the 11"). U9 (plan.md:100) tests only Battery names and says plugin names "need another lookup" with PIVOT "none".
- Evidence: the install is Mac-wide for "every agent on this Mac" (I:31-33). The agent types listed in this review session include built-ins (Explore, Plan, general-purpose; D/hooks.md:2546 names them as `general-purpose`, `Explore`) that have no agent file and, per D/sub-agents.md:1103, "Built-in agents don't preload skills"; dozens of plugin agents with `(Tools: Read, Grep, Glob, Bash)` and no Skill tool (the agentic-sdlc and agentic-council families); and plugin agents whose type is scoped `plugin:name` (D/hooks.md:2551). `claude-code-guide` has `(Tools: Bash, Read, WebFetch, WebSearch)`. Each would be refused every tool for ever, which breaks unrelated work on the Mac the moment 6b installs. Forks inherit the parent conversation (D/sub-agents.md:1095) yet are keyed by their own agent_id. Internal agents fire with an empty `agent_type` (D/hooks.md:2593-2595 via F/docs.md:59). F/prototype.md:28 (project/user name collisions, "first hit wins") and :31 (frontmatter names a skill that cannot actually be preloaded: `disable-model-invocation` skills cannot be, D/sub-agents.md:625; list capped at 32 names, :623) are also unaddressed.
- Fix: before the spike, a read-only fact task lists every agent type on this Mac (user, project, plugin, built-in) with its tools and `skills:`; U9 gets live cases for a built-in, a plugin agent, a fork and an empty agent_type; 6b-7 is rewritten with the real count and the exemption options (exempt agent types, required set per agent type, or no gate for helpers).

**C-B5. The "tell" never reaches helpers, and the record's own design for that was dropped.**
- plan.md:38-41 (fact 6: the prompt-time check "did not fire for the helper") and the Piece list (plan.md:62-64) never use SubagentStart.
- Evidence: R:271 "Helpers: same gate keyed by agent_id, skill named at SubagentStart." D/hooks.md:2568-2572 (via F/docs.md:58): SubagentStart may return `additionalContext`, "added to the subagent's context at the start of its conversation". Without it, a helper that has the Skill tool is only told by a refusal, and Q1 ("Both": tell, then refuse; I:39) is not met for helpers; Q11 "Every turn" (I:49) also names helper reports. No U item tests SubagentStart additionalContext.
- Fix: add it to U9 (SubagentStart returns the tell; helper reads it; measure that it calls the skill first) and to Piece 1.

**C-B6. Only two of the router's scripts get a crash/timeout/bad-output test; a failing recorder or reset script fails open or locks the agent out, silently.**
- plan.md:93 (U2) covers "the prompt-time check and the before-tool check" only. Section 7 (plan.md:165, :174) covers the gate and "state file missing or corrupt". Not covered: the after-tool recorder, the session-start reset, the typed-command recorder, the SubagentStart credit.
- Evidence: if the recorder crashes after a successful Skill call, the skill is loaded but never recorded, so the gate refuses for ever (the agent can re-call Skill, which is always allowed, but the recorder crashes again). If the reset script fails, SessionStart "can't block" (D/hooks.md:1169 via F/docs.md:80), so a stale record stays and the gate lets calls through after compaction: a silent fail-open, against Q8 (I:46) and AGENTS.md "nothing fails silently". `onFailure` is not a guard for SessionStart (cannot block) and PostToolUse has already run the tool (F/docs.md:71). Plain-text stdout and empty output on exit 0 are not failures (F/docs.md:49; D/hooks.md:947), so a gate bug that prints text or `{}` and exits 0 is an allow.
- Fix: extend U2 to every router script and to more variants (exit 1, exit 2 with no JSON, plain-text stdout, empty stdout, valid JSON of the wrong shape such as `permissionDecision` at top level, interpreter not found); require the gate's only exit-0-empty path to be an explicit allow branch; make a recorder or reset failure visible to Jackson (stderr and a marker file the gate checks, so the next gate call refuses with the cause).

**C-B7. U3 and U9 pass tests cannot be observed under the run form the plan uses.**
- plan.md:94 (U3a "each Q6 tool passes", hand-back), :100 (U9 "its hand-back still passes"), :86 and spec.md:28 (`--permission-mode acceptEdits`).
- Evidence: D/tools-reference.md:53 "`SubagentHandback` ... Provided only in auto mode"; D/hooks.md:1928 says the same. In an acceptEdits run no helper has the tool, so the pass condition is unreachable and the test reports FAIL or NOT ESTABLISHED for a reason that has nothing to do with the router. Likewise AskUserQuestion and ExitPlanMode may not be callable in `-p` (plan.md:102 only says "names seen").
- Fix: add an `--permission-mode auto` variant for the hand-back cases (state that auto mode needs his say-so if it changes classifier behaviour), mark tools that `-p` cannot offer as app-only in section 5's list, and make U3a's pass test "each tool the run offered passes".

## MINOR

**C-M1. Required set: where the gate learns what to require is not designed.** plan.md:62-64 and :113 (spike_tell hard-codes spike-skill-a). The prompt-time pick must reach the gate by a state file, per prompt, per session; staleness, a crashed tell and a replaced pick are not in section 7. Fix: add a row and a U4-style test for the hand-off; key it by prompt_id (shared across a turn, F/probe-logging.md:13).

**C-M2. Parallel calls: U4 tests the record, not the gate's decision (prototype weakness 1).** plan.md:95 pass test "record holds the skill once and parses". In a batch of Skill + Read, Pre(Read) can run before Post(Skill); the Read is then refused (F/prototype.md:21). Fact 20 (plan.md:55) says parallel is unproven. Fix: add to U4 the pass test "the refused sibling is retried and succeeds; refusal of one call does not cancel the others", and a variant with 5 sibling Reads and no skill loaded.

**C-M3. Reply-end "never let it through" is a finite number (R:290).** plan.md:97 (U6b: value 20, M7), :168. After the raised limit, Claude Code still overrides the next block and ends the turn (D/hooks.md:2746 via F/docs.md:89); nothing tells Jackson when that happens, and there is no worst-case cost for 20 Sonnet-checker loops. Also D/hooks-guide.md:1019 tells hook authors to exit early when `stop_hook_active` is true, which the router's script must NOT do. Fix: U6 records the override moment and what Jackson sees; ask whether an unlimited value exists (value format is unknown, F/docs.md:89); add a runaway-loop cost line to U8.

**C-M4. Shared send-back limit with his existing Stop checks is deferred to the app (plan.md:104, :175).** `--setting-sources project` hides his 5 Stop hooks and the Write|Edit gate (F/probe-logging.md:28). It can be simulated early in the practice folder: add two always-blocking stub Stop hooks to the U6 folder and count. Fix: add that variant to U6; the counting rule (per hook or per continuation) then comes from a run, not from fact 15's inference (plan.md:50, "at least three ... share the 8-in-a-row limit").

**C-M5. Matcher fallback breaks fail-closed (plan.md:94, PIVOT).** If the lookahead does not work, "try a matcher that lists only the tools to gate" leaves every tool not on the list (MCP tools, new tools, Workflow) ungated. That contradicts R:264/R:265 (everything else fails closed). Fix: PIVOT = gate `*` with a wrapper that cannot crash for exempt tools, and treat "interpreter cannot start" as the only residual lock-out risk, tested in U3.

**C-M6. Pre-tool gaps that no hook can close are not listed (F/earlier-work.md:239 trap 6).** `@`-referenced files and EndConversation never reach PreToolUse (D/hooks.md:1741). Fix: add a "cannot be gated" row to section 7 and tell Jackson.

**C-M7. Cost and time cover only the Sonnet checker (plan.md:99, :173).** Not measured: seven skills are 62,620 bytes together (wc -c of the 7 SKILL.md files under F/battery.md:70-79), loaded in every session and every helper that has the Skill tool; seven demanded calls are seven model turns before the first real tool use, while M12 sets 6 turns per run (plan.md:145); the gate adds a Python start to every tool call; re-calling all seven after each compact may itself trigger compaction (compaction keeps 5,000 tokens each within 25,000 total, F/docs.md:135). Fix: add a U item measuring turns, tokens and seconds for the 7-skill demand and the per-call gate overhead, and raise the turn limits.

**C-M8. U1a may never see a refusal.** plan.md:92: with the tell on, the agent may call the skill first, so "one refused call" never happens and the test reads NOT ESTABLISHED. Fix: run (a) twice, tell off (forces the refusal and shows the reason) and tell on (measures compliance, F/earlier-work.md live-test unknown 16).

**C-M9. Typed /skill details (prototype weakness 5; guarded by U1b, plan.md:92, :170).** Not tested: a stacked typed list (D/skills.md:701 "first skill plus up to five more"; whether UserPromptExpansion fires per skill is NOT IN DOCS, F/docs.md:68), the `command_name` form for plugin skills (see C-B2), and non-skill slash commands. Fix: add those to U1b.

**C-M10. The Sonnet checker's own tool calls and the full hook set are never run together.** plan.md:99 (U8) and :120 (own folder per item). Settings hooks run inside subagents (D/hooks.md:255), so a user-level gate may refuse the agent-hook checker's Read/Grep/Glob and the checker then fails; whether an agent hook's helper counts as a subagent is not in the docs. Also `last_assistant_message` may hold only the final text block (F/earlier-work.md live-test unknown 35, G2) so earlier claims in a tool-using turn go unchecked; SubagentStop (helper reports, Q9/Q11) is not in U6. Fix: add an integration folder (tell + gate + recorder + reset + checker installed together) before Checkpoint A, a multi-tool-turn case to U6c, and SubagentStop to U6.

**C-M11. Smaller prototype items with no home.** Weakness 2 is covered (U4 offline, 50 writers, plan.md:95). Weakness 9 (SubagentStart cannot block, D/hooks.md:2568): the refusal must carry the cause. Weakness 10 (hand-rolled frontmatter parser; plan.md:100 tests only 11 known files): require "unknown form = refuse and tell". Weakness 12 (agent_id reuse, `fork` source) is 6b-8 for `fork` only. Weakness 13 (stale records, charset, where the real record lives): the real record path is never named. Weakness 16 (hook cwd/HOME, F/earlier-work.md live-test unknown 25) is not carried. Weakness 17 (test limits: no plugin, failed-Skill or resume fixtures) is only partly met by the live U items. Fix: one line each in section 7 or as U9/U7 sub-items.

**C-M12. Stale docs after install.** plan.md:172 records run confirmation once, on one build (plan.md:184). Claude Code auto-updates; no re-run guard exists after Mac-wide install. Fix: keep spike_check.py as a re-runnable smoke test and note the version (2.1.316, F/env.md:4) it was proven on.

## Prototype weaknesses (F/prototype.md:21-37): coverage in plan.md

| # | Weakness | Status in plan.md |
|---|---|---|
| 1 | Parallel race | Partly (U4, plan.md:95; tests the record only). C-M2 |
| 2 | Concurrent appends | Covered (U4 offline, :95; row :164) |
| 3 | Record tampering | NOT covered. C-B1 |
| 4 | Pre-load without Post / success flag | NOT covered. C-B3 |
| 5 | Typed /skill never recorded | Covered by U1b (:92, :170); details C-M9 |
| 6 | Name mismatch, plugin prefix | NOT covered. C-B2 |
| 7 | Helper "required" ill-defined | Partly (6b-7 :155, row :163); scope wrong. C-B4 |
| 8 | agent_type collisions, plugin, built-in | NOT covered (:100 "plugin names need another lookup"). C-B4 |
| 9 | SubagentStart fail_closed is a print | NOT covered. C-M11 |
| 10 | Hand-rolled frontmatter parser | NOT covered. C-M11 |
| 11 | Credit from file, not from what loaded | NOT covered. C-B4 |
| 12 | Resume/clear/compact sources, agent_id reuse | Partly (U7 :98, 6b-8 :156). C-M11 |
| 13 | Stale records, charset | NOT covered. C-M11 |
| 14 | Allow-list holes, "loaded not followed" | Partly (Q10 held, 6b-2 :150) |
| 15 | Required is global not per turn | Covered as open (6b-1 :149) |
| 16 | Hook cwd/HOME, timeout kill semantics | Partly (U2 :93 timeout). C-M11 |
| 17 | Test limits | Partly. C-M11 |

## Checklist list for part C (review-checklist.md:27-39), one line each

- Gate locks out Skill or reach-him tools: guarded (U3, :94, row :162); but see C-M5, C-B7.
- Preload helpers refused for ever: open (row :163) but scope wrong. C-B4.
- Two calls racing: guarded for the record only. C-M2.
- Script crash/timeout/bad output: guarded for two scripts only. C-B6.
- Compaction and session start: guarded by U7 (:98); reset failure not. C-B6.
- Skill that can't be found: gate side not tested. C-B3.
- Send-back limit overridden: raised to 20, residual hole unstated. C-M3, C-M4.
- Turns he didn't type: tell covered; helper tell missing. C-B5; app part in 6a (:104).
- Typed /skill: covered. C-M9.
- Map miss: row :171, tested in Piece 1.
- Stale saved docs: row :172. C-M12.
- Cost and time per turn: checker only. C-M7.

## Extra failure modes searched and found already handled (no action)

- Broken gate also refusing the Skill tool: handled by U3c/d (:94), in-script allow list plus matcher (:162).
- Typed /skill never recorded then everything blocked: for the main thread the agent can still call Skill (always allowed), so it is recoverable unless the recorder is broken (C-B6).
- Existing Mac-wide Stop hooks sharing the limit: listed (fact 15, :50; row :175) but only deferred. C-M4.
