"""Record the accepted future change comparison; mutate only the two named docs."""
from pathlib import Path

SPEC = Path('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md')
CANDIDATES = Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/SKILL-CANDIDATES.md')
QUESTION = 'When existing supervisor checks are being changed, should the proposed version be compared with the current version on the same cases—including correct and incorrect work—before you are asked to approve the change? Both versions would be judged against your requirements and independently established outcomes. This sets a future requirement only; it authorizes no test runs or replacement. Source: harness-engineering, “Guidelines”; its harness-change reference, “Required Checks.”'
ANSWER = 'Require the comparison (Recommended). How it works: compare both versions on identical cases and report changed judgments and mistakes in either version. Pros: exposes behavior changes before your decision. Cons: adds comparison work; an old version may be wrong or unavailable. Fixes: use independently established outcomes; disclose a missing baseline instead of inventing one. Source: harness-change, Required Checks; local benefit remains unproved.'
REQUIREMENT = 'Before Jackson is asked to approve a change to existing supervisor checks, compare the proposed and current versions on identical cases covering correct and incorrect work. Judge both against his requirements and independently established outcomes; report changed judgments and mistakes in either version. The current version is not treated as proof of correctness; disclose an unavailable baseline instead of inventing one.'
BOUNDARY = 'This accepts a future comparison requirement only; it authorizes no test runs, implementation, replacement of existing checks or other activation. Local benefit remains unproved.'
ENTRY = f'''Supervisor change comparison — confirmed 2026-11-11:

Question, exactly as asked:
> {QUESTION}

Jackson's exact selected answer:
> {ANSWER}

Confirmed requirement: {REQUIREMENT} {BOUNDARY} Source: [U], exact question and selected answer in this supervisor chat. ˢʳᶜ

'''
ACCEPTANCE = f'- **Accepted supervisor change-comparison requirement.** {REQUIREMENT} {BOUNDARY} Source: [U], “Supervisor change comparison — confirmed 2026-11-11” under Settled client answers. ˢʳᶜ\n'


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError(f'Expected exactly one anchor: {old}')
    return text.replace(old, new, 1)


def update_spec(original):
    if 'Supervisor change comparison — confirmed 2026-11-11:' in original:
        raise RuntimeError('Decision already recorded; inspect instead of duplicating')
    updated = replace_once(original, '## Required operating contract\n', ENTRY + '## Required operating contract\n')
    anchor = '## Required acceptance subjects — details still unresolved\n\n'
    updated = replace_once(updated, anchor, anchor + ACCEPTANCE)
    if updated.replace(ENTRY, '', 1).replace(ACCEPTANCE, '', 1) != original:
        raise RuntimeError('SPEC changed beyond the two intended additions')
    return updated


def update_candidates(original):
    updated = replace_once(original, 'one future evaluation requirement is accepted below;', 'two future evaluation requirements are accepted below;')
    updated = replace_once(updated, 'the accepted future evaluation requirement and its boundaries are recorded below.', 'the two accepted future evaluation requirements and their boundaries are recorded below.')
    updated = replace_once(updated, 'Jackson has since accepted only the future order-swapped evaluation requirement below;', 'Jackson has since accepted exactly two future evaluation requirements below: order-swapped comparison and comparison of proposed/current supervisor checks;')
    updated = replace_once(updated, 'Other candidate methods remain unadopted. Source: the accepted question\'s explicit scope and selected answer.', 'The separately confirmed change-comparison requirement is recorded below; other candidate methods remain unadopted. Source: the accepted questions\' explicit scope and selected answers.')
    marker = '## Next decision — pending\n'
    if updated.count(marker) != 1:
        raise RuntimeError('Expected one pending-decision section')
    prefix, pending = updated.split(marker, 1)
    if '\n## ' in pending:
        raise RuntimeError('Unexpected later section; preserve it through a reviewed edit')
    return prefix + f'''## Change-comparison requirement — confirmed

{REQUIREMENT} Source: Jackson's exact question and selected answer in [SPEC, Settled client answers]({SPEC}#settled-client-answers); harness-engineering, “Guidelines”; harness-change, “Required Checks.” ˢʳᶜ

{BOUNDARY} These are exactly two accepted future evaluation requirements; other candidate methods remain unadopted. Source: the accepted questions and selected answers. ˢʳᶜ

Next: continue the unresolved supervisor requirements within existing authorization; ask Jackson only for decisions or permissions still needed. Source: continuation correction in SPEC, “Settled client answers.” ˢʳᶜ
'''


def main():
    before_spec, before_candidates = SPEC.read_bytes(), CANDIDATES.read_bytes()
    new_spec = update_spec(before_spec.decode())
    new_candidates = update_candidates(before_candidates.decode())
    assert new_spec.count('> ' + QUESTION) == 1
    assert new_spec.count('> ' + ANSWER) == 1
    assert REQUIREMENT in new_spec and REQUIREMENT in new_candidates
    assert BOUNDARY in new_spec and BOUNDARY in new_candidates
    assert '## Next decision — pending' not in new_candidates
    assert 'accepted only the future order-swapped' not in new_candidates
    if SPEC.read_bytes() != before_spec or CANDIDATES.read_bytes() != before_candidates:
        raise RuntimeError('Target changed during preparation; no write performed')
    SPEC.write_text(new_spec)
    CANDIDATES.write_text(new_candidates)
    assert SPEC.read_text() == new_spec and CANDIDATES.read_text() == new_candidates
    print('PASS: exact change-comparison decision recorded; two future requirements identified; only SPEC and SKILL-CANDIDATES edited.')


if __name__ == '__main__':
    main()
