const { run } = require('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests/harness.js');
(async () => {
  const pairs = [1, 2, 3].map((i) => ({ key: 'k' + i, fault: 'f', not_this: 'n', problem: 'p' + i }));
  const responder = (prompt, opts) => (opts.label === 'judge:k2' ? null : { verdict: 'same', reason: 'r' });
  const r = await run({ file: __dirname + '/meaning-proto.js', responder, args: { pairs, maxAgents: 2 } });
  console.log(JSON.stringify(r.result || r, null, 0).slice(0, 600));
})().catch((e) => { console.error('ERR', e.message); process.exit(1); });
