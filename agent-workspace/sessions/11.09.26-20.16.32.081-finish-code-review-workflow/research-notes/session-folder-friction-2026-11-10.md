# Session folder friction: measurements (2026-11-10)

Asked by Jackson (2026-11-10): "look into how you can optimize and make this more efficient. improve the file structure to ensure an agent has all that it needs in order to properly keep track of its session happenings and management for the purpose of deterring drift, token waste, and other processes that add friction to agent work /performance-optimization /supermatt:improve-file-structure/karpathy-guidelines /supermatt:fix-findings"

Scope measured: this session folder (SF) and the layout source, agent-workspace/agent-registry.json "session_template". Nothing moved or changed.

## Measured (commands run 2026-11-10)
1. memory/jackson-answers-record.md: 448 lines, 152,119 bytes. Its header says it began as the record of session 5793485b (2026-11-03); it also holds sections from session cf6a3d03 (Squire, lines 417 and 430). It is the largest file an agent reads before asking a question.
2. Tool output that touched these files (counted from the two session logs; counts include any command naming the file, so they over-count reads):
   - a1302aac: answers record 77,587 chars; handoffs 35,802; locked-settings plan 66,241; review.json 10,820.
   - 686910ba (this side session): plan 34,218; review.json 13,094; answers record 8,757.
3. handoff/ holds 4 files (29,110 bytes); one is SUPERSEDED (9,733 bytes) and is still listed in the manifest. PERF.md (subagents/05-context-size) records the superseded handoff among about 26,000 chars of old files re-attached after the compact.
4. Duplicate content: plans/locked-settings-plan.md and subagents/04-train-review-plan/locked-settings-plan.md are byte-identical (shasum).
5. Empty template folders: reports/, user-prompts/, verification-receipts/ (0 files). Receipts live in J/checks/ (manifest "outputs").
6. session-manifest.json: status_updated_at and last_activity still 2026-11-09T20:16:32 (sign-in time); subagents[] lists 01, 02, 04 only (05 and 06 missing; 03 is planned as the build folder W and does not exist).
7. Subagent folders: none has the tasks/ folder the template requires; 04, 05, 06 have three-word names (template: four).
8. Work that lives outside SF by design: review wf_ folders under ~/.claude/projects/..., the run log J/checks/train-ledger.jsonl, receipts in J/checks/.
9. ram.md is empty (27 bytes, heading only); rom.md is 5 lines.
