"""Record one accepted future test; edit only SPEC and SKILL-CANDIDATES."""
from pathlib import Path

SPEC = Path('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md')
CANDIDATES = Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/SKILL-CANDIDATES.md')
QUESTION = 'Should the future supervisor evaluation present the same two candidate decisions in both orders, keeping evidence and requirements fixed? The installed advanced-evaluation skill describes this under “Pairwise Comparison Implementation.” This would specify a future test only; it would not authorize model runs, implementation, or twice-reviewing every live action.'
ANSWER = 'Add the test requirement (Recommended). How it works: compare A/B and B/A; retain both judgments. Pros: exposes order-sensitive judgments. Cons: adds a second judgment per test and can produce the same wrong answer twice. Fixes: limit it to evaluation and check independently established outcomes. Source: installed advanced-evaluation, Pairwise Comparison Implementation; local benefit remains unproved.'
BOUNDARY = 'This accepts a future evaluation requirement only. It authorizes no model runs, implementation or double review of every live action, and adopts no confidence averaging or thresholds.'
REQUIREMENT = 'Future supervisor evaluation must present the same two candidate decisions in A/B and B/A order while keeping evidence and requirements fixed; retain both original judgments and check independently established outcomes.'
ENTRY = f'''Order-swapped evaluation — confirmed 2026-11-11:

Question, exactly as asked:
> {QUESTION}

Jackson's exact selected answer:
> {ANSWER}

Confirmed requirement: {REQUIREMENT} {BOUNDARY} Source: [U], exact question and selected answer in this supervisor chat. Local benefit remains unproved. ˢʳᶜ

'''
ACCEPTANCE = f'- **Accepted order-swapped evaluation requirement.** {REQUIREMENT} {BOUNDARY} Source: [U], “Order-swapped evaluation — confirmed 2026-11-11” under Settled client answers. Local benefit remains unproved. ˢʳᶜ\n'


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError(f'Expected exactly one edit anchor: {old}')
    return text.replace(old, new, 1)


def update_spec(original):
    if 'Order-swapped evaluation — confirmed 2026-11-11:' in original:
        raise RuntimeError('Decision already recorded; inspect instead of duplicating')
    updated = replace_once(original, '## Required operating contract\n', ENTRY + '## Required operating contract\n')
    anchor = '## Required acceptance subjects — details still unresolved\n\n'
    updated = replace_once(updated, anchor, anchor + ACCEPTANCE)
    if updated.replace(ENTRY, '', 1).replace(ACCEPTANCE, '', 1) != original:
        raise RuntimeError('SPEC changed beyond the two intended additions')
    return updated


def update_candidates(original):
    updated = replace_once(original, 'method adoption remains separate.', 'one future evaluation requirement is accepted below; other candidate methods remain unadopted.')
    updated = replace_once(updated, 'These are proposed guards, not adopted protocol. Local benefit remains unproved. ⁱⁿᶠ Fix: ask Jackson to select specific methods before designing their validation or integration.', 'At lookup these guards were proposed; the accepted future evaluation requirement and its boundaries are recorded below. Local benefit remains unproved. ⁱⁿᶠ Fix: obtain decisions on the other candidate methods before designing their validation or integration.')
    updated = replace_once(updated, 'This lookup records no method adoption;', 'The lookup is historical; Jackson has since accepted only the future order-swapped evaluation requirement below;')
    marker = '## Next decision — pending\n'
    if updated.count(marker) != 1:
        raise RuntimeError('Expected one pending-decision section')
    prefix, pending = updated.split(marker, 1)
    if '\n## ' in pending:
        raise RuntimeError('Unexpected later section; preserve it through a reviewed edit')
    confirmed = f'''## Evaluation requirement — confirmed

{REQUIREMENT} Source: Jackson's exact question and selected answer in [SPEC, Settled client answers]({SPEC}#settled-client-answers); installed advanced-evaluation, “Pairwise Comparison Implementation.” ˢʳᶜ

{BOUNDARY} Other candidate methods remain unadopted. Source: the accepted question's explicit scope and selected answer. ˢʳᶜ

Retain both original judgments and any disagreement; agreement is not accepted as outcome proof. Check independently established outcomes. No cause or calibrated confidence is established here; local benefit remains unproved. Source: the selected answer's stated limitation and required outcome check. ˢʳᶜ

Next: continue the next unresolved supervisor subject within existing authorization; ask Jackson only for decisions or permissions still needed. Source: continuation correction in SPEC, “Settled client answers.” ˢʳᶜ
'''
    return prefix + confirmed


def main():
    before_spec, before_candidates = SPEC.read_bytes(), CANDIDATES.read_bytes()
    new_spec = update_spec(before_spec.decode())
    new_candidates = update_candidates(before_candidates.decode())
    assert new_spec.count('> ' + QUESTION) == 1
    assert new_spec.count('> ' + ANSWER) == 1
    assert REQUIREMENT in new_spec and REQUIREMENT in new_candidates
    assert '## Next decision — pending' not in new_candidates
    assert BOUNDARY in new_spec and BOUNDARY in new_candidates
    if SPEC.read_bytes() != before_spec or CANDIDATES.read_bytes() != before_candidates:
        raise RuntimeError('A target changed during preparation; no write performed')
    SPEC.write_text(new_spec)
    CANDIDATES.write_text(new_candidates)
    assert SPEC.read_text() == new_spec and CANDIDATES.read_text() == new_candidates
    print('PASS: exact question/answer recorded; future test accepted; execution boundaries preserved; only SPEC and SKILL-CANDIDATES edited.')


if __name__ == '__main__':
    main()
