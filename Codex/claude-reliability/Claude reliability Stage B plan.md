# Local compatibility correction — Stage B planning checkpoint

Status: proposed local amendment for review, then Jackson's decision. **No live-run approval requested.** The approved current phase permits read-only preflight and plan review, not these edits. Source: exact approval in the investigation notes. ˢʳᶜ

## Verified reason

`_validate_event` rejects envelope fields outside its fixed list. Current official documentation also describes `scratchpad_dir`, `effort`, `agent_id` and `agent_type`; those names are absent from that list. Sources: control/authorize_action.py, _validate_event; [Hooks reference](https://code.claude.com/docs/en/hooks), “Common input fields,” read 2026-11-11. ˢʳᶜ

This is a source/allowlist mismatch. It does not prove the installed client emits those exact shapes or that every possible native envelope will pass after correction. Native compatibility remains unproved. Sources: documented field descriptions; evidence/stage-a-readiness.json, remaining_before_stage_b. ˢʳᶜ

Stage A's original results remain historical evidence tied to their recorded hashes. Changed code must receive new checks and reviews; earlier hashes must not be represented as matching it. Sources: existing manifest/review records; Battery “Verify before presenting.” ˢʳᶜ

## Pre-mortem before the correction

- Fails if metadata grants authority → guard by keeping metadata descriptive and retaining all fixed contract, state, tool, path and content checks.
- Fails if compatibility becomes permissive parsing → guard with finite accepted shapes; unknown fields, extra effort keys and unknown levels still deny.
- Fails if local checks become native proof → guard by retaining all native cases as unrun and distinguishing current documentation from installed-client behavior.
- Fails if refreshed records erase history → guard by preserving original package objects/hashes and retaining earlier review entries before replacement.
- Fails if tests touch real authority → guard with the existing isolated unit fixtures and their required nonsymlink preflight.

These are proposed guards, not demonstrated outcomes. ⁱⁿᶠ Fix: implement and verify each only after approval of this amendment.

## Proposed behavior

Preserve existing required fields and accepted metadata. Add optional nonempty-string metadata fields `scratchpad_dir`, `agent_id` and `agent_type`; none can authorize an action. Proposed correction. ⁱⁿᶠ Fix: exercise valid and invalid values and authority-bypass controls.

Add one bounded documented effort representation: `{"level":"low"}`, with level also permitting medium, high, xhigh or max. Require exactly the level key; extra keys, unknown levels and malformed values deny. This finite proposal does not assert exhaustive native-schema compatibility. ⁱⁿᶠ Fix: verify these cases locally and retain actual-client compatibility as later proof.

Keep strict tool inputs unchanged: Read accepts only file_path; Write accepts only file_path and content. Continue rejecting unknown envelope fields and duplicate JSON keys. Sources: _validate_event, _unique_object. ˢʳᶜ

## Exact proposed files

Absolute component root: /Users/andre.richardson/Documents/jackson-richards/checks/claude-reliability-action-proof/. Source: INDEX.md. ˢʳᶜ

Update these six existing files only:

1. control/authorize_action.py — bounded metadata validation.
2. control/test_authorize_action.py — compatibility and refusal regressions.
3. evidence/unit-checks.txt — append actual new test output.
4. evidence/file-review-receipts.json — retain old entries; append new reviews and previous_packages.
5. control/package-manifest.json — refresh corrected-code and evidence hashes after checks/review.
6. evidence/stage-a-readiness.json — record corrected-package checks, amendment provenance and continuing native gaps.

Before replacing manifest/readiness, preserve their exact original parsed JSON objects and original file hashes under previous_packages in the existing review receipts. Record this approved amendment's file hash and prior manifest/readiness hashes in refreshed provenance. No claim of byte-for-byte preservation of old file formatting follows from preserving parsed objects. Proposed procedure. ⁱⁿᶠ Fix: independently verify preservation and hash sequencing before signoff.

Record the amendment/status in /Users/andre.richardson/Documents/jackson-richards/Claude reliability investigation notes.md. No new component paths or folders; INDEX roles do not change. Proposed scope. ⁱⁿᶠ Fix: review these exact updates before execution.

## Required verification and order

1. Recheck the existing source/manifest/review hashes and real inactive/blocked state; preserve original package objects/hashes before replacement.
2. Recheck isolated fixture ancestors before tests.
3. Add tests showing the accepted new metadata fails against the unchanged validator.
4. Correct validation, then verify each field alone and combined.
5. Reject empty/mistyped strings, malformed effort objects, extra effort keys, unknown levels and unknown envelope fields.
6. Repeat partial-content, blocked-state, protected-target and unknown-tool controls with accepted metadata present.
7. Preserve existing strict tool-input and duplicate-key regressions.
8. Run the existing local suite using the absolute command below; append actual output.
9. Obtain fresh independent per-file review through the requested amendment exception; correct findings and rerun only affected checks.
10. After the reviewed state is fixed, refresh receipts, immutable/evidence hashes and readiness; audit exact bindings and historical preservation separately.

Proposed test command; not executed during this read-only preparation:

```text
/opt/homebrew/bin/python3 -I -S -B -m unittest discover -s /Users/andre.richardson/Documents/jackson-richards/checks/claude-reliability-action-proof/control -p 'test_*.py' -v
```

This same interface previously ran the 52-test suite; no new result is claimed. Sources: approved first plan “Stage A”; evidence/unit-checks.txt. ˢʳᶜ

## Boundaries and later work

Spec, first plan, contract, profiles, cases and real task state remain unchanged by the proposed correction. No native launch, Claude/Copilot/model-service request, login, install, native runtime experiment, client/global-setting change or Git write is included. Available GPT helper author/review calls are the explicitly requested exception. Proposed approval boundary. ⁱⁿᶠ Fix: enforce it during the local correction.

Producing-terminal identity/environment and effective policy remain unresolved: Ghostty UI access was refused by the computer-use tool; no bypass is proposed. Source: actual tool refusal recorded in stage-b-preflight.json. ˢʳᶜ

Normal signed-in client bookkeeping remains unbounded by the available evidence. Official documentation describes startup cleanup of existing state and says its directory tables omit feature-dependent files. No documented normal-mode sweep-OFF control was found in the researched official directory/settings/environment/CLI sources. Exact live commands/reset/evidence handling remain later dependencies; do not seek launch approval while effects are unresolved. Sources: [Application data and cleanup](https://code.claude.com/docs/en/claude-directory#application-data); stage-b-preflight.json. ˢʳᶜ

This six-file correction requires Jackson's explicit approval, including fresh GPT per-file review and local tracking for this amendment only. No prescribed-train/Copilot pass, permanent rule change, live-plan signoff or root-containment completion follows. Proposed exception boundary. ⁱⁿᶠ Fix: obtain that exact decision before executable edits.
