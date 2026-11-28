# Receipt: probe review (adversarial, independent)

Date: 2026-11-05. Reviewer: separate subagent, read-only except this file.
Folder reviewed: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/prep/train-2/probe/

Claim under test: "A Claude Code workflow step started by agentType from a helper file linked into ~/.claude/agents/ gets the full text of the skills its helper file lists, and nothing else could have supplied it."

## VERDICT: PASS (claim survives for this run; two wording limits and one gap listed, none blocking)

## 1. Re-run (this turn)
- Tests: 34 run, 34 OK (python3 -I, unittest, loaded from the probe folder). test_check_probe.py md5 40769e90f1743c308e586eb77f0145f2 = tests-md5-v2.txt.
- Check: `python3 -I check_probe.py --result result.json --transcripts run1-logs --markers markers.txt` printed PASS C1..C5, exit 0. Matches probe-result.txt.
- run1-logs copies are byte-identical (md5) to the originals under ~/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/216b820f-.../subagents/workflows/wf_407b56b1-6ff/ (3 transcripts + journal).

## 2. Transcripts
- meta agentType: a66dc3de... = probe-with, ace556fc... = probe-control, afb53a4c... = probe-addon. All isBuiltIn false.
- Helper file was really used: each system prompt starts with the body of its own file (own HELPERMARK); request tools = Read, StructuredOutput (file said `tools: Read`); model claude-haiku-5-5, effort low (file said haiku/low). Session cwd is jackson-richards, which has no .claude/agents, so the definition came from the ~/.claude/agents links (all three are symlinks into battery-harness/.claude/agents).
- tool_use count: exactly 1 per transcript, name StructuredOutput. No Read, no Skill tool in the tool list.
- Skill marker, probe-with: first occurrence is line 3 of the transcript, a `user`-role line with isMeta:true, timestamp 05:00:43.550Z, before the first API request (43.602Z) and before any assistant line (45.813Z). It is a harness-written skill-load message: `<command-name>zz-probe</command-name>` then "Base directory for this skill: /Users/andre.richardson/.claude/skills/zz-probe ... The marker line is: SKILLMARK-74f7...". Later hits are lines 12 (the api-request-blob replaying line 3), 15 (the model's StructuredOutput answer), 16 (the structured_output attachment). Nothing else.
- probe-control: zero occurrences of the marker, of "zz-probe", of any skill-load line. Its inputs match probe-with line for line except the missing line 3 and the helper marker. probe-addon: zero marker hits.
- No skills listing reaches the helpers: "incremental-implementation" appears 0 times in with and control, 8 times in addon (the injection only).

## 3. Could the marker have arrived another way?
Grep of marker (full and hex-only) over ~/.claude, the Battery folder, the jackson-richards folder, ~/Library/Application Support/Claude, /tmp, /private/tmp, ~/Desktop/ajcode. Files holding it:
- battery-harness/.claude/skills/zz-probe/SKILL.md (source; also reached via the ~/.claude/skills/zz-probe symlink, which grep -r does not follow)
- probe/markers.txt, probe/result.json, probe/run1-logs/agent-a66dc3de74a9bbbfb.jsonl, probe/run1-logs/journal.jsonl
- ~/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/216b820f-2977-4f9a-a99c-7bb197fefe14.jsonl (parent session)
- .../216b820f-.../subagents/agent-a359d7fc8240e623f.jsonl (a reviewer subagent, outside the workflow)
- .../subagents/workflows/wf_407b56b1-6ff/agent-a66dc3de74a9bbbfb.jsonl and journal.jsonl; .../workflows/wf_407b56b1-6ff.json
- /tmp/claude-501/.../tasks/wz6gsy3hm.output (and its /private/tmp twin): the run's result output, written by the run
None is a CLAUDE.md, rule, hook, settings file, memory file, agent file or other skill. All but the source/probe files are products of the run or of the parent session that created the marker. The parent holds the marker, yet control (same parent, same relayed "Done, resume", same ASK) did not get it, so parent context does not leak into helpers. Prompt: identical text in with and control, no marker. Marker is a fresh 32-hex value, not guessable. The model's own turn could not fetch it (no tool except StructuredOutput).
Limit of the grep: it covers the paths named above, not the whole disk; a fetch from outside them is excluded by the transcript (no tool calls, injection before first turn), not by the grep.

## 4. C5 amendment
- Justified, not a moved goalpost. Original C5 forbade the marker in any tool-call input; C1 requires the with-helper to return the marker, and the answer travels as a StructuredOutput tool_use input. A correct run therefore failed C5 by construction (run1: FAIL C5 on agent-a66dc..., the with helper). The contract's own pair C1+C5 was unsatisfiable; fixing it is a spec bug fix. It is disclosed in CHECK-FORMAT.md and kept in probe-result-run1.txt.
- But it is post-hoc and re-grades the same single run (probe-result.txt is not a second run).
- Amended C5 is subsumed by C4: C5 can only fail on a non-StructuredOutput tool_use, and C4 already fails on any such tool_use (the C5 tests say "C4 also fails"). So C5 adds no proof now; the proof of "no other route" is C4 plus the line-3 ordering above, which the checker does not test.

## 5. Add-on case
Proves: a plugin skill named in `skills:` (agent-protocols:incremental-implementation) is injected into the helper as an isMeta skill-load message. The injected body (7893 chars after trim) equals the plugin's SKILL.md with its frontmatter removed (8469-byte file at .../rpm/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/incremental-implementation/SKILL.md), checked by string equality. That is the only evidence of "full text" in this run, because the zz-probe body is one line.
Does not prove: (a) C3 is weak. The sentence is public text a model may know from training; the control was not asked the add-on question, so there is no baseline that haiku cannot produce it unaided. The transcript line, not the answer, is the proof. (b) The add-on skill also exists in the parent's skill set, so "nothing else could have supplied it" rests on the injection line and the lack of a skills listing, not on exclusivity. (c) The add-on arm has no negative twin.

## 6. Limits of one run, haiku, three helpers
- n=1 per arm; no repeat, no variance. A deterministic harness behavior is likely, but unshown.
- Haiku, effort low, `omitClaudeMd: true`, tools Read only (no Skill tool). Not tested: other models, a helper whose tools include Skill or are unrestricted, omitClaudeMd false, more than one listed skill, a skill name that does not resolve (fail-open or fail-closed?), a project-level agents folder.
- The zz-probe skill resolved through the user-level link ~/.claude/skills/zz-probe (Base directory in line 3), not through the Battery path. The claim names only the agents link; the skills link was also in place. Not tested: skill present only in a project folder not in cwd.
- cwd was jackson-richards, not battery-harness. Desktop entrypoint, version 2.1.317, non-interactive workflow. One session, one day.
- Sample of one for "nothing else": a negative result in control is a contrast, not a proof of impossibility.

## Items and fixes
1. Wording: change "nothing else could have supplied it" to "in this run nothing else did: marker first appears in a harness skill-load line before the first model turn, absent from the control and every other readable file". Fix: edit the claim text where it is stated.
2. Wording: "full text" is shown by add-on (string-equal body), not by zz-probe. Fix: cite the add-on equality, or make zz-probe body multi-line with a closing marker and test both ends.
3. Gap (non-blocking): checker cannot see the ordering that actually excludes other routes. Fix: add C6: first occurrence of skill marker in the with transcript is in a user-role isMeta line preceding the first assistant line; zero occurrences in control and addon transcripts.
4. Gap: no add-on baseline. Fix: ask probe-control the add-on question too; expect NONE.
5. Gap: skills link not named in the claim. Fix: state both links, or run a second probe with the skill only in a project-level folder.
6. Gap: n=1. Fix: rerun the same workflow 2 more times with fresh markers; accept only if all runs agree.
