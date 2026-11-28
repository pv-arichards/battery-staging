# repoint-rules-by-name

Replace every line-number pointer to AGENTS.md (89 in 17 files) with the rule name; add the by-name line to AGENTS.md; add a check script to the test set (through a reviewed copy). His pick: "Update all, add a check (Recommended)".

Status: in progress.

## Progress (each from the helper's report; checker pending)
- Done by script: docs/specs/2026-11-06-skill-router/spec.md (27), plan.md (11); AGENTS.md rule "Point to rules by name" added.
- review-checklist.md (router restart): 2 repointed (lines 28, 29). Left: line 5 "(line 61)" form, old heading name; not the AGENTS.md:N form.
- squire data-hookup-rootcause-2026-11-03.md: 1 UNRESOLVED (line 316 AGENTS.md:3 is Squire's intro, no rule heading); proposed "Squire AGENTS.md section \"Squire: agent map\"".
- hook-research.md: 3 repointed (lines 112, 115); no rules-file copy exists from when it was written; matched by sentence and 2-line offset in the oldest copy.
- plan-draft-2.md: 11 repointed (8 distinct), 0 left.
- Research on small pieces: record workspace/research/2026-11-09-how-can-agents-be-made-to-split-work-int, check PASS (re-run by me); red-team tool failed; helper removed a stale source from sources.json by hand (disclosed) -> needs an independent check of sources.json fingerprints.
- router restart plan.md: 12 repointed, 0 left. Note: its line-81 question quotes "a suggested default", wording no longer in the rules.
- review-round-1.md (skill-map prep): 2 UNRESOLVED (AGENTS.md:61 twice, Nov 4; no copy from that date). Not edited, no backup.
- workflow spec.md: 1 UNRESOLVED (line 63 AGENTS.md:55 "git writes"; Nov 9 copies put Helpers rule at 55, Git writes at 57).
- workflow todo.md: 2 repointed (lines 3, 4); line 4 confirmed via a Nov 6 check file quoting the rule text, not a rules-file copy.
- copilot-secondary.md: 3 repointed; confirmed via Nov 5/6 check files quoting the rules, not a rules-file copy.
- squire alias-pieces: 1 repointed (Squire "Git writes wait for Jackson's yes"), 1 UNRESOLVED (line 59 AGENTS.md:73 "Pushing waits for Jackson").
- Still running: skill-map brief.md, workflow task_plan.md, copilot-wrapper review-checklist.md, router plan-draft-1.md.
- workflow task_plan.md: 5 repointed; confirmed by a reconstructed older layout (Addy section removed from the Nov 9 copy), not a saved copy.
- router plan-draft-1.md: 3 lines repointed (5 pointers); confirmed by a consistent 2-line offset plus sentences, not a saved copy.
- Still running: skill-map brief.md, copilot-wrapper review-checklist.md.
- skill-map brief.md: 1 UNRESOLVED (line 205 AGENTS.md:61-63 "he is the client"; Nov 9 copies put "You are never the client" at 65). Not edited. Still running: copilot-wrapper review-checklist.md.
- copilot-wrapper review-checklist.md: 2 UNRESOLVED (lines 39, 46 AGENTS.md:59; sentence says plans rule, Nov 9 copies put Git writes at 59). Not edited.
- ALL 14 helpers reported. UNRESOLVED (8 pointers, 6 files): review-round-1.md 50, 119; workflow spec.md 63; alias-pieces 59 (:73); data-hookup 316 (:3, intro not a rule); brief.md 205; copilot-wrapper checklist 39, 46. Also review-checklist.md line 5 "(line 61)" form.
- Next: one helper tries to source the 8 from records written the same days (session transcripts holding Read results of AGENTS.md, check files quoting AGENTS.md:N with rule text), before anything goes to Jackson; then a fresh checker over every changed file.
- Resolver helper: all 8 unresolved + review-checklist line 5 repointed, each confirmed from same-day transcript reads of the rules file (Battery layout Nov 2 to Nov 9 07:50Z: 53 Git writes, 57 Plans, 61 never the client; the Addy section later moved lines down by 4). 0 line-number pointers left in the 17 files except the one inside Jackson's saved words. Next: fresh checker over every changed file.
- Repoint check PASS, 0 blocking (checks/2026-11-09-repoint-check.md). Fixed its note 1: 8 shortened rule names in the old router plan/spec now use the full headings. Open: the check script that stops new line-number pointers (also catching "AGENTS.md ... line N" forms, per the checker note 4), built in a reviewed copy.
