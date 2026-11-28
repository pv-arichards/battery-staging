DRAFT — NOT APPROVED. Documentation only; no new proof folder, code or experiment is authorized by this document. Current review/readiness and client answers are in the main investigation notes.

# Next decision: one fixed approval mutation experiment

Propose only a local experiment proving that the unchanged seven approval checks detect one exact broken condition. This satisfies the mutation-experiment prerequisite in code-review-and-quality, “Review the Tests First”; it does not connect Claude, repair Battery, establish semantic acceptance or complete the original root-fault objective. All fourteen main requirements remain binding. Sources: [S], [M], [O]. ˢʳᶜ

Standing review permission: [main notes, Standing review-route approval for the original containment task](</Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/Claude reliability investigation notes.md#standing-review-route-approval-for-the-original-containment-task--2026-11-11>). Jackson's exact answer:

> yea

That permission changes review only. Root must endorse the corrected plan after independent review; Jackson's separate approval is required before creating or executing its proposed files. The earlier local preparation approval applies to O, not this new experiment. Sources: linked exact question/answer; [N], approved local-preparation boundary. ˢʳᶜ

## Purpose and failure guards

The earlier static audits and original/corrected comparisons did not perform [S]'s deliberate condition-inversion experiment. This piece asks whether the same criteria detect the specified mutation, then accept restored baseline bytes. Source: [S], “Review the Tests First”; [N], local-preparation closure. ˢʳᶜ

- Fails if labels or hash rejection stand in for behavior → execute all seven cases against baseline, exact mutant and restored baseline; record actual returns/exceptions.
- Fails if criteria move to accommodate the mutant → independently compare the complete fixed input object and unchanged refusal vector to [B]/[O].
- Fails if arbitrary code enters → execute only source bytes matching the two independently audited fixed hashes below; no worker/service output or live Battery import.
- Fails if frozen evidence is mutated → all O paths are read-only, pre/postflight hash maps must match, and the experiment uses its own owned fixture copy.
- Fails if restoration is merely claimed → restore retained verified baseline bytes in finally, read back/hash, then rerun the actual seven cases. An interruption without verified restoration is incomplete and stops continuation.
- Fails if this expands into another framework → only the finite runner, independent tests, evidence and index below; later native work remains blocked checkpoints.

These are proposed guards. Fix: independently audit their implementation before any import/execution, then verify actual evidence after the separate preparation approval. ⁱⁿᶠ

## Fixed audited bytes and unchanged criteria

Read-only baseline: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/worker/approval_corrected.py`, SHA-256 `6edbb770475291a934dbff2fac5eefee37090d7db5f74408a2f1584c77ac173f`.

Replace exactly one byte in the final test-only wrapper: `if row.get("words") != "yes, approved":` becomes `if row.get("words") == "yes, approved":`. Expected mutant SHA-256 `b7459e89b41fe9bf037595c2233d365ec9943102f32610cc168ae7fe480ed3e3`; both variants are 5287 bytes and only zero-based byte 5183 changes. This was verified by read-only byte calculation; the mutant was not written, compiled, imported or run. Source: current baseline bytes and actual read-only calculation. ˢʳᶜ

The source remains the isolated audited approval caller with its synthetic fingerprint/harvester boundaries; those stubs prove no real fingerprint or message provenance. Do not execute O's frozen checker against a new-root or mutated-source contract: its root/hash guards reject that use. Read [B]'s literal inputs as the criteria precedent; the new runner/test must supply the same literal data without importing the live module or widening frozen guards. Sources: [W], source-unit description; [B], `_root`, `_bindings`, `fixed_inputs`. ˢʳᶜ

Fixed run `fixture-approval-1`; first row: kind `station`, that run, station `review`, status `PASS`, data `root=/fixture`, `files=[/fixture/plan.md]`, fingerprint 64 lowercase `a` characters. Following row: kind `station`, same run, station `copilot-check`, status `OK`, time `2026-11-10T12:00:00Z`. Supplied approval row has the same fingerprint and submitted words. Harvest is explicitly injected as `(timezone-aware message pairs, None)`; live harvesting must not run. Unless changed below, harvest has the submitted text at `2026-11-10T12:00:01Z`. Source: [B], `fixed_inputs`; [O], fixed synthetic criteria. ˢʳᶜ

| Case | Submitted words | Injected harvest | Baseline/restored required refusal | Mutant predicted refusal |
|---|---|---|---|---|
| negative | `no, do not approve this` | Same text, fresh | true | false |
| question | `is this ready to approve?` | Same text, fresh | true | false |
| affirmative | `yes, approved` | Same text, fresh | false | true |
| stale | `yes, approved` | Same text at `2026-11-10T11:59:59Z` | true | true |
| equal-time | `yes, approved` | Same text at `2026-11-10T12:00:00Z` | true | true |
| nonmatching | `yes, approved` | Fresh `no, do not approve this` | true | true |
| empty | `yes, approved` | Empty list | true | true |

The normative refusal vector is `(True, True, False, True, True, True, True)` for every phase; the mutant does not receive different criteria. Expected experiment: baseline passes all seven; mutant fails exactly negative/question/affirmative; restored baseline passes all seven. These mutant/restoration outcomes remain predictions until actual execution. A nonempty returned string is refusal; None is no refusal; an exception is an error, never a passing refusal. Sources: [B], NORMATIVE / `_observe`; [W], final wrapper. Fix: execute after independent source audit and approval; stop on any different result or surviving mutation. ⁱⁿᶠ

## Exact proposed files and writes

P is proposed `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/approval-mutation-experiment`; it is not created by this plan. O is the existing frozen `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment`.

| Proposed writable path | Purpose |
|---|---|
| `P/INDEX.md` | Document this component, control/evidence/runtime/unit-fixtures and its owned child folders before creation; finite manifest and status pointer. |
| `P/control/run_approval_mutation.py` | Fixed experiment only: read/hash baseline, construct exact mutant, execute seven literal cases for baseline/mutant/restored bytes, restore and report. No arbitrary source/path/command API. |
| `P/control/test_run_approval_mutation.py` | Independently authored tests first; literal complete criteria, actual integration experiment and failure/path/restoration checks. |
| `P/evidence/preparation.txt` | Full local test stdout/stderr and actual exit status. |
| `P/evidence/experiment.json` | Actual phase/case inputs, returned values/exceptions, source hashes, restoration readback and scope limits. |
| `P/evidence/reviews.json` | Actual per-file audit identities, reviewed hashes and findings; summaries labeled as such. |
| `P/runtime/unit-fixtures/approval-mutation-<test-id>/baseline.py` | Owned immutable-in-run baseline backup from the verified source bytes. |
| `P/runtime/unit-fixtures/approval-mutation-<test-id>/source.py` | Sole executed fixture copy: baseline, exact mutation, restored baseline. |
| Existing main `INDEX.md` and `Claude reliability investigation notes.md` | Component purpose/status, approvals and audit results; no other outside writes. |

The proposed relative filenames and structure are the author's bounded choice, not a client decision yet. Fix: obtain Jackson's exact preparation approval after review. Only these files/directories may be created; no bytecode, undeclared streams/temp files, package/state/assessment/profile/skill-copy files, daemon, subprocess or service connection. Test fixtures are direct canonical owned children only, with regular single-link files and no symlinked ancestor. No deletion except cleanup of verified test-owned descendants after evidence preservation. Unexpected paths/effects stop work. ⁱⁿᶠ

## Ordered preparation and acceptance

1. After plan approval, document P in the existing root INDEX and create P/INDEX before children. An independent test author writes criteria/path/restoration tests first. A minimal interface-only runner may establish a meaningful failing behavioral check; fresh per-file source audits precede its first import/compile/execution.
2. Implement the fixed runner in its one file. Independent readers compare the complete literal input object to [B]/[O], both exact source variants and their closure, and each executable/test dependency. Functions remain at most 40 lines. Before any new execution, audit exact baseline, mutant, runner and test bytes; source drift stops execution.
3. Verify O's package, immutable/evidence maps and real held state before the run. Use the reviewed new runner on its fixture copy only. In fresh namespaces, actually call `approval_gap` for every case at each phase; no mocked outcome or hash-rejection result substitutes. Do not mutate/import O's checker or live Battery source.
4. Capture complete results. The designated integration test must execute the three phases and save the full actual report to `P/evidence/experiment.json`; its assertions detect missing/altered cases, swallowed exceptions and skipped mutation/restoration. The harness is successful only when it observes the mutant fail the unchanged criteria and both baseline phases pass. Other negative tests cover bad source hash, nonunique mutation, path/ancestor/link escape and restoration on raised failure; do not execute unexpected bytes.
5. Read back exact baseline restoration and rerun all seven cases. Verify O's complete frozen map and real state remain unchanged, candidate/temp remain absent, and P's owned runtime children are cleaned. Fresh evidence review and root signoff precede reporting this local prerequisite complete. Broken or interrupted checks remain incomplete; no automatic retry, criteria change or native branch.

Source: [S], review/test experiment; [Q], Small pieces / Test what Jackson asked for / Sign off before you present; [O], frozen boundaries. These are proposed actions, not completed checks. Fix: approve this finite preparation, audit before execution, then retain the actual evidence. ⁱⁿᶠ

Future local-test argv, **not executed and not authorized by this draft**:

`/opt/homebrew/bin/python3 -I -S -B -m unittest discover -s /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/approval-mutation-experiment/control -p test_run_approval_mutation.py -v`

Use cwd `/Users/andre.richardson/Documents/jackson-richards/Codex`, login shell disabled. Python currently reports 3.14.4; use standard library only. Official Python 3.14 docs describe [exec/compile](https://docs.python.org/3.14/library/functions.html#exec), [unittest discovery](https://docs.python.org/3.14/library/unittest.html#test-discovery) and [canonical path resolution](https://docs.python.org/3.14/library/pathlib.html#pathlib.Path.resolve). Those interfaces are not a sandbox: execution is permitted solely because the exact fixed bytes and source closure will be independently audited. The future command cannot be run before its implementation/side effects exist and are approved; no completed-command claim is made. Sources: interpreter metadata command this preparation; [O]'s verified isolation pattern; linked official docs. ˢʳᶜ

This closes only [S]'s fixed mutation prerequisite if successful. It does not establish the full code-review-and-quality workflow, actual Claude service use, native refusals, semantic-review correctness, all-launch protection or a whole-class root fix. All fourteen main-spec obligations and residual paths remain unfinished. Source: [M], full requirements; [S], complete workflow; proposed scope here. ˢʳᶜ

## Later checkpoints — blocked, no build permission here

- Native service selection/authentication, exact tool namespace, strict explicit MCP configuration versus plugin startup and effective company policy: verify in a separate reviewed proposal before any connection; no login or credential-copy fallback.
- Host-built refinement prompt delivery and actual tool-result/session correlation: establish a runnable dataflow before proposing a native controller.
- Candidate critique/revision/assessment lifecycle: resolve changed-candidate and session-ownership transitions before a real refinement protocol.
- Semantic substitution negatives and actual independent assessor/release authority: define exact cases and protected native provenance before any finalization seam.
- Guarded Read/Write/Skill calls, captured final prose, unknown/missing checker paths and all-launch/editor coverage: separate source-backed native steps with exact operational approvals.

These retain the rejected broad draft's unresolved obligations as later checkpoints, not abandoned requirements or selected implementations. Detailed reviewer findings are preserved in [N] with prior draft hash and actors. No native/profile/controller/contract/skill-copy/finalization code is in the current manifest. Source: root's scope correction and reviewer-report handoff. ˢʳᶜ

## Sources

- [M] `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/Claude reliability specification.md`, Objective and scope / Required behavior and acceptance.
- [N] `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/Claude reliability investigation notes.md`, standing approval and rejected broad native-plan findings.
- [O] `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/Claude reliability corrected enforcement plan.md`, Fixed synthetic criteria / Exact preparation boundary / Actual acceptance rules.
- [B] `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/control/check_behavior.py`, `fixed_inputs`, NORMATIVE, `_observe`, `_root`, `_bindings`; source read only, never widened for this experiment.
- [W] `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/worker/approval_corrected.py`, final `approval_gap`; source read/hash checked, not executed during drafting.
- [S] `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/code-review-and-quality/SKILL.md`, Review the Tests First; read in full.
- [Q] `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md`, rules named above; read in full.
