# Router audit: what the checks found about my proposal (2026-11-09)

Purpose of this folder: the second-opinion review of my proposal for finishing the router-plan audit (proposal.md, request.txt, criteria.txt for the Copilot send; this file for the results). Nothing here is approved by Jackson.

## Decision matrix (session router-audit-finish-2026-11-09, reasoning-services decision-matrix)
Ranking, two runs, identical scores (detect_disagreements total 0): D "His decisions first, then the train" 213; C "Review train, fix mode" 196; A "Resume report-only, cap 70" 110; B "New report-only run, bigger cap" 106.
Scorer misreadings found by me (reasoning, not a source): C scored 10 on "His decisions stay his" by reading the 40-helper cap as a decision gate; D scored 8 on cost though it costs about the same as C. D stays first after correcting both.

## Red-team (session 35f30b70-ebb2-4fbb-8b0c-d00161e51069, devils-advocate)
5 of 6 views analysed (auditor abstained: "Meta-boundary guard"). Critical: the fix-mode run cannot finish without Jackson's decisions on own-choice items (pre-mortem: "The Fixer Quietly Rewrites Jackson's Own-Choice Placeholders", high); the outside check script has no protection; no evidence fix mode converges faster while costing more (pre-mortem: "The Audit Hits Cap Again, But This Time With Approved Cost Already Spent", high). Contrarian: heavy automation for a small plan.

## Doubt review (Claude Sonnet, fresh context, doubt-driven-development)
4 blocking: (1) fix mode patches the plan, which the three-draft rule then forbade (since answered: R:355, R:370); (2) question order: record search, then question form, then plan cut, then surviving (mine) picks; (3) every audit finding that is his decision must go to him before a run; (4) moving check-commands.sh would put edits outside the review and break the plan's evidence. Also: cost estimate had no derivation; cap before round 1 is a guess; options were costed one-sidedly; edit permission not asked; contract criteria not written.

## Cross-model offer
Gemini: not operational (Jackson). Copilot chosen: send prepared, not sent (manifest J/checks/copilot-manifests/2026-11-09-93d58744.manifest.json); proposal.md predates his new rules and must be reworked and re-prepared before any send.

## Open question 1 (train reads), options as drafted 2026-11-09 (not answered)
- Extra full-read reviewer after each train round (no train code change; findings outside the train's verdict).
- Rely on Copilot's read of the full plan at station 6 (once, not every round).
- Whole-plan read inside the train for written plans: change workflow.js and verdicts.md through a reviewed scratch copy and copy-back (bat-code-review-workflow SKILL.md lines 103, 105). This was my recommendation, sourced to his pick "Edits, whole plan re-read" (R:370).

## Open question 2 pointers
- The 12 own-choice picks: docs/specs/2026-11-09-skill-router-restart/plan.md, the "Picks of mine" line at the end of section 6 and each inline "(mine: ...)" mark (14 lines; grep -n "(mine" plan.md).
- Contract criteria: to be written from his words only (R:351, R:353), one per line, checkable by reading (bat-code-review-workflow SKILL.md station 3).
