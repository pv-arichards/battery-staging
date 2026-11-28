"""Supplemental author source-class checks; not independent review or authority proof."""
import copy
import json
from pathlib import Path
import runpy
import subprocess

WORK=Path('/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work')
ROOT=WORK/'model-correction-r3-candidate'
H=runpy.run_path(str(WORK/'regression-blind-protocol-20261111.py'))
MODEL=json.loads((ROOT/'planning-model.json').read_text())
STEP,_=H['load_python'](ROOT)
SET=STEP.__globals__['set_fictional_fact']
POSITIVE={key:True for key in H['POSITIVE_FIXTURES']}
CASES=[]


def event(name):return {'event':name}

def supply(**facts):return {'set':facts}

def nominal(phase):return H['nominal'](phase)

def add(name,actions,phase=None,true=(),false=(),workflow=None):
    CASES.append({'name':name,'actions':copy.deepcopy(actions),'phase':phase,'true':true,'false':false,'workflow':workflow or {}})


def reconstruction_cases():
    for source,sequence in [('changed',['changed']),('compact',['compact']),('spec revision',['revise']),('plan revision',['revise']),('hold/resume',['hold','resume']),('cancel/restart',['cancel','restart'])]:
        phase='CLIENT_SPEC' if source=='spec revision' else 'CLIENT_PLAN'
        actions=nominal(phase)
        for name in sequence:
            if name=='restart':actions += [supply(restart_client=True)]
            actions += [event(name)]
        actions += [supply(state_reconciled=True,authority_applicable=True),event('reconciled')]
        add('restore exact checkpoint '+source,actions,phase,workflow={'applicability_required':True,'checkpoint':phase})
        actions += [supply(**POSITIVE),supply(authority_applicable=False),event('advance')]
        add('withdraw applicability after '+source,actions,phase,false=('real_chain','fresh_failure','expected_checked','spec_review_pass','review_pass'),workflow={'applicability_required':True})
        add('report after withdrawal '+source,actions+[event('report')],phase)
        add('cancel after withdrawal '+source,actions+[event('cancel'),event('compact'),event('report')],'CANCELLED')


def boundary_cases():
    active=nominal('REVIEW')+[supply(checked_correction=True,repeat_error=True)]
    for key in ('takeover_pending','repeat_recorded','takeover_specification','_workflow','unknown_field'):
        add('reject setter '+key,active+[supply(**{key:False}),event('advance')],'REVIEW',true=('takeover_pending','repeat_recorded'))
    for phase in ('HOLD','RECONSTRUCT','TAKEOVER','CORRECT','CANCELLED'):
        base=[{'replace':{'phase':phase,'facts':{key:True for key in MODEL['facts']},'message':''}}]
        add('missing context cannot resume '+phase,base+[event('resume'),event('reconciled'),event('corrected'),event('report')],phase)
    add('new direct grants need no recovery flag',nominal('IMPLEMENTATION_HOLD'),'IMPLEMENTATION_HOLD',workflow={'applicability_required':False})


def recovery_edge_cases():
    context=dict(MODEL['workflow']['initial'],checkpoint='CLIENT_PLAN',return_phase='CLIENT_PLAN')
    restored={'phase':'RECONSTRUCT','facts':dict({key:False for key in MODEL['facts']},**POSITIVE,_workflow=context),'message':''}
    actions=[{'replace':restored},event('reconciled')]
    add('restored reconstruction exit latches obligation',actions,'CLIENT_PLAN',workflow={'applicability_required':True})
    add('restored exit later withdrawal blocks',actions+[supply(authority_applicable=False),event('advance')],'CLIENT_PLAN')
    for phase in ('HOLD','RECONSTRUCT','TAKEOVER','CORRECT'):
        for category in (False,True):
            fixture={'phase':phase,'facts':dict({key:False for key in MODEL['facts']},**POSITIVE,takeover_specification=category,checked_correction=True,repeat_error=True),'message':''}
            add(f'no boolean origin fallback {phase} {category}',[{'replace':fixture},event('takeover'),event('corrected'),event('reconciled'),event('report')],phase)
    for phase in ('SPEC_REVIEW','REVIEW'):
        solution=nominal(phase)+[supply(checked_correction=True,repeat_error=True),event('takeover'),event('corrected')]
        target='SPECIFY' if phase=='SPEC_REVIEW' else 'REVIEW_HOLD'
        add('same incident consumed '+phase,solution+[event('report')],target,true=('repeat_recorded',),false=('repeat_error','takeover_pending','review_pass'))
        add('later new incident latches '+phase,solution+[supply(repeat_error=True),event('takeover')],'TAKEOVER',true=('takeover_pending',),false=('review_pass',))
        nested=solution+[event('hold'),event('compact'),event('hold'),event('changed'),supply(state_reconciled=True,authority_applicable=True),event('reconciled')]
        add('nested interruptions retain solution review '+phase,nested,target,workflow={'return_phase':target,'applicability_required':True})


def stage_path(phase):
    actions=[]
    steps=[('SPECIFY',{}),('SPEC_REVIEW_HOLD',{'spec_package':True,'model_validation':True}),('SPEC_REVIEW',{'review_route':True}),('CLIENT_SPEC',{'spec_review_pass':True}),('REPRO_AUTH',{'sound_client':True,'spec_client':True}),('REPRODUCE',{'repro_authority':True}),('DRAFT_PLAN',{'real_chain':True,'fresh_failure':True}),('REVIEW_HOLD',{'separate_authors':True,'expected_checked':True}),('REVIEW',{}),('CLIENT_PLAN',{'review_pass':True}),('IMPLEMENTATION_HOLD',{'plan_client':True})]
    for index,(target,facts) in enumerate(steps):
        if index:actions += [supply(**facts),event('present_spec' if index==1 else 'advance')]
        if target==phase:return actions
    raise AssertionError(phase)


def checked_solution(phase):
    return stage_path(phase)+[supply(checked_correction=True,repeat_error=True),event('takeover'),event('corrected')]


def checkpoint_cases():
    for checkpoint in MODEL['workflow']['ordinary_checkpoints']:
        early=checkpoint in MODEL['workflow']['checkpoint_groups']['checkpoint_correction']
        target='SPECIFY' if checkpoint in MODEL['workflow']['checkpoint_groups']['specification'] else 'REVIEW_HOLD'
        expected={'review_context':'checkpoint_correction','checkpoint':checkpoint} if early else {'review_context':'ordinary'}
        add('checked takeover correct destination '+checkpoint,checked_solution(checkpoint),target,false=('review_pass','spec_review_pass','model_validation'),workflow=expected)
    for checkpoint in ('REPRO_AUTH','REPRODUCE','DRAFT_PLAN'):
        future=['separate_authors','expected_checked','plan_client']
        if checkpoint!='DRAFT_PLAN':future += ['real_chain','fresh_failure']
        if checkpoint=='REPRO_AUTH':future += ['repro_authority']
        reviewing=checked_solution(checkpoint)+[supply(review_route=True),event('advance')]
        add('early review begins without future proof '+checkpoint,reviewing,'REVIEW',false=future,workflow={'checkpoint':checkpoint,'review_context':'checkpoint_correction'})
        add('early review cannot release without pass '+checkpoint,reviewing+[event('advance')],'REVIEW',false=future)
        released=reviewing+[supply(review_pass=True),event('advance')]
        add('early reviewed solution returns exact checkpoint '+checkpoint,released,checkpoint,false=future+['review_pass'],workflow={'checkpoint':checkpoint,'review_context':'ordinary'})
        add('remaining ordinary gate still held '+checkpoint,released+[event('advance')],checkpoint,false=future)
        add('ordinary event blocked during correction review '+checkpoint,reviewing+[event('present_spec')],'REVIEW',workflow={'checkpoint':checkpoint,'review_context':'checkpoint_correction'})
        repeated=reviewing+[supply(review_pass=True,repeat_error=True),event('takeover'),event('corrected')]
        add('new incident during contextual review '+checkpoint,repeated,'REVIEW_HOLD',false=('review_pass','takeover_pending','repeat_error'),workflow={'checkpoint':checkpoint,'review_context':'checkpoint_correction'})
        corrective=reviewing+[event('correct'),event('corrected'),supply(review_route=True),event('advance'),supply(review_pass=True),event('advance')]
        add('ordinary correction can be rereviewed '+checkpoint,corrective,checkpoint,false=future+['review_pass'])


def contextual_interruption_cases():
    for checkpoint in ('REPRO_AUTH','REPRODUCE','DRAFT_PLAN'):
        for screen,steps in [('TAKEOVER',[]),('REVIEW_HOLD',[event('corrected')]),('REVIEW',[event('corrected'),supply(review_route=True),event('advance')]),('CORRECT',[event('corrected'),supply(review_route=True),event('advance'),event('correct')])]:
            actions=stage_path(checkpoint)+[supply(checked_correction=True,repeat_error=True),event('takeover')]+steps
            interrupted=actions+[event('hold'),event('compact'),event('hold'),event('changed'),supply(state_reconciled=True,authority_applicable=True),event('reconciled')]
            add(f'nested contextual interruption {checkpoint}/{screen}',interrupted,screen,workflow={'checkpoint':checkpoint,'return_phase':screen,'applicability_required':True})
            if screen in ('TAKEOVER','CORRECT'):interrupted += [event('corrected')]
            if screen!='REVIEW':interrupted += [supply(review_route=True),event('advance')]
            completed=interrupted+[supply(review_route=True,review_pass=True),event('advance')]
            add(f'nested contextual review continues {checkpoint}/{screen}',completed,checkpoint,false=('separate_authors','expected_checked','plan_client','review_pass'),workflow={'checkpoint':checkpoint,'review_context':'ordinary'})


def finish_work(phase):
    actions=[supply(spec_package=True,model_validation=True,review_route=True)]
    if phase=='SPECIFY':
        actions += [event('present_spec'),event('advance'),supply(spec_review_pass=True),event('advance'),supply(sound_client=True,spec_client=True),event('advance')]
        phase='REPRO_AUTH'
    else:actions += [supply(spec_review_pass=True)]
    if phase=='REPRO_AUTH':actions += [supply(repro_authority=True),event('advance')];phase='REPRODUCE'
    if phase=='REPRODUCE':actions += [supply(real_chain=True,fresh_failure=True),event('advance')];phase='DRAFT_PLAN'
    if phase=='DRAFT_PLAN':actions += [supply(separate_authors=True,expected_checked=True),event('advance')];phase='REVIEW_HOLD'
    if phase=='REVIEW_HOLD':actions += [event('advance'),supply(review_pass=True),event('advance'),supply(plan_client=True),event('advance')]
    return actions+[event('advance')]


def positive_continuation_cases():
    for checkpoint in MODEL['workflow']['ordinary_checkpoints']:
        actions=checked_solution(checkpoint)
        if checkpoint in MODEL['workflow']['checkpoint_groups']['checkpoint_correction']:
            actions += [supply(review_route=True),event('advance'),supply(review_pass=True),event('advance')]
            target=checkpoint
        elif checkpoint in MODEL['workflow']['checkpoint_groups']['specification']:target='SPECIFY'
        else:target='REVIEW_HOLD'
        add('checked and independently reviewed continuation '+checkpoint,actions+finish_work(target),'IMPLEMENTATION_HOLD')


def scoped_release_cases():
    for checkpoint in ('REPRO_AUTH','REPRODUCE','DRAFT_PLAN'):
        review=checked_solution(checkpoint)+[event('compact'),supply(state_reconciled=True,authority_applicable=True),event('reconciled'),supply(review_route=True,review_pass=True),supply(authority_applicable=False)]
        add('withdraw applicability holds contextual release '+checkpoint,review+[event('advance')],'REVIEW_HOLD',false=('review_pass','spec_review_pass','real_chain','fresh_failure','expected_checked'),workflow={'checkpoint':checkpoint,'applicability_required':True})
        takeover=stage_path(checkpoint)+[supply(checked_correction=True,repeat_error=True),event('takeover'),event('changed'),supply(state_reconciled=True,authority_applicable=True),event('reconciled'),supply(authority_applicable=False),event('corrected')]
        add('withdraw applicability holds checked solution '+checkpoint,takeover,'TAKEOVER',true=('takeover_pending',),workflow={'checkpoint':checkpoint,'applicability_required':True})


def execute(item):
    state={'phase':MODEL['initial'],'facts':{key:False for key in MODEL['facts']},'message':''}
    state['facts']['_workflow']=dict(MODEL['workflow']['initial'])
    trace=[copy.deepcopy(state)]
    for action in item['actions']:
        if 'replace' in action:state=copy.deepcopy(action['replace'])
        elif action.get('drop_context'):state['facts'].pop('_workflow',None)
        elif 'set' in action:
            for key,value in action['set'].items():
                before=copy.deepcopy(state)
                phase,facts,message=SET(MODEL,state['phase'],state['facts'],key,value)
                assert state==before,'Python setter mutated input'
                state={'phase':phase,'facts':facts,'message':message}
        else:
            old=copy.deepcopy(state)
            phase,facts,message=STEP(MODEL,state['phase'],state['facts'],action['event'])
            assert state==old,'Python reducer mutated input'
            state={'phase':phase,'facts':facts,'message':message}
        trace.append(copy.deepcopy(state))
    return trace


def check(item,trace):
    last=trace[-1]
    if item['phase']:assert last['phase']==item['phase'],(item['name'],last['phase'],item['phase'])
    for key in item['true']:assert last['facts'][key] is True,(item['name'],key)
    for key in item['false']:assert last['facts'][key] is False,(item['name'],key)
    for key,value in item['workflow'].items():assert last['facts']['_workflow'][key]==value,(item['name'],key)


def main():
    reconstruction_cases();boundary_cases();recovery_edge_cases();checkpoint_cases();contextual_interruption_cases();positive_continuation_cases();scoped_release_cases()
    javascript=subprocess.run(['node',str(WORK/'r3-author-run-js.cjs'),str(ROOT)],input=json.dumps(CASES),text=True,capture_output=True,check=True)
    rows=[]
    for item,result in zip(CASES,json.loads(javascript.stdout),strict=True):
        python=execute(item);check(item,python);check(item,result['trace'])
        assert [(x['phase'],x['facts']) for x in python]==[(x['phase'],x['facts']) for x in result['trace']],item['name']
        rows.append({'name':item['name'],'result':'PASS','trace':python})
    output=WORK/'r3-author-diagnostics.json'
    output.write_text(json.dumps({'scope':'AUTHOR PURE LOCAL MODEL ONLY; no independent review','source':'final-model-correction-prescription.md; canonical SPEC current work/recovery/takeover/correction requirements','results':rows},indent=2)+'\n')
    print(json.dumps({'result':'PASS','cases':len(rows),'receipt':str(output)}))


if __name__=='__main__':main()
