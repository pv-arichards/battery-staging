# Atlas design audit of root-fix plan v1 (2026-11-04)

Auditor: agentic-atlas design-auditor (Sonnet). Return shape: findings. The receiver checks passed: status line, every finding has a citation, a where: line and a prescription: line.

1. The review gate keys on words the gated agent controls. Fix: key it on a receipt (draft path, hash, exit code) that the wrapper writes. Source: verification-asymmetry § model-and-claims.
2. predraft_check.py exits 0 when its core checks looked at nothing. Fix: a hard FAIL, plus a selftest. Source: verification-asymmetry § where-the-asymmetry-fails.
3. The stop-at-three counter trusts the draft's own title. Fix: a stable lineage key kept outside the draft, written by the wrapper. Source: verification-asymmetry § model-and-claims.
4. A prose rules block for helpers checks nothing. Fix: name a return shape and check it structurally; re-dispatch once on failure. Source: the-contract-keystone § declaration-versus-enforcement.
5. The brief is written from memory. Fix: a standing tier (one file) plus a per-task tier, with both checked. Source: contract-documentation § model-and-claims; subagent-offload § forces.
6. Rules are re-injected only at start and after compaction. Fix: a PreToolUse reminder of only the relevant rules, near where they apply. Source: context-flow § model-and-claims.
7. The session-limit refusal can strand a half-finished change. Fix: refuse only at clean boundaries, with staged output. Source: effect-discipline § model-and-claims.
8. ENFORCED is conditional on the mod being loaded; resume skips the check; event field names are unconfirmed. Fix: label it "where loaded"; add probes. Source: the-contract-keystone.

Not read by the auditor: the seven evidence files.
