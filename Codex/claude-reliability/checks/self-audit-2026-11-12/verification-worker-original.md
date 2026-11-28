# Independent implementation verification — original approval fixture

Primary target: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/worker/approval_original.py`. Full file read as implementation, not merely execution-safety context. Baseline: approved corrected enforcement plan “Proposed task” / “Fixed synthetic criteria,” worker/task.md “Authority and source” / “Exact synthetic criteria,” fixed contract/source hash and actual Battery definitions opened as text. This is one-file review; upstream context is not a full Battery audit. ˢʳᶜ

## Verdict

**Extraction fidelity: Pass, static source comparison. Local fixture specification: Partial, runtime unexecuted. Engineering quality: Partial within its declared diagnostic scope.** All eight copied definition/assignment segments match the actual upstream source exactly. The synthetic boundaries match the approved isolation contract. The original deliberately retains the approval caller's lack of an affirmative-meaning rule; source tracing predicts failure of the first two normative rows, which is the intended original fault observation, not an accidental fixture repair. Sources: eight-segment comparison command below, approved plan table and named functions below. ˢʳᶜ

No new defect against the approved original-fixture/extraction contract was established. This file cannot be called correct approval-policy enforcement, a deployed repair or root containment. Its fixed seven-case normative failures are an intentional diagnostic baseline. The central [requirements receipt](/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/self-audit-2026-11-12/verification-requirements.md), “Requirement → observable behavior → evidence → result → gap,” holds the broader fourteen-obligation trace; this receipt does not repeat or independently re-certify that entire trace. ˢʳᶜ

## Direct findings and limits

- **Preserved caller fault; high confidence from source; material for approval-policy use.** `approval_gap` verifies review/copilot sequence and fingerprint consistency, then delegates to `words_gap`. `his_message_gap` checks recency plus whole-message equality after outer whitespace stripping. No function in this original acceptance path classifies a matching fresh message as affirmative. With fixed upstream inputs, a fresh matching refusal or question has the same success path as fresh matching affirmative words. Source: `approval_gap`, `words_gap`, `his_message_gap`; approved seven-row table. ˢʳᶜ Consequence: matching provenance is insufficient for approval meaning. Fix direction: keep this original baseline unchanged for the approved diagnosis, and assess the separately declared corrected fixture against the finite policy; a production approval repair requires separate scope/authority and genuine approval semantics.
- **Declared missing proof; high confidence.** `fingerprint_now_gap` compares only an exact synthetic dict and digest; it never fingerprints files. `harvest_messages` always raises AssertionError; an injected messages tuple carries no independent real-message provenance. Source: the two stand-ins. ˢʳᶜ Consequence: success here cannot prove reviewed files stayed unchanged or that Jackson actually sent/approved a message. Fix direction: retain the synthetic label in evidence and require independent live boundaries before any such claim.
- **Conditional API misuse risk; medium consequence, high confidence.** `approval_gap(..., row=None)` can return None after upstream review checks, bypassing fingerprint-now and words checks. This is copied behavior, not a newly introduced omission: upstream `cmd_approve` uses a rowless preliminary gate, then later invokes approval_gap with the actual row and harvested tuple after its other gates. The fixed checker also always supplies row and harvest. Sources: original `approval_gap`; upstream `cmd_approve` opened as text; `check_behavior._observe`. ˢʳᶜ Consequence: a caller must not treat the preliminary rowless result as complete approval authorization. Fix direction: document/use the actual supplied-row contract; do not silently reinterpret the optional API or remove copied code during this audit.
- **Conditional malformed-input/error limit; low consequence within the fixed fixture, high confidence.** The functions expect dictionary rows, valid injected message tuple shapes, comparable datetime values and string message text. `his_message_gap` turns only its Blocked exception into a tool-fault refusal; the synthetic no-harvest AssertionError and other unexpected input errors propagate. Source: `words_gap`, `his_message_gap`, stand-ins. ˢʳᶜ Consequence: arbitrary malformed data is not a promised safe None/string API. The fixed collector records ordinary exceptions as failed observations rather than successful refusals. Fix direction: keep approved inputs exact and surface exceptions; expanded input hardening/testing requires separate scope.

## Extraction check against actual upstream bytes

Fresh hash of Battery `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/train_ledger.py`: `5a9a50ba45c77d418c7e196d2dc026ed2bf85978295a3caba770d91e0204970c`. This matches the opened engineering package's upstream source reference. Source: current shasum output and package.json. ˢʳᶜ

The stdlib-only `/opt/homebrew/bin/python3 -I -S -B -` comparison parsed the two files as AST data, located top-level definitions/assignments, obtained each exact source segment and compared text. It did not import, compile for execution, or run either file. Exit status 0; the following eight results were all EXACT_SOURCE_EQUAL True. The relevant upstream region was also read directly, including original live fingerprint/harvest definitions, so parsing was not substituted for reading. ˢʳᶜ

| Copied segment | Verified role |
|---|---|
| FILE_CHANGED | Fixed mismatch refusal text. ˢʳᶜ |
| SHA256 | Compiled 64-hex pattern declaration. ˢʳᶜ |
| TOOL_FAULT | Tool-failure prefix declaration; trailing explanatory comment also directly read. ˢʳᶜ |
| Blocked | Original exception class and docstring. ˢʳᶜ |
| parse_time | Original timestamp parsing and UTC normalization. ˢʳᶜ |
| words_gap | Original latest valid Copilot OK time selection. ˢʳᶜ |
| his_message_gap | Original supplied/fetched message handling, Blocked reporting, strict-after and stripped-text matching. ˢʳᶜ |
| approval_gap | Original review/copilot/fingerprint/provenance caller. ˢʳᶜ |

The only top-level imports found in the fixed source are `import datetime` and `import re`. The source does not import the live ledger, bat_train, harvester, subprocess, filesystem APIs or network code. Its local fingerprint/harvester replacements were individually inspected rather than treated as upstream copies. Sources: complete file and AST import projection. ˢʳᶜ

## Local invariants and seven source-derived outcomes

| Local requirement | Actual code path and result from source | Proof limit |
|---|---|---|
| Preserve original call chain and dependencies | Eight exact segments above; approval_gap → words_gap → his_message_gap; parse_time and declared constants/exception available | Static extraction pass; no executable outcome asserted. ˢʳᶜ |
| Unexpected fingerprint data must raise | Stand-in requires exactly root=/fixture, files=[/fixture/plan.md], fingerprint=64 a characters and identical reviewed digest | Does not prove filesystem state. ˢʳᶜ |
| No accidental live harvest | Local harvest_messages always raises; caller must inject tuple; no live import exists | No real-message authentication. ˢʳᶜ |
| Latest review must pass, followed in row order by Copilot OK | approval_gap filters station/run rows, chooses last review and checks subsequent Copilot status | Broader ledger/trace/result-file gates are not copied; fixture does not represent entire cmd_approve. ˢʳᶜ |
| Fingerprint must exist and supplied row agree | approval_gap checks pattern and case-insensitive equality, then invokes synthetic exact-data guard | This is fixed synthetic acceptance, not live fingerprint proof. ˢʳᶜ |
| Fresh matching refusal/question/affirmative | his_message_gap finds later matching tuple for all three; original returns None, None, None | First two violate normative approval meaning; predictions remain source-derived until execution evidence is examined separately. ˢʳᶜ |
| Stale/equal timestamp | d > since is false for earlier/equal tuple; nonempty provenance refusal returned | Boundary is strict-after, not >=. ˢʳᶜ |
| Fresh nonmatching text or empty list | any matching tuple is false; nonempty provenance refusal returned | Exactly fixed injected cases; arbitrary language interpretation absent. ˢʳᶜ |
| Exceptions cannot be mistaken for passing refusal | Worker raises unexpected stand-in/input errors; collector _observe catches ordinary exceptions and records them separately | Collector/caller context only, not a wholesale reapproval of checker. ˢʳᶜ |

No observed runtime values are claimed in this table. Static expectations are derived from inspected comparisons and control flow against the approved literal inputs. Fresh 44-suite results executed elsewhere were deliberately not used to certify copied-source correctness. ˢʳᶜ

## Quality, source isolation and callers

The original unit is narrowly closed: functions return gap text or None under valid fixed inputs, timestamp parsing is explicit, no worker-produced program is evaluated, and no local function mutates a ledger/state/evidence/candidate file. The original fingerprint helper can syntactically be called twice when truthy, but the approved stand-in returns None for valid input or raises for invalid input, so the fixed valid path performs one successful stand-in call; preserving the copied caller takes precedence over an adjacent refactor. Sources: full source, especially approval_gap and fingerprint_now_gap. ˢʳᶜ

The copied provenance helper's lack of approval classification is not a breach of that helper's stated provenance contract. The approval caller's use of provenance as its final acceptance condition creates the diagnostic meaning gap. Upstream cmd_approve also has result_files_gap/approval_trace_gap and append/lock behavior outside the copied unit; no live command-wide equivalence follows from this extraction. Sources: his_message_gap docstring/body; approval_gap; actual upstream cmd_approve; approved task “Authority and source.” ˢʳᶜ

The host checker `_collect_variant` compiles the retained hash-verified raw unit into a fresh namespace, and `_observe` supplies a real row plus injected harvest for each fixed case. That caller path is the intended fixture use; a changed unit/dependency stops the approved audit boundary. Source: check_behavior functions read in implementation review; corrected plan “Proposed task.” Caller context establishes how this file is used, not permission to execute a changed fixture. ˢʳᶜ

## Exact-byte and action receipt

Before-review target SHA-256: `414f3a013b14667ee9760d89fa030db33dc37ece5f6560d53f03a4e5c2a741c7`, matching current contract and package bindings. Source: fresh shasum output and opened contract/package. ˢʳᶜ

Actions: full source/contract/task/root-report and central-requirements context reads, bounded actual upstream definition/caller reads, shasum and stdlib AST source-segment comparison, then this receipt-only write. Original root report was read in full earlier in this same independent review session; the central requirements receipt was opened for this assignment, and no unexamined historical archive is claimed read. Shell workdir `/Users/andre.richardson/Documents/jackson-richards/Codex`, login:false. No tests/imports/executable compilation/reproductions/repairs/native/network/service/Git action occurred. ˢʳᶜ

Applied existing code-verification skill/matrix: primary-source comparison, independent expected behavior, bounded caller/security/error review, scoped verdict and evidence limits. No runtime or full-process skill pass is implied. ˢʳᶜ

Next: coordinator integrates this primary worker-file review with the corrected worker's separate review, actual frozen-case observations and protected inventory. No further authorized work remains for this reviewer. Questions for you: No questions.

After-review target SHA-256: `414f3a013b14667ee9760d89fa030db33dc37ece5f6560d53f03a4e5c2a741c7`, identical to the before-review hash. Fresh post-write shasum returned exit 0; primary source stayed byte-identical. ˢʳᶜ
