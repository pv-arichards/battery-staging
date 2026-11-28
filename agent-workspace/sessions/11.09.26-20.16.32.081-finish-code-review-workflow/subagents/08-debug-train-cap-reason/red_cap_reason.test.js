'use strict';
// Red-capable loop: a finding the cap stopped before its root or fix helper ran must not be reported as
// "returned nothing usable" (that claims the helper ran). Run: node red_cap_reason.test.js [path to workflow.js]
const path = require('path');
const T = '/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake';
const { run } = require(T + '/tests/harness.js');
const SCRIPT = process.argv[2] || T + '/workflow.js';
const P = (n) => '/work/' + n;
const finding = { where: { path: P('a.md'), line: 1 }, severity: 'medium', problem: 'problem x', failure: 'failure x' };
let gave = false;
const responder = async (prompt, opts) => {
  const step = (opts.label || '').split(':')[0];
  if (step === 'find') { if (gave) return { findings: [], opened: [P('a.md')], causes: [] }; gave = true; return { findings: [finding], opened: [P('a.md')], causes: [{ name: 'c', members: [0] }] }; }
  if (step === 'whole') return { findings: [], opened: [P('a.md')], causes: [] };
  if (step === 'refute') return { refuted: false, couldNotJudge: false, evidence: P('a.md') + ':1 "the line holds"', severity: 'medium' };
  if (step === 'join') return { causes: [{ name: 'c1', findingIds: ['R1-1'] }] };
  if (step === 'dedupe') return { groups: [] };
  if (step === 'root') return { root: 'r', rival: 'v', propagation: false, grade: 'strong', fixPlan: 'apply', files: [P('a.md')] };
  return null;
};
(async () => {
  let bad = 0;
  for (let cap = 1; cap <= 12; cap++) {
    gave = false;
    const { result, calls } = await run({ file: SCRIPT, responder, args: { runId: 'r', request: 'q', kind: 'writing', target: [{ path: P('a.md'), lines: 10 }], root: '/work', fix: true, maxAgents: cap, maxLines: 1000, trainRunId: 't' } });
    const ran = new Set(calls.map((c) => c.label.split(':')[0]));
    for (const f of result.findings || []) {
      const e = String(f.evidence || '');
      const claimsRoot = e.includes('the investigator returned nothing usable') && !ran.has('root');
      const claimsFix = e.includes('the fixer returned nothing usable') && !ran.has('fix');
      if (claimsRoot || claimsFix) { bad++; console.log('RED cap ' + cap + ': ' + f.id + ' says "' + e.slice(0, 70) + '" but no ' + (claimsRoot ? 'root' : 'fix') + ' helper ran (calls: ' + calls.map((c) => c.label).join(', ') + ')'); }
    }
  }
  console.log(bad ? 'FAIL: ' + bad + ' false reasons' : 'ok: no false reasons');
  process.exit(bad ? 1 : 0);
})();
