export const meta = {
  name: 'jx-audit-tree-shake',
  description: 'Audits a built or written work in pieces, knocks down each finding with fresh checkers, finds the root of what survives, repairs it, and re-checks until clean or out of rounds (3 rounds in fix mode, then REPLAN when the same finding is still open in all 3).',
  whenToUse: 'Run when finished work must be audited, and optionally repaired, by independent helpers. Pass runId, request, kind, target, root, maxAgents (whole number, 1 or more), maxLines (whole number, 1 or more), and optionally fix, check, rules, pieceLines, models (a model and effort per helper type) and trainRunId. Full table: reference/inputs.md.',
  phases: [{ title: 'Find' }, { title: 'Knock' }, { title: 'Root' }, { title: 'Fix' }, { title: 'Council' }],
};

// ---------- small helpers ----------
const OPEN = ['open', 'surviving', 'unresolved'];
const SEV = ['high', 'medium', 'low'];
const isObj = (x) => x !== null && typeof x === 'object' && !Array.isArray(x);
const nonEmpty = (x) => typeof x === 'string' && x.trim().length > 0;
const isAbs = (p) => typeof p === 'string' && p.charAt(0) === '/';
const isOpen = (r) => OPEN.indexOf(r.status) >= 0;
const cut = (s, n) => String(s || '').slice(0, n);
const msg = (e) => { try { return String((e && e.message) || e); } catch (x) { return 'unprintable error'; } };
const tail = (xs, n) => xs.slice(Math.max(0, xs.length - n));
// Collapse "//", resolve "." and ".."; the result is always absolute.
function norm(p) {
  const out = [];
  String(p).split('/').forEach((s) => { if (s === '' || s === '.') return; if (s === '..') out.pop(); else out.push(s); });
  return '/' + out.join('/');
}
// A refutation stands only when its evidence carries a path:line reference; no word list decides it.
const QUOTE = /[\w.\/-]+:\d+/;
// "Did not run" comes from the runner's own structure: ran false, or no exit code number.
const didRun = (o) => isObj(o) && o.ran !== false && typeof o.exitCode === 'number';

// ---------- schemas ----------
const STR = { type: 'string' }, NUM = { type: 'number' }, BOOL = { type: 'boolean' };
const ARR = (items) => ({ type: 'array', items });
const OBJ = (properties, required) => ({ type: 'object', properties, required: required || Object.keys(properties) });
const FINDER = OBJ({
  findings: ARR(OBJ({ where: OBJ({ path: STR, line: NUM }), severity: { type: 'string', enum: SEV }, problem: STR, failure: STR })),
  opened: ARR(STR),
  causes: ARR(OBJ({ name: STR, members: ARR(NUM) })),
});
const REFUTER = OBJ({ refuted: BOOL, couldNotJudge: BOOL, evidence: STR, severity: { type: 'string', enum: SEV } });
const DEDUPE = OBJ({ groups: ARR(OBJ({ keep: STR, same: ARR(STR) })) });
const JOIN = OBJ({ causes: ARR(OBJ({ name: STR, findingIds: ARR(STR) })) });
const ROOT = OBJ({ root: STR, rival: STR, propagation: BOOL, grade: { type: 'string', enum: ['strong', 'medium', 'weak'] }, fixPlan: STR, files: ARR(STR) });
const FIXER = OBJ({ status: { type: 'string', enum: ['fixed', 'unresolved', 'declined'] }, changed: ARR(STR), evidence: STR, classSearch: STR, readBack: STR, addedCheck: STR, proposal: STR },
  ['status', 'changed', 'evidence', 'classSearch', 'readBack', 'proposal']);
const RUNNER = OBJ({ ran: BOOL, exitCode: NUM, output: STR });
const COUNCIL_TEXT = OBJ({ text: STR });
const CONVERGE = OBJ({ root: STR, fixPlan: STR, files: ARR(STR) });

// Model and effort per helper type. Jackson's rule: helpers run on Sonnet or Haiku only. A map entry may leave out model or effort; the default fills the gap.
const ROLE_OF = { 'jxo-finder': 'finder', 'jxo-refuter': 'refuter', 'jxo-investigator': 'investigator', 'jxo-runner': 'runner', 'jxo-fixer': 'fixer', 'jxo-council': 'council' };
const ROLES = Object.keys(ROLE_OF).map((k) => ROLE_OF[k]);
const MODELS_OK = ['sonnet', 'haiku'];
const EFFORTS_OK = ['low', 'medium', 'high', 'xhigh', 'max'];
const DEFAULT_RUN = { model: 'sonnet', effort: 'medium' };
// One agent call. A thrown call is retried once; a second throw gives null and is kept in `failures` with both messages.
const mk = (agentType, label, phaseTitle, schema) => {
  const set = isObj(A.models) && isObj(A.models[ROLE_OF[agentType]]) ? A.models[ROLE_OF[agentType]] : {};
  return { agentType, model: set.model || DEFAULT_RUN.model, effort: set.effort || DEFAULT_RUN.effort, label, phase: phaseTitle, schema };
};
function failedTwice(opts, e1, e2) {
  failures.push({ kind: 'call', label: opts.label, detail: 'failed twice', errors: [msg(e1), msg(e2)] });
  log('round ' + round + ': ' + opts.label + ' failed twice: ' + msg(e1) + ' | ' + msg(e2));
}
// The helper-call cap: every call, a retry too, is counted before it starts; at the cap no call is made and the label is kept in `refused`.
function gate(opts) {
  if (used >= A.maxAgents) {
    capHit = true;
    if (refused.indexOf(opts.label) < 0) refused.push(opts.label);
    return false;
  }
  used += 1;
  return true;
}
async function call(prompt, opts) {
  if (!gate(opts)) return null;
  try { return await agent(prompt, opts); } catch (e1) {
    if (!gate(opts)) return null;
    try { return await agent(prompt, opts); } catch (e2) { failedTwice(opts, e1, e2); return null; }
  }
}
// The fixer's retry carries a warning: the first attempt may already have edited files.
async function callFixer(first, second, opts) {
  if (!gate(opts)) return null;
  try { return await agent(first, opts); } catch (e1) {
    if (!gate(opts)) return null;
    try { return await agent(second, opts); } catch (e2) { failedTwice(opts, e1, e2); return null; }
  }
}
// At most `limit` thunks run at once; a finished one frees its slot for the next at once (no batches).
async function pool(thunks, limit) {
  let next = 0;
  const worker = async () => { while (next < thunks.length) { const i = next++; try { await thunks[i](); } catch (e) { log('a task failed: ' + msg(e)); } } };
  await Promise.all(Array.from({ length: Math.min(limit, thunks.length) }, worker));
}

// ---------- input check ----------
function checkArgs(a) {
  if (!isObj(a)) return 'args: expected an object';
  if (!nonEmpty(a.runId)) return 'runId: required, a non-empty string';
  if (!nonEmpty(a.request)) return 'request: required, a non-empty string';
  if (a.kind !== 'built' && a.kind !== 'writing') return 'kind: must be "built" or "writing"';
  if (!Array.isArray(a.target) || a.target.length === 0) return 'target: required, a non-empty list of {path, lines}';
  for (const t of a.target) {
    if (!isObj(t) || !isAbs(t.path) || !Number.isInteger(t.lines) || t.lines < 0) return 'target: every entry needs an absolute path and a lines count that is a whole number, 0 or more';
  }
  if (!isAbs(a.root)) return 'root: required, an absolute folder';
  if (a.fix !== undefined && typeof a.fix !== 'boolean') return 'fix: must be true or false';
  if (a.check !== undefined && typeof a.check !== 'string') return 'check: must be a string';
  if (a.rules !== undefined && typeof a.rules !== 'string') return 'rules: must be a string';
  if (a.pieceLines !== undefined && !(typeof a.pieceLines === 'number' && a.pieceLines > 0)) return 'pieceLines: must be a positive number';
  if (a.kind === 'built' && a.fix === true && !nonEmpty(a.check)) return 'check: required when kind is built and fix is true';
  if (!Number.isInteger(a.maxAgents) || a.maxAgents < 1) return 'maxAgents: required, a whole number, 1 or more';
  if (!Number.isInteger(a.maxLines) || a.maxLines < 1) return 'maxLines: required, a whole number, 1 or more';
  if (a.trainRunId !== undefined && !nonEmpty(a.trainRunId)) return 'trainRunId: must be a non-empty string';
  if (a.models !== undefined) {
    if (!isObj(a.models)) return 'models: must be an object of helper types, each {model, effort}';
    for (const k of Object.keys(a.models)) {
      const m = a.models[k];
      if (ROLES.indexOf(k) < 0) return 'models.' + k + ': unknown helper type; use ' + ROLES.join(', ');
      if (!isObj(m)) return 'models.' + k + ': must be an object {model, effort}';
      if (m.model !== undefined && MODELS_OK.indexOf(m.model) < 0) return 'models.' + k + '.model: must be "sonnet" or "haiku" (helpers run on Sonnet or Haiku only)';
      if (m.effort !== undefined && EFFORTS_OK.indexOf(m.effort) < 0) return 'models.' + k + '.effort: must be one of ' + EFFORTS_OK.join(', ');
    }
  }
  return null;
}

// ---------- state ----------
const MAX_FIX_ROUNDS = 3;   // Jackson: "3 rounds, then re-plan once"; report-only is 1 round
const A = isObj(args) ? args : {};
const badArgs = checkArgs(args);
const built = A.kind === 'built';
const fixMode = A.fix === true;
const hasCheck = built && nonEmpty(A.check);
const rootDir = isAbs(A.root) ? norm(A.root) : '/';
const insideRoot = (p) => rootDir === '/' || p === rootDir || p.indexOf(rootDir + '/') === 0;
const recs = [];          // every finding record, all rounds
const failures = [];      // helper calls that threw twice and findings that were dropped, all rounds
const byKey = new Map();  // path+line+problem -> latest record
const seenLines = [];
const causeLog = [];      // every cause that was rooted
const history = [];       // one line per fix attempt, for the council packet
const curve = [];
const blockingCurve = []; // per round: high and medium findings still open at its end
const aliveBySig = [];    // per round: finding signature -> open record, taken after the knock and before the fix
let round = 0;
let lastFixLines = [];
let used = 0;             // helper calls started, retries included
let capHit = false;       // a call was refused at the maxAgents cap
const refused = [];       // label of every refused call, each once

function finish(verdict, error) {
  let v = verdict, err = error || null;
  if (v === 'CLEAN' && recs.some(isOpen)) { v = 'BLOCKED'; err = 'CLEAN refused: a finding is still open or unresolved'; }
  if (capHit) { v = 'BLOCKED'; err = 'agent cap reached: maxAgents ' + A.maxAgents + ', ' + used + ' helper calls made; ' + refused.length + ' calls not made, first ones: ' + refused.slice(0, 20).join(', ') + '. Narrow the scope, or ask Jackson for a bigger cap with its cost.'; }
  return {
    runId: nonEmpty(A.runId) ? A.runId : null, trainRunId: nonEmpty(A.trainRunId) ? A.trainRunId : null, verdict: v, rounds: round, curve, blockingCurve: blockingCurve.slice(), round2Blockers: round2Blockers(),
    findings: recs.map((r) => ({ id: r.id, severity: r.severity, where: r.where, problem: r.problem, failure: r.failure, status: r.status, evidence: r.evidence, fix: r.fix, proposal: r.proposal, sameAs: r.sameAs || '', copies: r.copies || [] })),
    report: v === 'GAVE_UP' || v === 'REPLAN' ? buildReport() : null, stuck: v === 'REPLAN' ? stuckFindings() : [], error: err, failures: failures.slice(), agentsUsed: used,
  };
}

// A finding's identity across rounds: where it is and what it says, without the mark a failed fix puts in front.
const sigOf = (r) => r.where.path + '\u0000' + r.where.line + '\u0000' + String(r.problem).replace(/^FIX FAILED: /, '');
// Round 2 found a new high or medium finding (a sign that round 1 was not exhaustive). A finding that is a repeat of a failed fix, was refuted or was a duplicate is not new.
function round2Blockers() {
  return recs.some((r) => r.round === 2 && (r.severity === 'high' || r.severity === 'medium') && r.status !== 'refuted' && r.status !== 'duplicate' && String(r.problem).indexOf('FIX FAILED: ') !== 0);
}
// The findings that were alive (open after the knock) in every one of the fix-mode rounds and are still open now: the same fault, three times.
function stuckFindings() {
  if (aliveBySig.length < MAX_FIX_ROUNDS) return [];
  const last = aliveBySig[aliveBySig.length - 1], out = [];
  last.forEach((r, sig) => { if (isOpen(r) && aliveBySig.every((m) => m.has(sig))) out.push({ id: r.id, severity: r.severity, where: r.where, problem: r.problem, failure: r.failure, proposal: r.proposal }); });
  return out;
}
function buildReport() {
  const live = recs.filter(isOpen);
  const latest = new Map();
  causeLog.forEach((c, i) => c.ids.forEach((id) => latest.set(id, i)));
  const sorted = { confirmed: [], possible: [], ruledOut: [], unclear: [], needsOwner: [] };
  const used = new Set();
  live.forEach((r) => {
    if (!latest.has(r.id)) { sorted.unclear.push({ findingId: r.id, problem: r.problem, status: r.status, evidence: r.evidence }); return; }
    used.add(latest.get(r.id));
  });
  used.forEach((i) => {
    const c = causeLog[i];
    const ids = c.ids.filter((id) => latest.get(id) === i && live.some((r) => r.id === id));
    (c.grade === 'strong' ? sorted.confirmed : sorted.possible).push({ cause: c.name, root: c.root, rival: c.rival, grade: c.grade, findingIds: ids });
  });
  recs.filter((r) => r.status === 'refuted').forEach((r) => sorted.ruledOut.push({ findingId: r.id, problem: r.problem, evidence: r.evidence }));
  recs.filter((r) => r.status === 'declined').forEach((r) => sorted.needsOwner.push({ findingId: r.id, problem: r.problem, proposal: r.proposal }));
  return sorted;
}

// ---------- pieces ----------
const pl = Math.max(50, A.pieceLines || 300);
const pieces = [];
let tooLarge = false, overLines = false, lineSum = 0;
if (!badArgs) {
  // Count the starting pieces first; build none when there are more than 200 (the limit is for the starting targets only).
  const counted = new Set();
  let total = 0;
  A.target.forEach((t) => {
    const path = norm(t.path);
    if (counted.has(path)) return;
    counted.add(path);
    lineSum += t.lines;
    total += Math.max(1, Math.ceil(t.lines / pl));
  });
  if (lineSum > A.maxLines) overLines = true;
  else if (total > 200) tooLarge = true;
  else {
    const seenPaths = new Set();
    A.target.forEach((t) => {
      const path = norm(t.path);
      if (seenPaths.has(path)) return;
      seenPaths.add(path);
      const n = Math.max(1, Math.ceil(t.lines / pl));
      for (let i = 0; i < n; i++) pieces.push({ id: 'p' + (pieces.length + 1), path, idx: i, from: Math.floor(i * pl) + 1, to: Math.min(t.lines, Math.floor((i + 1) * pl)), lines: t.lines });
    });
  }
}
const isLastPiece = (p) => !pieces.some((q) => q.path === p.path && q.idx > p.idx);
function addTarget(path) {
  pieces.push({ id: 'p' + (pieces.length + 1), path, idx: 0, from: 1, to: null, lines: null });
}
function pieceFor(r) {
  const mine = pieces.filter((p) => p.path === r.where.path);
  if (!mine.length) return null;
  let hit = mine[0];
  mine.forEach((p) => { if (r.where.line >= p.from) hit = p; });
  return hit;
}
function scope(prevChanged, missingPieces) {
  if (round === 1) return pieces.slice();
  const pick = new Set(missingPieces);
  pieces.forEach((p) => { if (prevChanged.has(p.path)) pick.add(p); });
  recs.filter(isOpen).forEach((r) => {
    const p = pieceFor(r);
    if (p) pieces.forEach((q) => { if (q.path === p.path && Math.abs(q.idx - p.idx) <= 1) pick.add(q); });
  });
  return pieces.filter((p) => pick.has(p));
}
function noteChanged(changed) {
  changed.forEach((p) => { if (!pieces.some((q) => q.path === p)) addTarget(p); });
}

// ---------- prompts ----------
const head = () => ['Request (verbatim):', A.request, '', 'Work kind: ' + A.kind, 'Work folder: ' + A.root];
const rulesLines = () => (nonEmpty(A.rules) ? ['', 'Rules to check:', A.rules] : []);
const findingText = (r) => r.id + ' ' + r.where.path + ':' + r.where.line + ' [' + r.severity + '] problem: ' + r.problem + ' | failure: ' + r.failure;
const workText = () => ['The work:'].concat(Array.from(new Set(pieces.map((p) => p.path))).map((x) => '- ' + x));
function causeLines(c) {
  const tried = c.recs.reduce((a, r) => a.concat(r.attempts.map((t) => r.id + ': ' + t)), []);
  return tail(c.recs.map(findingText), 200).concat(tried.length ? ['Earlier attempts that did not hold:'].concat(tail(tried, 200)) : []);
}

function finderPrompt(job, checkText) {
  const L = head();
  if (job.piece) {
    const p = job.piece, end = isLastPiece(p);
    L.push('Your piece: ' + p.id + ' = ' + p.path + ' lines ' + p.from + ' to ' + (end ? 'the end of the file' : p.to) + (end && p.lines ? ' (the file had ' + p.lines + ' lines when the run began)' : ''));
  } else {
    L.push('Your lens (check this lens only): ' + job.lens, '');
    workText().forEach((x) => L.push(x));
    rulesLines().forEach((x) => L.push(x));
  }
  if (checkText) L.push('', checkText);
  if (round > 1) {
    L.push('', "Last round's fixes:", lastFixLines.length ? tail(lastFixLines, 200).join('\n') : '(none)');
    L.push('', 'Already seen (do not report again unless a fix of it failed):', seenLines.length ? tail(seenLines, 200).join('\n') : '(none)');
  }
  return L.join('\n');
}
const refutePrompt = (r) => head().concat(['', 'Finding to knock down:', findingText(r), ''], workText()).join('\n');
const runPrompt = (cmd) => 'Run this one exact command once and return whether it ran, its exit code and the first 2000 characters of output:\n' + cmd;

// ---------- knock ----------
// Fresh refuters on one finding: high gets 3 and needs 2 to keep it, others get 1.
async function judge(r) {
  const n = r.severity === 'high' ? 3 : 1, need = n === 3 ? 2 : 1;
  const outs = await parallel(Array.from({ length: n }, (_, i) => () => call(refutePrompt(r), mk('jxo-refuter', 'refute:' + r.id + ':' + (i + 1), 'Knock', REFUTER))));
  const v = { n, need, keep: 0, unjudged: 0, keepEv: '', knockEv: '', sev: null };
  outs.forEach((o) => {
    const ev = isObj(o) && nonEmpty(o.evidence) && o.couldNotJudge !== true;
    if (ev && o.refuted === false && QUOTE.test(o.evidence)) {
      v.keep++; v.keepEv = v.keepEv || o.evidence;
      if (SEV.indexOf(o.severity) >= 0 && (v.sev === null || SEV.indexOf(o.severity) < SEV.indexOf(v.sev))) v.sev = o.severity;
    } else if (ev && o.refuted === true && QUOTE.test(o.evidence)) v.knockEv = v.knockEv || o.evidence;
    else v.unjudged++;
  });
  v.state = v.keep >= need ? 'kept' : v.keep + v.unjudged >= need ? 'unjudged' : 'refuted';
  return v;
}
async function knock(r) {
  r.knocks += 1;
  const v = await judge(r);
  if (v.state === 'kept') { r.status = 'surviving'; r.judged = true; r.evidence = v.keepEv; if (v.sev) r.severity = v.sev; }
  else if (v.state === 'unjudged') { r.status = 'unresolved'; r.judged = false; r.evidence = 'not judged: ' + v.unjudged + ' of ' + v.n + ' refuter calls could not judge'; }
  else { r.status = 'refuted'; r.judged = true; r.evidence = v.knockEv; }
}
// A finding whose fix was tried and is still open gets fresh refuters against the current bytes; refuted means it is gone.
async function recheck(r) {
  const v = await judge(r);
  if (v.state !== 'refuted') return;
  r.status = 'fixed'; r.fix = 'already repaired'; r.proposal = '';
  r.evidence = 're-check: no longer present: ' + cut(v.knockEv, 300);
  history.push('Round ' + round + ' ' + r.id + ' ' + r.evidence);
}

function ingest(res, job, st, idc) {
  const byPos = [], made = [];
  (Array.isArray(res.findings) ? res.findings : []).forEach((f, pos) => {
    const w = isObj(f) && isObj(f.where) ? f.where : null;
    const drop = (detail) => failures.push({ kind: 'finding', label: job.label, detail, raw: isObj(f) && typeof f.problem === 'string' ? cut(f.problem, 500) : '' });
    if (!w || !nonEmpty(w.path) || typeof w.line !== 'number') { st.bad++; drop('where missing'); return; }
    if (!nonEmpty(f.problem)) { st.bad++; drop('problem missing'); return; }
    if (!nonEmpty(f.failure)) { st.noFailure++; drop('failure missing'); return; }
    const path = norm(w.path), marked = f.problem.indexOf('FIX FAILED:') === 0, key = path + '\u0000' + w.line + '\u0000' + f.problem;
    let problem = f.problem;
    if (!marked) {
      const old = byKey.get(key);
      if (old && old.status !== 'fixed') { st.repeat++; return; }
      if (old) problem = 'FIX FAILED: ' + f.problem;   // a fixed finding came back: the fix did not hold
    }
    const r = {
      id: 'R' + round + '-' + (++idc.n), severity: SEV.indexOf(f.severity) >= 0 ? f.severity : 'medium', where: { path, line: w.line },
      problem, failure: f.failure, status: 'open', evidence: '', fix: '', proposal: '', judged: false, round, attempts: [], causeKey: null, causeName: null, knocks: 0, tried: 0, rootFailed: false,
    };
    if (!marked) { byKey.set(key, r); seenLines.push(path + ':' + w.line + ' ' + f.problem); }
    recs.push(r); byPos[pos] = r; made.push(r);
  });
  (Array.isArray(res.causes) ? res.causes : []).forEach((c) => {
    if (!isObj(c) || !Array.isArray(c.members)) return;
    c.members.forEach((p) => { const r = byPos[p]; if (r && !r.causeKey) { r.causeKey = job.label + '|' + c.name; r.causeName = nonEmpty(c.name) ? c.name : null; } });
  });
  return made;
}

// ---------- dedupe ----------
// One investigator call over the new findings of the round; findings that describe the same fault are merged into the kept one.
async function dedupe(fresh) {
  if (fresh.length < 2) return;
  const L = head().concat(rulesLines(), ['', 'Mode: dedupe. Group findings that describe the same fault: fixing the kept one fixes the others. Return groups of {keep, same}; leave out findings that stand alone.', '', 'New findings of this round:']);
  fresh.map(findingText).forEach((x) => L.push(x));
  L.push('', ''); workText().forEach((x) => L.push(x));
  const out = await call(L.join('\n'), mk('jxo-investigator', 'dedupe:r' + round, 'Find', DEDUPE));
  if (!isObj(out) || !Array.isArray(out.groups)) { log('round ' + round + ': dedupe returned nothing usable; every finding is knocked'); return; }
  const byId = new Map(); fresh.forEach((r) => byId.set(r.id, r));
  const wellFormed = out.groups.filter((g) => isObj(g) && typeof g.keep === 'string' && Array.isArray(g.same) && g.same.every((s) => typeof s === 'string'));
  const uses = new Map();   // how many groups hold each id
  wellFormed.forEach((g) => new Set([g.keep].concat(g.same)).forEach((id) => uses.set(id, (uses.get(id) || 0) + 1)));
  wellFormed.forEach((g) => {
    const same = Array.from(new Set(g.same)).filter((id) => byId.has(id));
    const ids = [g.keep].concat(g.same);
    if (!byId.has(g.keep) || g.same.indexOf(g.keep) >= 0 || ids.some((id) => uses.get(id) > 1) || !same.length) { log('round ' + round + ': dedupe group for ' + g.keep + ' ignored'); return; }
    const kept = byId.get(g.keep);
    kept.copies = (kept.copies || []).concat(same);
    same.forEach((id) => { const d = byId.get(id); d.status = 'duplicate'; d.sameAs = kept.id; });
  });
}

// ---------- one find round ----------
async function findRound(prevChanged, missingPieces) {
  phase('Find');
  const st = { bad: 0, noFailure: 0, repeat: 0, missing: [], missingPieces: [], thisFix: [], changed: new Set(), fixCauses: [], madeFix: false, ckText: '', ckRan: false, ckExit: null, blocked: null };
  const idc = { n: 0 }, cover = new Map();
  const checkP = hasCheck ? call(runPrompt(A.check), mk('jxo-runner', 'check:r' + round, 'Find', RUNNER)) : null;
  const jobs = scope(prevChanged, missingPieces).map((p) => ({ kind: 'find', label: 'find:' + p.id, piece: p }));
  ['request', 'contradiction'].concat(nonEmpty(A.rules) ? ['rules'] : []).forEach((l) => jobs.push({ kind: 'find', label: 'whole:' + l, lens: l }));
  const finders = jobs.slice();
  // Knock work that does not come from this round's finders; it starts only after every finder has ended (see the barrier below).
  const later = [];
  recs.filter((r) => isOpen(r) && !r.judged).forEach((r) => later.push(() => knock(r)));
  recs.filter((r) => isOpen(r) && r.judged && r.tried > 0).forEach((r) => later.push(() => recheck(r)));
  const fresh = [];   // every new finding of this round, in arrival order
  if (checkP) {
    const ck = await checkP;
    if (didRun(ck)) { st.ckRan = true; st.ckExit = ck.exitCode; st.ckText = 'Round check (' + A.check + ') exit code ' + ck.exitCode + ':\n' + cut(ck.output, 2000); }
    else st.ckText = 'Round check: it did not run.';
  }
  // Finders are pipelined: each result is ingested as it arrives. Nothing is knocked here.
  const wave = (list) => pipeline(list,
    async (job) => {
      try {
        const out = await call(finderPrompt(job, st.ckText), mk('jxo-finder', job.label, 'Find', FINDER));
        return { job, res: isObj(out) && Array.isArray(out.findings) ? out : null };
      } catch (e) { log('round ' + round + ': ' + job.label + ' failed: ' + msg(e)); return { job, res: null }; }
    },
    async (x) => {
      if (!x || !x.res) return null;
      try {
        const opened = (Array.isArray(x.res.opened) ? x.res.opened : []).filter(nonEmpty).map(norm);
        cover.set(x.job.label, x.job.piece ? opened.indexOf(x.job.piece.path) >= 0 : pieces.some((p) => opened.indexOf(p.path) >= 0));
        ingest(x.res, x.job, st, idc).forEach((r) => fresh.push(r));
      } catch (e) { log('round ' + round + ': ' + x.job.label + ' step failed: ' + msg(e)); }
      return null;
    });
  await wave(jobs);
  const retry = finders.filter((j) => !cover.get(j.label));
  if (retry.length && retry.length < finders.length) { log('round ' + round + ': retrying ' + retry.map((j) => j.label).join(', ')); await wave(retry); }
  // The one barrier: dedupe needs every new finding of the round, so no knock starts before all finders (retry wave included) have ended.
  await dedupe(fresh);
  await parallel(fresh.filter((r) => r.status !== 'duplicate').map((r) => () => knock(r)).concat(later));
  const lost = finders.filter((j) => !cover.get(j.label));
  st.missing = lost.map((j) => j.label);
  st.missingPieces = lost.filter((j) => j.piece).map((j) => j.piece);
  if (lost.length === finders.length) st.blocked = 'every finder of round ' + round + ' returned nothing usable: ' + st.missing.join(', ');
  if (lost.length) log('round ' + round + ': not read: ' + st.missing.join(', '));
  if (st.noFailure) log('round ' + round + ': dropped ' + st.noFailure + ' finding(s) with an empty failure path');
  if (st.bad) log('round ' + round + ': dropped ' + st.bad + ' malformed finding(s)');
  if (st.repeat) log('round ' + round + ': dropped ' + st.repeat + ' finding(s) already seen');
  return st;
}

// ---------- join and root ----------
function candidates() {
  const groups = [], byCause = new Map();
  recs.filter((r) => r.judged && (r.status === 'surviving' || r.status === 'unresolved')).forEach((r) => {
    let g = r.causeKey ? byCause.get(r.causeKey) : null;
    if (!g) {
      g = { name: r.causeName || ('finding ' + r.id), recs: [] };
      if (groups.some((x) => x.name === g.name)) g.name += ' [' + (r.causeKey ? r.causeKey.split('|')[0] : r.id) + ']';
      groups.push(g);
      if (r.causeKey) byCause.set(r.causeKey, g);
    }
    g.recs.push(r);
  });
  return groups;
}
async function joinCauses(cands) {
  if (cands.length < 2) return cands;
  const L = head().concat(rulesLines(), ['', 'Mode: join. Merge causes that are the same cause. Return every finding id exactly once.', '', 'Causes (name, then its finding ids):']);
  cands.forEach((g) => L.push('- ' + g.name + ': ' + g.recs.map((r) => r.id).join(', ')));
  const all = []; cands.forEach((g) => g.recs.forEach((r) => all.push(findingText(r))));
  L.push('', 'Findings:'); tail(all, 200).forEach((x) => L.push(x));
  L.push('', ''); workText().forEach((x) => L.push(x));
  const out = await call(L.join('\n'), mk('jxo-investigator', 'join:r' + round, 'Root', JOIN));
  if (!isObj(out) || !Array.isArray(out.causes)) { log('round ' + round + ': join returned nothing; causes stay as the finders named them'); return cands; }
  const byId = new Map(); cands.forEach((g) => g.recs.forEach((r) => byId.set(r.id, r)));
  const joined = [];
  out.causes.forEach((c) => {
    if (!isObj(c) || !Array.isArray(c.findingIds)) return;
    const rs = [];
    c.findingIds.forEach((id) => { if (byId.has(id)) { rs.push(byId.get(id)); byId.delete(id); } });
    if (rs.length) joined.push({ name: nonEmpty(c.name) ? c.name : rs[0].id, recs: rs });
  });
  cands.forEach((g) => { const rest = g.recs.filter((r) => byId.has(r.id)); if (rest.length) { log('round ' + round + ': join left out ' + rest.map((r) => r.id).join(', ') + '; kept as their own cause'); joined.push({ name: g.name, recs: rest }); } });
  return joined;
}
async function rootOne(c) {
  const o = await call(head().concat(rulesLines(), ['', 'Mode: root. Cause: ' + c.name, 'Findings:']).concat(causeLines(c), [''], workText()).join('\n'), mk('jxo-investigator', 'root:' + c.id, 'Root', ROOT));
  if (!isObj(o) || !nonEmpty(o.fixPlan)) {
    c.recs.forEach((r) => { r.status = 'unresolved'; r.rootFailed = true; r.evidence = 'no root was found: the investigator returned nothing usable'; });
    log('round ' + round + ': no root for ' + c.id + ' (' + c.name + ')');
    return false;
  }
  c.root = o; c.files = (Array.isArray(o.files) ? o.files : []).filter(nonEmpty).map(norm);
  c.recs.forEach((r) => { r.proposal = o.fixPlan; r.rootFailed = false; });
  causeLog.push({ id: c.id, name: c.name, root: o.root, rival: o.rival, grade: o.grade, ids: c.recs.map((r) => r.id), files: c.files });
  return true;
}

// ---------- fix ----------
const normList = (xs) => (Array.isArray(xs) ? xs : []).filter(nonEmpty).map(norm);
function settle(c, status, evidence, changedList, proposal, st) {
  c.status = status; c.changedList = changedList;
  changedList.forEach((p) => { if (insideRoot(p)) st.changed.add(p); });
  c.recs.forEach((r) => {
    r.status = status; r.evidence = evidence; r.tried += 1;
    r.fix = status === 'fixed' ? 'changed: ' + changedList.join(', ') : '';
    r.proposal = status === 'declined' ? proposal : status === 'fixed' ? '' : r.proposal;
    if (status !== 'fixed') r.attempts.push('round ' + round + ' ' + status + ': ' + cut(evidence, 200));
  });
  const line = c.id + ' (' + c.recs.map((r) => r.id).join(', ') + '): ' + status + (changedList.length ? '; changed ' + changedList.join(', ') : '') + '; ' + cut(evidence, 300);
  history.push('Round ' + round + ' ' + line);
  st.thisFix.push(line);
}
function demote(c, why) {
  c.status = 'unresolved';
  c.recs.forEach((r) => { r.status = 'unresolved'; r.fix = ''; r.evidence = cut(r.evidence + ' | ' + why, 600); r.attempts.push('round ' + round + ' unresolved: ' + why); });
  history.push('Round ' + round + ' ' + c.id + ' did not hold: ' + why);
}

async function fixCause(c, st) {
  const L = head().concat(['', 'Cause: ' + c.name, 'Findings:']).concat(causeLines(c));
  L.push('', 'Root: ' + c.root.root, 'Fix plan: ' + c.root.fixPlan);
  L.push('Files you may change: ' + (c.files.length ? c.files.join(', ') : 'none named; keep to the files the findings cite: ' + Array.from(new Set(c.recs.map((r) => r.where.path))).join(', ')));
  if (built) {
    L.push('', st.ckText);
    if (st.ckRan && st.ckExit === 0) L.push('The check does not catch this: add or extend a check that fails without your fix, and list that check file in changed.');
  }
  const base = L.join('\n');
  const out = await callFixer(base, base + '\n\nAn earlier attempt may already have changed these files; read them first.', mk('jxo-fixer', 'fix:' + c.id, 'Fix', FIXER));
  if (!isObj(out)) {
    c.guessed = true;   // these are the files it could have edited, not files it reported
    return settle(c, 'unresolved', 'the fixer returned nothing; the files it could have edited are re-checked', c.files.filter(insideRoot), '', st);
  }
  const all = normList(out.changed), outside = all.filter((p) => !insideRoot(p)), inside = all.filter(insideRoot);
  let status = ['fixed', 'unresolved', 'declined'].indexOf(out.status) >= 0 ? out.status : 'unresolved';
  let evidence = nonEmpty(out.evidence) ? out.evidence : '';
  if (outside.length) { status = 'unresolved'; evidence += ' | changed outside the work folder: ' + outside.join(', '); }
  if (status === 'fixed' && !all.length) { status = 'unresolved'; evidence += ' | the fixer reported fixed but changed no file'; }
  if (status === 'fixed' && !nonEmpty(out.classSearch)) { status = 'unresolved'; evidence += ' | the fixer gave no class search (what was searched and the hits)'; }
  if (status === 'fixed' && !nonEmpty(out.readBack)) { status = 'unresolved'; evidence += ' | the fixer gave no read-back of the changed lines'; }
  // Built work whose check passed before the fix: the check does not catch this, so the fixer must add one and list it in changed.
  if (status === 'fixed' && built && st.ckRan && st.ckExit === 0 && !(nonEmpty(out.addedCheck) && inside.indexOf(norm(out.addedCheck)) >= 0)) { status = 'unresolved'; evidence += ' | the check passed before the fix and the fixer named no added check that is listed in changed'; }
  if (status === 'declined' && !nonEmpty(out.proposal)) { status = 'unresolved'; evidence += ' | declined without a proposal'; }
  return settle(c, status, evidence, inside, nonEmpty(out.proposal) ? out.proposal : '', st);
}

// A cause waits only for earlier causes that share a file with it (a cause with no files waits for all, and all wait for it).
const active = [];
async function runFix(c, st) {
  const mine = c.files.length ? new Set(c.files) : null;
  const waits = active.filter((a) => !a.files || !mine || Array.from(mine).some((f) => a.files.has(f)));
  let done;
  active.push({ files: mine, done: new Promise((res) => { done = res; }) });
  st.fixCauses.push(c);
  try { await Promise.all(waits.map((w) => w.done)); await fixCause(c, st); }
  catch (e) { log('round ' + round + ': ' + c.id + ' fix step failed: ' + msg(e)); }
  finally { done(); }
}
async function rootAndFix(causes, st, doFix) {
  phase('Root');
  active.length = 0;
  const rank = (c) => Math.min.apply(null, c.recs.map((r) => SEV.indexOf(r.severity)));
  const ordered = causes.slice().sort((a, b) => rank(a) - rank(b) || a.n - b.n);
  const fixes = [];
  await pool(ordered.map((c) => async () => { if (await rootOne(c) && doFix) { phase('Fix'); fixes.push(runFix(c, st)); } }), 3);
  await Promise.all(fixes);
}
// Every cause of the round, the council's included, whatever its status: when two changed one path, the later one cannot be trusted.
function resolveClashes(st) {
  const claimed = new Map();
  st.fixCauses.slice().sort((a, b) => a.n - b.n).forEach((c) => {
    if (c.guessed) return;
    const list = c.changedList || [];
    const clash = list.find((p) => claimed.has(p) && claimed.get(p) !== c.id);
    if (clash && c.status === 'fixed') demote(c, 'it changed ' + clash + ', which ' + claimed.get(clash) + ' also changed');
    list.forEach((p) => { if (!claimed.has(p)) claimed.set(p, c.id); });
  });
}
// Built work: one check after ALL fixes of the round. It runs when any cause reported a changed in-root path, whatever its status.
// Anything but a clean pass takes the fixed causes back to unresolved.
async function afterGate(list) {
  const fixedNow = list.filter((c) => c.status === 'fixed');
  const touched = list.some((c) => !c.guessed && (c.changedList || []).length > 0);
  if (!hasCheck || !touched) return;
  const out = await call(runPrompt(A.check), mk('jxo-runner', 'check:after:r' + round, 'Fix', RUNNER));
  if (didRun(out) && out.exitCode === 0) return;
  const why = didRun(out) ? 'the check after the fixes exited ' + out.exitCode + ': ' + cut(out.output, 300) : 'the check after the fixes did not run';
  fixedNow.forEach((c) => demote(c, why));
}

// ---------- council ----------
async function runCouncil(st, canFix) {
  phase('Council');
  const lenses = ['design', 'risk', 'testing'];
  const packet = head().concat(rulesLines(), ['', 'Every finding and its status:'], tail(recs.map((r) => findingText(r) + ' | status: ' + r.status + ' | evidence: ' + cut(r.evidence, 300)), 200),
    ['', 'What each round fixed, and which fixes did not hold:'], history.length ? tail(history, 200) : ['(nothing fixed yet)'], [''], workText()).join('\n');
  const ask = (lens, name, extra, schema) => call(packet + '\n\nYour lens: ' + lens + '\nYour stage: ' + name + (extra ? '\n\n' + extra : ''), mk('jxo-council', 'council:' + lens + ':' + name, 'Council', schema));
  const stage = (name, extra, schema) => parallel(lenses.map((l) => () => ask(l, name, extra, schema)));
  const txt = (o) => (isObj(o) && nonEmpty(o.text) ? o.text : '(nothing returned)');
  const pos = await stage('position', '', COUNCIL_TEXT);
  const posText = lenses.map((l, i) => 'Position (' + l + '):\n' + txt(pos[i])).join('\n\n');
  const chal = await stage('challenge', posText, COUNCIL_TEXT);
  const chalText = lenses.map((l, i) => 'Challenge (' + l + '):\n' + txt(chal[i])).join('\n\n');
  const conv = await stage('converge', posText + '\n\n' + chalText, CONVERGE);
  const okConv = (o) => isObj(o) && nonEmpty(o.root) && nonEmpty(o.fixPlan);
  const valid = lenses.map((l, i) => ({ lens: l, o: conv[i] })).filter((x) => okConv(x.o));
  if (!valid.length) { log('council: no usable converge result; no council fix'); return; }
  const convText = lenses.map((l, i) => 'Converge result (' + l + '):\n' + (okConv(conv[i]) ? 'root: ' + conv[i].root + '\nfix plan: ' + conv[i].fixPlan + '\nfiles: ' + normList(conv[i].files).join(', ') : '(nothing returned)')).join('\n\n');
  const chair = await ask('chair', 'synthesize', convText, CONVERGE);
  let pickOne;
  if (okConv(chair)) {
    pickOne = chair;
    const took = valid.find((x) => x.o.root.trim().toLowerCase() === chair.root.trim().toLowerCase());
    log(took ? 'council: took ' + took.lens : 'council: merged');
  } else { pickOne = valid[0].o; log('council: the chair returned nothing; took ' + valid[0].lens); }
  if (!canFix) { log('council: it ran in the last round, so no fix step follows'); return; }
  const members = recs.filter((r) => isOpen(r) && r.judged);
  if (!members.length) { log('council: no judged open finding to fix'); return; }
  // The council fixer may touch the council's files and the files the members' own causes named.
  const memberFiles = [];
  members.forEach((r) => { for (let i = causeLog.length - 1; i >= 0; i--) { if (causeLog[i].ids.indexOf(r.id) >= 0) { memberFiles.push(...(causeLog[i].files || [])); break; } } });
  const c = { id: 'c' + round + '-council', name: 'council', recs: members, root: pickOne, files: Array.from(new Set(normList(pickOne.files).concat(memberFiles))), n: 1000 };
  causeLog.push({ id: c.id, name: c.name, root: pickOne.root, rival: '', grade: 'council', ids: members.map((r) => r.id) });
  active.length = 0;
  phase('Fix');
  await runFix(c, st);
  resolveClashes(st);
  await afterGate([c]);
}

// ---------- the run ----------
async function main() {
  let councilAt = 0, prevChanged = new Set(), missingPieces = [], forcedOnce = false;
  const stuckCurve = [];
  for (;;) {
    round += 1;
    const maxRound = fixMode ? MAX_FIX_ROUNDS : 1;
    const lastRound = round >= maxRound;
    const st = await findRound(prevChanged, missingPieces);
    if (st.blocked) return finish('BLOCKED', st.blocked);
    missingPieces = st.missingPieces;
    // Who is alive after the knock, before any fix: the same fault open in every round is what ends in REPLAN.
    const alive = new Map();
    recs.filter(isOpen).forEach((r) => alive.set(sigOf(r), r));
    aliveBySig.push(alive);

    const cands = await joinCauses(candidates());
    cands.forEach((c, i) => { c.id = 'c' + round + '-' + (i + 1); c.n = i; });
    const doFix = fixMode && !lastRound;
    if (cands.length) await rootAndFix(cands, st, doFix);
    if (fixMode && lastRound && cands.length) log('round ' + round + ' is the last round: no fix step');
    if (doFix) { resolveClashes(st); await afterGate(st.fixCauses); }
    st.madeFix = st.changed.size > 0;   // any in-root path a cause changed, whatever its status
    noteChanged(st.changed);

    const open = recs.filter(isOpen).length, declined = recs.filter((r) => r.status === 'declined').length;
    // "tried" = a fix was tried (or it could not be judged twice) and the finding is still open.
    // The early round-2 trigger compares tried counts; the last round (3) calls the council whenever anything is open.
    const tried = recs.filter((r) => isOpen(r) && ((r.judged && r.tried > 0) || (!r.judged && r.knocks >= 2))).length;
    const live = recs.filter(isOpen);
    curve.push(open); stuckCurve.push(tried);
    blockingCurve.push({ round, high: live.filter((r) => r.severity === 'high').length, medium: live.filter((r) => r.severity === 'medium').length, blocking: live.filter((r) => r.severity === 'high' || r.severity === 'medium').length });
    prevChanged = st.changed; lastFixLines = st.thisFix;
    const unread = st.missing.length ? 'not every part was read; missing: ' + st.missing.join(', ') : null;
    if (open === 0 && !st.madeFix) {
      if (!unread) return finish(declined > 0 ? 'WAITING_ON_OWNER' : 'CLEAN');
      if (!fixMode || lastRound || forcedOnce) return finish('BLOCKED', unread);
      forcedOnce = true;
    }
    if (fixMode && !councilAt && ((round === 2 && tried > 0 && tried >= stuckCurve[0]) || (lastRound && open > 0))) {
      councilAt = round;
      await runCouncil(st, !lastRound);
      noteChanged(st.changed);
      prevChanged = st.changed; lastFixLines = st.thisFix;
    }
    if (lastRound) {
      if (unread) return finish('BLOCKED', unread);   // unread coverage overrides every other verdict
      if (!fixMode) {
        const bare = recs.filter((r) => isOpen(r) && !nonEmpty(r.proposal)).map((r) => r.id);
        if (bare.length) return finish('BLOCKED', 'no root proposal for: ' + bare.join(', '));
      }
      if (st.madeFix) return finish('GAVE_UP', 'files changed in the last round were not re-read');   // guard: the last round has no fix step today
      if (open > 0 && fixMode) return finish(stuckFindings().length ? 'REPLAN' : 'GAVE_UP');   // the same finding open in all 3 rounds: re-plan once; otherwise give up
      return finish(open > 0 ? 'REPORTED' : 'CLEAN');
    }
  }
}

if (badArgs) return finish('BLOCKED', badArgs);
if (overLines) return finish('BLOCKED', 'work too large for the cap: ' + lineSum + ' lines against maxLines ' + A.maxLines);
if (tooLarge) return finish('BLOCKED', 'work too large for one run: more than 200 pieces at ' + pl + ' lines each');
try { return await main(); } catch (e) { return finish('BLOCKED', 'uncaught error: ' + msg(e)); }
