import json
from pathlib import Path
R=Path('/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work');D=R/'model-correction-candidate'
ns={'__file__':str(D/'check-planning-model.py')};exec((D/'check-planning-model.py').read_text().split('# Independently stated gate expectations')[0],ns)
m=ns['MODEL'];step=ns['step']
f={k:False for k in m['facts']};rows=[];s='SPECIFY'
def supply(*keys):
 for k in keys:f[k]=True
 rows.append({'supply':list(keys),'phase':s})
def act(e):
 global s,f
 old=s;s,f,msg=step(m,s,f,e);rows.append({'event':e,'before':old,'after':s,'message':msg})
supply('spec_package','model_validation');act('present_spec');supply('review_route');act('advance');supply('spec_review_pass');act('advance');supply('sound_client','spec_client');act('advance')
# Current authority request has a repeated error after clear checked correction.
supply('checked_correction','repeat_error');act('takeover');act('corrected')
# Restore prior specification proof only; current reproduction authority and fresh failure do not exist.
supply('model_validation','spec_review_pass','review_route');act('advance')
r={'scenario':'reachable REPRO_AUTH incident, checked solution, prerequisites that do not yet exist remain false','trace':rows,'final_facts':f}
(R/'recheck-model-r2-early-phase-results.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
