# Check: jx-audit-tree-shake train runner (2026-11-05)

Checker: separate read-only agent. Folder: `pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/`.
Scratch mutants: `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/b13933bd-de01-44bb-aebb-225dc8e0ce43/scratchpad/chk2/` (m1..m4).

## Commands run this turn
- `node tests/workflow.test.js` -> last line `all passed (107)` (exit ok)
- `node tests/skill.test.js` -> `all passed`
- `diff workflow.js.bak-2026-11-05 workflow.js` -> read in full (see per-ask lines)

## Per ask

1. "3 rounds, then re-plan once" - PASS.
   - workflow.js:128 `const MAX_FIX_ROUNDS = 3;`, :602 `const maxRound = fixMode ? MAX_FIX_ROUNDS : 1;` (old: `Math.min(6, councilAt + 3) : 6`).
   - Tests: `PASS US2 fix mode runs at most 3 find rounds (was 6)`; `PASS US2 the same finding open in all 3 rounds: verdict REPLAN ... no round 4, no fix in round 3`; `PASS US2 report-only never returns REPLAN`.
   - Mutant m2 (cap 4) -> `FAIL §4 findings never close...`, `FAIL §4 never more than 3 find rounds...`, `FAIL §11 N3...` ... `N failed`. Caught.
   - "Re-plan once" is a caller reminder only (SKILL.md:73 and verdicts.md say so; not enforceable in the script). Honest wording present.

2. REPLAN only when the same finding stays open in all 3 - PASS with a test gap.
   - workflow.js:162 `sigOf` (path, line, problem minus "FIX FAILED: "), :168-174 `stuckFindings` needs `aliveBySig.length >= 3` and `aliveBySig.every(m => m.has(sig))`; :648 REPLAN only if `open > 0 && fixMode && stuckFindings().length`, else GAVE_UP.
   - Tests: `US2 ... REPLAN`, `US2 not stuck ... GAVE_UP with empty stuck list`, `US2 a fixed finding that the finders raise again in every round (FIX FAILED chain) is the same finding: REPLAN`.
   - Mutant m4 (`every(...)` -> `true`) -> `FAIL R5d ...`, `FAIL US2 not stuck...` (2 failed). Caught.
   - Mutant m3 (`aliveBySig.slice(1).every(...)`, i.e. open in rounds 2-3 only) -> `all passed (107)`. SURVIVED. See defect D1.

3. round2Blockers flags new high/medium in round 2 - PASS.
   - workflow.js:165-167: `recs.some(r => r.round === 2 && (high|medium) && not refuted && not duplicate && not "FIX FAILED: " repeat)`; in every result (:155). Test `PASS US2 round2Blockers: true only when round 2 finds a new high or medium finding`; `blockingCurve` test also PASS.

4. Any model except sonnet/haiku BLOCKED with zero calls - PASS.
   - workflow.js:51 `MODELS_OK = ['sonnet','haiku']`; validation at :113-123 (unknown role, bad effort, non-object also BLOCKED) runs in input validation, before any call. `mk` (:55-58) defaults to sonnet/medium and passes model+effort on every call. Agent files `.claude/agents/jx-*.md` all `model: sonnet`.
   - Tests: `PASS US5 models: any model other than sonnet or haiku, an unknown role or effort, or a malformed map is BLOCKED naming models, with zero calls`; `PASS US5 models: with no map every helper call runs on model sonnet with effort medium`; `PASS US5 models: each helper type runs on the model and effort mapped`.
   - Mutant m1 (`MODELS_OK` + 'opus') -> `FAIL §6 workflow.js has no ... models other than sonnet and haiku` and `FAIL US5 models: any model other than sonnet or haiku ...` (2 failed, 105 passed). Caught by both a source scan and a behavior test.

5. trainRunId on every result - PASS.
   - workflow.js:158 in `finish()`: `trainRunId: nonEmpty(A.trainRunId) ? A.trainRunId : null`; bad value BLOCKED at :113. Tests: `PASS US5 trainRunId: copied into the result on every verdict, null when absent; a non-text or empty value is BLOCKED`; `PASS C10h ... (train runner added blockingCurve, round2Blockers, stuck, trainRunId)`.
   - Caveat: this is the id Jackson's caller passes in; the script has no clock (inputs.md says so), so tying to the session depends on the caller passing it. Not a script defect.

6. Docs match code - PASS.
   - inputs.md rows `models`, `trainRunId`, `fix` (3 rounds); verdicts.md rows REPLAN, GAVE_UP, `blockingCurve`, `round2Blockers`, `stuck`, `trainRunId`; SKILL.md:73 "At most 3 rounds in fix mode, then REPLAN ... or GAVE_UP ...". No leftover "6 rounds"/"opus" text found by grep in SKILL.md, reference/*.md, workflow.js.

## Defects
- D1 (test gap, low): tests do not distinguish "open in all 3 rounds" from "open in rounds 2 and 3". Mutant m3 at workflow.js:172 passes all 107 tests. Fix: add a US2 test where a finding is absent from round 1's alive set but present and open in rounds 2 and 3 (e.g. a finder that first reports it in round 2) and assert verdict GAVE_UP with `stuck: []`.
- D2 (note, info): `mk` reads `A.models` unvalidated if called before validation; today validation runs first, so no live defect. Fix only if validation is ever reordered: keep `mk` calls after the validate step (test US5 would catch it).

Mutants that failed tests as required: m1 (opus allowed), m2 (cap 4), m4 (stuck = any open). Mutant m3 survived (D1).
