# Re-check receipt: F1-F10 of 2026-11-06-workspace-research.md

Checker: independent re-run, 2026-11-06. Read-only except this file. Scope: only F1-F10 from 2026-11-06-workspace-research-check.md.

| # | Status | Evidence (re-run this turn) |
|---|---|---|
| F1 | FIXED | sed W:2885 = "* its subagents[]"; header at W:2880 is 06:14. Report now cites W:2885 (06:14). |
| F2 | FIXED | find user-prompts -type f ! -name .DS_Store = 36. Report says 36 files. |
| F3 | FIXED | ls memory folder = 40 entries, 39 excluding MEMORY.md. Report says "40 files (MEMORY.md + 39 topics)" in section 2 item 2, section 3, section 4. |
| F4 | FIXED | ls -l battery-skill-suite.md = 102616 bytes, Nov 6 02:38. Report states exactly that and marks it live. |
| F5 | FIXED | sed W:3887 contains "efficiency means persisting state versus keeping it in your memory" and "where and how to format the filetree"; header W:3885 = 2026-10-22T17:41. W:12973 contains "you logged nothing to your workspace"; header W:12971 = 2026-11-05T10:23. Both are in the report section 2 as reinforcing, with dates matching. |
| F6 | FIXED | ls -a scratchpad now = cm.txt, cns.out, g.sh, h2t.py, isot, l.py, ln.py, q.py. Report lists exactly these 8. (h2t.py was absent at the first check and is present now; the report matches current state.) |
| F7 | FIXED | ls of /var/folders/.../T shows squire-HANDOVER-2026-11-02.md 17149 and squire-HANDOVER-2026-11-04.md 8226, plus the two named files (12423, 15554). Report adds the squire ones, marked "not verified which session wrote them". |
| F8 | FIXED | ls of the four /private/tmp/claude-501 router folders matches the report list (proj, ups.jsonl, logs, common.py, gate.py, record.py, test_proto.py, test_output.txt, __pycache__, attack.py, run_attacks.py to run_attacks4.py, attack_out_1-4.txt). |
| F9 | FIXED | Report cites W:2921 only ("tags fine but ... (W:2921)"); sed W:2921 contains "those tags are fine, but you don't enact them until they're available". |
| F10 | FIXED | verification-receipts/ is empty (find shows only the dir); report says "(empty, 0 files)". Minor nuance, not a failure: research-notes has 0 files directly and 1 subfolder holding 8 files; report says "8 files + 1 evidence folder", which reads as 8 plus a folder. Not part of F10's ask. Fix if wanted: "1 folder holding 8 files". |

## Verdict: PASS
All of F1-F10 are fixed against the current disk and W. One optional wording nit (research-notes count) noted under F10; it is not one of the F findings.
