'use strict';
// Author's pure-function fixtures only: no DOM/browser/native actions.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const root=process.argv[2],html=fs.readFileSync(root+'/planning-flow-walkthrough.html','utf8');
const model=JSON.parse(html.match(/<script id="planning-data" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const source=html.slice(html.indexOf('function initial(){'),html.indexOf('const labels='));
assert(!/\b(document|window|fetch|XMLHttpRequest|WebSocket|require|process|import|eval|Function|setTimeout|localStorage|sessionStorage)\b/.test(source));
const context=vm.createContext({model},{codeGeneration:{strings:false,wasm:false}});
vm.runInContext(source+'\nthis.api={initial,transition,setFictionalFact};',context,{timeout:1000});
const scenarios=JSON.parse(fs.readFileSync(0,'utf8'));
const results=scenarios.map(item=>{
 let state=context.api.initial(),trace=[JSON.parse(JSON.stringify(state))];
 for(const action of item.actions){
  const before=JSON.stringify(state);
  if(action.replace)state=JSON.parse(JSON.stringify(action.replace));
  else if(action.drop_context){state={...state,facts:{...state.facts}};delete state.facts._workflow;}
  else if(action.set){
   for(const [key,value] of Object.entries(action.set)){
    const input=state,snapshot=JSON.stringify(state);state=context.api.setFictionalFact(input,key,value);
    assert.equal(JSON.stringify(input),snapshot,'setter mutated input');
   }
  }else{
   const input=state;state=context.api.transition(input,action.event);
   assert.equal(JSON.stringify(input),before,'reducer mutated input');
  }
  trace.push(JSON.parse(JSON.stringify(state)));
 }
 return {name:item.name,trace};
});
process.stdout.write(JSON.stringify(results));
