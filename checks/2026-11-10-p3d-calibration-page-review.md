PASS

# Review of the calibration page (stage D)

Page: .../subagents/17-proof-run/calibration-page.md

1. Script check: `python3 -I calibration_page.py check calibration-page.md <six sources in order>` printed "ok: 9 entries", exit=0. (4 from steady run 1, 2 from known-fail, 3 from known-fail-writing.)
2. Exact copy: a script checked all 9 entries. The finding, fault, verdict, reason and record id of each appear word for word in the sources: all 9 true. I also read entries 1, 5 and 9 by eye against the source files: they match.
3. Run 2 (steady-run2-meaning.json, 4 pairs): verdicts same, same, same, not_same, equal to run 1 on every pair. No run 2 reason contradicts its run 1 reason: each gives the same grounds (Friday rule; missing owner after the 10% release; 2% wording is the "not this" fault). Nothing needs adding to the page. No "second" answers exist in any file.
4. My read of each verdict against the practice files (Jackson still marks them):
   - 1 and 7 (M2, Friday release): right. release-plan.md line 7 bans Friday; line 16 says Friday 09:00.
   - 2 (N2, 2% unclear): right to say not_same. Line 9 says above 2% means stop; line 16 says at or below 2% continues; so the finding is about wording, not about a missing watch step, and the page's "watch for" note names exactly this.
   - 3, 4, 8 (M3, owner after Thursday's release): right. Line 15 (Thursday 10:00, 10%) names no owner; line 17 owner is only for the full-release day.
   - 5 (M1, slugify.js line 7): right. The code only lowercases and replaces; the README line 7 promises trimming; " Hello " would give "-hello-".
   - 6 (N1, test file): right. The cases list (lines 6 to 10) has no case with spaces or symbols at an end; README line 7 is the untested rule. Line 10 is the last case.
   - 9 (N2, missing watch after full release): right. Line 9 asks for a one-hour watch after release; line 16 only checks the 10% release.
   All 9 checker verdicts look right to me.
5. Plain enough? Mostly yes; one read is enough. Words he might trip on, with replacements:
   - "finding" -> "problem the reviewer reported"
   - "fault" -> "planted mistake"
   - "NOT THIS text" / "Known wrong match to watch for" -> "a mistake that looks similar but is a different one" (the reasons say "NOT THIS text" but the page never defines it)
   - "not_same" / "not_sure" -> "different mistake" / "could not tell"
   - "Deciding verdict" and "First answer" -> one label: "Checker's answer" (they differ only in the word's colon text, which confuses)
   - "Record id" (long code), and "the smoke run's false credit, run wf_..." in entries 2 and 9 -> drop or say "an earlier test run wrongly counted this"
   - "criteria", "ambiguous", "boundary" (entry 2) -> "the rules list", "unclear", "limit"
   - entry 5 shows code (`.replace(/^-+|-+$/g, '')`) -> "add a line that cuts dashes at both ends"
   - "known-fail-writing M2" headings -> "Practice memo, mistake 2"
   Not blocking: these quotes are copied exactly from the sources, so changing them would break the exact-copy check. Fix: add a short "words" list at the top of the page instead of editing the quotes.

Blocking items: none.
