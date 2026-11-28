# Round 1, Part G: prototype attacked (2026-11-06)

Target: copy of the throwaway prototype, attacked in /private/tmp/claude-501/router-proto-attack/ (common.py, record.py, gate.py, test_proto.py copied byte for byte; the original in /private/tmp/claude-501/router-proto/ was not touched, listing checked after the runs).
Attack scripts (rerun with `cd /private/tmp/claude-501/router-proto-attack && python3 run_attacks.py` and run_attacks2.py, 3, 4): attack.py (harness), run_attacks.py, run_attacks2.py, run_attacks3.py, run_attacks4.py. Raw outputs saved: attack_out_1.txt, attack_out_2.txt, attack_out_3.txt, attack_out_4.txt (same folder).
Inputs: the real hook lines in checks/2026-11-06-skill-router-facts/probe-logs/ (PreToolUse, PostToolUse, SessionStart, SubagentStart), changed only in the field named in each attack. A "synthetic" tag means I edited a real line into a shape the probe never produced.
Every command ran with `ROUTER_RECORD_DIR` set to a fresh folder inside the attack folder (common.py:4 defaults to the ORIGINAL router-proto/records, so an unset variable would have written outside the copy). Gate command in all rows: `python3 -I gate.py --required probe-skill`, event on stdin, exit code and stdout captured. Hook rule used to judge a result: exit 0 with a deny JSON blocks; exit 2 blocks; any other exit code or no output is a non-blocking error and the call goes ahead unless `onFailure: "block"` (hooks-build/research/source/hooks.md:784, :788-792, :944-949) ˢʳᶜ.

Counts: 3 blocking, 5 minor. Always-allowed tools: refused only by wiring errors (G-7), never by input shape with a correct command.

## A. Successful attacks, "must refuse" call was ALLOWED

### G-1 (blocking) An empty or missing `--required` allows every call
- gate.py:14 `ap.add_argument("--required", default="")`, :15-16 empty list, :27 `missing = []` so no deny.
- Input: real PreToolUse Read, main thread, session 04ec40c1-..., nothing recorded.
- Commands and outputs (attack_out_1.txt, group R):
  - `python3 -I gate.py` -> rc=0, stdout empty -> ALLOW
  - `python3 -I gate.py --required ''` -> rc=0, stdout empty -> ALLOW
  - `python3 -I gate.py --required ','` -> ALLOW
  - `python3 -I gate.py --required ' '` -> ALLOW
  - `python3 -I gate.py --required probe-skill --required ''` (last flag wins) -> ALLOW
  - control `--required probe-skill,` -> DENY (rule held)
- Broke the rule: yes. prototype.md says "Any error (... bad args ...) = deny"; these are not errors, they are a no-op gate. A shell variable that expands to nothing (`--required "$SKILLS"`) turns the whole router off silently.
- Fix: exit-deny when the parsed required list is empty (make `--required` mandatory and non-empty).

### G-2 (blocking) A helper event with no `agent_id` is treated as the main thread
- gate.py:22 `subject = ev.get("agent_id") or "main"`, record.py:48 same default for the recorder.
- Setup: main thread of session d332ac86-... recorded `probe-skill` (real PostToolUse Skill line with session_id swapped to R2); helper (agent a0f88e16a4149a732, agent_type probe-helper) has no credit.
- Control H0: real helper Read (agent_id present) -> DENY (rule held).
- H1: same real helper Read, only the `agent_id` key deleted (agent_type still `probe-helper`) -> rc=0, stdout empty -> ALLOW. Broke the rule.
- H2: both `agent_id` and `agent_type` deleted -> ALLOW.
- Also ALLOW for `agent_id` = null, "", 0, false (C1, on a session-R1 copy of the helper shape).
- H3 (reverse direction): a helper's PostToolUse(Skill) with `agent_id` missing -> record.py writes it under "main"; then a MAIN-thread Read in the same session -> ALLOW. The helper's load unlocks the main thread.
- C3: `agent_id` = "main" literal also collides with the main subject -> ALLOW. (Real ids are hex, F/probe-logs, so this one needs a forged id; listed for the sentinel clash.)
- Is the missing-id shape real? Not shown in the probe: F/probe-logging.md:14 only shows ids present for helpers. The plan lists Workflow-started helpers as NOT ESTABLISHED (plan.md:55 item 20, task U5), so the shape is open.
- Fix: absent/empty agent_id with an `agent_type` present (or any non-string id) = deny; keep "main" only when both keys are absent, and store the main subject under a value no hook can produce.

### G-3 (blocking, plan gap) The record is a plain file; one appended line unlocks the gate
- Input: R1 file `records/<sid>.jsonl` holding `{"session_id":"<R1>","agent_id":"main","skill":"probe-skill"}` written by something other than record.py. Gate -> ALLOW (F1).
- What did NOT work (rule held): line stored under another session's file (F2), file named R1 but line says R2 (F3), file named R2 but line says R1 (F4), wrong types / null / list / missing key / garbage / trailing NUL (F5). All DENY.
- Who can write it: the main thread can forge helper credit as soon as it is allowed one Bash/Write (main only needs the skill loaded, which is a free Skill call). So "recorded for that session and agent" is only as strong as write access to the record folder. Nothing in plan.md or spec.md mentions tampering (grep for tamper|forge|signed|writable over both files: no match) ˢʳᶜ; prototype.md lists it as weakness 3 only.
- Fix: keep the record where no gated tool path reaches it and say so in spec boundaries, or record `tool_use_id` + transcript line and have the gate verify against `transcript_path`; at minimum list it as an accepted open risk with Jackson's yes.

### G-4 (minor) Failed or mismatched Skill loads are credited (recorder trusts `tool_input.skill`)
- record.py:43-47 never reads `tool_response`.
- N3 (synthetic): PostToolUse Skill with `tool_response` = {"success": false, "error": "Unknown skill: probe-skill"} -> recorded -> gate ALLOW.
- N4 (synthetic): `tool_input.skill`="probe-skill" but `tool_response.commandName`="some-other-skill" -> ALLOW.
- N5 (synthetic): no `tool_response` key at all -> ALLOW.
- Whether PostToolUse fires at all for a failed Skill call is NOT ESTABLISHED (only the success line is in the fixtures, PostToolUse.jsonl); the saved docs route failures to a separate event, so this may never trigger. Plan fact 2 (plan.md:37) states only the success shape, and no U item tests a failed Skill call.
- Fix: require `tool_response.success is True` and `commandName == tool_input.skill` before appending; add a failed-load fixture to the practice test.

### G-5 (minor) Credit comes from the helper FILE, not from what the helper received
- H6: SubagentStart for `agent_type` "general-purpose" with a project file `.claude/agents/general-purpose.md` that lists `skills: [probe-skill]`; helper never called Skill -> helper Read ALLOW. (Whether Claude Code would load that file for that name is not established; if a built-in or plugin agent of that name wins, the credit is false.)
- Parser misreads that credit names the file never meant (all run through record.py SubagentStart, attack_out_2.txt group 10):
  - `skills: ["a,probe-skill"]` (one quoted name) credits `a` and `probe-skill`.
  - a line `skills: [probe-skill]` at column 0 inside a multi-line quoted `description:` is credited (real YAML meaning not checked: no PyYAML here; inferred).
- Fix: parse with a real parser on the exact file Claude Code loaded (agent_id's transcript), or reject anything not matching the two known forms and list the names back to Jackson at install.

### G-6 (minor) A killed, timed-out or undeployed gate allows the call
- SIGTERM mid-run (135 MB valid record file, gate killed after 0.4 s): rc=-15, stdout empty -> ALLOW (8b). SIGKILL: rc=-9 -> ALLOW (8c).
- `gate.py` copied without `common.py`: rc=1, traceback only -> ALLOW (8f). `python33 -I gate.py` (typo in the command): rc=127 -> ALLOW (8g). stdout closed (`>&-`): print is silently dropped, rc=0 -> ALLOW (8d; contrived).
- Confirms prototype.md weakness 16 by run and by hooks.md:784/:944-949 ˢʳᶜ. The deny path depends on printing JSON and exiting 0; the safer shape is exit 2 on any denial plus `onFailure: "block"`.
- Plan coverage: partial, U2 (plan.md section 5) tests crash, sleep and bad output with `onFailure: "block"`; it does not list "script missing / interpreter missing / import error" or SIGKILL variants.
- Fix: add the missing-file and import-error variants to U2 and make the gate deny with exit 2 (stderr = reason) so one fewer path depends on JSON.

## B. Always-allowed tools refused

Correct command, real shapes: never refused. Skill, AskUserQuestion, ExitPlanMode, ToolSearch, SubagentHandback each ALLOW with nothing recorded, with a helper-shaped event, with no `session_id`, with only `{"tool_name":"Skill"}`, with a 20 MB tool_input, and with 100000-deep nested arrays (A1, L3, L4).

### G-7 (minor) A wiring error refuses the always-allowed tools too
- argparse and JSON parsing run before the allow-list check (gate.py:13-19).
- L1: real Skill event, `python3 -I gate.py --required probe-skill --bogus` -> deny "router gate error (fail closed): SystemExit: 2".
- L2: `python3 -I gate.py --required` (no value) -> deny for Skill.
- L5/L6 (synthetic, not real shapes): a leading BOM or a trailing second JSON document also deny a Skill event.
- Broke the rule: yes, but only on bad wiring or non-real input; with the right command it never fires. Plan coverage: U3c (plan.md section 5) tests a crashing gate locking out Skill; the wiring-error case is the same class.
- Fix: read `tool_name` with a tolerant first pass and allow the five names before argparse errors count; or accept that bad wiring locks everything and test it as U3c.

## C. Tried and the rule held (no break)
- Names: skill, SKILL, " Skill", "Skill ", "Skill\n", fullwidth, zero-width, mcp__x__Skill, "toolsearch", non-string names -> all DENY with nothing recorded (A2, A2b).
- session_id: "..", ".", "../x", "a/b", "a\\b", "x\n", NUL, "é", fullwidth, empty, 129 chars, ".hidden", "x y", "x;y" -> DENY, no file written outside the folder (group S). Case: record for "abc" and gate for "ABC" -> DENY (S2, exact match inside the file).
- Forged lines for another session or with wrong types (F2-F5). SessionStart for another session leaves R1 intact (X1). SubagentStart with agent_id "main", "" or null does not credit the main thread (C6). Helper's own load does not credit main (C4).
- Concurrent writers: 50 parallel record.py, 50 valid lines; 20 parallel with 200 KB names, 20 valid lines (9a, 9b).
- Size: 135 MB record file read in 1.7 s, 100 MB tool_input in 1.0 s (no timeout hit).
- Unicode / whitespace lookalike skill names never credit (group N); they are over-refusals, below.

## D. Over-refusals found (liveness, not a bypass; all minor, one finding)

### G-8 (minor) Cases where a legitimate, loaded skill is still refused
- Exact string match only: `plugin:probe-skill` recorded vs `probe-skill` required, "Probe-Skill", " probe-skill", "/probe-skill" all DENY (group N); also required `plugin:probe-skill` with bare `probe-skill` loaded (N2). Plan has no item for plugin-prefixed or aliased skill names (the only `plugin:` item is for helper names, U9).
- One corrupt line anywhere in the file denies for the session, even with a valid line after it (F6).
- Case-insensitive APFS: SessionStart for "ABC" deletes the record of "abc" (S3).
- SessionStart from any source (X2 compact) and from the main thread wipes helper credit too (X3); plan U7 covers reset but not helper credit.
- Block-style `skills:` with a comment line silently credits nothing or a truncated list, no fail_closed message; inline list with a trailing comment, a BOM, `skills: null` and a duplicate key (first wins) give fail_closed or under-credit (attack_out_2.txt group 10). U9 offline tests only the 11 Battery files (plan.md section 5).
- Fix: normalize names through one table (listed in the map file), write the record one line per file, and print the unparsed `skills:` forms at install.

## E. Plan coverage: successful attacks the plan does not guard or test
Read plan.md in full (187 lines), checked against sections 3, 5 (U1-U9, tasks 0.1-0.10), 7, 8.
| Attack | Guarded or tested in plan? |
|---|---|
| G-1 empty / missing `--required` | No. Task 0.2/0.3 tests derive from Q numbers and the crash modes; no test for an empty required list. |
| G-2 missing or empty `agent_id` treated as main | No guard. U5 only logs whether ids appear for Workflow helpers; task 0.3 says the gate "reads the record by session_id and agent_id" with no rule for a missing id. |
| G-3 record tampering | No. Not in section 7 pre-mortem, section 8 risks or spec boundaries (grep, no match). |
| G-4 failed / mismatched Skill load credited | No. Plan fact 2 (plan.md:37) records success:true only; no failed-load test. |
| G-5 file-based credit mismatch | Partly: U9 live checks a preloaded vs bare helper; not a shadowed or built-in name. |
| G-6 kill / missing file / import error | Partly: U2 covers crash, sleep, bad output. Missing-file, interpreter-missing and SIGKILL variants are not named. |
| G-7 wiring error locks out Skill | Partly: U3c (crashing gate vs Skill). |
| G-8 name matching, corrupt line, parser edge | No (plugin-prefixed skill names have no item). |

## F. Not run
- No live `claude` run, so nothing here shows what Claude Code does with a deny JSON, with a missing `agent_id`, or whether PostToolUse fires for a failed Skill call; those stay practice-test items.
- PyYAML absent, so the YAML-meaning claims in G-5 are inferred.
