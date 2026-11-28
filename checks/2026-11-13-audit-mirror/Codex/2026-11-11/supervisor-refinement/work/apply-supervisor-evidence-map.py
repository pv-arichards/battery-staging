"""Save the authorized evidence document and thin pointers; no operational proof."""
from pathlib import Path
import hashlib
import json
import re

WORK = Path('/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work')
ROOT = Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor')
SPEC = Path('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md')
MAIN = Path('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/Claude reliability specification.md')
REPORT = Path('/Users/andre.richardson/Documents/jackson-richards/reports/Claude root fault report.md')
DRAFT = WORK / 'supervisor-evidence-map.md'
TARGET = ROOT / 'SUPERVISOR-EVIDENCE-MAP.md'
DECISIONS = ('Order-swapped evaluation — confirmed 2026-11-11', 'Supervisor change comparison — confirmed 2026-11-11', 'History-length evaluation — confirmed 2026-11-11')
AUTHORITY = 'Document preparation — confirmed 2026-11-11'


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digest(content):
    return hashlib.sha256(content).hexdigest()


def section(text, heading):
    require(text.count(heading) == 1, f'Missing/duplicate section: {heading}')
    return text.split(heading, 1)[1].split('\n## ', 1)[0]


def table_labels(text):
    return [line.split('|')[1].strip() for line in text.splitlines() if line.startswith('| ')][1:]


def validate_document(text, spec):
    require(len(text.splitlines()) < 500, 'Evidence document reaches 500 lines')
    require(len(re.findall(r'^# ', text, re.M)) == 1, 'Expected one master title')
    required = table_labels(section(MAIN.read_text(), '## Required behavior and acceptance\n'))
    inherited = table_labels(section(spec, '## Monitoring coverage inherited from the main specification\n'))
    coverage = table_labels(section(text, '## Required outcome coverage\n'))
    labels = [label.split(' — ', 1)[0] for label in coverage]
    require(len(required) == 14 and labels == required, 'Main requirement rows missing or changed')
    require(all(label in inherited for label in required), 'Supervisor coverage differs from main requirements')
    for label in (*DECISIONS, AUTHORITY):
        require(label + ':' in spec and label in text, f'Missing accepted source label: {label}')
    definitions = dict(re.findall(r'^\[([A-Z][A-Z0-9]*)\]:\s+<?([^>\n]+)>?$', text, re.M))
    used = set(re.findall(r'\[([A-Z][A-Z0-9]*)\]', text))
    require(used == set(definitions), f'Unresolved or unused aliases: {used ^ set(definitions)}')
    for alias, path in definitions.items():
        require(Path(path).is_file(), f'Missing source [{alias}]: {path}')
    require('invocation-models-an/record.md' in definitions['I'], 'Wrong invocation-model alias')
    require(definitions['INT'].endswith('/TurnInterruptParams.json'), 'Wrong interrupt alias')
    quotes = ('Claude swaps Jackson\'s goal for something nearby that it can finish and show.', 'In a separate supervisor chat: show interventions and questions', 'Correction: Feasible and best for battery.')
    for quote in quotes:
        require(quote in text and quote in spec + REPORT.read_text(), f'Unmatched reproduced quotation: {quote}')
    require('P1–P4' in text and 'not separately approved fixtures' in text, 'Missing proposed-case limit')
    require('Readiness investigation itself is not blocked by P2' in text, 'Artificial readiness precondition')


def prepare_pointers(index, spec):
    if '- SUPERVISOR-EVIDENCE-MAP.md:' not in index:
        anchor = '- OPEN-PATHS.md:'
        require(index.count(anchor) == 1, 'INDEX anchor is ambiguous')
        index = index.replace(anchor, '- SUPERVISOR-EVIDENCE-MAP.md: document-only requirement/evidence map, missing proof and later-testing conditions; no enforcement or formal-readiness claim.\n' + anchor, 1)
    pointer = f'Document-only evidence map: [SUPERVISOR-EVIDENCE-MAP.md]({TARGET}). It maps existing requirements to known evidence, missing proof and conditions for later testing; it grants no execution or formal-review clearance. Source: [U], “Document preparation — confirmed 2026-11-11” under Settled client answers. ˢʳᶜ\n\n'
    if str(TARGET) not in spec:
        require(spec.count('## Sources\n') == 1, 'SPEC pointer anchor is ambiguous')
        spec = spec.replace('## Sources\n', pointer + '## Sources\n', 1)
    return index, spec


def main():
    if TARGET.exists():
        raise RuntimeError(f'Target already exists (sha256={digest(TARGET.read_bytes())}); read/review rather than overwrite')
    names = ('INDEX.md', 'OPEN-PATHS.md', 'diagram-checks.json')
    before = {name: (ROOT / name).read_bytes() for name in names}
    original_spec = SPEC.read_bytes()
    text, spec = DRAFT.read_text(), original_spec.decode()
    validate_document(text, spec)
    index, new_spec = prepare_pointers(before['INDEX.md'].decode(), spec)
    manifest = json.loads(before['diagram-checks.json'])
    for name, expected in manifest['sha256'].items():
        require(digest((ROOT / name).read_bytes()) == expected, f'Stale manifest fingerprint: {name}')
    after = json.loads(before['diagram-checks.json'])
    after['sha256']['INDEX.md'] = digest(index.encode())
    after['sha256']['OPEN-PATHS.md'] = digest(before['OPEN-PATHS.md'])
    after['documentation_metadata_refresh'] = 'Authorized evidence map saved with INDEX/SPEC thin pointers. INDEX and current unchanged OPEN-PATHS fingerprints refreshed. Drawing sources, graph checks, render status and earlier static PASS unchanged; no runtime or formal-review pass added.'
    check = json.loads(json.dumps(after))
    check['sha256'] = manifest['sha256']
    check['documentation_metadata_refresh'] = manifest['documentation_metadata_refresh']
    require(check == manifest, 'Unexpected drawing/check metadata change')
    require(all((ROOT / name).read_bytes() == content for name, content in before.items()) and SPEC.read_bytes() == original_spec, 'Concurrent target change')
    TARGET.write_text(text)
    (ROOT / 'INDEX.md').write_text(index)
    SPEC.write_text(new_spec)
    (ROOT / 'diagram-checks.json').write_text(json.dumps(after, indent=2) + '\n')
    require(TARGET.read_text() == text and SPEC.read_text() == new_spec, 'Document/pointer readback mismatch')
    require((ROOT / 'INDEX.md').read_text() == index and json.loads((ROOT / 'diagram-checks.json').read_text()) == after, 'Index/manifest readback mismatch')
    require((ROOT / 'OPEN-PATHS.md').read_bytes() == before['OPEN-PATHS.md'], 'OPEN-PATHS changed')
    for name, expected in manifest['sha256'].items():
        if name != 'INDEX.md':
            require(digest((ROOT / name).read_bytes()) == expected, f'Protected drawing/document changed: {name}')
    validate_document(TARGET.read_text(), SPEC.read_text())
    print(json.dumps({'scope': 'Static document save and coverage/source-link checks only; no runtime/formal pass', 'document': str(TARGET), 'sha256': digest(TARGET.read_bytes()), 'lines': len(text.splitlines()), 'requirement_rows': 14, 'accepted_future_evaluations': 3, 'open_paths_unchanged': True}, indent=2))


if __name__ == '__main__':
    main()
