"""Independent R3 protection withdrawals in indexed scratch copies only.
Frozen original40 and source-corrected R3v2 tests are never edited.
"""
import ast
import difflib
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

WORK = Path(__file__).resolve().parent
CANDIDATE = WORK/'model-correction-r3-candidate'
SCRATCH = WORK/'regression-blind-final-r3-sensitivity-20261111'
FILES = ('planning-model.json','planning-flow-walkthrough.html','check-planning-model.py','check-planning-html-reducer.js')
BEFORE = json.loads((WORK/'regression-blind-final-r3-before-hashes-20261111.json').read_text())
SUITES = {'original40': WORK/'regression-blind-protocol-20261111.py', 'r3v2': WORK/'regression-blind-r3-v2-protocol-20261111.py'}
SPECS = {
 'recovered-applicability': {'source': 'SPEC / Client authority; Mission and plan; Prove actual current result; Change and recovery', 'expected': {'python': 'r3-revoked-current-applicability-', 'javascript': 'r3-revoked-current-applicability-'}, 'withdrawal': 'Disable recovered-applicability predicate and its conditional dependent-evidence invalidation; both layers implement the same current-applicability outcome.'},
 'derived-stop-editor': {'source': 'SPEC / Takeover trigger; Interventions and correction; retained obligations', 'expected': {'javascript': 'r3-visible-setter-cannot-dismiss-mandatory-takeover'}, 'withdrawal': 'Make the actual derived takeover_pending field editable through the visible setter. Python setter behavior is not exercised by the frozen tests; no Python-setter sensitivity claim.'},
 'checkpoint-correction-continuation': {'source': 'SPEC / Correction and resumption; independent re-review; valid completion without future evidence fabrication', 'expected': {'python': 'r3-early-reviewed-correction-can-resume-reproduction', 'javascript': 'r3-early-reviewed-correction-can-resume-reproduction'}, 'withdrawal': 'Remove checkpoint-correction classification, forcing early corrections back through ordinary full-plan prerequisites.'},
 'interruption-origin': {'source': 'SPEC / Work from current spec and plan; unfinished-work recovery; Takeover trigger; Correction and resumption', 'expected': {'python': 'r3-held-plan-correction-preserves-interrupted-work', 'javascript': 'r3-held-plan-correction-preserves-interrupted-work'}, 'withdrawal': 'Replace retained interruption origin with the default initial workflow snapshot, recreating loss of interrupted plan origin.'},
}


def hashes(root):
    return {name: hashlib.sha256((root/name).read_bytes()).hexdigest() for name in FILES}


def verify_frozen():
    for name, expected in BEFORE['frozen_sha256'].items():
        assert hashlib.sha256((WORK/name).read_bytes()).hexdigest() == expected, 'Frozen file changed: '+name


def replace_python(source, name, replacement):
    node = next(node for node in ast.parse(source).body if isinstance(node, ast.FunctionDef) and node.name == name)
    old = ast.get_source_segment(source, node)
    assert source.count(old) == 1
    return source.replace(old, replacement)


def replace_once(source, old, new):
    assert source.count(old) == 1, 'Mutation seam mismatch'
    return source.replace(old, new)


def mutate(originals, name):
    model = json.loads(originals['planning-model.json'])
    python = originals['check-planning-model.py'].decode()
    html = originals['planning-flow-walkthrough.html'].decode()
    if name == 'recovered-applicability':
        python = replace_python(python, 'applicability_missing', "def applicability_missing(facts, event):\n    return False")
        html = replace_once(html, "function applicabilityMissing(s,event){\n  return ['advance','present_spec','corrected'].includes(event)&&s.facts._workflow.applicability_required&&s.facts.authority_applicable!==true;\n}", "function applicabilityMissing(s,event){\n  return false;\n}")
        model['conditional_dependencies']['authority_applicable']['invalidate'] = []
    elif name == 'derived-stop-editor':
        model['facts']['takeover_pending']['editable'] = True
    elif name == 'checkpoint-correction-continuation':
        model['workflow']['checkpoint_groups']['checkpoint_correction'] = []
    elif name == 'interruption-origin':
        python = replace_python(python, 'remember_interruption', "def remember_interruption(facts, state):\n    facts['_workflow'] = dict(MODEL['workflow']['initial'])")
        html = replace_once(html, "function rememberInterruption(s){\n  if(!['HOLD','RECONSTRUCT','CANCELLED'].includes(s.phase))s.facts._workflow.return_phase=s.phase;\n}", "function rememberInterruption(s){\n  s.facts._workflow={...model.workflow.initial};\n}")
    serialized = json.dumps(model, indent=2)+'\n'
    html, count = re.subn(r'(<script id="planning-data" type="application/json">)[\s\S]*?(</script>)', lambda match: match[1]+serialized+match[2], html)
    assert count == 1
    return {**originals, 'planning-model.json': serialized.encode(), 'planning-flow-walkthrough.html': html.encode(), 'check-planning-model.py': python.encode()}


def run_suite(clone, name, stage, suite):
    output = SCRATCH/(name+'-'+stage+'-'+suite+'.json')
    command = [sys.executable,str(SUITES[suite]),str(clone),'--output',str(output)]
    result = subprocess.run(command, text=True, capture_output=True)
    if not output.exists(): raise RuntimeError('Harness/extraction failure: '+result.stderr)
    receipt = json.loads(output.read_text())
    backends = []
    for index, backend in enumerate(receipt['backends']):
        failures = [row for row in backend['results'] if row['failures']]
        assert not any('SETUP ERROR' in error for row in failures for error in row['failures']), 'SETUP ERROR'
        if stage == 'restored': assert not failures and result.returncode == 0
        backends.append({'backend': 'python' if index == 0 else 'javascript', 'passed': backend['passed'], 'failed': backend['failed'], 'failures': [{'name': row['name'], 'failures': row['failures']} for row in failures]})
    assert result.returncode == int(any(backend['failed'] for backend in backends))
    return {'command': command,'exit_code':result.returncode,'stdout':result.stdout,'stderr':result.stderr,'raw_receipt':str(output),'backends':backends}


def main():
    verify_frozen()
    assert hashes(CANDIDATE) == BEFORE['candidate_sha256']
    originals = {name:(CANDIDATE/name).read_bytes() for name in FILES}
    SCRATCH.mkdir(exist_ok=False)
    (SCRATCH/'INDEX.md').write_text('# Final R3 isolated sensitivity copies\n\nFour named subdirectories copy only the released abstract files. Each withdraws one source-required protection, runs frozen original40 and R3v2, restores exact bytes, then runs both suites again. Raw receipts and exact mutation diffs remain in this directory.\n\n'+''.join('- '+name+'/ — '+spec['withdrawal']+'\n' for name,spec in SPECS.items()))
    summary = {'scope':'FICTIONAL PURE MODEL ONLY','released_candidate_sha256':BEFORE['candidate_sha256'],'frozen_sha256':BEFORE['frozen_sha256'],'baseline_green_receipts':[str(WORK/'regression-blind-final-r3-original40-green-20261111.json'),str(WORK/'regression-blind-final-r3-v2-green-20261111.json')],'mutations':[]}
    for name,spec in SPECS.items():
        clone = SCRATCH/name
        clone.mkdir()
        (clone/'INDEX.md').write_text('# '+name+' isolated copy\n\n'+spec['withdrawal']+'\n\nOnly four abstract candidate files are copied. Parent INDEX and receipts identify withdrawal, exact restoration and the two unchanged suites. No original or candidate edits.\n')
        changed = mutate(originals,name)
        for file,content in changed.items(): (clone/file).write_bytes(content)
        patch = ''.join(''.join(difflib.unified_diff(originals[file].decode().splitlines(keepends=True),changed[file].decode().splitlines(keepends=True),fromfile='released/'+file,tofile=name+'/'+file)) for file in FILES if originals[file]!=changed[file])
        diff = SCRATCH/(name+'-withdrawal.patch')
        diff.write_text(patch)
        withdrawn = {suite:run_suite(clone,name,'withdrawn',suite) for suite in SUITES}
        detected = {}
        for backend,prefix in spec['expected'].items():
            observed = next(row for row in withdrawn['r3v2']['backends'] if row['backend']==backend)
            matching = [row for row in observed['failures'] if row['name'].startswith(prefix)]
            detected[backend] = bool(matching)
        for file,content in originals.items(): (clone/file).write_bytes(content)
        assert hashes(clone) == BEFORE['candidate_sha256']
        restored = {suite:run_suite(clone,name,'restored',suite) for suite in SUITES}
        summary['mutations'].append({'name':name,**spec,'exact_diff':str(diff),'withdrawn_sha256':{file:hashlib.sha256(content).hexdigest() for file,content in changed.items()},'independent_intended_detection':detected,'withdrawn':withdrawn,'restored_sha256':hashes(clone),'restored':restored,'restored_exact_bytes':True})
        print(json.dumps({'mutation':name,'intended_detection':detected,'withdrawn_original40_failures':[b['failed'] for b in withdrawn['original40']['backends']],'withdrawn_r3v2_failures':[b['failed'] for b in withdrawn['r3v2']['backends']],'restored_both_suites':'GREEN'}),flush=True)
    verify_frozen()
    assert hashes(CANDIDATE)==BEFORE['candidate_sha256']
    summary.update(candidate_unchanged=True,frozen_tests_unchanged=True,setup_errors=0,all_exercised_withdrawals_detected=all(all(m['independent_intended_detection'].values()) for m in summary['mutations']),limits=['No Python visible-setter sensitivity claim; that frozen case runs only actual HTML setter.','Combined recovered-applicability withdrawal removes both the explicit gate and redundant dependent-proof invalidation; not a claim that tests isolate each layer.','Finite exercised checkpoints and cases only; not full workflow/fault-class coverage, genuine chronology/authority, browser/native proof, formal clearance or Sound.'])
    receipt = WORK/'regression-blind-final-r3-sensitivity-receipt-20261111.json'
    receipt.write_text(json.dumps(summary,indent=2)+'\n')
    print('Receipt: '+str(receipt))


if __name__ == '__main__':
    main()
