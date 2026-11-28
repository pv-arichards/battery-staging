"""Author checks for source-required takeover completion and a later repeat incident.
Pure abstract reducers only. Uses the frozen harness extraction; not independent review.
"""
import json
from pathlib import Path
import runpy
import subprocess

WORK = Path('/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work')
ROOT = WORK / 'model-correction-candidate'
H = runpy.run_path(str(WORK / 'regression-blind-protocol-20261111.py'))
MODEL = json.loads((ROOT / 'planning-model.json').read_text())
STEP, _ = H['load_python'](ROOT)
POSITIVE = {key: True for key in H['POSITIVE_FIXTURES']}
CASES = []


def event(name):
    return {'event': name}


def supply(**facts):
    return {'set': facts}


def path(phase):
    return H['nominal'](phase)


def add(name, actions, expected):
    CASES.append({'name': name, 'actions': actions, 'expected': expected})


def define_cases():
    incident = [supply(checked_correction=True, repeat_error=True)]
    solution = [event('takeover'), event('corrected')]
    for phase in ('REVIEW', 'SPEC_REVIEW'):
        target = 'REVIEW_HOLD' if phase == 'REVIEW' else 'SPECIFY'
        add('checked takeover returns affected path '+phase, path(phase)+incident+solution, target)
        continuation = [supply(**POSITIVE)]
        continuation += [event('present_spec')]+[event('advance')]*9 if target == 'SPECIFY' else [event('advance')]*3
        completed = path(phase)+incident+solution+continuation
        add('legitimate reviewed work continues '+phase, completed, 'IMPLEMENTATION_HOLD')
        second = completed+[event('changed'), supply(**POSITIVE), event('reconciled')]
        second += [event('present_spec')]+[event('advance')]*7
        add('new repeat incident blocks '+phase, second+incident+[event('advance')], 'REVIEW')
        add('new repeat incident takes over '+phase, second+incident+solution, 'REVIEW_HOLD')
        for interruption in ('compact', 'changed', 'hold'):
            recovery = [event(interruption)]
            if interruption == 'hold': recovery += [event('resume')]
            recovery += [supply(state_reconciled=True, authority_applicable=True), event('reconciled')]
            for started in (False, True):
                prefix = path(phase)+incident+([event('takeover')] if started else [event('advance')])
                add(f'pending path survives {interruption} {phase} started={started}', prefix+recovery+solution, target)


def execute_python(item):
    phase, facts, message = MODEL['initial'], {key: False for key in MODEL['facts']}, ''
    trace = [{'phase': phase, 'facts': dict(facts), 'message': message}]
    for action in item['actions']:
        if 'set' in action: facts.update(action['set'])
        else: phase, facts, message = STEP(MODEL, phase, facts, action['event'])
        trace.append({'phase': phase, 'facts': dict(facts), 'message': message})
    return trace


def main():
    define_cases()
    js = subprocess.run(['node', str(WORK/'regression-blind-reducer-js-20261111.cjs'), str(ROOT)], input=json.dumps(CASES), text=True, capture_output=True, check=True)
    javascript = json.loads(js.stdout)['results']
    rows = []
    for item, result in zip(CASES, javascript, strict=True):
        python = execute_python(item)
        assert python[-1]['phase'] == item['expected'], (item['name'], python[-1])
        assert result['trace'][-1]['phase'] == item['expected'], item['name']
        assert [(row['phase'],row['facts']) for row in python] == [(row['phase'],row['facts']) for row in result['trace']], item['name']
        rows.append({'name':item['name'],'expected':item['expected'],'result':'PASS','trace':python})
    receipt = {'scope':'AUTHOR ABSTRACT DIAGNOSTICS ONLY; fixtures, not genuine authority or independent review', 'source':'SPEC: confirmed takeover trigger, correction/resumption, current state/recovery; root second-incident control direction', 'results':rows, 'not_proved':['browser/DOM','genuine checked-solution identity or freshness','actor/artifact/version authority','host enforcement','formal review','Sound']}
    output = WORK/'candidate-author-diagnostics.json'
    output.write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({'result':'PASS','cases':len(rows),'same_phase_and_facts_on_both_reducers':True,'receipt':str(output)}))


if __name__ == '__main__':
    main()
