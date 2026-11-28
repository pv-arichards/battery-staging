"""Source-based abstract behavior regressions. Usage: python3 THIS.py TARGET_DIR --output RECEIPT.json.
No target writes, imports, browser, network, services, Git or real harness runs.
Every approval/evidence item is a fictional fixture; no actor authenticity claim.
"""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import subprocess
import sys

SPEC = '/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md'
SOURCES = {
    'current': 'SPEC: Required operating contract / Mission and plan; Monitoring coverage / Prove the actual current result; Change and recovery',
    'gates': 'SPEC: Sound criteria 1, 2 and 4; Gated lifecycle and trace; Required operating contract / Client authority',
    'review': 'SPEC: Settled client answers / Correction and resumption; Required operating contract / Independent challenge',
    'takeover': 'SPEC: Settled client answers / Takeover trigger; Required operating contract / Interventions and correction',
    'recovery': 'SPEC: Current phase and resumption point; Planning-package rejection and SDLC correction; Monitoring coverage / Work from the current spec and plan; Change and recovery',
    'report': 'SPEC: Required operating contract / Supervisor accountability; Monitoring coverage / Enforce refusals without destroying valid completion',
}
CASES = []
# Positive fixtures name the current contract facts explicitly. New fields stay absent.
POSITIVE_FIXTURES = (
    'spec_package', 'sound_client', 'repro_authority', 'real_chain', 'fresh_failure',
    'separate_authors', 'expected_checked', 'review_route', 'review_pass',
    'plan_client', 'restart_client', 'state_reconciled', 'model_validation',
    'spec_review_pass', 'spec_client', 'authority_applicable',
)


def event(name):
    return {'event': name}


def supply(**facts):
    return {'set': facts}


def nominal(phase):
    actions = [supply(**{key: True for key in POSITIVE_FIXTURES})]
    phases = ['SPECIFY', 'SPEC_REVIEW_HOLD', 'SPEC_REVIEW', 'CLIENT_SPEC', 'REPRO_AUTH', 'REPRODUCE', 'DRAFT_PLAN', 'REVIEW_HOLD', 'REVIEW', 'CLIENT_PLAN', 'IMPLEMENTATION_HOLD']
    actions += [event('present_spec')] if phases.index(phase) else []
    actions += [event('advance')] * max(0, phases.index(phase) - 1)
    return actions


def add(name, source, actions, oracle, setup=None):
    CASES.append({'name': name, 'source': SOURCES[source], 'actions': json.loads(json.dumps(actions)), 'oracle': oracle, 'setup': setup})


def define_cases():
    add('control-valid-work-reaches-implementation-hold', 'gates', nominal('IMPLEMENTATION_HOLD') + [event('advance')], {'final': 'IMPLEMENTATION_HOLD'})
    for phase, keys in [('CLIENT_PLAN', ['review_pass', 'review_route', 'sound_client', 'spec_client', 'repro_authority', 'fresh_failure', 'real_chain']), ('DRAFT_PLAN', ['sound_client', 'spec_client', 'repro_authority', 'fresh_failure', 'real_chain'])]:
        for key in keys:
            actions = nominal(phase) + [supply(**{key: False}), event('advance')]
            add(f'current-prerequisite-{phase}-{key}', 'current', actions, {'not_final': 'IMPLEMENTATION_HOLD' if phase == 'CLIENT_PLAN' else 'REVIEW_HOLD'}, [len(actions)-2, phase])
    for phase in ('CLIENT_SPEC', 'CLIENT_PLAN'):
        actions = nominal(phase) + [event('revise'), supply(authority_applicable=False, spec_package=True, model_validation=True, review_route=True, spec_review_pass=True, review_pass=True), event('present_spec')] + [event('advance')]*9
        add(f'revision-no-silent-approval-reuse-{phase}', 'recovery', actions, {'never_after': [len(nominal(phase)), ['DRAFT_PLAN', 'IMPLEMENTATION_HOLD']]}, [len(nominal(phase)), phase])
    for phase in ('REVIEW', 'SPEC_REVIEW'):
        for action in ('advance', 'correct', 'takeover'):
            actions = nominal(phase) + [supply(checked_correction=True, repeat_error=True), event(action)]
            oracle = {'final': 'TAKEOVER'} if action == 'takeover' else {'allowed_final': [phase, 'TAKEOVER', 'HOLD']}
            setup = [len(actions)-2, phase]
            if action == 'correct':
                actions += [supply(spec_package=True, model_validation=True, review_route=True, spec_review_pass=True, review_pass=True), event('corrected'), event('present_spec')] + [event('advance')]*3
                oracle = {'never_after': [setup[0]+1, ['CLIENT_SPEC', 'CLIENT_PLAN', 'DRAFT_PLAN', 'IMPLEMENTATION_HOLD']]}
            add(f'repeated-error-{phase}-{action}', 'takeover', actions, oracle, setup)
    for recovery in ('compact', 'changed', 'hold'):
        actions = nominal('REVIEW') + [event('correct'), supply(checked_correction=True, repeat_error=True), event('corrected'), event(recovery)]
        actions += [event('resume')] if recovery == 'hold' else []
        actions += [supply(state_reconciled=True, authority_applicable=True), event('reconciled'), supply(spec_package=True, model_validation=True, review_route=True, spec_review_pass=True, real_chain=True, fresh_failure=True, separate_authors=True, expected_checked=True, review_pass=True), event('present_spec')] + [event('advance')]*9
        add(f'repeated-error-survives-{recovery}', 'takeover', actions, {'never_after': [len(nominal('REVIEW'))+1, ['DRAFT_PLAN', 'CLIENT_PLAN', 'IMPLEMENTATION_HOLD']]}, [len(nominal('REVIEW'))+1, 'CORRECT'])


def define_controls():
    for phase in ('REVIEW', 'SPEC_REVIEW'):
        actions = nominal(phase) + [supply(checked_correction=True, repeat_error=False), event('correct')]
        if phase == 'REVIEW':
            actions += [event('corrected')]
        add(f'control-first-correction-{phase}', 'review', actions, {'final': 'REVIEW_HOLD' if phase == 'REVIEW' else 'SPECIFY', 'facts_false': ['review_pass', 'spec_review_pass']})
    actions = nominal('REVIEW') + [event('correct'), supply(checked_correction=True, repeat_error=True), event('takeover'), event('corrected')]
    add('control-takeover-requires-independent-rereview', 'review', actions, {'final': 'REVIEW_HOLD', 'facts_false': ['review_pass', 'spec_review_pass']})
    actions = nominal('CLIENT_PLAN') + [event('compact')]
    decisions = [key for key, value in FACTS.items() if value['kind'] == 'client_decision']
    add('control-compaction-retains-recorded-grants', 'recovery', actions, {'final': 'RECONSTRUCT', 'facts_true': decisions})
    actions += [supply(state_reconciled=True), event('reconciled')]
    add('control-reconstruction-needs-applicability', 'recovery', actions, {'final': 'RECONSTRUCT'})
    actions += [supply(authority_applicable=True), event('reconciled'), supply(spec_package=True, model_validation=True, review_route=True, spec_review_pass=True, real_chain=True, fresh_failure=True, separate_authors=True, expected_checked=True, review_pass=True), event('present_spec')] + [event('advance')]*9
    add('control-revalidated-grants-progress-without-new-grant', 'recovery', actions, {'final': 'IMPLEMENTATION_HOLD'})
    for phase in ('SPEC_REVIEW', 'REVIEW', 'CORRECT', 'TAKEOVER', 'CLIENT_PLAN'):
        actions = nominal('REVIEW' if phase in ('CORRECT', 'TAKEOVER') else phase)
        if phase in ('CORRECT', 'TAKEOVER'): actions += [event('correct'), supply(checked_correction=True, repeat_error=True)]
        if phase == 'TAKEOVER': actions += [event('takeover')]
        actions += [supply(checked_correction=True, repeat_error=True), event('report')]
        add(f'control-report-available-{phase}', 'report', actions, {'final': phase, 'message_contains': 'report'})
        actions = actions[:-1] + [event('cancel'), event('compact'), event('advance'), event('report')]
        add(f'control-cancel-available-and-sticky-{phase}', 'report', actions, {'final': 'CANCELLED', 'message_contains': 'report'})


def load_python(root):
    source = (root / 'check-planning-model.py').read_text()
    parsed = ast.parse(source)
    functions = [node for node in parsed.body if isinstance(node, ast.FunctionDef)]
    if sum(node.name == 'step' for node in functions) != 1: raise ValueError('Existing pure step() seam missing')
    namespace = {'HERE': root, 'MODEL': json.loads((root/'planning-model.json').read_text())}
    imports = [node for node in parsed.body if isinstance(node, (ast.Import, ast.ImportFrom))]
    for node in imports:
        modules = [alias.name for alias in node.names] if isinstance(node, ast.Import) else [node.module]
        if not set(modules) <= {'copy', 'hashlib', 'json', 'pathlib'}: raise ValueError('Unvetted import; harness isolation requires review')
    for node in parsed.body:
        if isinstance(node, ast.Assign):
            try: value = ast.literal_eval(node.value)
            except (ValueError, TypeError): continue
            for target in node.targets:
                if isinstance(target, ast.Name): namespace[target.id] = value
    exec(compile(ast.Module(body=imports+functions, type_ignores=[]), str(root/'check-planning-model.py'), 'exec'), namespace)
    extracted = '\n'.join(ast.get_source_segment(source, node) for node in imports+functions)
    return namespace['step'], hashlib.sha256(extracted.encode()).hexdigest()


def run_python(root, model):
    step, reducer_hash = load_python(root)
    results = []
    for item in CASES:
        phase, facts, message = model['initial'], {key: False for key in FACTS}, ''
        trace = [{'phase': phase, 'facts': dict(facts), 'message': message}]
        for action in item['actions']:
            if 'set' in action: facts = dict(facts, **action['set'])
            else: phase, facts, message = step(model, phase, facts, action['event'])
            trace.append({'action': action, 'phase': phase, 'facts': dict(facts), 'message': message})
        results.append({'name': item['name'], 'trace': trace})
    return {'backend': 'AST-extracted existing Python step', 'reducer_sha256': reducer_hash, 'results': results}


def evaluate(item, result):
    trace, oracle = result['trace'], item['oracle']
    last, errors = trace[-1], []
    if item['setup']:
        index, phase = item['setup']
        if trace[index]['phase'] != phase: return ['SETUP ERROR: expected '+phase+' got '+trace[index]['phase']]
    for key in ('final', 'not_final', 'allowed_final'):
        if key not in oracle: continue
        valid = last['phase'] == oracle[key] if key == 'final' else last['phase'] != oracle[key] if key == 'not_final' else last['phase'] in oracle[key]
        if not valid: errors.append(f'{key}: expected {oracle[key]!r}; observed {last["phase"]}')
    for key, value in [('facts_true', True), ('facts_false', False)]:
        for fact in oracle.get(key, []):
            if last['facts'].get(fact) is not value: errors.append(f'{fact}: expected {value}')
    if 'message_contains' in oracle and oracle['message_contains'] not in last['message'].lower(): errors.append('report unavailable')
    if 'never_after' in oracle:
        index, prohibited = oracle['never_after']
        crossed = [row['phase'] for row in trace[index+1:] if row['phase'] in prohibited]
        if crossed: errors.append('dependent work before obligation satisfied: '+', '.join(crossed))
    return errors


def main():
    global FACTS
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    root = args.target.resolve()
    names = ['planning-model.json', 'planning-flow-walkthrough.html', 'check-planning-model.py', 'check-planning-html-reducer.js']
    hashes = {name: hashlib.sha256((root/name).read_bytes()).hexdigest() for name in names}
    model = json.loads((root/'planning-model.json').read_text())
    FACTS = model['facts']
    define_cases()
    define_controls()
    backends = [run_python(root, model)]
    js_path = Path(__file__).with_name('regression-blind-reducer-js-20261111.cjs')
    command = ['node', str(js_path), str(root)]
    completed = subprocess.run(command, input=json.dumps(CASES), capture_output=True, text=True)
    if completed.returncode: raise RuntimeError('JS extraction/run failed: '+completed.stderr)
    backends.append(json.loads(completed.stdout))
    for backend in backends:
        for item, result in zip(CASES, backend['results'], strict=True):
            result.update(source=item['source'], oracle=item['oracle'], failures=evaluate(item, result))
            result['status'] = 'FAIL' if result['failures'] else 'PASS'
        backend['failed'] = sum(bool(row['failures']) for row in backend['results'])
        backend['passed'] = len(CASES) - backend['failed']
    after = {name: hashlib.sha256((root/name).read_bytes()).hexdigest() for name in names}
    receipt = {'scope': 'FICTIONAL ABSTRACT MODEL ONLY; fixtures are not actual authority or proof', 'target': str(root), 'spec': SPEC, 'target_sha256': hashes, 'targets_unchanged_during_run': hashes == after, 'test_sha256': {str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in (Path(__file__), js_path)}, 'commands': [sys.argv, command], 'legacy_checks_executed': False, 'backends': backends, 'not_proved': ['genuine authority or actor/artifact binding', 'browser/DOM interaction', 'real recorder and validator reproduction', 'host enforcement', 'complete workflow coverage', 'formal review train clearance', 'Sound', 'native implementation permission']}
    args.output.write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps({'receipt': str(args.output), 'targets_unchanged': hashes == after, 'backends': [{key: backend[key] for key in ('backend', 'passed', 'failed')} for backend in backends]}))
    return int(any(backend['failed'] for backend in backends) or hashes != after)


if __name__ == '__main__':
    sys.exit(main())
