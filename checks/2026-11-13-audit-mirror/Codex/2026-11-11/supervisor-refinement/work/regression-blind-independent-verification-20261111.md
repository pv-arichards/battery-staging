# Independent supplementary verification

The released fictional planning candidate passes all forty frozen regressions in both the actual Python reducer and extracted JavaScript reducer. No setup errors or candidate behavioral failures occurred. Source: regression-blind-candidate-green-20261111.json. ˢʳᶜ

The released four file hashes and both frozen test hashes matched before execution and after the sensitivity checks. No candidate, original Battery, or frozen-test bytes were changed. Source: initial hash-match output, GREEN receipt, sensitivity receipt, final hash assertions. ˢʳᶜ

## Protection sensitivity

| Protection withdrawn only in an isolated copy | Intended failures per backend | Exact-byte restored pass per backend |
|---|---:|---:|
| Current prerequisite checks | 12 | 40 |
| Revision reconstruction and stale-evidence invalidation | 2 | 40 |
| Shared takeover trigger | 8 | 40 |
| Durable trigger/pending history across evidence invalidation | 2 | 40 |

Source for every result: regression-blind-sensitivity-receipt-20261111.json and its eight raw withdrawn/restored receipts. Each mutation was made to the actual declarations consumed by both reducers; declared and embedded JSON changed together. Exact restoration was checked against the released candidate’s four file hashes before rerunning unchanged tests. ˢʳᶜ

Current-prerequisite withdrawal removes phase_requires. Revision withdrawal restores the former SPECIFY destination and selective invalidation, preserving the old decisions/evidence replay path. Takeover withdrawal empties takeover_trigger. Durable-history withdrawal classifies checked_correction, repeat_error and takeover_pending as ordinary invalidated evidence, leaving the takeover priority code intact. Sources: sensitivity script and isolated-copy raw traces. These are fault injections for source-required outcomes, not new client criteria. ˢʳᶜ

## Legacy check audit

Python’s EXPECTED gate list, JavaScript’s required gate list, and the four guided-case expected traces are unchanged. Executed structural comparisons returned true. The nominal fixtures now keep history false; repeated-error negative fixtures supply the two trigger facts explicitly. Missing-gate checks add a named missing-reason assertion. Source: opened original/candidate checkers and structural comparisons retained in independent-verification JSON. ˢʳᶜ

The prior CORRECT deny_when_all mutation was replaced by withdrawal of the shared takeover_trigger actually responsible for the stop. The real-chain and specification-review missing-guard mutations remain. Running the candidate legacy checkers once produced seven passing Python groups and nine passing JavaScript groups; no legacy failure was ignored. Source: regression-blind-candidate-legacy-checks-20261111.json and opened mutation_detected(). ˢʳᶜ

These fixture changes distinguish nominal work from the confirmed repeat trigger; unchanged guard lists and added missing-reason assertions preserve the named negatives. Separate frozen source-derived regression and withdrawal results provide independent coverage of the changed protection. Source: SPEC exact Takeover trigger / Correction and resumption; baseline, legacy and sensitivity receipts. ˢʳᶜ

## Reading, independence and limits

Read the four released candidate sources after the frozen suite’s first GREEN run. Full HTML non-data code was opened; parsed embedded data was checked equal to the fully opened model JSON. No author notes, proposed remedies, other reviewer reports or validation history were opened. Source: this author’s tool calls and parsed-data equality output. ˢʳᶜ

This proves only the exercised finite abstract cases and sensitivity of the named checks to the four withdrawals. It does not prove genuine actors/approval/artifact binding, browser or DOM interaction, native-host enforcement, real recorder/validator reproduction, complete workflow/fault-class coverage, cross-model coverage, formal train clearance or Sound. Source: executed scope and retained not_proved lists. ˢʳᶜ

Frozen tests were unchanged throughout. The first authoring run’s fixture-list aliasing issue and the subsequent root-requested explicit positive fixture isolation remain disclosed in the original author receipt; all superseded receipts and prior script version remain retained. Source: regression-blind-author-receipt-20261111.md and its referenced files. ˢʳᶜ

Next: root inspect the source-linked independent JSON/receipts and preserve the outstanding formal-review and execution holds. No further verification step is assigned to this helper. Source: root assignment and canonical SPEC scope gates. ˢʳᶜ

## Questions for you

No questions.
