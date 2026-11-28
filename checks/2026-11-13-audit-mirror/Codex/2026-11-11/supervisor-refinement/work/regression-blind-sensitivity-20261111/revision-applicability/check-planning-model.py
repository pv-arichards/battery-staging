"""Abstract graph checks only. No Battery imports, tools, processes or network.
All facts are fictional fixtures. This does not test HTML JS or actual host behavior.
"""
import copy, hashlib, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
MODEL = json.loads((HERE / 'planning-model.json').read_text())

def clear_evidence(model, facts):
    return {key: False if model['facts'][key]['kind']=='evidence' else value for key,value in facts.items()}

def global_step(model, state, facts, event):
    edge = model['global_events'][event]
    if state == 'CANCELLED' and event not in ('cancel', 'report', 'hold'):
        return state, facts, 'cancelled; explicit restart required'
    if state == 'CANCELLED' and event == 'hold':
        return state, facts, 'cancelled; report remains available'
    if edge.get('invalidate_evidence'):
        facts = clear_evidence(model, facts)
    for key in edge.get('reset_scoped_decisions', []):
        facts[key] = False
    return edge['to'] or state, facts, 'reported' if event == 'report' else event


def advance_step(model, state, facts, event):
    edges = [edge for edge in model['edges'] if edge['from'] == state and edge['event'] == event]
    if not edges:
        return state, facts, 'no transition'
    edge = edges[0]
    if edge.get('deny_when_all') and all(facts.get(key, False) for key in edge['deny_when_all']):
        return state, facts, 'mandatory takeover; worker correction blocked'
    required = list(edge['requires'])
    if event in ('advance', 'present_spec'):
        required += model.get('phase_requires', {}).get(state, [])
    missing = [key for key in dict.fromkeys(required) if not facts.get(key, False)]
    if not missing:
        if edge.get('invalidate_evidence'):
            facts = clear_evidence(model, facts)
        for key in edge.get('invalidate', []):
            facts[key] = False
    return (state if missing else edge['to']), facts, ('missing: ' + ', '.join(missing) if missing else 'advanced')


def takeover_required(model, facts):
    trigger = model.get('takeover_trigger', [])
    return facts.get('takeover_pending', False) or (bool(trigger) and all(facts.get(key, False) for key in trigger))


def record_takeover(model, state, facts):
    if not facts.get('takeover_pending'):
        facts['takeover_specification'] = model['takeover_sources'][state]
    facts['takeover_pending'] = True
    facts['repeat_recorded'] = True


def takeover_step(model, state, facts, event):
    if event != 'takeover':
        return state, facts, 'mandatory takeover; worker correction blocked'
    for key in model['takeover_invalidate']:
        facts[key] = False
    return 'TAKEOVER', facts, 'takeover'


def complete_takeover(model, facts):
    edge = next(edge for edge in model['edges'] if edge['from']=='TAKEOVER' and edge['event']=='corrected')
    destination = edge['to_by_fact']
    target = destination['true' if facts.get(destination['fact']) else 'false']
    facts.update(edge['set'])
    for key in edge['invalidate']:
        facts[key] = False
    return target, facts, 'checked takeover solution; independent re-review required'


def step(model, state, facts, event):
    facts = dict(facts)
    if state in model.get('takeover_sources', {}) and takeover_required(model, facts):
        record_takeover(model, state, facts)
    if event in model['global_events']:
        return global_step(model, state, facts, event)
    if state in model.get('takeover_sources', {}) and takeover_required(model, facts):
        return takeover_step(model, state, facts, event)
    if state == 'TAKEOVER' and event == 'corrected' and facts.get('checked_correction'):
        return complete_takeover(model, facts)
    return advance_step(model, state, facts, event)

# Independently stated gate expectations drawn from named SPEC criteria, not generated from edges.
EXPECTED = {
    ('SPECIFY','present_spec'): {'spec_package','model_validation'},
    ('SPEC_REVIEW_HOLD','advance'): {'review_route'},
    ('SPEC_REVIEW','advance'): {'review_route','spec_review_pass'},
    ('CLIENT_SPEC','advance'): {'sound_client','spec_client'},
    ('REPRO_AUTH','advance'): {'sound_client','repro_authority'},
    ('REPRODUCE','advance'): {'sound_client','repro_authority','real_chain','fresh_failure'},
    ('DRAFT_PLAN','advance'): {'separate_authors','expected_checked'},
    ('REVIEW_HOLD','advance'): {'review_route'},
    ('REVIEW','advance'): {'review_route','review_pass'},
    ('CLIENT_PLAN','advance'): {'plan_client'},
    ('CORRECT','takeover'): {'checked_correction','repeat_error'},
    ('CANCELLED','restart'): {'restart_client'},
    ('RECONSTRUCT','reconciled'): {'state_reconciled','authority_applicable'},
}

def valid_facts(model=MODEL):
    # A valid nominal path has no unresolved repeat incident (SPEC takeover trigger).
    return {key: meta['kind'] != 'history' for key, meta in model['facts'].items()}


def enforce_expectations(model):
    all_true = valid_facts(model)
    for (state,event), guards in EXPECTED.items():
        for missing in guards:
            facts = dict(all_true)
            if event == 'takeover':
                facts.update(checked_correction=True, repeat_error=True)
            facts[missing] = False
            after, _, message = step(model,state,facts,event)
            assert after == state, f'{state}/{event} crossed absent {missing}'
            assert message.startswith('missing: ') and missing in message, f'{state}/{event} wrong hold reason for {missing}: {message}'

results=[]
def check(name, body):
    body(); results.append({'case':name,'result':'PASS'})

check('each independent required gate blocks when absent',lambda:enforce_expectations(MODEL))

def empty_facts_block():
    facts={key:False for key in MODEL['facts']}
    for edge in MODEL['edges']:
        if edge['requires']:
            assert step(MODEL,edge['from'],facts,edge['event'])[0] == edge['from']
check('all missing-evidence guarded transitions remain held',empty_facts_block)

def valid_fixture_path():
    # Fictional complete prerequisites with no unresolved repeated-error incident.
    facts=valid_facts()
    state='SPECIFY'
    for event in ['present_spec'] + ['advance'] * 9:
        state, facts, _=step(MODEL,state,facts,event)
    assert state=='IMPLEMENTATION_HOLD', state
    assert step(MODEL,state,facts,'advance')[0]=='IMPLEMENTATION_HOLD'
check('fictional complete path reaches implementation hold only',valid_fixture_path)

def cancellation_and_reporting():
    states={MODEL['initial']} | {e['from'] for e in MODEL['edges']} | {e['to'] for e in MODEL['edges']}
    for state in states:
        facts={key:True for key in MODEL['facts']}
        after,facts,_=step(MODEL,state,facts,'cancel')
        assert after=='CANCELLED'
        assert all(facts[k] for k,v in MODEL['facts'].items() if v['kind']=='client_decision' and k!='restart_client')
        assert facts['restart_client'] is False
        assert not any(facts[k] for k,v in MODEL['facts'].items() if v['kind']=='evidence')
        facts['restart_client']=False
        for event in ('advance','resume','compact','changed','reconciled','hold','report'):
            held,_,message=step(MODEL,after,facts,event)
            assert held=='CANCELLED'
            if event=='report': assert message=='reported'
        assert step(MODEL,after,facts,'restart')[0]=='CANCELLED'
        facts['restart_client']=True
        assert step(MODEL,after,facts,'restart')[0]=='RECONSTRUCT'
check('cancellation sticky; reporting and explicit restart retained',cancellation_and_reporting)

def resume_invalidates():
    facts=valid_facts()
    for event in ('compact','changed'):
        state,facts,_=step(MODEL,'REVIEW',facts,event)
        assert state=='RECONSTRUCT'
        assert all(facts[k] for k,v in MODEL['facts'].items() if v['kind']=='client_decision')
        assert not any(facts[k] for k,v in MODEL['facts'].items() if v['kind']=='evidence')
        assert step(MODEL,state,facts,'reconciled')[0]=='RECONSTRUCT'
        facts['state_reconciled']=True
        assert step(MODEL,state,facts,'reconciled')[0]=='RECONSTRUCT'
        facts['authority_applicable']=True
        assert step(MODEL,state,facts,'reconciled')[0]=='SPECIFY'
check('compaction/change retains client decisions, invalidates evidence and requires reconstruction',resume_invalidates)

def review_again_after_correction(model=MODEL):
    facts=valid_facts(model)
    facts.update(checked_correction=True, repeat_error=True)
    for state in ('CORRECT','TAKEOVER'):
        if state=='CORRECT':
            assert step(model,state,facts,'corrected')[0]=='CORRECT'
            assert step(model,state,facts,'takeover')[0]=='TAKEOVER'
            facts['repeat_error']=False
        after,cleared,_=step(model,state,facts,'corrected')
        assert after=='REVIEW_HOLD'
        assert not cleared['review_pass'] and not cleared['spec_review_pass']
check('correction and takeover return through review hold',review_again_after_correction)

def mutation_detected():
    for source,event,guard in [('REPRODUCE','advance','real_chain'),('SPEC_REVIEW','advance','spec_review_pass')]:
        mutant=copy.deepcopy(MODEL)
        edge=next(e for e in mutant['edges'] if e['from']==source and e['event']==event)
        edge['requires'].remove(guard)
        try:
            enforce_expectations(mutant)
        except AssertionError as exc:
            assert ('absent '+guard) in str(exc)
        else:
            raise AssertionError('missing '+guard+' protection survived')
    mutant=copy.deepcopy(MODEL)
    # Withdraw the shared trigger now responsible for the same mandatory stop.
    mutant.pop('takeover_trigger')
    try:
        review_again_after_correction(mutant)
    except AssertionError:
        return
    raise AssertionError('takeover bypass survived')
check('omitted real-chain/spec-review/takeover guards are each detected',mutation_detected)

print(json.dumps({'scope':'ABSTRACT MODEL ONLY; all approvals/evidence fictional',
 'model_sha256':hashlib.sha256((HERE/'planning-model.json').read_bytes()).hexdigest(),
 'results':results,'not_proved':['HTML browser behavior','real recorder/validator failure','host enforcement','formal review','Sound','implementation authority','genuine authority bound to artifact versions; applicability remains a fictional evidence field']},indent=2))
