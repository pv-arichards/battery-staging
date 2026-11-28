import json
from pathlib import Path
R=Path('/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work');D=R/'model-correction-candidate'
ns={'__file__':str(D/'check-planning-model.py')};exec((D/'check-planning-model.py').read_text().split('# Independently stated gate expectations')[0],ns)
m=ns['MODEL'];step=ns['step'];f={k:False for k in m['facts']};s='SPECIFY';rows=[]
def supply(*keys):
 for k in keys:f[k]=True
 rows.append({'supply':list(keys),'phase':s})
def act(e):
 global s,f
 old=s;s,f,msg=step(m,s,f,e);rows.append({'event':e,'before':old,'after':s,'message':msg,'takeover_pending':f['takeover_pending'],'takeover_specification':f['takeover_specification']})
act('changed');supply('state_reconciled','authority_applicable');act('reconciled')
supply('spec_package','model_validation');act('present_spec');supply('review_route');act('advance');supply('spec_review_pass');act('advance');supply('sound_client','spec_client');act('advance');supply('repro_authority');act('advance');supply('real_chain','fresh_failure');act('advance')
assert s=='DRAFT_PLAN'
supply('checked_correction');act('hold');supply('repeat_error');act('report');act('takeover');act('resume');act('reconciled');act('takeover');act('corrected')
assert s=='SPECIFY' and f['takeover_specification'] and not f['separate_authors'] and not f['expected_checked'] and not f['plan_client']
(R/'recheck-model-r2-held-origin-results.json').write_text(json.dumps({'scenario':'reachable DRAFT_PLAN with only earlier required facts; repeat observation arrives while held','trace':rows,'final_facts':f},indent=2)+'\n')
print(json.dumps(rows[-9:],indent=2))
