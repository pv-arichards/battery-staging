"""Abstract graph checks only. No Battery imports, tools, processes or network.
All facts are fictional fixtures. This does not test HTML JS or actual host behavior.
"""
import copy, hashlib, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
MODEL = json.loads((HERE / 'planning-model.json').read_text())

def copy_facts(facts):
    facts = dict(facts)
    if isinstance(facts.get('_workflow'), dict):
        facts['_workflow'] = dict(facts['_workflow'])
    return facts


def prepare_facts(model, state, facts):
    facts = copy_facts(facts)
    if '_workflow' not in facts and state in model['workflow']['ordinary_checkpoints']:
        facts['_workflow'] = dict(model['workflow']['initial'], checkpoint=state, return_phase=state)
    return facts


def has_context(model, facts):
    context = facts.get('_workflow')
    return isinstance(context, dict) and context.get('checkpoint') in model['workflow']['ordinary_checkpoints'] and context.get('return_phase') in model['workflow']['ordinary_checkpoints'] + ['CORRECT', 'TAKEOVER'] and context.get('review_context') in ('ordinary', 'checkpoint_correction') and isinstance(context.get('applicability_required'), bool)


def clear_evidence(model, facts):
    for key, meta in model['facts'].items():
        if meta['kind'] == 'evidence':
            facts[key] = False
    return facts


def remember_interruption(facts, state):
    if state not in ('HOLD', 'RECONSTRUCT', 'CANCELLED'):
        facts['_workflow']['return_phase'] = state


def move_to(model, state, facts, target):
    context = facts['_workflow']
    if target == 'RECONSTRUCT':
        remember_interruption(facts, state)
        context['applicability_required'] = True
    elif target in model['workflow']['ordinary_checkpoints']:
        if context['review_context'] == 'ordinary':
            context['checkpoint'] = target
        context['return_phase'] = target
    else:
        context['return_phase'] = target
    return target


def global_step(model, state, facts, event):
    edge = model['global_events'][event]
    if state == 'CANCELLED' and event not in ('cancel', 'report'):
        return state, facts, 'cancelled; explicit restart required; report remains available'
    if event == 'report':
        return state, facts, 'reported' if has_context(model, facts) else 'reported: missing recovery context'
    if has_context(model, facts):
        remember_interruption(facts, state)
        if edge['to'] in ('RECONSTRUCT', 'CANCELLED'):
            facts['_workflow']['applicability_required'] = True
    if edge.get('invalidate_evidence'):
        clear_evidence(model, facts)
    for key in edge.get('reset_scoped_decisions', []):
        facts[key] = False
    return edge['to'] or state, facts, event


def applicability_missing(facts, event):
    return event in ('advance', 'present_spec', 'corrected') and facts['_workflow']['applicability_required'] and not facts.get('authority_applicable')


def set_fictional_fact(model, state, facts, key, value):
    if key not in model['facts'] or model['facts'][key].get('editable') is False:
        return state, copy_facts(facts), 'rejected: derived or unknown field'
    facts = prepare_facts(model, state, facts)
    facts[key] = value
    if not value:
        for dependent in model.get('dependent_evidence', {}).get(key, []):
            facts[dependent] = False
        conditional = model['conditional_dependencies'].get(key)
        if conditional and has_context(model, facts) and facts['_workflow'][conditional['workflow_flag']]:
            for dependent in conditional['invalidate']:
                facts[dependent] = False
    if takeover_required(model, facts):
        record_takeover(model, state, facts)
    return state, facts, 'fictional input updated'


def advance_step(model, state, facts, event):
    edges = [edge for edge in model['edges'] if edge['from'] == state and edge['event'] == event]
    if not edges:
        return state, facts, 'no transition'
    edge = edges[0]
    if state == 'RECONSTRUCT':
        facts['_workflow']['applicability_required'] = True
    if edge.get('deny_when_all') and all(facts.get(key, False) for key in edge['deny_when_all']):
        return state, facts, 'mandatory takeover; worker correction blocked'
    required = list(edge['requires'])
    if event in ('advance', 'present_spec'):
        required += model.get('phase_requires', {}).get(state, [])
    if applicability_missing(facts, event):
        required.append('authority_applicable')
    missing = [key for key in dict.fromkeys(required) if not facts.get(key, False)]
    if not missing:
        if edge.get('invalidate_evidence'):
            facts = clear_evidence(model, facts)
        for key in edge.get('invalidate', []):
            facts[key] = False
    if missing:
        return state, facts, 'missing: ' + ', '.join(missing)
    if state == 'RECONSTRUCT' and event == 'reconciled':
        target = 'TAKEOVER' if takeover_required(model, facts) else facts['_workflow']['return_phase']
        facts['_workflow']['return_phase'] = target
        return target, facts, 'reconstructed current work; retained obligations'
    return move_to(model, state, facts, edge['to']), facts, 'advanced'


def takeover_required(model, facts):
    trigger = model.get('takeover_trigger', [])
    return facts.get('takeover_pending', False) or (bool(trigger) and all(facts.get(key, False) for key in trigger))


def record_takeover(model, state, facts):
    if not facts.get('takeover_pending'):
        facts['review_pass'] = False
        if has_context(model, facts):
            facts['takeover_specification'] = facts['_workflow']['checkpoint'] in model['workflow']['checkpoint_groups']['specification']
    facts['takeover_pending'] = True
    facts['repeat_recorded'] = True


def takeover_step(model, state, facts, event):
    if event != 'takeover':
        return state, facts, 'mandatory takeover; worker correction blocked'
    for key in model['takeover_invalidate']:
        facts[key] = False
    facts['_workflow']['return_phase'] = 'TAKEOVER'
    return 'TAKEOVER', facts, 'takeover'


def complete_takeover(model, facts):
    edge = next(edge for edge in model['edges'] if edge['from']=='TAKEOVER' and edge['event']=='corrected')
    checkpoint = facts['_workflow']['checkpoint']
    context = facts['_workflow']
    context['review_context'] = 'checkpoint_correction' if checkpoint in model['workflow']['checkpoint_groups']['checkpoint_correction'] else 'ordinary'
    target = 'SPECIFY' if checkpoint in model['workflow']['checkpoint_groups']['specification'] else 'REVIEW_HOLD'
    facts.update(edge['set'])
    for key in edge['invalidate']:
        facts[key] = False
    move_to(model, 'TAKEOVER', facts, target)
    return target, facts, 'checked takeover solution; independent re-review required'


def contextual_step(model, state, facts, event):
    edge = model['contextual_review'].get(state, {}).get(event)
    if not edge:
        return state, facts, 'held: incomplete-work correction requires its independent re-review'
    required = list(edge['requires'])
    if applicability_missing(facts, event):
        required.append('authority_applicable')
    missing = [key for key in required if not facts.get(key)]
    if missing:
        return state, facts, 'missing: ' + ', '.join(missing)
    context = facts['_workflow']
    if edge.get('return_checkpoint'):
        target = context['checkpoint']
        context['review_context'] = 'ordinary'
        facts['review_pass'] = False
    else:
        target = edge['to']
        if event in ('correct', 'corrected'):
            for key in model['takeover_invalidate']:
                facts[key] = False
    return move_to(model, state, facts, target), facts, 'correction review; no downstream proof created'


def step(model, state, facts, event):
    facts = prepare_facts(model, state, facts)
    if takeover_required(model, facts):
        record_takeover(model, state, facts)
    if event in model['global_events']:
        return global_step(model, state, facts, event)
    if state == 'CANCELLED' and event != 'restart':
        return state, facts, 'cancelled; explicit restart required; report remains available'
    if not has_context(model, facts):
        return state, facts, 'held: missing recovery context'
    if event in ('resume', 'restart', 'reconciled'):
        return advance_step(model, state, facts, event)
    if state == 'TAKEOVER' and event == 'corrected' and facts.get('checked_correction'):
        if applicability_missing(facts, event):
            return state, facts, 'missing: authority_applicable'
        return complete_takeover(model, facts)
    if takeover_required(model, facts):
        return takeover_step(model, state, facts, event)
    if facts['_workflow']['review_context'] == 'checkpoint_correction':
        return contextual_step(model, state, facts, event)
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


def fixture_context(state):
    # Explicit fixture origins only; production/reducer code never guesses these.
    checkpoint = 'REVIEW' if state in ('CORRECT', 'TAKEOVER') else 'SPECIFY'
    return dict(MODEL['workflow']['initial'], checkpoint=checkpoint, return_phase=state if state in ('CORRECT', 'TAKEOVER') else checkpoint, applicability_required=state in ('RECONSTRUCT', 'CANCELLED'))


def enforce_expectations(model):
    all_true = valid_facts(model)
    for (state,event), guards in EXPECTED.items():
        for missing in guards:
            facts = dict(all_true)
            if state not in model['workflow']['ordinary_checkpoints']:
                facts['_workflow'] = fixture_context(state)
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
        if state not in MODEL['workflow']['ordinary_checkpoints']:
            facts['_workflow'] = fixture_context(state)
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
        restored, invalidated, _ = step(MODEL,state,facts,'reconciled')
        assert restored == 'REVIEW'
        assert step(MODEL,restored,invalidated,'advance')[0] == 'REVIEW'
check('compaction/change retains client decisions, invalidates evidence and requires reconstruction',resume_invalidates)

def review_again_after_correction(model=MODEL):
    facts=valid_facts(model)
    facts.update(checked_correction=True, repeat_error=True)
    for state in ('CORRECT','TAKEOVER'):
        facts['_workflow'] = fixture_context(state)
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
