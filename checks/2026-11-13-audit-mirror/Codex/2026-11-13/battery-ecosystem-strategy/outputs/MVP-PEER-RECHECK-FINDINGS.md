# Battery MVP — correction recheck findings

Supplementary correction re-review, 2026-11-13, round 1 made exhaustive. Not formal clearance, runtime proof, MVP, folder or architecture selection. Only read-only reads, searches and hashes were run; no code, settings, Git state or existing document was changed. ˢʳᶜ

## Reviewer identity

- Self-description (system prompt): `claude-opus-5-5`, desktop Code session. ⁱⁿᶠ Reason: self-report only.
- Logged identity: `work/battery-mvp-review-source-record.json` → `logged_model_records`: `logged_model: "claude-opus-5-5"`, `logged_effort: "medium"`, session `c20ffbe9-bd17-422e-9ce8-55b3b9544e62` (this session). ˢʳᶜ
- Route: settled. Jackson, 2026-11-13, exactly: "Stop talking to me about Opus. I know you're on Opus. I put you on Opus." ˢʳᶜ
- Helpers used for reading (round 1 exhaustive pass): three Sonnet, medium effort, read-only. Their quotes were spot-checked by exact-text search before use (all 23 checked quotes found). ˢʳᶜ

## How exhaustive this is

Covered:
1. Every line the correction removed (diff of r1 → corrected), checked for a replacement.
2. Every one of the 28 lines it added, split into claims, each checked against its cited source.
3. Every claim in the reconciliation, checked against its cited source and hashes.
4. Full reads of E, O, R, C, P (both files), H, S and the scout notes, to find accepted requirements the assessment drops.
5. V read in full for the internal-review question; W's check-running code read.

Not covered: J beyond its status, Technical and Current-step sections; `jx-audit-tree-shake/SKILL.md`; settings and hook files were not hash-compared. A next round could still find issues there. ⁱⁿᶠ Fix: read those if Jackson wants that scope included.

## Files assessed (SHA-256)

| File | SHA-256 |
|---|---|
| outputs/MVP-REUSE-ASSESSMENT.md (primary) | `74839321dd9aeda4b3dc5ddb56a941e4198c18de529e5e701b8637dc08e870cb` |
| outputs/MVP-REVIEW-RECONCILIATION.md | `c9c1bd3db77905001203939a202dfed3b0e6e6d84adba672a0d5696fc63c08f0` |
| outputs/MVP-PEER-CHALLENGE-FINDINGS.md | `7a03ad844c7e81c56cf7e9a27a9aedce195801385411c0b5a6d35a95ac688a8e` |
| outputs/MVP-PEER-CHALLENGE.md (packet) | `40f45a3402847eea86c9fa62fb8031191072a06c0a3058873e91dd8d5dd530be` |
| work/battery-mvp-reviewed-target-r1.md | `30812bb9ae9e035c837f48245d832a8ff53b7e87c845aaabc0d4a88259976d65` |
| work/battery-mvp-review-source-record.json | `f1a57d72ff51e3884cab5e25dd5dc02e2f7976bdc65318ad695b1c7a5956252f` |
| work/battery-mvp-challenge-route.json | `2184eff32e92d8704e9dde7a93b8fb13b1d05e0d17c53055c7bf3f1cbe0a1ee6` |
| work/battery-mvp-current-user-record.json | `f2e172d474863139da5c2ef3203cb12f3dbb4cd11feb590df3c4d7cd2c36a163` |
| V CODEX-REVIEW-INSTRUCTIONS.md | `cf1364a0f274ffeead492c4377b0aedbdfdd74be58786da013d7c4e7b8b0ca18` |
| H HARNESS-MAP.md | `a1fe818db44c7cc19a60b6d731b0969d06146f312e35262d0cf141e69612d2a0` |
| S codex-supervision/SPEC.md | `dc792a6136a9d621c89c2915bdf35c0cd5173ff8a3310b4ff5a1db4f2b12e6d7` |
| W workflow.js | `75ac91ec27ae13dc6f8f7d6edceafa6e937d10626a073db52c3473a3799f14fa` |
| T train_ledger.py / bat_train.py | `5a9a50ba…c970` / `d423becc…3922` (match packet) |
| T train_watcher.py / copilot_check.py | `16c6e86f…` / `b0c175b6…` (match assembly record, per helper hash run) |

`work/` = `/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work/`.

## 1. Disposition of each original finding

| Original | Disposition given | Verdict | Evidence |
|---|---|---|---|
| F1 Codex re-review | Valid; added | Accurate | H "Latest fixed assignment"; S items 5, 8. ˢʳᶜ |
| F2 Copilot/helpers in reviewer seat | Valid gap; deletion rejected | Accurate, but see N10 ("check-by-check") and N2 | V step 14 requires Copilot outside review with Jackson's `yes <run code>`. ˢʳᶜ |
| F3 No Jury mechanism | Valid; absence qualified | Accurate; omits reviewer's 260-file search (N14) | J status; saved search. ˢʳᶜ |
| F4 Withholding vs watcher | Inventory added; overstatement rejected | Accurate | r1 watcher row already denied all-action containment. ˢʳᶜ |
| F5 Byte recheck | Withdrawn; protection named | Accurate | `approval_gap` → `fingerprint_now_gap`. ˢʳᶜ |
| F6 Run identity | Partly valid; counterevidence added | Accurate | `window_gap`, `live_runs`, `run_is_closed` (closed by approval or close row). ˢʳᶜ |
| F7 Writing / fix mode | Clarified; two claims rejected | Accurate; my "first-pass blocked" and "no evidence at all" were wrong | W `main`: `if (open === 0 && !st.madeFix) return finish(... 'CLEAN')`. ˢʳᶜ |
| F8 Folder axes | 2×3 table | Accurate | Corrected table. ˢʳᶜ |
| F9 Fingerprint framing | Bounded concern | Accurate | `record_review` one-file rule; `after_review` stores files. ˢʳᶜ |
| F10 Paths | Conditional risk | Accurate | `workspace_root`, `append_ledger` uses `TRAIN_LEDGER`, `copilot_check` `resolve()`. ˢʳᶜ |
| F11 Chat citations | Replaced with records | Accurate, but two new citations do not resolve (N15) | Saved records hold Jackson's quotes with UUIDs. ˢʳᶜ |

No original correction failed outright. ˢʳᶜ

## 2. Findings, ranked

### A. Accepted requirements missing or weakened (present in r1 too; my first challenge missed them)

| # | Severity | Section | Jackson's source (exact) | Problem | Fix |
|---|---|---|---|---|---|
| N1 | High | Fixed scope, row 1 | O, "Earlier blueprint instruction": "if I'm talking to Claude, then something needs to trigger the mechanism to get Codex on board to do its supervisor job." H diagram: "Claude-session trigger REQUIRED". ˢʳᶜ | No row requires the trigger that attaches Codex to a Claude session. The MVP could pass roles on paper with no attachment. | Add to Fixed scope row 1 and to the E06/E10/E11 evidence column. |
| N2 | High | Fixed scope, row 2 | S "Settled client answers", takeover trigger, Jackson: "Yes."; S item 8: "As soon as the agent repeats the same error after receiving a clear, checked correction, the supervisor/reviewer takes over". ˢʳᶜ | Row 2 mentions takeover re-review but never when takeover starts. | Add the trigger to row 2. |
| N3 | Medium-High | Fixed scope / E06–E11 row | S "Settled client answers": "Before each work chunk, before consequential actions, after results, and before completion". ˢʳᶜ | Supervisor check timing absent. | Add to the E06/E10/E11 row. |
| N4 | Medium-High | Fixed scope, row 6 | S item 9: "Deliver interventions and questions directly and auditably in a separate supervisor chat, without worker selection or paraphrase." ˢʳᶜ | "legitimate correction/reporting" drops direct, unparaphrased delivery. | Quote item 9 in row 6. |
| N5 | Medium-High | Fixed scope | S "Monitoring coverage": "All applicable obligations in [M], 'Required behavior and acceptance,' are incorporated". ˢʳᶜ | Only substitution and evidence rows carried; stop-for-intent, research, skills, defect, class-repair and refine-before-presenting rows are not. | Add one row: all R "Required behavior and acceptance" rows apply to MVP supervision. |
| N6 | Medium | Fixed scope | R "Objective and scope": "Codex must exemplify the same requirements throughout this effort." S item 10: "It cannot exempt itself". ˢʳᶜ | Supervisor's own standard not preserved. | Add to row 1 or 2. |
| N7 | Medium | Fixed scope, row 4 | O "Restricted toolset may pass MVP": "This does not waive the fixed Claude/Codex roles, required Jury path or goal-substitution containment within supported work." ˢʳᶜ | Non-waiver sentence dropped from the row. | Append it to row 4. |
| N8 | Medium | Assessment-wide | O "Next boundary": "agents must consider researched reuse, adaptation, composition and custom construction when no ready-made package fits." ˢʳᶜ | Governs the reuse assessment itself; not cited. | Add to Fixed scope; use it to frame the folder table. |
| N9 | Medium | Coverage rows E06/E10/E11; E01/E05/E07/E09; E02–E04/E12; E13–E15 | O: "I do not want to have overpowered resources being utilized for underpowered tasks"; O: "per-partition points remain required"; O: "There should not be a route that fails because we neglected to create an error boundary"; E: "I don't have to constantly monitor the output of work from agents"; E02 "distinguish root causes from symptoms"; E14 preventive mechanisms; E15 "evaluate declining recurring defects, faster remedy and less preventable review rework". ˢʳᶜ | Rows drop resource fit, per-partition points (the row's "remain open" can read as the points requirement itself being open), failure branches, reduced monitoring, root cause, upstream prevention and the E15 measure. | Add each to its row's candidate behavior or evidence column. |

### B. Unflagged conflict in Jackson's records

| # | Severity | Section | Evidence | Fix |
|---|---|---|---|---|
| N16 | Medium | Fixed scope, row 5 | R: "Coverage is every Claude Code task, including terminal/editor use." P: "Preserve this case's earlier scope as history". O records current desktop use. ˢʳᶜ | Row 5 states desktop only and does not surface that R's selected scope is every Claude Code task. Fix: state both and put the conflict to Jackson (see Questions). |

### C. Introduced or left by the correction

| # | Severity | Section / function | Evidence | Consequence | Fix |
|---|---|---|---|---|---|
| N11 | Medium | Row "Router `check_clean_review`; W `fixMode`, `finish`, `main`" | r1 said "It does not execute the supplied command" and "Do not elevate metadata validation into operational proof"; both removed. ˢʳᶜ W does not run the check either: it sends it to a `jx-runner` helper (`runPrompt`, `mk('jx-runner', 'check:r' + round, …)`) and accepts `didRun = o.ran !== false && typeof o.exitCode === 'number'`. ˢʳᶜ | Test evidence is a helper's report checked only for shape, by both router and W. The correction hides that. | Restore both sentences; add that W relies on `jx-runner`'s report. |
| N12 | Medium | Row "Router `after_review` … `approval_trace_gap`" and "Ledger `review_trace_gap`…" | V: internal review uses Codex's own helpers; "do not invent a native Workflow call, a Claude persona loader or a watcher receipt." `review_trace_gap` requires a watcher row naming a `jx-*` helper. ˢʳᶜ | The accepted Codex review route cannot produce the trace the current approval gate demands. Reusing the gate as is either refuses every Codex review or invites faked receipts. ⁱⁿᶠ Reason: from source, not run. | State the conflict in both rows; require a Codex-route trace design before reuse. Replaces earlier R6. |
| N13 | Low-Medium | Row `T/bat_train.py → fingerprint` | r1 "a fingerprint does not establish test execution or meaningful correctness" removed. ˢʳᶜ | Byte match can be read as quality. | Restore it. |
| N10 | Low | Reconciliation F2 | Says target "requires a check-by-check role/evidence mapping"; assessment maps three categories only. ˢʳᶜ | Reconciliation overstates the correction. | Reword one or the other. |
| N14 | Low | Reconciliation F3; Jury row | Saved search covers 4 files; reviewer's search covered 260 files (errors suppressed). ˢʳᶜ | Checked scope understated. | Cite both with limits. |
| N15 | Low | Assessment header; frontier paragraph | Cites "this revision's administrative change record" and "skill-routing checkpoint"; no files by those names. Nearest: `work/battery-mvp-reconciliation-check.json`, `outputs/BATTERY-SKILL-ROUTING.md`. ˢʳᶜ | Citations do not resolve. | Use exact paths. |
| N17 | Low | Same `check_clean_review` row | "Built results require … `fix: true`" applies only to CLEAN built results (`check_clean_review`). ˢʳᶜ | Slight overstatement. | Say "CLEAN built results". |
| N18 | Low | Frontier | r1 "delegated-research step has not been completed" softened to "does not certify". ˢʳᶜ | Gap less visible. | Restore the fact or cite its completion. |
| N19 | Low | Frontier | r1's pointer to "Helpers run on Sonnet or Haiku" and "needs an established permitted route or explicit exception" removed. ˢʳᶜ | Later reviews have no named route rule in this document. | Add one sentence naming the rule for later reviews. |
| N20 | Low | Fixed scope row 1 | E, Jackson: "The checker can be substituted for what I'm currently created via the supervisor". Cited O section does not hold this. ˢʳᶜ | "No duplicate routine checker is selected" is weaker than his words and miscited. | Quote him; cite E. |
| N21 | Low | Coverage row E13/E15 | S settled answers: order-swapped A/B evaluation, proposed-vs-current comparison, history-length comparison (future-only). ˢʳᶜ | Not carried. | Add as future evaluation obligations. |
| N22 | Low | Header; reconciliation Result | "has not received independent re-review" written 17:58; this recheck exists since 18:04. ˢʳᶜ | Stale after this file. | Note this supplementary recheck; still not formal clearance. |
| N23 | Low | Reconciliation Result | "No … hook, review gate or settings were repaired or removed" is hash-proven for the four T files only. ˢʳᶜ | Partly unproven. | Narrow the claim or hash the others. |
| N24 | Low | Source key O | Assessment read only named O sections; N1, N8, N9 come from unread O sections. ˢʳᶜ | Root of several misses. | Read O in full. |

Rejected helper point: the E06/E10/E11 row "overstates E06/E10/E11". The row is labelled a candidate proposal (mine), and roles come from O/H, so mapping them there is not a source claim. ˢʳᶜ

## 3. Requirements and protections

- E01–E15 are all present by ID; content weakened as N9. ˢʳᶜ
- Protections kept: byte recheck, trace/layout checks, live-piece guard, Copilot outside review. ˢʳᶜ
- Hidden reductions: N11, N13, N18, N19. ˢʳᶜ

## 4. Boundaries

Explicit: folder, DoDs, implementation, native trials and Sound held; no formal clearance; native services unavailable. ˢʳᶜ Gaps: N19, N22.

## Answered by Jackson

1. N16 settled. Asked whether R's "every Claude Code task, including terminal/editor use" or O's current desktop use governs the MVP, Jackson answered exactly: "Every Claude Code task" (2026-11-13). ˢʳᶜ Fix for the assessment: Fixed scope row 5 must state MVP coverage is every Claude Code task, desktop and terminal/editor; desktop proof does not cover terminal, and terminal proof does not cover desktop. The owner of O (BLUEPRINT-NOTES) should record this answer; this file does not edit O.
2. Future scope only — not part of current MVP work (Jackson, 2026-11-13: "but thats future scope"). Future host context, 2026-11-13. Jackson, exactly: "this will eventually run in a new program i just devised called Druid which will be the coding partner where within it, all 4 system LLMs can cross communicate in one place helping me to accomplish work tasks. like a chat using websockets". Asked how Druid relates to Squire, exactly: "Druid, Squire, and Gallant all have separate focuses that align to my overarching career goals". ˢʳᶜ Consequence for the assessment (ⁱⁿᶠ, reasoning): Druid is a separate future place to run, so Claude Code proof does not transfer to it; each place needs its own proof. Not an MVP scope change; the MVP answer above stands. Asked which 4 system LLMs, Jackson picked: "Claude, Codex, Copilot, Glean". ˢʳᶜ
