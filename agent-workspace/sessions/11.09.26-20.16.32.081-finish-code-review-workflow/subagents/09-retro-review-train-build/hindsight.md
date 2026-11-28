# Hindsight check (reasoning-services hindsight, session 54102fd1, 2026-11-10, full mode, 4 of 4 perspectives)
Decision checked: keeping the 40-helper, refute-every-finding-first design after the 2026-11-05 run.
Tool verdict: bias level HIGH; its one validated lesson: a retrospective can reframe a judgement call made under uncertainty as a known mistake.

Knowable at the time (from records, not memory):
- 2026-11-05 run result: "finder works; root-cause step fails; refuter cut off at the 40-helper cap; fixer/council/runner never ran" (his-words-all.md line 12819).
- The code's order: refuters for every finding before root and fix (workflow.js line 413).
- Anthropic's workflow guide was installed (scale to the ask; no silent caps).
- After each 2026-11-10 run: journal counts, 30-31 of 40 helpers refuting.

Not knowable at the time: how many findings plan reviews would raise (54, 37, 42); the 40-52% duplicate rate; the 38,000-character instruction load per helper; that the false "returned nothing usable" text hid the cap.

Lessons that survive: (1) the core loop never finished one full run, yet watcher, gates, Copilot and copy-back were built around it; (2) a blocking question left unanswered was filed "do not re-ask" and dropped; (3) a third run was started after two runs blocked the same way, with the counts in hand.
Lessons that die: "should have predicted the finding counts" (not knowable); "should have known about the instruction load" (not knowable without measuring).
