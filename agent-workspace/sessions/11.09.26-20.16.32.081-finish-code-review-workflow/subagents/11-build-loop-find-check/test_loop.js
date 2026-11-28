'use strict';
// Tests for loop.js (piece 2 of the minimal review loop; plan approved 2026-11-10 "Approve, build it").
// Run: node test_loop.js   Exit 0 = all pass. Stand-in helpers only prove the wiring, not that real helpers find mistakes.
const fs = require('fs');
const os = require('os');
const path = require('path');
const assert = require('assert');
const { execFileSync, spawnSync } = require('child_process');

const HERE = __dirname;
const LOOP = path.join(HERE, 'loop.js');
const HARNESS = '/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests/harness.js';
const TARGETS = '/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests/targets';
const PIECE1 = '/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/10-build-answer-key-scorer';

const FILES = {
  'a.js': ['alpha one', 'alpha two', 'alpha three'],
  'a.test.js': ['test one', 'test two'],
  'README.md': ['readme one', 'readme two'],
  'request.txt': ['please build a'],
};
const base = (extra) => Object.assign(
  { maxAgents: 20, files: FILES, targets: ['a.js', 'a.test.js'], context: ['README.md', 'request.txt'] }, extra);

// A stand-in helper. finds: path -> findings array | null | 'throw'. check(label, n, prompt, opts) -> verdicts | null | 'throw'.
function responder({ finds = {}, check } = {}, seen = []) {
  return (prompt, opts) => {
    seen.push({ prompt, opts });
    if (opts.label.startsWith('find:')) {
      const v = finds[opts.label.slice(5)];
      if (v === 'throw') throw new Error('finder died');
      return v === null ? null : { findings: v || [] };
    }
    const m = /^check:(.+):(\d+)$/.exec(opts.label);
    const n = (prompt.match(/^\[\d+\] /gm) || []).length;
    const real = FILES[m[1]][Number(m[2]) - 1];
    const out = check ? check(opts.label, n, prompt, opts, real) : undefined;
    if (out === 'throw') throw new Error('checker died');
    if (out === null) return null;
    if (out !== undefined) return { verdicts: out };
    return { verdicts: Array.from({ length: n }, (_, i) => ({ index: i + 1, verdict: 'kept', quote: real })) };
  };
}
const F = (p, line, problem) => ({ path: p, line, problem });
const go = (args, r, seen) => require(HARNESS).run({ file: LOOP, responder: responder(r, seen), args });
const labels = (calls, prefix) => calls.map((c) => c.label).filter((l) => l.startsWith(prefix)).sort();

const same = (a, b, m) => assert.strictEqual(JSON.stringify(a), JSON.stringify(b), m || JSON.stringify(a) + " vs " + JSON.stringify(b));
const tests = [];
const t = (name, fn) => tests.push([name, fn]);

t('one finder per target file and none for context files', async () => {
  const { calls } = await go(base(), {});
  same(labels(calls, 'find:'), ['find:a.js', 'find:a.test.js']);
});

t('finder prompt carries the target, every context file, and the wording about distinct problems and whole-number lines', async () => {
  const seen = [];
  await go(base(), {}, seen);
  const p = seen.find((s) => s.opts.label === 'find:a.js').prompt;
  for (const w of ['alpha two', 'readme two', 'please build a', 'once', 'whole number']) assert.ok(p.includes(w), w);
});

t('a finding on a context file is dropped and logged', async () => {
  const { result, logs } = await go(base(), { finds: { 'a.js': [F('README.md', 1, 'bad'), F('a.js', 1, 'real')] } });
  same(result.findings.map((f) => f.problem), ['real']);
  assert.ok(logs.some((l) => l.includes('README.md')));
  assert.strictEqual(result.failed.length, 0);
});

t('exact repeats (same file, line, problem, capitals ignored) are dropped: one checker, one finding', async () => {
  const { result, calls } = await go(base(), { finds: {
    'a.js': [F('a.js', 2, 'Missing Check'), F('a.js', 2, 'missing check')], 'a.test.js': [F('a.js', 2, 'MISSING CHECK')] } });
  assert.strictEqual(result.findings.length, 1);
  same(labels(calls, 'check:'), ['check:a.js:2']);
});

t('one checker per file-and-line group', async () => {
  const { calls } = await go(base(), { finds: {
    'a.js': [F('a.js', 1, 'x'), F('a.js', 2, 'y'), F('a.js', 2, 'z')], 'a.test.js': [F('a.test.js', 1, 'w')] } });
  same(labels(calls, 'check:'), ['check:a.js:1', 'check:a.js:2', 'check:a.test.js:1']);
});

t('result has the exact shape and findings use where.path and where.line', async () => {
  const { result } = await go(base(), { finds: { 'a.js': [F('a.js', 3, 'p')] } });
  same(Object.keys(result).sort(), ['complete', 'failed', 'findings', 'knocked', 'notRun']);
  assert.strictEqual(JSON.stringify(result.findings), JSON.stringify([{ where: { path: 'a.js', line: 3 }, problem: 'p' }]));
  assert.strictEqual(result.complete, true);
});

t('knocked-down and repeat findings are left out of findings, and listed in knocked', async () => {
  const { result } = await go(base(), { finds: { 'a.js': [F('a.js', 2, 'one'), F('a.js', 2, 'two'), F('a.js', 2, 'three')] } }, undefined);
  const r2 = await go(base(), { finds: { 'a.js': [F('a.js', 2, 'one'), F('a.js', 2, 'two'), F('a.js', 2, 'three')] },
    check: (l, n, p, o, real) => [
      { index: 1, verdict: 'kept', quote: real },
      { index: 2, verdict: 'knocked', quote: real },
      { index: 3, verdict: 'repeat', repeatOf: 1, quote: real }] });
  assert.strictEqual(result.findings.length, 3);
  same(r2.result.findings.map((f) => f.problem), ['one']);
  assert.strictEqual(r2.result.knocked.length, 2);
  assert.strictEqual(r2.result.complete, true);
});

t('a quote that does not match the real line knocks the finding down', async () => {
  const { result } = await go(base(), { finds: { 'a.js': [F('a.js', 2, 'p')] },
    check: () => [{ index: 1, verdict: 'kept', quote: 'something invented' }] });
  assert.strictEqual(result.findings.length, 0);
  assert.strictEqual(result.knocked.length, 1);
  assert.ok(/quote/i.test(result.knocked[0].reason));
});

t('two findings on one line that the checker calls different faults are both kept', async () => {
  const { result } = await go(base(), { finds: { 'a.js': [F('a.js', 2, 'fault A'), F('a.js', 2, 'fault B')] } });
  same(result.findings.map((f) => f.problem).sort(), ['fault A', 'fault B']);
});

t('a finder line that is not a whole number goes to failed (and not to findings)', async () => {
  for (const bad of ['2', 2.5, null, undefined, NaN]) {
    const { result } = await go(base(), { finds: { 'a.js': [F('a.js', bad, 'p'), F('a.js', 1, 'ok')] } });
    assert.strictEqual(result.failed.length, 1, String(bad));
    same(result.findings.map((f) => f.problem), ['ok']);
    assert.strictEqual(result.complete, false);
  }
});

t('a finding on a file that is neither target nor context goes to failed', async () => {
  const { result } = await go(base(), { finds: { 'a.js': [F('zzz.js', 1, 'p')] } });
  assert.strictEqual(result.failed.length, 1);
  assert.strictEqual(result.complete, false);
});

t('a finder that returns nothing or throws is listed in failed; complete is false', async () => {
  for (const v of [null, 'throw']) {
    const { result } = await go(base(), { finds: { 'a.js': v, 'a.test.js': [F('a.test.js', 1, 'p')] } });
    assert.strictEqual(result.failed.length, 1, String(v));
    assert.ok(JSON.stringify(result.failed).includes('find:a.js'));
    assert.strictEqual(result.complete, false);
    assert.strictEqual(result.findings.length, 1);
  }
});

t('a checker that returns nothing or throws: its group is in failed, not kept; complete is false', async () => {
  for (const v of [null, 'throw']) {
    const { result } = await go(base(), { finds: { 'a.js': [F('a.js', 1, 'p')] }, check: () => v });
    assert.strictEqual(result.findings.length, 0, String(v));
    assert.ok(JSON.stringify(result.failed).includes('check:a.js:1'));
    assert.strictEqual(result.complete, false);
  }
});

t('a verdict missing for a finding goes to failed', async () => {
  const { result } = await go(base(), { finds: { 'a.js': [F('a.js', 1, 'p'), F('a.js', 1, 'q')] },
    check: (l, n, p, o, real) => [{ index: 1, verdict: 'kept', quote: real }] });
  same(result.findings.map((f) => f.problem), ['p']);
  assert.strictEqual(result.failed.length, 1);
  assert.strictEqual(result.complete, false);
});

t('a repeat of a knocked-down finding is knocked down too (N1); complete stays true', async () => {
  const { result } = await go(base(), { finds: { 'a.js': [F('a.js', 1, 'p'), F('a.js', 1, 'q')] },
    check: (l, n, p, o, real) => [
      { index: 1, verdict: 'knocked', quote: real }, { index: 2, verdict: 'repeat', repeatOf: 1, quote: real }] });
  assert.strictEqual(result.findings.length, 0);
  assert.strictEqual(result.knocked.length, 2);
  assert.strictEqual(result.failed.length, 0);
  assert.strictEqual(result.complete, true);
});

t('a repeat pointing at itself, at nothing, or at another repeat goes to failed', async () => {
  for (const of of [1, 9, undefined]) {
    const { result } = await go(base(), { finds: { 'a.js': [F('a.js', 1, 'p')] },
      check: (l, n, p, o, real) => [{ index: 1, verdict: 'repeat', repeatOf: of, quote: real }] });
    assert.strictEqual(result.failed.length, 1, String(of));
    assert.strictEqual(result.findings.length, 0);
    assert.strictEqual(result.complete, false);
  }
});

t('bad targets or context are refused with zero helper calls (B1)', async () => {
  const bads = [{ targets: [] }, { targets: undefined }, { targets: 'a.js' }, { targets: [1] }, { targets: [''] },
    { context: undefined }, { context: 'README.md' }, { context: [3] }];
  for (const b of bads) {
    const a = base(b);
    Object.keys(b).forEach((k) => { if (b[k] === undefined) delete a[k]; });
    const calls = [];
    await assert.rejects(require(HARNESS).run({ file: LOOP, args: a, responder: (p, o) => { calls.push(o); return {}; } }),
      /targets|context/, JSON.stringify(b));
    assert.strictEqual(calls.length, 0, JSON.stringify(b));
  }
  const typo = base();
  delete typo.targets;
  typo.target = ['a.js'];
  await assert.rejects(require(HARNESS).run({ file: LOOP, args: typo, responder: () => ({}) }), /targets/);
});

t('a target or context name missing from files, or not an array of text lines, is refused with zero helper calls (B2)', async () => {
  const bads = [{ files: {} }, { files: undefined }, { files: Object.assign({}, FILES, { 'a.js': undefined }) },
    { files: Object.assign({}, FILES, { 'README.md': 'text' }) }, { files: Object.assign({}, FILES, { 'a.js': [1, 2] }) },
    { files: Object.assign({}, FILES, { 'request.txt': undefined }) }];
  for (const b of bads) {
    const a = base(b);
    if (b.files === undefined) delete a.files;
    const calls = [];
    await assert.rejects(require(HARNESS).run({ file: LOOP, args: a, responder: (p, o) => { calls.push(o); return {}; } }),
      /files/, JSON.stringify(b).slice(0, 80));
    assert.strictEqual(calls.length, 0);
  }
});

t('a missing or bad maxAgents is refused with zero helper calls', async () => {
  for (const bad of [undefined, 0, -1, 1.5, '5', null]) {
    const a = base({ maxAgents: bad });
    if (bad === undefined) delete a.maxAgents;
    const calls = [];
    await assert.rejects(require(HARNESS).run({ file: LOOP, args: a, responder: (p, o) => { calls.push(o); return {}; } }), /maxAgents/, String(bad));
    assert.strictEqual(calls.length, 0);
  }
});

t('a cap that stops calls lists them in notRun with the exact words, complete false, and never exceeds the cap', async () => {
  const f = { 'a.js': [F('a.js', 1, 'p')], 'a.test.js': [F('a.test.js', 1, 'q')] };
  for (const cap of [1, 2, 3]) {
    const { result, calls } = await go(base({ maxAgents: cap }), { finds: f });
    assert.ok(calls.length <= cap, `cap ${cap}: ${calls.length}`);
    assert.ok(result.notRun.length >= 1);
    assert.ok(result.notRun.every((s) => s.includes('not run: helper limit reached')));
    assert.strictEqual(result.complete, false);
  }
  const full = await go(base({ maxAgents: 4 }), { finds: f });
  assert.strictEqual(full.result.notRun.length, 0);
  assert.strictEqual(full.result.complete, true);
});

t('every call carries model and effort: finders haiku/low, checkers sonnet/medium', async () => {
  const seen = [];
  const { calls } = await go(base(), { finds: { 'a.js': [F('a.js', 1, 'p')] } }, seen);
  assert.ok(calls.length >= 3);
  for (const s of seen) {
    const finder = s.opts.label.startsWith('find:');
    assert.strictEqual(s.opts.model, finder ? 'haiku' : 'sonnet');
    assert.strictEqual(s.opts.effort, finder ? 'low' : 'medium');
  }
  assert.ok(calls.every((c) => ['haiku', 'sonnet'].includes(c.model)));
});

t('every call forces a schema with an object root', async () => {
  const seen = [];
  await go(base(), { finds: { 'a.js': [F('a.js', 1, 'p')] } }, seen);
  for (const s of seen) assert.strictEqual(s.opts.schema.type, 'object');
  const finder = seen.find((s) => s.opts.label.startsWith('find:')).opts.schema;
  assert.strictEqual(finder.properties.findings.items.properties.line.type, 'integer');
});

function readSet(dir, targets, ctxDirs) {
  const files = {};
  const add = (d, n) => { files[n] = fs.readFileSync(path.join(d, n), 'utf8').split('\n'); };
  targets.forEach((n) => add(path.join(TARGETS, dir), n));
  const context = [];
  for (const [d, n] of ctxDirs) { add(path.join(TARGETS, d), n); context.push(n); }
  return { files, targets, context };
}
const SETS = {
  'known-pass': () => readSet('known-pass', ['slugify.js', 'slugify.test.js'],
    [['known-pass', 'README.md'], ['known-pass-contract', 'request.txt'], ['known-pass-contract', 'criteria.txt']]),
  'known-fail': () => readSet('known-fail', ['slugify.js', 'slugify.test.js'],
    [['known-fail', 'README.md'], ['known-fail-contract', 'request.txt'], ['known-fail-contract', 'criteria.txt']]),
  'known-fail-writing': () => readSet('known-fail-writing', ['release-plan.md'],
    [['known-fail-writing-contract', 'request.txt'], ['known-fail-writing-contract', 'criteria.txt']]),
};

// Findings built from the answer key (first line, first word of each group) so the stand-ins "find" every item.
function keyFindings(setName) {
  const key = JSON.parse(fs.readFileSync(path.join(PIECE1, 'answer-key.json'), 'utf8'));
  return key.sets[setName].map((it) => ({
    path: it.lines[0][0], line: it.lines[0][1], problem: it.words.map((g) => g[0]).join(' '),
  }));
}

t('the result file is accepted by piece 1 score_review.py (exit 0 or 1, never 2) on each practice set', async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'loop-test-'));
  for (const name of Object.keys(SETS)) {
    const set = SETS[name]();
    const per = {};
    for (const f of keyFindings(name)) (per[f.path] = per[f.path] || []).push(f);
    const { result } = await require(HARNESS).run({ file: LOOP, args: Object.assign({ maxAgents: 50 }, set),
      responder: (prompt, opts) => {
        if (opts.label.startsWith('find:')) return { findings: per[opts.label.slice(5)] || [] };
        const m = /^check:(.+):(\d+)$/.exec(opts.label);
        const n = (prompt.match(/^\[\d+\] /gm) || []).length;
        const real = set.files[m[1]][Number(m[2]) - 1];
        return { verdicts: Array.from({ length: n }, (_, i) => ({ index: i + 1, verdict: 'kept', quote: real })) };
      } });
    assert.strictEqual(result.complete, true, name);
    const file = path.join(dir, name + '.json');
    fs.writeFileSync(file, JSON.stringify(result));
    const r = spawnSync('python3', ['-I', path.join(PIECE1, 'score_review.py'), path.join(PIECE1, 'answer-key.json'), name, file]);
    assert.ok(r.status === 0 || r.status === 1, `${name}: exit ${r.status} ${r.stderr}`);
  }
});

t('loop.js has a meta header, only plain JavaScript, no clock or randomness, and every function is at most 40 lines', async () => {
  const src = fs.readFileSync(LOOP, 'utf8');
  assert.ok(/^export const meta = \{/m.test(src));
  assert.ok(!/Date\.now|Math\.random|new Date\(\)|require\(|import /.test(src.replace(/^export const meta[\s\S]*?\n\};/m, '')));
  const lines = src.split('\n');
  lines.forEach((ln, i) => {
    if (!/^(async )?function \w+/.test(ln)) return;
    let end = i;
    while (end < lines.length && lines[end] !== '}') end++;
    assert.ok(end - i + 1 <= 40, `${ln} is ${end - i + 1} lines`);
  });
});

(async () => {
  let failed = 0;
  for (const [name, fn] of tests) {
    try { await fn(); console.log('PASS ' + name); } catch (e) { failed++; console.log('FAIL ' + name + '\n     ' + String(e.message).split('\n')[0]); }
  }
  console.log(`${tests.length - failed}/${tests.length} passed`);
  process.exit(failed ? 1 : 0);
})();
