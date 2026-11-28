'use strict';
// Fictional model diagnostic only. No browser, DOM, service or native harness.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const crypto = require('node:crypto');
const root = path.resolve(process.argv[2]);
const html = fs.readFileSync(path.join(root, 'planning-flow-walkthrough.html'), 'utf8');
const match = html.match(/<script id="planning-data" type="application\/json">([\s\S]*?)<\/script>/);
if (!match) throw new Error('No embedded model; extraction failed');
const model = JSON.parse(match[1]);
const start = html.indexOf('function initial(){');
const end = html.indexOf('const labels=');
if (start < 0 || end <= start) throw new Error('Pure reducer seam missing');
const source = html.slice(start, end);
if (/\b(document|window|fetch|XMLHttpRequest|WebSocket|require|process|import|eval|Function|setTimeout|localStorage|sessionStorage)\b/.test(source)) {
  throw new Error('Reducer extraction exceeds pure isolation boundary');
}
const context = vm.createContext({model}, {codeGeneration: {strings: false, wasm: false}});
vm.runInContext(source + '\nthis.api={initial,transition};', context, {timeout: 1000});
const scenarios = JSON.parse(fs.readFileSync(0, 'utf8'));
const results = scenarios.map(item => {
  let state = context.api.initial();
  const trace = [{phase: state.phase, facts: {...state.facts}, message: state.message}];
  for (const action of item.actions) {
    if (action.set) state = {...state, facts: {...state.facts, ...action.set}};
    else {
      context.inputState = state;
      context.inputEvent = action.event;
      state = vm.runInContext('api.transition(inputState,inputEvent)', context, {timeout: 1000});
    }
    trace.push({action, phase: state.phase, facts: {...state.facts}, message: state.message});
  }
  return {name: item.name, trace};
});
const sha256 = crypto.createHash('sha256').update(source).digest('hex');
process.stdout.write(JSON.stringify({backend: 'actual extracted HTML reducer', reducer_sha256: sha256, results}));
