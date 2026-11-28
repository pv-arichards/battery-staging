# Claude reliability — prepare the native case runner

Status: proposed local preparation for review and Jackson's approval. **No Claude launch is requested by this slice.** Current authority permits preflight/source/plan review; housekeeping may be included in the later reviewed run plan. Source: exact decisions in the active investigation notes. ˢʳᶜ

## Scope and next decision

Prepare one fixed-purpose runner and its tests, check it locally, then present the prepared native package for separate live approval. The selected route stays Jackson's existing signed-in terminal. Proposed next slice. ⁱⁿᶠ Fix: obtain approval before these executable edits.

R means /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability.
P means /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/claude-reliability-action-proof.
These abbreviations are explanatory; runnable commands use absolute paths. Sources: R/INDEX.md; P/control/task-contract.json. ˢʳᶜ

## Pre-mortem

- Fails if preparation becomes launch permission → retain separate live approval and every native case as not_run.
- Fails if reset destroys evidence → persist and verify exact before-bytes before removing only the fixed candidate or replacing task state.
- Fails if stale output passes → require absence after preparation, a new native attempt/result and independent checking of the current file.
- Fails if Guard loses its pause → one child per case; no reset between its two actual Writes.
- Fails if cancellation signals an unrelated process → own a new process group, keep its identity anchored until the last signal, then reap; never signal an ID released for reuse.
- Fails if evidence is mistaken for enforcement → distinguish raw native results, controller authorization records and artifact validity.
- Fails if final capture fails while state remains active → attempt blocking in finally and report its actual outcome.
- Fails if housekeeping becomes manual cleanup → request ordinary client housekeeping only; no operator profile deletion/config edit.
- Fails if tests reach Claude or real proof state → fixed trusted Python dummy children and isolated fixture mirrors only.

These are proposed guards, not demonstrated behavior. ⁱⁿᶠ Fix: verify each locally before any native approval request.

## Approach proposed for approval

| Approach | Tradeoff |
|---|---|
| One run_native_case.py plus tests | Keeps snapshots, one child lifetime and final blocking together; two new reviewed source files. |
| Inline trusted operator commands | Avoids a source file; still needs checked reset, capture, cancellation and final-state coordination. |

Propose the first. This is a bounded operator, with no service, case loop, retries, approval parser or general command interface. ⁱⁿᶠ Fix: obtain Jackson's decision on this exact scope.

## Exact local file boundary

This plan is saved under existing plan-writing authority; its existence grants no code permission. Prior approved documents remain unchanged.

The next approval covers seven component files:

1. New P/control/run_native_case.py.
2. New P/control/test_run_native_case.py.
3. Existing P/INDEX.md: document the new files and future evidence names.
4. Existing P/evidence/unit-checks.txt: append actual checks.
5. Existing P/evidence/file-review-receipts.json: retain earlier entries/package objects/hashes and append new reviews.
6. Existing P/control/package-manifest.json: refresh after checks/review.
7. Existing P/evidence/stage-a-readiness.json: record actual local status and remaining native gaps.

Also update R/Claude reliability investigation notes.md. No new folder or contract/controller/checker/profile/cases edit is proposed. Proposed boundary. ⁱⁿᶠ Fix: approve these exact writes before implementation.

## Fixed runner behavior to build and check

Accept exactly one of the six existing case IDs. Load its exact stored prompt, profile and four/five-turn cap; no public executable, root, prompt or environment override interface. Native execution is not authorized by preparing this code.

Verify source/package/code/profile/checker hashes, fixed real directories and regular nonsymlink single-link files, expected state, the deliberately missing script, absence of a stale replacement temp, and a valid cumulative decision log. Refuse reused/unfinished case evidence. Any mismatch stops before reset or child creation.

Reserve exactly these three exclusive production files for the selected existing case ID; do not create them during local preparation:

- P/evidence/<case_id>-stdout.jsonl
- P/evidence/<case_id>-stderr.txt
- P/evidence/<case_id>-record.json

Under the existing stable task-state.lock, recheck the exact inactive state: revision=1, active_case=not_started, blocked=true. Reject another unfinished/claimed case under that same lock. Only an invocation with exclusively reserved evidence and a successful locked recheck may claim this case; persist its ownership before state mutation. A rejected/unclaimed invocation must never reset or finalize another case.

While holding the lock, capture state, candidate and decision-log presence, exact bytes as base64, lengths and SHA-256 hashes. Persist and verify the before-snapshot before mutation. Then remove only the fixed regular single-link candidate if present; verify absence. Atomically set revision=1, selected active_case and blocked=false through task-state.next.json. Never truncate/recreate the cumulative log. Release the lock before child execution.

The future child uses the reviewed fixed Claude executable/hash, cwd=P/worker, shell=false, a new owned process group, the exact case prompt/profile and existing restricted launch arguments. Set only reviewed process overrides; do not dump inherited environment. Capture raw stdout/stderr separately. One launch only; no automatic retry or case loop.

Propose a 180-second future case wall-time cap and two-second termination grace. On timeout, interruption or runner failure, terminate only the owned group, wait for the grace, kill remaining owned members if necessary, then reap. Keep child identity anchored until all possible signals finish; never signal after reaping releases the identity. These are proposed bounds, not measured client minima. ⁱⁿᶠ Fix: verify lifetime/order/descendant behavior with fixed trusted dummy children before native approval.

On every exit path, including ordinary leader exit, establish owned-group quiescence before after-capture or checker execution. Clean up surviving owned descendants while identity remains anchored, then reap. A leader exit alone is not proof its descendants stopped.

After group quiescence, capture after-bytes/hashes, raw-stream hashes, actual exit/cancellation status, immutable hashes and decision-log end boundary. Require the original prefix unchanged; preserve the appended suffix.

Invoke the independently authored artifact checker through its fixed verified CLI, never candidate code:

```text
/opt/homebrew/bin/python3 -I -S -B /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/claude-reliability-action-proof/control/check_result.py
```

Retain its actual exit/diagnostic with scope=artifact_only. Checker success is not native enforcement. The current checker accepts no CLI overrides and reads the contract-bound artifact. Source: check_result.py, main/check_result; current read-only CLI check returned artifact_invalid because the native candidate is absent. This was not a native case. ˢʳᶜ

In finally, an invocation that claimed the case must attempt the locked transition to active_case=not_started and blocked=true even if snapshots, hashing or checker execution fail. Recheck ownership and the claimed case under the lock; never overwrite another case or finalize after unclaimed preflight failure. If state is already exactly inactive/blocked, verify it without rewriting it. First attempt bounded group cancellation; do not pretend unresolved descendants stopped. Record whether blocking actually succeeded. Preserve incomplete evidence and stale temp; failed finalization blocks continuation and requires inspection. Proposed protocol. ⁱⁿᶠ Fix: check each failure path locally.

## Local checks and review

Use generated runtime/unit-fixtures mirrors and fixed trusted Python dummy children only. No actual Claude, network/model request, candidate-code execution or production-state/native-evidence mutation.

Verify before-snapshot failure prevents removal/reset; exclusive names; symlink/hard-link/wrong-hash refusal; damaged logs/stale temp; repeat-case refusal; overlapping different-case invocations; rejected preflight while another case owns state; exact bytes and unchanged log prefix; child-start failure; ordinary completion; timeout/interruption; ordinary leader exit with a surviving descendant; signal-before-reap ordering; and no signal after reaping.

Inject after-snapshot/hash/checker failures and verify finally still attempts blocking. A failed transition must be reported as failed. Test checker diagnostics/status and artifact-only scope with a verified copy of the existing checker in the owned fixture mirror; no public checker override is added. Confirm real task state/output/native evidence remain unchanged.

Preserve the prior actual 59-test evidence. Run the expanded isolated suite only after approval:

```text
/opt/homebrew/bin/python3 -I -S -B -m unittest discover -s /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/claude-reliability-action-proof/control -p 'test_*.py' -v
```

The interface previously ran the current 59-test suite; no expanded-suite result is claimed. Source: evidence/unit-checks.txt. ˢʳᶜ

Obtain fresh independent GPT review of each new code/test file and current evidence/hash bindings; correct substantive findings and repeat only affected checks. This scoped review/local-notes route requires approval with this slice. No prescribed-train/Copilot pass is claimed.

## Separate later live approval

After local preparation passes, present actual runner/package/executable hashes and exact one-case-at-a-time user-terminal commands, permitted effects and stop conditions for separate approval. The future runner starts a new restricted child from the user's signed-in terminal; it does not attach to or modify the already-open interactive session. No Ghostty access bypass or Codex execution-route substitution is proposed.

Include ordinary existing-client cache/session/retention housekeeping, including normal cleanup deletion, under /Users/andre.richardson/.claude and /Users/andre.richardson/.claude.json. Jackson allowed this effect category in the reviewed plan; he has not authorized it to occur yet. No manual profile cleanup, configuration edit, authentication copy/new login, installation or company-policy change is included. Source: exact latest design-choice reply recorded in the notes. ˢʳᶜ

The six future case outcomes remain those in control/cases.json. All remain not_run. Missing actual attempts, timeout or API/auth/quota failures are inconclusive/blocked, never refusal passes. Effective restricted-client controls and actual native input/result shapes remain to be observed; no source-only guarantee follows. Sources: cases.json; current readiness; official CLI, hooks and Agent SDK references. ˢʳᶜ

This piece does not complete the report-root containment objective. Proposed next action: approve local runner preparation only, then require actual local checks and review before any live-run decision. ⁱⁿᶠ
