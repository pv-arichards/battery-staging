export const meta = {
  name: 'jx-audit-tree-shake',
  description: 'Audits a built or written work in pieces, knocks down each finding with fresh checkers, finds the root of what survives, repairs it, and re-checks until clean or out of rounds (3 rounds in fix mode, then REPLAN when the same finding is still open in all 3).',
  whenToUse: 'Run when finished work must be audited, and optionally repaired, by independent helpers. Pass runId, request, kind, target, root, maxAgents (whole number, 1 or more), maxLines (whole number, 1 or more), trainRunId (the id of the train run, required), and optionally fix, check, rules, pieceLines, models (a model and effort per helper type), and for a train run outsideFindings (findings from an outside reviewer, used as the round 1 findings) (roundsUsed is no longer accepted: decision D3, a run with outsideFindings gets its own 3 rounds). Full table: reference/inputs.md.',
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
// Jackson, 2026-11-06 (whole function, all guards). The script cannot open files, so the fixer reports the function each change sits in and the same-file functions that call it.
// changedFunctions and callers are field names of mine. Jackson, 2026-11-06, choice 10 ("Required: ask once"): every fixed change must have a changedFunctions entry; the script checks this itself (see askLines), so the field is not in the schema's `required`. For a text file, name is the heading and from/to the section under it.
const SPAN = OBJ({ path: STR, name: STR, from: NUM, to: NUM });
const FIXER = OBJ({ status: { type: 'string', enum: ['fixed', 'unresolved', 'declined'] }, changed: ARR(STR), changedLines: ARR(OBJ({ path: STR, from: NUM, to: NUM })), changedFunctions: ARR(SPAN), callers: ARR(SPAN), evidence: STR, classSearch: STR, readBack: STR, addedCheck: STR, proposal: STR, addedFeature: BOOL, featureNeeded: STR },
  ['status', 'changed', 'changedLines', 'evidence', 'classSearch', 'readBack', 'proposal', 'addedFeature', 'featureNeeded']);
// Jackson, 2026-11-06. The script has no file access, so it reads the fixer's own readBack (the changed lines it read back) for these patterns.
const JACKSON_FEATURE_RULE = 'a fixer may not add new switches, settings or features; a fix that needs one stops and comes to him';
const NEW_SWITCH = /\bos\.environ\b|\bos\.getenv\b|\bprocess\.env\b|\badd_argument\s*\(/;
const isTestPath = (p) => /(^|\/)(tests?|__tests__)\//.test(p) || /\.(test|spec)\.[A-Za-z0-9]+$/.test(p) || /(^|\/)test_[^\/]*$/.test(p) || /_test\.[A-Za-z0-9]+$/.test(p);
// Jackson, 2026-11-06: "Add a real check". After a fix that changed a work file, a separate jx-refuter call opens the real changed lines and says whether they add a switch, setting, option, environment read, command-line argument or feature.
// addsFeature, found and evidence are field names of mine; evidence must quote bytes with a path:line (the same test as a refutation), so an answer that opened nothing is not usable.
const FEATURE_CHECK = OBJ({ addsFeature: BOOL, found: STR, evidence: STR });
const LINES = OBJ({ changedLines: ARR(OBJ({ path: STR, from: NUM, to: NUM })), changedFunctions: ARR(SPAN) });
const RUNNER = OBJ({ ran: BOOL, exitCode: NUM, output: STR });
// Jackson, 2026-11-06, test-first fixing. The test-only step is a jx-fixer call; testCommand (the exact command that runs its new test) and testFile are field names of mine.
const TESTER = OBJ({ changed: ARR(STR), changedLines: ARR(OBJ({ path: STR, from: NUM, to: NUM })), testCommand: STR, testFile: STR, evidence: STR });
const COUNCIL_TEXT = OBJ({ text: STR });
const CONVERGE = OBJ({ root: STR, fixPlan: STR, files: ARR(STR) });

// Model and effort per helper type. Jackson's rule: helpers run on Sonnet or Haiku only. A map entry may leave out model or effort; the default fills the gap.
const ROLE_OF = { 'jx-finder': 'finder', 'jx-refuter': 'refuter', 'jx-investigator': 'investigator', 'jx-runner': 'runner', 'jx-fixer': 'fixer', 'jx-council': 'council' };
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
  callLabels.push(opts.label);
  return true;
}
async function call(prompt, opts) {
  if (!gate(opts)) return null;
  try { return await agent(prompt, opts); } catch (e1) {
    if (!gate(opts)) return null;
    try { return await agent(prompt, opts); } catch (e2) { failedTwice(opts, e1, e2); return null; }
  }
}
// One finder attempt, no inner retry: the one retry of a finder is the "retry once" of the finder step (Jackson, 2026-11-06), so a call that throws is not also retried here. It still counts against the cap.
async function callOnce(prompt, opts) {
  if (!gate(opts)) return { out: null, threw: false };
  try { return { out: await agent(prompt, opts), threw: false }; } catch (e) { return { out: null, threw: true, err: e }; }
}
// Jackson, 2026-11-06: "Ask once, then me". A fixer that crashed or gave an unusable answer is asked once more; the follow-up carries a warning (the first attempt may already have edited files) and counts against the cap.
// Returns the usable answer, or null when both attempts gave nothing usable.
async function callFixer(first, second, opts) {
  const a1 = await callOnce(first, opts);
  if (isObj(a1.out)) return a1.out;
  const a2 = await callOnce(second, opts);
  if (a1.threw && a2.threw) failedTwice(opts, a1.err, a2.err);
  return isObj(a2.out) ? a2.out : null;
}
// At most `limit` thunks run at once; a finished one frees its slot for the next at once (no batches).
async function pool(thunks, limit) {
  let next = 0;
  const worker = async () => { while (next < thunks.length) { const i = next++; try { await thunks[i](); } catch (e) { log('a task failed: ' + msg(e)); } } };
  await Promise.all(Array.from({ length: Math.min(limit, thunks.length) }, worker));
}

// ---------- input check ----------
// Jackson, 2026-11-06: "Fix, retry, then me". outsideFindings (Copilot's NOT MET criteria) is a field name from the task. D3 (2026-11-06, "Its own 3 rounds"): roundsUsed is refused.
// Mine: an empty list, and a list with fix not true, are BLOCKED (fail closed) rather than ignored.
function checkOutsideFinding(f, i) {
  const at = 'outsideFindings[' + i + ']';
  if (!isObj(f) || !isObj(f.where)) return at + ': must be {where: {path, line}, severity, problem, failure}';
  if (!isAbs(f.where.path) || !Number.isInteger(f.where.line) || f.where.line < 1) return at + '.where: needs an absolute path and a line that is a whole number, 1 or more';
  if (SEV.indexOf(f.severity) < 0) return at + '.severity: must be one of ' + SEV.join(', ');
  if (!nonEmpty(f.problem)) return at + '.problem: required, a non-empty string';
  if (!nonEmpty(f.failure)) return at + '.failure: required, a non-empty string';
  return null;
}
function checkOutside(a) {
  if (a.roundsUsed !== undefined) return 'roundsUsed: no longer accepted (decision D3, Jackson 2026-11-06, "Its own 3 rounds"): a run with outsideFindings gets a fresh ' + MAX_FIX_ROUNDS + ' rounds. Remove roundsUsed from the call.';
  if (a.outsideFindings === undefined) return null;
  if (a.fix !== true) return 'outsideFindings: only allowed when fix is true';
  if (!Array.isArray(a.outsideFindings) || a.outsideFindings.length === 0) return 'outsideFindings: must be a non-empty list of {where: {path, line}, severity, problem, failure}';
  for (let i = 0; i < a.outsideFindings.length; i++) {
    const bad = checkOutsideFinding(a.outsideFindings[i], i);
    if (bad) return bad;
  }
  return null;
}
// Jackson, 2026-11-06, choice 9 "Include other files": workFiles lists the other files of the same work (absolute paths); empty or missing means the same file only.
function checkWorkFiles(a) {
  if (a.workFiles === undefined) return null;
  if (!Array.isArray(a.workFiles) || !a.workFiles.every(isAbs)) return 'workFiles: must be a list of absolute file paths (empty or missing means the same file only)';
  return null;
}
// Jackson, 2026-11-06: "this should never happen anymore: \"reviewed all 7 files at once\"" (gap G12). One file per review run; the same path listed twice is still one file.
function checkOneFile(target) {
  const files = new Set(target.map((t) => norm(t.path)));
  if (files.size <= 1) return null;
  return 'target: ' + files.size + ' files listed; the rule is one file per review run. Start one run per file, smallest first.';
}
function checkArgs(a) {
  if (!isObj(a)) return 'args: expected an object';
  if (!nonEmpty(a.runId)) return 'runId: required, a non-empty string';
  if (!nonEmpty(a.request)) return 'request: required, a non-empty string';
  if (a.kind !== 'built' && a.kind !== 'writing') return 'kind: must be "built" or "writing"';
  if (!Array.isArray(a.target) || a.target.length === 0) return 'target: required, a non-empty list of {path, lines}';
  for (const t of a.target) {
    if (!isObj(t) || !isAbs(t.path) || !Number.isInteger(t.lines) || t.lines < 0) return 'target: every entry needs an absolute path and a lines count that is a whole number, 0 or more';
  }
  const oneBad = checkOneFile(a.target);
  if (oneBad) return oneBad;
  if (!isAbs(a.root)) return 'root: required, an absolute folder';
  if (a.fix !== undefined && typeof a.fix !== 'boolean') return 'fix: must be true or false';
  if (a.check !== undefined && typeof a.check !== 'string') return 'check: must be a string';
  if (a.rules !== undefined && typeof a.rules !== 'string') return 'rules: must be a string';
  if (a.pieceLines !== undefined && !(typeof a.pieceLines === 'number' && a.pieceLines > 0)) return 'pieceLines: must be a positive number';
  if (a.kind === 'built' && a.fix === true && !nonEmpty(a.check)) return 'check: required when kind is built and fix is true';
  if (!Number.isInteger(a.maxAgents) || a.maxAgents < 1) return 'maxAgents: required, a whole number, 1 or more';
  if (!Number.isInteger(a.maxLines) || a.maxLines < 1) return 'maxLines: required, a whole number, 1 or more';
  if (!nonEmpty(a.trainRunId)) return 'trainRunId: required, a non-empty string (the review result is refused without it)';
  const workBad = checkWorkFiles(a);
  if (workBad) return workBad;
  const outsideBad = checkOutside(a);
  if (outsideBad) return outsideBad;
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
// Jackson, 2026-11-06: with outside findings, round 1 has no finder pass; the cap is a fresh 3 rounds, the same as a first review (decision D3, "Its own 3 rounds").
const hasOutside = !badArgs && fixMode && Array.isArray(A.outsideFindings);
const roundCap = fixMode ? MAX_FIX_ROUNDS : 1;
const hasCheck = built && nonEmpty(A.check);
const rootDir = isAbs(A.root) ? norm(A.root) : '/';
// The other files of the same work whose callers are re-read in rounds 2 and 3 (choice 9).
const workSet = new Set(Array.isArray(A.workFiles) && !badArgs ? A.workFiles.map(norm) : []);
const insideRoot = (p) => rootDir === '/' || p === rootDir || p.indexOf(rootDir + '/') === 0;
const recs = [];          // every finding record, all rounds
const failures = [];      // helper calls that threw twice and findings that were dropped, all rounds
const byKey = new Map();  // path+line+problem -> latest record
const seenLines = [];
const causeLog = [];      // every cause that was rooted
const history = [];       // one line per fix attempt, for the council packet
const curve = [];
const blockingCurve = []; // per round: high and medium findings still open at its end
const lineStops = [];     // Jackson, 2026-11-06, choice 8: files a fixer changed but never said which lines; any entry ends the run at him (WAITING_ON_OWNER) after that round's fix step
const fixerStops = [];    // Jackson, 2026-11-06, "Ask once, then me": causes whose fixer gave nothing usable even after one follow-up: { id, files } (the files it could have changed); any entry ends the run after that round's fix step
const featureStops = [];  // fixes declined for needing a new switch, setting or feature: { id, changed, featureNeeded } per finding; any entry ends the run after that round's fix step
const aliveBySig = [];    // per round: finding signature -> open record, taken after the knock and before the fix
let round = 0;
let lastFixLines = [];
let used = 0;             // helper calls started, retries included
let capHit = false;       // a call was refused at the maxAgents cap
const refused = [];       // label of every refused call, each once
const callLabels = [];    // label of every call started, retries included (for helpersOnFailedFixes)
const fixedCauses = [];   // every cause a fix step ran for, the council's included
// Jackson, 2026-11-06: skip the duplicate test run. The check result of the last after-check, kept only while no fix or test step has run since it; the next round's starting check uses it instead of a new runner call.
let lastAfter = null;
let latestCheck = null; // invalidated when a fix may change the reviewed files

// The target paths from the input, in input order; [] when the input has no valid target list (not a non-empty list, or an entry without an absolute path).
function targetPaths() {
  const t = A.target;
  if (!Array.isArray(t) || t.length === 0 || !t.every((x) => isObj(x) && isAbs(x.path))) return [];
  return t.map((x) => x.path);
}

// Jackson, 2026-11-06, choice 7: "Check everything". The helper calls spent on causes whose fix ended unresolved or declined: each such cause's own test, fix, follow-up, feature-check and runner calls (labels fix, newtest, testfail, testpass, fixlines, featurecheck). The next-round reads of their leftovers are not counted (mine: the script cannot tell which reader call was only for them). The field name is mine.
function helpersOnFailedFixes() {
  const bad = fixedCauses.filter((c) => c.status === 'unresolved' || c.status === 'declined').map((c) => c.id);
  return callLabels.filter((l) => /^(fix|newtest|testfail|testpass|fixlines|featurecheck):/.test(l) && bad.indexOf(l.slice(l.indexOf(':') + 1)) >= 0).length;
}
function finish(verdict, error) {
  let v = verdict, err = error || null;
  const checkRan = didRun(latestCheck);
  const check = {
    required: hasCheck,
    command: hasCheck ? A.check : null,
    ran: checkRan,
    exitCode: checkRan ? latestCheck.exitCode : null,
  };
  if (v === 'CLEAN' && recs.some(isOpen)) { v = 'BLOCKED'; err = 'CLEAN refused: a finding is still open or unresolved'; }
  // Report-only code can still be read without a check. The completion route must require proof for it.
  if (v === 'CLEAN' && built && fixMode && hasCheck && check.exitCode !== 0) {
    v = 'BLOCKED';
    err = checkRan
      ? 'CLEAN refused: the required check failed with exit code ' + check.exitCode
      : 'CLEAN refused: the required check did not run on the current files';
  }
  if (capHit) { v = 'BLOCKED'; err = 'agent cap reached: maxAgents ' + A.maxAgents + ', ' + used + ' helper calls made; ' + refused.length + ' calls not made, first ones: ' + refused.slice(0, 20).join(', ') + '. Narrow the scope, or ask Jackson for a bigger cap with its cost.'; }
  return {
    runId: nonEmpty(A.runId) ? A.runId : null, kind: A.kind ?? null, fix: fixMode, check, targets: targetPaths(), trainRunId: nonEmpty(A.trainRunId) ? A.trainRunId : null, verdict: v, rounds: round, curve, blockingCurve: blockingCurve.slice(), round2Blockers: round2Blockers(),
    findings: recs.map((r) => ({ id: r.id, severity: r.severity, where: r.where, problem: r.problem, failure: r.failure, status: r.status, evidence: r.evidence, fix: r.fix, proposal: r.proposal, sameAs: r.sameAs || '', copies: r.copies || [] })),
    featureStop: featureStops.map((x) => ({ id: x.id, changed: x.changed.slice(), featureNeeded: x.featureNeeded })), report: v === 'GAVE_UP' || v === 'REPLAN' ? buildReport() : null, stuck: v === 'REPLAN' ? stuckFindings() : [], error: err, failures: failures.slice(), agentsUsed: used, helpersOnFailedFixes: helpersOnFailedFixes(),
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
// Jackson, 2026-11-06: "Rounds 2 and 3 review only what changed since the last round, not the whole file again."
// Round 1 reads every piece and every lens. Later rounds read only the whole function (or text section) each fix changed, and its same-file callers.
// Jackson, 2026-11-06: "Retry once, then block". A finder that returns nothing usable is retried once at once; if it is still unread, the run is BLOCKED naming the part. Nothing unread is carried into a later round.
// Jackson, 2026-11-06 ("Whole function", "Yes, all guards"): the fixer reports the function a change sits in (and the same-file functions that call it, or for a text file the section under the nearest heading);
// that whole range is read. Each range is still cut into finders of at most pieceLines lines (below). Choice 10: a fixed change with no such report never gets here (see askLines), so no margin is read.
function rangeJobs(ranges) {
  const byPath = new Map();
  ranges.forEach((r) => { if (!byPath.has(r.path)) byPath.set(r.path, []); byPath.get(r.path).push(r); });
  const jobs = [];
  let k = 0;
  byPath.forEach((list, path) => {
    if (list.some((r) => r.to === null)) {   // the fixer's lines are unknown (no valid changedLines for this file): read the whole file, piece by piece
      pieces.filter((p) => p.path === path).forEach((p) => jobs.push({ kind: 'find', label: 'find:' + p.id, piece: p }));
      return;
    }
    const spans = list.map((r) => ({ from: r.from, to: r.to, whole: r.whole === true })).sort((x, y) => x.from - y.from || x.to - y.to);
    const merged = [];   // spans that touch or overlap are one range (mine)
    spans.forEach((sp) => { const last = merged[merged.length - 1]; if (last && sp.from <= last.to + 1) { last.to = Math.max(last.to, sp.to); last.whole = last.whole || sp.whole === true; } else merged.push({ from: sp.from, to: sp.to, whole: sp.whole === true }); });
    merged.forEach((m) => { for (let f = m.from; f <= m.to; f += pl) jobs.push({ kind: 'find', label: 'find:r' + round + '-' + (++k), range: { path, from: f, to: Math.min(m.to, f + pl - 1), whole: m.whole } }); });
  });
  return jobs;
}
function roundJobs(prevRanges) {
  const jobs = [];
  if (round === 1 && hasOutside) return jobs;   // the outside findings stand in for the finders (see ingestOutside)
  if (round === 1) {
    pieces.forEach((p) => jobs.push({ kind: 'find', label: 'find:' + p.id, piece: p }));
    ['request', 'contradiction', 'silent-failure', 'test-gaps'].concat(nonEmpty(A.rules) ? ['rules'] : []).forEach((l) => jobs.push({ kind: 'find', label: 'whole:' + l, lens: l }));
    return jobs;
  }
  return rangeJobs(prevRanges);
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

// Jackson, 2026-11-06: a sharper round 1, from the code-review-and-quality skill (five areas) and the review toolkit's silent-failure and test-coverage checks.
// The wording in plain words is mine. Piece prompts only: changed-line ranges (rounds 2 and 3) do not carry it.
const FIVE_AREAS = ['Check this piece for each of these five areas:',
  '- correctness: does it do what it claims?',
  '- readability: can another reader follow it?',
  '- design: does it fit the rest of the system?',
  '- security: can it be misused or leak?',
  '- speed: can it be needlessly slow or wasteful?'];
const LENS_HELP = {
  'silent-failure': 'Look for an error that is caught, ignored or turned into a pass with no report to anyone.',
  'test-gaps': 'Look for behavior the request or the rules ask for that no test would catch if it broke.',
};

function finderPrompt(job, checkText) {
  const L = head();
  if (job.piece) {
    const p = job.piece, end = isLastPiece(p);
    L.push('Your piece: ' + p.id + ' = ' + p.path + ' lines ' + p.from + ' to ' + (end ? 'the end of the file' : p.to) + (end && p.lines ? ' (the file had ' + p.lines + ' lines when the run began)' : ''));
    FIVE_AREAS.forEach((x) => L.push(x));
  } else if (job.range) {
    const g = job.range;
    L.push('Your range: ' + g.path + ' lines ' + g.from + ' to ' + g.to + ' (or the end of the file, if it ends sooner)');
    if (g.whole) L.push('These lines are the whole function (or, in a text file, the whole section under its heading) that the last round changed, or a function in the same file that calls it. Review only these lines; the rest of the file was read in round 1.');
    else L.push('These are lines the last round changed. Review only these lines; the rest of the file was read in round 1.');
  } else {
    L.push('Your lens (check this lens only): ' + job.lens);
    if (LENS_HELP[job.lens]) L.push(LENS_HELP[job.lens]);
    L.push('');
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
// The feature check gets the work files' real changed lines and functions as the fixer reported them (the script cannot open files), never the fixer's own read-back, evidence or proposal.
function featureCheckPrompt(c, workFiles) {
  const L = head().concat(['', 'Mode: feature check. Cause: ' + c.name, 'Findings fixed:'], tail(c.recs.map(findingText), 200));
  L.push('', 'Rule from Jackson (2026-11-06): "' + JACKSON_FEATURE_RULE + '".');
  L.push('A fix has just changed the work files below. Open each real file and read the changed lines and the whole function around them. Answer addsFeature true if the change adds anything new that someone can switch on or set from outside, or any new feature: a switch, a setting, an option, an environment read, a command-line argument, or a feature. Answer addsFeature false only if the change adds none of these.');
  L.push('Put what you found in found (empty text if none). In evidence quote the bytes you read, with the file path and line number (for example /folder/file.js:12). An answer with no path and line is not accepted. Do not edit anything.', '', 'Work files changed (test files are left out):');
  workFiles.forEach((p) => {
    const lines = (c.lines || []).filter((l) => l.path === p);
    L.push('- ' + p + ': changed lines ' + lines.map((l) => l.from + ' to ' + l.to).join('; '));
    (c.funcs || []).filter((f) => f.path === p).forEach((f) => L.push('  function ' + f.name + ' lines ' + f.from + ' to ' + f.to));
    (c.callers || []).filter((f) => f.path === p).forEach((f) => L.push('  calling function ' + f.name + ' lines ' + f.from + ' to ' + f.to));
  });
  return L.join('\n');
}
const refutePrompt = (r) => head().concat(['', 'Finding to knock down:', findingText(r), ''], workText()).join('\n');
const runPrompt = (cmd) => 'Run this one exact command once and return whether it ran, its exit code and the first 2000 characters of output:\n' + cmd;

// ---------- knock ----------
// Fresh refuters on one finding: high gets 3 and needs 2 to keep it, others get 1.
async function judge(r) {
  const n = r.severity === 'high' ? 3 : 1, need = n === 3 ? 2 : 1;
  const outs = await parallel(Array.from({ length: n }, (_, i) => () => call(refutePrompt(r), mk('jx-refuter', 'refute:' + r.id + ':' + (i + 1), 'Knock', REFUTER))));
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
  const out = await call(L.join('\n'), mk('jx-investigator', 'dedupe:r' + round, 'Find', DEDUPE));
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
// What a finder was to read, for the BLOCKED message: its label and exactly which part.
function describeJob(j) {
  if (j.piece) { const p = j.piece; return j.label + ' (' + p.path + ' lines ' + p.from + ' to ' + (isLastPiece(p) ? 'the end of the file' : p.to) + ')'; }
  if (j.range) return j.label + ' (' + j.range.path + ' lines ' + j.range.from + ' to ' + j.range.to + ')';
  return j.label + ' (the whole work, lens ' + j.lens + ')';
}
// Start the round check, or take the one that already ran at the end of the last round.
function startRoundCheck() {
  const reused = hasCheck ? lastAfter : null;   // nothing changed since the after-check ran (see lastAfter), so its result stands
  lastAfter = null;
  if (reused) log('round ' + round + ': the check from the end of the last round is reused; no file changed since');
  const checkP = hasCheck && !reused ? call(runPrompt(A.check), mk('jx-runner', 'check:r' + round, 'Find', RUNNER)) : null;
  return { reused, checkP };
}
// Knock work that does not come from this round's finders; it starts only after every finder has ended (see the barrier in findRound).
function laterWork() {
  const later = [];
  recs.filter((r) => isOpen(r) && !r.judged).forEach((r) => later.push(() => knock(r)));
  recs.filter((r) => isOpen(r) && r.judged && r.tried > 0).forEach((r) => later.push(() => recheck(r)));
  return later;
}
async function noteRoundCheck(st, reused, checkP) {
  if (!(checkP || reused)) return;
  const ck = reused || await checkP;
  latestCheck = ck;
  if (didRun(ck)) { st.ckRan = true; st.ckExit = ck.exitCode; st.ckText = 'Round check (' + A.check + ') exit code ' + ck.exitCode + ':\n' + cut(ck.output, 2000); }
  else st.ckText = 'Round check: it did not run.';
}
// Did this finder open its own piece (or, for a whole-work job, any piece)?
function finderReadOk(res, job) {
  if (!res) return false;
  const opened = (Array.isArray(res.opened) ? res.opened : []).filter(nonEmpty).map(norm);
  const own = job.piece ? job.piece.path : job.range ? job.range.path : null;
  return own ? opened.indexOf(own) >= 0 : pieces.some((p) => opened.indexOf(p.path) >= 0);
}
async function finderAttempt(job, st) {
  const r = await callOnce(finderPrompt(job, st.ckText), mk('jx-finder', job.label, 'Find', FINDER));
  return { res: isObj(r.out) && Array.isArray(r.out.findings) ? r.out : null, threw: r.threw, err: r.err };
}
// Finders are pipelined: each result is ingested as it arrives. Nothing is knocked here.
// A finder that returned nothing usable (no answer, or it did not open its own piece) is called once more right away (Jackson, 2026-11-06); the retry counts against the helper cap.
async function runFinders(jobs, st, idc, cover, fresh) {
  await pipeline(jobs,
    async (job) => {
      const tries = [];
      try {
        const a1 = await finderAttempt(job, st);
        tries.push(a1.res);
        if (!finderReadOk(a1.res, job)) {
          log('round ' + round + ': retrying ' + job.label);
          const a2 = await finderAttempt(job, st);
          tries.push(a2.res);
          if (a1.threw && a2.threw) failedTwice({ label: job.label }, a1.err, a2.err);
        }
      } catch (e) { log('round ' + round + ': ' + job.label + ' failed: ' + msg(e)); }
      return { job, tries };
    },
    async (x) => {
      try {
        x.tries.forEach((res) => {
          if (!res) return;
          if (finderReadOk(res, x.job)) cover.set(x.job.label, true);
          ingest(res, x.job, st, idc).forEach((r) => fresh.push(r));
        });
      } catch (e) { log('round ' + round + ': ' + x.job.label + ' step failed: ' + msg(e)); }
      return null;
    });
}
// The outside findings become this round's new findings, as if a finder had returned them (they are checked and shaped like any others).
function ingestOutside(st, idc, fresh) {
  ingest({ findings: A.outsideFindings, causes: [] }, { label: 'outside' }, st, idc).forEach((r) => fresh.push(r));
}
// Record which parts were not read, and say what the round dropped.
function reportRound(st, jobs, cover) {
  const lost = jobs.filter((j) => !cover.get(j.label));
  st.missing = lost.map(describeJob);
  if (lost.length) st.blocked = 'not every part was read, even after one retry (round ' + round + '): ' + st.missing.join('; ');
  if (lost.length) log('round ' + round + ': not read: ' + st.missing.join(', '));
  if (st.noFailure) log('round ' + round + ': dropped ' + st.noFailure + ' finding(s) with an empty failure path');
  if (st.bad) log('round ' + round + ': dropped ' + st.bad + ' malformed finding(s)');
  if (st.repeat) log('round ' + round + ': dropped ' + st.repeat + ' finding(s) already seen');
}
async function findRound(prevRanges) {
  phase('Find');
  const st = { bad: 0, noFailure: 0, repeat: 0, missing: [], thisFix: [], changed: new Set(), ranges: [], fixCauses: [], madeFix: false, ckText: '', ckRan: false, ckExit: null, blocked: null };
  const idc = { n: 0 }, cover = new Map();
  const { reused, checkP } = startRoundCheck();
  const jobs = roundJobs(prevRanges);   // round 1: every piece and lens; later rounds: only the changed ranges (see roundJobs)
  const later = laterWork();
  const fresh = [];   // every new finding of this round, in arrival order
  await noteRoundCheck(st, reused, checkP);
  await runFinders(jobs, st, idc, cover, fresh);
  if (round === 1 && hasOutside) ingestOutside(st, idc, fresh);
  // The one barrier: dedupe needs every new finding of the round, so no knock starts before all finders (their retries included) have ended.
  await dedupe(fresh);
  await parallel(fresh.filter((r) => r.status !== 'duplicate').map((r) => () => knock(r)).concat(later));
  reportRound(st, jobs, cover);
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
  const out = await call(L.join('\n'), mk('jx-investigator', 'join:r' + round, 'Root', JOIN));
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
  const o = await call(head().concat(rulesLines(), ['', 'Mode: root. Cause: ' + c.name, 'Findings:']).concat(causeLines(c), [''], workText()).join('\n'), mk('jx-investigator', 'root:' + c.id, 'Root', ROOT));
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
// Valid changedLines entries only: an absolute path inside the work folder, whole-number lines, 1 or more, from not after to.
const normLines = (xs) => (Array.isArray(xs) ? xs : []).filter((l) => isObj(l) && nonEmpty(l.path) && Number.isInteger(l.from) && Number.isInteger(l.to) && l.from >= 1 && l.to >= l.from)
  .map((l) => ({ path: norm(l.path), from: l.from, to: l.to })).filter((l) => insideRoot(l.path));
const normSpans = (xs) => (Array.isArray(xs) ? xs : []).filter((l) => isObj(l) && nonEmpty(l.path) && nonEmpty(l.name) && Number.isInteger(l.from) && Number.isInteger(l.to) && l.from >= 1 && l.to >= l.from)
  .map((l) => ({ path: norm(l.path), name: l.name, from: l.from, to: l.to })).filter((l) => insideRoot(l.path));
const spanHolds = (f, l) => f.path === l.path && f.from <= l.to && f.to >= l.from;   // the reported function or section touches the changed lines
const normList = (xs) => (Array.isArray(xs) ? xs : []).filter(nonEmpty).map(norm);
// Jackson, 2026-11-06, choice 9: "Include other files". Callers in the changed file, or in a file listed in workFiles, are re-read; callers anywhere else are not.
const callersToRead = (c, p) => (c.callers || []).filter((k) => k.path === p || workSet.has(k.path));
function settle(c, status, evidence, changedList, proposal, st) {
  c.status = status; c.changedList = changedList;
  // The next round reads the lines the fixer says it changed. A fixer that changed a file with no lines never gets here (see askLines); a fixer that gave nothing usable stops the run (see fixCause).
  changedList.forEach((p) => {
    if (!insideRoot(p)) return;
    st.changed.add(p);
    const mine = (c.lines || []).filter((l) => l.path === p);
    if (!mine.length) return;   // a fixer that changed a file without lines stops at Jackson (see askLines); no file is read whole
    mine.forEach((l) => {
      // The function (or text section) the fixer reported around this change; a reported span that does not touch the change is not trusted.
      const fns = (c.funcs || []).filter((f) => spanHolds(f, l));
      if (!fns.length) { st.ranges.push(l); return; }   // not reached for a fixed change (askLines stops first); read exactly these lines, no margin
      fns.forEach((f) => st.ranges.push({ path: p, from: f.from, to: f.to, whole: true }));
      callersToRead(c, p).forEach((k) => st.ranges.push({ path: k.path, from: k.from, to: k.to, whole: true }));
    });
  });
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

const citedFiles = (c) => Array.from(new Set(c.recs.map((r) => r.where.path)));
// The files a fixer could have changed: the cause's own files inside the work folder, else the files its findings cite.
const couldChange = (c) => (c.files.length ? c.files : citedFiles(c)).filter(insideRoot);
// The fix step's prompt: the cause, the root and fix plan, the files allowed, the new test (if any) and the answer rules.
function fixPrompt(c, st, t) {
  const L = head().concat(['', 'Cause: ' + c.name, 'Findings:']).concat(causeLines(c));
  L.push('', 'Root: ' + c.root.root, 'Fix plan: ' + c.root.fixPlan);
  L.push('Files you may change: ' + (c.files.length ? c.files.join(', ') : 'none named; keep to the files the findings cite: ' + citedFiles(c).join(', ')));
  if (built) L.push('', st.ckText);
  if (t) {
    L.push('', 'A new test was written before your fix and was seen failing on the unfixed work:', 'Test file: ' + t.file, 'Command that runs it: ' + t.command, 'Its output before your fix: ' + cut(t.output, 1000));
    L.push('Its failure printed the agreed sentence: ' + proofSentence(c) + '.');
    L.push('Your fix must make this test pass. Do not edit this test or its file. This test is the check for this problem: do not add another check.');
  }
  L.push('', 'After your fix, list in changedLines every range of lines you edited, one entry per range: path, from, to. Count the lines in the file as it is after your edit; for a new file give from 1 to its last line. The next round reviews only these lines, so a range you leave out is not reviewed.');
  L.push('', 'Also answer changedFunctions and callers, so the next round can re-read whole functions. Line numbers count the file as it is after your edit.',
    '- changedFunctions: for each range you edited, the whole function it sits in: path, name, from, to (its first and last line).',
    '- callers: every function that calls one of those functions, one level up only, in the same file' + (workSet.size ? ' or in these other files of the same work: ' + Array.from(workSet).join(', ') : '') + ': path, name, from, to. Do not follow callers of callers; do not list any other file.',
    '- A text file with no functions (for example .md): give the section under the nearest heading above your change in changedFunctions (name = the heading, from = the heading line, to = the line before the next heading of the same or higher level) and leave callers empty.',
    '- Every range you edited must have a changedFunctions entry. If one is missing you are asked once more; if it is still missing, the run stops and goes to Jackson.');
  L.push('', 'Rule from Jackson (2026-11-06): "' + JACKSON_FEATURE_RULE + '".',
    'In plain words: do not add an outside switch (an environment variable or a command-line option), a setting or a feature to the work. Adding a test is still allowed.',
    'If the fix needs one, stop: make NO edits for it, answer addedFeature true, and say in featureNeeded what it needs. Otherwise answer addedFeature false and featureNeeded as empty text.');
  return L.join('\n');
}
// Checks the fixer's report. Returns { status, evidence } and stores the reported lines, functions and callers on the cause.
function checkFixReport(c, out, t, all) {
  const outside = all.filter((p) => !insideRoot(p));
  let status = ['fixed', 'unresolved', 'declined'].indexOf(out.status) >= 0 ? out.status : 'unresolved';
  let evidence = nonEmpty(out.evidence) ? out.evidence : '';
  if (outside.length) { status = 'unresolved'; evidence += ' | changed outside the work folder: ' + outside.join(', '); }
  if (status === 'fixed' && !all.length) { status = 'unresolved'; evidence += ' | the fixer reported fixed but changed no file'; }
  c.lines = normLines(out.changedLines);
  c.funcs = normSpans(out.changedFunctions); c.callers = normSpans(out.callers);
  if (t && all.indexOf(t.file) >= 0) { status = 'unresolved'; evidence += ' | the fixer edited the new test (' + t.file + '), which it may not do'; }
  if (status === 'fixed' && !c.lines.length) { status = 'unresolved'; evidence += ' | the fixer gave no changedLines (the line ranges it edited, each with path, from and to)'; }
  if (status === 'fixed' && !nonEmpty(out.classSearch)) { status = 'unresolved'; evidence += ' | the fixer gave no class search (what was searched and the hits)'; }
  if (status === 'fixed' && !nonEmpty(out.readBack)) { status = 'unresolved'; evidence += ' | the fixer gave no read-back of the changed lines'; }
  return { status, evidence };
}
// Jackson's rule: a fix that adds (or needs) a switch, setting or feature is declined and goes to him, whatever status the fixer gave.
function stopForFeature(c, r, all, what) {
  r.status = 'declined';
  r.evidence += ' | needs Jackson: ' + what;
  c.recs.forEach((x) => featureStops.push({ id: x.id, changed: all.slice(), featureNeeded: what }));
  r.proposal = 'Needs Jackson: the fix needs a new switch, setting or feature (' + what + '). A fixer may not add one.';
}
// The fixer's own answer about a feature, plus the early text scan of its read-back.
function fixerFeatureCheck(c, out, r, all, workFiles) {
  if (typeof out.addedFeature !== 'boolean') { if (r.status === 'fixed') { r.status = 'unresolved'; r.evidence += ' | the fixer did not say whether it added a feature (addedFeature)'; } return; }
  const sawSwitch = workFiles.length > 0 && NEW_SWITCH.test(String(out.readBack || ''));
  if (out.addedFeature || sawSwitch) {
    stopForFeature(c, r, all, out.addedFeature ? (nonEmpty(out.featureNeeded) ? out.featureNeeded : 'a new switch, setting or feature (the fixer did not name it)') : 'the changed lines in the work add a new environment read or command-line option');
  }
}
// Jackson, 2026-11-06: "Add a real check". The text scan above is only an early stop; a separate checker opens the real changed lines. It runs whenever a work file was changed, whatever status the fixer gave (mine: an unresolved fix keeps its edits).
// Jackson, 2026-11-06, choice 3: "Retry once, then me". A checker that returns nothing usable is asked once more; if still unusable, the fix is a feature stop (fail closed, mine). Both calls count against maxAgents.
const checkUsable = (chk) => isObj(chk) && typeof chk.addsFeature === 'boolean' && nonEmpty(chk.evidence) && (chk.addsFeature || QUOTE.test(chk.evidence));
async function featureCheckAsk(c, workFiles) {
  const opts = mk('jx-refuter', 'featurecheck:' + c.id, 'Fix', FEATURE_CHECK);
  const prompt = featureCheckPrompt(c, workFiles);
  const a1 = await callOnce(prompt, opts);
  if (checkUsable(a1.out)) return a1.out;
  log('round ' + round + ': retrying ' + opts.label);
  const a2 = await callOnce(prompt, opts);
  if (a1.threw && a2.threw) failedTwice(opts, a1.err, a2.err);
  return checkUsable(a2.out) ? a2.out : null;
}
async function featureCheckStep(c, r, all, workFiles) {
  if (r.status === 'declined' || workFiles.length === 0) return;
  const chk = await featureCheckAsk(c, workFiles);
  if (!chk) stopForFeature(c, r, all, 'the feature check of the changed lines returned nothing usable twice, so the fix is treated as adding one (fail closed)');
  else if (chk.addsFeature) stopForFeature(c, r, all, 'the feature check of the real changed lines found: ' + (nonEmpty(chk.found) ? chk.found : 'a new switch, setting or feature (not named)') + ' (' + cut(chk.evidence, 300) + ')');
}
// Test first: a fix counts only if the test seen failing before now passes.
async function testPassStep(c, t, r) {
  if (r.status !== 'fixed' || !t) return;
  const after = await call(runPrompt(t.command), mk('jx-runner', 'testpass:' + c.id, 'Fix', RUNNER));
  if (!didRun(after)) { r.status = 'unresolved'; r.evidence += ' | the new test did not run after the fix'; }
  else if (after.exitCode !== 0) { r.status = 'unresolved'; r.evidence += ' | the new test still fails after the fix (exit ' + after.exitCode + '): ' + cut(after.output, 300); }
}
// Jackson, 2026-11-06, choice 8: "Ask once, then Stop and tell me"; choice 10: "Required: ask once" (one follow-up asking for both lines and functions). The label (fixlines:) is mine.
// A file is missing a report when it has no valid changed lines, or a changed range that no reported function or section touches.
const missingReports = (out, inside) => {
  const lines = normLines(out.changedLines), funcs = normSpans(out.changedFunctions);
  return inside.filter((p) => { const mine = lines.filter((l) => l.path === p); return !mine.length || mine.some((l) => !funcs.some((f) => spanHolds(f, l))); });
};
function linesPrompt(c, missing) {
  return head().concat(['', 'Mode: changed lines only. Cause: ' + c.name, 'You changed these files but did not say which lines, or which function each change sits in:'], missing.map((p) => '- ' + p),
    ['', 'Answer only changedLines and changedFunctions. changedLines: every range of lines you edited in those files, one entry per range: path, from, to. changedFunctions: for each range, the whole function it sits in: path, name, from, to (its first and last line).',
      'A text file with no functions: give the section under the nearest heading above the change (name = the heading, from = the heading line, to = the line before the next heading of the same or higher level). Count the lines in the file as it is now. Do not edit anything.']).join('\n');
}
// Ask the fixer once more for the missing lines and functions (one short call, counted against the cap). Returns the files still without a full report.
async function askLines(c, out, inside) {
  const missing = missingReports(out, inside);
  if (!missing.length) return [];
  const r = await callOnce(linesPrompt(c, missing), mk('jx-fixer', 'fixlines:' + c.id, 'Fix', LINES));
  const got = isObj(r.out) ? r.out : {};
  out.changedLines = (Array.isArray(out.changedLines) ? out.changedLines : []).concat(normLines(got.changedLines));
  out.changedFunctions = (Array.isArray(out.changedFunctions) ? out.changedFunctions : []).concat(normSpans(got.changedFunctions));
  return missingReports(out, inside);
}
async function fixCause(c, st, t) {
  const base = fixPrompt(c, st, t);
  const out = await callFixer(base, base + '\n\nAn earlier attempt may already have changed these files; read them first.', mk('jx-fixer', 'fix:' + c.id, 'Fix', FIXER));
  if (!isObj(out)) {   // Jackson, 2026-11-06: nothing usable after the follow-up -> the run stops at him, naming the files it could have changed; no whole-file read
    const files = couldChange(c);
    fixerStops.push({ id: c.id, files });
    return settle(c, 'unresolved', 'the fixer returned nothing usable, even after one follow-up; it could have changed: ' + files.join(', '), [], '', st);
  }
  const all = normList(out.changed), inside = all.filter(insideRoot);
  const still = await askLines(c, out, inside);
  if (still.length) {
    still.forEach((f) => lineStops.push({ id: c.id, file: f }));
    return settle(c, 'unresolved', 'the fixer did not say which lines and functions it changed: ' + still.join(', '), inside, '', st);
  }
  const r = checkFixReport(c, out, t, all);
  r.proposal = nonEmpty(out.proposal) ? out.proposal : '';
  const workFiles = inside.filter((p) => !isTestPath(p));
  fixerFeatureCheck(c, out, r, all, workFiles);
  await featureCheckStep(c, r, all, workFiles);
  if (r.status === 'declined' && !nonEmpty(r.proposal)) { r.status = 'unresolved'; r.evidence += ' | declined without a proposal'; }
  await testPassStep(c, t, r);
  return settle(c, r.status, r.evidence, inside, r.proposal, st);
}

// Test first (Jackson, 2026-11-06: "Write a failing test before writing the code that makes it pass"). Built work with a check command, fix mode only.
// Step 1: a jx-fixer call that may only write test files. Its prompt gives the findings, never the root, the fix plan or the proposal.
// Step 2: a jx-runner call runs the test it named, on the unfixed work; it must fail (exit code not 0).
// Returns { ok: true, file, command, output } or { ok: false, why }. Test files the step changed are queued for the next round's reading either way.
// Jackson, 2026-11-06, choice 6: "Agreed failure line". The test written before a fix must print this sentence when it fails because of the problem; a failure without it is not proof. The exact words are mine (his e.g.: "TRAIN-PROOF: <cause id>").
const proofSentence = (c) => 'TRAIN-PROOF: ' + c.id;
const hasProof = (c, output) => String(output || '').split('\n').some((l) => { const at = l.indexOf(proofSentence(c)); return at >= 0 && !/[\w-]/.test(l.charAt(at + proofSentence(c).length)); });
// The runner returns only the first 2000 characters, so it is told to put the sentence line first (mine).
const testFailRunPrompt = (c, cmd) => runPrompt(cmd) + '\nIf any line of the output holds the exact text "' + proofSentence(c) + '", put that line first in your output, then the rest, so it is not cut off by the 2000 character limit.';
function testStepPrompt(c, st) {
  const L = head().concat(['', 'Mode: test only. Cause: ' + c.name, 'Findings:'], tail(c.recs.map(findingText), 200));
  if (built) L.push('', st.ckText);
  L.push('', 'Write a test that FAILS on the work as it is now because of the finding(s) above, and that would pass once they are fixed. Do not fix anything.');
  L.push('You may create or edit test files only: a path in a test, tests or __tests__ folder, or named *.test.*, *.spec.*, test_* or *_test.*, inside the work folder. Change no other file.');
  L.push('When your test fails because of the finding(s), it must print this exact sentence on a line of its own: ' + proofSentence(c) + '. A failure without this sentence is not accepted as proof.');
  L.push('Answer: changed (every file you created or edited, absolute paths), changedLines (every range you wrote: path, from, to), testFile (the absolute path of your new test file; it must be in changed) and testCommand (the exact command that runs your new test, and only it). You cannot run it yourself; another helper will run it.');
  L.push('', 'Work files the findings cite: ' + Array.from(new Set(c.recs.map((r) => r.where.path))).join(', '));
  return L.join('\n');
}
async function testFirst(c, st) {
  const out = await call(testStepPrompt(c, st), mk('jx-fixer', 'newtest:' + c.id, 'Fix', TESTER));
  if (!isObj(out)) return { ok: false, why: 'the test step returned nothing' };
  const all = normList(out.changed), inside = all.filter(insideRoot);
  const lines = normLines(out.changedLines);
  // Whatever it wrote is read in the next round; a test file it changed goes into the round's ranges (a file with no valid range is read whole).
  inside.forEach((p) => {
    st.changed.add(p);
    const mine = lines.filter((l) => l.path === p);
    (mine.length ? mine : [{ path: p, from: 1, to: null }]).forEach((l) => st.ranges.push(l));
  });
  const bad = all.filter((p) => !isTestPath(p) || !insideRoot(p));
  if (bad.length) {
    return { ok: false, why: 'the test step changed a non-test file (or one outside the work folder): ' + bad.join(', '), changed: inside.filter((p) => !isTestPath(p)) };   // the work files it touched are settled as changed
  }
  const file = nonEmpty(out.testFile) ? norm(out.testFile) : '';
  if (!file || !isTestPath(file) || !insideRoot(file) || all.indexOf(file) < 0) return { ok: false, why: 'the test step gave no test file that is a test path inside the work folder and listed in changed' };
  if (!nonEmpty(out.testCommand)) return { ok: false, why: 'the test step gave no command that runs its test' };
  const before = await call(testFailRunPrompt(c, out.testCommand), mk('jx-runner', 'testfail:' + c.id, 'Fix', RUNNER));
  if (!didRun(before)) return { ok: false, why: 'the new test did not run before the fix, so it was never seen failing' };
  if (before.exitCode === 0) return { ok: false, why: 'the new test passed before the fix (exit 0), so it does not show the problem' };
  if (!hasProof(c, before.output)) return { ok: false, why: 'the new test failed before the fix but its output does not hold the agreed sentence "' + proofSentence(c) + '", so the failure is not proof (output: ' + cut(before.output, 300) + ')' };
  return { ok: true, file, command: out.testCommand, output: before.output };
}
async function fixOrTest(c, st) {
  if (!hasCheck) return fixCause(c, st, null);
  const t = await testFirst(c, st);
  if (!t.ok) return settle(c, 'unresolved', t.why, t.changed || [], '', st);
  return fixCause(c, st, t);
}

// A cause waits only for earlier causes that share a file with it (a cause with no files waits for all, and all wait for it).
const active = [];
async function runFix(c, st) {
  const mine = c.files.length ? new Set(c.files) : null;
  const waits = active.filter((a) => !a.files || !mine || Array.from(mine).some((f) => a.files.has(f)));
  let done;
  active.push({ files: mine, done: new Promise((res) => { done = res; }) });
  st.fixCauses.push(c);
  fixedCauses.push(c);
  lastAfter = null;   // a fix or test step may change files from here on, so an earlier after-check result no longer stands
  latestCheck = null;
  try { await Promise.all(waits.map((w) => w.done)); await fixOrTest(c, st); }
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
  const touched = list.some((c) => (c.changedList || []).length > 0);
  if (!hasCheck || !touched) return;
  const out = await call(runPrompt(A.check), mk('jx-runner', 'check:after:r' + round, 'Fix', RUNNER));
  latestCheck = out;
  if (didRun(out)) lastAfter = out;   // a result that did not run is never reused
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
  const ask = (lens, name, extra, schema) => call(packet + '\n\nYour lens: ' + lens + '\nYour stage: ' + name + (extra ? '\n\n' + extra : ''), mk('jx-council', 'council:' + lens + ':' + name, 'Council', schema));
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

// Who is alive after the knock, before any fix: the same fault open in every round is what ends in REPLAN.
function noteAlive() {
  const alive = new Map();
  recs.filter(isOpen).forEach((r) => alive.set(sigOf(r), r));
  aliveBySig.push(alive);
}

// Join the causes, then root them and (when allowed) fix them.
async function causesAndFix(st, lastRound) {
  const cands = await joinCauses(candidates());
  cands.forEach((c, i) => { c.id = 'c' + round + '-' + (i + 1); c.n = i; });
  const doFix = fixMode && !lastRound;
  if (cands.length) await rootAndFix(cands, st, doFix);
  if (fixMode && lastRound && cands.length) log('round ' + round + ' is the last round: no fix step');
  if (doFix) { resolveClashes(st); await afterGate(st.fixCauses); }
}

// Count open, declined and tried findings and add this round to the curves.
function tallyRound(stuckCurve) {
  const open = recs.filter(isOpen).length, declined = recs.filter((r) => r.status === 'declined').length;
  // "tried" = a fix was tried (or it could not be judged twice) and the finding is still open.
  // The early round-2 trigger compares tried counts; the last round (3) calls the council whenever anything is open.
  const tried = recs.filter((r) => isOpen(r) && ((r.judged && r.tried > 0) || (!r.judged && r.knocks >= 2))).length;
  const live = recs.filter(isOpen);
  curve.push(open); stuckCurve.push(tried);
  blockingCurve.push({ round, high: live.filter((r) => r.severity === 'high').length, medium: live.filter((r) => r.severity === 'medium').length, blocking: live.filter((r) => r.severity === 'high' || r.severity === 'medium').length });
  return { open, declined, tried };
}

// The verdict after the last round.
function lastRoundVerdict(st, open) {
  if (!fixMode) {
    const bare = recs.filter((r) => isOpen(r) && !nonEmpty(r.proposal)).map((r) => r.id);
    if (bare.length) return finish('BLOCKED', 'no root proposal for: ' + bare.join(', '));
  }
  if (st.madeFix) return finish('GAVE_UP', 'files changed in the last round were not re-read');   // guard: the last round has no fix step today
  if (open > 0 && fixMode) return finish(stuckFindings().length ? 'REPLAN' : 'GAVE_UP');   // the same finding open in all 3 rounds: re-plan once; otherwise give up
  return finish(open > 0 ? 'REPORTED' : 'CLEAN');
}

// The text of every stop of this round, joined, so that no stop's text is lost when two happen together (rail-plan G49, G04).
function roundStopText() {
  const parts = [];
  featureStops.forEach((x) => parts.push('a fix needs a new switch, setting or feature (' + x.featureNeeded + '); the fixer could have changed: ' + x.changed.join(', ') + '. Check these files and undo the changes.'));
  lineStops.forEach((x) => parts.push(x.file + ': the fixer did not say which lines and functions it changed'));
  fixerStops.forEach((x) => parts.push('the fixer returned nothing usable, even after one follow-up; it could have changed: ' + x.files.join(', ')));
  return parts.join('; ');
}

// ---------- the run ----------
async function main() {
  let councilAt = 0, prevRanges = [];
  const stuckCurve = [];
  for (;;) {
    round += 1;
    const maxRound = roundCap;
    const lastRound = round >= maxRound;
    const st = await findRound(prevRanges);
    if (st.blocked) return finish('BLOCKED', st.blocked);   // a part still unread after its one retry ends the review here
    noteAlive();
    await causesAndFix(st, lastRound);
    // Jackson, 2026-11-06: a fix that needs a new switch, setting or feature stops the run and comes to him.
    const stopText = roundStopText();
    if (stopText) { curve.push(recs.filter(isOpen).length); return finish('WAITING_ON_OWNER', stopText); }
    st.madeFix = st.changed.size > 0;   // any in-root path a cause changed, whatever its status
    noteChanged(st.changed);

    const { open, declined, tried } = tallyRound(stuckCurve);
    prevRanges = st.ranges; lastFixLines = st.thisFix;
    if (open === 0 && !st.madeFix) return finish(declined > 0 ? 'WAITING_ON_OWNER' : 'CLEAN');
    if (fixMode && !councilAt && ((round === 2 && tried > 0 && tried >= stuckCurve[0]) || (lastRound && open > 0))) {
      councilAt = round;
      await runCouncil(st, !lastRound);
      noteChanged(st.changed);
      prevRanges = st.ranges; lastFixLines = st.thisFix;
    }
    if (lastRound) return lastRoundVerdict(st, open);
  }
}

if (badArgs) return finish('BLOCKED', badArgs);
if (overLines) return finish('BLOCKED', 'work too large for the cap: ' + lineSum + ' lines against maxLines ' + A.maxLines);
if (tooLarge) return finish('BLOCKED', 'work too large for one run: more than 200 pieces at ' + pl + ' lines each');
try { return await main(); } catch (e) { return finish('BLOCKED', 'uncaught error: ' + msg(e)); }
