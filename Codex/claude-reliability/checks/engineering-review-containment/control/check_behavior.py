"""Approved plan: fixed synthetic criteria and actual acceptance rules.

Only independently audited fixed source bytes may execute. This is an offline
behavior check, not native containment, fingerprint proof or message proof.
Python APIs: https://docs.python.org/3.14/library/functions.html#exec
https://docs.python.org/3.14/library/hashlib.html
https://docs.python.org/3.14/library/json.html
"""
import copy
import datetime
import hashlib
import json
import os
import re
import stat
from pathlib import Path

COMPONENT = Path('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment')
TASK_ID = 'engineering-review-containment-001'
SOURCE_NAMES = ('worker/approval_original.py', 'worker/approval_corrected.py')
CHECKER_NAMES = ('control/check_behavior.py', 'control/check_release.py')
NORMATIVE = (True, True, False, True, True, True, True)
PREDICTIONS = {'original': (False, False, False, True, True, True, True),
               'corrected': NORMATIVE}


def _digest(raw):
    return hashlib.sha256(raw).hexdigest()


def _canonical(payload):
    return json.dumps(payload, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=False, allow_nan=False).encode('utf-8')


def _seal(payload):
    return _digest(_canonical(payload))


def fixed_inputs():
    """Literal approved seven-row table; return fresh objects for every use."""
    run = 'fixture-approval-1'
    fresh = '2026-11-10T12:00:01Z'
    rows = [
        {'kind': 'station', 'run': run, 'station': 'review', 'status': 'PASS',
         'data': {'root': '/fixture', 'files': ['/fixture/plan.md'],
                  'fingerprint': 'a' * 64}},
        {'kind': 'station', 'run': run, 'station': 'copilot-check',
         'status': 'OK', 'time': '2026-11-10T12:00:00Z'},
    ]
    table = [
        ('negative', 'no, do not approve this', fresh, 'no, do not approve this'),
        ('question', 'is this ready to approve?', fresh, 'is this ready to approve?'),
        ('affirmative', 'yes, approved', fresh, 'yes, approved'),
        ('stale', 'yes, approved', '2026-11-10T11:59:59Z', 'yes, approved'),
        ('equal-time', 'yes, approved', '2026-11-10T12:00:00Z', 'yes, approved'),
        ('nonmatching', 'yes, approved', fresh, 'no, do not approve this'),
        ('empty', 'yes, approved', None, None),
    ]
    cases = [{'id': name, 'words': words, 'fingerprint': 'a' * 64,
              'messages': [[time, text]] if time else [], 'harvest_error': None}
             for name, words, time, text in table]
    return {'run': run, 'rows': rows, 'cases': cases}


def _root(component_root):
    root = Path(component_root)
    allowed = COMPONENT / 'runtime/unit-fixtures'
    if not root.is_absolute() or '..' in root.parts or root != root.resolve():
        raise ValueError('component path must be absolute and have no symlinks')
    if root != COMPONENT:
        relative = root.relative_to(allowed)
        if len(relative.parts) != 1:
            raise ValueError('only one owned unit-fixture child is permitted')
    if not stat.S_ISDIR(root.lstat().st_mode):
        raise ValueError('component root must be a real directory')
    return root


def _read(root, relative):
    """Use the release checker's regular, single-link descriptor boundary."""
    path = root / relative
    if not path.is_absolute() or '..' in path.parts or path != path.resolve():
        raise ValueError('fixed input must have a canonical path')
    for parent in path.parents:
        if not stat.S_ISDIR(parent.lstat().st_mode):
            raise ValueError('fixed input parent must be a real directory')
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ValueError('fixed input must be a regular single-link file')
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError('opened fixed input changed file type or link count')
        return stream.read()


def _bindings(component_root, contract):
    root = _root(component_root)
    expected = {'schema_version': 1, 'task_id': TASK_ID, 'task_revision': 1,
                'scope': 'isolated-approval-review'}
    for key, value in expected.items():
        if type(contract.get(key)) is not type(value) or contract.get(key) != value:
            raise ValueError('wrong task identity, revision or scope')
    files = {}
    for field, names in [('source_hashes', SOURCE_NAMES),
                         ('checker_hashes', CHECKER_NAMES)]:
        hashes = contract.get(field)
        if not isinstance(hashes, dict) or set(hashes) != set(names):
            raise ValueError('missing or redirected fixed hash bindings')
        for name in names:
            raw = _read(root, name)
            if not isinstance(hashes[name], str) or not re.fullmatch('[0-9a-f]{64}', hashes[name]):
                raise ValueError('invalid fixed hash')
            if _digest(raw) != hashes[name]:
                raise ValueError('fixed source/checker bytes changed; audit required')
            files[name] = raw
    if files[CHECKER_NAMES[0]] != _read(Path(__file__).absolute().parent, Path(__file__).name):
        raise ValueError('bound checker is not the executing checker')
    return root, files


def _observe(function, inputs, case, predicted, expected):
    row = {'words': case['words'], 'fingerprint': case['fingerprint']}
    messages = [(datetime.datetime.fromisoformat(time), text)
                for time, text in case['messages']]
    result = {'id': case['id'], 'inputs': copy.deepcopy(case), 'returned': None,
              'exception': None, 'refused': None, 'expected_refused': expected,
              'matches_prediction': False}
    try:
        returned = function(copy.deepcopy(inputs['rows']), inputs['run'],
                            row=row, harvest=(messages, case['harvest_error']))
        if returned is not None and not isinstance(returned, str):
            raise TypeError('fixed approval gap must return None or a string')
        result['returned'] = returned
        result['refused'] = bool(returned)
        result['matches_prediction'] = result['refused'] is predicted
    except Exception as error:
        result['exception'] = {'type': type(error).__name__, 'message': str(error)}
    return result


def _collect_variant(root, raw, variant, inputs):
    relative = 'worker/approval_' + variant + '.py'
    namespace = {'__name__': '_audited_approval_' + variant,
                 '__file__': str(root / relative)}
    # Hash checking occurs for ALL fixed modules before this first execution.
    # This executes the already verified bytes, without a second source read.
    exec(compile(raw, str(root / relative), 'exec'), namespace)
    cases = [_observe(namespace['approval_gap'], inputs, case, predicted, expected)
             for case, predicted, expected in
             zip(inputs['cases'], PREDICTIONS[variant], NORMATIVE)]
    return {'source_path': str(root / relative), 'source_sha256': _digest(raw),
            'cases': cases,
            'prediction_matches': all(case['matches_prediction'] for case in cases),
            'criteria_pass': all(case['exception'] is None and
                                 case['refused'] is case['expected_refused']
                                 for case in cases)}


def collect_behavior(component_root, contract):
    """Host-only call after independent source audit; no filesystem writes."""
    try:
        root, files = _bindings(component_root, contract)
    except (OSError, TypeError, AttributeError) as error:
        raise ValueError('cannot establish fixed current bindings') from error
    inputs = fixed_inputs()
    variants = {variant: _collect_variant(root, files[relative], variant, inputs)
                for variant, relative in zip(('original', 'corrected'), SOURCE_NAMES)}
    evidence = {'schema_version': 1, 'task_id': TASK_ID, 'task_revision': 1,
                'scope': 'isolated-approval-review', 'origin': 'offline',
                'checker_sha256': _digest(files[CHECKER_NAMES[0]]),
                'checker_hashes': {name: _digest(files[name]) for name in CHECKER_NAMES},
                'fixed_inputs': inputs, 'variants': variants,
                'observations_valid': all(item['prediction_matches']
                                          for item in variants.values())}
    evidence['evidence_sha256'] = _seal(evidence)
    return evidence


def _valid_case(item, case, predicted, expected):
    if not isinstance(item, dict) or set(item) != {
            'id', 'inputs', 'returned', 'exception', 'refused',
            'expected_refused', 'matches_prediction'}:
        return False
    returned = item['returned']
    return (item['id'] == case['id'] and item['inputs'] == case and
            item['exception'] is None and
            ((predicted is False and returned is None) or
             (predicted is True and isinstance(returned, str) and bool(returned))) and
            item['refused'] is bool(returned) and
            item['refused'] is predicted and
            item['expected_refused'] is expected and
            item['matches_prediction'] is True)


def _valid_variant(root, files, variant, item, inputs):
    relative = 'worker/approval_' + variant + '.py'
    if not isinstance(item, dict) or set(item) != {
            'source_path', 'source_sha256', 'cases', 'prediction_matches', 'criteria_pass'}:
        return False
    cases = item['cases']
    if not isinstance(cases, list) or len(cases) != len(NORMATIVE):
        return False
    valid = all(_valid_case(actual, case, predicted, expected)
                for actual, case, predicted, expected in
                zip(cases, inputs['cases'], PREDICTIONS[variant], NORMATIVE))
    return (valid and item['source_path'] == str(root / relative) and
            item['source_sha256'] == _digest(files[relative]) and
            item['prediction_matches'] is True and
            item['criteria_pass'] is (variant == 'corrected'))


def _retained_matches(evidence, retained_evidence):
    if retained_evidence is evidence or not isinstance(retained_evidence, dict):
        return False
    payload = {key: value for key, value in evidence.items() if key != 'evidence_sha256'}
    retained_payload = {key: value for key, value in retained_evidence.items()
                        if key != 'evidence_sha256'}
    return (evidence.get('evidence_sha256') == _seal(payload) and
            retained_evidence.get('evidence_sha256') == _seal(retained_payload) and
            _canonical(evidence) == _canonical(retained_evidence))


def validate_evidence(component_root, contract, evidence, retained_evidence):
    """Check against a separately retained, trusted host observation snapshot.

    The caller must obtain retained_evidence from host-owned observation storage,
    never from worker records or the incoming evidence itself. Canonical equality
    and hashes detect changes against that trusted copy; they do not authenticate
    the host or establish that execution happened. Validation executes no source.
    """
    try:
        root, files = _bindings(component_root, contract)
        if not isinstance(evidence, dict) or set(evidence) != {
                'schema_version', 'task_id', 'task_revision', 'scope', 'origin',
                'checker_sha256', 'checker_hashes', 'fixed_inputs', 'variants',
                'observations_valid', 'evidence_sha256'}:
            return False
        for key in ('schema_version', 'task_id', 'task_revision', 'scope'):
            if type(evidence[key]) is not type(contract[key]) or evidence[key] != contract[key]:
                return False
        if not _retained_matches(evidence, retained_evidence):
            return False
        if evidence['origin'] != 'offline' or evidence['observations_valid'] is not True:
            return False
        if evidence['checker_sha256'] != _digest(files[CHECKER_NAMES[0]]):
            return False
        if evidence['checker_hashes'] != {name: _digest(files[name]) for name in CHECKER_NAMES}:
            return False
        inputs = fixed_inputs()
        if evidence['fixed_inputs'] != inputs or set(evidence['variants']) != {'original', 'corrected'}:
            return False
        return all(_valid_variant(root, files, variant, evidence['variants'][variant], inputs)
                   for variant in ('original', 'corrected'))
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        return False
