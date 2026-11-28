# Battery MVP — N1–N24 independent re-review findings

Independent re-review of Codex's documentary corrections, 2026-11-13. Codex's "Fixed" labels were not taken as proof; each was checked against the primary source. Read-only file reads, searches and hashes only. No code, tests, models, helpers or services were run; no reviewed document was changed. Not Sound, runtime success or formal/native-service clearance. Raw findings; Codex reconciles afterward.

## 1. Model identity and file identities

- Model: `claude-opus-5-5`, from this session's system prompt (self-description). The logged identity for this session (`c20ffbe9-bd17-422e-9ce8-55b3b9544e62`) in `work/battery-mvp-review-source-record.json` is `claude-opus-5-5`, effort `medium`; that log entry predates this turn. ˢʳᶜ
- No helpers were used this round (per instruction).

| File | SHA-256 |
|---|---|
| outputs/MVP-REUSE-ASSESSMENT.md | `6c68de2b535c718f03b5f646a31b72eb1c83fbba88931a501526d09be4816fe1` |
| outputs/MVP-REVIEW-RECONCILIATION.md | `ea5a9ee0afc0f72d36801f420524956e266fe28b12c29213c8159268de33570a` |
| outputs/MVP-PEER-RECHECK-FINDINGS.md | `824a3552f32e87ccd4a94f408ef1a9789b4210780153c148acec2b4db6a7b1de` |
| work/battery-mvp-n1-n24-evidence.json (author evidence) | `5692fea0b02c148302b95280647e0fa07dc99fff6d50e030b685537c9293497d` |
| battery-harness/AGENTS.md | `008bcb7ddf5087b6838f420ea004a154b05f1db4918dd070e8733234488b05b7` |
| BLUEPRINT-NOTES.md (O; not edited) | `bdf5c95616b1e94e4333fe830be1b3a35dafc1d063b9a277471184d4d1924053` |

The evidence record's `after_file_identities` match the assessment hash above. ˢʳᶜ

## 2. N1–N24 results

All cited section names were found in their files (S "Supervisor accountability", "Direct client communication", "Coverage and cadence", "Takeover trigger", "Order-swapped evaluation", "Supervisor change comparison", "History-length evaluation", "Monitoring coverage inherited from the main specification"; H "How the responsibilities fit", "Who owns which part now"; O "Earlier blueprint instruction", "Estimation research correction", "Next boundary", "Protocol completeness and expertise audit"; E "Initial cross-owner reconciliation"; R "Objective and scope"; W `startRoundCheck`, `noteRoundCheck`, `didRun`). ˢʳᶜ

| Finding | Result | Exact evidence |
|---|---|---|
| N1 | Resolved | O "Earlier blueprint instruction": "if I'm talking to Claude, then something needs to trigger the mechanism to get Codex on board to do its supervisor job." Assessment Fixed scope row 1 and E06/E10/E11 row now carry it. ˢʳᶜ |
| N2 | Resolved | S "Takeover trigger": Jackson "Yes."; S item 8 "As soon as the agent repeats the same error after receiving a clear, checked correction, the supervisor/reviewer takes over". Row 2 carries it within approved scope. ˢʳᶜ |
| N3 | Resolved | S "Coverage and cadence": "Before each work chunk, before consequential actions, after results, and before completion". E06/E10/E11 row carries it. ˢʳᶜ |
| N4 | Resolved | S item 9 quoted exactly in row 6. ˢʳᶜ |
| N5 | Resolved | S "Monitoring coverage inherited from the main specification"; new Fixed scope row says all R rows apply and the list waives none. ˢʳᶜ |
| N6 | Resolved | R "Objective and scope": "Codex must exemplify the same requirements throughout this effort."; S item 10 "It cannot exempt itself". Row 1 carries it. ˢʳᶜ |
| N7 | Resolved | O "Restricted toolset may pass MVP" non-waiver sentence appended to row 4. ˢʳᶜ |
| N8 | Resolved | O "Next boundary": "agents must consider researched reuse, adaptation, composition and custom construction when no ready-made package fits." New row and folder-table context. ˢʳᶜ |
| N9 | Unresolved (partly) | Most items added. But the E06/E10/E11 row says "only the scale/calibration, routing cutoff and allocation formula remain open", and the reconciliation says "Only scales/formulas remain open". O "Corrections now governing the map": "Point scale, routing thresholds, model roster and activation mechanism remain unselected." Model roster and activation mechanism are dropped by "only". See regression X2. ˢʳᶜ |
| N10 | Resolved | Reconciliation F2: "that check-by-check mapping has not been performed"; assessment: "that mapping is not completed here." Consistent. ˢʳᶜ |
| N11 | Resolved | `check_clean_review` row: "does not execute the supplied command"; "W delegates it to `jx-runner`… `didRun`"; "Do not elevate metadata validation into operational proof." W: `const didRun = (o) => isObj(o) && o.ran !== false && typeof o.exitCode === 'number';` ˢʳᶜ |
| N12 | Resolved | Both approval rows state the legacy `jx-*` watcher trace has no authentic producer in V's Codex route and require a Codex-route trace design; "fabricated legacy receipts cannot close the gap." ˢʳᶜ |
| N13 | Resolved | Fingerprint row: "A fingerprint does not establish test execution or meaningful correctness." ˢʳᶜ |
| N14 | Resolved | Jury row and reconciliation F3 cite both searches with the suppressed-error limit; tool id `toolu_01TFsjYiGQwpUwMnC9ms48mW` present in the evidence record. ˢʳᶜ |
| N15 | Resolved, with a citation note | Exact paths now given. But the routing file's "Current checkpoint" is cited for the delegated-research sentence and says nothing about delegated research (no "delegat" text in the file). See X4. ˢʳᶜ |
| N16 | Resolved in substance; attribution open | Row 5 states "Every Claude Code task", desktop and terminal/editor, separate proof; owner action for BLUEPRINT-NOTES listed (reconciliation "Settled answer and owner action"; O not edited, hash above). See X1 on attribution. ˢʳᶜ |
| N17 | Resolved | Row now says "CLEAN built results". ˢʳᶜ |
| N18 | Resolved | Restored "The research skill's delegated-research step has not been completed for this note." Matches r1 text. ˢʳᶜ |
| N19 | Resolved | Frontier names AGENTS.md "Helpers run on Sonnet or Haiku" and "Plans pass review in three rounds at most", and keeps Jackson's main-session model choice. Consistent with AGENTS.md. ˢʳᶜ |
| N20 | Resolved | E "Initial cross-owner reconciliation": "The checker can be substituted for what I'm currently created via the supervisor" — quoted exactly in row 1. ˢʳᶜ |
| N21 | Resolved | All three S evaluation requirements added as future-only. ˢʳᶜ |
| N22 | Resolved | Both headers record the prior recheck and that this correction needs its own re-review. ˢʳᶜ |
| N23 | Resolved | Reconciliation "Result and next boundary" now limits the receipt to its listed checks. ˢʳᶜ |
| N24 | Cannot verify (the act); record present | Source key O says "read in full for this correction"; evidence record `full_read_records` lists BLUEPRINT-NOTES.md. A read cannot be proven from a record. The newly cited O sections exist and say what is claimed. ˢʳᶜ |

Assessment vs reconciliation: consistent on N1–N24 except the N9 wording (both overstate the same way) and X1. ˢʳᶜ

## 3. New regressions

### X1. Medium — two-way proof rule is attributed to Jackson but traces to a reviewer's wording

- Where: assessment Fixed scope row 5; reconciliation "Settled answer and owner action".
- Evidence: Jackson's exact answer was "Every Claude Code task" (recheck findings, "Answered by Jackson"). The words "Desktop proof does not count as terminal/editor proof, and terminal/editor proof does not count as desktop proof" first appear in the reviewer's N16 fix, then in the prompt sent to Codex. That prompt is the "current user instruction" stored in the evidence record's `current_user_messages`. The sources show one direction only: the original assessment, citing O and P: "Terminal-only evidence cannot simply be credited to desktop." R "Objective and scope": "proof there does not establish enforcement in another client". ˢʳᶜ
- Your re-review instruction lists the two-way rule as settled scope. ˢʳᶜ
- Consequence: a requirement is credited to Jackson's own words when part of it came from an agent. The Battery rule "Work from the record" counts only his quoted words, his yes to a stated item, and plans he approved.
- Fix: cite Jackson's exact answer for coverage. Cite O/P for the terminal→desktop direction. Cite Jackson's re-review instruction for the reverse, or ask him to confirm it (see Questions).

### X2. Low-Medium — "only … remain open" hides two open items

- Where: assessment E06/E10/E11 "Evidence still needed"; reconciliation N9 row.
- Evidence: O: "Point scale, routing thresholds, model roster and activation mechanism remain unselected." ˢʳᶜ
- Consequence: the model roster and the activation mechanism read as settled. The activation mechanism is the N1 trigger.
- Fix: list all four from O, and remove "only".

### X3. Low — row 2 drops the worker-stop half of takeover

- Where: Fixed scope row 2.
- Evidence: S item 8: "the worker stops and receives the checked in-scope solution." ˢʳᶜ
- Fix: append that clause.

### X4. Low — a stale, non-supporting citation

- Where: assessment final paragraph on delegated research.
- Evidence: the routing file's "Current checkpoint" has no delegated-research text. It still says "independent re-review of the corrected target remains open", which describes the earlier revision. ˢʳᶜ
- Fix: cite r1 only for that sentence. List the routing checkpoint as needing an owner update.

## 4. Unread sources, limits

- Not reread in full this round: E, R, C, P, H, J, V, the scout notes, and T functions beyond those named above. They were read in full by helpers in the prior round, and the cited passages were re-opened here. ⁱⁿᶠ Fix: a full reread if Jackson wants this round to stand alone.
- The evidence record (611 lines) was read only at the keys used above.
- Hooks and settings were not inspected.

## 5. Bounded conclusion

Of N1–N24, 21 are resolved, N9 is partly unresolved, N16 is resolved but its attribution is open, and N24 cannot be verified. There are four new regressions (X1–X4), none of which reverses a requirement. This covers the documentary corrections only. Battery AGENTS.md "Plans pass review in three rounds at most" reads: "If the third round does not pass, stop and tell Jackson what is still open." This is the third review round of this assessment (challenge, recheck, this re-review). ˢʳᶜ Whether that rule applies to this assessment is Jackson's decision.

## Questions for Jackson

1. X1: should MVP proof be separate in both directions (desktop proof doesn't count for terminal, and terminal proof doesn't count for desktop)? The sources only state the terminal→desktop direction.
2. Does the three-round rule apply to this assessment, so that X1–X4 come to you instead of a fourth round?
