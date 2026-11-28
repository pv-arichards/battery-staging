"""Withdraw/restore declared abstract-model safeguards only in indexed scratch clones.
Run the frozen black-box suite unchanged; no original/candidate writes.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

WORK = Path(__file__).resolve().parent
CANDIDATE = WORK/'model-correction-candidate'
SCRATCH = WORK/'regression-blind-sensitivity-20261111'
FILES = ('planning-model.json', 'planning-flow-walkthrough.html', 'check-planning-model.py', 'check-planning-html-reducer.js')
SCRIPT = WORK/'regression-blind-protocol-20261111.py'
FROZEN = {'regression-blind-protocol-20261111.py': '5db063e96566889118ec16470560028fce408694e99e695d8856021149a96cbe', 'regression-blind-reducer-js-20261111.cjs': 'a643a0d6d8597dc81163417e6ac2085e2ed590066cb0c357bb8229eed6740b4a'}
SPECS = {
    'current-prerequisites': {'source': 'SPEC / Mission and plan; Prove the actual current result; Change and recovery', 'expected_prefix': 'current-prerequisite-'},
    'revision-applicability': {'source': 'SPEC / Client authority; Current phase and resumption point; Change and recovery', 'expected_prefix': 'revision-no-silent-approval-reuse-'},
    'takeover-priority': {'source': 'SPEC / confirmed Takeover trigger; Interventions and correction', 'expected_prefix': 'repeated-error-'},
    'durable-stop-history': {'source': 'SPEC / Takeover trigger; Work from the current spec and plan; recovery preserves unfinished work/blockers', 'expected_prefix': 'repeated-error-survives-'},
}


def hashes(root):
    return {name: hashlib.sha256((root/name).read_bytes()).hexdigest() for name in FILES}


def assert_frozen():
    for name, expected in FROZEN.items():
        assert hashlib.sha256((WORK/name).read_bytes()).hexdigest() == expected, 'Frozen test changed: '+name


def withdraw(model, name):
    if name == 'current-prerequisites':
        model['phase_requires'] = {}
    elif name == 'revision-applicability':
        for edge in model['edges']:
            if edge['event'] == 'revise' and edge['from'] in ('CLIENT_SPEC', 'CLIENT_PLAN'):
                edge['to'] = 'SPECIFY'
                edge.pop('invalidate_evidence')
                edge['invalidate'] = ['review_pass', 'spec_review_pass', 'model_validation']
    elif name == 'takeover-priority':
        model['takeover_trigger'] = []
    elif name == 'durable-stop-history':
        for key in ('checked_correction', 'repeat_error', 'takeover_pending'):
            model['facts'][key]['kind'] = 'evidence'
    return model


def evaluate(root, name, stage):
    output = SCRATCH/(name+'-'+stage+'.json')
    command = [sys.executable, str(SCRIPT), str(root), '--output', str(output)]
    result = subprocess.run(command, text=True, capture_output=True)
    if not output.exists():
        raise RuntimeError('Harness/extraction error: '+result.stderr)
    receipt = json.loads(output.read_text())
    summaries = []
    for backend in receipt['backends']:
        failed = [row for row in backend['results'] if row['failures']]
        assert not any('SETUP ERROR' in error for row in failed for error in row['failures']), 'Setup failure'
        if stage == 'withdrawn':
            intended = [row for row in failed if row['name'].startswith(SPECS[name]['expected_prefix'])]
            assert intended, 'Withdrawal did not expose intended missing behavior: '+name
            assert result.returncode == 1, 'Expected behavioral FAIL exit'
        else:
            assert not failed and result.returncode == 0, 'Exact-byte restore not GREEN'
        summaries.append({'backend': backend['backend'], 'passed': backend['passed'], 'failed': backend['failed'], 'failures': [{'name': row['name'], 'failures': row['failures']} for row in failed]})
    return {'command': command, 'exit_code': result.returncode, 'stdout': result.stdout, 'stderr': result.stderr, 'raw_receipt': str(output), 'sha256': hashes(root), 'results': summaries}


def main():
    assert_frozen()
    originals = {name: (CANDIDATE/name).read_bytes() for name in FILES}
    candidate_hashes = hashes(CANDIDATE)
    SCRATCH.mkdir(exist_ok=False)
    (SCRATCH/'INDEX.md').write_text('# Isolated regression sensitivity copies\n\nFour subdirectories each copy only the released candidate abstract-model files. Each named safeguard is withdrawn in that copy, tested with frozen tests, then restored to exact candidate bytes. Raw withdrawn/restored receipts remain here. No native or production files.\n\n'+''.join('- '+name+'/ — withdraw and restore '+name.replace('-', ' ')+'.\n' for name in SPECS))
    output = {'scope': 'FICTIONAL ABSTRACT MODEL ONLY', 'candidate': str(CANDIDATE), 'baseline_green': str(WORK/'regression-blind-candidate-green-20261111.json'), 'candidate_sha256': candidate_hashes, 'frozen_tests': FROZEN, 'cases': []}
    for name, spec in SPECS.items():
        clone = SCRATCH/name
        clone.mkdir()
        (clone/'INDEX.md').write_text('# '+name+' sensitivity copy\n\nOnly four abstract candidate files copied here. Tests withdraw this named safeguard then restore exact released bytes; test receipts and parent INDEX identify each stage.\n')
        for file, content in originals.items(): (clone/file).write_bytes(content)
        assert hashes(clone) == candidate_hashes
        model = withdraw(json.loads(originals['planning-model.json']), name)
        serialized = json.dumps(model, indent=2)+'\n'
        (clone/'planning-model.json').write_text(serialized)
        html = originals['planning-flow-walkthrough.html'].decode()
        pattern = r'(<script id="planning-data" type="application/json">)[\s\S]*?(</script>)'
        html, count = re.subn(pattern, lambda match: match[1]+serialized+match[2], html)
        assert count == 1
        (clone/'planning-flow-walkthrough.html').write_text(html)
        failure = evaluate(clone, name, 'withdrawn')
        for file, content in originals.items(): (clone/file).write_bytes(content)
        assert hashes(clone) == candidate_hashes
        restored = evaluate(clone, name, 'restored')
        output['cases'].append({'name': name, **spec, 'withdrawn': failure, 'restored': restored, 'restored_exact_candidate_bytes': True})
        print(json.dumps({'case': name, 'withdrawn_failures': [item['failed'] for item in failure['results']], 'restored_passes': [item['passed'] for item in restored['results']]}), flush=True)
    assert_frozen()
    assert hashes(CANDIDATE) == candidate_hashes
    output.update(candidate_unchanged=True, frozen_tests_unchanged=True, setup_errors=0, not_proved=['browser/DOM behavior', 'native host or real recorder/validator', 'formal train clearance', 'Sound', 'genuine actor/artifact-bound authority', 'complete fault-class or workflow coverage'])
    receipt = WORK/'regression-blind-sensitivity-receipt-20261111.json'
    receipt.write_text(json.dumps(output, indent=2)+'\n')
    print('Sensitivity receipt: '+str(receipt))


if __name__ == '__main__':
    main()
