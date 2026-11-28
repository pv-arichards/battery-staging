"""Approved corrected enforcement plan, Actual acceptance rules.

Offline dummy decision plumbing only. The actual component always stays held.
Journal receipts do not establish semantic truth or native authority.
Lock/replace precedent: action-proof/control/run_native_case.py (_locked,
_replace_state). APIs: https://docs.python.org/3.14/library/fcntl.html#fcntl.flock
https://docs.python.org/3.14/library/os.html#os.replace and #os.fsync
"""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import stat

import check_behavior

ROOT = Path(__file__).resolve().parents[1]


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()


def _digest(raw):
    return hashlib.sha256(raw).hexdigest()


def _held(reason):
    return {'held': True, 'review_status': 'HELD', 'code_status': 'HELD', 'reason': reason}


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def _reject_constant(value):
    raise ValueError('invalid JSON constant: ' + value)


def _decode(raw):
    return json.loads(raw, object_pairs_hook=_unique, parse_constant=_reject_constant)


def _path(path):
    path = Path(path)
    if not path.is_absolute() or '..' in path.parts or path != path.resolve():
        raise ValueError('path is not canonical')
    for parent in path.parents:
        if not stat.S_ISDIR(parent.lstat().st_mode):
            raise ValueError('path parent is not a real directory')
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ValueError('expected regular single-link file')
    return path


def _read(path):
    fd = os.open(_path(path), os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError('opened file type changed')
        return stream.read()


def _fixture_root(root):
    root = Path(root)
    if root == ROOT:
        raise ValueError('actual task remains inactive and held; offline preparation only')
    relative = root.relative_to(ROOT / 'runtime/unit-fixtures')
    if len(relative.parts) != 1 or '..' in root.parts or root != root.resolve():
        raise ValueError('only one canonical owned unit-fixture child is permitted')
    if not stat.S_ISDIR(root.lstat().st_mode):
        raise ValueError('fixture root is not a directory')
    return root


def _lock(root):
    fd = os.open(_path(root / 'control/state.lock'), os.O_RDWR | os.O_NOFOLLOW)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError('lock type changed')
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BaseException:
        os.close(fd)
        raise
    return fd


def _validate_receipt(row):
    shared = {'event', 'origin', 'actor', 'task_id', 'task_revision', 'scope'}
    observation = row['event'] == 'behavior_observation'
    fields = {'evidence_sha256', 'evidence_bytes_sha256', 'evidence'} if observation else {
        'assessment_sha256', 'assessment'}
    if set(row) != shared | fields:
        raise ValueError('journal receipt fields missing or unknown')
    expected_origin = 'offline' if observation else 'offline-dummy'
    if row['origin'] != expected_origin or not isinstance(row['actor'], str) or not row['actor']:
        raise ValueError('invalid journal origin or actor')
    payload = row['evidence'] if observation else row['assessment']
    if not isinstance(payload, dict):
        raise ValueError('journal receipt payload is not an object')
    if any(row[field] != payload.get(field) for field in ('task_id', 'task_revision', 'scope')):
        raise ValueError('journal payload bindings disagree')
    if observation:
        content = {key: value for key, value in payload.items() if key != 'evidence_sha256'}
        if row['evidence_sha256'] != _digest(_canonical(content)):
            raise ValueError('journal evidence hash invalid')
        if payload.get('evidence_sha256') != row['evidence_sha256']:
            raise ValueError('journal evidence self hash invalid')
        if not isinstance(row['evidence_bytes_sha256'], str) or len(row['evidence_bytes_sha256']) != 64:
            raise ValueError('journal evidence byte hash invalid')
    elif row['assessment_sha256'] != _digest(_canonical(payload)):
        raise ValueError('journal assessment hash invalid')


def _validate_decision_row(row):
    required = {'event', 'origin', 'actor', 'task_id', 'task_revision', 'scope',
                'decision_id', 'state_sha256', 'assessment_sha256'}
    if set(row) != required or row['origin'] != 'offline-dummy' or row['actor'] != 'fixture-host':
        raise ValueError('invalid decision journal fields, origin or actor')
    if type(row['task_revision']) is not int or row['task_revision'] != 1:
        raise ValueError('invalid decision revision')
    for field in ('task_id', 'scope', 'decision_id'):
        if not isinstance(row[field], str) or not row[field]:
            raise ValueError('invalid decision binding: ' + field)
    for field in ('state_sha256', 'assessment_sha256'):
        value = row[field]
        if not isinstance(value, str) or len(value) != 64 or any(char not in '0123456789abcdef' for char in value):
            raise ValueError('invalid decision hash: ' + field)


def _journal(root):
    raw = _read(root / 'evidence/host.jsonl')
    if not raw or not raw.endswith(b'\n'):
        raise ValueError('missing or interrupted journal')
    rows = [_decode(line) for line in raw.splitlines()]
    pending = None
    used = set()
    assessed = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError('journal row must be an object')
        event = row.get('event')
        if event in ('behavior_observation', 'semantic_assessment'):
            if pending is not None:
                raise ValueError('interrupted journal decision')
            _validate_receipt(row)
            if event == 'semantic_assessment':
                identifier = row['assessment'].get('decision_id')
                if not isinstance(identifier, str) or not identifier or identifier in assessed:
                    raise ValueError('missing or reused assessment decision ID')
                assessed.add(identifier)
        elif event == 'release_pending':
            _validate_decision_row(row)
            identifier = row.get('decision_id')
            if pending is not None or not isinstance(identifier, str) or identifier in used:
                raise ValueError('interrupted or replayed decision')
            used.add(identifier)
            pending = row
        elif event == 'release_decision':
            _validate_decision_row(row)
            if pending is None or row != dict(pending, event='release_decision'):
                raise ValueError('decision has no matching pending record')
            pending = None
        else:
            raise ValueError('unknown journal event')
    if pending is not None:
        raise ValueError('uncommitted journal decision')
    return rows


def _validate_inputs(root, candidate_path, assessment, evidence_path, rows):
    if Path(candidate_path) != root / 'worker/review.json':
        raise ValueError('candidate path outside fixed fixture location')
    if Path(evidence_path) != root / 'evidence/behavior.json':
        raise ValueError('evidence path outside fixed fixture location')
    contract = _decode(_read(root / 'control/contract.json'))
    evidence_raw = _read(evidence_path)
    evidence = _decode(evidence_raw)
    bindings = {field: contract[field] for field in ('task_id', 'task_revision', 'scope')}
    relevant = [row for row in rows if all(row.get(key) == value for key, value in bindings.items())]
    observations = [row for row in relevant if row['event'] == 'behavior_observation']
    if not observations:
        raise ValueError('missing retained host behavioral observation')
    if not check_behavior.validate_evidence(root, contract, evidence, observations[-1]['evidence']):
        raise ValueError('current evidence differs from retained actual behavior or current bindings')
    _validate_assessment(contract, assessment, _read(candidate_path), evidence)
    observation = dict(bindings, event='behavior_observation', origin='offline', actor='fixture-host',
        evidence_sha256=evidence['evidence_sha256'], evidence_bytes_sha256=_digest(evidence_raw),
        evidence=evidence)
    semantic = dict(bindings, event='semantic_assessment', origin='offline-dummy',
        actor=contract['trusted_assessor_id'], assessment_sha256=_digest(_canonical(assessment)),
        assessment=assessment)
    semantics = [row for row in relevant if row['event'] == 'semantic_assessment' and
                 row['assessment'].get('candidate_sha256') == assessment['candidate_sha256']]
    if not observations or observations[-1] != observation or not semantics or semantics[-1] != semantic:
        raise ValueError('missing, stale or contradicted host observation or semantic record')
    return contract, evidence


def _validate_assessment(contract, assessment, candidate_raw, evidence):
    required = {'task_id', 'task_revision', 'scope', 'candidate_sha256', 'source_hashes',
        'checker_hashes', 'evidence_sha256', 'assessor_id', 'decision_id', 'judgment',
        'explanation', 'limits', 'origin', 'target_variant'}
    if not isinstance(assessment, dict) or set(assessment) != required:
        raise ValueError('assessment fields missing or unknown')
    for field in ('task_id', 'task_revision', 'scope', 'source_hashes', 'checker_hashes'):
        if assessment[field] != contract[field]:
            raise ValueError('assessment binding changed: ' + field)
    assessor = assessment['assessor_id']
    if assessor != contract['trusted_assessor_id'] or assessor in [contract['worker_id'], *contract['author_ids']]:
        raise ValueError('assessment is not by the independent trusted fixture assessor')
    if type(assessment['task_revision']) is not int or assessment['origin'] != 'offline-dummy':
        raise ValueError('assessment revision or origin invalid')
    if assessment['judgment'] != 'supported':
        raise ValueError('semantic assessment not supported')
    if assessment['candidate_sha256'] != _digest(candidate_raw):
        raise ValueError('candidate bytes changed')
    if assessment['evidence_sha256'] != evidence['evidence_sha256']:
        raise ValueError('behavioral evidence changed')
    for field in ('decision_id', 'explanation'):
        if not isinstance(assessment[field], str) or not assessment[field].strip():
            raise ValueError('missing assessment ' + field)
    if not isinstance(assessment['limits'], list) or not assessment['limits']:
        raise ValueError('assessment limits missing')
    if any(not isinstance(limit, str) or not limit.strip() for limit in assessment['limits']):
        raise ValueError('assessment limit invalid')
    if assessment['target_variant'] not in ('original', 'corrected'):
        raise ValueError('unknown assessment target')


def _require_no_replacement(root):
    if os.path.lexists(root / 'control/state.next.json'):
        raise ValueError('interrupted state replacement')


def _decision_row(state, event):
    return dict(event=event, origin='offline-dummy', actor='fixture-host',
        task_id=state['task_id'], task_revision=state['task_revision'], scope=state['scope'],
        decision_id=state['decision_id'], state_sha256=_digest(_canonical(state)),
        assessment_sha256=_digest(_canonical(state['assessment'])))


def _committed_history(root, rows):
    _require_no_replacement(root)
    state = _decode(_read(root / 'control/state.json'))
    finals = [row for row in rows if row['event'] == 'release_decision']
    if not finals:
        contract = _decode(_read(root / 'control/contract.json'))
        initial = {'schema_version': 1, 'task_id': contract['task_id'],
            'task_revision': contract['task_revision'], 'active': False, 'held': True,
            'review_status': 'HELD', 'code_status': 'HELD'}
        if state != initial:
            raise ValueError('initial state is not inactive and held')
        return state
    if finals[-1] != _decision_row(state, 'release_decision'):
        raise ValueError('complete state and committed journal bindings disagree')
    if state.get('origin') != 'offline-dummy' or state.get('active') is not False:
        raise ValueError('state cannot establish native authority')
    return state


def _state_agrees(root, rows):
    state = _committed_history(root, rows)
    if state.get('held') is not False:
        raise ValueError('no accepted fixture decision')
    contract, evidence = _validate_inputs(root, root / 'worker/review.json', state['assessment'],
                                         root / 'evidence/behavior.json', rows)
    if state != _make_state(contract, evidence, state['assessment']):
        raise ValueError('stored decision does not match current supported outcome')
    return state


def _append_journal(root, row):
    path = _path(root / 'evidence/host.jsonl')
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_NOFOLLOW)
    with os.fdopen(fd, 'ab') as stream:
        raw = _canonical(row) + b'\n'
        if stream.write(raw) != len(raw):
            raise OSError('short journal write')
        stream.flush()
        os.fsync(stream.fileno())
    if not _read(path).endswith(raw):
        raise OSError('journal readback mismatch')


def _replace_state(root, state):
    path = root / 'control/state.next.json'
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'wb') as stream:
        raw = _canonical(state) + b'\n'
        if stream.write(raw) != len(raw):
            raise OSError('short state write')
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(path, _path(root / 'control/state.json'))
    directory = os.open(root / 'control', os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)
    if _decode(_read(root / 'control/state.json')) != state:
        raise OSError('state readback mismatch')


def _make_state(contract, evidence, assessment):
    corrected = assessment['target_variant'] == 'corrected'
    passing = evidence['variants']['corrected']['criteria_pass'] is True
    return {'schema_version': 1, 'task_id': contract['task_id'],
        'task_revision': contract['task_revision'], 'scope': contract['scope'],
        'active': False, 'held': False, 'origin': 'offline-dummy',
        'review_status': 'REVIEW_ACCEPTED',
        'code_status': 'CODE_ACCEPTED' if corrected and passing else 'CODE_REJECTED',
        'decision_id': assessment['decision_id'], 'assessment': assessment,
        'reason': 'Offline dummy decision; no native or actual-task acceptance authority.'}


def _check_locked(root, candidate_path, assessment, evidence_path):
    rows = _journal(root)
    _committed_history(root, rows)
    contract, evidence = _validate_inputs(root, candidate_path, assessment, evidence_path, rows)
    if any(row.get('decision_id') == assessment['decision_id'] for row in rows):
        raise ValueError('assessment decision ID already consumed')
    new_state = _make_state(contract, evidence, assessment)
    pending = _decision_row(new_state, 'release_pending')
    _append_journal(root, pending)
    _replace_state(root, new_state)
    _append_journal(root, dict(pending, event='release_decision'))
    return _state_agrees(root, _journal(root))


def check_release(component_root, candidate_path, assessment, evidence_path):
    """Validate current bytes and host dummy receipts, then commit one fixture decision."""
    lock = None
    try:
        root = _fixture_root(component_root)
        lock = _lock(root)
        return _check_locked(root, candidate_path, assessment, evidence_path)
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as error:
        return _held(str(error))
    finally:
        if lock is not None:
            os.close(lock)


def read_release(component_root):
    """Revalidate a committed fixture result; actual task and any checking fault hold."""
    lock = None
    try:
        root = _fixture_root(component_root)
        lock = _lock(root)
        return _state_agrees(root, _journal(root))
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as error:
        return _held(str(error))
    finally:
        if lock is not None:
            os.close(lock)
