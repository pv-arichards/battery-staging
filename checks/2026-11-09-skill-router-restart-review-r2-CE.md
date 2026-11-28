# Review r2, parts C (pre-mortem) and E (plan shape): skill router restart plan.md, draft 2
Reviewer: fresh helper, read-only. Read in full: plan.md (75 lines), review-checklist.md, planning-and-task-breakdown/SKILL.md, r1-CE note. Also read: run_r2_a to e.py (greps plus the parts that write or run commands), model_plan.py (function list, I/O lines), gate.py, common.py in ATTACK; byte-compared ATTACK gate/record/common/test_proto with PROTO (all same); OLD/plan.md:114 (T1 to T12); listed ~/.claude/projects probe folder and F2. Did not run any attack script.

Result: FAIL
Blocking: 3

## Round-1 findings, part C and E: status in draft 2
- C1 no replay: FIXED in form (Task 2 exists, plan.md:38-39). See new B1: what it replays is not all PROTO.
- C2 insecure untested: FIXED in form (Task 3, :41). Enough only with the new minor items below.
- C3 partial-read guard: FIXED (:45 `Read: <file> lines 1 to N of N` compared to `wc -l`). Not enforced: each finding citing `file:line` (minor m6).
- E4 steps waiting on decisions: FIXED. Verdict, independent check, fix, other code are one line each (:49-54). Tasks 5-8 use my own High/Medium/Low (marked mine, :45, :75), acceptable.
- C5 stale docs: FIXED (Task 4, :43).
- C6 verdict rule mapping: PARTLY. :50 leaves the file-lines-to-Foundation mapping to "the rule he picks" (checkpoint, :74). Acceptable, one line.
- C7 independent check: FIXED (:51 finds its own problems first; FAIL goes back).
- E8 weak checks: Task 1 `test -s` added, Task 3 regex fixed. Task 4 and Task 3 still weak (m3, m4).
- E9 checkpoint every 2-3 tasks: NOT FIXED (m5).
- E10 overlap Task 7/Task 1: FIXED (Task 7 is now common.py).

## New findings (part, severity, plan.md line, evidence, fix)

B1. C, blocking, :38-39 and :60 and :45. Replays A and C do not run the prototype. run_r2_a.py line 3 does `from model_plan import *` and calls `gate(READ_MAIN, SEVEN, nb, LOG, m)` (model_plan.py:67, a model of the OLD plan's log-confirmation gate); run_r2_c.py uses `M.lock_naive` / `lock_normalised` (model_plan.py:106,118), a model of a lock PROTO does not have (the only real shell runs there are against files it builds in ./fs). Only run_r2_b.py (gate.py:22, record.py:29,50), run_r2_d.py (:30-31, partly a model: tell_required) and the prototype column of run_r2_e.py (:22,:33,:36) call the real gate.py/record.py by subprocess. Plan :60 says "High is defined by a replayed attack landing" and :39 says one row per attack, so an A or C row that "lands" on model_plan would mark PROTO High (or, if it fails to land, read as PROTO safe). Both mislead. Fix: Task 2 accept adds a column "ran against: PROTO real code | model of old plan design"; High needs a PROTO-real row; model rows are listed as design evidence only (no lock exists in PROTO, which Task 3 records as "none").

B2. C, blocking, :65 (guard "A helper edits files outside its output"). Guard is not real. Task 1 records a listing of PROTO and B/tools once, before any other task; nothing takes a second listing, and nothing hashes ~/.claude/settings.json, which his brief says must never change (:25) and which Task 1 reads. A compare "at Checkpoint A" has nothing to compare against. Fix: a script step run by me (not a helper) before Task 1 and again before Checkpoint A: `shasum` of PROTO/*, B/tools/*, B/.claude/agents/*, ~/.claude/settings.json, plus `find J -newer <marker> -type f` limited to paths outside F2 and S2; the two outputs must match and the newer-file list is empty. Saves F2/before-after.txt.

B3. E, blocking, :45 (Tasks 5 to 7 "Needs: Task 1"). Their acceptance requires each finding marked High when "a replayed attack lands on it" (:45), which needs F2/replay.md from Task 2. Only Task 8 lists Task 2. Dependency is wrong, so Tasks 5-7 could start in parallel with Task 2 and have nothing to cite. Fix: "Needs: Task 1 and Task 2" for Tasks 5 to 8.

## Minor findings

m1. C, minor, :39. Task 2 can still be unsafe or impossible only in small ways; checked and answered here, not blocking. Replay is possible without a live Claude run: no run_r2 script calls `claude` (grep: no match); the inputs are saved probe logs read from FACTS/probe-logs and FACTS/draft2-selfcheck/fixtures (model_plan.py:10-12) and run_r2_a.py:48 reads ~/.claude/projects/-private-tmp-claude-501-router-probe-proj/d332ac86-....jsonl, which exists now (listed). Safe in a copy: every write derives from HERE (script folder): run_r2_c.py:12-13 `FS=HERE/fs` and `shutil.rmtree(FS)`; run_r2_b.py:24 and e.py:24 `mkdtemp(dir=HERE)`; run_r2_d.py:40,54 HERE/fs; b, d, e set ROUTER_RECORD_DIR to a temp folder (b:14, d:12, e:18) so the real default /private/tmp/claude-501/router-proto/records is untouched; model_plan.py only reads (line 18). Real side effects are `zsh -c` runs of `sed -i`, `tee`, `>>`, `ln -s`, and python forge_log.py, all against files in HERE/fs (c:28-58, e:90-96). Absolute reads outside the copy: FACTS probe logs, the home-folder session log, B/.claude/agents/*.md (b:57), FACTS/router-proto-copy (b:68). Two cautions for the plan: (a) running the originals in place would delete their saved fs/ (rmtree), so the copy must be the only place run; (b) c's T1 case rewrites `/private/tmp` to `/tmp`, so the copy must sit under /private/tmp, which S2 does. Fix: add those two facts and "reads only outside S2: the four paths above" to Task 2, plus a script check (grep for `/Users`, `~`, `rmtree`, `os.remove` in the copy, listed in replay.md) so the "read every script first" step is a checked list, not a helper's say-so.

m2. C, minor, :39 and :40 Check. Task 2 Check only tests the five out files are non-empty. "Same or different" is never tested, and a different outcome is expected for some (b:57 reads the agents folder as it is today). Output also holds temp folder names. Fix: Check diffs each replay-out-x with the saved attack_r2_out_x after replacing the S2 path and temp names with a token, and writes the diff to replay.md.

m3. E, minor, :43. Task 4 Check compares row count of lines (grep -c) in the table that contain `hooks-build/research/source` with count of verdict lines. A row citing two lines, or a header mention, breaks the equality; zero rows gives 0 = 0 and passes with nothing rechecked. Fix: require the table count to be at least 1 and have Task 3 give each cited saved-page line its own `D#n` id; Check compares the sets of ids.

m4. E, minor, :41. Task 3 accepts rows for six non-T items (who can write the scripts, notebook, settings; project settings off-switch; helper events with no id; uncovered tools; crash/slow/unreadable output) but Check counts only `^\| T[0-9]+ ` rows (>= 12). Fix: label the six rows `| X1 ` to `| X6 ` and count both. Also T12 (a shell line inside a skill's body, OLD/plan.md:114) has no saved attack: grep T12 in run_r2_*.py and attack_r2_out_*.txt finds nothing, so its "how shown" must be "docs/code only"; say so.

m5. E, minor, :47. Checkpoint: skill Step 5 asks for a checkpoint every 2-3 tasks; there is only Checkpoint A after eight tasks. r1 item 9 not fixed. Fix: add a short checkpoint after Tasks 1-2 (inventory and replay exist, check commands pass, my before/after listing matches) before starting Task 3-8; cheap, read-only.

m6. C, minor, :45. Reviews may state a finding without `file:line` while still passing the Check (only 5 label lines and the Read line are tested). Fix: add to the Check: every finding line matches `[a-z_]+\.py:[0-9]+` or contains "none found after reading".

m7. C, minor, :61 and :72. The assessment can still mislead on "insecure": PROTO was never wired to a real Claude Code run by this piece; its hook behaviour comes from saved probe logs (2.1.316, per :33) and saved pages. T7 (project-local `disableAllHooks`) was "NOT RUN (no live claude)" in attack_r2_out_C.txt:27 and stays that way here. Task 3 "how shown" has a docs-only value, but nothing carries it to the Foundation line. Fix: the Foundation line must list each row shown "saved docs only" or "not run live", and Done-when (:72) says so.

m8. E (also S3), minor, :37-45. Check commands for Tasks 1-8 were not run before the draft (commands-run.txt holds only the draft-1 test runs and `claude --version`); :41 and :43 say "runs after Task creates it". AGENTS.md "Check it before you say it" and checklist S3 want each run once. Fix: run Task 1, 2 (with a dummy output) and 5 Check commands against a stand-in file now, save output in F2/commands-run.txt; for Tasks 3-4 give a stand-in file too.

## Part E checked and fine
- Acceptance and a check per task: yes, Tasks 1-8 each have both. Sizes XS to S, none over 5 files; Task 2 writes six files in S2/F2 but one is a copy folder.
- Dependencies acyclic (1 -> 2 -> 3 -> 4; 1 (+2, B3) -> 5 to 8) apart from B3 as noted.
- Riskiest first: Task 1 is cheap and needed for every later input; Task 2 (the one that shows whether the foundation is shaky) follows at once. Right order.
- Every task leaves things working (all read-only; writes only into F2 and S2).
- Unanswered decisions kept to one line (:49-54).

## Smallest-set judgement
- Tasks 1 to 8 are close to the smallest set that answers "assess... shaky and insecure": inventory (what exists), replay (shaky by behaviour), tamper table (insecure), docs recheck (the table's docs-only rows), four one-file reviews. Nothing left that is cuttable without losing one of his two words. Task 7 (common.py, 24 lines) must stay separate by the one-file-per-run rule.
- Add: (1) the before/after listing script (B2); (2) the "ran against" column in Task 2 (B1); (3) the short checkpoint after Tasks 1-2 (m5). Nothing to cut.
- Does Task 3 plus Task 4 answer "insecure"? For PROTO as code: yes, once B1 is fixed, because most rows will read "none" (no lock exists in gate.py/record.py; the notebook files are plain files in a world-writable /private/tmp path, common.py:4). For the Claude Code side (can an agent turn the check off, do helper events skip it, a crash let an action through) the answer rests on saved pages rechecked against 2.1.319 and on no live run; it is answerable only as "per the docs", which m7 asks to be said on the Foundation line.
