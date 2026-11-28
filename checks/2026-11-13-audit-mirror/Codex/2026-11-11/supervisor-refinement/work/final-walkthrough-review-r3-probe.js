'use strict';
const fs=require('fs'),vm=require('vm'),assert=require('assert'),crypto=require('crypto');
const file='/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work/model-correction-r3-candidate/planning-flow-walkthrough.html';
const html=fs.readFileSync(file,'utf8'),hash=crypto.createHash('sha256').update(html).digest('hex');
assert.equal(hash,'718ab1fb55f2daddc15ab4c3c95c41f949b82f887be36f220a35f85b22a12e59');
const model=JSON.parse(html.match(/<script id="planning-data" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const js=html.split('<script>')[1].split('const labels=')[0].replace(/const model=JSON.parse\(document.getElementById\('planning-data'\).textContent\);/,`const model=${JSON.stringify(model)};`);
const context=vm.createContext({});vm.runInContext(js+';globalThis.api={initial,transition,setFictionalFact};',context);
const {initial,transition,setFictionalFact}=context.api;
const steps=['present_spec',...Array(9).fill('advance')];
const clone=s=>JSON.parse(JSON.stringify(s));
const set=(s,k,v=true)=>setFictionalFact(s,k,v);
function supply(s){for(const [k,m] of Object.entries(model.facts))if(['evidence','client_decision'].includes(m.kind)&&k!=='restart_client')s=set(s,k);return s;}
let s=supply(initial());const reached={SPECIFY:s},normal=[];
for(const event of steps){const before=s.phase;s=transition(s,event);normal.push([before,event,s.phase]);reached[s.phase]=s;}
assert.equal(s.phase,'IMPLEMENTATION_HOLD');
const results={hash,normal,gateWithdrawals:[],recovery:[],takeover:[],correctionReview:[],inputAndBindings:[]};
for(const [phase,input]of Object.entries(reached)){
 const event=phase==='SPECIFY'?'present_spec':'advance';
 const edge=model.edges.find(x=>x.from===phase&&x.event===event);
 if(edge)for(const key of new Set([...edge.requires,...(model.phase_requires[phase]||[])])){
  const next=transition(set(input,key,false),event);assert.equal(next.phase,phase,`${phase} advanced without ${key}`);results.gateWithdrawals.push([phase,key]);
 }
 for(const type of ['hold','compact','changed','cancel']){
  let t=transition(input,type);
  if(type==='hold')t=transition(t,'resume');
  if(type==='cancel'){assert.equal(transition(t,'compact').phase,'CANCELLED');assert.equal(transition(t,'restart').phase,'CANCELLED');t=transition(set(t,'restart_client'),'restart');}
  assert.equal(t.phase,'RECONSTRUCT');if(type!=='hold')assert.equal(transition(t,'reconciled').phase,'RECONSTRUCT');
  t=set(set(t,'state_reconciled'),'authority_applicable');t=transition(t,'reconciled');assert.equal(t.phase,phase);
  if(edge){const missing=transition(t,event);if(type!=='hold')assert.equal(missing.phase,phase);t=supply(t);assert.equal(transition(t,event).phase,edge.to);}
  results.recovery.push([phase,type,t.phase]);
 }
 let t=set(set(input,'checked_correction'),'repeat_error');
 assert.equal(t.facts.takeover_pending,true);t=set(set(t,'repeat_error',false),'checked_correction',false);
 assert.equal(t.facts.takeover_pending,true);assert.equal(transition(t,event).phase,phase);
 for(const e of ['hold','resume','compact','changed','cancel'])t=transition(t,e);
 assert.equal(t.phase,'CANCELLED');assert.equal(transition(t,'report').phase,'CANCELLED');
 t=transition(set(t,'restart_client'),'restart');t=transition(set(set(t,'state_reconciled'),'authority_applicable'),'reconciled');
 assert.equal(t.phase,'TAKEOVER');assert.equal(transition(t,'corrected').phase,'TAKEOVER');
 t=transition(set(t,'checked_correction'),'corrected');assert.equal(t.facts.takeover_pending,false);assert.equal(t.facts.repeat_recorded,true);
 results.takeover.push([phase,t.phase,t.facts._workflow.review_context]);
 if(model.workflow.checkpoint_groups.checkpoint_correction.includes(phase)){
  assert.equal(t.phase,'REVIEW_HOLD');
  for(const stop of ['hold','compact','changed','cancel']){
   let u=transition(t,stop);if(stop==='hold')u=transition(u,'resume');if(stop==='cancel')u=transition(set(u,'restart_client'),'restart');
   u=transition(set(set(u,'state_reconciled'),'authority_applicable'),'reconciled');
   assert.equal(u.phase,'REVIEW_HOLD');assert.equal(u.facts._workflow.checkpoint,phase);assert.equal(u.facts._workflow.review_context,'checkpoint_correction');
   assert.equal(transition(u,'advance').phase,'REVIEW_HOLD');
   u=transition(set(u,'review_route'),'advance');assert.equal(u.phase,'REVIEW');assert.equal(transition(u,'advance').phase,'REVIEW');
   // Interrupt during pending independent review, then recheck without supplying later-stage proof.
   u=transition(u,'compact');u=transition(set(set(u,'state_reconciled'),'authority_applicable'),'reconciled');assert.equal(u.phase,'REVIEW');
   assert.equal(transition(u,'advance').phase,'REVIEW');u=set(set(u,'review_route'),'review_pass');u=transition(u,'advance');
   assert.equal(u.phase,phase);assert.equal(u.facts._workflow.review_context,'ordinary');assert.equal(u.facts.review_pass,false);
   assert.equal(u.facts.real_chain,false);assert.equal(u.facts.fresh_failure,false);assert.equal(u.facts.expected_checked,false);
   assert.equal(transition(u,'advance').phase,phase);
   u=supply(u);const next=transition(u,'advance');assert.equal(next.phase,model.edges.find(x=>x.from===phase&&x.event==='advance').to);
   results.correctionReview.push([phase,stop,'review retained','returned original checkpoint','original gate independently enforced']);
  }
 }
 assert.equal(transition(input,'report').phase,phase);assert.equal(transition(input,'cancel').phase,'CANCELLED');
}
// Ordinary plan and specification correction retain their required review path.
let p=transition(reached.REVIEW,'correct');assert.equal(p.phase,'CORRECT');assert.equal(transition(p,'corrected').phase,'CORRECT');
p=transition(set(p,'checked_correction'),'corrected');assert.equal(p.phase,'REVIEW_HOLD');assert.equal(p.facts.review_pass,false);
p=transition(p,'compact');p=transition(set(set(p,'state_reconciled'),'authority_applicable'),'reconciled');assert.equal(p.phase,'REVIEW_HOLD');
assert.equal(transition(p,'advance').phase,'REVIEW_HOLD');p=supply(p);p=transition(p,'advance');assert.equal(p.phase,'REVIEW');
p=set(p,'review_pass',false);assert.equal(transition(p,'advance').phase,'REVIEW');
let q=transition(reached.SPEC_REVIEW,'correct');assert.equal(q.phase,'SPECIFY');assert.equal(q.facts.model_validation,false);assert.equal(q.facts.spec_review_pass,false);
assert.equal(transition(q,'present_spec').phase,'SPECIFY');
// Direct fixture grants need no duplicate applicability field; interruptions retain decisions but need applicability.
assert.equal(reached.REPRODUCE.facts.authority_applicable,true);let direct=initial();
for(const k of ['spec_package','model_validation','review_route','spec_review_pass','sound_client','spec_client','repro_authority'])direct=set(direct,k);
for(const e of ['present_spec','advance','advance','advance','advance'])direct=transition(direct,e);
assert.equal(direct.phase,'REPRODUCE');assert.equal(direct.facts.authority_applicable,false);
let retained=transition(direct,'changed');assert.equal(retained.facts.spec_client,true);assert.equal(retained.facts.sound_client,true);assert.equal(retained.facts.repro_authority,true);
assert.equal(transition(set(retained,'state_reconciled'),'reconciled').phase,'RECONSTRUCT');
// Derived inputs reject writes; malformed recovery context cannot block reporting/cancellation.
for(const k of ['takeover_pending','repeat_recorded','takeover_specification','_workflow','unknown']){const a=set(initial(),k,true);assert.deepEqual(a.facts[k],initial().facts[k]);}
let broken=clone(initial());broken.phase='RECONSTRUCT';delete broken.facts._workflow;
assert.equal(transition(broken,'advance').phase,'RECONSTRUCT');assert.equal(transition(broken,'report').phase,'RECONSTRUCT');assert.equal(transition(broken,'cancel').phase,'CANCELLED');
assert(html.includes("state=setFictionalFact(state,key,checkbox.checked)"));assert(html.includes("state=transition(state,event)"));
assert(html.includes("checkbox.disabled=meta.editable===false"));
results.inputAndBindings=['fresh direct grants advance with authority_applicable=false','changed retains grants but blocks reconciliation without applicability','derived/unknown setter fields rejected','missing RECONSTRUCT context holds advancement; report/cancel remain possible','checkbox/action source bindings inspected, not executed'];
results.limits=['No browser, DOM runtime, rendering, native harness, model/service, real reproduction or production evidence','No genuine actor/artifact/version/chronology binding','Synthetic fixture values are not actual client authority','No formal train or full Sound clearance'];
fs.writeFileSync('/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work/final-walkthrough-review-r3-probe-results.json',JSON.stringify(results,null,2)+'\n');
console.log(JSON.stringify({hash,normalTransitions:normal.length,withdrawalCases:results.gateWithdrawals.length,recoveryCases:results.recovery.length,takeoverCases:results.takeover.length,interruptedCorrectionReviewCases:results.correctionReview.length,result:'all independent assertions held within extracted pure-code scope',limits:results.limits},null,2));
