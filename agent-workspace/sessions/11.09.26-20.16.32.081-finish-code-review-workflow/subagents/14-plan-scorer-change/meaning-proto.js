export const meta = { name: 'meaning-proto', description: 'prototype', phases: [{ title: 'Judge' }] };
const SCHEMA = { type: 'object', properties: { verdict: { type: 'string', enum: ['same', 'not_same', 'not_sure'] }, reason: { type: 'string' } }, required: ['verdict', 'reason'] };
const out = { verdicts: [], notRun: [], failed: [], complete: true };
let used = 0;
await parallel(args.pairs.map((p) => async () => {
  if (used >= args.maxAgents) { out.notRun.push(p.key); return; }
  used++;
  const r = await agent('Fault: ' + p.fault + '\nNot this: ' + p.not_this + '\nFinding: ' + p.problem, { label: 'judge:' + p.key, schema: SCHEMA, model: 'sonnet', effort: 'medium' });
  if (!r || !['same', 'not_same', 'not_sure'].includes(r.verdict)) { out.failed.push(p.key); return; }
  out.verdicts.push({ key: p.key, verdict: r.verdict, reason: r.reason });
}));
out.complete = out.notRun.length === 0 && out.failed.length === 0;
return out;
