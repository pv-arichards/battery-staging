"""Record document-only preparation authority; mutate only SPEC and OPEN-PATHS."""
from pathlib import Path

SPEC = Path('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md')
OPEN = Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/OPEN-PATHS.md')
QUESTION = 'The current supervisor SPEC says “Probe preparation remains unapproved.” Do you authorize preparing a document showing what evidence is needed to prove the full supervisor mission—required checkpoints and action routes, independent review, direct reporting, the actual goal-drift failure and legitimate work? It would retain unsupported routes explicitly and the three approved evaluation requirements. Preparation only: no probe/harness code, model/server/test runs, settings changes or activation.'
ANSWER = 'Authorize preparation (Recommended). How it works: map each approved requirement to known evidence, missing proof and conditions for later testing. Pros: makes the next proof scope reviewable. Cons: documentation cannot establish enforcement or formal review readiness. Fixes: label unproved claims and preserve all execution and review holds. Source: SPEC, Purpose and boundary / Required operating contract; saved OPEN-PATHS source map.'
SCOPE = 'Preparation of the document SUPERVISOR-EVIDENCE-MAP.md is authorized: map the full supervisor mission and each approved requirement to known evidence, missing proof and conditions for later testing. Retain unsupported routes and the three accepted future evaluation requirements explicitly. This authorizes document preparation only, not probe/harness code, model/server/test runs, settings changes, activation or formal review clearance; all execution and review holds remain.'
ENTRY = f'''Document preparation — confirmed 2026-11-11:

Question, exactly as asked:
> {QUESTION}

Jackson's exact selected answer:
> {ANSWER}

Confirmed authority: {SCOPE} Source: [U], exact question and selected answer in this supervisor chat; document filename follows the current documentation assignment. ˢʳᶜ

'''
OLD_PURPOSE = 'Probe preparation remains unapproved; the earlier plan'
NEW_PURPOSE = 'Preparation of SUPERVISOR-EVIDENCE-MAP.md only is now authorized under “Document preparation — confirmed 2026-11-11” in Settled client answers. Probe/harness code, model/server/test runs, settings changes and activation remain held; the earlier plan'


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError(f'Expected one exact edit anchor: {old}')
    return text.replace(old, new, 1)


def update_spec(original):
    if 'Document preparation — confirmed 2026-11-11:' in original:
        raise RuntimeError('Authority already recorded; inspect instead of duplicating')
    updated = replace_once(original, OLD_PURPOSE, NEW_PURPOSE)
    updated = replace_once(updated, '## Required operating contract\n', ENTRY + '## Required operating contract\n')
    assert updated.replace(ENTRY, '', 1).replace(NEW_PURPOSE, OLD_PURPOSE, 1) == original
    assert updated.split('## Required operating contract\n', 1)[1] == original.split('## Required operating contract\n', 1)[1]
    return updated


def update_open(original):
    updated = replace_once(original, '### Next authorization boundary — full-mission contract preparation only', '### Document preparation authorized — execution remains held')
    old = 'Proposed next permission scope: prepare a coverage-and-acceptance contract for the original full mission, incorporating settled requirements and the three accepted future evaluation requirements. It would identify required action/checkpoint classes, delegated and existing-session coverage, evidence/decision/action/result linkage, unavailable or unusable review handling, direct reporting, and the actual goal-substitution failure alongside legitimate work. Unsupported paths would stay explicit. This is a proposed documentation scope, not a selected API/controller design or revival of the narrower command-probe plan. ⁱⁿᶠ Fix: obtain approval for that bounded preparation before writing the contract.'
    new = f'Jackson authorized preparing SUPERVISOR-EVIDENCE-MAP.md to map the full supervisor mission to known evidence, missing proof and conditions for later testing. Preserve required checkpoints/action routes, independent review, direct reporting, actual goal drift, legitimate work, unsupported routes and the three accepted evaluation requirements. This selects no API/controller design and does not revive the narrower command-probe plan. Source: [SPEC, “Settled client answers,” “Document preparation — confirmed 2026-11-11”]({SPEC}#settled-client-answers). ˢʳᶜ'
    updated = replace_once(updated, old, new)
    updated = replace_once(updated, 'Preparation remains unapproved; no harness code, probe, test/model/server execution, settings change, installation, Git write or activation follows from this map.', 'Document preparation only is authorized; no harness/probe code, test/model/server execution, settings change, installation, Git write or activation follows from this map.')
    updated = replace_once(updated, 'Fix: retain those evidence gaps and existing preparation/run/build holds;', 'Fix: retain those evidence gaps and all execution/build holds; the document-only authority below supersedes preparation holds solely for SUPERVISOR-EVIDENCE-MAP.md;')
    marker = '## Pending preparation authority\n'
    if updated.count(marker) != 1:
        raise RuntimeError('Expected one pending-preparation section')
    prefix, pending = updated.split(marker, 1)
    if '\n## ' in pending:
        raise RuntimeError('Unexpected later section; preserve it through a reviewed edit')
    return prefix + f'''## Document-preparation authority — confirmed

{SCOPE} Source: [SPEC, “Settled client answers,” “Document preparation — confirmed 2026-11-11”]({SPEC}#settled-client-answers). ˢʳᶜ

This decision supersedes current statements that document preparation is held or unanswered only for this named evidence map. Earlier dated records retain their historical meaning. No broader runtime authority is granted. Source: the exact question and selected answer. ˢʳᶜ

Next: prepare SUPERVISOR-EVIDENCE-MAP.md within that scope; retain all unproved claims and review/execution holds. The document and its index pointer are separate subsequent documentation work. Source: the accepted preparation decision and current assignment. ˢʳᶜ
'''


def main():
    spec_before, open_before = SPEC.read_bytes(), OPEN.read_bytes()
    new_spec = update_spec(spec_before.decode())
    new_open = update_open(open_before.decode())
    assert new_spec.count('> ' + QUESTION) == 1
    assert new_spec.count('> ' + ANSWER) == 1
    assert '## Pending preparation authority' not in new_open
    for label in ('Order-swapped evaluation — confirmed 2026-11-11:', 'Supervisor change comparison — confirmed 2026-11-11:', 'History-length evaluation — confirmed 2026-11-11:'):
        assert new_spec.count(label) == 1
    assert SPEC.read_bytes() == spec_before and OPEN.read_bytes() == open_before, 'Concurrent target change'
    SPEC.write_text(new_spec)
    OPEN.write_text(new_open)
    assert SPEC.read_text() == new_spec and OPEN.read_text() == new_open
    print('PASS: exact document-only authority recorded; original requirements/test decisions and execution/review holds preserved; only SPEC and OPEN-PATHS edited.')


if __name__ == '__main__':
    main()
