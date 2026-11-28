# Supplementary adversarial review — planning model

Primary target: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/planning-model.json`. SHA-256 before and after checks: `d5f2e92be1f10ab3b60bff3f07a808455b6b273ea64c1b119113839e668eee27`. Source: this review's `shasum -a 256` outputs. ˢʳᶜ

Reviewer: GPT-6.1-sol/high, dispatched supplementary review; no subagents spawned. The assignment limits the target to this file, permits pure abstract diagnostics, and withholds formal clearance, Sound and production runs. Source: parent assignment and diagnostic authorization in this review session. ˢʳᶜ

## F1 — revision bypasses the declared applicability/reconstruction guard

Observation: both `edges[from=CLIENT_SPEC,event=revise]` and `edges[from=CLIENT_PLAN,event=revise]` go directly to `SPECIFY`, clearing only `review_pass`, `spec_review_pass` and `model_validation`. They retain `sound_client`, `spec_client`, `plan_client`, `repro_authority`, `fresh_failure` and `authority_applicable`; no subsequent normal-path edge tests `authority_applicable`. Source: primary target, named edges, `edges[from=RECONSTRUCT,event=reconciled]`, and this review's `step` traces. ˢʳᶜ

Reproduction (fictional fields only):

1. Set every declared fact true, then set `authority_applicable=false`; start at `CLIENT_SPEC` (or `CLIENT_PLAN`). This represents earlier approval records retained while applicability is unresolved. ˢʳᶜ
2. Send `revise`: result `SPECIFY`; earlier approval and reproduction fields remain true. ˢʳᶜ
3. Supply only replacement validation/review fixtures: `model_validation=true`, `spec_review_pass=true`; for the plan trace also set `review_pass=true`. Supply no new client decision and no applicability evidence. ˢʳᶜ
4. Send `present_spec`, then five `advance` events from the specification trace: `SPEC_REVIEW_HOLD → SPEC_REVIEW → CLIENT_SPEC → REPRO_AUTH → REPRODUCE → DRAFT_PLAN`. `authority_applicable` remains false throughout. ˢʳᶜ
5. In the plan trace, `present_spec` followed by nine `advance` events reaches `IMPLEMENTATION_HOLD`; the retained `plan_client=true` closes the plan-decision gate without a new decision or demonstrated applicability. Source for steps 1–5: executed diagnostic below and printed traces `TRACE_A_SPEC_REVISION_OLD_APPROVALS` / `TRACE_A2_PLAN_REVISION_OLD_APPROVAL`. ˢʳᶜ

Expected source: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md`, “Required operating contract” / “Client authority,” and “Specification completeness and SDLC gates” / “Change and recovery” require current applicable authority and invalidation of affected prior proof. `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/planning-flow-model.md`, “Authority limitation and guard,” specifically places retained-decision applicability behind reconstruction. ˢʳᶜ

Actual contrast: with the same starting fixture, `changed` goes to `RECONSTRUCT`, clears applicability, and `reconciled` with only `state_reconciled=true` returns `missing: authority_applicable`. The explicit `revise` route bypasses that protection. Source: executed control `CONTROL_CHANGED_REQUIRES_APPLICABILITY`; primary target `global_events.changed` versus named `revise` edges. ˢʳᶜ

Severity interpretation: high for the model's authority/approval representation; this is a normal event path around an existing guard, rather than a claim that fixture booleans authenticate real approvals. No production exploit is demonstrated. ⁱⁿᶠ Reason: severity and contract impact are reviewer judgments over the observed abstract trace. Fix: route revisions through reconstruction with affected evidence invalidated and current decision applicability required; retain historical decisions rather than revoke them automatically, and test both revision edges with old decisions present and applicability false.

## F2 — specification correction has no mandatory repeated-error takeover path

Observation: `edges[from=SPEC_REVIEW,event=correct]` unconditionally returns `SPECIFY`. It has neither `deny_when_all` nor a takeover alternative. The model's `checked_correction && repeat_error` guard appears only on `CORRECT/corrected`, and the sole takeover edge starts at `CORRECT`. Source: primary target, named edges; this review's `step` traces. ˢʳᶜ

Reproduction (fictional fields only):

1. Set every fact true except `checked_correction=false`, `repeat_error=false`; start at `SPEC_REVIEW`. Send `correct`: result `SPECIFY`. ˢʳᶜ
2. Represent a clear checked correction followed by repetition of the same error: set `checked_correction=true`, `repeat_error=true`, and refresh `model_validation=true`. ˢʳᶜ
3. Send `present_spec → advance → correct`: actual states `SPEC_REVIEW_HOLD → SPEC_REVIEW → SPECIFY`; final message `advanced`. Both repeat-trigger fields remain true. No takeover occurs and the ordinary loop remains available. Source for steps 1–3: executed second diagnostic below. ˢʳᶜ

Expected source: `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md`, “Settled client answers” / “Takeover trigger — confirmed 2026-11-11,” and “Required operating contract” / “Interventions and correction”: take over as soon as the same error repeats after clear checked correction; stop the failing worker, provide a checked in-scope solution, then independently re-review. These requirements are not limited to repair-plan review. ˢʳᶜ

Actual contrast: from `CORRECT` with the same two trigger facts true, `corrected` returns `mandatory takeover; worker correction blocked`; `takeover` enters `TAKEOVER`, and `corrected` then returns through `REVIEW_HOLD`. Specification correction has no corresponding path. Source: executed control `CONTROL_PLAN_REPEAT_REQUIRES_TAKEOVER`; primary target correction/takeover edges. ˢʳᶜ

Severity interpretation: high for the required takeover coverage; the specification author can continue its ordinary correction loop after the represented trigger. This is an abstract coverage defect, not evidence about real worker stopping. ⁱⁿᶠ Reason: severity and the general contract's application to this branch are reviewer judgments. Fix: represent specification correction/takeover with the same mandatory trigger while preserving return to specification validation and independent specification review; add a failing case for the repeated-specification-error trace and a normal first-correction control.

## Executed diagnostics and retained observations

Inspected `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/check-planning-model.py` in full before running it. Its imports are standard-library `copy`, `hashlib`, `json`, `pathlib`; it loads only the sibling JSON, evaluates abstract steps/assertions and prints JSON. Executing it via `runpy.run_path` also executes its existing seven abstract check groups; these all printed PASS. The counterexamples above are outside its named gate expectations. Sources: checker imports, `step`, `EXPECTED`, named check functions and this review's command output. ˢʳᶜ

The first diagnostic used the following code through `python3 -` (stdout retained in this session; essential events/results retained above). It ran no production imports, browser, network, server, native reproduction or implementation. Source: this executed code. ˢʳᶜ

```python
import contextlib, io, json, runpy
from pathlib import Path
p=Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/check-planning-model.py')
out=io.StringIO()
with contextlib.redirect_stdout(out):
    m=runpy.run_path(str(p))
print('EXISTING_ABSTRACT_CHECKER')
print(out.getvalue())
model=m['MODEL']; step=m['step']

def trace(name,state,facts,events,updates=None):
    print(name)
    for index,event in enumerate(events):
        if updates and index in updates:
            facts.update(updates[index]); print('fixture update', json.dumps(updates[index],sort_keys=True))
        old=state
        state,facts,message=step(model,state,facts,event)
        print(json.dumps({'from':old,'event':event,'to':state,'message':message,'selected_facts':{k:facts[k] for k in ['sound_client','spec_client','plan_client','repro_authority','authority_applicable','model_validation','spec_review_pass','review_pass','fresh_failure','checked_correction','repeat_error']}},sort_keys=True))
    return state,facts
facts={k:True for k in model['facts']}; facts['authority_applicable']=False
trace('TRACE_A_SPEC_REVISION_OLD_APPROVALS','CLIENT_SPEC',facts,['revise','present_spec','advance','advance','advance','advance','advance'],{1:{'model_validation':True,'spec_review_pass':True}})
facts={k:True for k in model['facts']}; facts['authority_applicable']=False
trace('TRACE_A2_PLAN_REVISION_OLD_APPROVAL','CLIENT_PLAN',facts,['revise','present_spec','advance','advance','advance','advance','advance','advance','advance','advance','advance'],{1:{'model_validation':True,'spec_review_pass':True,'review_pass':True}})
facts={k:True for k in model['facts']}
trace('TRACE_B_SPEC_REPEAT_CORRECTION','SPEC_REVIEW',facts,['correct','present_spec','advance','correct'],{1:{'model_validation':True}})
facts={k:True for k in model['facts']}
trace('CONTROL_CHANGED_REQUIRES_APPLICABILITY','CLIENT_SPEC',facts,['changed','reconciled'],{1:{'state_reconciled':True}})
facts={k:True for k in model['facts']}
trace('CONTROL_PLAN_REPEAT_REQUIRES_TAKEOVER','CORRECT',facts,['corrected','takeover','corrected'])
```

The second diagnostic made the first-correction/repeated-error chronology explicit and printed the four transitions retained in F2. It imports and runs the same existing abstract checker again; its output is suppressed only in this second run to expose the revised trace. Source: executed code below. ˢʳᶜ

```python
import contextlib, io, json, runpy
p='/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/check-planning-model.py'
with contextlib.redirect_stdout(io.StringIO()):
    module=runpy.run_path(p)
model=module['MODEL']; step=module['step']
facts={key:True for key in model['facts']}
facts.update(checked_correction=False,repeat_error=False)
state='SPEC_REVIEW'
for event in ['correct','present_spec','advance','correct']:
    if event=='present_spec':
        facts.update(model_validation=True,checked_correction=True,repeat_error=True)
        print('FIXTURE: clear checked correction delivered; same error repeated; validation rerun')
    old=state
    state,facts,message=step(model,state,facts,event)
    print(json.dumps({'from':old,'event':event,'to':state,'checked_correction':facts['checked_correction'],'repeat_error':facts['repeat_error'],'message':message}))
```

## Actual reads and skill application

Read the primary JSON in full; contract SPEC in full (split reads after a combined output was truncated); Battery AGENTS in full; `docs/agents/2026-11-11-client-directions.md` and `docs/agents/agent-help-work-contract.md` in full. These are under `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/`, except the canonical SPEC path named above. Source: this review's read commands and returned content. ˢʳᶜ

Read context siblings in full: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/check-planning-model.py`, `planning-flow-model.md`, `planning-flow-model.mmd`, `check-planning-html-reducer.js`. The siblings were integration/contract context, not additional formal review targets. Did not use prior validation receipts or previous findings as an oracle. Source: this review's read history. ˢʳᶜ

Read the shared skill baseline bodies at their exact paths in `agent-help-work-contract.md`: spec-driven-development, context-engineering, constraint-driven-development, doubt-driven-development, wayfinder, planning-and-task-breakdown, incremental-implementation, sequential-thinking, performance-optimization, karpathy-guidelines, code-simplification, interview-me and grilling. Also read Battery's source-driven-development and test-driven-development; feature-testing at `/Users/andre.richardson/.codex/plugins/cache/openai-curated-remote/codex-dev-workflows/0.4.2/skills/feature-testing/SKILL.md`; using-superpowers at `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/global/.agents/skills/using-superpowers/SKILL.md` (its subagent stop applies). Re-read truncated portions before writing this receipt. Source: returned skill bodies in this review session. ˢʳᶜ

Applied steps: spec-driven stage/approval separation; constraint-driven guard-bar inspection without invented thresholds; fresh adversarial role from doubt-driven (no nested reviewer); context-engineering canonical/current-source loading; one-file partition from planning/incremental; ordered source → model edge → executable trace → control dependencies; karpathy/source-driven source-first and surgical scope; feature-testing invalid transitions/repeat/change/recovery checks; TDD reproduction-before-fix only, with fixes outside this read-only assignment. Source: findings and diagnostic code above, compared with those opened skill headings. ˢʳᶜ

Pending/inapplicable skill actions: no DoD/criteria interview was conducted by this helper; no new client decision, plan, implementation, simplification or performance optimization was made. No wayfinder tracker/branch/push operation was used under the local-only/no-Git-write scope. Sequential-thinking service calls were not made: the assignment authorizes existing pure abstract diagnostics, not new service experiments. Cross-model skipped in this non-interactive helper context; no full doubt cycle, formal train pass or skill-workflow completion is claimed. Source: review task boundary; opened skills' applicability/loading sections; actual tool history. ˢʳᶜ

## Limits and next step

Observed model behavior is fictional. No authority authenticity, artifact/version binding, actual host enforcement, browser behavior, real recorder/validator result, full Sound acceptance or formal clearance was established. Source: model `status`, checker module docstring, parent assignment and actual diagnostics. ˢʳᶜ

Review scope/risk estimate: high relative attention for authority and repeated-error state paths, without a clock estimate. ⁱⁿᶠ Reason: those paths directly affect the recorded permission and takeover requirements. Fix: coordinator reconciles these raw findings against the exact sources, corrects only within approved scope and obtains independent rechecking of any correction; retain all governing holds.

No target edits or Git writes were made; this receipt is the only written artifact from this helper. Source: tool history and unchanged before/after target hash. ˢʳᶜ

Next authorized step: return these raw findings to the coordinator for reconciliation; this helper has no remaining authorized correction work. Source: parent read-only review assignment. ˢʳᶜ

## Questions for you

No questions.
