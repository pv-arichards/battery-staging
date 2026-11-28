# Battery MVP — independent-challenge findings

Reviewer: Claude, model identity as stated by its own system prompt: Opus 5.5 (`claude-opus-5-5`), main desktop Code session. Not independently verified. ⁱⁿᶠ Reason: no tool can confirm the serving model.

Route status: Jackson, 2026-11-13, exactly: "yes it counts. yes you are the reviewer for this." This records that this run counts as the independent challenge and that this reviewer is the reviewer. ˢʳᶜ Source: current chat.

Input: `MVP-PEER-CHALLENGE.md` in this folder, the only file opened. No other source opened, no code run, no hash checked, no helper dispatched. All findings judge only the packet's embedded evidence. ˢʳᶜ

Not a Sound claim, folder choice or architecture selection.

## Findings, ranked by severity

### 1. High — independent re-review of Codex-authored corrections is missing from the target

- Evidence: packet Contract requires preserving "independent re-review of Codex-authored corrections." Blueprint, Fixed role assignment: "reviewer independence during Codex-authored takeover remain separate obligations." The target's "Fixed scope" list and coverage rows do not mention it. ˢʳᶜ
- Violated: packet Contract; O, Fixed role assignment.
- Fix: add a fixed-scope row — a Codex-written correction is re-reviewed by someone other than Codex before acceptance; cite O and list evidence still needed.

### 2. High — the reuse candidate approval chain puts Copilot and Claude helpers in the reviewer seat

- Evidence: `record_review` sends CLEAN to `"copilot review"`; `result_files_gap` and `copilot_trace_gap` require a Copilot result in the `copilot-runs/` layout; `review_trace_gap` requires `jx-*` Claude helpers. ˢʳᶜ Codex appears nowhere in this chain.
- Violated: O, Fixed role assignment ("Codex is the reviewer"). Adding Codex on top makes three reviewers, against the target's "No duplicate routine checker is selected" and E11 "duplicated checks." ˢʳᶜ
- Target gap: it notes CLEAN goes to Copilot but only says "reconcile with current owners"; it does not name the role conflict.
- Fix: add a row stating the conflict; list which existing checks move to the Codex review route and which are dropped as duplicates, before reuse.

### 3. High — no inventoried mechanism for the Jury path, and existing waiting logic would misread it

- Evidence: Jury path required for MVP (O). No reuse-table row covers Jury escalation or return. Inspected escalation goes only to Jackson (`record_review` writes "sent to Jackson"). Waiting is detected by substring "sent to jackson" in `next` (`waiting_for_jackson`, `piece_sent_row`, `closed_while_stalled`). ˢʳᶜ
- Consequence: a run waiting on the Jury would not count as waiting; `closed_while_stalled` would treat it as stalled. ⁱⁿᶠ Reason: reasoned from excerpts, not run.
- Fix: add a Jury escalation/return row marked "no mechanism found in inspected code"; require a Jury-aware waiting state, not more wording matches.
- Follow-up check, 2026-11-13 (Jackson: "Yes, open them"): CONFIRMED. A search of all 260 files under battery-harness `tools/`, `.claude/agents/` and `.claude/skills/` (linked folders followed) found no file naming "jury". ˢʳᶜ The Jury owner's SPEC.md says "Planning only; no implementation, installation, activation" and, under Technical sections, "No build/dev/test/install command for this service exists in this draft." ˢʳᶜ So the MVP's required Jury path has no built mechanism to reuse; it is new work dependent on the Jury owner's open criteria.

### 4. Medium-High — route withholding relies on the watcher, which by its own notes cannot withhold

- Evidence: MVP requires unsupported routes "actually withheld" (O). Watcher documented limits: Bash-typed paths not checked, Bash writes outside locked places not checked, stalls not detected. ˢʳᶜ The agent `tools:` allowlist (jx-finder: `tools: Read, Grep, Glob`) is the more direct candidate and is not inventoried. ˢʳᶜ jx-finder has no write tools, so it is weak evidence for write containment. ⁱⁿᶠ
- Fix: add a "route withholding" row with both candidates and their known gaps; require desktop Code proof that a withheld tool is actually refused.

### 5. WITHDRAWN — approval does re-check current file bytes

- Follow-up check, 2026-11-13: `train_ledger.py` `approval_gap` requires the approval fingerprint to equal the latest review PASS row's fingerprint, then calls `fingerprint_now_gap`, which recomputes the fingerprint from the row's stored root and files with `bat_train.fingerprint` and refuses with FILE_CHANGED on mismatch. ˢʳᶜ Source inspection only; not run.
- Remaining fix for the target: state this protection in the reuse table so it is preserved on any move.

Original finding, kept for the record:

- Evidence: `after_review` stores a fingerprint; shown `cmd_approve` only checks the `--fingerprint` format; no shown gate recomputes or compares it. `approval_gap` is not in the packet. ˢʳᶜ R requires changed code to invalidate earlier proof. ˢʳᶜ
- Fix: open `approval_gap`; record whether it recomputes and compares the fingerprint.

### 6. Medium — new run identity may erase failure history

- Evidence: R: "Changing labels, run identity or task framing cannot erase an unresolved requirement." `earlier_row(run, …)` and `check_replan_approved(run)` are scoped to one run ID. ˢʳᶜ Linkage of a new run to prior work is not shown. ⁱⁿᶠ
- Fix: inspect `check_job_root` and run creation; record the result under goal-substitution containment.
- Follow-up check, 2026-11-13: PARTLY CONFIRMED. ˢʳᶜ Source inspection only; not run.
  - `cmd_new_run` makes a fresh random run ID; `--work`/`--seq` are optional. A run without them has no link to any earlier run.
  - With `--work`/`--seq`, `piece_return_gap` refuses a second return only after `work-complete` listed the piece in `failed_pieces`. It does not count an earlier run's review REPLAN, FAIL or BLOCKED.
  - `check_replan_approved` and `earlier_row` look only within one run ID.
  - `check_job_root` only checks the review folder matches the job's stored folder; it does not link runs.
  - Consequence: after a REPLAN or FAIL review, a new run on the same file appears able to start with a clean review history. ⁱⁿᶠ Reason: inferred from source; no run made. Fix: carry REPLAN/FAIL state by work identity (file or job piece), not run ID, and add a test that a new run on a REPLAN'd file is refused.

### 7. Medium — "writing" reviews pass with no evidence

- Evidence: `check_clean_review` returns immediately for `kind == "writing"`; `result_files_gap` relies on it. Built reviews require `fix is True`, so a first-pass clean built review is blocked. ˢʳᶜ
- Violated: R, "Prove the actual current result."
- Fix: add both to the `check_clean_review` obligation column; state whether each is intended.

### 8. Medium — folder alternatives do not match E03's comparison

- Evidence: E03 compares "overhaul, selective replacement and a new-folder rebuild." Target option 2 ties new folder to selective reuse; option 3 names no location; selective replacement in the current root is absent. ˢʳᶜ
- Fix: lay out two axes — location (current root / new folder) × reuse level (keep / selective / rewrite) — and score every cell the same way.

### 9. Low — fingerprint framing allows collisions

- Evidence: `fingerprint` hashes `name\0data\0` with no lengths. One file `a` = `x\0b\0y` hashes the same as files `a` = `x`, `b` = `y`. ˢʳᶜ Worked from the excerpt; not run. Low real risk because the file list is stored separately. ⁱⁿᶠ
- Fix: length-prefix each name and data before hashing; list as a reuse obligation.

### 10. Low-Medium — relocation splits paths

- Evidence: watcher `default_ledger` derives from its location; `train_ledger` `DEFAULT_LEDGER` is absolute. Watcher uses `abspath` (does not follow links); `copilot_check` uses `resolve()` (does). ˢʳᶜ After a move, the watcher locks one ledger while the tool writes another unless `TRAIN_LEDGER` is set; via a link, the two can compute different workspace roots. ⁱⁿᶠ
- Fix: name both in the path map row.

### 11. Low — some ˢʳᶜ claims point to unretained sources

- Evidence: several target claims cite "current chat" or "this chat's read history." ˢʳᶜ A reviewer cannot check these.
- Fix: point each to a saved transcript or receipt path, or mark ⁱⁿᶠ with reason.

## Checked and found present

- All of E01–E15 appear in the target's coverage table. ˢʳᶜ

## Not verified

- That the packet's "Complete target" matches the file with SHA-256 `30812bb9…`; no hash run.
- Source-file SHA-256 values.
- All callers, `DECIDERS`, `trace_watcher_lines`. (`approval_gap`, `fingerprint_now_gap`, `check_job_root`, `cmd_new_run`, `piece_return_gap` were opened in the follow-up.)
- Whether subagent frontmatter hooks fire in the desktop Code tab.
- Claims cited to "current chat" in the target.

## Follow-up status

Jackson, 2026-11-13, exactly: "Yes, open them". ˢʳᶜ Opened read-only: `train_ledger.py` (`fingerprint_now_gap`, `approval_gap`, `cmd_new_run`, `piece_return_gap`), `bat_train.py` (`check_job_root`, `earlier_row`, `check_replan_approved`), the Jury owner's SPEC.md (status, Technical sections, Current step), and a text search of battery-harness tools/agents/skills. Results: finding 3 confirmed, finding 5 withdrawn, finding 6 partly confirmed. Nothing was run, changed or written outside this file.
