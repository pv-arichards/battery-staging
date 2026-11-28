# Review r1, parts B (His words) and D (Battery rules) + S5, plan.md draft 1 (2026-11-09)
Result: FAIL
Blocking: 4

S5 result: his three quotes match the record exactly (grep -F: R:353 "Assess how much..."; R:351 "Finish the router"; R:352 "Restart small"). "Name it + basic lock" is in OLD/plan.md:29 exactly. "Practice folder first" is NOT in OLD/plan.md:29 (found OLD/plan.md:313 and R:293).

Findings (part | severity | plan.md line | evidence | fix)
1. D | blocking | 45 (Task 9) | AGENTS.md:107 "A review covers one file per run"; Task 9 gives one helper "the five reviewed files" plus the verdict | split Task 9 into one independent check per file, then one for the verdict line, or name the rule exception and ask Jackson.
2. D | blocking | 24-30, 35-45 | AGENTS.md:63 "run every command the plan names ... keep the output"; F2/commands-run.txt holds only 3 test runs and claude --version; no saved output for wc -l, grep -L, ls, grep -c settings, or any Check command | run each named command read-only (Check commands on a scratch sample file), save output to F2/commands-run.txt before draft 1 passes.
3. D | blocking | 5-14, 21, 39, 65 | AGENTS.md:33-35 plain words; undefined for a non-technical reader: hook, wired, prototype, pre-mortem, "five axes", High/Medium/Low, helper event, agent id, forged notebook line, trick list, saved attack, receipt, "Mac-wide settings", `Skill` tool, `grep`/`wc -l` | define each in the same sentence or replace with plain words.
4. B | blocking | 50 vs 18 | his words: "shaky and insecure foundation"; plan 50: "only if the verdict is shaky or insecure" (and -> or) changes his condition, unmarked | quote his "and" exactly, or mark the "or" (mine) and list it under Questions.
5. B | minor | 7 vs 29 | "Practice folder first" cited OLD/plan.md:29, actually OLD/plan.md:313 / R:293 | fix cite.
6. B | minor | 3, 14-15, 43, 47-48, 68 | author choices not marked (mine) nor listed under Questions: definitions of Foundation/Shaky/Insecure (line 15), KEEP/FIX FIRST/REPLACE vocabulary, Sonnet medium/high effort picks, skills chosen per task, task order, "Done when" text, the 5-file count. Only (mine: scope) and (mine: verdict rule) are marked (AGENTS.md:67 "Mark every decision you make yourself") | mark each (mine) and add to the one-line veto list on line 71, or move to Questions.
7. B | minor | 3 | "Counts as draft 1 of 3 by his answer" - the counting is a note-taker's line (R:352), not his words (AGENTS.md:71 "mark ... as (note)") | write "(note)" or quote only "Restart small".
8. D | minor | 21, 65 | wrong AGENTS cites: :51 is Test-what-he-asked, :75 is handoff (right: :53-55 helpers, :57-59 git, :77-79 fail closed); :39 is Never-water-down (right: :41-43 ask before build); :103 is workspace rule (right: :107). No AGENTS rule covers "no settings change"; cite Jackson's task brief instead | fix cites.
9. D | minor | 65, 69 | AGENTS.md:91 asks each question have "short answer choices and a suggested default"; plan says "no default suggested" and cites :39 (conflicts; memory rule says no picks) | surface the conflict to Jackson as an Anthropic-vs-his-wants style case, do not silently pick.
10. D | minor | 69-70 | AGENTS.md:91 each question needs choices; "Done when" and "Start Task 1?" list none | add choices (yes / change it).
11. D | minor | 35, 41 | AGENTS.md:55 "Hand small tasks, research and lookups to a Sonnet or Haiku helper"; Tasks 1 and 7 are lookups owned by "me" | give them to a Sonnet/Haiku helper with model and effort named, or note why not.
12. D | minor | 8 | AGENTS.md:63 / Checklist: new folder OUT purpose documented ("this plan only") - ok; F2 purpose line present - ok. No finding. (listed for completeness)

Passes: plan only the next piece (sec 4 one-liners); helpers on Sonnet with effort named for Tasks 2-6, 9; no git write and no settings change stated (line 21, 3); nothing built before his yes (47, 70); fail closed stated (21); three drafts (line 1); checklist (04:50:45) and commands-run (04:50:21) both older than plan.md (04:51:26). Nothing he decided is dropped; none of his questions is re-asked.
