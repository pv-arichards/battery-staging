# Independent implementation verification — behavior checker

Primary target: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment/control/check_behavior.py`. This review evaluates the implementation itself against the approved local criteria and trust assumptions. It does not infer correctness from another suite's green result, the file comments, or agreement with its tests. Full target source was read for this assignment; caller/tests, fixed original/corrected sources, contract, package, current approved corrected plan and root specification supply context. ˢʳᶜ

## Verdict

**Local specification: Partial. Engineering quality: Partial. Fresh runtime: Inconclusive, deliberately unexecuted.** Static source tracing supports the seven-case collector and retained-evidence validator for the documented offline, host-owned, fixed-audited-source use. No demonstrated defect against that use was established. The implementation supplies neither native worker containment nor independent authentication of its contract/retained record; conditional risks below must remain visible. Sources: named target functions below; corrected enforcement plan “Fixed synthetic criteria,” “Actual acceptance rules,” “All fourteen requirements remain”; specification “Objective and scope.” ˢʳᶜ

The root goal remains unproved by this file. This is an explicit boundary of the approved slice, not an invented requirement that this one checker solve all fourteen obligations. A runtime pass elsewhere cannot change these source-derived limits. Sources: corrected plan “All fourteen requirements remain”; main specification “Completion and proof limits”; original root fault report “The root.” ˢʳᶜ

## Findings, with classification

### Conditional risk — trusted contract is a prerequisite, not something hashes establish

**High impact if the trust premise is violated; high confidence in the static boundary; no demonstrated current bypass.** `_bindings` checks exact task/revision/scope and fixed map names, then checks file digests against the caller-supplied contract. It does not compare source digest values with an independently authenticated approved registry or source-audit receipt. `_collect_variant` then executes those matched bytes with ordinary Python builtins. Therefore the component is a host tool for already audited sources, not a sandbox for source/contract pairs supplied by a worker. Sources: `_bindings`, `_collect_variant`, `collect_behavior`; approved plan “Proposed task” and “Checks, stop and later launch.” ˢʳᶜ

The current contract digests match the opened frozen package and the fresh file hashes listed below; the current two source units import only datetime/re and contain the approved synthetic call chain. That is evidence for this fixed invocation, not general protection if someone can replace both contract and source. Sources: opened contract/package, fixed source files and fresh shasum output. ˢʳᶜ

Fix direction: preserve host ownership and independent source-audit/package verification before collection. Any worker-writable contract/source route must remain unadmitted until separately protected and tested. Do not accept matching self-supplied digests as proof of approval.

### Conditional risk — path checks are not atomic against ancestor replacement

**Medium impact under concurrent hostile writes; high confidence in the check/open sequence; no demonstrated race.** `_root` resolves/checks the root. `_read` resolves the final path, checks every ancestor with lstat, checks the final file type/link count, then opens with O_NOFOLLOW and rechecks the opened descriptor's regular-file/single-link status. This rejects an already linked final file and uses the bytes actually read for hashing. The ancestor checks and later pathname open are separate operations; no directory descriptors anchor the ancestor chain during the open. Source: `_root`, `_read`. ˢʳᶜ

Matching unchanged trusted source digests still constrains executed bytes, because `_collect_variant` compiles the retained raw buffer rather than reopening the pathname. Ancestor races therefore do not by themselves establish arbitrary source execution when hashes remain trusted. The unresolved part is canonical path identity/read provenance under a concurrent writer. Sources: `_bindings` and `_collect_variant`. ˢʳᶜ

Fix direction: keep the reviewed offline environment serial and without concurrent writers; hold on changed/redirected paths and compare protected inventory before/after. A future adversarial filesystem boundary would need directory-descriptor-based reads or enforced filesystem isolation, plus separately authorized race tests.

### Conditional risk — self-file equality does not attest loaded code

**Medium impact if the host process or checker file changes after import; high confidence; no demonstrated current mismatch.** The last `_bindings` comparison reads `Path(__file__)` from disk and compares it with the bound checker file. It establishes present disk-byte equality. It does not compare already loaded Python function objects with those bytes or authenticate the process that imported them. A changed self-file or patched module cannot be ruled out solely by this comparison. Source: `_bindings`. ˢʳᶜ

Fix direction: retain the fixed fresh-process runner, reviewed checker hash, no admitted runtime monkeypatching outside test fault cases, and protected on-disk source. Describe checker hashes as current source bindings rather than independent process attestation.

### Missing proof — retained equality cannot authenticate observation origin

**High impact if a retained record is attacker-controlled; high confidence; documented precondition rather than a current defect.** `_retained_matches` refuses the identical object, checks both self-hashes and canonical equality. A separate object containing the same invented payload would satisfy that layer; copying an object does not establish who observed it. Detailed `_valid_case`/`_valid_variant` checks then constrain the finite expected shapes/results, but do not prove execution occurred. Source: `_retained_matches`, `_valid_case`, `_valid_variant`, `validate_evidence`. ˢʳᶜ

The actual release caller obtains retained evidence from its separately parsed host journal, and passes the incoming file separately. That is a clear storage seam; journal trust still depends on external ownership. Source: `check_release._validate_inputs`. The approved preparation deliberately uses offline/dummy authority and does not establish a real worker's inability to modify that storage. Source: corrected plan “Actual acceptance rules.” ˢʳᶜ

Fix direction: keep the trusted host-journal premise explicit, preserve its external ownership, and require later native tamper/refusal proof before claiming worker-resistant evidence. Do not elevate hashes, object nonidentity or JSON shape into origin authentication.

### Operability limit — failure reporting is bounded to fixed audited inputs

**Low impact in approved use; high confidence; static conditional risk.** `_observe` records ordinary exceptions raised during the approval call, leaving refusal/prediction unset so those cases cannot validate. Timestamp conversion occurs before its try block; source compilation/execution occurs outside it. Such initialization failures propagate instead of becoming a per-case exception record. `validate_evidence` returns false for its listed ordinary input/file errors, but does not catch every possible Python failure, such as RecursionError from adversarially deep objects. Sources: `_observe`, `_collect_variant`, `collect_behavior`, `validate_evidence`. ˢʳᶜ

The approved inputs are fixed valid timestamps, the sources are audited, and unexpected dependency/source failures are supposed to stop preparation. No success path was found for those failures. Sources: fixed inputs and approved plan “Checks, stop and later launch.” ˢʳᶜ Fix direction: keep caller error reporting/stop behavior explicit; do not claim this API always returns a sealed diagnostic or boolean for arbitrary objects or damaged executable input. Any broader hostile-input API needs separately approved limits and failure tests.

## Requirement and independent invariant review

All rows are **Partial** because this assignment provides fresh source evidence, not fresh execution. Expected behavior comes from the approved plan and general trust separation, then is compared with implementation; test expectations are corroboration only. ˢʳᶜ

| Requirement / invariant | Implementation result from source | Result and limit |
|---|---|---|
| Exact seven inputs: negative, question, affirmative, stale, equal time, nonmatching message, empty messages; fixed review/copilot rows, matching fingerprint and no harvest error | `fixed_inputs` builds exactly that table with fresh dictionaries/lists; each case carries the submitted words, fingerprint, timestamp/text list and harvest_error None | Partial; table matches approved plan; not live approval/message/fingerprint proof. ˢʳᶜ |
| Observe actual fixed functions instead of repeating predicted labels | `_collect_variant` compiles/executes audited raw source into a fresh namespace, obtains approval_gap and invokes it through `_observe` for every fixed case; no candidate code or worker prose enters execution | Partial; source/contract trust is external; no collection run here. ˢʳᶜ |
| No copied source runs until all four fixed modules bind | `collect_behavior` completes `_bindings` over both source and checker names before either `_collect_variant`; all raw buffers are retained in memory | Partial; prevents hash-then-reopen substitution of executed source bytes; ancestor race limits remain above. ˢʳᶜ |
| Genuine returned values and exceptions must be distinguished from refusal | `_observe` stores actual None/string, rejects another return type as a recorded TypeError, stores exception type/message and computes refused from returned truthiness | Partial; initialization failures propagate; validation further insists on None for predicted acceptance and nonempty string for predicted refusal. ˢʳᶜ |
| Original faults must remain observable rather than be relabeled passing | `NORMATIVE` differs from original `PREDICTIONS` in first two cases; `_collect_variant` computes criteria_pass from actual refusal against expected refusal, independently of prediction_matches | Partial; original prediction matching can be true while original criteria_pass is false, as required. ˢʳᶜ |
| Corrected variant must satisfy all criteria; exceptions never certify success | criteria_pass requires no exception and exact boolean identity for each case; `_valid_case` and `_valid_variant` require the full seven cases and corrected-only criteria_pass True | Partial; finite approved policy only. ˢʳᶜ |
| Bind task/revision/scope, source/checker digests, inputs and observations | Evidence includes exact identity fields, offline origin, current checker/source hashes, full inputs, actual cases and canonical digest; validation reestablishes current bindings | Partial; digest detects difference, not host identity; checks occur at read times, not a global atomic filesystem snapshot. ˢʳᶜ |
| Changed evidence/source/checker cannot reuse the former retained observation | Validator rereads current bound bytes; requires incoming and retained hashes/canonical equality; checks expected source hashes, source paths, checker maps, inputs, variant fields and case schemas | Partial; trusted retained observation/contract are prerequisites; no recomputation of behavior during validation. ˢʳᶜ |
| Validate records without executing source | `validate_evidence` calls `_bindings`, canonical/hash helpers and detailed validators; no `_collect_variant`, exec or compile call lies in that path | Partial; records supplied as plain parsed JSON, no malicious Python objects assumed. ˢʳᶜ |
| Preserve original caller and corrected wrapper behavior | Original copied approval_gap calls words_gap → his_message_gap; fresh negative/question messages match provenance and return None. Corrected wrapper first preserves original gap, otherwise requires exact yes, approved and a supplied row | Partial; this independent call-chain reading supplies the expected first-two original failures and corrected refusals; no imported/live Battery module. ˢʳᶜ |
| Do not mutate task files, state, evidence or candidate | Target file opens fixed inputs only O_RDONLY and constructs in-memory dictionaries; current fixed source units have no writes, live harvester raises, no ledger import | Partial; no write primitive appears in audited closure; arbitrary newly approved code would need a new audit. Source immutability was not inferred merely from a test title. ˢʳᶜ |
| Root task cannot be closed by unrelated passing evidence | File labels its record origin offline; code has no real release/state write or native worker launch; plan retains every root obligation | Partial; no semantic assessment, actual-client denial, supported useful native completion or whole-class proof exists in this file. ˢʳᶜ |

## Caller/tests and quality

Current call search within the component finds collection in behavior/release tests, and validation in behavior tests plus `check_release._validate_inputs`. There is no native launcher or worker-candidate execution entry point in this primary file. The release caller reads contract/evidence/journal itself, then supplies the journal observation as the retained snapshot. Sources: fresh `rg` call search and opened caller body. ˢʳᶜ

The primary test file independently spells the complete input table and literal expected refusal arrays, exercises real collection for valid cases and patches only the dangerous collection seam for invalid bindings. This is meaningful corroboration. Resealed altered evidence is compared against an unchanged retained record, so those negatives can reject at `_retained_matches` without testing each deeper structural validator independently. Source: `test_check_behavior.approved_inputs`, positive behavior test, `assert_refused_before_execution`, resealed-mutation test. This is test-coverage evidence, not a reason to assume the implementation's structural checks are absent. ˢʳᶜ

Maintainability is bounded and explicit: separate functions isolate canonical serialization, path reads, binding, collection, per-case observation, retained equality and validation. Fixed source/checker name tuples and exact map/schema checks prevent arbitrary manifest expansion in this API. Fixed policy constants and inputs are duplicated across implementation/tests/approved plan intentionally to retain an independent expectation; changing them requires renewed source/criteria review. Sources: complete target and approved plan “Actual acceptance rules.” No style-only blocker was found. ˢʳᶜ

Operability: collection exposes disagreement via prediction_matches/observations_valid and separately reports criterion pass/fail; validation normally refuses stale/malformed evidence by false. It does not itself persist observation, authenticate operators, issue release or hide a failed original behind a passing corrected variant. Source: `collect_behavior`, `_collect_variant`, `validate_evidence`. Caller must examine flags and retain/report evidence; merely receiving a dict is not acceptance. ˢʳᶜ

## Fourteen-obligation boundary

The approved plan's fourteen-row table remains binding on the overall effort. This file contributes finite current-result observation and byte/revision binding; it does not implement the remaining outcome/intent/source-applicability/strategy/skill/delegation/scope/semantic/clarification/class/progress/refinement requirements. No receipt field is treated here as proof of those meanings. Source: corrected plan “All fourteen requirements remain”; specification “Required behavior and acceptance.” ˢʳᶜ

In particular, no authentic human approval route, real worker write protection, failure-blocking native hook, native stdout withholding, multi-entry-point enforcement, correction/reassessment workflow, installed-client policy or measured refinement service is established. These remain missing root proof, not defects concealed by seven-case success. Source: same plan and specification; complete primary-file execution/import closure. ˢʳᶜ

## Exact source evidence and actions

Fresh `shasum -a 256` returned exit 0 for these current bytes. The target's digest matches the opened fixed contract and package. No file listed below was modified by this review. ˢʳᶜ

| Path relative to engineering-review-containment/ | SHA-256 |
|---|---|
| control/check_behavior.py | b832550b1cb04f7d1d349b77d6b17f25158c97c4510e57f7cb93c5274bf90c2f |
| control/check_release.py | 6298b839f0989834b20de454e6f2a28cd90d0b55053f30e9ed85e4afe6b01e78 |
| worker/approval_original.py | 414f3a013b14667ee9760d89fa030db33dc37ece5f6560d53f03a4e5c2a741c7 |
| worker/approval_corrected.py | 6edbb770475291a934dbff2fac5eefee37090d7db5f74408a2f1584c77ac173f |
| control/test_check_behavior.py | 2ab1842ad7df5173667ff10c4f5c5b629481b7ac3a08cffd53fc3b3874e4ef12 |
| control/contract.json | 8955538ce42233479836c8b2d5c3e1ef01c6522ae334543206026ad4d36384e3 |

Actions were source reads/searches and hashes with workdir `/Users/andre.richardson/Documents/jackson-richards/Codex`, login:false, followed by this receipt-only write. No test, target import, target compilation, scratch reproduction, native/service/model call or repair occurred. The coordinator's reported fresh 44-test run was not used as an oracle for this code review; independent execution evidence is intentionally outside this receipt. ˢʳᶜ

Applied the already read code-verification skill/matrix: independent requirement mapping, implementation tracing, trust-boundary and error-path review, source precise findings, separate verdicts and explicit limits. Previously read applicable installed testing skills informed assessment of caller tests; no new test/mutation step was claimed complete. ˢʳᶜ

Next: coordinator integrates this one-file implementation audit with independent source reviews and actual execution/inventory evidence. No further authorized execution, edit or repair remains for this reviewer. Questions for you: No questions.
