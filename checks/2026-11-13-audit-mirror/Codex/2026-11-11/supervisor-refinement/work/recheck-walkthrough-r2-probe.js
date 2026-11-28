"use strict";
const fs=require('node:fs'),vm=require('node:vm'),crypto=require('node:crypto');
const file='/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work/model-correction-candidate/planning-flow-walkthrough.html';
const html=fs.readFileSync(file,'utf8');
const model=JSON.parse(html.match(/<script id="planning-data" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const source=html.slice(html.indexOf('function initial(){'),html.indexOf('const labels='));
const cases=html.slice(html.indexOf('const cases=['),html.indexOf('cases.forEach('));
for(const fragment of [source,cases])if(/\b(document|window|fetch|XMLHttpRequest|WebSocket|require|process|import|eval|Function|setTimeout|localStorage|sessionStorage)\b/.test(fragment))throw Error('unsafe extraction');
const ctx=vm.createContext({model},{codeGeneration:{strings:false,wasm:false}});
vm.runInContext(source+'\nthis.api={initial,transition,setFictionalFact};\n'+cases+'\nthis.cases=cases;',ctx,{timeout:1000});
const {initial,transition:step,setFictionalFact:set}=ctx.api;
const trace=[];
function event(s,e){const n=step(s,e);trace.push({event:e,from:s.phase,to:n.phase,message:n.message});return n;}
function fill(s){for(const [k,m]of Object.entries(model.facts))if(m.kind!=='history')s=set(s,k,true);return s;}
function walk(s){for(const e of ['present_spec','advance','advance','advance','advance','advance','advance','advance','advance'])s=event(s,e);return s;}
const out={sha256:crypto.createHash('sha256').update(html).digest('hex'),scope:'local pure extracted functions only; no browser, DOM, native code or network'};
let s=walk(fill(initial()));
s=event(s,'changed');s=fill(s);s=event(s,'reconciled');s=walk(s);
s=set(s,'authority_applicable',false);const before={phase:s.phase,authority_applicable:s.facts.authority_applicable,plan_client:s.facts.plan_client};s=event(s,'advance');
out.applicability_removed_after_recovery={before,after:{phase:s.phase,authority_applicable:s.facts.authority_applicable,message:s.message},trace:[...trace]};
trace.length=0;s=fill(initial());s=set(s,'checked_correction',true);s=set(s,'repeat_error',true);s=event(s,'report');
const latched={phase:s.phase,takeover_pending:s.facts.takeover_pending,repeat_recorded:s.facts.repeat_recorded};
s=set(s,'repeat_error',false);s=set(s,'takeover_pending',false);s=event(s,'present_spec');
out.checkbox_erases_latched_takeover={latched,after:{phase:s.phase,takeover_pending:s.facts.takeover_pending,repeat_recorded:s.facts.repeat_recorded,message:s.message},trace:[...trace]};
trace.length=0;s=fill(initial());s=set(s,'checked_correction',true);s=set(s,'repeat_error',true);s=event(s,'takeover');s=event(s,'corrected');
const resolved=s;s=set(s,'repeat_error',true);s=event(s,'present_spec');
out.later_repeat_control={resolved:{phase:resolved.phase,repeat_error:resolved.facts.repeat_error,repeat_recorded:resolved.facts.repeat_recorded,takeover_pending:resolved.facts.takeover_pending},after:{phase:s.phase,takeover_pending:s.facts.takeover_pending,message:s.message},trace:[...trace]};
trace.length=0;s=fill(initial());s=set(s,'checked_correction',true);s=set(s,'repeat_error',true);s=event(s,'hold');s=event(s,'resume');s=fill(s);s=event(s,'reconciled');s=event(s,'present_spec');out.interruption_control={after:{phase:s.phase,takeover_pending:s.facts.takeover_pending,message:s.message},trace:[...trace]};
out.guided=ctx.cases.map(c=>{let s=initial();return {name:c.name,phases:c.steps.map(x=>{s=x.fact?set(s,x.fact,true):step(s,x.event);return s.phase;})};});

out.required_prerequisite_controls=[];
for(const [phase,keys]of Object.entries(model.phase_requires)){
 const event=phase==='SPECIFY'?'present_spec':'advance';
 if(!model.edges.some(e=>e.from===phase&&e.event===event))continue;
 for(const missing of keys){let s=fill(initial());s.phase=phase;s=set(s,missing,false);const after=step(s,event);out.required_prerequisite_controls.push({phase,missing,held:after.phase===phase&&after.message.startsWith('HELD: missing ')});}
}
trace.length=0;s=fill(initial());s=set(s,'repeat_error',true);s=event(s,'report');const errorBeforeCorrection={phase:s.phase,pending:s.facts.takeover_pending};s=set(s,'checked_correction',true);s=event(s,'present_spec');out.error_before_correction={before:errorBeforeCorrection,after:{phase:s.phase,pending:s.facts.takeover_pending,message:s.message},trace:[...trace]};
trace.length=0;s=fill(initial());for(const e of ['present_spec','advance','advance','advance'])s=event(s,e);for(const key of ['repro_authority','real_chain','fresh_failure'])s=set(s,key,false);s=set(s,'checked_correction',true);s=set(s,'repeat_error',true);s=event(s,'takeover');s=event(s,'corrected');out.early_phase_takeover_route={after:{phase:s.phase,repro_authority:s.facts.repro_authority,real_chain:s.facts.real_chain,fresh_failure:s.facts.fresh_failure,message:s.message},trace:[...trace]};
const spec=fs.readFileSync('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md','utf8');
out.source_checks={declared_embedded_model_equal:JSON.stringify(model)===JSON.stringify(JSON.parse(fs.readFileSync(file.replace('planning-flow-walkthrough.html','planning-model.json'),'utf8'))),unknown_required_facts:[...new Set(model.edges.flatMap(e=>e.requires))].filter(k=>!Object.hasOwn(model.facts,k)),script_open_count:(html.match(/<script(?:\s|>)/g)||[]).length,script_close_count:(html.match(/<\/script>/g)||[]).length,canonical_exact_statements:['Allow correction within approved scope; require independent re-review before proceeding','as soon as the agent repeats the same error after receiving a clear, checked correction, the supervisor/reviewer takes over.','changed requirements, code, checks or relevant inputs invalidate affected earlier proof'].map(q=>({quote:q,found:spec.includes(q)}))};
const result=JSON.stringify(out,null,2);fs.writeFileSync('/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work/recheck-walkthrough-r2-probe-results.json',result+'\n');
console.log(JSON.stringify({sha256:out.sha256,source_checks:out.source_checks,applicability_removed_after_recovery:out.applicability_removed_after_recovery.after,checkbox_erases_latched_takeover:out.checkbox_erases_latched_takeover.after,required_prerequisite_controls:{count:out.required_prerequisite_controls.length,failures:out.required_prerequisite_controls.filter(x=>!x.held)},error_before_correction:out.error_before_correction,early_phase_takeover_route:out.early_phase_takeover_route},null,2));
