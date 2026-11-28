'use strict';
// Practice tests for the run script. Built against contract.md sections 1-9 (section 9 = repair round 1 overrides earlier sections).
// Run: node workflow.test.js  (exit 0 = pass). Every test names the contract section it checks.
// Set WF_SCRIPT to try the tests against a stand-in script instead of ../workflow.js.
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const { spawnSync } = require('child_process');
const { run } = require('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests/harness.js');

const SCRIPT = path.resolve('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests', process.env.WF_SCRIPT || '../workflow.js');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const ROOT = path.posix.sep + 'work';
const P = (n) => ROOT + '/' + n;
const same = (a, b, m) => assert.strictEqual(JSON.stringify(a), JSON.stringify(b), m);
const must = (c, m) => assert(c, m);
const overlap = (a, b) => a.startOrder < b.endOrder && b.startOrder < a.endOrder;
const allOverlap = (xs) => xs.every((a) => xs.every((b) => a === b || overlap(a, b)));
// Most calls running at the same moment (sweep over start and end events of one shared counter).
const maxActive = (xs) => {
  const ev = xs.flatMap((c) => [[c.startOrder, 1], [c.endOrder, -1]]).sort((a, b) => a[0] - b[0]);
  let now = 0, top = 0;
  for (const [, d] of ev) { now += d; top = Math.max(top, now); }
  return top;
};
const pick = (calls, re) => calls.filter((c) => re.test(c.label));
const byStart = (xs) => xs.slice().sort((a, b) => a.startOrder - b.startOrder);
const stepOf = (l) => String(l || '').split(':')[0];
const idsIn = (s) => [...new Set(String(s).match(/R\d+-\d+/g) || [])];
const VERDICTS = ['CLEAN', 'WAITING_ON_OWNER', 'GAVE_UP', 'REPLAN', 'BLOCKED', 'REPORTED'];

const A = (o = {}) => ({ runId: 'run-1', request: 'check this', kind: 'writing', target: [{ path: P('a.md'), lines: 200 }], root: ROOT, maxAgents: 100000, maxLines: 100000000, trainRunId: 'train-default', ...o });
const F = (tag, sev = 'medium', file = 'a.md', line = 1) => ({ where: { path: P(file), line }, severity: sev, problem: 'problem ' + tag, failure: 'failure ' + tag });
// Finders report what they opened (§9 H2). Every path a test hands out is noted, so a finder always "opened" the piece it was given.
const SEEN = new Set();
const note = (xs) => { xs.forEach((p) => SEEN.add(p)); return xs; };
const known = () => [...new Set([P('a.md'), P('b.md'), P('c.md'), ...SEEN])];
const EMPTY = () => ({ findings: [], opened: known(), causes: [] });
const NOTHING_OPENED = () => ({ findings: [], opened: [], causes: [] });
const found = (findings, causes) => ({ findings, get opened() { return known(); }, causes: causes || findings.map((f, i) => ({ name: 'cause-' + i, members: [i] })) });
const once = (x) => { let done = false; return () => (done ? EMPTY() : ((done = true), x)); };
const rooted = (files) => ({ root: 'the root', rival: 'a rival', propagation: false, grade: 'strong', fixPlan: 'apply the plan', files: note(files) });
// §12 X6: a complete "fixed" reply carries classSearch and readBack (and addedCheck when the before-check passed; tests that need it pass it).
// 2026-11-06: a complete "fixed" reply also carries changedLines (the ranges it edited); by default one range, lines 1 to 3, per changed file. A test passes changedLines to set its own.
const fixed = (o = {}) => {
  const changed = note(o.changed || [P('a.md')]);
  // Choice 10: every changed range also needs a function entry, so by default each range is its own function (the whole range is then re-read, no margin). A test passes changedFunctions to set its own.
  const ranges = o.changedLines || changed.map((path) => ({ path, from: 1, to: 3 }));
  return { status: 'fixed', changedFunctions: ranges.map((l) => ({ path: l.path, name: 'fn', from: l.from, to: l.to })), evidence: 'class searched; check green', classSearch: 'searched the class across the file; no other hits', readBack: 'read the changed lines back; they hold', proposal: 'a proposal', addedFeature: false, featureNeeded: '', changedLines: changed.map((path) => ({ path, from: 1, to: 3 })), ...o, changed };
};
// §12 X1: a refutation counts only when its evidence quotes bytes with a path:line.
const QUOTE = P('a.md') + ':5 "the line says otherwise"';
// A cause's own changed file, so concurrent default fixers never collide (§9 M1): fix:c1-1 -> a.md, c1-2 -> b.md ...
const own = (label) => { const i = parseInt(String(label).split('-').pop(), 10); return [P((isNaN(i) ? 'z' : 'abcdefgh'[(i - 1) % 8]) + '.md')]; };
const fixer = (o = {}) => ({ opts }) => fixed({ changed: own(opts.label), ...o });
const uniq = (opts) => [P('chg-' + opts.label.slice(4) + '.md')]; // fix:c1-1 -> chg-c1-1.md, never shared

// 2026-11-06: a complete reply of the test-only step: the test file it wrote, the command that runs it and the ranges it wrote.
const tester = (o = {}) => {
  const testFile = o.testFile || P('tests/new.test.js');
  return { changed: note([testFile]), changedLines: [{ path: testFile, from: 1, to: 5 }], testCommand: 'run-new-test', testFile, evidence: 'wrote a test that fails on the unfixed work', ...o };
};

// Default answers for every agent type, so a test only overrides what it cares about.
function defaults({ prompt, opts, nth }) {
  const label = opts.label || '', parts = label.split(':');
  switch (parts[0]) {
    case 'find': case 'whole': return EMPTY();
    case 'refute': return { refuted: false, couldNotJudge: false, evidence: '/work/a.md:5 the cited lines show it', severity: 'medium' };
    case 'join': return { causes: idsIn(prompt).map((id, i) => ({ name: 'c' + (i + 1), findingIds: [id] })) };
    case 'root': return rooted([P('root-' + nth + '.md')]);
    case 'fix': return fixed({ changed: own(label) });
    case 'check': return { exitCode: 0, ran: true, output: 'check output' };
    // 2026-11-06 test-first fixing: the test-only step names a new test file and its command; the run before the fix fails (exit 1), the run after it passes (exit 0).
    case 'newtest': return tester({ testFile: P('tests/t-' + parts[1] + '.test.js') });
    // 2026-11-06 real feature check: the separate checker that opens the changed lines answers "adds nothing new" unless a test says otherwise.
    case 'featurecheck': return noFeature();
    case 'testfail': return { exitCode: 1, ran: true, output: 'TRAIN-PROOF: ' + parts[1] + ' the new test fails' };
    case 'testpass': return { exitCode: 0, ran: true, output: 'the new test passes' };
    case 'council': return parts[2] === 'position' ? { text: 'POS-' + parts[1] } : parts[2] === 'challenge' ? { text: 'CHAL-' + parts[1] }
      : { root: 'agreed root', fixPlan: 'agreed plan', files: note([P('council.md')]) }; // converge and chair:synthesize
  }
  return null;
}
// (mine): field names of the checker's answer: addsFeature (true or false), found (what it adds) and evidence (quoted bytes with a path:line).
const noFeature = (o = {}) => ({ addsFeature: false, found: '', evidence: P('work.js') + ':3 the changed lines only return a + b', ...o });
const matches = (w, opts) => (w === undefined ? true : typeof w === 'string' ? opts.label === w : w instanceof RegExp ? w.test(opts.label || '') : w(opts));

// Scripted responder. rules: [{ when: label | RegExp | fn(opts), reply?: value | fn(ctx), delay?: ms | fn(ctx) }]
// ctx = { prompt, opts, n (this label), nth (this step overall), round (whole:request calls so far), nthInRound }
function scripted(rules = []) {
  const seen = {}, perStep = {}, perRound = {};
  const r = async (prompt, opts) => {
    const label = opts.label || '', step = stepOf(label);
    if (++r.total > 800) await sleep(5);
    const n = (seen[label] = (seen[label] || 0) + 1);
    const nth = (perStep[step] = (perStep[step] || 0) + 1);
    // 2026-11-06: whole-work finders run in round 1 only, so a new round starts at the first finder call that follows any later-step call (dedupe, refute, join, root, fix, check:after, council).
    if (step === 'find' || step === 'whole') { if (r.late || !r.round) r.round += 1; r.late = false; } else if (!/^check:r\d+$/.test(label)) r.late = true;
    const round = r.round;
    const rk = step + '@' + round;
    const nthInRound = (perRound[rk] = (perRound[rk] || 0) + 1);
    (r.prompts[label] = r.prompts[label] || []).push(String(prompt));
    r.opts.push(opts);
    const ctx = { prompt: String(prompt), opts, n, nth, round, nthInRound };
    const rule = rules.find((x) => matches(x.when, opts));
    if (rule && rule.delay) await sleep(typeof rule.delay === 'function' ? rule.delay(ctx) : rule.delay);
    const out = rule && 'reply' in rule ? (typeof rule.reply === 'function' ? rule.reply(ctx) : rule.reply) : defaults(ctx);
    // Runner replies say whether the command ran (§11 N2); a scripted runner reply that does not say gets ran:true.
    return (step === 'check' || step === 'testfail' || step === 'testpass') && out && typeof out === 'object' && !('ran' in out) ? { ran: true, ...out } : out;
  };
  r.total = 0; r.prompts = {}; r.opts = []; r.round = 0; r.late = false;
  return r;
}
async function go(args, rules) {
  const responder = scripted(rules);
  return { ...(await run({ file: SCRIPT, responder, args })), r: responder };
}
// Groups find/whole calls into rounds: a call belongs to the batch unless it starts after every earlier one ended.
function batches(calls) {
  const out = []; let cur = [], maxEnd = -1;
  for (const c of byStart(pick(calls, /^(find|whole):/))) {
    if (cur.length && c.startOrder > maxEnd) { out.push(cur); cur = []; maxEnd = -1; }
    cur.push(c); maxEnd = Math.max(maxEnd, c.endOrder);
  }
  if (cur.length) out.push(cur);
  return out;
}
// The first finder call of each round. (Whole-work finders run in round 1 only, so they no longer mark rounds 2 and 3; a round with nothing to review has no finder call.)
const roundStarts = (calls) => batches(calls).map((b) => byStart(b)[0]);
const statusOf = (result, tag) => (result.findings.find((f) => String(f.problem).includes('problem ' + tag)) || {}).status;
// Reply that fails the piece finders whose label was first seen among the first k (and keeps failing them), others return nothing.
const failFirst = (k, order) => ({ when: /^find:/, reply: ({ opts }) => { if (!order.includes(opts.label)) order.push(opts.label); return order.indexOf(opts.label) < k ? null : EMPTY(); } });

const tests = [];
const test = (name, fn) => tests.push([name, fn]);

test('§1 bad input gives BLOCKED, names the field, makes no agent call', async () => {
  const cases = [];
  for (const f of ['runId', 'request', 'kind', 'target', 'root']) { const a = A(); delete a[f]; cases.push([f, a]); }
  cases.push(['target', A({ target: [] })], ['kind', A({ kind: 'other' })], ['root', A({ root: 'relative/dir' })],
    ['target', A({ target: [{ path: 'rel.md', lines: 10 }] })], ['check', A({ kind: 'built', fix: true })]);
  for (const [i, [field, args]] of cases.entries()) {
    const { result, calls } = await go(args);
    must(result && result.verdict === 'BLOCKED', 'case ' + i + ' (' + field + '): verdict should be BLOCKED, got ' + (result && result.verdict));
    must(String(result.error).toLowerCase().includes(field.toLowerCase()), 'case ' + i + ': error should name "' + field + '", got ' + result.error);
    assert.strictEqual(calls.length, 0, 'case ' + i + ' (' + field + '): no agent call allowed');
  }
});

test('§5 §9 finders that opened their files and find nothing: CLEAN in one round, nothing after the finders', async () => {
  for (const fix of [false, true]) {
    const { result, calls } = await go(A({ fix }));
    assert.strictEqual(result.verdict, 'CLEAN', 'fix=' + fix);
    assert.strictEqual(result.rounds, 1);
    same(result.curve, [0]);
    assert.strictEqual(pick(calls, /^(refute|join|root|fix|council):|^check:/).length, 0, 'fix=' + fix);
    must(pick(calls, /^(find|whole):/).length > 0, 'finders must run');
  }
});

test('§2 650 lines at 300 per piece: 3 find calls plus the whole-work finders, all together', async () => {
  for (const rules of [null, 'house rules']) {
    const args = A({ target: [{ path: P('a.md'), lines: 650 }], pieceLines: 300, ...(rules ? { rules } : {}) });
    const { calls } = await go(args, [{ when: /^(find|whole):/, delay: 30 }]);
    const finds = pick(calls, /^find:/);
    assert.strictEqual(finds.length, 3, 'piece finders');
    assert.strictEqual(new Set(finds.map((c) => c.label)).size, 3, 'piece ids must differ');
    same(pick(calls, /^whole:/).map((c) => c.label).sort(), rules ? ['whole:contradiction', 'whole:request', 'whole:rules', 'whole:silent-failure', 'whole:test-gaps'] : ['whole:contradiction', 'whole:request', 'whole:silent-failure', 'whole:test-gaps']);
    must(allOverlap(pick(calls, /^(find|whole):/)), 'all finders should run together (rules=' + rules + ')');
  }
});

test('§3 knock: high gets 3 refuters and needs 2 not-refuted; low gets 1; refuted gets no root or fix', async () => {
  const rules = [
    { when: /^find:/, reply: once(found([F('H', 'high', 'a.md', 5), F('L', 'low', 'a.md', 9)])) },
    { when: /^refute:/, reply: ({ opts }) => ({ refuted: opts.label.endsWith(':1'), couldNotJudge: false, evidence: QUOTE, severity: 'medium' }) },
  ];
  const a = await go(A({ fix: true }), rules);
  const ids = {};
  for (const c of pick(a.calls, /^refute:/)) { const id = c.label.split(':')[1]; ids[id] = (ids[id] || 0) + 1; }
  same(Object.values(ids).sort(), [1, 3], 'refuters per finding');
  must(statusOf(a.result, 'H') && statusOf(a.result, 'H') !== 'refuted', 'H survives with 2 of 3 not refuted, got ' + statusOf(a.result, 'H'));
  assert.strictEqual(statusOf(a.result, 'L'), 'refuted');
  assert.strictEqual(pick(a.calls, /^root:/).length, 1, 'only the survivor is rooted');
  assert.strictEqual(pick(a.calls, /^fix:/).length, 1, 'only the survivor is fixed');
  const b = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('H2', 'high')])) },
    { when: /^refute:/, reply: ({ opts }) => ({ refuted: !opts.label.endsWith(':3'), couldNotJudge: false, evidence: QUOTE, severity: 'high' }) },
  ]);
  assert.strictEqual(pick(b.calls, /^refute:/).length, 3);
  assert.strictEqual(statusOf(b.result, 'H2'), 'refuted', '1 of 3 not refuted is not enough');
  assert.strictEqual(pick(b.calls, /^(root|fix):/).length, 0);
});

// §13 X9 replaces the old "no barrier" rule (§3): within a round every finder, the retry wave included, ends before any knock starts.
test('§13 X9 no refute starts before every finder of the round has ended (replaces the §3 no-barrier test)', async () => {
  const args = A({ target: [{ path: P('a.md'), lines: 600 }] });
  const { calls } = await go(args, [
    { when: /^find:/, delay: ({ nth }) => (nth === 1 ? 10 : 250), reply: ({ nth }) => (nth === 1 ? found([F('fast')]) : EMPTY()) },
    { when: /^whole:/, delay: 10 },
  ]);
  const finders = pick(calls, /^(find|whole):/), refutes = pick(calls, /^refute:/);
  must(finders.length >= 4 && refutes.length >= 1, 'need finders and a refuter, got ' + finders.length + ' / ' + refutes.length);
  must(Math.min(...refutes.map((c) => c.startOrder)) > Math.max(...finders.map((c) => c.endOrder)), 'the first refuter must start after the slowest finder ended');
});

test('§13 X9 the retry wave of unread finders also ends before any refute starts', async () => {
  const order = [];
  const { calls } = await go(A({ target: [{ path: P('a.md'), lines: 600 }], pieceLines: 300 }), [
    { when: /^find:/, delay: ({ n }) => (n === 2 ? 120 : 5), reply: ({ opts, n }) => {
      if (!order.includes(opts.label)) order.push(opts.label);
      return order.indexOf(opts.label) === 0 ? (n === 1 ? null : EMPTY()) : (n === 1 ? found([F('late')]) : EMPTY()); // piece 1 fails first and is read in the retry wave; piece 2 finds a defect at once
    } },
  ]);
  assert.strictEqual(pick(calls, new RegExp('^' + order[0] + '$')).length, 2, 'the unread piece is retried');
  const finders = pick(calls, /^(find|whole):/), refutes = pick(calls, /^refute:/);
  must(refutes.length >= 1, 'the finding is knocked');
  must(Math.min(...refutes.map((c) => c.startOrder)) > Math.max(...finders.map((c) => c.endOrder)), 'no refute may start before the retry call has ended');
});

test('§3 two causes: different files fix together, a shared file fixes one after the other', async () => {
  for (const [name, second, together] of [['apart', 'y.md', true], ['shared', 'x.md', false]]) {
    const { calls } = await go(A({ fix: true }), [
      { when: /^find:/, reply: once(found([F('one', 'medium', 'a.md', 3), F('two', 'medium', 'a.md', 8)])) },
      { when: /^root:/, reply: ({ nth }) => rooted([P(nth === 1 ? 'x.md' : second)]) },
      { when: /^fix:/, delay: 40, reply: fixer() },
    ]);
    const fixes = pick(calls, /^fix:/);
    assert.strictEqual(fixes.length, 2, name + ': fix calls');
    assert.strictEqual(overlap(fixes[0], fixes[1]), together, name + ': fixes ' + (together ? 'should' : 'must not') + ' overlap');
  }
});

test('§3 retry only the failed piece; a second throw makes it unresolved and the run goes on', async () => {
  const two = () => ({ when: /^find:/, reply: once(found([F('one', 'medium', 'a.md', 3), F('two', 'medium', 'a.md', 8)])) });
  let victim = null;
  const a = await go(A({ fix: true }), [two(), { when: /^fix:/, reply: (ctx) => {
    victim = victim || ctx.opts.label;
    if (ctx.opts.label === victim && ctx.n === 1) throw new Error('first try fails');
    return fixer()(ctx);
  } }]);
  const counts = {};
  for (const c of a.calls) if (!/^(find|whole):/.test(c.label)) counts[c.label] = (counts[c.label] || 0) + 1;
  assert.strictEqual(counts[victim], 2, 'the failed fixer is called a second time');
  for (const [l, k] of Object.entries(counts)) if (l !== victim) assert.strictEqual(k, 1, l + ' must not be re-called');
  same(a.result.findings.map((f) => f.status), ['fixed', 'fixed']);
  const order = [];
  const b = await go(A({ fix: true }), [two(), { when: /^fix:/, reply: (ctx) => {
    if (!order.includes(ctx.opts.label)) order.push(ctx.opts.label);
    if (order.indexOf(ctx.opts.label) === 1) return fixer()(ctx);
    throw new Error('always fails');
  } }]);
  same(b.result.findings.map((f) => f.status).sort(), ['fixed', 'unresolved']);
  must(pick(b.calls, new RegExp('^' + order[0].replace(/[^\w:-]/g, '.') + '$')).length >= 2, 'the failing fixer is tried twice');
  must(VERDICTS.includes(b.result.verdict) && !['BLOCKED', 'CLEAN'].includes(b.result.verdict), 'verdict was ' + b.result.verdict);
});

test('§3 §5 stuck helper: one null piece finder is survivable, all round-1 finders null is BLOCKED', async () => {
  const args = A({ target: [{ path: P('a.md'), lines: 600 }] });
  const a = await go(args, [{ when: /^find:/, reply: ({ nth }) => (nth === 1 ? null : nth === 2 ? found([F('ok')]) : EMPTY()) }]);
  must(a.result.verdict !== 'BLOCKED', 'one null finder must not block, got ' + a.result.verdict);
  must(a.result.findings.some((f) => String(f.problem).includes('problem ok')), 'the other finder\'s finding goes through');
  must(pick(a.calls, /^root:/).length >= 1, 'the surviving finding is rooted');
  for (const [name, reply] of [['null', null], ['throw', () => { throw new Error('down'); }]]) {
    const b = await go(args, [{ when: /^(find|whole):/, reply }]);
    assert.strictEqual(b.result.verdict, 'BLOCKED', 'every finder ' + name + ' -> BLOCKED');
    must(typeof b.result.error === 'string' && b.result.error.length > 0, 'BLOCKED carries an error');
  }
});

test('§9 M4 five causes in one round: all rooted that round, at most 3 at once as a pool (no barrier), no waiting: log', async () => {
  const five = Array.from({ length: 5 }, (_, i) => F('w' + i, 'medium', 'a.md', i + 1));
  const { calls, logs } = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found(five, five.map((f, i) => ({ name: 'wc-' + i, members: [i] })))) },
    { when: /^join:/, reply: ({ prompt }) => ({ causes: idsIn(prompt).map((id, i) => ({ name: 'wc-' + i, findingIds: [id] })) }) },
    { when: /^root:/, delay: ({ nth }) => (nth === 1 ? 150 : 15) },
  ]);
  const roots = byStart(pick(calls, /^root:/)), round2 = byStart(pick(calls, /^whole:request$/))[1];
  assert.strictEqual(roots.length, 5, 'every cause is rooted once');
  must(!round2 || roots.every((c) => c.startOrder < round2.startOrder), 'all five are rooted in round 1');
  must(maxActive(roots) <= 3, 'never more than 3 roots at once, got ' + maxActive(roots));
  must(roots[3].startOrder < roots[0].endOrder, 'a pool, not chunks: the 4th root starts while the slow first one still runs');
  must(!logs.some((l) => /^waiting:/.test(l)), 'no waiting: line: ' + JSON.stringify(logs));
});

// A run that never closes: 3 findings in round 1, fixer closes 1 in round 1 and 1 in round 2, then none.
const neverClosing = (extra = []) => [
  ...extra,
  { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('a', 'medium', 'a.md', 1), F('b', 'medium', 'a.md', 2), F('c', 'medium', 'a.md', 3)]) : EMPTY()) },
  { when: /^fix:/, reply: (ctx) => fixed({ changed: own(ctx.opts.label), status: ctx.nthInRound === 1 && ctx.round <= 2 ? 'fixed' : 'unresolved' }) },
  { when: /^council:/, delay: 25 },
];
function councilShape(calls, r) {
  const cc = pick(calls, /^council:/);
  assert.strictEqual(cc.length, 10, 'council calls: 9 plus the chair');
  const st = (s) => cc.filter((c) => c.label.split(':')[2] === s);
  const [pos, chal, conv] = ['position', 'challenge', 'converge'].map(st);
  for (const [s, xs] of [['position', pos], ['challenge', chal], ['converge', conv]]) {
    same(xs.map((c) => c.label.split(':')[1]).sort(), ['design', 'risk', 'testing'], s + ' lenses');
    must(allOverlap(xs), s + ' calls should run together');
  }
  must(Math.max(...pos.map((c) => c.endOrder)) < Math.min(...chal.map((c) => c.startOrder)), 'every position ends before any challenge starts');
  must(Math.max(...chal.map((c) => c.endOrder)) < Math.min(...conv.map((c) => c.startOrder)), 'every challenge ends before any converge starts');
  for (const c of chal) for (const l of ['design', 'risk', 'testing']) must(r.prompts[c.label][0].includes('POS-' + l), c.label + ' prompt should hold the ' + l + ' position');
  const chair = st('synthesize');
  assert.strictEqual(chair.length, 1, 'one chair call');
  assert.strictEqual(chair[0].label, 'council:chair:synthesize');
  assert.strictEqual(chair[0].agentType, 'jx-council');
  must(chair[0].startOrder > Math.max(...conv.map((c) => c.endOrder)), 'the chair comes after every converge call');
  return cc;
}

// Jackson 2026-11-05: "3 rounds, then re-plan once" (was: 3 rounds, council, 3 more rounds, GAVE_UP).
test('§4 findings never close: 3 rounds, the council meets in round 3 with no fix after it, REPLAN with a report', async () => {
  const { result, calls, r } = await go(A({ fix: true }), neverClosing());
  const cc = councilShape(calls, r);
  const wr = roundStarts(calls);
  assert.strictEqual(wr.length, 3, 'find rounds');
  must(Math.min(...cc.map((c) => c.startOrder)) > wr[2].startOrder, 'council comes after round 3 starts');
  must(pick(calls, /^fix:/).some((c) => c.startOrder < wr[2].startOrder), 'fixing happens in rounds 1 and 2');
  assert.strictEqual(pick(calls, /^fix:/).filter((c) => c.startOrder > wr[2].startOrder).length, 0, 'no fix call in the last round');
  assert.strictEqual(result.verdict, 'REPLAN');
  assert.strictEqual(result.rounds, 3);
  assert.strictEqual(result.curve.length, 3);
  for (const k of ['confirmed', 'possible', 'ruledOut', 'unclear']) must(result.report && k in result.report, 'report.' + k);
});

test('§4 early council: round 2 open count not below round 1 means council right after round 2', async () => {
  const { result, calls, r } = await go(A({ fix: true }), [
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('a', 'medium', 'a.md', 1), F('b', 'medium', 'a.md', 2)]) : nth === 2 ? found([F('new', 'medium', 'a.md', 9)]) : EMPTY()) },
    { when: /^fix:/, reply: fixed({ status: 'unresolved' }) },
    { when: /^council:/, delay: 25 },
  ]);
  const cc = councilShape(calls, r);
  const wr = roundStarts(calls);
  const first = Math.min(...cc.map((c) => c.startOrder));
  assert.strictEqual(wr.filter((c) => c.startOrder < first).length, 2, 'rounds before the council');
  must(wr.filter((c) => c.startOrder > first).length <= 1, 'at most 1 round after the council (the ceiling is 3 rounds)');
  must(wr.length <= 3, 'ceiling of 3 rounds');
  assert.strictEqual(result.verdict, 'REPLAN', 'findings a and b stayed open in all 3 rounds');
});

test('§4 a finding first seen in round 2 and open in rounds 2-3 only is not stuck: GAVE_UP, stuck [] (Jackson: "3 rounds, then re-plan once"; re-plan needs the same finding open in all 3)', async () => {
  const { result } = await go(A({ fix: true }), [
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('a', 'medium', 'a.md', 1)]) : nth === 2 ? found([F('late', 'medium', 'a.md', 9)]) : EMPTY()) },
    { when: /^fix:/, reply: ({ prompt, opts }) => (/problem a\b/.test(prompt) ? fixed({ changed: own(opts.label) }) : fixed({ status: 'unresolved', changed: own(opts.label) })) },
  ]);
  assert.strictEqual(result.rounds, 3);
  assert.strictEqual(result.verdict, 'GAVE_UP', 'late was open in rounds 2 and 3 only');
  assert.strictEqual(JSON.stringify(result.stuck), '[]');
});

test('§4 §9 report-only: no fixer, council or after-check; REPORTED with proposals', async () => {
  const mkRules = () => [{ when: /^find:/, reply: once(found([F('p1', 'medium', 'a.md', 1), F('p2', 'medium', 'a.md', 2)])) }];
  for (const kind of ['writing', 'built']) {
    const { result, calls } = await go(A({ kind, ...(kind === 'built' ? { check: 'run-check' } : {}) }), mkRules());
    assert.strictEqual(result.verdict, 'REPORTED', kind);
    assert.strictEqual(result.rounds, 1);
    assert.strictEqual(calls.filter((c) => ['jx-fixer', 'jx-council'].includes(c.agentType)).length, 0, kind + ': fixer/council');
    assert.strictEqual(pick(calls, /^(fix|council):|^check:after:|^check:.+:(before|after)$/).length, 0, kind);
    must(calls.filter((c) => c.agentType === 'jx-runner').every((c) => /^check:r\d+$/.test(c.label)), kind + ': only the round check may use the runner');
    const live = result.findings.filter((f) => f.status !== 'refuted');
    must(live.length === 2 && live.every((f) => typeof f.proposal === 'string' && f.proposal.length > 0), kind + ': findings carry a proposal');
  }
  const b = await go(A({ kind: 'built' }), []); // built, report-only, no check command: allowed, no runner call
  must(b.result.verdict !== 'BLOCKED', 'built + no fix + no check must not be BLOCKED');
  assert.strictEqual(pick(b.calls, /^check:/).length, 0);
});

test('§2 round check: built with a check command runs check:r<round> first and feeds piece finders its result', async () => {
  const rules = [{ when: /^check:r/, reply: { exitCode: 3, output: 'CHECKOUT-XYZ' } }];
  const a = await go(A({ kind: 'built', check: 'run-check', target: [{ path: P('a.md'), lines: 600 }] }), rules);
  const rc = pick(a.calls, /^check:r\d+$/);
  same(rc.map((c) => c.label), ['check:r1']);
  assert.strictEqual(rc[0].agentType, 'jx-runner');
  assert.strictEqual(rc[0].startOrder, Math.min(...a.calls.map((c) => c.startOrder)), 'the round check starts first');
  for (const c of pick(a.calls, /^find:/)) must(a.r.prompts[c.label][0].includes('CHECKOUT-XYZ'), c.label + ' prompt should hold the check output');
  for (const args of [A(), A({ kind: 'built' })]) assert.strictEqual(pick((await go(args)).calls, /^check:/).length, 0, 'no round check without built + check');
  const b = await go(A({ kind: 'built', check: 'run-check', fix: true }), neverClosing());
  // 2026-11-06 (Jackson: skip the duplicate test run): a round that starts right after a round whose after-check ran, with nothing changed since, reuses that result instead of a new check:r call.
  const startedRounds = roundStarts(b.calls).length, afters = pick(b.calls, /^check:after:r\d+$/).length;
  must(pick(b.calls, /^check:r\d+$/).length >= startedRounds - afters, 'every find round has its own check or the last round\'s after-check');
});

// §9 M2: "before" is the round check; no per-cause before/after call; one check:after:r<round> after ALL fixes of the round.
const m2Rules = (before, after, two = [F('m1', 'medium', 'a.md', 1), F('m2', 'medium', 'a.md', 2)]) => [
  { when: /^find:/, reply: once(found(two)) },
  { when: /^fix:/, delay: 20, reply: ({ opts }) => fixed({ changed: uniq(opts) }) },
  { when: /^check:r\d+$/, reply: ({ opts }) => (opts.label === 'check:r1' ? before : { exitCode: 0, output: 'round check passes' }) },
  { when: /^check:after:/, reply: after },
];
const BUILT = (o = {}) => A({ kind: 'built', check: 'run-check', fix: true, ...o });

test('§9 M2 built + fix: round check is the "before", ONE check:after:r1 follows all fixes; exit 0 keeps both fixed', async () => {
  const { result, calls } = await go(BUILT(), m2Rules({ exitCode: 1, output: 'two tests fail' }, { exitCode: 0, output: 'green' }));
  assert.strictEqual(pick(calls, /^check:after:r1$/).length, 1, 'one after-check for two fixes');
  assert.strictEqual(pick(calls, /^check:c\d|:(before|after)$/).length, 0, 'no per-cause before/after call');
  const rc = pick(calls, /^check:r1$/)[0], fx = pick(calls, /^fix:c1-/), af = pick(calls, /^check:after:r1$/)[0];
  must(fx.length === 2 && rc.endOrder < Math.min(...fx.map((c) => c.startOrder)), 'round check ends before any fix starts');
  must(af.startOrder > Math.max(...fx.map((c) => c.endOrder)), 'the after-check starts after every fix of the round ended');
  same(['m1', 'm2'].map((t) => statusOf(result, t)), ['fixed', 'fixed']);
  assert.strictEqual(result.verdict, 'CLEAN');
});

test('§9 M2 a failing after-check, or a runner that did not run, unresolves every fix of the round', async () => {
  const bad = { exitCode: 1, output: 'still red' };
  for (const [name, after] of [['non-zero', bad], ['no exit code', { output: 'no number here' }], ['ran false', { exitCode: 0, ran: false, output: 'green but never executed' }]]) {
    const { result, calls } = await go(BUILT(), m2Rules({ exitCode: 1, output: 'red' }, after));
    assert.strictEqual(pick(calls, /^check:after:r1$/).length, 1, name + ': one after-check in round 1');
    same(['m1', 'm2'].map((t) => statusOf(result, t)), ['unresolved', 'unresolved'], name);
    assert.notStrictEqual(result.verdict, 'CLEAN', name);
  }
});

test('§9 M2 a passing round check still sends the cause to its fixer, with the round-check result and the new-test text (2026-11-06: replaces the "add a check" text)', async () => {
  const mk = (code) => [{ when: /^find:/, reply: once(found([F('pc')])) }, { when: /^check:r1$/, reply: { exitCode: code, output: 'RC-OUT-' + code } }];
  const pass = await go(BUILT(), mk(0));
  const fx = pick(pass.calls, /^fix:/);
  must(fx.length >= 1, 'the fixer is still called when the round check passed');
  const p = pass.r.prompts[fx[0].label][0];
  must(p.includes('RC-OUT-0'), 'fixer prompt holds the round-check result');
  must(/new test was written before your fix/i.test(p) && /do not add another check/i.test(p), 'fixer prompt names the new test (2026-11-06: it replaces "add a check") and says not to add another check');
  must(!/add or extend a check/i.test(p), 'fixer prompt no longer says to add a check');
  const fail = await go(BUILT(), mk(1));
  const f2 = pick(fail.calls, /^fix:/);
  must(f2.length >= 1 && fail.r.prompts[f2[0].label][0].includes('RC-OUT-1'), 'a failing round check goes to the fixer too');
});

// Replaces the old rule (round 2 re-read the changed pieces, the pieces beside open findings, and every whole-work lens). Jackson, 2026-11-06: "Rounds 2 and 3 review only what changed since the last round, not the whole file again."
test('§3 (2026-11-06) round 2 reads only the lines the fix changed: not the unchanged files, not the pieces beside an open finding, no lens; a round after no change reads nothing', async () => {
  const target = [{ path: P('a.md'), lines: 900 }];
  for (const [bad, fx, want] of [['a.md', fixed({ changed: [P('a.md')], changedLines: [{ path: P('a.md'), from: 100, to: 104 }] }), 1], ['a.md', fixed({ status: 'unresolved', changed: [], changedLines: [] }), 0]]) {
    let served = false;
    const { calls, r } = await go(A({ target, fix: true }), [
      { when: /^find:/, reply: ({ prompt }) => { if (prompt.includes(P(bad)) && !served) { served = true; return found([F('x', 'medium', bad)]); } return EMPTY(); } },
      { when: /^fix:/, reply: fx },
    ]);
    const later = pick(calls, /^find:/).filter((c) => !/^find:p\d+$/.test(c.label));
    assert.strictEqual(later.length, want, bad + ': round-2 finders');
    if (want) must(r.prompts[later[0].label][0].includes('Your range: ' + P(bad) + ' lines 100 to 104'), bad + ': the range line');
    assert.strictEqual(pick(calls, /^find:p\d+$/).length, 3, bad + ': each piece is read once, in round 1');
    assert.strictEqual(pick(calls, /^whole:/).length, 4, bad + ': each lens runs once, in round 1');
  }
});

test('§2 §9 every call has model sonnet, a contract agentType, a contract label, a phase and a schema', async () => {
  const { calls, r } = await go(A({ kind: 'built', check: 'run-check', fix: true, rules: 'house rules' }), neverClosing([
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('h', 'high', 'a.md', 1), F('m', 'medium', 'a.md', 2), F('z', 'medium', 'a.md', 3)]) : EMPTY()) },
  ]));
  const shape = {
    find: ['jx-finder', /^find:.+/], whole: ['jx-finder', /^whole:(request|contradiction|rules|silent-failure|test-gaps)$/],
    refute: ['jx-refuter', /^refute:R\d+-\d+:[1-3]$/], join: ['jx-investigator', /^join:r\d+$/], dedupe: ['jx-investigator', /^dedupe:r\d+$/], root: ['jx-investigator', /^root:.+/],
    fix: ['jx-fixer', /^fix:.+/], newtest: ['jx-fixer', /^newtest:c\d+-(\d+|council)$/], testfail: ['jx-runner', /^testfail:c\d+-(\d+|council)$/], testpass: ['jx-runner', /^testpass:c\d+-(\d+|council)$/], check: ['jx-runner', /^check:(r\d+|after:r\d+)$/],
    featurecheck: ['jx-refuter', /^featurecheck:c\d+-(\d+|council)$/],   // 2026-11-06 real check (label is mine)
    council: ['jx-council', /^council:((design|risk|testing):(position|challenge|converge)|chair:synthesize)$/],
  };
  const seen = new Set();
  for (const c of calls) {
    const s = shape[stepOf(c.label)];
    must(s, 'unknown label ' + c.label);
    seen.add(stepOf(c.label));
    assert.strictEqual(c.model, 'sonnet', c.label + ' model');
    assert.strictEqual(c.agentType, s[0], c.label + ' agentType');
    must(s[1].test(c.label), 'label does not match its contract pattern: ' + c.label);
    must(typeof c.phase === 'string' && c.phase.length > 0, c.label + ' needs a phase');
  }
  for (const o of r.opts) must(o.schema && typeof o.schema === 'object', o.label + ' needs a schema');
  same([...seen].sort(), Object.keys(shape).sort(), 'the scenario should exercise every step');
  must(calls.some((c) => /^check:after:r\d+$/.test(c.label)) && calls.some((c) => /^check:r\d+$/.test(c.label)), 'both check kinds');
  must(calls.some((c) => c.label === 'council:chair:synthesize'), 'the chair call');
});

test('§4 never more than 3 find rounds plus 1 council, whatever the responder does', async () => {
  const variants = {
    'new finding every call, fixes succeed': (k) => [{ when: /^(find|whole):/, reply: () => found([F('k' + ++k.n, 'medium', 'a.md', k.n)]) }],
    'new finding every call, fixes unresolved': (k) => [{ when: /^(find|whole):/, reply: () => found([F('k' + ++k.n, 'high', 'a.md', k.n)]) }, { when: /^fix:/, reply: fixed({ status: 'unresolved' }) }],
    'new finding every call, fixes declined': (k) => [{ when: /^(find|whole):/, reply: () => found([F('k' + ++k.n, 'medium', 'a.md', k.n)]) }, { when: /^fix:/, reply: fixed({ status: 'declined' }) }],
  };
  for (const [name, mk] of Object.entries(variants)) {
    const { result, calls } = await go(A({ fix: true }), mk({ n: 0 }));
    must(pick(calls, /^whole:request$/).length <= 3, name + ': find rounds ' + pick(calls, /^whole:request$/).length);
    must(pick(calls, /^council:/).length <= 10, name + ': council calls');
    must(result.rounds <= 3, name + ': rounds ' + result.rounds);
    must(VERDICTS.includes(result.verdict), name + ': verdict ' + result.verdict);
    must(result.verdict !== 'GAVE_UP' || pick(calls, /^council:/).length === 10, name + ': GAVE_UP without a council (the whole packet must be reviewed before giving up)');
  }
});

test('§4 report-only roots every cause (at most 3 at once), so every live finding carries a proposal', async () => {
  const five = Array.from({ length: 5 }, (_, i) => F('ro' + i, 'medium', 'a.md', i + 1));
  const { result, calls } = await go(A(), [
    { when: /^find:/, reply: once(found(five, five.map((f, i) => ({ name: 'rc-' + i, members: [i] })))) },
    { when: /^join:/, reply: ({ prompt }) => ({ causes: idsIn(prompt).map((id, i) => ({ name: 'rc-' + i, findingIds: [id] })) }) },
    { when: /^root:/, delay: 20 },
  ]);
  const roots = pick(calls, /^root:/);
  assert.strictEqual(roots.length, 5, 'every cause is rooted');
  must(maxActive(roots) <= 3, 'never more than 3 roots at once, got ' + maxActive(roots));
  assert.strictEqual(result.verdict, 'REPORTED');
  const live = result.findings.filter((f) => f.status !== 'refuted');
  must(live.length === 5 && live.every((f) => typeof f.proposal === 'string' && f.proposal.length > 0), 'every live finding carries a proposal');
});

test('§5 CLEAN is refused while any finding is unresolved', async () => {
  for (const [name, reply] of [['refuter null', null], ['refuter throws', () => { throw new Error('down'); }]]) {
    const { result } = await go(A(), [{ when: /^find:/, reply: once(found([F('u')])) }, { when: /^refute:/, reply }]);
    assert.strictEqual(statusOf(result, 'u'), 'unresolved', name);
    assert.notStrictEqual(result.verdict, 'CLEAN', name);
    for (const f of result.findings) must(result.verdict !== 'CLEAN' || !['open', 'unresolved'].includes(f.status), name + ': CLEAN with a live finding');
  }
  const { result } = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('u2')])) }, { when: /^refute:/, reply: null }]);
  assert.notStrictEqual(result.verdict, 'CLEAN', 'fix mode, refuter null');
});

test('§6 workflow.js has no clock, randomness, local names, paths or models other than sonnet and haiku', async () => {
  const src = fs.readFileSync(SCRIPT, 'utf8');
  for (const re of [/Date\.now/, /Math\.random/, /(^|[^.\w])Date\s*\(\s*\)/]) must(!re.test(src), 'forbidden pattern ' + re);
  for (const w of ['/Us' + 'ers/', 'jax' + 'andre', 'sap' + 'ient', 'emp' + 'iric', 'ae' + 'gis', 'dom' + 'ini']) must(!src.toLowerCase().includes(w.toLowerCase()), 'forbidden word: ' + w);
  const models = [...src.matchAll(/\bmodel\s*:\s*(['"`])([^'"`]*)\1/g)].map((m) => m[2]);
  must(models.length > 0 && models.every((m) => m === 'sonnet' || m === 'haiku'), 'every literal model must be sonnet or haiku, found ' + JSON.stringify(models));
  must(!/\b(opus|fable)\b/i.test(src), 'no other model name');
});

test('§4 §12 X3 every open finding declined with a proposal gives WAITING_ON_OWNER at once when nothing changed; declined with changes gets the after-check and another find round first', async () => {
  const { result, calls } = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('d')])) },
    { when: /^fix:/, reply: fixed({ status: 'declined', changed: [], proposal: 'ask the owner to pick' }) },
  ]);
  assert.strictEqual(result.verdict, 'WAITING_ON_OWNER');
  assert.strictEqual(result.rounds, 1);
  assert.strictEqual(statusOf(result, 'd'), 'declined');
  assert.strictEqual(pick(calls, /^council:/).length, 0, 'no council call');
  // The same decline, but the fixer reported a changed path (first fix call only): the run may not stop in that round.
  const b = await go(BUILT(), [
    { when: /^find:/, reply: once(found([F('d2')])) },
    { when: /^fix:/, reply: ({ nth }) => fixed({ status: 'declined', changed: nth === 1 ? [P('a.md')] : [], proposal: 'ask the owner to pick' }) },
  ]);
  assert.strictEqual(pick(b.calls, /^check:after:r1$/).length, 1, 'declined with a changed path still gets the after-check');
  must(batches(b.calls).length >= 2, 'declined with a changed path is followed by another find round, got ' + batches(b.calls).length);
  must(b.result.rounds >= 2, 'rounds ' + b.result.rounds);
  assert.strictEqual(b.result.verdict, 'WAITING_ON_OWNER', 'once a round changes nothing the owner wait may be returned');
});

test('§3 §9 H5 seen findings (not fixed) are not raised again; FIX FAILED ones are', async () => {
  const again = (mark) => [
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('s')]) : nth === 2 ? found([mark ? { ...F('s'), problem: 'FIX FAILED: problem s' } : F('s')]) : EMPTY()) },
    { when: /^fix:/, reply: mark ? fixed({ changed: [P('a.md')] }) : fixed({ status: 'unresolved' }) },
  ];
  const a = await go(A({ fix: true }), again(false));
  must(a.result.findings.length >= 1 && a.result.findings.every((f) => /^R1-\d+$/.test(f.id)), 'a seen finding must not get a new id: ' + JSON.stringify(a.result.findings.map((f) => f.id)));
  assert.strictEqual(pick(a.calls, /^refute:R2-/).length, 0, 'no refuter for a seen finding');
  const b = await go(A({ fix: true }), again(true));
  must(b.result.findings.some((f) => /^R2-\d+$/.test(f.id) && String(f.problem).startsWith('FIX FAILED:')), 'a FIX FAILED finding is raised as new: ' + JSON.stringify(b.result.findings.map((f) => [f.id, f.problem])));
});

test('§2 a finding with an empty failure is dropped', async () => {
  const { result, calls } = await go(A(), [{ when: /^find:/, reply: once(found([{ ...F('e'), failure: '' }])) }]);
  must(!result.findings.some((f) => String(f.problem).includes('problem e')), 'the finding must not be in the result');
  assert.strictEqual(pick(calls, /^refute:/).length, 0, 'no refuter for a dropped finding');
  assert.strictEqual(result.verdict, 'CLEAN');
});

test('§3 a weak root is still fixed', async () => {
  const { calls } = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('w')])) },
    { when: /^root:/, reply: { ...rooted([P('x.md')]), grade: 'weak' } },
  ]);
  assert.strictEqual(pick(calls, /^root:/).length, 1, 'the cause is rooted');
  must(pick(calls, /^fix:/).length >= 1, 'a fix call still happens for a weak root');
});

// ---- Repair round 1 (contract §9): one test per review finding ----

test('§9 H1 a finder that never returned is not a clean read: no CLEAN, BLOCKED names the missing labels', async () => {
  const big = (fix) => A({ fix, target: [{ path: P('a.md'), lines: 900 }], pieceLines: 300 });
  for (const fix of [false, true]) {
    const order = [];
    const { result } = await go(big(fix), [failFirst(2, order)]); // pieces 1 and 2 return null every time, piece 3 returns nothing
    assert.strictEqual(order.length, 3, 'three pieces');
    assert.strictEqual(result.verdict, 'BLOCKED', 'fix=' + fix + ', got ' + result.verdict);
    const err = String(result.error);
    must(err.includes(order[0]) && err.includes(order[1]), 'error names both missing pieces: ' + err);
    must(!err.includes(order[2]), 'error does not name the piece that did return: ' + err);
    must(result.rounds === 1, '2026-11-06 (Retry once, then block): nothing unread is carried to another round, rounds=' + result.rounds + ', fix=' + fix);
  }
  const b = await go(A(), [{ when: 'whole:request', reply: null }]); // a lens that never returns
  assert.strictEqual(b.result.verdict, 'BLOCKED');
  must(String(b.result.error).includes('whole:request'), 'error names whole:request: ' + b.result.error);
});

test('§9 H2 a finder that opened nothing, or not its own piece, counts as missing', async () => {
  for (const fix of [false, true]) {
    const a = await go(A({ fix }), [{ when: /^(find|whole):/, reply: NOTHING_OPENED() }]);
    assert.strictEqual(a.result.verdict, 'BLOCKED', 'every finder opened nothing, fix=' + fix + ', got ' + a.result.verdict);
  }
  const order = [];
  const b = await go(A({ target: [{ path: P('a.md'), lines: 600 }] }), [{ when: /^find:/, reply: ({ opts }) => { if (!order.includes(opts.label)) order.push(opts.label); return order.indexOf(opts.label) === 0 ? { findings: [], opened: [P('other.md')], causes: [] } : EMPTY(); } }]);
  assert.strictEqual(b.result.verdict, 'BLOCKED', 'piece 1 opened another file');
  must(String(b.result.error).includes(order[0]) && !String(b.result.error).includes(order[1]), 'error names only piece 1: ' + b.result.error);
  const c = await go(A(), [{ when: 'whole:request', reply: NOTHING_OPENED() }]);
  assert.strictEqual(c.result.verdict, 'BLOCKED', 'a whole-work finder with an empty opened list');
  must(String(c.result.error).includes('whole:request'), 'error names whole:request: ' + c.result.error);
});

test('§9 H3 a refuter that could not judge never knocks a finding down: unresolved, then re-knocked', async () => {
  const cant = { refuted: true, couldNotJudge: true, evidence: 'could not open ' + P('a.md'), severity: 'high' };
  const denied = { refuted: true, couldNotJudge: false, evidence: 'could not open ' + P('a.md') + ': permission denied', severity: 'high' };
  for (const [name, reply] of [['couldNotJudge', cant], ['refuted with "could not open"', denied]]) {
    const { result } = await go(A(), [{ when: /^find:/, reply: once(found([F('j', 'high')])) }, { when: /^refute:/, reply }]);
    assert.strictEqual(statusOf(result, 'j'), 'unresolved', name);
    assert.notStrictEqual(result.verdict, 'CLEAN', name);
  }
  let k = 0;
  const b = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('j2', 'low')])) },
    { when: /^refute:/, reply: () => (++k === 1 ? cant : { refuted: false, couldNotJudge: false, evidence: '/work/a.md:5 the cited lines show it', severity: 'low' }) }]);
  assert.strictEqual(k, 2, 'the unjudged finding is knocked again next round (one refuter per knock for low)');
  assert.strictEqual(statusOf(b.result, 'j2'), 'fixed');
});

test('§9 H4 "fixed" needs a real change inside the root: empty changed or a path outside after normalising is unresolved', async () => {
  const one = (changed) => go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('h4')])) }, { when: /^fix:/, reply: fixed({ changed }) }]);
  const empty = await one([]);
  assert.strictEqual(statusOf(empty.result, 'h4'), 'unresolved', 'changed [] is not a fix');
  assert.notStrictEqual(empty.result.verdict, 'CLEAN');
  for (const bad of [ROOT + '/../etc/hosts', '//etc/hosts', P('sub/../../etc/x.md')]) {
    const { result } = await one([bad]);
    assert.strictEqual(statusOf(result, 'h4'), 'unresolved', bad);
    assert.notStrictEqual(result.verdict, 'CLEAN', bad);
    must(/changed outside the work folder/i.test(JSON.stringify(result.findings)), bad + ': finding should say "changed outside the work folder"');
  }
  assert.strictEqual(statusOf((await one([P('sub/../a.md')])).result, 'h4'), 'fixed', 'a ".." that stays inside the root is fine');
});

test('§9 H4 every changed file is re-checked next round; a changed file that is not a target becomes a new target', async () => {
  const { calls, r } = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('nt')])) }, { when: /^fix:/, reply: fixed({ changed: [P('new.md')] }) }]);
  const b = batches(calls);
  must(b.length >= 2, 'needs a second round');
  const first = pick(b[0], /^find:/).map((c) => c.label);
  const added = pick(b[1], /^find:/).filter((c) => !first.includes(c.label));
  must(added.length === 1 && r.prompts[added[0].label].some((p) => p.includes(P('new.md'))), 'one new piece finder for new.md in round 2');
});

test('§9 H5 a repeat of a fixed finding becomes a new open FIX FAILED record, whatever the finder wrote', async () => {
  const { result } = await go(A({ fix: true }), [
    { when: /^find:/, reply: ({ nth }) => (nth <= 2 ? found([F('h5')]) : EMPTY()) }, // round 2 repeats it with no prefix
    { when: /^fix:/, reply: ({ nth }) => (nth === 1 ? fixed() : fixed({ status: 'unresolved' })) },
  ]);
  must(result.findings.some((f) => /^R2-\d+$/.test(f.id) && String(f.problem).startsWith('FIX FAILED: ')), 'new FIX FAILED record: ' + JSON.stringify(result.findings.map((f) => [f.id, f.problem, f.status])));
  assert.notStrictEqual(result.verdict, 'CLEAN');
});

test('§9 M1 two fixers that changed the same file: the later one is unresolved and the file is re-checked; fixer prompts list their files', async () => {
  const { result, calls, r } = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('s1', 'medium', 'a.md', 1), F('s2', 'medium', 'a.md', 2)])) },
    { when: /^root:/, reply: ({ nth }) => rooted([P(nth === 1 ? 'x.md' : 'y.md')]) },
    { when: /^fix:/, delay: 30, reply: ({ round }) => (round <= 1 ? fixed({ changed: [P('c.md')] }) : fixed({ status: 'unresolved' })) },
  ]);
  same(result.findings.map((f) => f.status).sort(), ['fixed', 'unresolved'], 'one of the two fixes is kept');
  for (const c of pick(calls, /^fix:/)) { const p = r.prompts[c.label][0]; must(/files you may change/i.test(p) && (p.includes(P('x.md')) || p.includes(P('y.md'))), c.label + ' prompt lists its files'); }
  const b = batches(calls);
  must(b.length >= 2 && pick(b[1], /^find:/).some((c) => r.prompts[c.label].some((p) => p.includes(P('c.md')))), 'c.md is re-checked in round 2');
});

// Jackson, 2026-11-06, "Ask once, then me": after two throws the run stops at him (no whole-file read next round); the retry prompt still warns.
test('§9 M3 a fixer that throws: the follow-up prompt warns files may already be edited; after two throws the run stops at Jackson and no file is read whole', async () => {
  const target = [{ path: P('a.md'), lines: 300 }];
  const { calls, r } = await go(A({ target, fix: true }), [
    { when: /^find:/, reply: once(found([F('t3', 'medium', 'a.md', 3)])) },
    { when: /^root:/, reply: rooted([P('b.md')]) },
    { when: /^fix:/, reply: () => { throw new Error('out of turns'); } },
  ]);
  const fx = pick(calls, /^fix:/)[0].label, ps = r.prompts[fx];
  must(ps.length >= 2, 'fixer is retried');
  must(!/earlier attempt/i.test(ps[0]), 'first prompt has no warning');
  must(/earlier attempt may already have changed these files/i.test(ps[1]) && /read them first/i.test(ps[1]), 'retry prompt warns: ' + ps[1].slice(0, 300));
  assert.strictEqual(laterFinders(calls).length, 0, 'no whole-file read');
});

test('§9 M4 twelve causes are all rooted in round 1, at most 3 at once; no council when nothing failed', async () => {
  const twelve = Array.from({ length: 12 }, (_, i) => F('t' + i, 'medium', 'a.md', i + 1));
  const { result, calls, logs } = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found(twelve, twelve.map((f, i) => ({ name: 'tc-' + i, members: [i] })))) },
    { when: /^root:/, delay: 15 },
    { when: /^fix:/, reply: ({ opts }) => fixed({ changed: uniq(opts) }) },
  ]);
  const roots = pick(calls, /^root:/), round2 = byStart(pick(calls, /^whole:request$/))[1];
  assert.strictEqual(roots.length, 12, 'every cause rooted once');
  must(!round2 || roots.every((c) => c.startOrder < round2.startOrder), 'all twelve rooted in round 1');
  must(maxActive(roots) <= 3, 'never more than 3 roots at once, got ' + maxActive(roots));
  must(!logs.some((l) => /^waiting:/.test(l)), 'no waiting: line');
  assert.strictEqual(pick(calls, /^council:/).length, 0, 'council is not called when no fix failed');
  assert.strictEqual(result.verdict, 'CLEAN');
});

test('§9 M5 the REPLAN report lists the declined findings with their proposals under needsOwner', async () => {
  const { result } = await go(A({ fix: true }), [
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('dec', 'medium', 'a.md', 1), F('unr', 'medium', 'a.md', 2)]) : EMPTY()) },
    // decided by the finding in the prompt, so it holds in every round
    { when: /^fix:/, reply: ({ prompt, opts }) => (/problem dec/.test(prompt) ? fixed({ status: 'declined', changed: own(opts.label), proposal: 'ASK-OWNER-PROPOSAL' }) : fixed({ status: 'unresolved', changed: own(opts.label) })) },
  ]);
  assert.strictEqual(result.verdict, 'REPLAN', "'unr' stays open in all 3 rounds");
  must(result.report && Array.isArray(result.report.needsOwner), 'report.needsOwner');
  must(JSON.stringify(result.report.needsOwner).includes('ASK-OWNER-PROPOSAL'), 'the declined finding and its proposal are under needsOwner');
});

test('§9 M6 a changed path spelled with "//" still re-checks its changed range; the last piece runs to the end of the file', async () => {
  const args = A({ fix: true, target: [{ path: P('a.md'), lines: 650 }], pieceLines: 300 });
  const { calls, r } = await go(args, [{ when: /^find:/, reply: once(found([F('sl', 'medium', 'a.md', 5)])) }, { when: /^fix:/, reply: fixed({ changed: [ROOT + '//a.md'] }) }]);
  const b = batches(calls);
  assert.strictEqual(pick(b[0], /^find:/).length, 3, 'three pieces in round 1');
  assert.strictEqual(pick(b[1] || [], /^find:/).length, 1, 'the "//" path is normalised, so the changed range of a.md is re-checked');
  must(r.prompts[pick(b[1], /^find:/)[0].label][0].includes('Your range: ' + P('a.md') + ' lines 1 to 3'), 'the range is on /work/a.md');
  const last = byStart(pick(b[0], /^find:/))[2].label;
  must(/to the end of the file/i.test(r.prompts[last][0]), 'last piece prompt says "to the end of the file"');
});

test('§9 M7 council: the chair reads the three converge results after all of them, and the root it picks is the one fixed', async () => {
  const conv = (l) => ({ root: 'ROOT-' + l, fixPlan: 'PLAN-' + l, files: note([P('council-' + l + '.md')]) });
  // Fixes that never hold: the open count does not fall in round 2, so the council meets after round 2 and its fix runs in round 2.
  const { calls, r } = await go(A({ fix: true }), [
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('a', 'medium', 'a.md', 1), F('b', 'medium', 'a.md', 2), F('c', 'medium', 'a.md', 3)]) : EMPTY()) },
    { when: /^fix:/, reply: fixed({ status: 'unresolved' }) },
    { when: /^council:[a-z]+:converge$/, reply: ({ opts }) => conv(opts.label.split(':')[1]) },
    { when: 'council:chair:synthesize', reply: conv('risk') },
  ]);
  const syn = pick(calls, /^council:chair:synthesize$/), convs = pick(calls, /:converge$/);
  assert.strictEqual(syn.length, 1, 'one chair call');
  must(syn[0].startOrder > Math.max(...convs.map((c) => c.endOrder)), 'chair after every converge');
  for (const l of ['design', 'risk', 'testing']) must(r.prompts['council:chair:synthesize'][0].includes('ROOT-' + l), 'chair prompt holds the ' + l + ' root');
  const cf = pick(calls, /^fix:c\d+-council$/)[0];
  must(cf, 'the council root goes to a fixer as cause c<round>-council');
  const fp = r.prompts[cf.label][0];
  must(fp.includes('ROOT-risk') && !fp.includes('ROOT-design') && !fp.includes('ROOT-testing'), 'the fixer gets the chair\'s pick (risk), not the first lens');
});

test('§9 L1 pieceLines below 50 is floored to 50; more than 200 pieces is BLOCKED "work too large for one run"', async () => {
  const a = await go(A({ target: [{ path: P('a.md'), lines: 500 }], pieceLines: 1 }));
  assert.strictEqual(pick(a.calls, /^find:/).length, 10, '500 lines at the 50 floor = 10 pieces');
  const b = await go(A({ target: [{ path: P('a.md'), lines: 50 * 201 }], pieceLines: 50 }));
  assert.strictEqual(b.result.verdict, 'BLOCKED');
  must(/work too large for one run/i.test(String(b.result.error)), 'error: ' + b.result.error);
  assert.strictEqual(b.calls.length, 0, 'no agent call');
});

test('§9 L2 the refuter\'s severity is used: the most severe among the refuters that kept the finding', async () => {
  const sev = async (finder, by) => {
    const { result } = await go(A(), [{ when: /^find:/, reply: once(found([F('sv', finder)])) }, { when: /^refute:/, reply: ({ opts }) => by[opts.label.split(':')[2]] }]);
    return (result.findings.find((f) => String(f.problem).includes('problem sv')) || {}).severity;
  };
  const kept = (severity) => ({ refuted: false, couldNotJudge: false, evidence: '/work/a.md:5 the cited lines show it', severity });
  assert.strictEqual(await sev('low', { 1: kept('high') }), 'high', 'the refuter raised low to high');
  assert.strictEqual(await sev('high', { 1: kept('low'), 2: kept('medium'), 3: { refuted: true, couldNotJudge: false, evidence: QUOTE, severity: 'high' } }), 'medium', 'a refuter that knocked it down does not count');
});

// ---- Repair round 2 (contract §11): one test per bullet ----

test('§11 N1 a cause demoted by a file clash is re-knocked next round; refuted means fixed, and the run ends CLEAN', async () => {
  const knocks = {}, kept = { refuted: false, couldNotJudge: false, evidence: '/work/a.md:5 the cited lines show it', severity: 'medium' };
  const { result, calls } = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('s1', 'medium', 'a.md', 1), F('s2', 'medium', 'a.md', 2)])) },
    { when: /^root:/, reply: ({ nth }) => rooted([P(nth === 1 ? 'x.md' : 'y.md')]) },
    { when: /^fix:/, delay: 30, reply: ({ round }) => (round <= 1 ? fixed({ changed: [P('c.md')] }) : fixed({ status: 'unresolved' })) },
    { when: /^refute:/, reply: ({ opts }) => { const id = opts.label.split(':')[1]; knocks[id] = (knocks[id] || 0) + 1; return knocks[id] === 1 ? kept : { ...kept, refuted: true, evidence: P('a.md') + ':1 now reads correctly' }; } },
  ]);
  must(Object.values(knocks).some((k) => k >= 2), 'the demoted finding is knocked again: ' + JSON.stringify(knocks));
  same(result.findings.map((f) => f.status), ['fixed', 'fixed']);
  must(result.findings.some((f) => /re-check: no longer present/i.test(String(f.evidence))), 'evidence says "re-check: no longer present: <quote>"');
  assert.strictEqual(result.verdict, 'CLEAN');
  assert.strictEqual(pick(calls, /^council:/).length, 0, 'no council needed');
});

test('§11 N2 the runner says whether it ran: plain words in a passing output do not demote; ran false does', async () => {
  const ok = await go(BUILT(), m2Rules({ exitCode: 1, ran: true, output: 'red' }, { exitCode: 0, ran: true, output: 'PASS rejects input that is not allowed' }));
  same(['m1', 'm2'].map((t) => statusOf(ok.result, t)), ['fixed', 'fixed'], 'exit 0 and ran true keeps the fixes');
  assert.strictEqual(ok.result.verdict, 'CLEAN');
  const no = await go(BUILT(), m2Rules({ exitCode: 1, ran: true, output: 'red' }, { exitCode: 0, ran: false, output: 'PASS' }));
  same(['m1', 'm2'].map((t) => statusOf(no.result, t)), ['unresolved', 'unresolved'], 'ran false demotes');
  assert.notStrictEqual(no.result.verdict, 'CLEAN');
});

test('§11 N3 a judged finding whose root call failed stays open in all 3 rounds: the council meets in round 3, then REPLAN (no round 4)', async () => {
  const { result, calls } = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('st')])) }, { when: /^(join|root):/, reply: null }]);
  const cc = pick(calls, /^council:/);
  assert.strictEqual(result.rounds, 3, 'three rounds and no more, got ' + result.rounds);   // nothing is fixed, so rounds 2 and 3 have no finder to count
  assert.strictEqual(cc.length, 10, 'the council meets');
  assert.strictEqual(result.verdict, 'REPLAN');
  assert.strictEqual(result.stuck.length, 1);
});

test('§11 N4 trust couldNotJudge: a refutation that quotes path:line stands; "could not open" without a quote stays unjudged', async () => {
  const one = async (evidence) => statusOf((await go(A(), [{ when: /^find:/, reply: once(found([F('n4')])) }, { when: /^refute:/, reply: { refuted: true, couldNotJudge: false, evidence, severity: 'medium' } }])).result, 'n4');
  assert.strictEqual(await one('grep could not find the claimed symbol at ' + P('a.md') + ':3'), 'refuted');
  assert.strictEqual(await one('could not open the file'), 'unresolved');
});

test('§11 N5 the 200-piece limit is for the starting targets only: a changed non-target file is still re-checked', async () => {
  const args = A({ fix: true, target: [{ path: P('a.md'), lines: 50 * 200 }], pieceLines: 50 });
  const { result, calls, r } = await go(args, [{ when: /^find:/, reply: once(found([F('n5', 'medium', 'a.md', 5)])) }, { when: /^fix:/, reply: fixed({ changed: [P('new.md')] }) }]);
  assert.notStrictEqual(result.verdict, 'BLOCKED', 'exactly 200 starting pieces is allowed');
  const b = batches(calls), first = pick(b[0], /^find:/).map((c) => c.label);
  must(b.length >= 2 && pick(b[1], /^find:/).some((c) => !first.includes(c.label) && r.prompts[c.label].some((p) => p.includes(P('new.md')))), 'a new piece finder reads new.md in round 2');
});

test('§11 N6 the clash check covers the council fix: it and a regular fix of one round that changed one path demote the later (the council now fixes only after round 2)', async () => {
  const shared = P('shared.md');
  const { result, calls } = await go(A({ fix: true }), [
    // Round 1: three findings, no fix holds (3 tried). Round 2: one new finding; the first fix of the round holds and changes shared.md,
    // the others do not, so the open-and-tried count (3) does not fall and the council meets after round 2. Its fix also changes shared.md.
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('a', 'medium', 'a.md', 1), F('b', 'medium', 'a.md', 2), F('c', 'medium', 'a.md', 3)]) : nth === 2 ? found([F('n', 'medium', 'a.md', 9)]) : EMPTY()) },
    { when: /^fix:/, reply: ({ opts, round, nthInRound }) => (/council$/.test(opts.label) || (round === 2 && nthInRound === 1) ? fixed({ changed: [shared] }) : fixed({ status: 'unresolved', changed: own(opts.label) })) },
    { when: /^council:/, delay: 5 },
  ]);
  must(pick(calls, /^fix:c2-council$/).length >= 1, 'the council fix ran in round 2');
  assert.notStrictEqual(result.verdict, 'CLEAN', 'the council fix and the round-2 fix both changed shared.md');
  must(result.findings.some((f) => f.status === 'unresolved'), 'the demoted (later) cause stays unresolved');
  must(/also changed/.test(JSON.stringify(result.findings)), 'the demotion says which cause also changed the path');
});

test('§11 H2 a whole-work finder that opened only a non-target path counts as missing', async () => {
  const { result } = await go(A(), [{ when: 'whole:request', reply: { findings: [], opened: [P('other.md')], causes: [] } }]);
  assert.strictEqual(result.verdict, 'BLOCKED');
  must(String(result.error).includes('whole:request'), 'error names whole:request: ' + result.error);
});

// ---- Repair round 3 (contract §12): one test per ruling ----

test('§12 X1 a refutation without a path:line quote keeps the finding unresolved (high and lower); a quoted one still refutes', async () => {
  for (const sev of ['high', 'medium', 'low']) {
    const refute = (evidence) => ({ when: /^refute:/, reply: { refuted: true, couldNotJudge: false, evidence, severity: sev } });
    const finder = { when: /^find:/, reply: once(found([F('x1', sev)])) };
    const un = await go(A(), [finder, refute('Looks fine to me')]);
    assert.strictEqual(statusOf(un.result, 'x1'), 'unresolved', sev + ': unquoted refutation, report-only');
    assert.notStrictEqual(un.result.verdict, 'CLEAN', sev + ': unquoted refutation, report-only');
    const unFix = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('x1', sev)])) }, refute('Looks fine to me')]);
    assert.notStrictEqual(statusOf(unFix.result, 'x1'), 'refuted', sev + ': unquoted refutation, fix mode');
    assert.notStrictEqual(unFix.result.verdict, 'CLEAN', sev + ': unquoted refutation, fix mode');
    const quoted = await go(A(), [{ when: /^find:/, reply: once(found([F('x1', sev)])) }, refute(QUOTE)]);
    assert.strictEqual(statusOf(quoted.result, 'x1'), 'refuted', sev + ': a quoted refutation still refutes');
    assert.strictEqual(quoted.result.verdict, 'CLEAN', sev + ': quoted refutation');
    assert.strictEqual(pick(quoted.calls, /^root:/).length, 0, sev + ': a refuted finding gets no root');
  }
});

test('§12 X1 the re-check of a demoted finding follows the same rule: an unquoted refutation does not make it fixed', async () => {
  const knocks = {}, kept = { refuted: false, couldNotJudge: false, evidence: '/work/a.md:5 the cited lines show it', severity: 'medium' };
  const { result } = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('s1', 'medium', 'a.md', 1), F('s2', 'medium', 'a.md', 2)])) },
    { when: /^root:/, reply: ({ nth }) => rooted([P(nth === 1 ? 'x.md' : 'y.md')]) },
    { when: /^fix:/, delay: 30, reply: ({ round }) => (round <= 1 ? fixed({ changed: [P('c.md')] }) : fixed({ status: 'unresolved' })) },
    { when: /^refute:/, reply: ({ opts }) => { const id = opts.label.split(':')[1]; knocks[id] = (knocks[id] || 0) + 1; return knocks[id] === 1 ? kept : { ...kept, refuted: true, evidence: 'it reads correctly now' }; } },
  ]);
  must(Object.values(knocks).some((k) => k >= 2), 'the demoted finding is knocked again: ' + JSON.stringify(knocks));
  must(!/re-check: no longer present/i.test(JSON.stringify(result.findings)), 'an unquoted re-check refutation must not close a finding: ' + JSON.stringify(result.findings.map((f) => [f.id, f.status, f.evidence])));
  must(result.findings.some((f) => f.status !== 'fixed'), 'one finding stays open');
  assert.notStrictEqual(result.verdict, 'CLEAN');
});

test('§12 X2 an unread piece plus a live finding is BLOCKED naming the label, in report-only and fix mode; so is an unread whole-work lens', async () => {
  for (const fix of [false, true]) {
    const order = [];
    const args = A({ fix, target: [{ path: P('a.md'), lines: 600 }], pieceLines: 300 });
    const idx = (opts) => { if (!/^find:p\d+$/.test(opts.label)) return -1; if (!order.includes(opts.label)) order.push(opts.label); return order.indexOf(opts.label); };
    const a = await go(args, [
      { when: /^find:/, reply: ({ opts, n }) => (idx(opts) === 0 ? null : n === 1 ? found([F('x2', 'medium', 'a.md', 350)]) : EMPTY()) }, // piece 1 never returns, piece 2 finds one defect
      { when: /^fix:/, reply: fixed({ status: 'unresolved' }) },
    ]);
    assert.strictEqual(order.length, 2, 'two pieces');
    assert.strictEqual(a.result.verdict, 'BLOCKED', 'unread piece + live finding, fix=' + fix + ', got ' + a.result.verdict);
    must(String(a.result.error).includes(order[0]) && !String(a.result.error).includes(order[1]), 'error names only the unread piece ' + order[0] + ': ' + a.result.error);
    must(a.result.findings.some((f) => String(f.problem).includes('problem x2')), 'the finding stays in the result, fix=' + fix);
    const b = await go(A({ fix }), [
      { when: 'whole:contradiction', reply: null }, // a lens that never returns
      { when: /^find:/, reply: once(found([F('x2l')])) },
      { when: /^fix:/, reply: fixed({ status: 'unresolved' }) },
    ]);
    assert.strictEqual(b.result.verdict, 'BLOCKED', 'unread lens + live finding, fix=' + fix + ', got ' + b.result.verdict);
    must(String(b.result.error).includes('whole:contradiction'), 'error names whole:contradiction: ' + b.result.error);
    must(b.result.findings.some((f) => String(f.problem).includes('problem x2l')), 'the finding stays in the result, fix=' + fix);
  }
  const order = [];
  const c = await go(A({ fix: true, target: [{ path: P('a.md'), lines: 600 }], pieceLines: 300 }), [
    { when: /^find:/, reply: ({ opts, n }) => { if (/^find:p\d+$/.test(opts.label) && !order.includes(opts.label)) order.push(opts.label); return order.indexOf(opts.label) === 0 ? null : n === 1 ? found([F('x2d', 'medium', 'a.md', 350)]) : EMPTY(); } },
    { when: /^fix:/, reply: fixed({ status: 'declined', changed: [], proposal: 'ask the owner' }) },
  ]);
  assert.strictEqual(c.result.verdict, 'BLOCKED', 'unread piece + declined finding, got ' + c.result.verdict);
  must(String(c.result.error).includes(order[0]), 'error names the unread piece: ' + c.result.error);
});

test('§12 X3 declined with a changed path: check:after:r1 runs and a round-2 finder reads the changed file; declined with no change may still wait on the owner', async () => {
  const mk = (changedFirst) => go(BUILT(), [
    { when: /^find:/, reply: once(found([F('x3')])) },
    { when: /^fix:/, reply: ({ nth }) => fixed({ status: 'declined', changed: changedFirst && nth === 1 ? [P('x3.md')] : [], proposal: 'ask the owner to pick' }) },
  ]);
  const a = await mk(true);
  assert.strictEqual(pick(a.calls, /^check:after:r1$/).length, 1, 'the after-check runs although the cause was declined');
  const b = batches(a.calls);
  must(b.length >= 2, 'a second find round, got ' + b.length);
  must(pick(b[1] || [], /^find:/).some((c) => a.r.prompts[c.label].some((p) => p.includes(P('x3.md')))), 'a round-2 finder reads ' + P('x3.md'));
  const n = await mk(false);
  assert.strictEqual(n.result.verdict, 'WAITING_ON_OWNER', 'declined with no change');
  assert.strictEqual(n.result.rounds, 2, '2026-11-06 (mine): the test file the test step wrote is read in round 2 (no edit goes unread), then the run stops');
  assert.strictEqual(statusOf(n.result, 'x3'), 'declined');
});

// Runs the script in a child process, so a loop that never ends (or never stops allocating) cannot hang or kill this runner.
function isolated(lines, pieceLines) {
  const code = 'const { run } = require(' + JSON.stringify(path.resolve('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests', 'harness.js')) + ');'
    + 'const args = JSON.parse(process.env.WF_ARGS); args.target[0].lines = Number(process.env.WF_LINES);'
    + 'run({ file: ' + JSON.stringify(SCRIPT) + ', responder: async () => null, args })'
    + '.then(({ result, calls }) => { console.log(JSON.stringify({ verdict: result.verdict, error: result.error, calls: calls.length })); })'
    + '.catch((e) => { console.log(JSON.stringify({ crashed: String(e && e.message) })); });';
  const r = spawnSync(process.execPath, ['--max-old-space-size=128', '-e', code], {
    env: { ...process.env, WF_ARGS: JSON.stringify(A({ pieceLines })), WF_LINES: String(lines) }, encoding: 'utf8', timeout: 8000, killSignal: 'SIGKILL',
  });
  let out = null;
  try { out = JSON.parse(String(r.stdout).trim().split('\n').pop()); } catch (e) { out = null; }
  return { out, how: 'status=' + r.status + ' signal=' + r.signal + (r.error ? ' error=' + r.error.code : '') };
}

test('§12 X5 a huge or non-finite line count is BLOCKED with zero calls before any piece is built; non-integer and negative are rejected; exactly 200 pieces still runs', async () => {
  for (const lines of ['1e308', '1e12', 'Infinity']) {
    const r = isolated(lines, 50);
    must(r.out && r.out.verdict === 'BLOCKED' && r.out.calls === 0, 'lines ' + lines + ' should give BLOCKED with zero calls, got ' + JSON.stringify(r.out) + ' (' + r.how + ')');
    must(/target|lines/i.test(String(r.out.error)), 'lines ' + lines + ': error should name the field, got ' + r.out.error);
  }
  for (const bad of [10.5, 0.5, -1, -50, NaN]) {
    const { result, calls } = await go(A({ target: [{ path: P('a.md'), lines: bad }] }));
    assert.strictEqual(result.verdict, 'BLOCKED', 'lines ' + bad + ' must be rejected, got ' + result.verdict);
    must(/target|lines/i.test(String(result.error)), 'lines ' + bad + ': error should name the field, got ' + result.error);
    assert.strictEqual(calls.length, 0, 'lines ' + bad + ': no agent call');
  }
  const ok = await go(A({ target: [{ path: P('a.md'), lines: 50 * 200 }], pieceLines: 50 }));
  assert.notStrictEqual(ok.result.verdict, 'BLOCKED', 'exactly 200 pieces runs');
  assert.strictEqual(pick(ok.calls, /^find:/).length, 200, 'one finder per piece');
});

test('§12 X6 "fixed" needs classSearch and readBack (2026-11-06: built work no longer needs an addedCheck; the new test replaces it); a complete reply still fixes', async () => {
  const one = (reply, args = A({ fix: true }), extra = []) => go(args, [{ when: /^find:/, reply: once(found([F('x6')])) }, ...extra, { when: /^fix:/, reply }]);
  const gone = (key) => { const x = fixed(); delete x[key]; return x; };
  for (const key of ['classSearch', 'readBack']) {
    for (const [name, reply] of [['empty', fixed({ [key]: '' })], ['absent', gone(key)]]) {
      const { result } = await one(reply);
      assert.strictEqual(statusOf(result, 'x6'), 'unresolved', key + ' ' + name);
      assert.notStrictEqual(result.verdict, 'CLEAN', key + ' ' + name);
    }
  }
  const ok = await one(fixed());
  assert.strictEqual(statusOf(ok.result, 'x6'), 'fixed', 'a complete reply (writing work) still fixes');
  assert.strictEqual(ok.result.verdict, 'CLEAN');
  const schema = JSON.stringify(ok.r.opts.filter((o) => /^fix:/.test(o.label)).map((o) => o.schema));
  for (const key of ['classSearch', 'readBack', 'addedCheck']) must(schema.includes(key), 'the fixer schema gains ' + key);
  // 2026-11-06: built work no longer needs the fixer's addedCheck. The new test the test step wrote and the runner saw fail (and then pass) is the check.
  const builtOne = (reply, before = 0) => go(BUILT(), [{ when: /^find:/, reply: once(found([F('x6b')])) }, { when: /^check:r1$/, reply: { exitCode: before, output: 'RC' } }, { when: /^fix:/, reply }]);
  for (const before of [0, 1]) {
    const { result } = await builtOne(fixed(), before);
    assert.strictEqual(statusOf(result, 'x6b'), 'fixed', 'a complete built-work reply fixes without an addedCheck (round check exit ' + before + ')');
    assert.strictEqual(result.verdict, 'CLEAN');
  }
});

test('§12 X7 report-only with a live finding whose root call returned nothing twice is BLOCKED: "no root proposal" and the finding id', async () => {
  for (const [name, reply] of [['null', null], ['throw', () => { throw new Error('down'); }]]) {
    const { result } = await go(A(), [{ when: /^find:/, reply: once(found([F('x7')])) }, { when: /^root:/, reply }]);
    assert.strictEqual(result.verdict, 'BLOCKED', 'root ' + name + ', got ' + result.verdict);
    const f = result.findings.find((x) => String(x.problem).includes('problem x7'));
    must(f, 'the finding stays in the result');
    const err = String(result.error);
    must(err.toLowerCase().includes('no root proposal'), 'error says "no root proposal": ' + err);
    must(err.includes(f.id), 'error names the finding id ' + f.id + ': ' + err);
  }
  const ok = await go(A(), [{ when: /^find:/, reply: once(found([F('x7ok')])) }]);
  assert.strictEqual(ok.result.verdict, 'REPORTED', 'a successful root still gives REPORTED');
  must(ok.result.findings.every((f) => typeof f.proposal === 'string' && f.proposal.length > 0), 'with a proposal');
});

test('§12 X8 lines 0 is a valid measured count: one finder call, one whole-file piece', async () => {
  note([P('empty.md')]); // finders report what they opened; this file is a target here
  for (const fix of [false, true]) {
    const a = await go(A({ fix, target: [{ path: P('empty.md'), lines: 0 }] }));
    assert.strictEqual(pick(a.calls, /^find:/).length, 1, 'fix=' + fix + ': one piece finder, verdict ' + a.result.verdict + ' error ' + a.result.error);
    assert.strictEqual(a.result.verdict, 'CLEAN', 'fix=' + fix + ': the finder opened the file');
  }
  const b = await go(A({ target: [{ path: P('empty.md'), lines: 0 }] }), [{ when: /^(find|whole):/, reply: NOTHING_OPENED() }]);
  assert.strictEqual(pick(b.calls, /^find:/).length, 2, 'the zero-line file still gets its finder, and one retry (2026-11-06 Retry once, then block)');
  assert.strictEqual(b.result.verdict, 'BLOCKED', 'a finder that opened nothing cannot make a zero-line target CLEAN');
});

test('§12 X6b "fixed" with classSearch and readBack filled and blank evidence stays fixed: classSearch is the class-search gate, evidence may be blank', async () => {
  const { result } = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('x6b-blank')])) },
    { when: /^fix:/, reply: fixed({ evidence: '' }) },
  ]);
  assert.strictEqual(statusOf(result, 'x6b-blank'), 'fixed', 'blank evidence must not demote a fix whose classSearch and readBack are filled');
  assert.strictEqual(result.verdict, 'CLEAN');
});

// ---- Repair round 4 (contract §13): X9 one entry per fault ----
// The id a dedupe prompt shows for the finding whose problem reads "problem <tag>": the nearest id before that text.
const idFor = (prompt, tag) => { const s = String(prompt), at = s.indexOf('problem ' + tag), m = at < 0 ? [] : [...s.slice(0, at).matchAll(/R\d+-\d+/g)]; return m.length ? m[m.length - 1][0] : null; };
const byTag = (result, tag) => result.findings.find((f) => String(f.problem).includes('problem ' + tag));
const trio = () => ({ when: /^find:/, reply: once(found([F('keep1', 'medium', 'a.md', 1), F('dupA', 'medium', 'a.md', 2), F('dupB', 'medium', 'a.md', 3)])) });
const dedupeRule = (build) => ({ when: /^dedupe:/, reply: ({ prompt }) => (typeof build === 'function' ? build((t) => idFor(prompt, t)) : build) });
const knockedIds = (calls) => [...new Set(pick(calls, /^refute:/).map((c) => c.label.split(':')[1]))].sort();
const trioPrompt = (run) => {
  const p = (run.r.prompts['dedupe:r1'] || [])[0];
  must(p, 'a dedupe:r1 call is expected');
  const ids = ['keep1', 'dupA', 'dupB'].map((t) => idFor(p, t));
  must(ids.every(Boolean) && new Set(ids).size === 3, 'could not read the three finding ids from the dedupe prompt: ' + p.slice(0, 300));
  return p;
};
// Round 1 reports two findings (e1a, e1b) that stay open; round 2 reports `second`. onR2(prompt, ids) answers dedupe:r2.
const twoRounds = (second, onR2) => {
  const ids = {};
  return go(A({ fix: true }), [
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('e1a', 'medium', 'a.md', 1), F('e1b', 'medium', 'a.md', 2)]) : nth === 2 ? found(second) : EMPTY()) },
    { when: 'dedupe:r1', reply: ({ prompt }) => { ids.a = idFor(prompt, 'e1a'); ids.b = idFor(prompt, 'e1b'); return { groups: [] }; } },
    { when: 'dedupe:r2', reply: ({ prompt }) => onR2(prompt, ids) },
    { when: /^fix:/, reply: fixed({ status: 'unresolved' }) },
    { when: /^council:/, delay: 5 },
  ]);
};

test('§13 X9 one dedupe:r<round> call (jx-investigator, phase Find, with a schema) when a round has two or more new findings; none with fewer', async () => {
  for (const n of [0, 1]) {
    const list = Array.from({ length: n }, (_, i) => F('few' + i, 'medium', 'a.md', i + 1));
    const { calls } = await go(A(), [{ when: /^find:/, reply: once(found(list)) }]);
    assert.strictEqual(pick(calls, /^dedupe:/).length, 0, n + ' new finding(s): no dedupe call');
  }
  const two = await go(A(), [{ when: /^find:/, reply: once(found([F('pair1', 'high', 'a.md', 4), F('pair2', 'low', 'a.md', 9)])) }]);
  const dd = pick(two.calls, /^dedupe:/);
  same(dd.map((c) => c.label), ['dedupe:r1'], 'one dedupe call for a round with two new findings');
  assert.strictEqual(dd[0].agentType, 'jx-investigator');
  assert.strictEqual(dd[0].phase, 'Find');
  assert.strictEqual(dd[0].model, 'sonnet');
  must(two.r.opts.find((o) => o.label === 'dedupe:r1').schema && typeof two.r.opts.find((o) => o.label === 'dedupe:r1').schema === 'object', 'the dedupe call has a schema');
  const p = two.r.prompts['dedupe:r1'][0];
  must(/dedupe/i.test(p), 'the prompt names the dedupe mode');
  must(idsIn(p).length === 2, 'the prompt lists the two new finding ids: ' + idsIn(p));
  for (const t of ['pair1', 'pair2']) must(p.includes('problem ' + t) && p.includes('failure ' + t), 'the prompt carries problem and failure of ' + t);
  must(p.includes(P('a.md') + ':4') && p.includes(P('a.md') + ':9'), 'the prompt carries path:line of each finding');
  // Round 2 has only one new finding (two older ones are still open): no dedupe:r2.
  const r = await twoRounds([F('e2a', 'medium', 'a.md', 8)], () => ({ groups: [] }));
  assert.strictEqual(pick(r.calls, /^dedupe:r1$/).length, 1, 'round 1 has two new findings');
  assert.strictEqual(pick(r.calls, /^dedupe:r2$/).length, 0, 'round 2 has one new finding: no dedupe call');
});

test('§13 X9 a group {keep, same}: same ids become duplicate with sameAs, the kept one gets copies; duplicates are never knocked, rooted or fixed and are not open', async () => {
  const a = await go(A(), [trio(), dedupeRule((id) => ({ groups: [{ keep: id('keep1'), same: [id('dupA'), id('dupB')] }] }))]);
  trioPrompt(a);
  const k = byTag(a.result, 'keep1'), da = byTag(a.result, 'dupA'), db = byTag(a.result, 'dupB');
  must(k && da && db, 'the result lists all three findings (nothing is dropped)');
  for (const d of [da, db]) { assert.strictEqual(d.status, 'duplicate', 'status of a duplicate'); assert.strictEqual(d.sameAs, k.id, 'sameAs names the kept finding'); }
  same([...(k.copies || [])].sort(), [da.id, db.id].sort(), 'the kept finding lists its copies');
  same(knockedIds(a.calls), [k.id], 'only the kept finding is knocked');
  assert.strictEqual(pick(a.calls, /^root:/).length, 1, 'only the kept finding is rooted');
  const dd = pick(a.calls, /^dedupe:/)[0], firstRefute = byStart(pick(a.calls, /^refute:/))[0];
  must(dd && firstRefute && dd.endOrder < firstRefute.startOrder, 'the dedupe call ends before the first knock');
  assert.strictEqual(a.result.verdict, 'REPORTED', 'duplicates carry no proposal and are not live findings');
  same(a.result.curve, [1], 'duplicates are not counted open');
  // The kept finding is refuted: the only other entries are duplicates, so the run is CLEAN.
  const b = await go(A(), [trio(), dedupeRule((id) => ({ groups: [{ keep: id('keep1'), same: [id('dupA'), id('dupB')] }] })), { when: /^refute:/, reply: { refuted: true, couldNotJudge: false, evidence: QUOTE, severity: 'medium' } }]);
  assert.strictEqual(statusOf(b.result, 'keep1'), 'refuted');
  assert.strictEqual(b.result.verdict, 'CLEAN', 'only duplicates of a refuted finding are left');
  same(b.result.curve, [0]);
  // Fix mode: one fix for the kept finding, none for the duplicates.
  const c = await go(A({ fix: true }), [trio(), dedupeRule((id) => ({ groups: [{ keep: id('keep1'), same: [id('dupA'), id('dupB')] }] }))]);
  assert.strictEqual(pick(c.calls, /^fix:/).length, 1, 'one fix call');
  assert.strictEqual(c.result.verdict, 'CLEAN');
  same(['dupA', 'dupB'].map((t) => statusOf(c.result, t)), ['duplicate', 'duplicate']);
});

test('§13 X9 ignored groups (keep not a finding, an id in two groups, keep inside same) and a null or malformed reply: every finding is knocked as today', async () => {
  const cases = [
    ['keep is not a finding of this round', (id) => ({ groups: [{ keep: 'R1-99', same: [id('dupA')] }] })],
    ['an id in two groups', (id) => ({ groups: [{ keep: id('keep1'), same: [id('dupB')] }, { keep: id('dupA'), same: [id('dupB')] }] })],
    ['keep inside same', (id) => ({ groups: [{ keep: id('keep1'), same: [id('keep1'), id('dupA')] }] })],
    ['null reply', null],
    ['throwing reply', () => { throw new Error('down'); }],
    ['no groups field', {}],
    ['groups is not a list', { groups: 'keep1' }],
    ['group without keep', (id) => ({ groups: [{ same: [id('dupA')] }] })],
    ['same is not a list', (id) => ({ groups: [{ keep: id('keep1'), same: id('dupA') }] })],
  ];
  for (const [name, build] of cases) {
    const a = await go(A(), [trio(), dedupeRule(build)]);
    must(pick(a.calls, /^dedupe:/).length >= 1, name + ': the dedupe call runs');
    assert.strictEqual(a.result.findings.length, 3, name);
    for (const f of a.result.findings) {
      must(f.status !== 'duplicate' && !f.sameAs && !(f.copies && f.copies.length), name + ': nothing is merged, got ' + JSON.stringify([f.id, f.status, f.sameAs, f.copies]));
    }
    assert.strictEqual(knockedIds(a.calls).length, 3, name + ': every finding is knocked');
    assert.strictEqual(a.result.verdict, 'REPORTED', name);
  }
});

test('§13 X9 earlier-round findings are never sent to the dedupe call, and a group whose keep is an earlier-round finding is ignored', async () => {
  const r = await twoRounds([F('e2a', 'medium', 'a.md', 8), F('e2b', 'medium', 'a.md', 9)], (prompt, ids) => ({ groups: [{ keep: ids.a, same: [idFor(prompt, 'e2a')] }] }));
  const p1 = (r.r.prompts['dedupe:r1'] || [])[0], p2 = (r.r.prompts['dedupe:r2'] || [])[0];
  must(p1 && p2, 'dedupe:r1 and dedupe:r2 both run');
  for (const t of ['e1a', 'e1b']) must(p1.includes('problem ' + t), 'round 1 sends ' + t);
  for (const t of ['e2a', 'e2b']) must(p2.includes('problem ' + t), 'round 2 sends ' + t);
  for (const t of ['e1a', 'e1b']) must(!p2.includes('problem ' + t), 'round 2 must not send the earlier finding ' + t);
  must(!/R1-\d+/.test(p2), 'no round-1 id in the round-2 dedupe prompt: ' + p2.slice(0, 300));
  const e2a = byTag(r.result, 'e2a'), e1a = byTag(r.result, 'e1a');
  must(e2a && e1a, 'both findings are in the result');
  assert.notStrictEqual(e2a.status, 'duplicate', 'a group with an earlier-round keep is ignored');
  must(knockedIds(r.calls).includes(e2a.id), 'e2a is knocked as usual');
  must(!(e1a.copies && e1a.copies.length), 'the earlier finding gets no copies');
});

// ---- Round 5 (plan "Rules" R5a-R5d): every result carries `failures` ----
// Entry shapes: call -> { kind: 'call', label, detail, errors }; finding -> { kind: 'finding', label, detail, raw }.
// These tests hand out their own refuter answer (a keep that cites path:line, per R5c), so they do not lean on the default refuter evidence.
const KEEP = { refuted: false, couldNotJudge: false, evidence: QUOTE, severity: 'medium' };
const keepRule = { when: /^refute:/, reply: KEEP };
const failuresOf = (result, what) => {
  must(Array.isArray(result.failures), what + ': result.failures must be an array, got ' + JSON.stringify(result.failures));
  return result.failures;
};
const keysOf = (o) => Object.keys(o).sort().join(',');
const callEntries = (result, label) => failuresOf(result, label).filter((x) => x && x.kind === 'call' && x.label === label);
const sayFailed = (logs, label) => logs.some((l) => l.includes(label) && /failed/i.test(l));

test('R5a a finder call that throws twice is in result.failures as { kind, label, detail, errors } with both messages, and the round logs it as failed; a single throw leaves no entry', async () => {
  const a = await go(A(), [{ when: 'whole:request', reply: ({ n }) => { if (n <= 2) throw new Error('finder-boom-' + n); return EMPTY(); } }]);
  const hits = callEntries(a.result, 'whole:request');
  assert.strictEqual(hits.length, 1, 'one call entry for whole:request, got ' + JSON.stringify(a.result.failures));
  assert.strictEqual(keysOf(hits[0]), 'detail,errors,kind,label', 'call entry fields');
  assert.strictEqual(hits[0].detail, 'failed twice', 'detail');
  same(hits[0].errors, ['finder-boom-1', 'finder-boom-2'], 'errors hold the first and the second message');
  assert.strictEqual(a.result.failures.length, 1, 'nothing else failed: ' + JSON.stringify(a.result.failures));
  must(sayFailed(a.logs, 'whole:request'), 'the round logs a "failed" line that names whole:request: ' + JSON.stringify(a.logs));
  const b = await go(A(), [{ when: 'whole:request', reply: ({ n }) => { if (n === 1) throw new Error('only once'); return EMPTY(); } }]);
  same(failuresOf(b.result, 'a call that throws once'), [], 'a call that recovers on its retry is not a failure');
});

test('R5a a fixer call that throws twice is in result.failures as { kind, label, detail, errors } with both messages, and the round logs it as failed', async () => {
  const { result, logs } = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('r5fx')])) },
    keepRule,
    { when: 'fix:c1-1', reply: (ctx) => { if (ctx.n <= 2) throw new Error('fixer-boom-' + ctx.n); return fixer()(ctx); } },
  ]);
  const hits = callEntries(result, 'fix:c1-1');
  assert.strictEqual(hits.length, 1, 'one call entry for fix:c1-1, got ' + JSON.stringify(result.failures));
  assert.strictEqual(keysOf(hits[0]), 'detail,errors,kind,label', 'call entry fields');
  assert.strictEqual(hits[0].detail, 'failed twice', 'detail');
  same(hits[0].errors, ['fixer-boom-1', 'fixer-boom-2'], 'errors hold the first and the second message');
  must(sayFailed(logs, 'fix:c1-1'), 'the round logs a "failed" line that names fix:c1-1: ' + JSON.stringify(logs));
});

test('R5a a refuter call that throws twice is also a call entry (any helper call, not only finders and fixers)', async () => {
  const { result, logs } = await go(A(), [
    { when: /^find:/, reply: once(found([F('r5rf')])) },
    { when: /^refute:/, reply: ({ n }) => { throw new Error('refuter-boom-' + n); } },
  ]);
  const hits = callEntries(result, 'refute:R1-1:1');
  assert.strictEqual(hits.length, 1, 'one call entry for refute:R1-1:1, got ' + JSON.stringify(result.failures));
  assert.strictEqual(hits[0].detail, 'failed twice', 'detail');
  same(hits[0].errors, ['refuter-boom-1', 'refuter-boom-2'], 'errors hold the first and the second message');
  must(sayFailed(logs, 'refute:R1-1:1'), 'the round logs a "failed" line that names refute:R1-1:1: ' + JSON.stringify(logs));
});

test('R5a BLOCKED because every finder threw twice still returns one call entry per finder', async () => {
  const { result } = await go(A(), [{ when: /^(find|whole):/, reply: () => { throw new Error('down'); } }]);
  assert.strictEqual(result.verdict, 'BLOCKED');
  const f = failuresOf(result, 'every finder threw');
  same(f.map((x) => x.label).sort(), ['find:p1', 'whole:contradiction', 'whole:request', 'whole:silent-failure', 'whole:test-gaps'], 'one entry per finder');
  for (const x of f) {
    assert.strictEqual(x.kind, 'call', x.label + ' kind');
    assert.strictEqual(x.detail, 'failed twice', x.label + ' detail');
    same(x.errors, ['down', 'down'], x.label + ' errors');
  }
});

test('R5b a finding with a missing or broken where, problem or failure is in result.failures as { kind: "finding", label, detail, raw }; detail names what was missing', async () => {
  const { problem: _p, ...noProblem } = F('r5b-np');
  const { failure: _f, ...noFailure } = F('r5b-nf');
  const { where: _w, ...noWhere } = F('r5b-nw');
  const cases = [
    ['where', noWhere, 'problem r5b-nw'],
    ['where', { ...F('r5b-w1'), where: { path: P('a.md') } }, 'problem r5b-w1'],
    ['where', { ...F('r5b-w2'), where: { path: '', line: 3 } }, 'problem r5b-w2'],
    ['where', { ...F('r5b-w3'), where: { path: P('a.md'), line: '4' } }, 'problem r5b-w3'],
    ['problem', { ...F('r5b-p1'), problem: '' }, ''],
    ['problem', noProblem, ''],
    ['failure', { ...F('r5b-f1'), failure: '' }, 'problem r5b-f1'],
    ['failure', noFailure, 'problem r5b-nf'],
  ];
  for (const [i, [field, bad, raw]] of cases.entries()) {
    const { result } = await go(A(), [{ when: /^find:/, reply: once(found([bad])) }]);
    const f = failuresOf(result, 'case ' + i + ' (' + field + ')');
    assert.strictEqual(f.length, 1, 'case ' + i + ' (' + field + '): one entry, got ' + JSON.stringify(f));
    assert.strictEqual(f[0].kind, 'finding', 'case ' + i + ' kind');
    assert.strictEqual(f[0].label, 'find:p1', 'case ' + i + ': label is the finder\'s label');
    assert.strictEqual(keysOf(f[0]), 'detail,kind,label,raw', 'case ' + i + ' fields');
    must(typeof f[0].detail === 'string' && f[0].detail.toLowerCase().includes(field), 'case ' + i + ': detail should name "' + field + '", got ' + JSON.stringify(f[0].detail));
    assert.strictEqual(f[0].raw, raw, 'case ' + i + ' (' + field + '): raw');
  }
});

test('R5b raw is the problem text cut to 500 characters; a problem of exactly 500 stays whole; no problem gives an empty raw', async () => {
  const long = 'x'.repeat(800) + 'TAIL', edge = 'y'.repeat(500);
  for (const [name, problem, want] of [['800+ characters', long, long.slice(0, 500)], ['exactly 500', edge, edge]]) {
    const { result } = await go(A(), [{ when: /^find:/, reply: once(found([{ ...F('r5b-cut'), problem, failure: '' }])) }]);
    const f = failuresOf(result, name);
    assert.strictEqual(f.length, 1, name + ': one entry, got ' + JSON.stringify(f));
    assert.strictEqual(f[0].raw.length, want.length, name + ': raw length');
    assert.strictEqual(f[0].raw, want, name + ': raw text');
  }
  const none = await go(A(), [{ when: /^find:/, reply: once(found([{ ...F('r5b-none'), problem: '', failure: '' }])) }]);
  const g = failuresOf(none.result, 'no problem text');
  assert.strictEqual(g.length, 1, 'no problem text: one entry, got ' + JSON.stringify(g));
  assert.strictEqual(g[0].raw, '', 'no problem text: raw is the empty string');
});

test('R5b one reply with valid and invalid findings: every dropped finding gets an entry, the valid one is kept and has none', async () => {
  const { problem: _p, ...noProblem } = F('r5b-mix-np');
  const { result } = await go(A(), [
    { when: /^find:/, reply: once(found([{ ...F('r5b-mix-nf'), failure: '' }, noProblem, { ...F('r5b-mix-nw'), where: { path: P('a.md') } }, F('r5b-mix-ok', 'medium', 'a.md', 7)])) },
    keepRule,
  ]);
  const f = failuresOf(result, 'mixed reply').filter((x) => x.kind === 'finding');
  assert.strictEqual(f.length, 3, 'three dropped findings, got ' + JSON.stringify(result.failures));
  same(f.map((x) => x.label), ['find:p1', 'find:p1', 'find:p1'], 'labels');
  must(f.some((x) => x.raw === 'problem r5b-mix-nf'), 'the empty-failure finding keeps its problem text in raw: ' + JSON.stringify(f));
  must(f.every((x) => !String(x.raw).includes('r5b-mix-ok')), 'the valid finding is not in failures');
  must(statusOf(result, 'r5b-mix-ok'), 'the valid finding is in the result');
});

test('R5c a refuter that keeps a finding with evidence that has no path:line counts as unjudged: the finding is not surviving (high, medium, low)', async () => {
  for (const sev of ['high', 'medium', 'low']) {
    const bare = { when: /^refute:/, reply: { refuted: false, couldNotJudge: false, evidence: 'Looks like a real defect to me', severity: sev } };
    const un = await go(A(), [{ when: /^find:/, reply: once(found([F('r5c', sev)])) }, bare]);
    assert.notStrictEqual(statusOf(un.result, 'r5c'), 'surviving', sev + ': a keep without path:line must not leave the finding surviving');
    assert.strictEqual(statusOf(un.result, 'r5c'), 'unresolved', sev + ': unjudged');
    assert.notStrictEqual(un.result.verdict, 'CLEAN', sev);
    const kept = await go(A(), [{ when: /^find:/, reply: once(found([F('r5c', sev)])) }, { when: /^refute:/, reply: { refuted: false, couldNotJudge: false, evidence: QUOTE, severity: sev } }]);
    assert.strictEqual(statusOf(kept.result, 'r5c'), 'surviving', sev + ': a keep with path:line is kept');
    assert.strictEqual(kept.result.verdict, 'REPORTED', sev);
  }
});

test('R5c high severity needs 2 keeps that each cite path:line: keeps without it count as unjudged, not as keeps', async () => {
  const bare = { refuted: false, couldNotJudge: false, evidence: 'Looks like a real defect to me', severity: 'high' };
  const quoted = { ...bare, evidence: QUOTE };
  const knocked = { refuted: true, couldNotJudge: false, evidence: QUOTE, severity: 'high' };
  const three = async (a, b, c) => statusOf((await go(A(), [
    { when: /^find:/, reply: once(found([F('r5c3', 'high')])) },
    { when: /^refute:/, reply: ({ opts }) => [a, b, c][Number(opts.label.split(':')[2]) - 1] },
  ])).result, 'r5c3');
  assert.strictEqual(await three(bare, bare, quoted), 'unresolved', 'two bare keeps and one quoted keep: only one keep counts');
  assert.strictEqual(await three(bare, bare, knocked), 'unresolved', 'two bare keeps and one refutation: no keep counts');
  assert.strictEqual(await three(quoted, quoted, bare), 'surviving', 'two quoted keeps are enough');
});

test('R5c in fix mode a keep without path:line leaves the finding unjudged: it is not fixed and the run is not CLEAN', async () => {
  const { result, calls } = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('r5cf')])) },
    { when: /^refute:/, reply: { refuted: false, couldNotJudge: false, evidence: 'Looks like a real defect to me', severity: 'medium' } },
  ]);
  assert.notStrictEqual(statusOf(result, 'r5cf'), 'fixed', 'status ' + statusOf(result, 'r5cf'));
  assert.strictEqual(pick(calls, /^fix:/).length, 0, 'an unjudged finding is not sent to a fixer');
  assert.notStrictEqual(result.verdict, 'CLEAN');
});

test('R5d BLOCKED from bad input or too large a work (zero agent calls) carries failures as an empty array', async () => {
  const bad = [['null args', null], ['empty runId', A({ runId: '' })], ['bad kind', A({ kind: 'other' })], ['no target', A({ target: [] })],
    ['too large', A({ target: [{ path: P('a.md'), lines: 50 * 201 }], pieceLines: 50 })]];
  for (const [name, args] of bad) {
    const { result, calls } = await go(args);
    assert.strictEqual(result.verdict, 'BLOCKED', name);
    assert.strictEqual(calls.length, 0, name + ': no agent call');
    same(failuresOf(result, name), [], name + ': failures is an empty array');
  }
});

test('R5d CLEAN, REPORTED and WAITING_ON_OWNER results carry failures as an empty array when nothing failed', async () => {
  const clean = await go(A());
  assert.strictEqual(clean.result.verdict, 'CLEAN');
  same(failuresOf(clean.result, 'CLEAN'), [], 'CLEAN');
  const rep = await go(A(), [{ when: /^find:/, reply: once(found([F('r5d-rep')])) }, keepRule]);
  assert.strictEqual(rep.result.verdict, 'REPORTED');
  same(failuresOf(rep.result, 'REPORTED'), [], 'REPORTED');
  const wait = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('r5d-wait')])) }, keepRule,
    { when: /^fix:/, reply: fixed({ status: 'declined', changed: [], proposal: 'ask the owner to pick' }) },
  ]);
  assert.strictEqual(wait.result.verdict, 'WAITING_ON_OWNER');
  same(failuresOf(wait.result, 'WAITING_ON_OWNER'), [], 'WAITING_ON_OWNER');
});

test('R5d GAVE_UP, REPLAN and a BLOCKED run with an unread finder carry failures as an array (empty for GAVE_UP and REPLAN when nothing threw)', async () => {
  const gave = await go(A({ fix: true }), freshEveryCall({ n: 0 }));
  assert.strictEqual(gave.result.verdict, 'GAVE_UP');
  same(failuresOf(gave.result, 'GAVE_UP'), [], 'GAVE_UP');
  const replan = await go(A({ fix: true }), neverClosing([keepRule]));
  assert.strictEqual(replan.result.verdict, 'REPLAN');
  same(failuresOf(replan.result, 'REPLAN'), [], 'REPLAN');
  const blocked = await go(A(), [{ when: 'whole:request', reply: null }]);
  assert.strictEqual(blocked.result.verdict, 'BLOCKED');
  failuresOf(blocked.result, 'BLOCKED with an unread lens');
});

// ---- Round 6 (plan "Rules" R6a, R6c, R6d) ----
// R6a: the dedupe call receives every new finding of the round (no cap). The responder keeps the first id it is shown and groups all the others under it.
const MANY = 201;
const sameFaultRule = () => ({ when: /^find:/, reply: once(found(Array.from({ length: MANY }, (_, i) => F('r6a-' + i, 'medium', 'a.md', i + 1)))) });
const firstKeepsAll = { when: /^dedupe:/, reply: ({ prompt }) => { const ids = idsIn(prompt); return { groups: ids.length > 1 ? [{ keep: ids[0], same: ids.slice(1) }] : [] }; } };

test('R6a the dedupe prompt of a round with 201 new findings holds the first (R1-1) and the last (R1-201) of them, and all 201 ids', async () => {
  const a = await go(A(), [sameFaultRule(), firstKeepsAll, keepRule]);
  const p = (a.r.prompts['dedupe:r1'] || [])[0];
  must(p, 'a dedupe:r1 call is expected');
  const listed = (id) => p.split('\n').some((l) => l.startsWith(id + ' ' + P('a.md') + ':'));
  must(listed('R1-1'), 'the first finding R1-1 must be listed in the dedupe prompt');
  must(listed('R1-201'), 'the last finding R1-201 must be listed in the dedupe prompt');
  assert.strictEqual(idsIn(p).length, MANY, 'the dedupe prompt lists every new finding of the round');
});

test('R6a 201 findings of one fault in one round give 200 duplicates, 1 knock, 1 root and curve [1]', async () => {
  const { result, calls } = await go(A(), [sameFaultRule(), firstKeepsAll, keepRule]);
  assert.strictEqual(result.findings.length, MANY, 'nothing is dropped from the result');
  const copies = result.findings.filter((f) => f.status === 'duplicate'), kept = result.findings.filter((f) => f.status !== 'duplicate');
  assert.strictEqual(copies.length, MANY - 1, 'duplicates: want 200, got ' + copies.length);
  assert.strictEqual(kept.length, 1, 'one kept finding, got ' + kept.length);
  must(copies.every((f) => f.sameAs === kept[0].id), 'every duplicate names the kept finding in sameAs');
  assert.strictEqual((kept[0].copies || []).length, MANY - 1, 'the kept finding lists 200 copies');
  assert.strictEqual(pick(calls, /^refute:/).length, 1, 'one knock (one refuter call for a medium finding)');
  assert.strictEqual(pick(calls, /^root:/).length, 1, 'one root call');
  same(result.curve, [1], 'curve');
  assert.strictEqual(result.verdict, 'REPORTED');
});

// R6c: every entry of a call entry's `errors` is a string, whatever was thrown; an ordinary Error keeps its message.
const twiceWith = (a, b, label = 'whole:request') => ({ when: label, reply: (ctx) => { if (ctx.n === 1) throw a; if (ctx.n === 2) throw b; return label.startsWith('fix:') ? fixer()(ctx) : EMPTY(); } });
const odd = [['{ message: 42 }', { message: 42 }], ['42', 42], ['{ message: true }', { message: true }], ['{ message: { nested: 1 } }', { message: { nested: 1 } }], ['null', null]];

test('R6c a finder that throws a non-Error value twice: every entry of errors is a string (an ordinary Error keeps its message)', async () => {
  for (const [name, value] of odd) {
    const { result } = await go(A(), [twiceWith(value, value)]);
    const hits = callEntries(result, 'whole:request');
    assert.strictEqual(hits.length, 1, name + ': one call entry, got ' + JSON.stringify(result.failures));
    assert.strictEqual(hits[0].errors.length, 2, name + ': two errors');
    hits[0].errors.forEach((e, i) => assert.strictEqual(typeof e, 'string', name + ': errors[' + i + '] must be a string, got ' + typeof e + ' ' + JSON.stringify(e)));
  }
  const plain = await go(A(), [twiceWith(new Error('plain-1'), new Error('plain-2'))]);
  same(callEntries(plain.result, 'whole:request')[0].errors, ['plain-1', 'plain-2'], 'an ordinary Error keeps its message');
  const mixed = await go(A(), [twiceWith(new Error('real-1'), { message: 42 })]);
  const m = callEntries(mixed.result, 'whole:request')[0].errors;
  assert.strictEqual(m[0], 'real-1', 'the Error message is unchanged');
  assert.strictEqual(typeof m[1], 'string', 'the second error must be a string, got ' + typeof m[1]);
});

test('R6c a fixer that throws a non-Error value twice: every entry of errors is a string', async () => {
  for (const [name, value] of odd.slice(0, 2)) {
    const { result } = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('r6c-fx')])) }, keepRule, twiceWith(value, value, 'fix:c1-1')]);
    const hits = callEntries(result, 'fix:c1-1');
    assert.strictEqual(hits.length, 1, name + ': one call entry for fix:c1-1, got ' + JSON.stringify(result.failures));
    assert.strictEqual(hits[0].errors.length, 2, name + ': two errors');
    hits[0].errors.forEach((e, i) => assert.strictEqual(typeof e, 'string', name + ': errors[' + i + '] must be a string, got ' + typeof e + ' ' + JSON.stringify(e)));
  }
});

// R6d: a dropped finding's `raw` is its problem cut to 500 characters only when the problem is a string; otherwise ''.
test('R6d a dropped finding whose problem is an object, a number, an array or a boolean gives raw "" (valid or broken where)', async () => {
  const kinds = [['an object', { bad: 'value' }], ['a number', 42], ['an array', ['x', 'y']], ['true', true],
    ['an object with its own toString', { toString() { return 'TEXT-FROM-TOSTRING'; } }]];
  for (const [name, problem] of kinds) {
    for (const [wname, where] of [['valid where', { path: P('a.md'), line: 3 }], ['broken where', { path: P('a.md') }]]) {
      const { result } = await go(A(), [{ when: /^find:/, reply: once(found([{ ...F('r6d'), where, problem }])) }]);
      const f = failuresOf(result, name + ', ' + wname);
      assert.strictEqual(f.length, 1, name + ', ' + wname + ': one entry, got ' + JSON.stringify(f));
      assert.strictEqual(f[0].kind, 'finding', name + ', ' + wname + ': kind');
      assert.strictEqual(f[0].raw, '', name + ', ' + wname + ': raw must be the empty string, got ' + JSON.stringify(f[0].raw));
    }
  }
});

test('R6d a dropped finding whose problem is a string keeps up to 500 characters of it (500 whole, 501 cut, white space kept)', async () => {
  const text = Array.from({ length: 600 }, (_, i) => String.fromCharCode(97 + (i % 26))).join('');
  for (const [name, problem, want] of [['500 characters', text.slice(0, 500), text.slice(0, 500)], ['501 characters', text.slice(0, 501), text.slice(0, 500)], ['600 characters', text, text.slice(0, 500)], ['white space only', '   ', '   ']]) {
    for (const [wname, where, failure] of [['empty failure', { path: P('a.md'), line: 3 }, ''], ['broken where', { path: P('a.md') }, 'failure r6d']]) {
      const { result } = await go(A(), [{ when: /^find:/, reply: once(found([{ ...F('r6d-s'), where, problem, failure }])) }]);
      const f = failuresOf(result, name + ', ' + wname);
      assert.strictEqual(f.length, 1, name + ', ' + wname + ': one entry, got ' + JSON.stringify(f));
      assert.strictEqual(f[0].raw, want, name + ', ' + wname + ': raw');
    }
  }
});

// ---- Build step 1 (spec section 3, change C10): the hard caps `maxAgents` and `maxLines` ----
// A default clean run (one piece, writing work, report-only) makes 5 helper calls: find:p1, whole:request, whole:contradiction, whole:silent-failure, whole:test-gaps.
const CAP_KEYS = ['agentsUsed', 'blockingCurve', 'check', 'curve', 'error', 'failures', 'featureStop', 'findings', 'fix', 'helpersOnFailedFixes', 'kind', 'report', 'round2Blockers', 'rounds', 'runId', 'stuck', 'targets', 'trainRunId', 'verdict'];
const CAP_TAIL = '. Narrow the scope, or ask Jackson for a bigger cap with its cost.';
const capHead = (cap, used) => new RegExp('^agent cap reached: maxAgents ' + cap + ', ' + used + ' helper calls made; \\d+ calls not made, first ones: ');
// A run that stopped at its cap: BLOCKED, exactly `used` helper calls, agentsUsed equal to them, and the exact error frame. Returns the error text.
function capBlocked(what, run, cap, used) {
  const { result, calls } = run, err = String(result.error);
  assert.strictEqual(result.verdict, 'BLOCKED', what + ': a run at its cap is BLOCKED, got ' + result.verdict + ' (' + err + ')');
  assert.strictEqual(calls.length, used, what + ': helper calls made');
  assert.strictEqual(result.agentsUsed, used, what + ': agentsUsed');
  must(capHead(cap, used).test(err), what + ': error should start "agent cap reached: maxAgents ' + cap + ', ' + used + ' helper calls made; <n> calls not made, first ones: ", got ' + err);
  must(err.endsWith(CAP_TAIL), what + ': error should end "' + CAP_TAIL.slice(2) + '", got ' + err);
  return err;
}
// A finder that throws on its first try and answers on the retry: that run needs one call more.
const throwsOnce = () => [{ when: 'whole:request', reply: ({ n }) => { if (n === 1) throw new Error('one-off'); return EMPTY(); } }];

test('C10a a missing or invalid maxAgents / maxLines (missing, 0, -1, 1.5, "5", NaN, null) is BLOCKED with that field named exactly, zero calls, agentsUsed 0', async () => {
  const bad = [['missing', undefined], ['0', 0], ['-1', -1], ['1.5', 1.5], ['the string "5"', '5'], ['NaN', NaN], ['null', null]];
  for (const field of ['maxAgents', 'maxLines']) {
    for (const [name, value] of bad) {
      const args = A();
      if (name === 'missing') delete args[field]; else args[field] = value;
      const { result, calls } = await go(args);
      const what = field + ' ' + name;
      assert.strictEqual(result.verdict, 'BLOCKED', what + ': verdict should be BLOCKED, got ' + result.verdict);
      assert.strictEqual(result.error, field + ': required, a whole number, 1 or more', what + ': error text');
      assert.strictEqual(calls.length, 0, what + ': no agent call');
      assert.strictEqual(result.agentsUsed, 0, what + ': agentsUsed is 0 when no call was made');
      same(result.failures, [], what + ': failures is an empty array');
    }
  }
});

test('C10b work cap: the lines of all targets (a path counted once, first entry) over maxLines is BLOCKED with zero calls; at maxLines it runs; the check comes before the 200-piece limit', async () => {
  note([P('empty.md')]);
  const blocked = (r, sum, max, what) => {
    assert.strictEqual(r.result.verdict, 'BLOCKED', what + ': verdict should be BLOCKED, got ' + r.result.verdict);
    assert.strictEqual(r.result.error, 'work too large for the cap: ' + sum + ' lines against maxLines ' + max, what + ': error text');
    assert.strictEqual(r.calls.length, 0, what + ': no agent call');
    assert.strictEqual(r.result.agentsUsed, 0, what + ': agentsUsed is 0');
    same(r.result.failures, [], what + ': failures is an empty array');
  };
  const runs = (r, what) => {
    must(r.result.verdict !== 'BLOCKED', what + ': should run, got BLOCKED (' + r.result.error + ')');
    must(r.calls.length > 0, what + ': helper calls should be made');
  };
  const one = [{ path: P('a.md'), lines: 650 }];
  blocked(await go(A({ target: one, maxLines: 649 })), 650, 649, '650 lines, maxLines 649');
  runs(await go(A({ target: one, maxLines: 650 })), '650 lines, maxLines 650');
  const twice = [{ path: P('a.md'), lines: 650 }, { path: P('a.md'), lines: 650 }];
  blocked(await go(A({ target: twice, maxLines: 649 })), 650, 649, 'the same path twice, maxLines 649');
  runs(await go(A({ target: twice, maxLines: 650 })), 'the same path twice counts once, maxLines 650');
  runs(await go(A({ target: [{ path: P('a.md'), lines: 650 }, { path: ROOT + '//a.md', lines: 650 }], maxLines: 650 })), 'the same path spelled with "//" counts once');
  runs(await go(A({ target: [{ path: P('a.md'), lines: 10 }, { path: P('a.md'), lines: 650 }], maxLines: 10 })), 'only the first entry of a path counts');
    runs(await go(A({ target: [{ path: P('a.md'), lines: 1 }], maxLines: 1 })), '1 line, maxLines 1');
  runs(await go(A({ target: [{ path: P('empty.md'), lines: 0 }], maxLines: 1 })), 'a zero-line target adds nothing');
  const huge = 50 * 201;
  blocked(await go(A({ target: [{ path: P('a.md'), lines: huge }], pieceLines: 50, maxLines: huge - 1 })), huge, huge - 1, 'the work cap comes before the 200-piece limit');
});

test('C10c maxAgents 1: exactly one call, BLOCKED, error starts "agent cap reached: maxAgents 1", names the calls not made, agentsUsed 1, nothing in failures', async () => {
  const run = await go(A({ maxAgents: 1 }));
  assert.strictEqual(run.calls.length, 1, 'exactly 1 helper call may be made, got ' + run.calls.length);
  const err = capBlocked('maxAgents 1', run, 1, 1);
  const all = ['find:p1', 'whole:request', 'whole:contradiction', 'whole:silent-failure', 'whole:test-gaps'], made = run.calls[0].label;
  must(all.includes(made), 'the one call is a finder, got ' + made);
  for (const l of all.filter((x) => x !== made)) must(err.includes(l), 'error should name the refused call ' + l + ': ' + err);
  must(!err.includes(made), 'error must not name the call that was made (' + made + '): ' + err);
  const listed = /first ones: (.*)\. Narrow the scope/.exec(err);
  must(listed, 'error should hold "first ones: <labels>. Narrow the scope", got ' + err);
  same(listed[1].split(', ').sort(), all.filter((x) => x !== made).sort(), 'each refused label is listed once, although the retry wave asks for it again');
  same(run.result.failures, [], 'a refused call is not a failure');
});

test('C10c the error lists at most the first 20 refused labels, each once', async () => {
  const { result, calls } = await go(A({ target: [{ path: P('a.md'), lines: 5000 }], pieceLines: 50, maxAgents: 1 }));
  assert.strictEqual(calls.length, 1, 'exactly 1 helper call may be made, got ' + calls.length);
  const m = /first ones: (.*)\. Narrow the scope/.exec(String(result.error));
  must(m, 'error should hold "first ones: <labels>. Narrow the scope", got ' + result.error);
  const labels = m[1].split(', ');
  assert.strictEqual(labels.length, 20, '102 finders, 1 made: 101 refused, the error lists the first 20, got ' + labels.length);
  assert.strictEqual(new Set(labels).size, 20, 'each label once');
  must(labels.every((l) => /^(find:p\d+|whole:(request|contradiction|silent-failure|test-gaps))$/.test(l)), 'the labels are those of the refused calls: ' + labels.join(', '));
  must(!labels.includes(calls[0].label), 'the call that was made is not listed as refused');
});

test('C10d exact need: a clean run needs 5 calls, so maxAgents 5 gives CLEAN with agentsUsed 5 and maxAgents 4 gives BLOCKED', async () => {
  const free = await go(A());
  assert.strictEqual(free.calls.length, 5, 'a default clean run makes 5 helper calls: find:p1 and four lenses');
  assert.strictEqual(free.result.agentsUsed, 5, 'agentsUsed on a CLEAN run equals the calls made');
  const ok = await go(A({ maxAgents: 5 }));
  assert.strictEqual(ok.result.verdict, 'CLEAN', 'maxAgents 5, got ' + ok.result.verdict + ' (' + ok.result.error + ')');
  assert.strictEqual(ok.calls.length, 5);
  assert.strictEqual(ok.result.agentsUsed, 5);
  assert.strictEqual(ok.result.error, null, 'no error on CLEAN');
  const short = await go(A({ maxAgents: 4 }));
  capBlocked('maxAgents 4', short, 4, 4);
});

test('C10e retries count: a finder that throws once then returns needs 6 calls; cap 6 gives CLEAN with agentsUsed 6, cap 5 gives BLOCKED', async () => {
  const free = await go(A(), throwsOnce());
  assert.strictEqual(free.calls.length, 6, 'the retry is a sixth helper call');
  assert.strictEqual(free.result.agentsUsed, 6, 'agentsUsed counts the retry');
  const ok = await go(A({ maxAgents: 6 }), throwsOnce());
  assert.strictEqual(ok.result.verdict, 'CLEAN', 'maxAgents 6, got ' + ok.result.verdict + ' (' + ok.result.error + ')');
  assert.strictEqual(ok.calls.length, 6);
  assert.strictEqual(ok.result.agentsUsed, 6);
  const short = await go(A({ maxAgents: 5 }), throwsOnce());
  const err = capBlocked('maxAgents 5', short, 5, 5);
  must(err.includes('whole:request'), 'the refused retry is named by its label whole:request: ' + err);
  same(short.result.failures, [], 'a retry refused at the cap is not a failure');
});

test('C10f cap during the knock: two findings and maxAgents = 5 finders + the dedupe + 1 refuter gives BLOCKED (never REPORTED), calls equal to the cap, the error names the refused refute: label', async () => {
  const two = () => [{ when: /^find:/, reply: once(found([F('k1', 'medium', 'a.md', 1), F('k2', 'medium', 'a.md', 2)])) }, keepRule];
  const free = await go(A(), two());
  assert.strictEqual(free.result.verdict, 'REPORTED', 'uncapped, the two surviving findings are reported');
  const cap = pick(free.calls, /^(find|whole|dedupe):/).length + 1;
  assert.strictEqual(cap, 7, '5 finders + the dedupe + 1 refuter');
  const run = await go(A({ maxAgents: cap }), two());
  const err = capBlocked('maxAgents ' + cap, run, cap, cap);
  const started = pick(run.calls, /^refute:/);
  assert.strictEqual(started.length, 1, 'only one of the two refuters may start');
  const other = ['refute:R1-1:1', 'refute:R1-2:1'].find((l) => l !== started[0].label);
  must(err.includes(other), 'error should name the refused refuter ' + other + ': ' + err);
});

test('C10g sweep: a fixed finding ends CLEAN with K calls; every cap from 1 to K-1 gives BLOCKED with exactly cap calls and never more; cap K gives CLEAN', async () => {
  const rules = () => [{ when: /^find:/, reply: once(found([F('sw')])) }, keepRule];
  const free = await go(A({ fix: true }), rules());
  assert.strictEqual(free.result.verdict, 'CLEAN', 'uncapped: ' + free.result.verdict + ' (' + free.result.error + ')');
  const K = free.calls.length;
  must(K >= 6, 'a fix run needs several calls, got ' + K);
  assert.strictEqual(free.result.agentsUsed, K, 'agentsUsed equals the calls made');
  for (let cap = 1; cap < K; cap++) {
    const run = await go(A({ fix: true, maxAgents: cap }), rules());
    must(run.calls.length <= cap, 'cap ' + cap + ': the calls made (' + run.calls.length + ') exceed the cap');
    capBlocked('cap ' + cap + ' of ' + K, run, cap, cap);
  }
  const full = await go(A({ fix: true, maxAgents: K }), rules());
  assert.strictEqual(full.result.verdict, 'CLEAN', 'cap K=' + K + ', got ' + full.result.verdict + ' (' + full.result.error + ')');
  assert.strictEqual(full.calls.length, K);
  assert.strictEqual(full.result.agentsUsed, K);
});

test('C10h agentsUsed is on every result and equals the helper calls started; the result has no field beyond the listed ones (train runner added blockingCurve, round2Blockers, stuck, trainRunId)', async () => {
  const cases = [
    ['CLEAN', A(), []],
    ['REPORTED', A(), [{ when: /^find:/, reply: once(found([F('h1')])) }, keepRule]],
    ['REPLAN', A({ fix: true }), neverClosing()],
    ['GAVE_UP', A({ fix: true }), freshEveryCall({ n: 0 })],
    ['capped BLOCKED', A({ maxAgents: 2 }), []],
    ['BLOCKED bad kind', A({ kind: 'other' }), []],
    ['BLOCKED work cap', A({ maxLines: 10 }), []],
    ['BLOCKED null args', null, []],
  ];
  for (const [name, args, rules] of cases) {
    const { result, calls } = await go(args, rules);
    assert.strictEqual(typeof result.agentsUsed, 'number', name + ': agentsUsed must be a number, got ' + typeof result.agentsUsed);
    assert.strictEqual(result.agentsUsed, calls.length, name + ': agentsUsed equals the calls made');
    same(Object.keys(result).sort(), CAP_KEYS, name + ': the result fields');
  }
});

// Jackson, 2026-11-06: "this should never happen anymore: \"reviewed all 7 files at once\"". The train's next step refuses a review that covered more than one file, so every result lists the target paths from the input, in input order, or [] when the input had no valid target list.
test('T1 every result carries targets: the input target paths in input order (CLEAN, REPORTED, BLOCKED with a valid list), [] when the list is not valid', async () => {
  const one = [{ path: P('a.md'), lines: 200 }];
  const three = [{ path: P('c.md'), lines: 10 }, { path: P('a.md'), lines: 10 }, { path: P('b.md'), lines: 10 }];
  const paths = (t) => t.map((x) => x.path);
  const cases = [
    ['CLEAN one target', A(), [], 'CLEAN', paths(one)],
    ['BLOCKED three files (one file per review run), input order kept', A({ target: three }), [], 'BLOCKED', paths(three)],
    ['REPORTED', A({ target: one }), [{ when: /^find:/, reply: once(found([F('t1')])) }, keepRule], 'REPORTED', paths(one)],
    ['BLOCKED bad kind, valid list', A({ kind: 'other', target: three }), [], 'BLOCKED', paths(three)],
    ['BLOCKED work over the cap', A({ maxLines: 10, target: one }), [], 'BLOCKED', paths(one)],
    ['BLOCKED empty list', A({ target: [] }), [], 'BLOCKED', []],
    ['BLOCKED list is not a list', A({ target: 'a.md' }), [], 'BLOCKED', []],
    ['BLOCKED relative path in list', A({ target: [{ path: 'a.md', lines: 1 }] }), [], 'BLOCKED', []],
    ['BLOCKED no target field', A({ target: undefined }), [], 'BLOCKED', []],
    ['BLOCKED null args', null, [], 'BLOCKED', []],
  ];
  for (const [name, args, rules, verdict, want] of cases) {
    const { result } = await go(args, rules);
    assert.strictEqual(result.verdict, verdict, name + ': verdict, got ' + result.verdict + ' (' + result.error + ')');
    same(result.targets, want, name + ': targets');
  }
});

// ---- Review fix F5: the cap on the fixer's retry and on the council path ----
// A sweep: uncapped the run uses K calls; every smaller cap gives BLOCKED with no more calls than the cap, and agentsUsed equal to the calls made.
async function capSweep(what, args, rules, uncappedVerdict) {
  const free = await go(args, rules());
  assert.strictEqual(free.result.verdict, uncappedVerdict, what + ': uncapped verdict, got ' + free.result.verdict + ' (' + free.result.error + ')');
  const K = free.calls.length;
  for (let cap = 1; cap < K; cap++) {
    const run = await go({ ...args, maxAgents: cap }, rules());
    must(run.calls.length <= cap, what + ' cap ' + cap + ': the calls made (' + run.calls.length + ') exceed the cap');
    assert.strictEqual(run.result.verdict, 'BLOCKED', what + ' cap ' + cap + ' of ' + K + ': verdict ' + run.result.verdict);
    assert.strictEqual(run.result.agentsUsed, run.calls.length, what + ' cap ' + cap + ': agentsUsed equals the calls made');
    same(run.result.failures, [], what + ' cap ' + cap + ': a refused call is not a failure');
    must(String(run.result.error).startsWith('agent cap reached: maxAgents ' + cap + ', '), what + ' cap ' + cap + ': error frame, got ' + run.result.error);
  }
  const full = await go({ ...args, maxAgents: K }, rules());
  assert.strictEqual(full.result.verdict, uncappedVerdict, what + ' cap K=' + K + ': verdict ' + full.result.verdict);
  assert.strictEqual(full.calls.length, K, what + ': calls at cap K');
  return K;
}

test('C10i a fixer that throws once is retried and the retry counts: every cap below the need is BLOCKED, the cap at the need is CLEAN', async () => {
  const rules = () => [{ when: /^find:/, reply: once(found([F('c10i')])) }, keepRule, { when: 'fix:c1-1', reply: (ctx) => { if (ctx.n === 1) throw new Error('fixer-once'); return fixer()(ctx); } }];
  const K = await capSweep('fixer retry', A({ fix: true }), rules, 'CLEAN');
  const plain = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('c10i')])) }, keepRule]);
  assert.strictEqual(K, plain.calls.length + 1, 'the thrown first fixer try is one more call than a run without a throw');
  const short = await go(A({ fix: true, maxAgents: plain.calls.length }), rules());
  must(short.result.verdict === 'BLOCKED', 'a cap that leaves no room for the retry is BLOCKED, got ' + short.result.verdict);
  same(short.result.failures, [], 'a fixer retry refused at the cap is not a failure');
});

test('C10j the council path: a run that never closes (it reaches the council) never makes more calls than the cap, and every cap below its need is BLOCKED', async () => {
  const K = await capSweep('council path', A({ fix: true }), () => neverClosing([keepRule]), 'REPLAN');
  must(K > 30, 'the never-closing run should be long enough to reach the council, got ' + K + ' calls');
});

// ---- Real run V17: the contract the helper instructions must meet ----
test('V17 a keep whose evidence writes the place as "<path> line 5" (no colon) is unjudged, not kept: the refuter instructions must therefore ask for path:line', async () => {
  const words = { when: /^refute:/, reply: { refuted: false, couldNotJudge: false, evidence: 'The finding holds. ' + P('a.md') + ' line 5 reads "the line says otherwise" and ' + P('a.md') + ' lines 7-8 repeat it.', severity: 'low' } };
  const { result } = await go(A(), [{ when: /^find:/, reply: once(found([F('v17', 'low')])) }, words]);
  assert.strictEqual(statusOf(result, 'v17'), 'unresolved', 'a keep without path:N must stay unjudged');
  assert.strictEqual(result.verdict, 'BLOCKED', 'report-only with no survivor to root is BLOCKED');
  must(String(result.error).includes('no root proposal'), 'error says no root proposal: ' + result.error);
});

// ---- Codex re-check of round 6: R6-A1 (the message of a thrown value) and R6-A3 (the script's own input hint) ----
test('R6-A1 a helper that throws a value with a non-text message or a plain value twice records the message as text: {message:42} gives "42", 42 gives "42", null gives "null", an Error keeps its message', async () => {
  for (const [name, value, want] of [['{ message: 42 }', { message: 42 }, '42'], ['42', 42, '42'], ['null', null, 'null'], ['{ message: true }', { message: true }, 'true'], ['an Error', new Error('plain'), 'plain']]) {
    const { result } = await go(A(), [twiceWith(value, value)]);
    const hits = callEntries(result, 'whole:request');
    assert.strictEqual(hits.length, 1, name + ': one call entry, got ' + JSON.stringify(result.failures));
    same(hits[0].errors, [want, want], name + ': errors');
  }
});

test('R6-A1 a thrown value that cannot be turned into text (no prototype, or a message getter that throws) still records the failure, with two text entries', async () => {
  for (const [name, make] of [['an object with no prototype', () => Object.create(null)], ['a message getter that throws', () => ({ get message() { throw new Error('getter'); } })]]) {
    const { result } = await go(A(), [{ when: 'whole:request', reply: (ctx) => { if (ctx.n <= 2) throw make(); return EMPTY(); } }]);
    const hits = callEntries(result, 'whole:request');
    assert.strictEqual(hits.length, 1, name + ': the failure must still be recorded, got ' + JSON.stringify(result.failures));
    assert.strictEqual(hits[0].errors.length, 2, name + ': two entries');
    same(hits[0].errors, ['unprintable error', 'unprintable error'], name + ': the fallback text');
  }
});

test('R6-A3 the script\'s own whenToUse hint names the two required caps, maxAgents and maxLines', async () => {
  const m = /whenToUse:\s*'([^']*)'/.exec(fs.readFileSync(SCRIPT, 'utf8'));
  must(m, 'could not read whenToUse from the script');
  for (const w of ['maxAgents', 'maxLines']) must(m[1].includes(w), 'whenToUse must name ' + w + ': ' + m[1]);
});

// ---- Train runner (spec 2026-11-05-bat-code-review-workflow, US1, US2, US5; Jackson 2026-11-05: "Three rounds to go.", "3 rounds, then re-plan once") ----
// A refuter that keeps every finding at the severity its finder gave, so severity-counting tests are exact.
const keepAsFound = { when: /^refute:/, reply: ({ prompt }) => ({ ...KEEP, severity: (/\[(high|medium|low)\]/.exec(prompt) || [])[1] || 'medium' }) };
// One new finding on every finder call; the fixer closes whatever it is given.
const freshEveryCall = (k) => [{ when: /^(find|whole):/, reply: () => found([F('k' + ++k.n, 'medium', 'a.md', k.n)]) }];

test('US2 fix mode runs at most 3 find rounds (was 6), whatever the responder does; report-only stays 1', async () => {
  const variants = {
    'fixes succeed': () => freshEveryCall({ n: 0 }),
    'fixes unresolved': () => [...freshEveryCall({ n: 0 }), { when: /^fix:/, reply: fixed({ status: 'unresolved' }) }],
    'fixes declined': () => [...freshEveryCall({ n: 0 }), { when: /^fix:/, reply: fixed({ status: 'declined' }) }],
  };
  for (const [name, rules] of Object.entries(variants)) {
    const { result, calls } = await go(A({ fix: true }), rules());
    assert.strictEqual(pick(calls, /^whole:request$/).length <= 3, true, name + ': find rounds ' + pick(calls, /^whole:request$/).length);
    must(result.rounds <= 3 && result.curve.length <= 3, name + ': rounds ' + result.rounds + ', curve ' + JSON.stringify(result.curve));
  }
  const ro = await go(A(), freshEveryCall({ n: 0 }));
  assert.strictEqual(ro.result.rounds, 1, 'report-only is one round');
});

test('US2 the same finding open in all 3 rounds: verdict REPLAN with the stuck findings, the council still meets, no round 4, no fix in round 3', async () => {
  const { result, calls } = await go(A({ fix: true }), neverClosing([keepRule]));
  assert.strictEqual(result.verdict, 'REPLAN', 'got ' + result.verdict + ' (' + result.error + ')');
  assert.strictEqual(result.rounds, 3);
  assert.strictEqual(result.curve.length, 3);
  assert.strictEqual(result.error, null, 'REPLAN carries no error');
  const wr = roundStarts(calls);
  assert.strictEqual(wr.length, 3, 'exactly 3 find rounds');
  assert.strictEqual(pick(calls, /^fix:/).filter((c) => c.startOrder > wr[2].startOrder).length, 0, 'no fix call in round 3');
  assert.strictEqual(pick(calls, /^council:/).length, 10, 'the council meets before the re-plan');
  must(Array.isArray(result.stuck) && result.stuck.length === 1, 'one stuck finding, got ' + JSON.stringify(result.stuck));
  const s = result.stuck[0], live = result.findings.filter((f) => ['open', 'surviving', 'unresolved'].includes(f.status)).map((f) => f.id);
  must(live.includes(s.id), 'a stuck finding is an open finding of the result: ' + s.id);
  for (const k of ['id', 'severity', 'where', 'problem', 'failure']) must(k in s, 'stuck entry has ' + k);
  for (const k of ['confirmed', 'possible', 'ruledOut', 'unclear', 'needsOwner']) must(result.report && k in result.report, 'REPLAN carries report.' + k);
});

test('US2 not stuck: findings that are fixed and replaced by new ones each round end GAVE_UP with an empty stuck list (never REPLAN)', async () => {
  const { result, calls } = await go(A({ fix: true }), freshEveryCall({ n: 0 }));
  assert.strictEqual(result.verdict, 'GAVE_UP', 'got ' + result.verdict);
  assert.strictEqual(result.rounds, 3);
  same(result.stuck, [], 'stuck');
  assert.strictEqual(pick(calls, /^council:/).length, 10, 'council before giving up');
});

test('US2 a fixed finding that the finders raise again in every round (FIX FAILED chain) is the same finding: REPLAN', async () => {
  const { result } = await go(A({ fix: true }), [{ when: /^(find|whole):/, reply: () => found([F('chain', 'medium', 'a.md', 4)]) }]);
  assert.strictEqual(result.verdict, 'REPLAN', 'got ' + result.verdict + ' (' + result.error + ')');
  assert.strictEqual(result.rounds, 3);
  assert.strictEqual(result.stuck.length, 1, JSON.stringify(result.stuck));
  must(String(result.stuck[0].problem).startsWith('FIX FAILED: '), 'the stuck entry is the latest record: ' + result.stuck[0].problem);
  assert.strictEqual(result.round2Blockers, false, 'a failed fix coming back is not a new blocker');
});

test('US2 report-only never returns REPLAN, even when every finding stays open', async () => {
  const { result } = await go(A(), [{ when: /^find:/, reply: once(found([F('ro')])) }, keepRule]);
  assert.strictEqual(result.verdict, 'REPORTED');
  same(result.stuck, [], 'stuck');
});

test('US2 blockingCurve: one entry per round with the high and medium counts still open at its end; curve keeps counting every open finding', async () => {
  const three = [F('bh', 'high', 'a.md', 1), F('bm', 'medium', 'a.md', 2), F('bl', 'low', 'a.md', 3)];
  const a = await go(A({ fix: true }), [{ when: /^find:/, reply: ({ nth }) => (nth === 1 ? found(three) : EMPTY()) }, keepAsFound, { when: /^fix:/, reply: fixed({ status: 'unresolved' }) }]);
  assert.strictEqual(a.result.rounds, 3);
  same(a.result.blockingCurve, [1, 2, 3].map((r) => ({ round: r, high: 1, medium: 1, blocking: 2 })), 'blockingCurve');
  same(a.result.curve, [3, 3, 3], 'curve still counts the low finding');
  const b = await go(A(), [{ when: /^find:/, reply: once(found([F('only-low', 'low')])) }, keepAsFound]);
  same(b.result.blockingCurve, [{ round: 1, high: 0, medium: 0, blocking: 0 }], 'a low finding does not block');
  same(b.result.curve, [1]);
  const c = await go(A());
  same(c.result.blockingCurve, [{ round: 1, high: 0, medium: 0, blocking: 0 }], 'a clean run has one zero entry');
});

test('US2 round2Blockers: true only when round 2 finds a new high or medium finding', async () => {
  const round2 = (second, extra = []) => go(A({ fix: true }), [
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('r1', 'medium', 'a.md', 1)]) : nth === 2 ? found(second) : EMPTY()) }, keepAsFound, ...extra]);
  assert.strictEqual((await round2([F('r2', 'medium', 'a.md', 9)])).result.round2Blockers, true, 'new medium in round 2');
  assert.strictEqual((await round2([F('r2', 'high', 'a.md', 9)])).result.round2Blockers, true, 'new high in round 2');
  assert.strictEqual((await round2([F('r2', 'low', 'a.md', 9)])).result.round2Blockers, false, 'new low in round 2');
  assert.strictEqual((await round2([])).result.round2Blockers, false, 'nothing new in round 2');
  const knocked = await round2([F('r2', 'medium', 'a.md', 9)], []);
  assert.strictEqual(knocked.result.round2Blockers, true);
  const refutedR2 = await go(A({ fix: true }), [
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('r1', 'medium', 'a.md', 1)]) : nth === 2 ? found([F('r2', 'medium', 'a.md', 9)]) : EMPTY()) },
    { when: /^refute:/, reply: ({ opts }) => (opts.label.startsWith('refute:R2-') ? { refuted: true, couldNotJudge: false, evidence: QUOTE, severity: 'medium' } : KEEP) }]);
  assert.strictEqual(refutedR2.result.round2Blockers, false, 'a round-2 finding that was refuted is not a blocker');
  const clean = await go(A({ fix: true }));
  assert.strictEqual(clean.result.round2Blockers, false, 'a run with no round 2');
  const ro = await go(A(), [{ when: /^find:/, reply: once(found([F('ro2')])) }, keepRule]);
  assert.strictEqual(ro.result.round2Blockers, false, 'report-only has no round 2');
});

test('US5 models: with no map every helper call runs on model sonnet with effort medium', async () => {
  const { r } = await go(BUILT({ rules: 'house rules' }), neverClosing([keepRule]));
  must(r.opts.length > 30, 'the run should exercise every helper type, got ' + r.opts.length + ' calls');
  for (const o of r.opts) { assert.strictEqual(o.model, 'sonnet', o.label + ' model'); assert.strictEqual(o.effort, 'medium', o.label + ' effort'); }
});

test('US5 models: each helper type runs on the model and effort mapped for it; a role left out keeps the default', async () => {
  const map = { finder: { model: 'haiku', effort: 'low' }, refuter: { model: 'sonnet', effort: 'high' }, investigator: { model: 'haiku', effort: 'medium' },
    runner: { model: 'haiku', effort: 'xhigh' }, fixer: { model: 'sonnet', effort: 'max' }, council: { model: 'sonnet', effort: 'low' } };
  const roleOf = { 'jx-finder': 'finder', 'jx-refuter': 'refuter', 'jx-investigator': 'investigator', 'jx-runner': 'runner', 'jx-fixer': 'fixer', 'jx-council': 'council' };
  const { r, calls } = await go(BUILT({ models: map, rules: 'house rules' }), neverClosing([keepRule]));
  const seen = new Set();
  r.opts.forEach((o, i) => { const role = roleOf[o.agentType]; seen.add(role); same({ m: o.model, e: o.effort }, { m: map[role].model, e: map[role].effort }, o.label + ' (' + role + ')'); });
  same([...seen].sort(), Object.keys(map).sort(), 'the scenario should exercise all six helper types');
  assert.strictEqual(calls.length, r.opts.length);
  const part = await go(BUILT({ models: { finder: { model: 'haiku', effort: 'low' }, fixer: { effort: 'high' } } }), neverClosing([keepRule]));
  for (const o of part.r.opts) {
    const want = o.agentType === 'jx-finder' ? ['haiku', 'low'] : o.agentType === 'jx-fixer' ? ['sonnet', 'high'] : ['sonnet', 'medium'];
    same([o.model, o.effort], want, o.label + ' partial map');
  }
});

test('US5 models: any model other than sonnet or haiku, an unknown role or effort, or a malformed map is BLOCKED naming models, with zero calls', async () => {
  const bad = [['opus', { finder: { model: 'opus', effort: 'low' } }], ['fable', { council: { model: 'fable', effort: 'low' } }], ['Sonnet (case)', { fixer: { model: 'Sonnet', effort: 'low' } }],
    ['a full model id', { runner: { model: 'claude-opus-4-1', effort: 'low' } }], ['empty model', { finder: { model: '', effort: 'low' } }], ['numeric model', { finder: { model: 5, effort: 'low' } }],
    ['unknown role', { chair: { model: 'sonnet', effort: 'low' } }], ['unknown effort', { finder: { model: 'sonnet', effort: 'ultra' } }], ['numeric effort', { finder: { model: 'sonnet', effort: 3 } }],
    ['role is a string', { finder: 'haiku' }], ['models is a string', 'haiku'], ['models is an array', []], ['models is null', null]];
  for (const [name, models] of bad) {
    const { result, calls } = await go(A({ models }));
    assert.strictEqual(result.verdict, 'BLOCKED', name + ': got ' + result.verdict);
    must(String(result.error).startsWith('models'), name + ': error should name models, got ' + result.error);
    assert.strictEqual(calls.length, 0, name + ': no agent call');
    assert.strictEqual(result.agentsUsed, 0, name);
  }
  for (const [name, models] of [['empty map', {}], ['haiku and sonnet only', { finder: { model: 'haiku', effort: 'low' }, refuter: { model: 'sonnet', effort: 'max' } }]]) {
    const { result } = await go(A({ models }));
    assert.strictEqual(result.verdict, 'CLEAN', name + ': got ' + result.verdict + ' (' + result.error + ')');
  }
});

test('US5 trainRunId: copied into the result on every verdict, null when absent; a non-text or empty value is BLOCKED naming trainRunId', async () => {
  const id = 'train-2026-11-05-x';
  assert.strictEqual((await go(A({ trainRunId: id }))).result.trainRunId, id, 'CLEAN');
  assert.strictEqual((await go(A({ trainRunId: id }), [{ when: /^find:/, reply: once(found([F('tr')])) }, keepRule])).result.trainRunId, id, 'REPORTED');
  assert.strictEqual((await go(A({ trainRunId: id }), neverClosing([keepRule])).then((x) => x.result)).trainRunId, id, 'REPLAN');
  assert.strictEqual((await go(A({ trainRunId: id, maxAgents: 1 }))).result.trainRunId, id, 'BLOCKED at the cap');
  assert.strictEqual((await go(A({ trainRunId: id, kind: 'other' }))).result.trainRunId, id, 'BLOCKED from another bad field');
  assert.strictEqual((await go(A())).result.trainRunId, 'train-default', 'default id is copied');
  for (const v of ['', '  ', 5, true, {}, null]) {
    const { result, calls } = await go(A({ trainRunId: v }));
    assert.strictEqual(result.verdict, 'BLOCKED', JSON.stringify(v));
    must(String(result.error).startsWith('trainRunId'), 'error names trainRunId: ' + result.error);
    assert.strictEqual(calls.length, 0);
    assert.strictEqual(result.trainRunId, null, 'an invalid value is not copied');
  }
});

test('G11 trainRunId is required: a call without it is BLOCKED naming trainRunId, with zero helper calls (rail-plan.md G11; bat_train.py refuses a result without it)', async () => {
  const { result, calls } = await go(A({ trainRunId: undefined }));
  assert.strictEqual(result.verdict, 'BLOCKED', 'got ' + result.verdict);
  must(String(result.error).startsWith('trainRunId'), 'error names trainRunId: ' + result.error);
  assert.strictEqual(calls.length, 0, 'no helper call');
  assert.strictEqual(result.agentsUsed, 0);
});

test('US5 the script\'s own whenToUse hint names the new optional inputs models and trainRunId', async () => {
  const m = /whenToUse:\s*'([^']*)'/.exec(fs.readFileSync(SCRIPT, 'utf8'));
  must(m, 'could not read whenToUse from the script');
  for (const w of ['models', 'trainRunId']) must(m[1].includes(w), 'whenToUse must name ' + w);
});


// Jackson, 2026-11-06: "a fixer may not add new switches, settings or features; a fix that needs one stops and comes to him."
// Source of every test below: that quote. How the script spots a new environment read or command-line option is (mine): it reads the fixer's own readBack text, because the script has no file access.
const JACKSON_RULE = 'a fixer may not add new switches, settings or features; a fix that needs one stops and comes to him';
const featureRun = (reply) => go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('nf')])) }, { when: /^fix:/, reply }]);
const goesToJackson = (x, why) => {
  assert.strictEqual(statusOf(x.result, 'nf'), 'declined', why + ': status');
  const f = x.result.findings.find((y) => String(y.problem).includes('problem nf'));
  must(String(f.proposal).includes('Needs Jackson'), why + ': the finding\'s proposal says it needs Jackson, got ' + f.proposal);
  assert.strictEqual(x.result.verdict, 'WAITING_ON_OWNER', why + ': verdict');
};
test('2026-11-06 fixer rule: the fixer prompt quotes Jackson\'s rule in his words', async () => {
  const x = await featureRun(fixed());
  const prompt = (x.r.prompts['fix:c1-1'] || [''])[0];
  must(prompt.includes(JACKSON_RULE), 'the fixer prompt must quote the rule exactly');
  must(/addedFeature/.test(prompt) && /featureNeeded/.test(prompt), 'the prompt tells the fixer to fill addedFeature and featureNeeded');
});

test('2026-11-06 fixer rule: the fixer answer schema requires a boolean addedFeature and text featureNeeded', async () => {
  const x = await featureRun(fixed());
  const sch = x.r.opts.find((o) => /^fix:/.test(o.label)).schema;
  assert.strictEqual(sch.properties.addedFeature.type, 'boolean');
  assert.strictEqual(sch.properties.featureNeeded.type, 'string');
  must(sch.required.includes('addedFeature') && sch.required.includes('featureNeeded'), 'both are required');
});

test('2026-11-06 fixer rule: addedFeature true is declined and goes to Jackson (needsOwner), whatever status the fixer gave', async () => {
  for (const status of ['fixed', 'unresolved', 'declined']) {
    const x = await featureRun(fixed({ status, addedFeature: true, featureNeeded: 'an environment switch FAKE_TEST_MODE', proposal: '' }));
    goesToJackson(x, 'addedFeature true, status ' + status);
    must(JSON.stringify(x.result.findings).includes('FAKE_TEST_MODE'), 'the finding carries what the fix needed');
  }
  const noName = await featureRun(fixed({ addedFeature: true, featureNeeded: '' }));
  goesToJackson(noName, 'addedFeature true with no name');
});

test('2026-11-06 fixer rule: a feature-adding fix is kept on the result and stops the run', async () => {
  const { result } = await go(A({ fix: true }), [
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('dec', 'medium', 'a.md', 1), F('unr', 'medium', 'a.md', 2)]) : EMPTY()) },
    { when: /^fix:/, reply: ({ prompt, opts }) => (/problem dec/.test(prompt) ? fixed({ changed: own(opts.label), addedFeature: true, featureNeeded: 'SWITCH-NAME', proposal: '' }) : fixed({ status: 'unresolved', changed: own(opts.label) })) },
  ]);
  assert.strictEqual(result.verdict, 'WAITING_ON_OWNER');   // 2026-11-06 stop rule: a feature-declined fix ends the run (was REPLAN before)
  const own2 = JSON.stringify(result.findings) + JSON.stringify(result.featureStop);
  must(own2.includes('SWITCH-NAME') && own2.includes('Needs Jackson'), 'the result holds the feature the fix needed: ' + own2);
});

test('2026-11-06 fixer rule: a changed work file whose changed lines gain an environment read or a command-line option is declined to Jackson', async () => {
  for (const line of ['+ const mode = process.env.CHECK_MODE;', '+ mode = os.environ.get("CHECK_MODE")', '+ mode = os.getenv("CHECK_MODE")', '+ parser.add_argument("--skip-check")']) {
    const x = await featureRun(fixed({ changed: [P('work.py')], readBack: 'read back the changed lines: ' + line, addedFeature: false }));
    goesToJackson(x, line);
  }
  const mixed = await featureRun(fixed({ changed: [P('tests/work.test.js'), P('work.js')], readBack: '+ const m = process.env.X;' }));
  goesToJackson(mixed, 'a test file AND a work file changed');
});

test('2026-11-06 fixer rule: a fix that only adds or changes test files is still fixed, even if the test text reads the environment', async () => {
  for (const f of ['tests/new.test.js', 'tests/test_new.py', 'src/new_test.py', 'src/new.spec.ts', '__tests__/new.js']) {
    const x = await featureRun(fixed({ changed: [P(f)], readBack: '+ process.env.FOR_TEST; os.environ; parser.add_argument("--x")' }));
    assert.strictEqual(statusOf(x.result, 'nf'), 'fixed', f);
    assert.strictEqual(x.result.verdict, 'CLEAN', f);
  }
  const plain = await featureRun(fixed({ changed: [P('work.js')], readBack: '+ return a + b;' }));
  assert.strictEqual(statusOf(plain.result, 'nf'), 'fixed', 'an ordinary work fix is untouched');
});

test('2026-11-06 fixer rule: an answer that does not say whether a feature was added is not accepted as fixed', async () => {
  const gone = fixed(); delete gone.addedFeature;
  const x = await featureRun(gone);
  assert.strictEqual(statusOf(x.result, 'nf'), 'unresolved', 'fail closed');
});

// Jackson, 2026-11-06, choice 7: "Check everything" - the result shows how many helper calls were spent on fixes that did not work. The field name helpersOnFailedFixes is mine.
test('2026-11-06 choice 7: a run with one failed fix reports the number of that cause\'s own fix calls in helpersOnFailedFixes', async () => {
  const x = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('ff')])) },
    { when: /^fix:/, reply: fixed({ status: 'unresolved', changed: [P('a.md')], changedLines: [{ path: P('a.md'), from: 1, to: 2 }] }) },
  ]);
  const own = pick(x.calls, /^(fix|newtest|testfail|testpass|fixlines|featurecheck):c\d+-(\d+|council)$/).length;
  must(own >= 1, 'the run made at least one fix call: ' + own);
  assert.strictEqual(statusOf(x.result, 'ff'), 'unresolved');
  assert.strictEqual(x.result.helpersOnFailedFixes, own, 'count of the failed cause\'s calls');
});

test('2026-11-06 choice 7: a run with no failed fix reports 0 in helpersOnFailedFixes', async () => {
  const x = await go(A(), []);
  assert.strictEqual(x.result.helpersOnFailedFixes, 0);
  const y = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('ok')])) }]);
  assert.strictEqual(y.result.helpersOnFailedFixes, 0, 'a fixed cause is not counted');
});

// Jackson, 2026-11-06 rule, stop-the-run part. (mine): the list is the top-level result field featureStop: [{ id, changed, featureNeeded }].
test('2026-11-06 fixer rule: a feature-declined fix in round 1 ends the run at once with WAITING_ON_OWNER and lists the files it changed (featureStop)', async () => {
  const x = await go(A({ fix: true }), [
    { when: /^find:/, reply: ({ nth }) => (nth === 1 ? found([F('nf')]) : found([F('later')])) },
    { when: /^fix:/, reply: fixed({ changed: [P('x.md'), P('y.md')], addedFeature: true, featureNeeded: 'SWITCH-NAME', proposal: '' }) },
  ]);
  assert.strictEqual(x.result.verdict, 'WAITING_ON_OWNER');
  assert.strictEqual(x.result.rounds, 1);
  assert.strictEqual(pick(x.calls, /^find:/).length, 1, 'no round-2 finder runs');
  assert.strictEqual(pick(x.calls, /^council:/).length, 0, 'no council');
  const stop = x.result.featureStop;
  must(Array.isArray(stop) && stop.length === 1, 'one featureStop entry: ' + JSON.stringify(stop));
  assert.strictEqual(stop[0].id, x.result.findings[0].id);
  same(stop[0].changed, [P('x.md'), P('y.md')]);
  must(String(stop[0].featureNeeded).includes('SWITCH-NAME'), 'featureNeeded: ' + stop[0].featureNeeded);
});

test('2026-11-06 fixer rule: featureStop is an empty list when no fix was declined for a feature', async () => {
  const x = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('ok')])) }]);
  same(x.result.featureStop, []);
});

test('2026-11-06 fixer rule: the fixer prompt says to make no edits and answer addedFeature true when a fix needs a switch, setting or feature', async () => {
  const x = await featureRun(fixed());
  const prompt = (x.r.prompts['fix:c1-1'] || [''])[0];
  must(/make NO edits/.test(prompt) && /addedFeature true/.test(prompt), 'prompt: ' + prompt.slice(-600));
});

// Jackson, 2026-11-06: "Add a real check" - his rule is "a fixer may not add new switches, settings or features". Source of every test below: that quote.
// After a fix that changed a non-test file, a separate jx-refuter call (label featurecheck:<cause>) opens the real changed lines and functions and says whether the change adds one.
// Field names of its answer and the label are (mine): addsFeature, found, evidence; featurecheck:<cause>.
const checkRun = (reply, fixReply, args) => go(A({ fix: true, ...(args || {}) }), [{ when: /^find:/, reply: once(found([F('nf')])) }, { when: /^fix:/, reply: fixReply || fixed({ changed: [P('work.js')] }) }, { when: /^featurecheck:/, reply }]);
const checks = (x) => pick(x.calls, /^featurecheck:/);
test('2026-11-06 real check: a fix whose read-back hides the change but whose real lines add a setting is declined to Jackson (WAITING_ON_OWNER, featureStop)', async () => {
  const x = await checkRun(noFeature({ addsFeature: true, found: 'a new setting QUIET_MODE read from the config', evidence: P('work.js') + ':2 const q = cfg.quiet' }));
  assert.strictEqual(checks(x).length, 1, 'one feature check was made');
  goesToJackson(x, 'the checker found a new setting');
  const stop = x.result.featureStop;
  must(Array.isArray(stop) && stop.length === 1, 'one featureStop entry: ' + JSON.stringify(stop));
  must(String(stop[0].featureNeeded).includes('QUIET_MODE'), 'featureStop says what the checker found: ' + stop[0].featureNeeded);
  same(stop[0].changed, [P('work.js')]);
  assert.strictEqual(x.result.rounds, 1);
  assert.strictEqual(pick(x.calls, /^find:/).length, 1, 'no round-2 finder runs');
});

test('2026-11-06 real check: the checker says none, so the fix stays fixed', async () => {
  const x = await checkRun(noFeature());
  assert.strictEqual(checks(x).length, 1, 'the check ran');
  assert.strictEqual(statusOf(x.result, 'nf'), 'fixed');
  assert.strictEqual(x.result.verdict, 'CLEAN');
  same(x.result.featureStop, []);
});

test('2026-11-06 real check: a fix that changed only test files makes no feature check', async () => {
  for (const f of ['tests/new.test.js', 'tests/test_new.py', 'src/new_test.py', 'src/new.spec.ts', '__tests__/new.js']) {
    const x = await checkRun(noFeature({ addsFeature: true, found: 'should never be asked' }), fixed({ changed: [P(f)] }));
    assert.strictEqual(checks(x).length, 0, f + ': no check call');
    assert.strictEqual(statusOf(x.result, 'nf'), 'fixed', f);
  }
});

test('2026-11-06 real check: a checker that returns nothing usable is a feature stop (fail closed)', async () => {
  const bad = [null, 'text', [], {}, { addsFeature: 'no', found: '', evidence: P('work.js') + ':3 x' }, { addsFeature: false, found: '', evidence: '' },
    { addsFeature: false, found: '', evidence: 'looked fine, no line cited' }];
  for (const reply of bad) {
    const x = await checkRun(reply);
    assert.strictEqual(checks(x).length >= 1, true, JSON.stringify(reply) + ': the check was tried');
    goesToJackson(x, 'unusable checker answer ' + JSON.stringify(reply));
    must(/feature check/i.test(JSON.stringify(x.result.featureStop)), 'featureStop says the check gave nothing usable: ' + JSON.stringify(x.result.featureStop));
  }
});

// Jackson, 2026-11-06, choice 3: "Retry once, then me" - an unusable check is asked once more; if still unusable the run stops at him as before.
test('2026-11-06 real check retry: first answer unusable, second says none -> the fix stays fixed, exactly 2 checker calls', async () => {
  const x = await checkRun(({ n }) => (n === 1 ? null : noFeature()));
  assert.strictEqual(checks(x).length, 2, 'asked once more');
  assert.strictEqual(statusOf(x.result, 'nf'), 'fixed');
  assert.strictEqual(x.result.verdict, 'CLEAN');
  same(x.result.featureStop, []);
});

test('2026-11-06 real check retry: both answers unusable -> WAITING_ON_OWNER with featureStop, exactly 2 checker calls', async () => {
  const x = await checkRun(() => null);
  assert.strictEqual(checks(x).length, 2, 'asked once more, and no more');
  goesToJackson(x, 'both checks unusable');
  must(x.result.featureStop.length === 1 && /feature check/i.test(JSON.stringify(x.result.featureStop)), JSON.stringify(x.result.featureStop));
});

test('2026-11-06 real check retry: the retry counts against the cap (cap one short of it -> BLOCKED, only 1 checker call)', async () => {
  const open = await checkRun(() => null, undefined, { maxAgents: 100 });
  const k = open.calls.findIndex((c) => /^featurecheck:/.test(c.label));
  const capped = await checkRun(() => null, undefined, { maxAgents: k + 1 });
  assert.strictEqual(capped.result.verdict, 'BLOCKED');
  assert.strictEqual(checks(capped).length, 1, 'the retry was not made');
});

test('2026-11-06 real check: a checker call that throws twice is a feature stop (fail closed)', async () => {
  const x = await checkRun(() => { throw new Error('boom'); });
  goesToJackson(x, 'the checker threw');
  must(x.result.failures.some((f) => /^featurecheck:/.test(f.label)), 'the failed call is kept in failures');
});

test('2026-11-06 real check: the existing text scan stays as an early stop, and then no feature check is made', async () => {
  const scan = await checkRun(noFeature(), fixed({ changed: [P('work.py')], readBack: '+ mode = os.environ.get("X")' }));
  goesToJackson(scan, 'text scan');
  assert.strictEqual(checks(scan).length, 0, 'text scan stop: no check call');
  const said = await checkRun(noFeature(), fixed({ changed: [P('work.py')], addedFeature: true, featureNeeded: 'SWITCH-NAME' }));
  goesToJackson(said, 'addedFeature true');
  assert.strictEqual(checks(said).length, 0, 'addedFeature stop: no check call');
});

test('2026-11-06 real check: the checker is a jx-refuter on Sonnet or Haiku, in the Fix phase, with its own answer schema', async () => {
  const x = await checkRun(noFeature());
  const o = x.r.opts.find((q) => /^featurecheck:c1-1$/.test(q.label));
  must(o, 'a call labelled featurecheck:c1-1');
  assert.strictEqual(o.agentType, 'jx-refuter');
  must(['sonnet', 'haiku'].includes(o.model) && nonEmptyStr(o.effort), 'model and effort named: ' + o.model + '/' + o.effort);
  assert.strictEqual(o.phase, 'Fix');
  assert.strictEqual(o.schema.properties.addsFeature.type, 'boolean');
  must(o.schema.required.includes('addsFeature') && o.schema.required.includes('evidence'), 'addsFeature and evidence required');
  assert.deepStrictEqual(x.calls.filter((c) => c.agentType && !['jx-finder', 'jx-refuter', 'jx-investigator', 'jx-runner', 'jx-fixer', 'jx-council'].includes(c.agentType)), [], 'no new helper type');
  const x2 = await go(A({ fix: true, models: { refuter: { model: 'haiku', effort: 'low' } } }), [{ when: /^find:/, reply: once(found([F('nf')])) }, { when: /^fix:/, reply: fixed({ changed: [P('work.js')] }) }]);
  const o2 = x2.r.opts.find((q) => /^featurecheck:/.test(q.label));
  assert.strictEqual(o2.model + '/' + o2.effort, 'haiku/low', 'the refuter setting in models is used');
});
const nonEmptyStr = (s) => typeof s === 'string' && s.length > 0;

test('2026-11-06 real check: the checker prompt names the real changed lines and functions of the work files, quotes the rule, and does not hand it the fixer\'s own claims', async () => {
  const x = await checkRun(noFeature(), fixed({ changed: [P('work.js'), P('tests/work.test.js')], readBack: 'FIXER-CLAIM-READBACK', evidence: 'FIXER-CLAIM-EVIDENCE', proposal: 'FIXER-CLAIM-PROPOSAL',
    changedLines: [{ path: P('work.js'), from: 41, to: 47 }, { path: P('tests/work.test.js'), from: 9, to: 12 }],
    changedFunctions: [{ path: P('work.js'), name: 'parseRow', from: 30, to: 60 }, { path: P('tests/work.test.js'), name: 'case', from: 1, to: 20 }], callers: [{ path: P('work.js'), name: 'loadRows', from: 70, to: 90 }] }));
  const p = (x.r.prompts['featurecheck:c1-1'] || [''])[0];
  must(p.includes(P('work.js')) && /41/.test(p) && /47/.test(p), 'the changed lines of the work file: ' + p);
  must(p.includes('parseRow') && /30/.test(p) && /60/.test(p), 'the changed function');
  must(p.includes('loadRows') && /70/.test(p) && /90/.test(p), 'the caller');
  must(!p.includes('tests/work.test.js'), 'a test file is not part of the question');
  must(p.includes(JACKSON_RULE), 'the rule in his words');
  for (const w of ['switch', 'setting', 'option', 'environment', 'command-line', 'feature']) must(p.toLowerCase().includes(w), 'the prompt names ' + w);
  must(/Mode: feature check/.test(p), 'the mode is named');
  must(/Read|open/i.test(p), 'tells it to open the real file');
  for (const w of ['FIXER-CLAIM-READBACK', 'FIXER-CLAIM-EVIDENCE', 'FIXER-CLAIM-PROPOSAL']) must(!p.includes(w), 'the checker is not given the fixer\'s own ' + w);
});

test('2026-11-06 real check (choice 8): a fixer that gave no changed lines for a work file is asked once more, and no feature check is made until it answers; with no answer the run stops at Jackson', async () => {
  const x = await checkRun(noFeature(), fixed({ status: 'unresolved', changed: [P('work.js')], changedLines: [] }));
  assert.strictEqual(x.result.verdict, 'WAITING_ON_OWNER');
  assert.strictEqual(pick(x.calls, /^featurecheck:/).length, 0, 'no feature check without the lines');
});

test('2026-11-06 real check: the call counts against maxAgents (the call that would pass the cap is not made, the run is BLOCKED)', async () => {
  const open = await checkRun(noFeature(), undefined, { maxAgents: 100 });
  const k = open.calls.findIndex((c) => /^featurecheck:/.test(c.label));
  must(k > 0, 'the check is made, after the calls before it');
  const capped = await checkRun(noFeature(), undefined, { maxAgents: k });
  assert.strictEqual(capped.result.verdict, 'BLOCKED');
  must(/^agent cap reached/.test(capped.result.error), capped.result.error);
  must(capped.result.error.includes('featurecheck:c1-1'), 'the refused label is named: ' + capped.result.error);
  assert.strictEqual(checks(capped).length, 0);
  const exact = await checkRun(noFeature(), undefined, { maxAgents: k + 1 });
  assert.strictEqual(checks(exact).length, 1, 'with room for it, the check is made');
});

test('2026-11-06 real check: a fix declined by the checker does not run the post-fix test (no wasted call) when test-first is on', async () => {
  const x = await go(A({ fix: true, kind: 'built', check: 'run-checks' }), [{ when: /^find:/, reply: once(found([F('nf')])) }, { when: /^fix:/, reply: fixed({ changed: [P('work.js')] }) },
    { when: /^featurecheck:/, reply: noFeature({ addsFeature: true, found: 'a new flag', evidence: P('work.js') + ':2 flag' }) }]);
  goesToJackson(x, 'built work');
  assert.strictEqual(pick(x.calls, /^testpass:/).length, 0, 'no testpass call after a feature stop');
});

// Jackson, 2026-11-06: "Rounds 2 and 3 review only what changed since the last round, not the whole file again."
// Design, 2026-11-05: "the second round should produce less errors, if not any at all... just to find the crumbs"; round 1 is exhaustive.
// (mine): the field is changedLines: [{path, from, to}].
const laterFinders = (calls) => {
  const fixEnd = Math.max(...pick(calls, /^fix:/).map((c) => c.endOrder));
  return pick(calls, /^find:/).filter((c) => c.startOrder > fixEnd);
};
const rangeRun = (changedLines, extra = {}) => go(A({ target: [{ path: P('a.md'), lines: 1500 }], fix: true, ...extra }), [
  { when: /^find:/, reply: once(found([F('mid', 'medium', 'a.md', 750)])) },
  { when: /^fix:/, reply: fixed({ changed: [...new Set(changedLines.map((l) => l.path))], changedLines }) },
]);

test('2026-11-06 rounds 2 and 3: a round-2 finder prompt holds only the reported function range (no margin), not the piece or the file', async () => {
  const x = await rangeRun([{ path: P('a.md'), from: 740, to: 744 }]);
  const later = laterFinders(x.calls);
  assert.strictEqual(later.length, 1, 'one finder for one changed range, got ' + later.map((c) => c.label));
  const prompt = x.r.prompts[later[0].label][0];
  must(prompt.includes(P('a.md')), 'prompt names the file');
  must(prompt.includes('lines 740 to 744'), 'prompt holds the reported range, no margin: ' + prompt);
  must(!prompt.includes('lines 735 to 749'), 'no 5-line margin: ' + prompt);
  must(!prompt.includes('Your piece'), 'a round-2 prompt must not hand out a whole piece');
  must(!prompt.includes(P('b.md')), 'the unchanged file is not in the prompt');
});

test('2026-11-06 rounds 2 and 3: two changed files give one finder each, each prompt holds only its own range; each range is exactly the reported one', async () => {
  const x = await rangeRun([{ path: P('a.md'), from: 2, to: 3 }, { path: P('b.md'), from: 300, to: 301 }]);
  const later = laterFinders(x.calls);
  assert.strictEqual(later.length, 2, 'two finders: ' + later.map((c) => c.label));
  const prompts = later.map((c) => x.r.prompts[c.label][0]);
  const mine = (p) => p.split('\n').find((l) => l.indexOf('Your range:') === 0) || '';   // (the "Last round's fixes" line names every changed file)
  const pa = prompts.find((p) => mine(p).includes(P('a.md'))), pb = prompts.find((p) => mine(p).includes(P('b.md')));
  must(pa && pb && pa !== pb, 'one prompt per file');
  must(mine(pa).includes('lines 2 to 3'), 'a.md range: ' + mine(pa));
  must(mine(pb).includes('lines 300 to 301'), 'b.md range: ' + mine(pb));
});

test('2026-11-06 rounds 2 and 3: ranges that touch or overlap are read by one finder (mine: merged)', async () => {
  const x = await rangeRun([{ path: P('a.md'), from: 100, to: 104 }, { path: P('a.md'), from: 105, to: 108 }]);
  const later = laterFinders(x.calls);
  assert.strictEqual(later.length, 1, 'merged into one: ' + later.map((c) => c.label));
  must(x.r.prompts[later[0].label][0].includes('lines 100 to 108'), x.r.prompts[later[0].label][0]);
});

test('2026-11-06 rounds 2 and 3: no whole-work lens finder runs after round 1 (request, contradiction, rules)', async () => {
  const x = await rangeRun([{ path: P('a.md'), from: 740, to: 744 }], { rules: 'house rules' });
  same(pick(x.calls, /^whole:/).map((c) => c.label).sort(), ['whole:contradiction', 'whole:request', 'whole:rules', 'whole:silent-failure', 'whole:test-gaps'], 'each lens runs once, in round 1');
  const fixEnd = Math.max(...pick(x.calls, /^fix:/).map((c) => c.endOrder));
  assert.strictEqual(pick(x.calls, /^whole:/).filter((c) => c.startOrder > fixEnd).length, 0, 'no lens after the fix');
});

test('2026-11-06 a fixer answer with status fixed but no changedLines is unresolved, and says why', async () => {
  const noLines = fixed({ changed: [P('a.md')] }); delete noLines.changedLines;
  const x = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('nl')])) }, { when: /^fix:/, reply: noLines }]);
  assert.strictEqual(statusOf(x.result, 'nl'), 'unresolved');
  must(/did not say which lines and functions it changed/.test(x.result.findings.find((f) => String(f.problem).includes('problem nl')).evidence), 'evidence says the fixer did not say which lines and functions');
  const empty = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('el')])) }, { when: /^fix:/, reply: fixed({ changed: [P('a.md')], changedLines: [] }) }]);
  assert.strictEqual(statusOf(empty.result, 'el'), 'unresolved', 'an empty list is no list');
});

test('2026-11-06 a round that follows a round that changed nothing has nothing to review: no piece finder, no lens finder, and the run is not blocked', async () => {
  const x = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('keep')])) },
    { when: /^fix:/, reply: fixed({ status: 'unresolved', changed: [], changedLines: [] }) },
  ]);
  assert.strictEqual(pick(x.calls, /^find:/).length, 1, 'only the round-1 piece finder');
  same(pick(x.calls, /^whole:/).map((c) => c.label).sort(), ['whole:contradiction', 'whole:request', 'whole:silent-failure', 'whole:test-gaps'], 'only the round-1 lenses');
  must(x.result.verdict !== 'BLOCKED' && x.result.verdict !== 'CLEAN', 'ends by the existing rules, got ' + x.result.verdict + ' ' + x.result.error);
});

// Choice 8 replaces the old whole-file read for a changed file with no valid range. An invalid range is no range: the fixer is asked once more, then the run stops at Jackson.
test('2026-11-06 choice 8: invalid ranges count as none (ask, then stop)', async () => {
  const bad = [{ path: P('a.md'), from: 0, to: 5 }, { path: P('a.md'), from: 9, to: 4 }, { path: P('a.md'), from: 1.5, to: 4 }, { path: '/elsewhere/a.md', from: 1, to: 2 }];
  const x = await go(A({ fix: true, target: [{ path: P('a.md'), lines: 650 }], pieceLines: 300 }), [
    { when: /^find:/, reply: once(found([F('wf')])) },
    { when: /^fix:/, reply: fixed({ status: 'unresolved', changed: [P('a.md')], changedLines: bad }) },
  ]);
  assert.strictEqual(pick(x.calls, /^fixlines:/).length, 1);
  assert.strictEqual(x.result.verdict, 'WAITING_ON_OWNER');
  assert.strictEqual(laterFinders(x.calls).length, 0, 'no whole-file read');
});

// Jackson, 2026-11-06: "Ask once, then me" for a fixer that returns nothing usable at all (crashed or unusable answer).
const emptyFixerRun = (second) => go(A({ fix: true, target: [{ path: P('a.md'), lines: 650 }], pieceLines: 300 }), [
  { when: /^find:/, reply: once(found([F('gn')])) }, planRoot, { when: /^fix:/, reply: ({ n, opts }) => (n === 1 || !second ? null : second(opts)) },
]);
test('2026-11-06 Ask once, then me: an empty fixer answer, then a usable follow-up -> the run continues normally', async () => {
  const x = await emptyFixerRun((opts) => fixed({ changed: [P('a.md')] }));
  assert.strictEqual(pick(x.calls, /^fix:/).length, 2, 'one follow-up call to the fixer');
  assert.notStrictEqual(x.result.verdict, 'WAITING_ON_OWNER');
  assert.strictEqual(statusOf(x.result, 'gn'), 'fixed');
  assert.strictEqual(laterFinders(x.calls).length, 1, 'only the reported lines are read, not the whole file');
  assert.strictEqual(x.result.agentsUsed, x.calls.length, 'the follow-up counts against the cap');
});
test('2026-11-06 Ask once, then me: both fixer answers empty -> WAITING_ON_OWNER naming the files; no whole-file read next round', async () => {
  const x = await emptyFixerRun(null);
  assert.strictEqual(pick(x.calls, /^fix:/).length, 2, 'asked once more, not more');
  assert.strictEqual(x.result.verdict, 'WAITING_ON_OWNER');
  must(String(x.result.error).includes(P('a.md')) && /returned nothing usable/.test(x.result.error), 'error: ' + x.result.error);
  assert.strictEqual(laterFinders(x.calls).length, 0, 'no whole-file read');
  assert.strictEqual(x.result.agentsUsed, x.calls.length, 'the follow-up counts against the cap');
});
test('2026-11-06 Ask once, then me: two throws also stop at Jackson naming the files', async () => {
  const x = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('th')])) }, planRoot, { when: /^fix:/, reply: () => { throw new Error('down'); } }]);
  assert.strictEqual(x.result.verdict, 'WAITING_ON_OWNER');
  must(String(x.result.error).includes(P('a.md')), x.result.error);
});

// Jackson, 2026-11-06, choice 8: "Ask once, then Stop and tell me". The label fixlines:<cause id> for the follow-up call is mine.
const noRanges = (extra = {}) => fixed({ changed: [P('a.md')], changedLines: [], ...extra });
test('2026-11-06 choice 8: a fixer that changed a file but gave no changedLines is asked once more; the ranges it then gives are the ones read next round', async () => {
  const x = await go(A({ fix: true, target: [{ path: P('a.md'), lines: 1500 }] }), [
    { when: /^find:/, reply: once(found([F('ask', 'medium', 'a.md', 750)])) },
    { when: /^fix:/, reply: noRanges() },
    { when: /^fixlines:/, reply: { changedLines: [{ path: P('a.md'), from: 100, to: 104 }], changedFunctions: [{ path: P('a.md'), name: 'fn', from: 90, to: 110 }] } },
  ]);
  assert.strictEqual(pick(x.calls, /^fixlines:/).length, 1, 'exactly one follow-up call');
  assert.strictEqual(pick(x.calls, /^fixlines:/)[0].agentType, 'jx-fixer', 'asked of the fixer');
  const later = laterFinders(x.calls);
  assert.strictEqual(later.length, 1, 'one finder for the one range, got ' + later.map((c) => c.label));
  must(x.r.prompts[later[0].label][0].includes('lines 90 to 110'), x.r.prompts[later[0].label][0]);
  must(x.result.verdict !== 'WAITING_ON_OWNER', 'no stop when the follow-up answers');
});
test('2026-11-06 choice 8: still no ranges after the follow-up -> WAITING_ON_OWNER naming the file and "the fixer did not say which lines and functions it changed"; no whole-file read; the follow-up counts against the cap', async () => {
  const x = await go(A({ fix: true, target: [{ path: P('a.md'), lines: 1500 }] }), [
    { when: /^find:/, reply: once(found([F('stop', 'medium', 'a.md', 750)])) },
    { when: /^fix:/, reply: noRanges() },
    { when: /^fixlines:/, reply: { changedLines: [] } },
  ]);
  assert.strictEqual(x.result.verdict, 'WAITING_ON_OWNER');
  must(String(x.result.error).includes(P('a.md')) && String(x.result.error).includes('the fixer did not say which lines and functions it changed'), 'error: ' + x.result.error);
  assert.strictEqual(pick(x.calls, /^fixlines:/).length, 1, 'asked once, not twice');
  assert.strictEqual(laterFinders(x.calls).length, 0, 'no finder (no whole-file read) after the fix');
  assert.strictEqual(x.result.agentsUsed, x.calls.length, 'every call, the follow-up too, is counted');
});
test('2026-11-06 choice 8: no answer at all to the follow-up also stops at Jackson', async () => {
  const x = await go(A({ fix: true }), [{ when: /^find:/, reply: once(found([F('nul')])) }, { when: /^fix:/, reply: noRanges() }, { when: /^fixlines:/, reply: null }]);
  assert.strictEqual(x.result.verdict, 'WAITING_ON_OWNER');
  must(String(x.result.error).includes(P('a.md')), x.result.error);
});

// (mine): a piece, range or lens no finder returned is carried into the next round as it was: it was never read.
test('2026-11-06 a whole-work lens that returns nothing is retried once right away; if still unread the review is BLOCKED and nothing is carried to the next round (mine)', async () => {
  const x = await go(A({ fix: true }), [
    { when: 'whole:contradiction', reply: null },
    { when: /^find:/, reply: once(found([F('lc')])) },
    { when: /^fix:/, reply: fixed({ changed: [P('a.md')], changedLines: [{ path: P('a.md'), from: 10, to: 12 }] }) },
  ]);
  const lens = pick(x.calls, /^whole:contradiction$/);
  assert.strictEqual(lens.length, 2, 'the lens is called exactly twice: the first try and one retry, got ' + lens.length);
  must(x.calls.filter((c) => /^(find:r|fix:)/.test(c.label)).length === 0, 'no round-2 finder and no fix call: ' + x.calls.map((c) => c.label));
  assert.strictEqual(x.result.verdict, 'BLOCKED');
  must(String(x.result.error).includes('whole:contradiction') && /round 1/.test(x.result.error), 'BLOCKED names the lens and round 1: ' + x.result.error);
});


// ---------- 2026-11-06 test-first fixing ----------
// Jackson, 2026-11-06: "Build, test on file 1" (test-first fixing, from the test-driven-development skill: "Write a failing test before writing the code that makes it pass").
const FIXPLAN = 'SECRET-FIX-PLAN-77';
const planRoot = { when: /^root:/, reply: { root: 'the root', rival: 'a rival', propagation: false, grade: 'strong', fixPlan: FIXPLAN, files: note([P('a.md')]) } };
const oneFinding = (tag = 'tf') => ({ when: /^find:/, reply: once(found([F(tag)])) });
const r1 = (calls, re) => byStart(pick(calls, re));

test('2026-11-06 test first (built + fix): test step, then test run that fails, then the fix, then test run that passes, then the after-check; the test step prompt holds the finding but not the fix plan', async () => {
  const { result, calls, r } = await go(BUILT(), [oneFinding('tf'), planRoot, { when: /^fix:/, reply: ({ opts }) => fixed({ changed: uniq(opts) }) }]);
  const [nt, tfail, fx, tpass, after] = [/^newtest:c1-1$/, /^testfail:c1-1$/, /^fix:c1-1$/, /^testpass:c1-1$/, /^check:after:r1$/].map((re) => { const c = pick(calls, re); assert.strictEqual(c.length, 1, String(re) + ' should run once, ran ' + c.length); return c[0]; });
  must(nt.endOrder < tfail.startOrder && tfail.endOrder < fx.startOrder && fx.endOrder < tpass.startOrder && tpass.endOrder < after.startOrder, 'order: newtest, testfail, fix, testpass, check:after');
  assert.strictEqual(nt.agentType, 'jx-fixer'); assert.strictEqual(tfail.agentType, 'jx-runner'); assert.strictEqual(tpass.agentType, 'jx-runner');
  const np = r.prompts[nt.label][0];
  must(np.includes('problem tf') && np.includes('failure tf'), 'the test step prompt holds the finding and its failure');
  must(!np.includes(FIXPLAN), 'the test step prompt must not hold the fix plan or proposal');
  must(/test/i.test(np) && /only/i.test(np), 'the test step prompt says it may only write tests');
  must(r.prompts[tfail.label][0].includes('run-new-test') && r.prompts[tpass.label][0].includes('run-new-test'), 'both runs get the exact test command');
  const fp = r.prompts[fx.label][0];
  const tf = P('tests/t-c1-1.test.js');
  must(fp.includes(tf) && fp.includes('run-new-test'), 'the fix prompt names the new test and its command');
  must(/make (it|this test) pass/i.test(fp) && /do not edit (the|this) test/i.test(fp), 'the fix prompt says make it pass without editing the test');
  assert.strictEqual(statusOf(result, 'tf'), 'fixed');
  assert.strictEqual(result.verdict, 'CLEAN');
});

test('2026-11-06 test first: a test that passes before the fix is unresolved with that reason, and no fix call is made', async () => {
  const { result, calls } = await go(BUILT(), [oneFinding('tp'), { when: /^testfail:/, reply: { exitCode: 0, output: 'all green' } }]);
  assert.strictEqual(pick(calls, /^fix:/).length, 0, 'no fix call');
  assert.strictEqual(statusOf(result, 'tp'), 'unresolved');
  const f = result.findings.find((x) => String(x.problem).includes('problem tp'));
  must(/passed before the fix/i.test(f.evidence), 'evidence gives the reason: ' + f.evidence);
  assert.notStrictEqual(result.verdict, 'CLEAN');
});

test('2026-11-06 test first: a test run before the fix that did not run (or has no exit code) is unresolved, and no fix call is made', async () => {
  for (const bad of [{ exitCode: -1, ran: false, output: 'refused' }, { output: 'no number' }]) {
    const { result, calls } = await go(BUILT(), [oneFinding('tn'), { when: /^testfail:/, reply: bad }]);
    assert.strictEqual(pick(calls, /^fix:/).length, 0, 'no fix call');
    assert.strictEqual(statusOf(result, 'tn'), 'unresolved');
  }
});

test('2026-11-06 test first: the test step touching a non-test file (inside or outside the work folder) is unresolved, and no test run and no fix call follow', async () => {
  for (const touched of [P('a.md'), '/elsewhere/code.js']) {
    const { result, calls } = await go(BUILT(), [oneFinding('tt'), { when: /^newtest:/, reply: tester({ changed: [P('tests/new.test.js'), touched] }) }]);
    assert.strictEqual(pick(calls, /^(testfail|testpass|fix):/).length, 0, touched + ': no test run, no fix');
    assert.strictEqual(statusOf(result, 'tt'), 'unresolved', touched);
    const f = result.findings.find((x) => String(x.problem).includes('problem tt'));
    must(f.evidence.includes(touched) && /non-test file/i.test(f.evidence), touched + ': evidence names the file: ' + f.evidence);
  }
});

test('2026-11-06 test first: a test step with no command, no test file, a test file outside the changed list, or nothing returned is unresolved; no run and no fix follow', async () => {
  const cases = [['no command', tester({ testCommand: '' })], ['no file', tester({ testFile: '' })], ['file not changed', tester({ changed: [P('tests/other.test.js')] })], ['file not a test path', tester({ testFile: P('a.md'), changed: [P('a.md')] })], ['nothing returned', null]];
  for (const [name, reply] of cases) {
    const { result, calls } = await go(BUILT(), [oneFinding('tc'), { when: /^newtest:/, reply }]);
    assert.strictEqual(pick(calls, /^(testfail|testpass|fix):/).length, 0, name + ': no run, no fix');
    assert.strictEqual(statusOf(result, 'tc'), 'unresolved', name);
  }
});

test('2026-11-06 test first: a fix that edits the new test is unresolved and its test is not run as proof', async () => {
  const { result } = await go(BUILT(), [oneFinding('te'), { when: /^fix:/, reply: ({ opts }) => fixed({ changed: uniq(opts).concat([P('tests/t-' + opts.label.slice(4) + '.test.js')]) }) }]);
  assert.strictEqual(statusOf(result, 'te'), 'unresolved');
  const f = result.findings.find((x) => String(x.problem).includes('problem te'));
  must(/edited the (new )?test/i.test(f.evidence), 'evidence gives the reason: ' + f.evidence);
});

test('2026-11-06 test first: the new test must pass after the fix; a failing, unrun or no-number result is unresolved', async () => {
  for (const bad of [{ exitCode: 1, output: 'still red' }, { exitCode: -1, ran: false, output: 'refused' }, { output: 'no number' }]) {
    const { result, calls } = await go(BUILT(), [oneFinding('ta'), { when: /^testpass:/, reply: bad }]);
    assert.strictEqual(pick(calls, /^testpass:c1-1$/).length >= 1, true, 'the test was run after the fix');
    assert.strictEqual(statusOf(result, 'ta'), 'unresolved', JSON.stringify(bad));
    assert.notStrictEqual(result.verdict, 'CLEAN');
  }
});

test('2026-11-06 test first: only built work in fix mode; writing work and report-only runs make no test step and no test run', async () => {
  const a = await go(A({ fix: true }), [oneFinding('tw')]);
  assert.strictEqual(pick(a.calls, /^fix:/).length >= 1, true, 'writing work still gets its fix');
  assert.strictEqual(pick(a.calls, /^(newtest|testfail|testpass):/).length, 0, 'writing work: no test step');
  const b = await go(A({ kind: 'built', check: 'run-check' }), [oneFinding('tr')]);
  assert.strictEqual(pick(b.calls, /^(newtest|testfail|testpass|fix):/).length, 0, 'report-only: none');
});

test('2026-11-06 test first: the test step and both test runs count against maxAgents like any other call', async () => {
  const full = await go(BUILT(), [oneFinding('tm')]);
  const total = full.calls.length;
  assert.strictEqual(pick(full.calls, /^(newtest|testfail|testpass):/).length >= 3, true, 'the test calls were made');
  const capped = await go(BUILT({ maxAgents: total - 1 }), [oneFinding('tm')]);
  assert.strictEqual(capped.calls.length <= total - 1, true, 'never more calls than the cap');
  assert.strictEqual(capped.result.verdict, 'BLOCKED');
  must(/^agent cap reached/.test(capped.result.error), capped.result.error);
});

// Jackson, 2026-11-06: "Build, test on file 1" for a sharper round 1 (code-review-and-quality: "correctness, readability, architecture, security, and performance"; the review toolkit's silent-failure and test-coverage checks).
test('2026-11-06 (a) the round-1 piece finder prompt asks about all five areas in plain words', async () => {
  const { r } = await go(A());
  const p = String(r.prompts['find:p1'][0]);
  for (const a of ['correctness', 'readability', 'design', 'security', 'speed']) must(p.includes(a), 'the piece prompt names ' + a);
  for (const q of ['does it do what it claims', 'can another reader follow it', 'does it fit the rest of the system', 'can it be misused or leak', 'needlessly slow or wasteful']) must(p.toLowerCase().includes(q), 'the piece prompt asks: ' + q);
});

test('2026-11-06 (b) round 1 runs the whole-work lenses silent-failure and test-gaps, each told what it means', async () => {
  const { calls, r } = await go(A());
  same(pick(calls, /^whole:/).map((c) => c.label).sort(), ['whole:contradiction', 'whole:request', 'whole:silent-failure', 'whole:test-gaps']);
  must(/caught, ignored or turned into a pass/.test(r.prompts['whole:silent-failure'][0]), 'silent-failure says what it looks for');
  must(/no test would catch/.test(r.prompts['whole:test-gaps'][0]), 'test-gaps says what it looks for');
});

test('2026-11-06 (b) round 2 and later run neither new lens, and the five-area question is not asked of changed-line ranges', async () => {
  const x = await rangeRun([{ path: P('a.md'), from: 740, to: 744 }], { rules: 'house rules' });
  must(pick(x.calls, /^whole:(silent-failure|test-gaps)$/).length === 2, 'each new lens runs exactly once, in round 1');
  const fixEnd = Math.max(...pick(x.calls, /^fix:/).map((c) => c.endOrder));
  assert.strictEqual(pick(x.calls, /^whole:/).filter((c) => c.startOrder > fixEnd).length, 0, 'no lens after the fix');
  const later = laterFinders(x.calls);
  must(later.length > 0, 'a range finder ran');
  must(!x.r.prompts[later[0].label][0].includes('can it be misused or leak'), 'a range prompt does not carry the five-area question');
});

// Jackson, 2026-11-06: "Build, test on file 1", including: skip the duplicate test run. The research note inferred that a fix round's after-check and the next round's starting check run the same command on the same unchanged files.
test('2026-11-06 reuse (a) round 2 starts with no new check call when nothing changed since round 1\'s after-check, and its finders get the after-check result', async () => {
  const rules = [oneFinding('ru'), { when: /^fix:/, reply: ({ opts }) => fixed({ changed: uniq(opts) }) },
    { when: /^check:r\d+$/, reply: { exitCode: 0, output: 'START-OUT-11' } }, { when: /^check:after:/, reply: { exitCode: 0, output: 'AFTER-OUT-91' } }];
  const { result, calls, r } = await go(BUILT(), rules);
  same(pick(calls, /^check:r\d+$/).map((c) => c.label), ['check:r1']);
  same(pick(calls, /^check:after:/).map((c) => c.label), ['check:after:r1']);
  const later = laterFinders(calls);
  must(later.length > 0, 'a round-2 finder ran');
  must(later.every((c) => r.prompts[c.label][0].includes('AFTER-OUT-91') && !r.prompts[c.label][0].includes('START-OUT-11')), 'round-2 finders hold the after-check output');
  assert.strictEqual(result.verdict, 'CLEAN');
});

test('2026-11-06 reuse (b) a change after the after-check forces a fresh round check', async () => {
  // Round 1 fix is not accepted; round 2 reuses round 1\'s after-check; the council fixer of round 2 returns nothing (it may have edited files, with no check after), so round 3 must run check:r3.
  const rules = [oneFinding('rb'), { when: /^fix:c\d+-council$/, reply: null }, { when: /^fix:/, reply: ({ opts }) => fixed({ status: 'unresolved', changed: uniq(opts) }) },
    { when: /^check:r\d+$/, reply: ({ opts }) => ({ exitCode: 0, output: 'START-' + opts.label }) }, { when: /^check:after:/, reply: ({ opts }) => ({ exitCode: 0, output: 'AFTER-' + opts.label }) }];
  const { calls } = await go(BUILT(), rules);
  same(pick(calls, /^check:r\d+$/).map((c) => c.label), ['check:r1', 'check:r3']);
  must(pick(calls, /^fix:c2-council$/).length > 0, 'the council fixer ran in round 2');
});

test('2026-11-06 reuse (c) an after-check that did not run is never reused: the next round runs its own check', async () => {
  const rules = [oneFinding('rc'), { when: /^fix:/, reply: ({ opts }) => fixed({ changed: uniq(opts) }) }, { when: /^check:after:/, reply: { ran: false, exitCode: 0, output: 'never ran' } }];
  const { calls } = await go(BUILT(), rules);
  must(pick(calls, /^check:r2$/).length === 1, 'round 2 ran its own check');
});

// ---------- 2026-11-06 whole function and its callers in rounds 2 and 3 ----------
// Jackson, 2026-11-06: "Whole function" and "Yes, all guards": in review rounds 2 and 3, instead of each changed line range plus 5 lines either side,
// the finder re-reads (a) the whole function the change sits in, (b) every function in the same file that calls that function, one level up;
// for text files (no functions, e.g. .md) the section under the nearest heading. Each re-read range is capped at pieceLines; a longer one is split into pieces as today.
// (mine): the fixer's answer carries changedFunctions and callers, each [{path, name, from, to}]; for a text file name is the heading and from/to the section.
const fnRun = (fx, extra = {}) => go(A({ target: [{ path: P('a.md'), lines: 1500 }], fix: true, ...extra }), [
  { when: /^find:/, reply: once(found([F('mid', 'medium', 'a.md', 750)])) },
  { when: /^fix:/, reply: fixed({ changed: [P('a.md')], changedLines: [{ path: P('a.md'), from: 740, to: 744 }], ...fx }) },
]);
const rangeLines = (x) => laterFinders(x.calls).map((c) => (x.r.prompts[c.label][0].split('\n').find((l) => l.indexOf('Your range:') === 0) || '')).sort();

test('2026-11-06 whole function (a): a round-2 finder re-reads the whole reported function and the function in the same file that calls it, with no margin', async () => {
  const x = await fnRun({ changedFunctions: [{ path: P('a.md'), name: 'parseRow', from: 730, to: 760 }], callers: [{ path: P('a.md'), name: 'loadAll', from: 900, to: 920 }] });
  const lines = rangeLines(x);
  assert.strictEqual(lines.length, 2, 'one finder for the function, one for its caller: ' + lines.join(' | '));
  must(lines.some((l) => l.includes(P('a.md') + ' lines 730 to 760 ')), 'the whole function, no margin: ' + lines.join(' | '));
  must(lines.some((l) => l.includes(P('a.md') + ' lines 900 to 920 ')), 'the caller, no margin: ' + lines.join(' | '));
});

test('2026-11-06 whole function (b): a re-read range longer than pieceLines is split into pieces of at most pieceLines lines that cover all of it', async () => {
  const x = await fnRun({ changedFunctions: [{ path: P('a.md'), name: 'bigFn', from: 700, to: 860 }] }, { pieceLines: 50 });
  const spans = rangeLines(x).map((l) => l.match(/lines (\d+) to (\d+)/)).map((m) => [+m[1], +m[2]]).sort((p, q) => p[0] - q[0]);
  must(spans.length >= 4, 'a 161-line function at pieceLines 50 is at least 4 finders, got ' + JSON.stringify(spans));
  must(spans.every(([f, t]) => t - f + 1 <= 50), 'no piece over pieceLines: ' + JSON.stringify(spans));
  assert.strictEqual(spans[0][0], 700, 'starts at the function start');
  assert.strictEqual(spans[spans.length - 1][1], 860, 'ends at the function end');
  must(spans.every((s, i) => i === 0 || s[0] === spans[i - 1][1] + 1), 'pieces follow each other with no gap or overlap: ' + JSON.stringify(spans));
});

test('2026-11-06 whole function (c) (choice 10 replaces the margin fallback): no function info, empty lists, or a function that does not hold the change -> one follow-up, then WAITING_ON_OWNER naming the file; no margin read', async () => {
  for (const [name, fx] of [['missing', { changedFunctions: undefined }], ['empty', { changedFunctions: [], callers: [] }], ['not around the change', { changedFunctions: [{ path: P('a.md'), name: 'other', from: 100, to: 200 }] }],
    ['invalid', { changedFunctions: [{ path: P('a.md'), name: 'bad', from: 0, to: 5 }, { path: P('a.md'), name: '', from: 730, to: 760 }, { path: '/elsewhere/a.md', name: 'out', from: 730, to: 760 }] }]]) {
    const x = await fnRun(fx);
    assert.strictEqual(x.result.verdict, 'WAITING_ON_OWNER', name);
    must(String(x.result.error).includes(P('a.md')), name + ': error names the file: ' + x.result.error);
    assert.strictEqual(pick(x.calls, /^fixlines:/).length, 1, name + ': asked once');
    assert.strictEqual(laterFinders(x.calls).length, 0, name + ': no margin read');
  }
});

test('2026-11-06 whole function (d): a text file (no functions) is re-read as the section under the nearest heading the fixer reported', async () => {
  const x = await fnRun({ changedFunctions: [{ path: P('a.md'), name: '## Rules for the agent', from: 700, to: 790 }] });
  const lines = rangeLines(x);
  assert.strictEqual(lines.length, 1, 'one finder for the section: ' + lines.join(' | '));
  must(lines[0].includes(P('a.md') + ' lines 700 to 790 '), 'the whole section, no margin: ' + lines[0]);
});

test('2026-11-06 whole function (e): a reported caller in a file the change is not in is not read (mine: the caller search is the same file)', async () => {
  const x = await fnRun({ changedFunctions: [{ path: P('a.md'), name: 'parseRow', from: 730, to: 760 }], callers: [{ path: P('b.md'), name: 'elsewhere', from: 10, to: 30 }] });
  const lines = rangeLines(x);
  assert.strictEqual(lines.length, 1, lines.join(' | '));
  must(lines[0].includes(P('a.md') + ' lines 730 to 760 '), lines[0]);
});

test('2026-11-06 whole function (f): the fixer prompt asks for changedFunctions and callers, in plain words, with the text-file rule', async () => {
  const x = await fnRun({});
  const p = x.r.prompts['fix:c1-1'][0];
  must(p.includes('changedFunctions') && p.includes('callers'), 'prompt names both fields: ' + p.slice(-1500));
  must(/heading/i.test(p), 'prompt says what to give for a text file');
});

test('2026-11-06 whole function (g): round 3 re-reads the function and caller that round 2\'s fix reported', async () => {
  const x = await go(A({ target: [{ path: P('a.md'), lines: 1500 }], fix: true }), [
    { when: 'find:p3', reply: once(found([F('r1', 'medium', 'a.md', 750)])) },
    { when: /^find:r2-/, reply: once(found([F('r2', 'medium', 'a.md', 511)])) },
    { when: 'fix:c1-1', reply: fixed({ changed: [P('a.md')], changedLines: [{ path: P('a.md'), from: 740, to: 744 }], changedFunctions: [{ path: P('a.md'), name: 'f1', from: 730, to: 760 }] }) },
    { when: 'fix:c2-1', reply: fixed({ changed: [P('a.md')], changedLines: [{ path: P('a.md'), from: 510, to: 512 }], changedFunctions: [{ path: P('a.md'), name: 'f2', from: 500, to: 560 }], callers: [{ path: P('a.md'), name: 'g2', from: 600, to: 620 }] }) },
  ]);
  const r3 = pick(x.calls, /^find:r3-/).map((c) => (x.r.prompts[c.label][0].split('\n').find((l) => l.indexOf('Your range:') === 0) || ''));
  assert.strictEqual(r3.length, 2, 'round 3 has a finder for the function and one for its caller: ' + r3.join(' | '));
  must(r3.some((l) => l.includes(' lines 500 to 560 ')) && r3.some((l) => l.includes(' lines 600 to 620 ')), r3.join(' | '));
});

// ---- Jackson, 2026-11-06, choice 9: "Include other files" ----
// Rounds 2 and 3 also re-read functions that call a changed function when they live in the other files of the same work, capped at pieceLines. The input is workFiles (name is his task wording).
const C9 = '2026-11-06 choice 9 "Include other files": ';
const fnFx = { changedFunctions: [{ path: P('a.md'), name: 'parseRow', from: 730, to: 760 }] };
test(C9 + 'a caller in a file listed in workFiles is read in round 2', async () => {
  const x = await fnRun({ ...fnFx, callers: [{ path: P('b.md'), name: 'elsewhere', from: 10, to: 30 }] }, { workFiles: [P('b.md')] });
  const lines = rangeLines(x);
  assert.strictEqual(lines.length, 2, lines.join(' | '));
  must(lines.some((l) => l.includes(P('b.md') + ' lines 10 to 30 ')), 'the caller in the listed file: ' + lines.join(' | '));
  must(lines.some((l) => l.includes(P('a.md') + ' lines 730 to 760 ')), 'the changed function: ' + lines.join(' | '));
});
test(C9 + 'a caller in a file not listed in workFiles is not read; a same-file caller still is', async () => {
  const x = await fnRun({ ...fnFx, callers: [{ path: P('c.md'), name: 'unlisted', from: 10, to: 30 }, { path: P('a.md'), name: 'loadAll', from: 900, to: 920 }] }, { workFiles: [P('b.md')] });
  const lines = rangeLines(x);
  assert.strictEqual(lines.length, 2, lines.join(' | '));
  must(!lines.some((l) => l.includes(P('c.md'))), 'c.md is not in workFiles: ' + lines.join(' | '));
  must(lines.some((l) => l.includes(P('a.md') + ' lines 900 to 920 ')), 'the same-file caller: ' + lines.join(' | '));
});
test(C9 + 'an empty workFiles list means same file only', async () => {
  const x = await fnRun({ ...fnFx, callers: [{ path: P('b.md'), name: 'elsewhere', from: 10, to: 30 }] }, { workFiles: [] });
  const lines = rangeLines(x);
  assert.strictEqual(lines.length, 1, lines.join(' | '));
  must(lines[0].includes(P('a.md')), lines[0]);
});
test(C9 + 'a caller range in a listed file longer than pieceLines is split into pieces of at most pieceLines', async () => {
  const x = await fnRun({ ...fnFx, callers: [{ path: P('b.md'), name: 'bigCaller', from: 100, to: 260 }] }, { workFiles: [P('b.md')], pieceLines: 50 });
  const spans = rangeLines(x).filter((l) => l.includes(P('b.md'))).map((l) => l.match(/lines (\d+) to (\d+)/)).map((m) => [+m[1], +m[2]]).sort((p, q) => p[0] - q[0]);
  must(spans.length >= 4, 'a 161-line caller at pieceLines 50 is at least 4 finders: ' + JSON.stringify(spans));
  must(spans.every(([f, t]) => t - f + 1 <= 50), 'no piece over pieceLines: ' + JSON.stringify(spans));
  assert.strictEqual(spans[0][0], 100); assert.strictEqual(spans[spans.length - 1][1], 260);
});
test(C9 + 'the fixer is asked to report callers in the workFiles too', async () => {
  const x = await fnRun({}, { workFiles: [P('b.md')] });
  const p = x.r.prompts['fix:c1-1'][0];
  must(p.includes(P('b.md')), 'prompt names the listed file: ' + p.slice(-1800));
  must(!p.includes('do not list other files'), 'the old same-file-only sentence is gone');
});
test(C9 + 'a bad workFiles shape is BLOCKED with zero calls and the error names workFiles', async () => {
  for (const bad of ['b.md', P('b.md'), 5, {}, [5], ['relative/b.md'], [''], [P('b.md'), null]]) {
    const x = await go(A({ fix: true, workFiles: bad }), []);
    assert.strictEqual(x.result.verdict, 'BLOCKED', JSON.stringify(bad));
    must(String(x.result.error).indexOf('workFiles') === 0, JSON.stringify(bad) + ': ' + x.result.error);
    assert.strictEqual(x.calls.length, 0, JSON.stringify(bad) + ': zero calls');
    assert.strictEqual(x.result.agentsUsed, 0);
  }
});
test(C9 + 'the old "same file only (mine" notes are gone from workflow.js and verdicts.md', async () => {
  const dir = path.resolve('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests', '..');
  must(!/same file only \(mine/.test(fs.readFileSync(SCRIPT, 'utf8')), 'workflow.js still has the note');
  must(!/same file as that function \(mine/.test(fs.readFileSync(path.join(dir, 'reference/verdicts.md'), 'utf8')), 'verdicts.md still has the note');
  must(/workFiles/.test(fs.readFileSync(path.join(dir, 'reference/inputs.md'), 'utf8')), 'inputs.md does not document workFiles');
});

// ---- Jackson, 2026-11-06: "Retry once, then block" ----
// His rule: when a finder returns nothing usable, so part of the file goes unread, retry that finder once right away; if still unread, the review is BLOCKED, naming exactly which part was never read.
// He also said: remove the carry-into-next-round path for unread pieces; retry calls count against the helper cap.
const R1B = '2026-11-06 "Retry once, then block": ';
test(R1B + 'a finder whose first call returns nothing is retried once and, when the retry reads, nothing is blocked (also when every finder failed the first time)', async () => {
  for (const fix of [false, true]) {
    const { result, calls } = await go(A({ fix }), [{ when: /^(find|whole):/, reply: ({ n }) => (n === 1 ? null : EMPTY()) }]);
    assert.strictEqual(result.verdict, 'CLEAN', 'fix=' + fix + ': got ' + result.verdict + ' (' + result.error + ')');
    assert.strictEqual(result.error, null);
    for (const l of ['find:p1', 'whole:request', 'whole:contradiction', 'whole:silent-failure', 'whole:test-gaps']) assert.strictEqual(pick(calls, new RegExp('^' + l + '$')).length, 2, l + ' is called twice: once, then one retry');
  }
});

test(R1B + 'a piece still unread after its one retry is BLOCKED right then, naming the piece, its file and its lines; it is not carried into another round', async () => {
  for (const fix of [false, true]) {
    const order = [];
    const idx = (opts) => { if (!/^find:p\d+$/.test(opts.label)) return -1; if (!order.includes(opts.label)) order.push(opts.label); return order.indexOf(opts.label); };
    const { result, calls } = await go(A({ fix, target: [{ path: P('a.md'), lines: 600 }], pieceLines: 300 }), [
      { when: /^find:/, reply: ({ opts, n }) => (idx(opts) === 0 ? null : n === 1 ? found([F('rb', 'medium', 'a.md', 350)]) : EMPTY()) },
      { when: /^fix:/, reply: fixed({ status: 'unresolved' }) },
    ]);
    assert.strictEqual(result.verdict, 'BLOCKED', 'fix=' + fix + ': got ' + result.verdict);
    const err = String(result.error);
    must(err.includes(order[0]) && err.includes(P('a.md')) && err.includes('lines 1 to 300'), 'error names the piece, the file and the lines: ' + err);
    must(!err.includes(order[1]), 'error does not name the piece that was read: ' + err);
    assert.strictEqual(pick(calls, new RegExp('^' + order[0] + '$')).length, 2, 'one call and one retry, nothing more (no carry), fix=' + fix);
    assert.strictEqual(result.rounds, 1, 'the run stops in the round that left the piece unread, fix=' + fix + ', rounds=' + result.rounds);
    assert.strictEqual(pick(calls, /^find:r\d/).length, 0, 'no later round reads anything');
    must(result.findings.some((f) => String(f.problem).includes('problem rb')), 'the finding stays in the result');
  }
});

test(R1B + 'a lens still unread after its one retry is BLOCKED naming that lens', async () => {
  const { result, calls } = await go(A(), [{ when: 'whole:contradiction', reply: null }]);
  assert.strictEqual(result.verdict, 'BLOCKED');
  must(String(result.error).includes('whole:contradiction') && !String(result.error).includes('whole:request'), 'error names only whole:contradiction: ' + result.error);
  assert.strictEqual(pick(calls, /^whole:contradiction$/).length, 2, 'one call and one retry');
});

test(R1B + 'a round-2 range finder is retried once; when the retry reads, the run goes on', async () => {
  const { result, calls } = await go(A({ fix: true }), [
    { when: 'find:p1', reply: once(found([F('r2a', 'medium', 'a.md', 2)])) },
    { when: /^find:r2-/, reply: ({ n }) => (n === 1 ? null : EMPTY()) },
  ]);
  assert.strictEqual(pick(calls, /^find:r2-1$/).length, 2, 'the range finder is called twice');
  assert.notStrictEqual(result.verdict, 'BLOCKED', 'got ' + result.verdict + ' (' + result.error + ')');
});

test(R1B + 'a round-2 range still unread after its retry is BLOCKED naming the file and the lines; no round 3', async () => {
  const { result, calls } = await go(A({ fix: true }), [
    { when: 'find:p1', reply: once(found([F('r2b', 'medium', 'a.md', 2)])) },
    { when: /^find:r2-/, reply: null },
  ]);
  assert.strictEqual(result.verdict, 'BLOCKED', 'got ' + result.verdict);
  const err = String(result.error);
  must(err.includes('find:r2-1') && err.includes(P('a.md')) && err.includes('lines 1 to 3'), 'error names the range, the file and the lines: ' + err);
  assert.strictEqual(pick(calls, /^find:r2-1$/).length, 2, 'one call and one retry');
  assert.strictEqual(result.rounds, 2);
  assert.strictEqual(pick(calls, /^find:r3-/).length, 0, 'the unread range is not carried into round 3');
});

test(R1B + 'the retry counts against the helper cap: a cap that stops it is BLOCKED by the cap, a cap that allows it runs on', async () => {
  const first = () => [{ when: 'whole:request', reply: ({ n }) => (n === 1 ? null : EMPTY()) }];
  const ok = await go(A({ maxAgents: 6 }), first());
  assert.strictEqual(ok.result.verdict, 'CLEAN', 'cap 6: ' + ok.result.verdict + ' (' + ok.result.error + ')');
  assert.strictEqual(ok.calls.length, 6, 'five finders plus one retry');
  assert.strictEqual(ok.result.agentsUsed, 6);
  const short = await go(A({ maxAgents: 5 }), first());
  capBlocked('cap 5', short, 5, 5);
});

// Jackson, 2026-11-06: "Fix, retry, then me". Outside findings (Copilot's NOT MET criteria) become round 1's findings; roundsUsed is refused (D3).
// (mine): the field names are outsideFindings and roundsUsed (as in the task); an empty outsideFindings list, and outsideFindings with fix not true, are BLOCKED (fail closed).
const OUT = (tag, sev = 'medium', file = 'a.md', line = 4) => ({ where: { path: P(file), line }, severity: sev, problem: 'outside ' + tag, failure: 'outside failure ' + tag });
const finderCalls = (calls) => pick(calls, /^(find|whole):/);

test('OF1 outsideFindings in fix mode reach the knock-down and fix steps with no finder pass in round 1', async () => {
  const { result, calls, r } = await go(A({ fix: true, outsideFindings: [OUT('x1')] }));
  assert.strictEqual(pick(calls, /^whole:/).length, 0, 'no whole-work finder in round 1');
  assert.strictEqual(pick(calls, /^find:p/).length, 0, 'no piece finder in round 1');
  assert.strictEqual(pick(calls, /^refute:R1-1/).length, 1, 'the outside finding is knocked down');
  must(/outside x1/.test((r.prompts['refute:R1-1:1'] || [''])[0]), 'the refuter is shown the outside problem text');
  must(/outside x1/.test((r.prompts['fix:c1-1'] || [''])[0]), 'the fixer is shown the outside problem text');
  assert.strictEqual(pick(calls, /^root:/).length, 1, 'it goes through the root step');
  assert.strictEqual(pick(calls, /^fix:/).length, 1, 'and the fix step');
  const f = result.findings[0];
  assert.strictEqual(f.id, 'R1-1'); assert.strictEqual(f.problem, 'outside x1'); assert.strictEqual(f.where.path, P('a.md')); assert.strictEqual(f.where.line, 4);
  assert.strictEqual(f.status, 'fixed');
});

test('OF2 an outside finding the refuters knock down is refuted: no root, no fix', async () => {
  const { result, calls } = await go(A({ fix: true, outsideFindings: [OUT('x2', 'low')] }), [
    { when: /^refute:/, reply: { refuted: true, couldNotJudge: false, evidence: QUOTE, severity: 'low' } },
  ]);
  assert.strictEqual(result.findings[0].status, 'refuted');
  assert.strictEqual(pick(calls, /^(root|fix):/).length, 0);
  assert.strictEqual(result.verdict, 'CLEAN');
  assert.strictEqual(finderCalls(calls).length, 0, 'still no finder pass');
});

// Jackson, 2026-11-06, D3 "Its own 3 rounds" (option A): a run with outsideFindings gets a fresh 3 rounds; roundsUsed is refused.
test('OF3 (D3) outsideFindings with no roundsUsed gets a fresh 3 rounds; the last round only checks, it does not fix', async () => {
  const stuck = [{ when: /^fix:/, reply: ({ opts }) => ({ status: 'unresolved', changed: own(opts.label), changedLines: own(opts.label).map((path) => ({ path, from: 1, to: 1 })), changedFunctions: own(opts.label).map((path) => ({ path, name: 'fn', from: 1, to: 1 })), evidence: 'could not', classSearch: '', readBack: '', proposal: '', addedFeature: false, featureNeeded: '' }) }];
  const { result, calls } = await go(A({ fix: true, outsideFindings: [OUT('x3')] }), stuck);
  assert.strictEqual(result.rounds, 3, 'rounds ' + result.rounds + ', verdict ' + result.verdict);
  assert.strictEqual(pick(calls, /^fix:c[12]-/).length > 0 && pick(calls, /^fix:c3-/).length, 0, 'rounds 1 and 2 fix; round 3 does not');
});

test('OF4 (D3) roundsUsed is refused with a plain message naming D3, with or without outsideFindings, and no helper runs', async () => {
  for (const extra of [{ outsideFindings: [OUT('x4')], roundsUsed: 0 }, { outsideFindings: [OUT('x4')], roundsUsed: 2 }, { roundsUsed: 1 }]) {
    const { result, calls } = await go(A({ fix: true, ...extra }));
    assert.strictEqual(result.verdict, 'BLOCKED', JSON.stringify(extra) + ': ' + result.verdict);
    must(String(result.error).indexOf('roundsUsed') === 0 && /D3/.test(result.error), 'error should start with roundsUsed and name D3, got ' + result.error);
    assert.strictEqual(calls.length, 0, 'no agent call allowed');
  }
});

test('OF6 bad outsideFindings or roundsUsed shapes are BLOCKED naming the field, with zero calls', async () => {
  const ok = OUT('b');
  const w = (o) => ({ ...ok, ...o });
  const cases = [
    ['outsideFindings', { outsideFindings: 'x' }], ['outsideFindings', { outsideFindings: {} }], ['outsideFindings', { outsideFindings: [] }],
    ['outsideFindings', { outsideFindings: [null] }], ['outsideFindings', { outsideFindings: ['text'] }],
    ['outsideFindings', { outsideFindings: [w({ where: undefined })] }], ['outsideFindings', { outsideFindings: [w({ where: { path: 'rel.md', line: 3 } })] }],
    ['outsideFindings', { outsideFindings: [w({ where: { path: P('a.md'), line: '3' } })] }], ['outsideFindings', { outsideFindings: [w({ where: { path: P('a.md'), line: 0 } })] }],
    ['outsideFindings', { outsideFindings: [w({ severity: 'critical' })] }], ['outsideFindings', { outsideFindings: [w({ problem: '  ' })] }], ['outsideFindings', { outsideFindings: [w({ failure: '' })] }],
    ['outsideFindings', { outsideFindings: [ok, w({ problem: 5 })] }],
    ['outsideFindings', { outsideFindings: [ok], fix: false }], ['outsideFindings', { outsideFindings: [ok], fix: undefined }],
    ['roundsUsed', { fix: true, roundsUsed: 0 }], ['roundsUsed', { fix: true, roundsUsed: 3 }], ['roundsUsed', { fix: true, roundsUsed: -1 }], ['roundsUsed', { fix: true, roundsUsed: '1' }],
  ];
  for (const [i, [field, extra]] of cases.entries()) {
    const args = field === 'outsideFindings' && !('fix' in extra) ? A({ fix: true, ...extra }) : A(extra);
    const { result, calls } = await go(args);
    assert.strictEqual(result.verdict, 'BLOCKED', 'case ' + i + ' ' + JSON.stringify(extra) + ': ' + result.verdict);
    must(String(result.error).indexOf(field) === 0, 'case ' + i + ': error should start with "' + field + '", got ' + result.error);
    assert.strictEqual(calls.length, 0, 'case ' + i + ': no agent call allowed');
  }
});

test('OF7 no outsideFindings: the run is unchanged (round 1 runs every piece and lens finder; the cap is 3 rounds)', async () => {
  const { result, calls } = await go(A({ fix: true }), [{ when: /^find:p1$/, reply: once(found([F('un')])) }]);
  assert.strictEqual(pick(calls, /^whole:/).length, 4);
  assert.strictEqual(pick(calls, /^find:p1$/).length, 1);
  assert.strictEqual(result.verdict, 'CLEAN');
  const loop = await go(A({ fix: true }), [{ when: /^find:/, reply: () => found([F('loop')]) }, { when: /^fix:/, reply: ({ opts }) => ({ status: 'unresolved', changed: own(opts.label), changedLines: own(opts.label).map((path) => ({ path, from: 1, to: 1 })), changedFunctions: own(opts.label).map((path) => ({ path, name: 'fn', from: 1, to: 1 })), evidence: 'no', classSearch: '', readBack: '', proposal: '', addedFeature: false, featureNeeded: '' }) }]);
  assert.strictEqual(loop.result.rounds, 3);
});

// Jackson, 2026-11-06, choice 6: "Agreed failure line". The sentence is "TRAIN-PROOF: <cause id>" (the exact words are mine; his e.g.).
const PROOF = 'TRAIN-PROOF: c1-1';
const proofRun = (reply, tag) => go(BUILT(), [oneFinding(tag), { when: /^testfail:/, reply }]);

test('2026-11-06 choice 6 (agreed failure line): a failing before-fix run whose output holds the sentence lets the fix run', async () => {
  const { result, calls } = await proofRun({ exitCode: 1, output: 'noise\n' + PROOF + '\nmore noise' }, 'ap');
  assert.strictEqual(pick(calls, /^fix:/).length, 1, 'the fix ran');
  assert.strictEqual(statusOf(result, 'ap'), 'fixed');
});

test('2026-11-06 choice 6 (agreed failure line): a failing run without the sentence is unresolved, names the sentence, and no fix call is made', async () => {
  const { result, calls } = await proofRun({ exitCode: 1, output: 'TypeError: x is not a function' }, 'an');
  assert.strictEqual(pick(calls, /^(fix|testpass):/).length, 0, 'no fix, no test pass run');
  assert.strictEqual(statusOf(result, 'an'), 'unresolved');
  const f = result.findings.find((x) => String(x.problem).includes('problem an'));
  must(/agreed sentence "TRAIN-PROOF: c\d+-(\d+|council)"/.test(f.evidence), 'evidence names the sentence: ' + f.evidence);
  assert.notStrictEqual(result.verdict, 'CLEAN');
});

test('2026-11-06 choice 6 (agreed failure line): the sentence for another cause (c1-10) does not count for c1-1', async () => {
  const { result, calls } = await proofRun({ exitCode: 1, output: 'TRAIN-PROOF: c1-10' }, 'ao');
  assert.strictEqual(pick(calls, /^fix:/).length, 0);
  assert.strictEqual(statusOf(result, 'ao'), 'unresolved');
});

test('2026-11-06 choice 6 (agreed failure line): the test-writer prompt, the runner prompt and the fix prompt each name the sentence', async () => {
  const { r } = await go(BUILT(), [oneFinding('ar')]);
  for (const l of ['newtest:c1-1', 'testfail:c1-1', 'fix:c1-1']) must(r.prompts[l][0].includes(PROOF), l + ' prompt names ' + PROOF);
  must(/line/i.test(r.prompts['testfail:c1-1'][0]) && /first/i.test(r.prompts['testfail:c1-1'][0]), 'the runner is told to put the sentence line first (its output is cut to 2000 characters)');
});

// ---------- 2026-11-06 choice 10 ("Required: ask once"): every fixed change must name the function (or text section) it sits in ----------
// Jackson, 2026-11-06, choice 10: "Required: ask once". No function for a change -> one follow-up (the existing fixlines: call, asking for lines and functions); still none -> WAITING_ON_OWNER naming the file. No 5-line margin.
const C10 = '2026-11-06 choice 10: ';
const lineOnly = () => fixed({ changed: [P('a.md')], changedLines: [{ path: P('a.md'), from: 740, to: 744 }], changedFunctions: [] });
const c10Run = (follow) => go(A({ fix: true, target: [{ path: P('a.md'), lines: 1500 }] }), [
  { when: /^find:/, reply: once(found([F('c10', 'medium', 'a.md', 750)])) }, { when: /^fix:/, reply: lineOnly() }, { when: /^fixlines:/, reply: follow },
]);
test(C10 + 'a change with lines but no function: the fixer is asked once more for lines and functions, and the function it gives is read whole', async () => {
  const x = await c10Run({ changedLines: [{ path: P('a.md'), from: 740, to: 744 }], changedFunctions: [{ path: P('a.md'), name: 'parseRow', from: 730, to: 760 }] });
  assert.strictEqual(pick(x.calls, /^fixlines:/).length, 1, 'exactly one follow-up');
  must(x.r.prompts['fixlines:c1-1'][0].includes('changedFunctions') && x.r.prompts['fixlines:c1-1'][0].includes('changedLines'), 'the follow-up asks for both');
  must(x.result.verdict !== 'WAITING_ON_OWNER', 'no stop when the follow-up answers: ' + x.result.error);
  const lines = rangeLines(x);
  assert.strictEqual(lines.length, 1, lines.join(' | '));
  must(lines[0].includes(P('a.md') + ' lines 730 to 760 '), 'the whole function: ' + lines[0]);
});
test(C10 + 'still no matching function after the follow-up -> WAITING_ON_OWNER naming the file; asked once only; no margin read', async () => {
  for (const [name, follow] of [['empty', { changedLines: [{ path: P('a.md'), from: 740, to: 744 }], changedFunctions: [] }],
    ['not around the change', { changedLines: [{ path: P('a.md'), from: 740, to: 744 }], changedFunctions: [{ path: P('a.md'), name: 'other', from: 100, to: 200 }] }]]) {
    const x = await c10Run(follow);
    assert.strictEqual(x.result.verdict, 'WAITING_ON_OWNER', name);
    must(String(x.result.error).includes(P('a.md')), name + ': error names the file: ' + x.result.error);
    assert.strictEqual(pick(x.calls, /^fixlines:/).length, 1, name + ': asked once, not twice');
    assert.strictEqual(laterFinders(x.calls).length, 0, name + ': no finder (no margin read) after the fix');
  }
});
test(C10 + 'the 5-line margin is gone from workflow.js (no MARGIN constant, no "lines either side" fallback)', async () => {
  const src = fs.readFileSync(SCRIPT, 'utf8');
  must(!/MARGIN/.test(src) && !/lines either side/.test(src) && !/few lines either side/.test(src), 'workflow.js still mentions the margin');
});

// Jackson, 2026-11-06: "this should never happen anymore: \"reviewed all 7 files at once\"". Gap G12 (rail-plan.md): one file per review run, refused in the input check before any helper call.
test('G12 a target list with more than one file is BLOCKED with zero helper calls, error naming the rule (one file per review run); the same path twice is one file', async () => {
  for (const [name, target] of [['two files', [{ path: P('a.md'), lines: 10 }, { path: P('b.md'), lines: 10 }]],
    ['three files', ['a.md', 'b.md', 'c.md'].map((n) => ({ path: P(n), lines: 10 }))]]) {
    for (const fix of [false, true]) {
      const { result, calls } = await go(A({ target, fix }));
      assert.strictEqual(result.verdict, 'BLOCKED', name + ' fix ' + fix + ': verdict');
      assert.strictEqual(calls.length, 0, name + ' fix ' + fix + ': zero helper calls');
      assert.strictEqual(result.agentsUsed, 0, name + ' fix ' + fix + ': agentsUsed is 0');
      must(/one file per review run/.test(String(result.error)), name + ' fix ' + fix + ': error names the rule, got ' + result.error);
      same(result.targets, target.map((t) => t.path), name + ': targets still listed');
    }
  }
  const twice = await go(A({ target: [{ path: P('a.md'), lines: 10 }, { path: ROOT + '//a.md', lines: 10 }] }));
  must(twice.result.verdict !== 'BLOCKED' && twice.calls.length > 0, 'the same path twice is one file and runs, got ' + twice.result.verdict + ' ' + twice.result.error);
});

// Rail-plan G49 and G04 (Jackson, 2026-11-06 "Ask once, then me"; TP L239 "tell him which files it could have changed").
const bothStops = () => go(A({ fix: true, target: [{ path: P('a.md'), lines: 650 }], pieceLines: 300 }), [
  { when: /^find:/, reply: once(found([F('s1'), F('s2')])) }, planRoot,
  { when: /^fix:/, reply: ({ opts }) => (/c1-1/.test(JSON.stringify(opts)) ? fixed({ changed: [P('x.md'), P('y.md')], addedFeature: true, featureNeeded: 'SWITCH-NAME', proposal: '' }) : null) },
]);
test('G49 a feature stop and an ask-once stop in one round: the result error holds both texts', async () => {
  const x = await bothStops();
  assert.strictEqual(x.result.verdict, 'WAITING_ON_OWNER');
  must(x.result.featureStop.length >= 1, 'a feature stop happened: ' + JSON.stringify(x.result.featureStop));
  must(/SWITCH-NAME/.test(String(x.result.error)), 'error holds the feature stop text: ' + x.result.error);
  must(/returned nothing usable/.test(String(x.result.error)), 'error holds the ask-once text: ' + x.result.error);
});
test('G04 the feature stop error names the files the fixer could have changed and says to check and undo them', async () => {
  const x = await go(A({ fix: true }), [
    { when: /^find:/, reply: once(found([F('nf')])) },
    { when: /^fix:/, reply: fixed({ changed: [P('x.md'), P('y.md')], addedFeature: true, featureNeeded: 'SWITCH-NAME', proposal: '' }) },
  ]);
  const e = String(x.result.error);
  must(e.includes(P('x.md')) && e.includes(P('y.md')), 'error names both files: ' + e);
  must(/check/i.test(e) && /undo/i.test(e), 'error says to check and undo: ' + e);
});


// Jackson's first repair: failed or missing test proof cannot authorize clean code.
test('repair: no findings with failed round check is BLOCKED', async () => {
  const x = await go(BUILT(), [{ when: /^check:/, reply: { ran: true, exitCode: 3, output: 'test failed' } }]);
  assert.strictEqual(x.result.verdict, 'BLOCKED');
  assert.match(x.result.error, /failed with exit code 3/);
});
test('repair: no findings with missing runner result is BLOCKED', async () => {
  const x = await go(BUILT(), [{ when: /^check:/, reply: null }]);
  assert.strictEqual(x.result.verdict, 'BLOCKED');
  assert.match(x.result.error, /did not run/);
});
test('repair: passing check still completes independent finder review', async () => {
  const x = await go(BUILT(), []);
  assert.strictEqual(x.result.verdict, 'CLEAN');
  must(pick(x.calls, /^(find|whole):/).length > 0, 'independent review ran');
  same(x.result.check, { required: true, command: 'run-check', ran: true, exitCode: 0 });
  assert.strictEqual(x.result.kind, 'built');
  assert.strictEqual(x.result.fix, true);
});
test('repair: writing review preserves CLEAN without a code test', async () => {
  const x = await go(A(), []);
  assert.strictEqual(x.result.verdict, 'CLEAN');
  assert.strictEqual(x.result.kind, 'writing');
  assert.strictEqual(x.result.fix, false);
  same(x.result.check, { required: false, command: null, ran: false, exitCode: null });
});
test('repair: a failed test may be repaired and rechecked successfully', async () => {
  const x = await go(BUILT(), m2Rules({ exitCode: 1, output: 'red' }, { exitCode: 0, output: 'green' }));
  assert.strictEqual(x.result.verdict, 'CLEAN');
  same(x.result.check, { required: true, command: 'run-check', ran: true, exitCode: 0 });
  must(pick(x.calls, /^fix:/).length > 0, 'fix was allowed');
  must(pick(x.calls, /^check:after:/).length > 0, 'changed code was checked');
});


test('repair: report-only code remains readable with passing or failing explicit checks', async () => {
  for (const exitCode of [0, 3]) {
    const x = await go(A({ kind: 'built', check: 'run-check' }), [
      { when: /^check:/, reply: { ran: true, exitCode, output: 'report-only check' } },
    ]);
    assert.strictEqual(x.result.verdict, 'CLEAN');
    assert.strictEqual(x.result.fix, false);
    assert.strictEqual(x.result.check.exitCode, exitCode);
  }
});

(async () => {
  let failed = 0;
  for (const [name, fn] of tests) {
    try {
      if (!fs.existsSync(SCRIPT)) throw new Error('workflow.js not written yet');
      await Promise.race([fn(), sleep(60000).then(() => { throw new Error('timed out after 60s'); })]);
      console.log('PASS ' + name);
    } catch (e) { failed++; console.log('FAIL ' + name + '\n  ' + (e && e.message)); }
  }
  console.log(failed ? failed + ' failed, ' + (tests.length - failed) + ' passed' : 'all passed (' + tests.length + ')');
  process.exit(failed ? 1 : 0);
})();
