'use strict';
// Author diagnostic of the actual pure HTML fact setter; no DOM/browser access.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const root='/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work';
const html=fs.readFileSync(root+'/model-correction-candidate/planning-flow-walkthrough.html','utf8');
const model=JSON.parse(html.match(/<script id="planning-data" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const source=html.slice(html.indexOf('function initial(){'),html.indexOf('const labels='));
assert(!/\b(document|window|fetch|XMLHttpRequest|WebSocket|require|process|import|eval|Function|setTimeout|localStorage|sessionStorage)\b/.test(source));
const context=vm.createContext({model},{codeGeneration:{strings:false,wasm:false}});
vm.runInContext(source+'\nthis.api={initial,transition,setFictionalFact};',context,{timeout:1000});
const {initial,transition,setFictionalFact}=context.api;
function nominal(phase){
 let state=initial();
 for(const [key,meta] of Object.entries(model.facts))if(meta.kind!=='history')state=setFictionalFact(state,key,true);
 const phases=['SPECIFY','SPEC_REVIEW_HOLD','SPEC_REVIEW','CLIENT_SPEC','REPRO_AUTH','REPRODUCE','DRAFT_PLAN','REVIEW_HOLD','REVIEW','CLIENT_PLAN'];
 for(let index=0;index<phases.indexOf(phase);index++)state=transition(state,index===0?'present_spec':'advance');
 assert.equal(state.phase,phase);return state;
}
const results=[];
for(const [phase,key,cleared] of [['CLIENT_PLAN','review_route',['spec_review_pass','review_pass']],['DRAFT_PLAN','real_chain',['expected_checked','review_pass']]]){
 const before=nominal(phase),after=setFictionalFact(before,key,false);
 assert.equal(before.facts[key],true,'setter must not mutate input');
 for(const fact of cleared)assert.equal(after.facts[fact],false);
 assert.equal(transition(after,'advance').phase,phase);
 results.push({phase,key,cleared,result:'PASS'});
}
fs.writeFileSync(root+'/candidate-author-fact-diagnostics.json',JSON.stringify({scope:'AUTHOR PURE HTML SETTER ONLY; no DOM/browser interaction',source:'SPEC: current-result/checkpoint requirements; model dependent_evidence',results},null,2)+'\n');
console.log(JSON.stringify({result:'PASS',cases:results.length}));
