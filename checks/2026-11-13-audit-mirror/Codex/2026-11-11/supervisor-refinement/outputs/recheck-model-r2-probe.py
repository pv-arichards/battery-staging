from pathlib import Path
import hashlib,json
ROOT=Path('/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work')
D=ROOT/'model-correction-candidate'
ns={'__file__':str(D/'check-planning-model.py')}
exec((D/'check-planning-model.py').read_text().split('# Independently stated gate expectations')[0],ns)
m=ns['MODEL']; step=ns['step']
base={k:v['kind']!='history' for k,v in m['facts'].items()}
def trace(name,state,facts,events):
 out=[]
 for e in events:
  before=state;state,facts,msg=step(m,state,facts,e)
  out.append({'event':e,'before':before,'after':state,'message':msg,'takeover_pending':facts['takeover_pending'],'takeover_specification':facts['takeover_specification'],'authority_applicable':facts['authority_applicable']})
 return {'name':name,'trace':out,'final_state':state,'facts':facts}
r=[]
f=dict(base);f['authority_applicable']=False
r.append(trace('missing current canonical decision applicability', 'CLIENT_SPEC',f,['advance']))
f=dict(base);f.update(checked_correction=True,repeat_error=True)
r.append(trace('plan incident compact then takeover', 'DRAFT_PLAN',f,['compact','reconciled']))
# Pending takeover exists but reconstruction facts must be restored after compaction.
f=dict(base);f.update(checked_correction=True,repeat_error=True)
s,f,_=step(m,'DRAFT_PLAN',f,'compact');f.update(state_reconciled=True,authority_applicable=True)
r.append(trace('retained plan incident reconstructed then takeover',s,f,['reconciled','takeover','corrected']))
f=dict(base);f['checked_correction']=True
s,f,_=step(m,'DRAFT_PLAN',f,'hold');f['repeat_error']=True
r.append(trace('plan repeat reported during hold then resumed',s,f,['report','resume','reconciled','takeover','corrected']))
f=dict(base);f.update(checked_correction=True,repeat_error=True)
r.append(trace('spec takeover legitimate completion', 'SPEC_REVIEW',f,['takeover','corrected']))
f=dict(base);f.update(checked_correction=True,repeat_error=True)
r.append(trace('plan takeover legitimate completion', 'REVIEW',f,['takeover','corrected']))
f=dict(base);f.update(checked_correction=True,repeat_error=True)
s,f,_=step(m,'REVIEW',f,'takeover');s,f,_=step(m,s,f,'corrected');f.update(base);f.update(checked_correction=True,repeat_error=True)
r.append(trace('new later incident after completed takeover','REVIEW',f,['advance','takeover']))
# Every declared prerequisite is removed independently from every later ordinary advance.
removals=[]
for state,keys in m['phase_requires'].items():
 event='advance'
 if not any(e['from']==state and e['event']==event for e in m['edges']):continue
 for key in keys:
  f=dict(base);f[key]=False;after,_,msg=step(m,state,f,event)
  if after!=state:removals.append({'state':state,'missing':key,'after':after})
r.append({'name':'declared prerequisite removals','unexpected_advancement':removals})
# Global report/cancel after confirmed incident for all phases.
controls=[]
for state in m['takeover_sources']:
 f=dict(base);f.update(checked_correction=True,repeat_error=True)
 s,f,msg=step(m,state,f,'report'); c,cf,cm=step(m,s,f,'cancel')
 controls.append({'start':state,'report_phase':s,'report_message':msg,'cancel_phase':c,'pending_retained':cf['takeover_pending']})
r.append({'name':'report and cancellation controls','states':controls})
result={'primary_sha256':hashlib.sha256((D/'planning-model.json').read_bytes()).hexdigest(),'probe':'pure local Python reducer prefix; no authored expectation/check execution','cases':r}
(ROOT/'recheck-model-r2-probe-results.json').write_text(json.dumps(result,indent=2)+'\n')
for x in r:print(json.dumps(x))
