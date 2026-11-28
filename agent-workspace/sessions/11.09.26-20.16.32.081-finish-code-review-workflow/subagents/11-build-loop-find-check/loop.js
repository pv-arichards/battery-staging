export const meta = {
  name: 'minimal-review-loop-find-check',
  description: 'Finds problems in each target file (one Haiku finder per file), drops repeats in code, then has one Sonnet checker per file-and-line group keep or knock down each finding. Returns {findings, knocked, notRun, failed, complete}. The caller reads the files, passes their text in args, and writes the result to a file.',
  whenToUse: 'Pass maxAgents (whole number, 1 or more), files (file name to list of lines), targets (file names findings may point at) and context (file names the finders read but never cite; put the request and criteria here).',
  phases: [{ title: 'Find' }, { title: 'Check' }],
};

// Plan approved by Jackson 2026-11-10 ("Approve, build it"): minimal-loop-plan.md, "Piece 2 in detail".
const LIMIT_WORDS = 'not run: helper limit reached';
const FINDER = { model: 'haiku', effort: 'low' };
const CHECKER = { model: 'sonnet', effort: 'medium' };

const FINDER_SCHEMA = {
  type: 'object',
  properties: {
    findings: {
      type: 'array',
      items: {
        type: 'object',
        properties: { path: { type: 'string' }, line: { type: 'integer' }, problem: { type: 'string' } },
        required: ['path', 'line', 'problem'],
      },
    },
  },
  required: ['findings'],
};

const CHECKER_SCHEMA = {
  type: 'object',
  properties: {
    verdicts: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          index: { type: 'integer' },
          verdict: { type: 'string', enum: ['kept', 'knocked', 'repeat'] },
          repeatOf: { type: 'integer' },
          quote: { type: 'string' },
        },
        required: ['index', 'verdict', 'quote'],
      },
    },
  },
  required: ['verdicts'],
};

function requireCap(value) {
  if (!Number.isInteger(value) || value < 1) {
    throw new Error('maxAgents is required: a whole number, 1 or more (got ' + JSON.stringify(value) + ')');
  }
  return value;
}

const isNames = (v) => Array.isArray(v) && v.every((n) => typeof n === 'string' && n.length > 0);
const isLines = (v) => Array.isArray(v) && v.every((l) => typeof l === 'string');

// Refuses, before any helper call, input that would hide a failure as a clean run (fix round 1, B1 and B2).
function requireInput(a) {
  if (!isNames(a.targets) || a.targets.length === 0) throw new Error('targets is required: a non-empty array of file names');
  if (!isNames(a.context)) throw new Error('context is required: an array of file names (may be empty)');
  const files = a.files;
  if (!files || typeof files !== 'object') throw new Error('files is required: file name to list of text lines');
  for (const n of a.targets.concat(a.context)) {
    if (!Object.prototype.hasOwnProperty.call(files, n) || !isLines(files[n])) {
      throw new Error('files has no list of text lines for ' + n);
    }
  }
}

function numbered(lines) {
  return lines.map((text, i) => (i + 1) + ': ' + text).join('\n');
}

function fileBlock(name, lines) {
  return '=== ' + name + ' ===\n' + numbered(lines);
}

function finderPrompt(target, input) {
  const context = input.context.map((n) => fileBlock(n, input.files[n])).join('\n\n');
  return [
    'You review one file. Report problems in it only. Context files are for reading; never report a problem in them.',
    'Report each distinct problem once. For something missing, cite the line where it should be, or the line of the rule it breaks.',
    'Give the exact line as a whole number (the number before the colon).',
    'Use the file name "' + target + '" as the path.',
    '', 'CONTEXT FILES (read only):', context,
    '', 'FILE TO REVIEW:', fileBlock(target, input.files[target]),
  ].join('\n');
}

function checkerPrompt(path, line, group, input) {
  const list = group.map((f, i) => '[' + (i + 1) + '] ' + f.problem).join('\n');
  return [
    'Check findings reported on line ' + line + ' of ' + path + '. Open the line below and judge each finding.',
    'For each finding answer: kept (a real problem on that line), knocked (not a real problem), or repeat (the same fault as',
    'another finding in this list: fixing the one kept would fix this one; give repeatOf as that finding\'s number).',
    'Two different faults on the same line are both kept. For every finding quote the cited line exactly.',
    '', 'FINDINGS:', list, '', 'FILE:', fileBlock(path, input.files[path]),
  ].join('\n');
}

// Counts every helper call; refuses (returns null) once the cap is reached.
function makeCaller(cap, notRun) {
  let used = 0;
  return async function call(label, prompt, opts, phaseTitle) {
    if (used >= cap) { notRun.push(label + ': ' + LIMIT_WORDS); return { skipped: true }; }
    used++;
    try {
      return { value: await agent(prompt, Object.assign({ label, phase: phaseTitle, prompt }, opts)) };
    } catch (e) {
      return { value: null, error: String(e && e.message) };
    }
  };
}

function sortFindings(raw, path, input, out) {
  const kept = [];
  for (const f of raw) {
    const ok = f && typeof f.path === 'string' && typeof f.problem === 'string';
    if (ok && input.context.includes(f.path)) { log('dropped: finding on context file ' + f.path + ': ' + f.problem); continue; }
    if (!ok || !input.targets.includes(f.path)) { out.failed.push('find:' + path + ': finding on a file that is not a target: ' + JSON.stringify(f)); continue; }
    if (!Number.isInteger(f.line)) { out.failed.push('find:' + path + ': line is not a whole number: ' + JSON.stringify(f)); continue; }
    kept.push({ path: f.path, line: f.line, problem: f.problem });
  }
  return kept;
}

async function runFinders(input, call, out) {
  const results = await parallel(input.targets.map((target) => async () => {
    const r = await call('find:' + target, finderPrompt(target, input), Object.assign({ schema: FINDER_SCHEMA }, FINDER), 'Find');
    if (r.skipped) return [];
    if (!r.value || !Array.isArray(r.value.findings)) {
      out.failed.push('find:' + target + ': returned nothing usable' + (r.error ? ' (' + r.error + ')' : ''));
      return [];
    }
    return sortFindings(r.value.findings, target, input, out);
  }));
  return [].concat(...results.map((r) => r || []));
}

// Drops exact repeats, then groups by file name and line (first-seen order).
function dedupeAndGroup(findings) {
  const seen = new Set();
  const groups = new Map();
  for (const f of findings) {
    const key = f.path + '\u0000' + f.line + '\u0000' + f.problem.toLowerCase();
    if (seen.has(key)) continue;
    seen.add(key);
    const gk = f.path + ':' + f.line;
    if (!groups.has(gk)) groups.set(gk, { path: f.path, line: f.line, items: [] });
    groups.get(gk).items.push(f);
  }
  return [...groups.values()];
}

function quoteMatches(quote, group, input) {
  const real = input.files[group.path][group.line - 1];
  return typeof real === 'string' && typeof quote === 'string' && quote.trim() === real.trim();
}

function judge(group, verdicts, input) {
  const label = 'check:' + group.path + ':' + group.line;
  const byIndex = new Map();
  for (const v of verdicts) if (v && !byIndex.has(v.index)) byIndex.set(v.index, v);
  const states = group.items.map((item, i) => {
    const v = byIndex.get(i + 1);
    if (!v || !['kept', 'knocked', 'repeat'].includes(v.verdict)) return { item, state: 'missing' };
    if (!quoteMatches(v.quote, group, input)) return { item, state: 'knocked', reason: 'quote does not match the real line' };
    if (v.verdict === 'kept') return { item, state: 'kept' };
    if (v.verdict === 'knocked') return { item, state: 'knocked', reason: 'checker knocked it down' };
    return { item, state: 'repeat', of: v.repeatOf };
  });
  return { label, states };
}

function settle(judged, out) {
  const { label, states } = judged;
  const entry = (s, reason) => ({ where: { path: s.item.path, line: s.item.line }, problem: s.item.problem, reason });
  states.forEach((s, i) => {
    const target = s.state === 'repeat' ? states[s.of - 1] : null;
    if (s.state === 'kept') out.findings.push({ where: { path: s.item.path, line: s.item.line }, problem: s.item.problem });
    else if (s.state === 'knocked') out.knocked.push(entry(s, s.reason));
    else if (s.state === 'repeat' && target && s.of !== i + 1 && target.state === 'kept') out.knocked.push(entry(s, 'repeat of finding ' + s.of));
    else if (s.state === 'repeat' && target && s.of !== i + 1 && target.state === 'knocked') out.knocked.push(entry(s, 'repeat of knocked-down finding ' + s.of));
    else out.failed.push(label + ': no usable verdict for ' + JSON.stringify(s.item.problem));
  });
}

async function runCheckers(groups, input, call, out) {
  await parallel(groups.map((group) => async () => {
    const label = 'check:' + group.path + ':' + group.line;
    const r = await call(label, checkerPrompt(group.path, group.line, group.items, input), Object.assign({ schema: CHECKER_SCHEMA }, CHECKER), 'Check');
    if (r.skipped) return;
    if (!r.value || !Array.isArray(r.value.verdicts)) {
      out.failed.push(label + ': returned nothing usable' + (r.error ? ' (' + r.error + ')' : ''));
      return;
    }
    settle(judge(group, r.value.verdicts, input), out);
  }));
}

const cap = requireCap(args && args.maxAgents);
requireInput(args);
const input = { files: args.files, targets: args.targets, context: args.context };
const out = { findings: [], knocked: [], notRun: [], failed: [], complete: false };
const call = makeCaller(cap, out.notRun);

phase('Find');
const found = await runFinders(input, call, out);
const groups = dedupeAndGroup(found);
phase('Check');
await runCheckers(groups, input, call, out);
out.complete = out.notRun.length === 0 && out.failed.length === 0;
return out;
