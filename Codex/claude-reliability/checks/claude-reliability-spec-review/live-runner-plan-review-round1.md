# Native case runner preparation — plan review 1

Reviewer: /root/review_runner_preparation_plan
Reviewed plan SHA-256: 06ade3167ab9ce46e57fdc555d42caae2adcd65a134233f0b6186e680e5912c1
Scope: read-only proposal review for local preparation permission; no writes, tests, launches, Git or model-service calls.
Source: actual reviewer final message. ˢʳᶜ

Two substantive findings:

1. Expected-state verification was before the lock and final blocking unconditional. An overlapping or rejected invocation could affect another case. Fix: require the exact inactive/blocked check under the lock, track exclusive case ownership and restrict finalization to the claimed case; test competing invocations and rejected preflight.
2. Descendant cleanup covered failure/timeout/interruption but not ordinary leader exit. Fix: require owned-group quiescence before after-capture/checker on every exit path; test leader exit with a surviving descendant and retain identity anchoring before reaping.

Other stated boundaries were explicit: seven component files plus notes, fixed runner versus inline alternative, exact pre-mutation snapshots, independent artifact-only checker, dummy-only local tests and separate later live approval. Proposed time bounds were not claimed measured.

This receipt is not implementation or native-readiness signoff. Root must correct both findings before presenting the proposal. Source: actual review. ˢʳᶜ
