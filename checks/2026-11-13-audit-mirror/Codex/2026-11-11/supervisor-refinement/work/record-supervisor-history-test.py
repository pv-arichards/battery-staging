"""Record the accepted history-length requirement; touch only the two named docs."""
from pathlib import Path
import hashlib
import sys


SPEC = Path('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md')
CANDIDATES = Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/SKILL-CANDIDATES.md')
EXPECTED = {
    SPEC: '7b77cdda467eb34225b8aa112c4c8392cc758f02c7aa298080a4c079d33908a0',
    CANDIDATES: '239b59c590b5ece61a0e2613e04dd21e6d7f50165562933f4791730697f7d641',
}
QUESTION = 'Should future supervisor evaluation compare judgments on the same task with shorter versus longer surrounding chat histories, preserving the same authoritative instructions and evidence and checking independently established outcomes? This adds a future test only; it authorizes no model runs, changes to recovery rules, or routine double review. Source method: context-degradation, “Guidelines” and “Gotchas”; this supervisor-specific adaptation remains unproved.'
ANSWER = 'Add the history-length test (Recommended). How it works: compare results across shorter and longer histories while retaining all governing instructions and evidence. Pros: examines behavior under different history lengths. Cons: adds test work; differences do not establish their cause. Fixes: check the instruction/evidence inventory, retain results and investigate alternative explanations. Source: context-degradation; local effectiveness remains unproved.'
REQUIREMENT = 'Future supervisor evaluation must compare judgments on the same task with shorter versus longer surrounding chat histories while preserving the same authoritative instructions and evidence and checking independently established outcomes. Check the instruction/evidence inventory, retain results and investigate alternative explanations before making causal claims. This accepts a future evaluation requirement only; it authorizes no model runs, implementation, changes to recovery rules or routine double review. It adopts no arbitrary context thresholds; local effectiveness remains unproved.'
SPEC_SOURCE = 'Source: [U], exact question and selected answer in this supervisor chat. ˢʳᶜ'
CANDIDATE_SOURCE = 'Source: Jackson’s exact question and selected answer in [SPEC, Settled client answers](/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md#settled-client-answers); context-degradation, “Guidelines” and “Gotchas.” ˢʳᶜ'


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError(f'Expected exactly one replacement target: {old}')
    return text.replace(old, new, 1)


def prepare():
    originals = {}
    for path, expected in EXPECTED.items():
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise RuntimeError(f'File changed since source read; inspect before patching: {path}')
        originals[path] = raw.decode('utf-8')

    spec = originals[SPEC]
    settled = (
        'History-length evaluation — confirmed 2026-11-11:\n\n'
        'Question, exactly as asked:\n> ' + QUESTION + '\n\n'
        'Jackson’s exact selected answer:\n> ' + ANSWER + '\n\n'
        'Confirmed requirement: ' + REQUIREMENT + ' ' + SPEC_SOURCE + '\n\n'
    )
    spec = replace_once(spec, '## Required operating contract\n', settled + '## Required operating contract\n')
    acceptance = (
        '- **Accepted history-length evaluation requirement.** ' + REQUIREMENT +
        ' Source: [U], “History-length evaluation — confirmed 2026-11-11” under Settled client answers. ˢʳᶜ\n'
    )
    marker = '## Required acceptance subjects — details still unresolved\n\n'
    spec = replace_once(spec, marker, marker + acceptance)

    candidates = originals[CANDIDATES]
    replacements = [
        ('two future evaluation requirements are accepted below', 'three future evaluation requirements are accepted below'),
        ('the two accepted future evaluation requirements and their boundaries', 'the three accepted future evaluation requirements and their boundaries'),
        ('accepted exactly two future evaluation requirements below: order-swapped comparison and comparison of proposed/current supervisor checks', 'accepted exactly three future evaluation requirements below: order-swapped comparison, comparison of proposed/current supervisor checks and history-length evaluation'),
        ('The separately confirmed change-comparison requirement is recorded below;', 'The separately confirmed change-comparison and history-length requirements are recorded below;'),
        ('These are exactly two accepted future evaluation requirements;', 'These are exactly three accepted future evaluation requirements;'),
        (
            'Candidate diagnostic extension. A comparison does not establish a single cause. ⁱⁿᶠ Fix: test alternative explanations and preserve approvals/holds; exclude unvalidated context thresholds and unavailable attention helpers.',
            'The future history-length evaluation requirement is accepted below; other context-diagnosis methods remain unadopted. Local effectiveness remains unproved. Next: preserve the instruction/evidence inventory and retain results for separately approved testing. ˢʳᶜ',
        ),
    ]
    for old, new in replacements:
        candidates = replace_once(candidates, old, new)
    candidates += '\n## History-length evaluation requirement — confirmed\n\n' + REQUIREMENT + ' ' + CANDIDATE_SOURCE + '\n'

    if spec.count('> ' + QUESTION + '\n') != 1 or spec.count('> ' + ANSWER + '\n') != 1:
        raise RuntimeError('Exact question/answer preservation failed')
    if 'exactly two accepted future evaluation requirements' in candidates or 'accepted exactly two future evaluation requirements' in candidates:
        raise RuntimeError('Stale accepted-requirement count remains')
    return originals, {SPEC: spec, CANDIDATES: candidates}


def main():
    if sys.argv[1:] not in ([], ['--check']):
        raise SystemExit('Use no arguments to apply, or --check for a read-only preflight.')
    originals, updates = prepare()
    if sys.argv[1:] == ['--check']:
        print('PASS: exact Q/A and bounded requirement prepared for two unchanged source files; no target files written.')
        return
    for path in originals:
        if path.read_text() != originals[path]:
            raise RuntimeError(f'Concurrent source change; refusing patch: {path}')
    for path, text in updates.items():
        path.write_text(text)
        print(f'UPDATED: {path}')


if __name__ == '__main__':
    main()
