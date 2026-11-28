'use strict';
const fs=require('fs'),vm=require('vm'),assert=require('assert'),crypto=require('crypto');
const file='/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work/model-correction-r3-candidate/planning-flow-walkthrough.html';
const html=fs.readFileSync(file,'utf8'),hash=crypto.createHash('sha256').update(html).digest('hex');
const model=JSON.parse(html.match(/<script id="planning-data" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const source=html.split('<script>')[1].split('const labels=')[0].replace(/const model=JSON.parse\(document.getElementById\('planning-data'\).textContent\);/,`const model=${JSON.stringify(model)};`);
const c=vm.createContext({});vm.runInContext(source+';globalThis.api={initial,transition,setFictionalFact};',c);
const {initial,transition,setFictionalFact:set}=c.api;
let s=initial();const trace=[];
function log(event){trace.push({event,phase:s.phase,message:s.message,review_pass:s.facts.review_pass,checked_correction:s.facts.checked_correction,repeat_error:s.facts.repeat_error,context:{...s.facts._workflow}});}
for(const key of ['spec_package','model_validation','review_route','spec_review_pass','sound_client','spec_client','repro_authority'])s=set(s,key,true);
for(const event of ['present_spec','advance','advance','advance','advance']){s=transition(s,event);log(event);}
assert.equal(s.phase,'REPRODUCE');assert.equal(s.facts.review_pass,false);
s=transition(s,'correct');log('correct');
assert.equal(s.phase,'REPRODUCE');assert.equal(s.message,'No permitted transition for this action in this state.');
s=transition(s,'hold');log('hold');s=set(s,'checked_correction',true);log('checked_correction=true');
s=transition(s,'resume');log('resume');
for(const key of ['state_reconciled','authority_applicable'])s=set(s,key,true);
s=transition(s,'reconciled');log('reconciled');
for(const key of ['real_chain','fresh_failure'])s=set(s,key,true);
s=transition(s,'advance');log('advance');
assert.equal(s.phase,'DRAFT_PLAN');assert.equal(s.facts.review_pass,false);assert.equal(s.facts._workflow.review_context,'ordinary');
const out={hash,finding:'A first correction at REPRODUCE has no pending correction/review state; after holding and supplying checked correction, drafting advances with independent correction review absent.',trace,obligation:'SPEC: Settled client answers, Correction and resumption; Required operating contract, Independent challenge and Interventions and correction',scope:'Actual extracted reducer/setter calls only; no DOM/browser/native activity'};
fs.writeFileSync('/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work/final-walkthrough-review-r3-first-correction-results.json',JSON.stringify(out,null,2)+'\n');console.log(JSON.stringify(out,null,2));
