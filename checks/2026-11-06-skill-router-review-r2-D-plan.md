# Round 2, Part D (Battery rules) + S1, S2 + plain-words rule, reviewing plan.md (draft 2)

Reviewer: Part D, round 2. Files read in full: review-r2-contract.md, B/AGENTS.md (115 lines, including the new rules at lines 89-115), plan.md (209 lines), review-checklist.md (72 lines), the round-1 D receipt. Also opened: the record R (lines 253-329), the current ~/.claude/settings.json (parsed), the facts folder, the rubrix backup folder. Read-only except this file.
Paths: B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness; plan.md = B/docs/specs/2026-11-06-skill-router/plan.md; F = /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-06-skill-router-facts; R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md.

Counts: blocking 9, minor 9.

## Round-1 Part D blocking items: status
- D-B1 (plain words): NOT fixed in substance. A Words list was added (plan.md:14-17 plus spec.md Words), which is the right shape, but many technical terms remain unexplained. See R2-B5.
- D-B2 (question rules): NOT fixed. Q1 to Q3 and H1 to H9 are still one list, and "No default is suggested" (plan.md:165) still goes against B/AGENTS.md:87. See R2-B4.
- D-B3 (prototype "not built"): fixed (plan.md:44 and fact 19 carry F/prototype.md).
- D-B4 (red team and script checks): fixed in form (F/draft2-selfcheck/red-team.md, draft2-selfcheck-output.txt S1-S10 PASS). Note: the record says the red-team run used the outside reasoning service without his yes (R:316, "Must tell him"); nothing in plan.md tells him. Minor R2-m9.
- D-B5 (commands not run): mostly fixed (F/draft2-selfcheck/commands-run.txt, 228 lines, stand-ins). Four command forms were still not dry-run. See R2-m4.
- D-B6 ("only under P"): fixed (plan.md:74 and Q1 at :166 name E and the receipt).
- D-B7 (helper model/effort): fixed (plan.md:94-95 haiku/low stand-ins; :73 `--model sonnet --effort low`; owners all name model and effort). `--effort` exists: F/claude-help.txt:84.
- D-B8 (fail closed): fixed by the overall rule at plan.md:69 (cites B/AGENTS.md:75, correct line).

## BLOCKING

### R2-B1. Stale facts: his Mac-wide checks were changed after the draft was written; section 5, fact 15, H7 and the Piece 8 row now state things that are false
- Where: plan.md:40 (fact 15), :60 (Piece 8 "stand-in copies of his existing checks (section 5)"), :125-131 (section 5, whole), :131 ("hides all of these"), :199 (H7), :129 ("G/gauntlet-gate.sh:15-16").
- Evidence: I parsed /Users/andre.richardson/.claude/settings.json just now. It holds 7 checks: Stop x2 (claude-notifier-on-stop.js, battery-harness/tools/check_commands_run.py), PermissionRequest notifier, PreToolUse AskUserQuestion notifier, UserPromptSubmit notifier, SubagentStop notifier, SessionStart tap. There is NO Write|Edit check and only 2 reply-end checks. The record says the 4 rubrix hooks were removed with his yes (R:321 "4 hooks from settings"), and the dead gate folder was moved (R:326; ~/.claude/rubrix-gates no longer exists, `ls` fails; F/../backups/rubrix-removal-2026-11-06/MOVED.tsv). Plan fact 15 says "five reply-end checks, a before-action check on Write|Edit, and five other checks" (:40), section 5 describes rows for three rubrix reply-end checks and the gauntlet gate, and H7 asks how to retire checks that are already gone. B/AGENTS.md:113-115 ("Rubrix is retired") and :23-27 (no non-facts) apply. Also `G/` is not in the path roots (plan.md:6-12), so "G/gauntlet-gate.sh" is an undefined root pointing at a file that has been moved.
- Fix: re-read settings, rewrite fact 15 and section 5 to the 7 current checks (the Write|Edit row goes; the reply-end row becomes the notifier plus check_commands_run.py, which can send a reply back: `{"decision":"block"` in F/env.md:19), delete H7 (record it as done, R:321/R:326), and change Piece 8's "stand-in copies of his existing checks" to the current ones.

### R2-B2. Wrong line cites for the rubrix rule
- Where: plan.md:129 (twice) and :199 cite "B/AGENTS.md:103" for "rubrix is retired" / "no rubrix rule, check or gate may be where it can steer or block an agent". Spec.md:102 cites the same line (outside this part, same fault).
- Evidence: `sed -n 103p B/AGENTS.md` is the "Small pieces" rule text. The rubrix rule is lines 113-115 ("### Rubrix is retired"). I listed every B/AGENTS.md:N cite in plan.md and spec.md against the file: all others land on the right rule (:23, :31, :35, :39, :43, :47, :51, :55, :59, :63, :71, :75, :87, :91, :95, :99); only :103 is wrong for its use.
- Fix: cite B/AGENTS.md:115 (or :113-115). Note: AGENTS.md has grown since draft 2; rerun the cite check after each AGENTS.md change.

### R2-B3. Two questions his words already answer are still asked or marked open (B/AGENTS.md:63 "never asked again")
- Where: (a) plan.md:145 ("Helpers that are not Battery's cannot satisfy the lock ... OPEN: H3"), :184-187 (H3), :57 (Piece 5 "Waits on ... H2, H3"), :41-42 (facts 16-17 are fine as facts). (b) plan.md:199-202 (H7, see R2-B1).
- Evidence: R:315 (`sed -n 315p R`): On "Add-on helpers ... What should happen to them?": "Both". Add-on helpers that cannot call skills are refused and he is told which one got stuck; work moves to Battery and built-in helpers; the refusal names the Battery or built-in helper to use instead. H3's options A (gate only Battery's 11, others run unchecked) and B (gate every helper, "Fix: none found") ignore that answer; option A is the opposite of "refused and he is told". The plan also has no piece, task or test for the part he asked for: the refusal text naming the helper to use instead. B/AGENTS.md:47 requires a test for each thing he asked for. Spec.md:29 also lacks it.
- Fix: delete H3 and the OPEN mark; record "Both" (R:315) in section 1 and in the pre-mortem row; add to Piece 4 (refusals) a line for it, and add to the practice test an item or a sentence in U7 that checks the refusal names the helper to use; remove H3 from the Piece 5 "Waits on".

### R2-B4. Question rules still broken: not one per message, no suggested default, and the plan cites private memory as its source
- Where: plan.md:165-209 (section 7); plan.md:23 and :165 ("M:28 and M:38"); plan.md:167, :168 (Q1 option B is free text).
- Evidence: B/AGENTS.md:39 "one question per message"; plan.md:165 says "Q1 to Q3 are asked now; H1 to H9 ... options are listed now", so three questions go in one message. B/AGENTS.md:87 "Write each as a real question, with short answer choices and a suggested default, so one word answers it." Plan.md:165 says "No default is suggested" and cites "M:28 and M:38". `M` is not in the Path roots (plan.md:6-12). `sed -n '28p;38p'` of /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory/MEMORY.md gives the "No guesses, ever" and "Questions are multiple choice" index lines: that is private memory, and B/AGENTS.md:99 says nothing lives only in private memory. So the plan deviates from a Battery rule on the strength of a file the rule says should not hold rules, and does not tell him of the clash (B/AGENTS.md:91 "A rule is a requirement"). Q1 option B ("start with changes you name") is free text, against the multiple-choice rule the plan itself cites. His own complaint (R:313: "three decisions that are waiting on me, but then questions for you say that there are no questions") is the same family of fault.
- Fix: ask Q1 alone first (Q2, Q3 only after Q1 is yes); put the AGENTS.md:87 versus memory clash to him as its own question, since a default is my pick (B/AGENTS.md:63); copy the two memory rules into the workspace and cite those, defining the source in Path roots; make Q1's option B a choice list.

### R2-B5. Plain words: many technical words are used with no meaning given (his rule: "non tech lang only", R:289; B/AGENTS.md:31)
- Where / evidence: I checked each word against both Words lists (plan.md:14-17, spec.md Words). Not defined anywhere, with line numbers from `grep -n`:
  - exit 2 / exit 0: 32, 69?, 98, 100, 129, 147 (also "the exit-2 rule" in Q1, :166)
  - headless: 16, 37, 67, 83, 111, 119, 148
  - permission mode names / auto mode / auto-permission run: 37, 81, 107, 170-171 (acceptEdits at 81, 107)
  - session flag: 78; "JavaScript pattern": 35; interpreter / "wrong interpreter name": 80, 157; process group: 96; "timed out": 97
  - raw field and tool names: `Skill` (27), tool_use_id (28), prompt_id (29, 176), agent_id and agent_type (30-31, 184), `Agent` (30)
  - JSON: 20, 93, 95, 97, 99, 101 and on (about 16 lines); LOGDIR (93); plugin (about 13 lines); Workflow (45, 113, 173-174)
  - tamper (used in headings and tables, never defined), look-alike (87, 206), forged (44, 86, 89, 115), race (137), "50 writers" (73, 82, 100, 111), offline / live (82, 111), allow list (102-103, 166), deny rules (22, 87, 138), regression/"turn limit", PROCEED / PIVOT / STOP (66, 69; no meaning given), "timebox" (71)
  - questions section: Q1 line 166 ("exit-2 rule", "allow list", "25-refusal test", "template", "model and effort flags"), Q2 (170-172), H1 ("`prompt_id`", "task-list signal", 176), H3 (`agent_type`, 184), H6 (/private/tmp, "ignore list", 196-198). These are exactly the lines he must answer.
  - Plan.md:14 says "Words (beyond the Words list in spec.md)": the plan depends on a second file for meanings, so a reader of plan.md alone meets undefined words. B/AGENTS.md:31 asks for the meaning in the same sentence.
- Fix: add every term above to the Words list in plain language (or replace it: "refuses with a stop code" for exit 2, "runs with no screen" for headless, and so on); keep raw field names only inside backticks after a plain description; rewrite section 7 first, since it is what he reads and answers.

### R2-B6. S2: tasks read outputs of tasks that are not in their "Needs" chain
- Where: plan.md:93-118 (Needs lines), Reads lines for tasks 0.8, 0.9, 0.10, 0.11, 0.13.
- Evidence (read from the plan): Needs are 0.1:Q1; 0.2:0.1; 0.3:0.1; 0.4:0.1; 0.5:0.1; 0.6:0.5; 0.7:0.5,0.6; 0.8:0.4,0.7; 0.9 to 0.13:0.8. Following the chain, task 0.8 depends on {0.1,0.4,0.5,0.6,0.7}. But 0.8 reads P/run_card.py (made by 0.3, plan.md:96, :108), and 0.9, 0.10, 0.13 read P/run_card.py as well (:109, :111, :118). 0.9 reads P/plugin/spike-plug/.claude-plugin/plugin.json (made by 0.2, :95, :109) and 0.11 reads both helper files made by 0.2 (:114). Tasks 0.2 and 0.3 are in no other task's Needs, so nothing makes them run before their outputs are read. Checkpoint 0-a (:106) says "re-run the checks of tasks 0.3 to 0.7 before a live run" but 0.2 is not in it either.
- Fix: set 0.8 Needs to "0.2, 0.3, 0.4, 0.7" (0.9 to 0.13 then inherit), and add 0.2 to Checkpoint 0-a.

### R2-B7. Tests do not all name a source that is his ask, and reviewer or author ids are not marked "(mine)" (B/AGENTS.md:47)
- Where: plan.md:76-89 (Source column of U1 to U12), :100 (task 0.5 Accept).
- Evidence: B/AGENTS.md:47: each test "names its source: the decision number, the spec or user-story section, or his quoted words. A test of a detail you chose yourself is labeled as yours." The Source column holds round-1 finding ids and prototype ids that the plan itself defines as such (plan.md:17: "C-, P and G- = round-1 finding ids"): U1 "C-B2, C-B3, P6", U5 "P1, P2, C-M2", U6 "Q8, P12", U8 "P5, C-M9", U11 "C-M7", U12 "G-1, G-2, G-3". Only Q numbers and R lines are his. U5, U8, U11 and U12 have no Q or R source at all and no "(mine)". Task 0.5 (:100) requires `# Source:` on each test and counts them with grep (:100 Check), but the count proves a line exists, not that it names an ask; "a G number" is accepted as a source.
- Fix: for each U row, name the Q or R line the test protects (U5 and U12 protect Q1 "Both", R:247 lock; U8 protects Q11/R:297 typed forms) or label it "(mine)"; make the 0.5 check also fail on a Source that is not Q, R or "(mine)".

### R2-B8. New rule "Small pieces, never the whole thing at once" (B/AGENTS.md:101-103) is not met
- Where: plan.md:91-122 (tasks 0.1 to 0.14), the roadmap rows at :52-62 (Pieces 2, 3, 4, 8), and nowhere in the plan is the rule named.
- Evidence: B/AGENTS.md:103: "one piece is one problem or one small change in one file, with a test that fails first. Pieces in the same file run one after another ... A review covers one file per run. ... a function over 40 lines is split ... one function per task"; "using the planning-and-task-breakdown, incremental-implementation and sequential-thinking skills at least". Task file counts, read from the plan: 0.1 writes 4 files, 0.2 writes 5, 0.3 writes 4, 0.5 writes 4, 0.6 writes 3 scripts (spike_common, spike_gate, spike_record), 0.7 writes 3 scripts, 0.8 to 0.13 each write 2 cards plus 2 evidence folders and each task handles two items (U3+U4, U1+U2, U5+U6, U8+U9, U10+U11). `grep -n -i "incremental\|sequential" plan.md` finds nothing; only the planning skill is cited (plan.md:3, :91). No function-size limit is stated for the practice scripts or for Pieces 2 to 4. The reviewer step in 0.15 reads results.md plus the whole practice-copy folder in one run.
- Fix: split 0.1 to 0.7 into one task per file (one problem, one test), with 0.6 and 0.7 one script per task; give each U item its own task; state the 40-line limit and one-file-per-review for every build task; cite incremental-implementation and sequential-thinking (name the skill files used) in the header.

### R2-B9. The record of his answers lives in a home-folder plan file (B/AGENTS.md:99), and the whole plan rests on it
- Where: plan.md:9 (R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md), and every "R:nnn" cite (over 40).
- Evidence: B/AGENTS.md:99: "Nothing lives only in the agent's private memory, home-folder plan files, or temporary folders" and his words "There should be nothing in your root folders, your private files, your temp folders". R is exactly such a file and is the only copy of his answers (including R:315 above, which is why R2-B3 happened: the answer sits in a file the draft's drafter did not rely on). A successor opening the workspace does not find it.
- Fix: copy R into the workspace (for example B/docs/intent/ or J/checks/), cite the copy by line, and state in the plan that the home-folder file is the source until the move; or put the move to Jackson as a question if copying needs his yes.

## MINOR

### R2-m1. Fail first not shown for tasks 0.3 and 0.4
- plan.md:97 (0.3 Accept: "test file was written first ... and is unchanged at the end"), :99 (0.4). `cmp test test.before` proves the file did not change; it does not prove the test failed before the tool existed. Task 0.5 does this right (:100 "run with no scripts present, every test fails"). Fix: add to 0.3 and 0.4 a check that the test fails with the tool file absent (a command, output saved).

### R2-m2. S3: four command forms were not dry-run against stand-ins
- Evidence: F/draft2-selfcheck/run_commands.sh runs cmp, grep -c, find, grep -L forms, but not: `... 2>&1 | grep -c 'broken copy caught'` (plan.md:103), the equality of two `grep -c` counts (:101), the `spike_check.py --evidence ... --item Un` form (:108-118; the flags are not even listed in task 0.4's Accept at :98-99), and `find ... | sort` (:93; the stand-in ran `find` without `sort`). Fix: add stand-in runs for these four and save the output; list `--evidence` and `--item` in 0.4's Accept.

### R2-m3. Checkpoint 0-a done by "me"
- plan.md:106. B/AGENTS.md:51: hand small tasks and lookups to a Sonnet or Haiku helper. Re-running five check commands is a small lookup. Fix: give it to a Haiku low helper with me auditing, like 0.14.

### R2-m4. P under /private/tmp holds eight hours of work until task 0.14
- plan.md:74 (copy to E only at 0.14), :71 (8-hour timebox). B/AGENTS.md:99 names temp folders; a crash before 0.14 loses all scripts and evidence. Fix: copy P to E after each checkpoint (not only 0.14), or place P in the workspace.

### R2-m5. Fail-closed rule's "tell Jackson" part not tested for a broken check
- B/AGENTS.md:75: "Every check you build reports its failure to Jackson, including when the check itself breaks." U3 (plan.md:80) passes when every variant blocks; it does not require that the refusal carries a readable cause that reaches him (fact 20 leaves "whether he sees a refusal reason" open). Fix: add to U3 "the text the agent receives names the failed check", or list it as app-only in E/results.md.

### R2-m6. Q1 bundles about a dozen of my picks into one yes
- plan.md:166. B/AGENTS.md:63 says a decision marked "(mine)" is a placeholder to cut out and put to him as a question. Q1 option A lets all picks stand in with one word. Fix: ask the few that matter (timebox, model/effort, cost) as their own question, and drop the numbers that do not need fixing (2 seconds, 50 writers, 30 bad inputs, 25 refusals).

### R2-m7. Waste: the router is built three times
- plan.md:102-104 builds throwaway gate/recorder/tell scripts "started from the prototype" (F/router-proto-copy already exists); plan.md:74 says practice code is never copied into B/tools, so Pieces 2 to 4 rebuild it again. B/AGENTS.md:83. Fix: say what the practice scripts must keep minimal (only what each U item needs) or reuse the prototype directly for U1 to U9 and write new code only for U12 fixes.

### R2-m8. Scripts' standard not stated for practice code
- B/AGENTS.md rules and the checklist (Part D) list stdlib-only `python3 -I` tools; `grep -n -i "stdlib" plan.md` finds nothing, though the checks all use `python3 -I`. Fix: add one line to the Piece 0 header: "all practice scripts use only the standard library and run with python3 -I (spec.md:73)".

### R2-m9. Red-team service used without his yes is not mentioned anywhere in the plan
- Record (R:316, "PROBLEM: the drafter ran the red-team skill through the outside reasoning service ... WITHOUT asking Jackson first ... Must tell him"). Plan.md:3 says "Reviewed by: nobody yet" and does not mention that F/draft2-selfcheck/red-team.md exists or how it was made. B/AGENTS.md:43 and :23. Fix: tell him at the top of the next reply, and note in plan.md:3 how the red-team ran.

## Rules checked and found OK (so the author does not re-open them)
- S1 owners: every task 0.1 to 0.15 names a model, effort and helper (plan.md:92-122); roadmap has an Owner column (:48-63); checkpoints name Jackson. Independence is explicit ("not B or C", helper N none of A to M).
- S2 inputs: every path read in tasks 0.1 to 0.8 exists now or is a named earlier output (I opened F/probe-logs/*, F/probe-logging.md, F/claude-help.txt, F/draft2-selfcheck/probe-helper.md, both fixtures, router-proto-copy/{gate,record,common}.py, attack_out_1.txt, spike-charter.md, both K skill files, unlock-research/anthropic.md: all present). The only S2 faults are the missing Needs in R2-B6.
- Helpers on Sonnet or Haiku with effort: all owners, stand-in helpers (haiku low, :94), run form (:73). Opus not used.
- Git and settings yes: Piece 0 non-goals (:70) and helper brief line (:72) carry "no git write, no settings change"; Piece 5 per-file yes; Piece 10 per-command yes with backup.
- Plan only to the next decision: Piece 0 in full task form, Pieces 1 to 10 as one-line rows naming what they wait on (:52-63); held questions deferred to Checkpoint A.
- Three drafts at most: this is draft 2; review-checklist.md round log shows round 1 only.
- Fail closed overall rule (:69) with the stop-and-tell step; skill-not-found exception cites R:264, correct.
- Independent check with receipt (0.15), unchanged-test `cmp` copies, fail-first for the router tests in 0.5.
