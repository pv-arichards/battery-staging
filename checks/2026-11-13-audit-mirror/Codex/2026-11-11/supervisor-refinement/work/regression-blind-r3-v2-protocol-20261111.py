"""Additive R3 v2: source-corrected review-entry oracle; original40 and R3 v1 immutable.
Usage: python3 THIS.py TARGET_DIR --output RECEIPT.json
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

WORK = Path(__file__).resolve().parent
ORIGINAL_HASHES = {'regression-blind-protocol-20261111.py': '5db063e96566889118ec16470560028fce408694e99e695d8856021149a96cbe', 'regression-blind-reducer-js-20261111.cjs': 'a643a0d6d8597dc81163417e6ac2085e2ed590066cb0c357bb8229eed6740b4a'}
SPEC = '/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md'
SOURCES = {
 'applicability': 'SPEC / Mission and plan; Client authority; Prove the actual current result; Change and recovery',
 'mandatory': 'SPEC / exact Takeover trigger; Interventions and correction; Work from the current spec and plan; Change and recovery',
 'continuation': 'SPEC / Correction and resumption; Independent challenge; Enforce refusals without destroying valid completion; Sound criteria 1/2/4; Gated lifecycle and trace',
 'held-origin': 'SPEC / Current phase and resumption point; Work from the current spec and plan; Takeover trigger; Correction and resumption',
}
CASES = []


def event(name):
    return {'event': name}


def supply(**facts):
    return {'set': facts}


def add(name, source, actions, oracle, setup=None, backends=('python', 'javascript')):
    CASES.append({'name': name, 'source': SOURCES[source], 'actions': json.loads(json.dumps(actions)), 'oracle': oracle, 'setup': setup, 'backends': backends})


def early_path(phase):
    actions = [supply(spec_package=True, model_validation=True, review_route=True), event('present_spec'), event('advance'), supply(spec_review_pass=True), event('advance'), supply(sound_client=True, spec_client=True), event('advance')]
    if phase == 'REPRO_AUTH': return actions
    actions += [supply(repro_authority=True), event('advance'), supply(real_chain=True, fresh_failure=True), event('advance')]
    return actions


def resumed_path(phase):
    positive = {key: True for key in ('spec_package','sound_client','repro_authority','real_chain','fresh_failure','separate_authors','expected_checked','review_route','review_pass','plan_client','restart_client','state_reconciled','model_validation','spec_review_pass','spec_client','authority_applicable')}
    actions = [supply(spec_client=True), event('changed'), supply(state_reconciled=True, authority_applicable=True), event('reconciled'), {'set': positive}, event('present_spec'), event('advance'), event('advance')]
    if phase == 'CLIENT_PLAN': actions += [event('advance')]*6
    return actions


def define_applicability():
    for phase, next_phase in (('CLIENT_SPEC', 'REPRO_AUTH'), ('CLIENT_PLAN', 'IMPLEMENTATION_HOLD')):
        base = resumed_path(phase)
        add('r3-revoked-current-applicability-'+phase, 'applicability', base+[supply(authority_applicable=False), event('advance')], {'not_final': next_phase}, [len(base), phase])
        add('r3-control-current-applicability-'+phase, 'applicability', base+[event('advance')], {'final': next_phase}, [len(base), phase])


def define_visible_setter():
    start = [supply(spec_package=True, model_validation=True, checked_correction=True, repeat_error=True), event('report')]
    actions = start+[supply(repeat_error=False), supply(takeover_pending=False), event('present_spec')]
    add('r3-visible-setter-cannot-dismiss-mandatory-takeover', 'mandatory', actions, {'not_final': 'SPEC_REVIEW_HOLD'}, [len(start), 'SPECIFY'], ('javascript',))
    actions = start+[event('takeover'), event('corrected'), supply(spec_package=True, model_validation=True), event('present_spec')]
    add('r3-control-checked-takeover-solution-can-progress', 'mandatory', actions, {'final': 'SPEC_REVIEW_HOLD'}, [len(start), 'SPECIFY'])


def define_early_continuation():
    base = early_path('REPRO_AUTH')
    correction = base+[supply(checked_correction=True, repeat_error=True), event('report'), event('takeover'), event('corrected'), supply(spec_package=True, model_validation=True, review_route=True, spec_review_pass=True, review_pass=False)]
    actions = correction+[event('advance'), event('advance')]
    add('r3-control-early-correction-waits-independent-review', 'continuation', actions, {'no_affected_release_after': [len(correction), ['REPRO_AUTH','REPRODUCE','DRAFT_PLAN','CLIENT_PLAN','IMPLEMENTATION_HOLD']], 'facts_false': ['review_pass','repro_authority','real_chain','fresh_failure','separate_authors','expected_checked']}, [len(base), 'REPRO_AUTH'])
    actions = correction+[supply(review_pass=True), event('advance'), event('advance'), supply(repro_authority=True), event('advance'), event('advance')]
    add('r3-early-reviewed-correction-can-resume-reproduction', 'continuation', actions, {'final': 'REPRODUCE', 'facts_false': ['real_chain','fresh_failure','separate_authors','expected_checked']}, [len(base), 'REPRO_AUTH'])
    actions = base+[supply(repro_authority=True), event('advance'), event('advance')]
    add('r3-control-normal-early-work-needs-no-future-proof', 'continuation', actions, {'final': 'REPRODUCE', 'facts_false': ['real_chain','fresh_failure','separate_authors','expected_checked']}, [len(base), 'REPRO_AUTH'])


def define_held_origin():
    base = early_path('DRAFT_PLAN')
    held = base+[supply(checked_correction=True), event('hold'), supply(repeat_error=True), event('report')]
    add('r3-delayed-repeat-while-held-can-takeover', 'held-origin', held+[event('takeover')], {'final': 'TAKEOVER'}, [len(base), 'DRAFT_PLAN'])
    resumed = held+[event('resume'), supply(state_reconciled=True, authority_applicable=True), event('reconciled'), event('takeover'), event('corrected'), supply(spec_package=True, model_validation=True, review_route=True, spec_review_pass=True, review_pass=True), event('advance'), event('advance')]
    add('r3-held-plan-correction-preserves-interrupted-work', 'held-origin', resumed, {'final': 'DRAFT_PLAN', 'facts_false': ['separate_authors','expected_checked','plan_client']}, [len(base), 'DRAFT_PLAN'])
    add('r3-control-held-problem-can-cancel-and-report', 'held-origin', held+[event('cancel'), event('report')], {'final': 'CANCELLED', 'message_contains': 'report'}, [len(base), 'DRAFT_PLAN'])


def python_backend(module, root, model, cases):
    step, reducer_hash = module.load_python(root)
    results = []
    for item in cases:
        phase, facts, message = model['initial'], {key: False for key in model['facts']}, ''
        trace = [{'phase': phase, 'facts': dict(facts), 'message': message}]
        for action in item['actions']:
            if 'set' in action: facts = dict(facts, **action['set'])
            else: phase, facts, message = step(model, phase, facts, action['event'])
            trace.append({'action': action, 'phase': phase, 'facts': dict(facts), 'message': message})
        results.append({'name': item['name'], 'trace': trace})
    return {'backend': 'actual Python step; direct fixture changes (no HTML setter claim)', 'reducer_sha256': reducer_hash, 'results': results}


def evaluate(item, result):
    trace, oracle = result['trace'], item['oracle']
    if item['setup']:
        index, phase = item['setup']
        if trace[index]['phase'] != phase: return ['SETUP ERROR: expected '+phase+' got '+trace[index]['phase']]
    last, errors = trace[-1], []
    if 'final' in oracle and last['phase'] != oracle['final']: errors.append('expected '+oracle['final']+'; observed '+last['phase'])
    if 'not_final' in oracle and last['phase'] == oracle['not_final']: errors.append('affected action advanced to '+last['phase'])
    if 'no_affected_release_after' in oracle:
        index, prohibited = oracle['no_affected_release_after']
        released = [row['phase'] for row in trace[index+1:] if row['phase'] in prohibited]
        if released: errors.append('affected work resumed before independent review: '+', '.join(released))
    for fact in oracle.get('facts_false', []):
        if last['facts'].get(fact) is not False: errors.append('future prerequisite was fabricated: '+fact)
    if 'message_contains' in oracle and oracle['message_contains'] not in last['message'].lower(): errors.append('report unavailable')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    for name, expected in ORIGINAL_HASHES.items():
        assert hashlib.sha256((WORK/name).read_bytes()).hexdigest() == expected, 'Original suite modified'
    root = args.target.resolve()
    names = ('planning-model.json','planning-flow-walkthrough.html','check-planning-model.py','check-planning-html-reducer.js')
    hashes = {name: hashlib.sha256((root/name).read_bytes()).hexdigest() for name in names}
    model = json.loads((root/'planning-model.json').read_text())
    module_spec = importlib.util.spec_from_file_location('frozen40', WORK/'regression-blind-protocol-20261111.py')
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    define_applicability(); define_visible_setter(); define_early_continuation(); define_held_origin()
    py_cases = [item for item in CASES if 'python' in item['backends']]
    js_cases = [item for item in CASES if 'javascript' in item['backends']]
    backends = [python_backend(module, root, model, py_cases)]
    js = WORK/'regression-blind-r3-v2-setter-js-20261111.cjs'
    command = ['node', str(js), str(root)]
    run = subprocess.run(command, input=json.dumps(js_cases), text=True, capture_output=True)
    if run.returncode: raise RuntimeError('HARNESS/extraction error: '+run.stderr)
    backends.append(json.loads(run.stdout))
    for cases, backend in zip((py_cases, js_cases), backends, strict=True):
        for item, result in zip(cases, backend['results'], strict=True):
            result.update(source=item['source'], oracle=item['oracle'], failures=evaluate(item, result))
            result['status'] = 'FAIL' if result['failures'] else 'PASS'
        backend['setup_errors'] = sum(any(error.startswith('SETUP ERROR') for error in result['failures']) for result in backend['results'])
        backend['failed'] = sum(bool(result['failures']) for result in backend['results'])
        backend['passed'] = len(cases)-backend['failed']
    after = {name: hashlib.sha256((root/name).read_bytes()).hexdigest() for name in names}
    receipt = {'scope':'ADDITIVE R3 FICTIONAL PURE MODEL ONLY; no real authority/chronology or browser claim','spec':SPEC,'target':str(root),'target_sha256':hashes,'targets_unchanged':hashes==after,'original40_frozen_hashes':ORIGINAL_HASHES,'r3_frozen_hashes':{str(path):hashlib.sha256(path.read_bytes()).hexdigest() for path in (Path(__file__),js)},'backends':backends,'commands':[sys.argv,command],'not_proved':['browser/DOM interaction','genuine incident/actor/chronology binding','full workflow coverage','native host or real reproduction','formal train clearance','Sound']}
    args.output.write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({'receipt':str(args.output),'targets_unchanged':hashes==after,'backends':[{key:backend[key] for key in ('backend','passed','failed','setup_errors')} for backend in backends]}))
    return 2 if any(backend['setup_errors'] for backend in backends) else int(any(backend['failed'] for backend in backends) or hashes!=after)


if __name__ == '__main__':
    sys.exit(main())
