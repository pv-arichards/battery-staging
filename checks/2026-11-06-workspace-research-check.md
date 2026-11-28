# Check receipt: 2026-11-06-workspace-research.md

Checker: independent adversarial pass, 2026-11-06. Read-only except this file.
Method: fixed-string/sed on W (13281 lines) per cited line; find/ls/python on agent-workspace; sed on memory.md lines; ls on every outside path.

## Verified correct (no action)
- Jackson quotes W:2837, 2841, 2842, 2843, 2845, 2851, 2854, 2857, 2858, 2860, 2861, 2865, 2873, 2875, 2876, 2883, 2886, 2912, 2921, 2945, 4590 match the file verbatim at those lines. Time headers (04:01, 04:22, 04:57, 05:55, 07:14, 10-29T07:37) match.
- "no MEMORY.md" (W:2857, W:2912): W:2912 says "you're not using the MEMORY.md" (verbatim). W:2857 says "MEMORY.md should be within your workspace to as memory/rom.md" - it relocates MEMORY.md, it does not say "no". The report quotes it correctly and does not overstate it.
- memory.md cites: :60, :142-146, :154/159, :188, :254-260, :273, :356-357, :368-371, :377, :513, :517 (autoMemoryDirectory exists, any scope), :527, :531-533, :539, :547 (first 200 lines or 25KB), :557 all match. permission-modes.md:761 matches (plansDirectory only mentioned there; no definition in local sources).
- Registry: top-level keys, entry keys (20), single entry, "known flaw" MM.DD.YY text, flock/atomic-replace/mkdir rules, `pv-agent-init (not built yet; task build-pv-agent-init)`: match. Manifest keys and subagent entry keys match. Plans note matches.
- Tree: ram.md, rom.md + 4 notes (6 in memory/), plans 2, tasks 21 (task-order + 20), reports 1, handoff 1, 29 subagent folders 01-29, 10.22.26-battery-expertise with research/ (5) and stopped-opus-run/ (3), loose sessions.zip and wayfinder-skill-catalog.tsv: match.
- No `pv-agent-init` file anywhere under ~/.claude or B; no `agent-workspace` hits in B/memory, AGENTS.md, CLAUDE.md, README.md, GLOSSARY.md, J/CLAUDE.md, J/HANDOFF.md besides AGENTS.md line 97 (text "workspace", not the path). ~/.claude/rules does not exist.
- B/AGENTS.md lines 89, 93, 97, 113 headings match. W has no hit for the 2026-11-06 "Nothing should be living in your memory" quote (W's last header is 2026-11-06T06:35, line 13277), so the report's "not in W, only AGENTS.md carries it" is true.
- Outside-workspace paths exist: ~/.claude/plans/battery-skill-suite.md, memory folder, /private/tmp/claude-501/router-facts-env, router-probe (logs/*.jsonl + R1-R3 debug logs), router-proto, router-proto-attack, scratchpad exists (see F6 for the file list mismatch), /var/folders/.../HANDOVER-2026-11-06-0139.md 12423 bytes and HANDOVER-2026-11-04-FINAL.md, B/memory handover set (sizes match), J/checks/2026-11-06-skill-router-facts.

## Findings

| # | Sev | Location | Evidence | Fix |
|---|---|---|---|---|
| F1 | MEDIUM | Report line 33 "W:2887 (06:14): 'its subagents[]'" | The text "its subagents[]" is at W:2885 (header 06:14 at W:2880). W:2887 is "explain better: Two roots drift". Only one hit for the string in W. | Change to W:2885. |
| F2 | MEDIUM | Report line 49 "user-prompts ... (34 files)" | `find user-prompts -type f ! -name .DS_Store` = 36 files. | Change 34 to 36. |
| F3 | MEDIUM | Report line 82 "41 files incl. MEMORY.md ... and 40 topic files"; line 69 "40 files" | `ls` of the memory folder = 40 entries total, including MEMORY.md, so 39 topic files. MEMORY.md has 39 index bullets, 41 lines. Report is internally inconsistent (41/40 vs 40). | State 40 files = MEMORY.md + 39 topic files. |
| F4 | MEDIUM | Report line 81 battery-skill-suite.md "100600 bytes, Nov 6 02:24" | Now 102616 bytes, Nov 6 02:38 (file was edited after the report). The report's fact is stale, and "the record" file keeps changing. | Re-state with current size/mtime or drop the size; note it is live. |
| F5 | MEDIUM | Section 2 "Did Battery or anything later change it?" | Missed later words that touch the workspace: W:3887 (2026-10-... line before 4590) "efficiency means persisting state versus keeping it in your memory ... where and how to format the filetree for all of the state you manage"; W:12973 (2026-11-05T10:23) "you logged nothing to your workspace to keep track of everything I gave you". Neither moves the workspace (the report's conclusion stands) but both reinforce it and bear on the "memory lives in workspace" question the report leaves open. | Add both to section 2 as reinforcing, not changing. |
| F6 | LOW | Report line 83 scratchpad list | Report lists cns.out, g.sh, h2t.py, l.py, ln.py, q.py. Actual ls: cm.txt, cns.out, g.sh, isot, l.py, ln.py, q.py. h2t.py is absent; cm.txt and isot are missing from the report. | Re-ls and list every entry. |
| F7 | LOW | Report line 84 | Omits other HANDOVER files in /var/folders/.../T: squire-HANDOVER-2026-11-02.md (17149), squire-HANDOVER-2026-11-04.md (8226). Likely another session's, but the inventory claims to cover the temp folder. | Add them with "belongs to squire session, not verified". |
| F8 | LOW | Report line 83 "router-probe (logs/*.jsonl, debug logs)" and "router-proto ... test_proto.py, gate.py, record.py" | router-probe also has proj/; router-facts-env has ups.jsonl and proj/; router-proto has common.py, test_output.txt, __pycache__; attack folder has run_attacks*.py, attack.py, common.py. Incomplete list, not wrong. | List folders fully or say "examples". |
| F9 | LOW | Report line 37 "W:2917-2921 area" | Vague range; the cited sentence is W:2921 (line 2917 is blank). | Cite W:2921 only. |
| F10 | LOW | Report line 52, session tree | Top-level verification-receipts/ in the session folder is empty (0 files); research-notes has 8 files plus 1 folder of evidence. Not stated. | Note empty folder; no behaviour claim is affected. |

## Specifically requested claims
- MEMORY.md auto-loads first 200 lines / 25KB (memory.md:547): CONFIRMED verbatim.
- `autoMemoryDirectory` exists (memory.md:517): CONFIRMED.
- "no MEMORY.md" in his words (W:2857, 2912): W:2912 CONFIRMED; W:2857 CONFIRMED as "MEMORY.md ... within your workspace as memory/rom.md" (relocation, not "no"). Report's wording is accurate.
- Report's NOT ESTABLISHED items (autoMemoryDirectory inside agent-workspace; subagent load behavior; plans loading): remain correctly unestablished; I did not find a source either.

## Verdict: FAIL (non-blocking class)
No fabricated Jackson quote and no wrong memory.md citation. Fails fail-closed on accuracy: wrong line cite (F1), wrong counts (F2, F3), stale size (F4), a missed set of later words (F5), and an inaccurate inventory (F6). All are fixable in minutes; no conclusion in the report flips.

Blocking list (must fix before the report is relied on): F1, F2, F3, F4, F5, F6.
Non-blocking: F7, F8, F9, F10.
