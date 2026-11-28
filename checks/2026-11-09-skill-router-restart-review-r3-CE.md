# Review r3, parts C (pre-mortem) and E (plan shape): skill router restart plan.md, draft 3 (the last)
Reviewer: fresh helper, read-only. No file edited except this receipt. No attack script run. Scratch tests ran only in my own scratchpad folder (stand-in files under .../scratchpad/r3, `F2DIR` pointed there; `fingerprint` hashed the real files but wrote only to scratchpad).
Read in full: plan.md (87 lines), review-checklist.md, planning-and-task-breakdown/SKILL.md, check-commands.sh (51 lines), r2-CE note, gate.py, record.py, common.py, test_proto.py (all four), attack_r2_out_A to E, prototype.md items 1-17. Read the parts of run_r2_a to e and model_plan.py that write, run commands or touch paths (greps plus sed ranges). Also checked: commands-run-draft3.txt, the dry-run fixtures in /private/tmp/claude-501/router-assess-scratch/dry3b-*, B/tools and B/.claude/agents listings, settings.json hook list, hooks.md:784 (D).

Result: FAIL
Blocking: 1

## Part 1. Round-2 part C and E findings: status in draft 3
| r2 item | status | where | residual |
|---|---|---|---|
| B1 "ran against" column | FIXED in form | plan.md:45, :49, :70 | label is not pinned by the check (finding C3) |
| B2 before and after fingerprint | FIXED in form | plan.md:43, :55, :75; CHK lines 15-22, 48-49 | set too narrow, baseline made by a helper, noise files (finding C2); it also leaves C1 unguarded |
| B3 dependencies of Tasks 3 to 6 | FIXED | plan.md:49 "Needs: Tasks 1 and 2"; graph 1 > 2 > Checkpoint 1 > {3,4,5,6} > 7 > 8 > 9 > Checkpoint A is acyclic | none |
| m1 risk grep + two cautions | PARTLY | plan.md:45 step 2 and :74 | grep misses the lines that write (finding C1, blocking) |
| m2 compare with saved output | FIXED in text only | plan.md:45 | `bash CHK t2` does not run or test the comparison (C3) |
| m3 ids in docs recheck | FIXED in form | plan.md:51, :53; CHK 44-47 | ids can be skipped by citing a doc line without one (C6) |
| m4 X rows, T12 note | FIXED | plan.md:51; CHK 39-43 (19 rows) | cells not tested (C6) |
| m5 checkpoint after Tasks 1 and 2 | FIXED | plan.md:47 | lists no checks; none between Task 3 and Checkpoint A (E2) |
| m6 file:line on every finding | PARTLY | plan.md:49; CHK 35-38 uses `grep -m1` | only the first line of each label is tested, severity never tested (C4) |
| m7 Foundation line lists what was not shown live | FIXED | plan.md:60, :76-77 | wording "rechecked against 2.1.319" is not what Task 8 does (C7) |
| m8 commands run before the draft | FIXED | commands-run-draft3.txt (timestamps; invalid first dry run disclosed and rerun); CHK edited 05:01:03, last dry run 05:01:04, plan.md written 05:01:59 | each check was dry-run with one bad stand-in only (C3 to C6) |
| E9 riskiest first / E10 | FIXED | Task 1 then Task 2 first | none |
All ˢʳᶜ (files opened this session).

## Part 2. Findings (part, severity, plan.md line, evidence, one-line fix)

C1. C, **blocking**, plan.md:45 step 2-3, :74, :55, :75. The guard "A replay script writes or deletes real files" is not real.
Evidence ˢʳᶜ:
- The grep in step 2 is `'/Users|~|rmtree|os\.remove|unlink'`. Its saved output (commands-run-draft3.txt, "attack scripts" block) lists 7 lines, all deletions or reads (a:48, b:57, b:70, c:13, d:35, d:54, e:104). It does not list the lines that write: c:32 and e:96 `/bin/zsh -c` runs of `sed -i`, `tee`, `>>`, `ln -s` (c:46-65, c:77), e:90-96 `forge_log.py`, `open(..., "w")` at c:16-21, d:50-52. The r2 note m1 named exactly these as the real side effects.
- The saved copy holds a live link out of the copy: `ATTACK/fs/scratch/lnk -> /private/tmp/claude-501/router-proto-attack-r2/fs/proj/..` (`find fs -type l`), and that original folder still exists (`ls`). Step 3 ("any line aimed outside S2/attack") cannot see it, because the grep reads scripts, not the copied tree.
- The same Sonnet helper writes the list, judges it and then runs the scripts (plan.md:45). No second reader approves before step 4.
- Detection afterwards is absent: Task 9's watched set (CHK lines 17-20) has no ATTACK folder, and the saved `attack_r2_out_A..E.txt` (the "outcome saved" baseline of every replay row) sit in ATTACK.
- Scripts that write do so under HERE, and `c` removes the link with `rmtree` before it rebuilds `fs/`, so I found no live path to harm if run in order a to e from a plain copy ⁱⁿᶠ (I did not run them). The point is that the guard cannot show this.
Fix: (a) widen step 2 to `'/Users|~|/tmp|/private|rmtree|os\.remove|unlink|zsh|ln -s|>>|tee|sed -i|open\(|write\(|makedirs'` and add `find S2/attack -type l -exec ls -l {} \;` to the list; (b) copy with `cp -RP`, delete `S2/attack/fs` (c rebuilds it) and require the link list to be empty before step 4; (c) split Task 2 so I approve the risk list before the scripts run (see E1); (d) add ATTACK, `/private/tmp/claude-501/router-proto-attack-r2` and CHK to the fingerprint set (see C2).

C2. C, minor, plan.md:43, :55, :75, :87 ("this watched set"). Fingerprint can pass when it should not, and can fail when it should not. Evidence ˢʳᶜ:
- Misses files the tasks touch or rely on: ATTACK (originals; saved outputs); `check-commands.sh` itself (a changed check passes everything; it lives in F2, which nothing watches); completed F2 outputs (a Task 7 or 8 helper could edit a review after it passed its check, and Jackson reads those at Checkpoint A); probe-logs and fixtures the replays read; the project settings files `J/.claude/settings.local.json` and `B/.claude/settings.local.json` (X4 names project settings as a tamper path while "no settings change" is a rule); `~/.claude/hooks/*`.
- Baseline is made by a Task 1 helper (plan.md:43), so a change made before it is baked in; `t9` regenerates "after" itself (CHK:49) and compares with that helper's file. "Both made after a change" passes by construction. No outside anchor exists. Two cheap anchors: PROTO's four files can be `cmp`-ed with the byte-identical copies in ATTACK (attack_r2_out_B.txt:46-49 says identical; I did not re-run that), and I can record the sha of the baseline before dispatching Task 1.
- Noise: of the 108 fingerprint lines, 61 are `.harnesskit/session-logs/*.json` and `.DS_Store` inside B/tools (my run of `fingerprint` into scratchpad; plugin and Finder write there), so a helper session whose working folder is B/tools makes `t9` fail with no real change; also all of `settings.json` is hashed (it holds model and effort fields; mtime 04:21).
- Weak floor: `test -s` (CHK:22) passes with one line (settings.json alone).
Fix: add the items above to `fingerprint`; exclude `.DS_Store` and `.harnesskit`; have me record the baseline sha and run every check, with `env -u F2DIR -u PROTODIR`, before dispatch (see C10); append `sha256` of each F2 output to `F2/outputs-sha.txt` as it passes its check and let `t9` re-verify the list; make `t1` require 4 PROTO lines, 11 agent lines and settings.json in the baseline.

C3. C, minor, plan.md:45, :70, CHK 26-29. `t2` accepts bad outputs (I ran each on a stand-in; every one exited 0):
- rows a, a, b, c, d (attack e missing) pass: the check only counts 5 matching rows;
- every row labelled `PROTO code` (a and c are the model, plan.md:37) passes: only the vocabulary is tested, so the round-2 "ran against" fix is not testable;
- `replay-out-a.txt` holding only a Traceback passes (`test -s`);
- the placeholder comparison with the saved outputs (plan.md:45) is not run by the check; `replay-risk-lines.txt` only needs to be non-empty.
Fix: loop per letter like `t7` (exactly one row each); hard-code expected labels from fact 4 (a = model of old design, b = PROTO code, c = model of old design, d = both, e = both) and make a different label fail; require each out file to contain its `=== SECTION` headers (a 1-2, b 3-6, c 7, d 8-9, e 10-13) and no `Traceback`; make the check print the placeholder diff to replay.md.

C4. C, minor, plan.md:49, :69, CHK 30-38. `review` passes empty reviews (guard row 1). Evidence: the "good" stand-in in the dry-run folder is itself `Read:` + one citation + four "none found" lines. I ran: all five labels "none found after reading lines 1 to 33" for gate.py passes; `gate.py:999` and `gate.py:0` pass; `grep -m1` tests only the first line per label; High, Medium or Low is demanded in plan.md:49 but never tested. gate.py has known landed attacks (attack_r2_out_B.txt:3-5: G-1 empty required list, gate.py:16; G-2 missing agent id, gate.py:22; G-3 forged line, no check) so "Security: none found" for gate.py is a known-wrong answer that passes. Also unused: prototype.md lists 17 weaknesses (its items 1-17) and no task reads it.
Fix: require every line that cites a line number to be 1..N and to carry High, Medium or Low; fail if a `Security:` line says "none found" while replay.md has a `PROTO code` row that landed; add prototype.md as a read for Tasks 3 to 6 with one verdict line per weakness (confirmed at file:line, refuted, or needs a live run), phrased as questions to answer rather than claims to confirm.

C5. C, minor, plan.md:43, CHK 23-25. `t1` passes a one-line inventory (I ran: `inventory.md` = "x", paths = /etc/hosts: exit 0) though Accept demands one row per router file, the 9 checks, 11 helper files and a full `ls`. Also fact 2 (plan.md:35) says "not built" from `ls` of B/tools and a settings grep only; AGENTS.md says search the disk before saying something does not exist. I ran a name and content search over J and ~/.claude/hooks for router code: nothing outside checks/ and docs (so fact 2 stands ⁱⁿᶠ), but the plan does not record where it looked.
Fix: `t1` requires inventory-paths.txt to contain the four PROTO files and the 11 agent files and inventory.md to name all 9 events; add a find over J and ~/.claude/hooks to Task 1 with a "where I looked" list.

C6. C, minor, plan.md:51, :53, CHK 39-47. `t7` and `t8` accept bad outputs (each run, exit 0): 19 rows with empty cells, all marked `replayed against PROTO code` (T12 included, though plan.md:51 says T12 can only be docs or not run); a table citing `hooks.md:712` and `sub-agents.md:300` with no id, next to one id D1; `docs-recheck.md` holding only `D1 could not check`. So guard row 5 ("rechecks every cited page line", plan.md:73) is not enforced. Task 7 "reads no code file" (plan.md:51) yet may write `read in code`; it can only say "read in review".
Fix: `t7` requires the cells non-empty, fails if `\.md:[0-9]+` appears outside a D id, and ties values to replay.md (T12 and any model row cannot say PROTO code); `t8` exits non-zero if any line is `could not check` (fail closed, per CLAUDE.md) or lists them on the Foundation line; add `read in review`.

C7. C, minor, plan.md:73, :77, :53, :38. "rechecked against 2.1.319" is not what Task 8 does: live pages at code.claude.com describe the current docs, not the installed 2.1.319 ⁱⁿᶠ (no page here ties the two). Also the 10 passing tests use hook lines saved on 2.1.316 (test_proto.py:3 path to probe-logs; plan.md:38), and no task checks that the fields the code reads (gate.py:18, 21, 22; record.py:58-59, 63-64, 72-77) still exist in the current docs.
Fix: word it "per saved pages, compared with the live pages on 2026-11-09; installed Claude Code 2.1.319; fixture lines from 2.1.316"; give each field the code reads a D id in Task 8.

C8. C, minor, plan.md:69-77 (section 5). The table omits two ways the checklist (part C) names: "calling code sound because its own tests pass" (guarded only inside Task 6, plan.md:49; fact 1 at plan.md:34 says "Its 10 tests pass" with no caveat) and "assessing the wrong set of files" (only Question 4, asked after the work). Spots the table does not guard and the review must catch ˢʳᶜ:
- gate.py:3 `from common import ...` sits outside the `try` that starts at gate.py:12. A missing or edited common.py makes Python exit 1, and hooks.md:784 says any other non-2 exit "goes ahead" unless the hook is set to block on failure (X7 should cite this);
- record.py:44-50 takes the helper file from `cwd` first, so a file the agent writes there can credit skills (a tamper path not in X1 to X7);
- the 17 weaknesses in prototype.md (C4).
Fix: add the two rows to section 5; add an X8 row "files the router trusts as input (helper definition files)"; cite hooks.md:784 in X7.

C9. C, minor, plan.md:37. "None calls `claude`" is cited to grep counts that show `claude=1` for run_r2_e.py (commands-run-draft3.txt). I read the hits: e:46 and e:65 are data strings (`/tmp/claude-501`, `agent_type="claude"`), so the claim is true ˢʳᶜ but the cited evidence reads the other way. Fix: cite a precise grep (`subprocess.*claude`, `"claude"` in a command list) with its empty output.

C10. C, minor, plan.md:10, :43-55, :83. The plan never says who runs each `bash CHK ...` or with what environment. `F2DIR` and `PROTODIR` (CHK:11-12) point the checks at any folder, so a helper reporting its own pass can be checked against stand-in files. Fix: add one line: I run every check myself, with `env -u F2DIR -u PROTODIR`, and record each exit code in commands-run.

E1. E, minor, plan.md:45. Task 2 is sized S but writes 7 files into F2 (replay-out-a to e, replay-risk-lines.txt, replay.md) plus a copied folder of about 17 files, which is L by the skill's table (SKILL.md:127-133, "no task touches more than ~5 files", :251), and it holds four jobs (copy, scan, run, compare) with a decision in the middle. Fix: split into 2a (copy, scan, write replay-risk-lines.txt; I approve) and 2b (run, write one `replay-out.txt` with a section per script, then replay.md); update `t2`.

E2. E, minor, plan.md:47, :57. Checkpoint 1 lists no checks (skill template, SKILL.md:117-123) and there is no checkpoint between Task 3 and Checkpoint A (seven tasks; skill: every 2-3). Fix: Checkpoint 1 = `t1`, `t2`, baseline compare pass; add Checkpoint 2 after Task 6 = four `review` checks pass and a fingerprint compare.

E3. E, minor, plan.md:49. High, Medium, Low are fixed by me before Jackson answers Question 5 (plan.md:85), so a different rule from him means redoing four reviews. Fix: each finding records two plain facts (a replay on PROTO code landed: yes or no; a change path exists in the code: yes or no); the rule he picks is applied at the verdict.

E4. E, minor, plan.md:43. Task 1's Reads omit OLD/spec.md although its Accept uses "Planned (none exists yet)" from OLD/spec.md section 3 (spec.md:53-57 ˢʳᶜ). Fix: add it.

E5. E, minor, plan.md:55. Task 9 is one command (`bash CHK t9`), so a Haiku helper adds nothing and the helper could also report a pass it did not earn. Fix: make it a step of Checkpoint A that I run (see C10).

E6. E, minor, plan.md:43-55. The helper type is not named. Battery helpers lack the `Skill` tool (11 of 11, plan.md:39) and most lack Bash, so Tasks 3 to 6 (which must call two skills) and Tasks 1, 2, 9 (which run commands) need the built-in general-purpose agent with model and effort named. Fix: name it in the plan.

## Part E checked and fine ˢʳᶜ
- Every task has Accept, a Check and Needs; all are read-only so each leaves things working; sizes XS to S except Task 2 (E1).
- Dependencies 3 to 6 on Tasks 1 and 2 correct; Task 7 on 3 to 6; Task 8 on 7; Task 9 on 1 to 8; no cycle.
- Riskiest first: Task 1 (cheap, gives the baseline) then Task 2.
- Steps waiting on unanswered decisions: section 4 is one line per step.
- Skills named exist (`code-review-and-quality` has the five axes that `review` labels; `security-and-hardening` present).

## Smallest set (Tasks 1 to 9 against R:353 quote, plan.md:28)
- Keep: 1 (how much is built), 3 to 6 (shaky, one file per run), 7 (insecure), 8 (stale docs under the table).
- Cut or shrink: Task 9 into a checkpoint step (E5); in Task 2, a and c test a model of the old design, not what is built (plan.md:37), and c is the only script with shell writes and `rmtree`, so run b, d and e and read a and c from the saved outputs (this also removes most of C1). Not blocking: the plan's own words ("Replay", "one row per attack a to e") would change, so it is his call at Checkpoint 1 ⁱⁿᶠ.
- Add: a disk search with a "where I looked" list in Task 1 (C5); prototype.md's 17 weaknesses as read-and-answer input to Tasks 3 to 6 (C4); an X8 row (C8). Option for a Checkpoint 1 question, not a pick: the earlier agent ran live probes in a throwaway folder (probe-logs R1 to R3 exist), so a live re-run on 2.1.319 is possible without touching ~/.claude, which would turn some `not run live` rows into shown ones.
