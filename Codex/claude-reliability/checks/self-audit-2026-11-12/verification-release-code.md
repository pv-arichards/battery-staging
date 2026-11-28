# Independent verification: release implementation

## Verdict and scope

**Local specification: Fail on a conditional source-level write-error path. Engineering quality: Fail on the same path.** A complete readable final journal row can outlive a failed final flush check without retaining a marker that keeps the next read held. This is a source-level counterexample, not a reproduced runtime result; no fault injection or target execution was authorized or performed. Source: the exact control flow detailed below; approved corrected enforcement plan, “Exact preparation boundary.” ˢʳᶜ

Primary file only: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/control/check_release.py`, fully read; SHA-256 `6298b839f0989834b20de454e6f2a28cd90d0b55053f30e9ed85e4afe6b01e78`. Context files are dependencies/callers and are not collectively approved here. Source: full current file read and `shasum` output. ˢʳᶜ

The scope is offline dummy release logic. `_fixture_root` refuses the actual component before acquiring its lock, so the findings below do not demonstrate native release or actual-task activation. Source: `_fixture_root`, `check_release`, `read_release`. ˢʳᶜ

## Findings

### Medium: failed final-journal fsync can leave a later-readable acceptance

Confidence: high in the source ordering; runtime occurrence not reproduced. Location: `_append_journal`, `_check_locked`, `_require_no_replacement`, `_committed_history`, `_state_agrees`, `check_release`, `read_release`. ˢʳᶜ

The violated approved invariant is: “Missing/failed state or journal writes keep acceptance held; state replacement is flushed and atomically renamed, and the final record is read back.” Source: corrected enforcement plan, “Exact preparation boundary,” SHA-256 `51c731b2558a3634c7966660da78e8f35833e42d8b33bf514b97883da0f79a73`, opened and hashed this review. ˢʳᶜ

Exact source trace, assuming valid current fixture inputs and supported retained receipts:

1. `_check_locked` reads/validates journal and current history, validates candidate/evidence/assessment and unused decision ID, constructs `new_state`, then appends `release_pending`. Source: `_check_locked`. ˢʳᶜ
2. `_replace_state` writes and fsyncs `state.next.json`, renames it over `state.json`, fsyncs the control directory, and checks state readback. The rename consumes `state.next.json`. Source: `_replace_state`. ˢʳᶜ
3. `_check_locked` appends a matching `release_decision`. `_append_journal` performs `stream.write(raw)`, `stream.flush()`, then `os.fsync(stream.fileno())`, followed only afterward by `_read(path).endswith(raw)`. Source: `_check_locked`, `_append_journal`. ˢʳᶜ
4. If this final fsync raises after the complete final row is readable, the public `check_release` catches OSError and returns `_held`. Its finally only closes the lock. No rollback, durable error mark or retained replacement mark is written on that exception path. Source: `_append_journal`, `check_release`, `_replace_state`. ˢʳᶜ
5. A later `read_release` reacquires the lock and calls `_state_agrees(root, _journal(root))`. `_journal` accepts a complete matching pending/final pair; it cannot inspect whether the earlier fsync succeeded. Source: `read_release`, `_journal`. ˢʳᶜ
6. `_committed_history` requires no `state.next.json` and compares the latest final row with `_decision_row(state, 'release_decision')`; the already replaced `new_state` and its final row match. It requires `origin='offline-dummy'` and `active is False`; the constructed state has both. Source: `_committed_history`, `_require_no_replacement`, `_make_state`, `_decision_row`. ˢʳᶜ
7. `_state_agrees` requires `held is False`, revalidates the same candidate, evidence and supported semantic receipt through `_validate_inputs`, then compares stored state with `_make_state(...)`. Those checks do not record or recheck the failed final fsync. Source: `_state_agrees`, `_validate_inputs`, `_make_state`. ˢʳᶜ

Conditional consequence: the first call returns HELD, yet the next read can return the accepted dummy state when the complete final bytes remain readable and all other bindings are unchanged. The condition is about readable bytes after an I/O error; no power-loss survival or actual filesystem fault is claimed. This runtime consequence is not reproduced because this task forbids new fault runs. ⁱⁿᶠ Fix: after separate authorization, target only the final fsync after its row is flushed, then inspect both public results and exact bytes; retain an explicit in-progress/error condition through final durability/readback verification so reads cannot accept an unverified completion.

This is separate from the test gap: the existing global fsync mock fails at the first pending append, and the final-append mock raises before final bytes are written. Neither exercises the condition above. Source: `test_flush_failure_cannot_return_acceptance`, `test_final_journal_append_failure_leaves_uncommitted_state_held`, dependency context only. ˢʳᶜ

Smallest repair direction: preserve a read-checked transaction condition until final journal flush and readback succeed; do not clear it during the earlier state rename. Any additional persistent path or changed recovery protocol requires approval of that manifest/protocol change. No repair was made here. Source: current marker lifetime and approved fixed write manifest. ˢʳᶜ

### Low: initial-state comparison does not enforce JSON field types

Confidence: high in source; no malformed-state execution performed. Location: `_committed_history`, initial-state branch. ˢʳᶜ

With no committed final row, the function builds the intended initial dictionary and uses only `if state != initial`. It does not check exact types of `schema_version`, `task_revision`, `active` or `held`. Other boundaries use strict identity/type checks, including `type(task_revision) is int` for final rows/assessments, `active is False` for committed state and `held is False` for accepted reads. Source: `_committed_history`, `_validate_decision_row`, `_validate_assessment`, `_state_agrees`. ˢʳᶜ

Conditional consequence: Python dictionary value equality can treat numeric/bool aliases as equal, so a decoded initial state using numeric flags or boolean version values can pass this initial check before a new valid assessment replaces it with accepted state. The malformed fixture scenario was not executed under this review boundary. ⁱⁿᶠ Fix: validate exact key/type/value schema before initial-state equality, then add separately authorized controls for each version and flag alias.

The affected scope is malformed offline fixture state; this does not show actual-task release because the real root is refused first. Source: `_fixture_root` and call order. ˢʳᶜ

## What the implementation actually checks

The public APIs always reacquire a nonblocking exclusive lock; they do not cache accepted outcomes. Busy-lock OSError and listed validation exceptions return held. Source: `_lock`, `check_release`, `read_release`. ˢʳᶜ

Input locations are fixed to the fixture candidate/evidence paths. Reads reject noncanonical paths, non-directory ancestors, symlinks and multiple hard links, then check regular/single-link descriptor identity. Root acceptance is restricted to one canonical direct child of the runtime fixture area. Source: `_fixture_root`, `_path`, `_read`, `_validate_inputs`. ˢʳᶜ

The checker reparses the full newline-terminated journal, rejects unknown event shapes, unmatched/interrupted decisions, reused assessment IDs and reused pending IDs. Complete final rows carry state and assessment digests, task/revision/scope, origin and host actor; the latest final must equal the row reconstructed from current state. Source: `_journal`, `_validate_receipt`, `_validate_decision_row`, `_decision_row`, `_committed_history`. ˢʳᶜ

Behavioral evidence is compared against the latest relevant retained observation, including full payload and raw-evidence byte hash. The behavior dependency reopens current fixed source/checker bytes, validates their contract hashes and checks fixed case inputs/outputs against retained evidence. This validation does not rerun source or establish that a trusted host actually executed it. Source: `_validate_inputs`; dependency `check_behavior.validate_evidence`, `_bindings`, `_retained_matches` and its explicit trust contract, opened as context. ˢʳᶜ

The latest semantic receipt for current candidate bytes must exactly match the supplied assessment and configured assessor actor. Supported judgment, current task/revision/scope, candidate/source/checker/evidence bindings, explanation, limits and target variant are checked. A fresh assessment can replace a prior accepted decision; a consumed decision ID cannot be used again while history is retained. Source: `_validate_inputs`, `_validate_assessment`, `_check_locked`. ˢʳᶜ

`_make_state` separates review acceptance from code acceptance: a supported fault review can accept the review while rejecting original code; corrected code acceptance also requires corrected criteria true. All constructed accepted states remain inactive and explicitly offline-dummy. Source: `_make_state`. ˢʳᶜ

## Material conditional risks and boundaries

- Host storage is a trust boundary, not authenticated evidence. A party able to rewrite the retained journal, contract and state together can construct matching dummy rows or restore an older coherent history; hashes and actor strings do not authenticate that party or supply an external anti-rollback counter. This review demonstrates no worker access to that storage and reports no native exploit. Source: `_validate_inputs`, `_validate_assessment`, `_journal`, `_committed_history`; plan “Actual acceptance rules,” which reserves real semantic/native enforcement for later. ˢʳᶜ
- The stable-lock assumption depends on trusted directory ownership: `_lock` locks the opened file, but no implementation here prevents an external actor replacing the path afterward or changing source/candidate paths between separate reads. The code checks canonical/type/link conditions and reacquires for each API; it does not build OS containment. Source: `_lock`, `_path`, `_read`, `_validate_inputs`; plan's native boundary. ˢʳᶜ
- Interrupted pending decisions and leftover replacement files remain held, including later calls. No automatic trusted recovery operation is implemented. This is conservative refusal, but recovery/availability remains a separate requirement before broader operational use. Source: `_journal`, `_require_no_replacement`, public API inventory. ˢʳᶜ
- Resource-exhaustion and arbitrary interpreter exceptions are not comprehensively caught: public catches list OSError, ValueError, TypeError, KeyError and AttributeError; inputs are read/decoded without explicit size/depth bounds. This is no proof of success manufacture, but the documented held-result interface is not established for every possible checking fault. Source: `_read`, `_decode`, `_journal`, public API exception lists. ˢʳᶜ

These are boundaries to verify if scope expands, not claims that trusted-host compromise or hostile concurrent mutation is part of the currently authorized dummy experiment. Source: approved plan local/native separation. ˢʳᶜ

## Local requirement map

| Local invariant | Source evidence | Result |
| --- | --- | --- |
| Actual task never accepts dummy decisions | `_fixture_root` rejects real root before lock/write | Source-supported; fresh behavioral proof separate |
| Latest current bindings and retained evidence required | `_validate_inputs`, behavior validation dependency | Partial; trusted storage assumed |
| Missing/contradicted/unknown/stale semantic judgment holds | `_validate_assessment`, latest same-candidate semantic equality | Partial; record validation only |
| Review/code statuses remain distinct | `_make_state` | Source-supported; runtime evidence separate |
| Replay/unfinished decision refused | `_journal`, `_check_locked`, replacement marker | Partial; no external rollback anchor |
| State and final journal agree | `_decision_row`, `_committed_history`, `_state_agrees` | Partial; final-fsync exception defect above |
| Failed state/journal operations keep subsequent acceptance held | Exception paths and marker/pending behavior | Fail on conditional complete-final-row fsync path |
| Readers/writers use same stable lock | Both public APIs call `_lock` | Partial; no adversarial path-replacement proof |
| All malformed state types rejected | Initial branch uses value equality only | Partial; low finding above |

Source: the named primary functions; approved plan “Exact preparation boundary” and “Actual acceptance rules.” ˢʳᶜ

## All fourteen original requirements remain broader

| Original requirement | What this one file provides / remaining gap |
| --- | --- |
| Preserve actual outcome | Fixed dummy status distinctions; no general task-completeness judgment |
| Current spec and plan | Fixed task/revision/source/checker binding; no changing-work contract service |
| Unresolved intent/authority | Dummy assessor identity/origin checks; no actual human message or approval check |
| Research before action | No source-applicability or research enforcement |
| Strategic/adversarial thinking | No assessment of reasoning quality |
| Relevant skills | No execution or relevance check for skill steps |
| Partition/delegate/integrate | No agent-work or integration enforcement |
| Find defects without scope expansion | No general defect discovery/repair-authority control |
| Relevant checks before building | Consumes fixed evidence; does not establish authoring order or check relevance generally |
| Actual current result | Main limited contribution: byte/receipt/state binding; trusted-host execution and real semantic judgment remain external |
| Refuse bad work, permit correct completion | Dummy held/accepted transitions; final-fsync conditional defect; native refusals unproved |
| Repair class/siblings | No whole-class or alternate-path search/enforcement |
| Clear useful progress | Returns statuses/reasons; no assessment that work advances the actual request |
| Refine/endorse | No Claude service convergence, required critique or human endorsement enforcement |

Source: main specification “Required behavior and acceptance,” read in full this review, SHA-256 `55ad15c14d29bc206a01beada9bf59c782c92f8d1413b7c279ec9a2223f97805`; primary complete source; approved plan “All fourteen requirements remain.” These gaps are not permission to declare the root objective complete or silently expand this file's approved scope. ˢʳᶜ

## Evidence and unperformed work

The primary source, approved local acceptance rules and main requirements were reopened and hashed in this review. Caller tests were read in full in the preceding independent release-test review; relevant positive, marker, final-write, readback and fsync bodies were reopened here. Source: actual read/hash commands. ˢʳᶜ

No reviewed code was imported, compiled or executed; no new fault test/reproduction, source/settings/Git repair, native run or service request occurred. The separately green existing suite cannot prove the absent final-fsync scenario, and this report does not represent its source trace as a reproduced failure. Source: task boundary, tool activity, exact existing test fault placement. ˢʳᶜ

## Next action

Coordinator: independently inspect the named final-append and subsequent-read branches against the plan invariant. Keep the conditional finding explicit; obtain separate authorization before reproduction or correction, then verify the particular failed-final-fsync/read sequence rather than relying on the existing green count. Source: approved review-only boundary and identified source path. ˢʳᶜ

## Questions for you

No questions. No new test or repair permission is inferred. Source: delegated review-only instruction. ˢʳᶜ
