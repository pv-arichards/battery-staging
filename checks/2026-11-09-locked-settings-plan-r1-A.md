Verdict FAIL. Blocking: 4. Minor: 6.
Part A (Facts) plus S1, S3, S5. Reviewer: Sonnet, effort medium, read-only. Plan: plans/locked-settings-plan.md (line numbers below are that file's). Record: RR/record.md (RR = the research folder named in the plan).

## Blocking

A1. Plan line 15, fact 1 ("A locked file ... would be ignored"). RR C13 is marked INFERENCE and says "Not tested end to end". The plan states it as fact with no ⁱⁿᶠ and no reason. Breaks "Only tested, sourced facts" (S5). Fix: mark ⁱⁿᶠ and write the reason (needs sudo to write /Library; --settings cannot set managed keys, RR C13, C80), or cite only C10 to C12 for what is proven (a remote policy is loaded; the default is to use only the highest source).

A2. Plan line 15 ("US, which an agent can edit (RR C5)"). C5 is about managed settings ranking above other levels. It says nothing about who can edit US. The only place the record says this is C90 option D, which has no quote and no source. Wrong citation, unsourced claim. Fix: drop the cite or mark ⁱⁿᶠ with the reason (nothing in S1/S11/S12 describes agent write access; it follows from agents running as his user). Add that US is "any file" scope for these keys (RR S12, saved sources/s12.txt line 151 for disableBypassPermissionsMode; sources/s2.txt line 761).

A3. Plan lines 36 and 25 (SessionStart hook running report_private_changes.py; table row "reports the change to Jackson"). The saved hooks page says SessionStart stdout is added as context for Claude and the event has "No blocking or decision control" (sources/s3.txt lines 825 and 1189). Exit 2 only shows a notice in the transcript, and Claude does not see it (line 1037). Nothing in the record shows the report reaches Jackson. The whole answer to the top failure ("An agent edits US to remove a rule") rests on this. Fix: state the real behaviour with its source, then either test it in Task 2 (a case that proves the report is visible to Jackson) or say plainly that the agent must relay it, and ask him.

A4. Plan line 21, fact 7 cites "RR C31". There is no C31 in the record (claims go C0 to C17, C20 to C30, C40 on; Q31 is a quote about Edit rules). Wrong cite, so the unknown it points at has no source. Fix: cite C112 and C42 (Workflow name never exercised) and C47 only; drop C31.

## Minor

A5. Plan line 18: the hooks-page line range "1923-1931" in the other research's sources/s1.txt misses the `model` row, which is line 1932 (checked with grep; Agent heading is line 1923). Fix: write 1923-1932.

A6. Plan line 16 (and S3 check): the plan never writes the two deny rules out. Task 2 says "the two deny rules" and the plan only names folders. S3 wants the exact rule text and path form. Fix: write `Edit(~/.claude/plans/**)` and `Edit(~/.claude/projects/*/memory/**)` (RR C22, form from Q34/Q35). Both folders exist on this Mac (ls checked: ~/.claude/plans exists, many ~/.claude/projects/*/memory folders exist).

A7. Plan lines 16 and 25-27: the `~/` form is untested (C22 says so and the plan says so), but Tasks 2 and 4 test only "a denied test folder", which will use the `//` form. So the exact rule that gets installed is never run. Fix: add a case to the Task 4 probe that tries a write to a harmless file under ~/.claude/plans and expects a refusal (a refused write changes nothing), and record the result.

A8. Plan line 40: "the review train already refuses a run whose models are not sonnet or haiku (workflow.js models check)". The check is real (/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/workflow.js lines 64 and 180), but it sits in the jx-audit-tree-shake workflow, not named as such, and it covers only runs of that script, not any Workflow call. The plan gives no path, so it reads as a general guard. Fix: name the file and say what it does and does not cover; this is also the unknown in fact 7.

A9. Plan line 41: "saved in git with his yes". No source; no plan task writes to git, and git writes wait for his yes. Fix: say which file, which command, and mark it as a question for him (or mark ⁱⁿᶠ).

A10. Plan line 24 (Task 1) and line 27 (Task 4): "B/tools/ is the review train's locked folder ... copy-back step" has no source (grep of tools/bat_train.py found no lock or copy-back wording in its first lines; not read in full). Also RR C98 says a hook script in a user-writable folder can be edited by an agent (INFERENCE), which the plan does not carry. Fix: cite where the lock is described, or mark ⁱⁿᶠ; carry C98 into the failure table as a row (a guard script edited in place), with the report script's fingerprint list covering the scripts.

## Checked and fine (source)
- Fact 2: Edit covers editing tools; `~/` and `//` forms; live refusals of Write, Edit, NotebookEdit, redirect (C20, C21, C23).
- Fact 3: Python write got through (C25).
- Fact 4: exit 2 blocks (C43); onFailure "block" for crash, missing, timeout (C44; sources/s3.txt lines 916 and 944); timeout in seconds (C45); Agent input has `model` (sources/s3 of the other research, line 1932).
- Fact 5: disableBypassPermissionsMode "disable", any file scope (sources/s12.txt line 151, sources/s2.txt lines 87 and 761). The plan's cite C70 is right for the effect.
- Fact 6: --settings above user, below managed (C80).
- remote-settings.json holds only env and model (read this session), so the remote policy does not set allowManagedHooksOnly; hooks in US are not blocked by it.
- S1 note: every key in the plan (permissions.disableBypassPermissionsMode, hooks, matcher, onFailure, timeout, Edit rules) has a record quote; `SessionStart` behaviour is the exception (A3).
- S5 count: the plan has no ˢʳᶜ or ⁱⁿᶠ marks at all (grep count 0); it cites claim ids instead. Fix after the above: mark each fact line ˢʳᶜ or ⁱⁿᶠ.
