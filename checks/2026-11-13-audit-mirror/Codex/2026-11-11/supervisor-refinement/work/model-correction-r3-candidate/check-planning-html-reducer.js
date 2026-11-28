'use strict';
// Code-level diagnostic only: actual pure reducer extracted from local HTML.
// No browser, DOM, server, network, production imports or UI interaction.
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const assert=require('node:assert/strict');
const crypto=require('node:crypto');
const root=__dirname;
const html=fs.readFileSync(path.join(root,'planning-flow-walkthrough.html'),'utf8');
const model=JSON.parse(html.match(/<script id="planning-data" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const reducerSource=html.slice(html.indexOf('function initial(){'),html.indexOf('const labels='));
const casesSource=html.slice(html.indexOf('const cases=['),html.indexOf('cases.forEach('));
assert(reducerSource.startsWith('function initial(){')&&reducerSource.includes('function transition('));
assert(casesSource.startsWith('const cases=['));
// Fail isolation rather than run anything outside the known pure module/data.
for(const fragment of [reducerSource,casesSource]){
 assert(!/\b(document|window|fetch|XMLHttpRequest|WebSocket|require|process|import|eval|Function|setTimeout|localStorage|sessionStorage)\b/.test(fragment),'extraction is not isolated pure reducer/data');
}
const context=vm.createContext({model:JSON.parse(JSON.stringify(model))},{codeGeneration:{strings:false,wasm:false}});
vm.runInContext(reducerSource+'\nthis.reducer={initial,transition};\n'+casesSource+'\nthis.guidedCases=cases;',context,{timeout:1000});
const {initial,transition}=context.reducer;
const results=[];
function check(name,body){body();results.push({case:name,result:'PASS'});}
// Nominal prerequisites exclude an unresolved repeat incident (SPEC takeover trigger).
const allFacts=()=>Object.fromEntries(Object.entries(model.facts).map(([key,meta])=>[key,meta.kind!=='history']));
const fakeState=(phase,facts=allFacts())=>{
 // Explicit fixture origins; the reducer must not use a boolean-origin fallback.
 if(!model.workflow.ordinary_checkpoints.includes(phase)){
  const checkpoint=['CORRECT','TAKEOVER'].includes(phase)?'REVIEW':'SPECIFY';
  facts={...facts,_workflow:{...model.workflow.initial,checkpoint,return_phase:['CORRECT','TAKEOVER'].includes(phase)?phase:checkpoint,applicability_required:['RECONSTRUCT','CANCELLED'].includes(phase)}};
 }
 return {phase,facts,message:''};
};
const required={
 'SPECIFY/present_spec':['spec_package','model_validation'],
 'SPEC_REVIEW_HOLD/advance':['review_route'],
 'SPEC_REVIEW/advance':['review_route','spec_review_pass'],
 'CLIENT_SPEC/advance':['sound_client','spec_client'],
 'REPRO_AUTH/advance':['sound_client','repro_authority'],
 'REPRODUCE/advance':['sound_client','repro_authority','real_chain','fresh_failure'],
 'DRAFT_PLAN/advance':['separate_authors','expected_checked'],
 'REVIEW_HOLD/advance':['review_route'],
 'REVIEW/advance':['review_route','review_pass'],
 'CLIENT_PLAN/advance':['plan_client'],
 'RECONSTRUCT/reconciled':['state_reconciled','authority_applicable']
};
check('actual reducer blocks every independently named absent gate',()=>{
 for(const [pair,keys]of Object.entries(required)){
  const [phase,event]=pair.split('/');
  for(const missing of keys){const facts=allFacts();facts[missing]=false;
   const held=transition(fakeState(phase,facts),event);
   assert.equal(held.phase,phase,pair+' crossed '+missing);
   assert(held.message.startsWith('HELD: missing ')&&held.message.includes(model.facts[missing].label),pair+' wrong hold reason for '+missing);}
 }
});
check('actual reducer enforces mandatory takeover and re-review',()=>{
 let state=fakeState('CORRECT');
 state.facts.checked_correction=true;state.facts.repeat_error=true;
 assert.equal(transition(state,'corrected').phase,'CORRECT');
 state=transition(state,'takeover');assert.equal(state.phase,'TAKEOVER');
 state=transition(state,'corrected');assert.equal(state.phase,'REVIEW_HOLD');
 assert.equal(state.facts.review_pass,false);assert.equal(state.facts.spec_review_pass,false);
});
check('actual reducer keeps cancellation sticky with reporting and scoped restart',()=>{
 for(const phase of new Set(model.edges.flatMap(e=>[e.from,e.to]))){
  const cancelled=transition(fakeState(phase),'cancel');assert.equal(cancelled.phase,'CANCELLED');
  assert.equal(cancelled.facts.restart_client,false);
  assert.equal(cancelled.facts.spec_client,true);
  for(const event of ['advance','resume','compact','changed','reconciled','hold','report','restart']){
   assert.equal(transition(cancelled,event).phase,'CANCELLED');
  }
  assert.match(transition(cancelled,'report').message,/Reporting remains available/);
  cancelled.facts.restart_client=true;
  const reconstructed=transition(cancelled,'restart');assert.equal(reconstructed.phase,'RECONSTRUCT');
  assert.equal(transition(reconstructed,'reconciled').phase,'RECONSTRUCT');
 }
});
check('actual reducer retains decisions but blocks changed-scope applicability',()=>{
 const changed=transition(fakeState('CLIENT_PLAN'),'changed');
 assert.equal(changed.phase,'RECONSTRUCT');assert.equal(changed.facts.spec_client,true);
 assert.equal(changed.facts.authority_applicable,false);
 changed.facts.state_reconciled=true;
 assert.equal(transition(changed,'reconciled').phase,'RECONSTRUCT');
 changed.facts.authority_applicable=true;
 const restored=transition(changed,'reconciled');assert.equal(restored.phase,'CLIENT_PLAN');
 assert.equal(transition(restored,'advance').phase,'CLIENT_PLAN','restored checkpoint cannot advance on invalidated proof');
});
const expected={
 'Changed scope':['SPECIFY','RECONSTRUCT','RECONSTRUCT','RECONSTRUCT','RECONSTRUCT','SPECIFY'],
 'Missing gates':['SPECIFY','SPECIFY','SPECIFY','SPECIFY','SPEC_REVIEW_HOLD','SPEC_REVIEW_HOLD'],
 'Fictional spec path':['SPECIFY','SPECIFY','SPEC_REVIEW_HOLD','SPEC_REVIEW_HOLD','SPEC_REVIEW','SPEC_REVIEW','CLIENT_SPEC','CLIENT_SPEC'],
 'Cancel and resume':['CANCELLED','CANCELLED','CANCELLED','CANCELLED','CANCELLED','RECONSTRUCT','RECONSTRUCT','RECONSTRUCT','RECONSTRUCT','RECONSTRUCT','SPECIFY']
};
const traces=[];
for(const item of context.guidedCases){
 check('replay declared guided case: '+item.name,()=>{
  let state=initial();const phases=[];
  for(const step of item.steps){if(step.fact)state.facts[step.fact]=true;else state=transition(state,step.event);phases.push(state.phase);}
  assert.deepEqual(phases,expected[item.name]);
  traces.push({name:item.name,phases,final_message:state.message});
 });
}
check('reset has all future fictional fields false',()=>{
 const reset=initial();assert.equal(reset.phase,'SPECIFY');assert(Object.keys(model.facts).every(key=>reset.facts[key]===false));
});
const hash=text=>crypto.createHash('sha256').update(text).digest('hex');
console.log(JSON.stringify({scope:'Actual extracted pure HTML reducer only; every approval/evidence fixture fictional',
 html_sha256:hash(html),extracted_reducer_sha256:hash(reducerSource),results,traces,
 not_tested:['browser rendering','DOM event binding','click behavior','accessibility','complete Python/JavaScript parity','real recorder/validator','native host enforcement','formal review','Sound','genuine actor/artifact/version-bound authority'],
 isolation:'Only local HTML read, pure functions and literal guided-case data evaluated in a VM without browser/DOM/network bindings; no alternate browser access attempted'},null,2));
