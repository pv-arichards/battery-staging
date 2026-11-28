# Claude reliability specification review

Purpose: preserve the authorized spec-only independent review, exact review inputs, source checks and eventual read-only Copilot result. This folder is inside Jackson Richards. It contains no implementation or prescribed-train approval.

- request.txt: selected verbatim instructions and recorded decisions, not a complete chat export.
- criteria.txt: requirement-level document-review criteria traced to those instructions and the report.
- gpt-review.md: actual fresh GPT findings, exact reviewed hash and limits.
- verification.json: actual local input/source verification results.
- Copilot preparation/result files, when present: exact proposed inputs and actual output; preparation sends nothing and is not approval.

## Copilot preparation directories

- copilot-inputs/: approved-candidate copies only, the sole model working directory.
- copilot-inputs/.github/: local skill discovery metadata.
- copilot-inputs/.github/skills/: the explicitly supplied backend-free skill.
- copilot-inputs/.github/skills/karpathy-guidelines/: verbatim skill copy, not a global installation.
- copilot-state/: proposed run-local Copilot state; created only if the send is approved.
- copilot-logs/: proposed CLI logs; created only if the send is approved.
- copilot-prompt.txt and copilot-send-manifest.json: exact proposed prompt, inputs/hashes, command controls and local effects. No model request is made by preparing them.

- gpt-review-round2.md: fresh-context review of the maximal-containment clarification, bound to its new hash; earlier receipt/input copies remain historical.

## Second Copilot proposal

- gpt-review-round3.md: final fresh review and status-only correction closure, hash-bound to current requirements.
- request-v2.txt, criteria-v2.txt, verification-v2.json: current reviewed contract including maximal containment and proposal-only managed policy.
- copilot-inputs-v2/: isolated copies proposed for the second send; its .github/skills/karpathy-guidelines subtree provides the unmodified skill.
- copilot-prompt-v2.txt and copilot-send-manifest-v2.json: exact second-send proposal; old proposal/attempt remain unchanged.
- copilot-state-v2/ and copilot-logs-v2/: run-local state/log locations, created only after approval.
- model-menu.png: local copy of Jackson's supplied model menu; not part of the Copilot send package.

- plan-sources/: current official CLI/hook/permission/managed/environment source snapshots and filtered local client metadata for first-plan review; source capture only, not client proof.

- first-plan-review-round1.md: actual first-plan review findings against its original hash; revisions remain in the same plan file.

- first-plan-review-round2.md and first-plan-review-round3.md: actual fresh reviews of the in-place plan revisions.
- first-plan-document-checks.json: mechanical document consistency only.
- first-plan-signoff.json: root's bounded Stage A readiness judgment; not execution permission or runtime proof.
