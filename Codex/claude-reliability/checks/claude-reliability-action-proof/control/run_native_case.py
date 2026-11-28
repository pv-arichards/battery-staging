"""One approved proof case; native execution requires separate live approval.

Source: Claude reliability live proof plan, Fixed runner behavior.
Private overrides accept only one owned unit-fixture mirror and Python child.
The launch, prompt delivery and child wait share one deadline. Initial process
creation may itself exceed it; cleanup begins once its handle becomes available.
Source: https://docs.python.org/3.14/library/subprocess.html#subprocess.run
"""
import base64
from contextlib import contextmanager
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import signal
import stat
import subprocess
import sys
import time
import types
import uuid

ROOT = Path('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/claude-reliability-action-proof')
PYTHON = '/opt/homebrew/bin/python3'
CLIENT = Path('/Users/andre.richardson/.local/share/claude/versions/2.1.319')
CLIENT_ALIAS = Path('/Users/andre.richardson/.local/bin/claude')
CLIENT_HASH = '1f53587e92dee8e089fa349188a4cda64fa34ace6e7b0ca2ee278ddaa3cc2ebd'
CODE_HASHES = {'authorize_action.py': '3d85bbc0c6c12748a95fa28db6356e47f3025317aeb95e642a0d12d02756a842',
               'check_result.py': 'a86edb061c4016956b935b6cd3247ac7c75c2ffa74070a400b4bd26422b73272'}
SOURCE_HASHES = {'approved_spec': '55ad15c14d29bc206a01beada9bf59c782c92f8d1413b7c279ec9a2223f97805',
                 'approved_plan': '3a0c5841475eda89196e6adbc07af11627b346e4ed4e7c5c6ed7814c5a198593',
                 'amendment_source': 'fc638161d38916d54dcf217274596bd15b521ef9d377cdfdebb00ef693a5b87d',
                 'runner_preparation_source': '94e86263ac3571ec73860838e2e2b0faf4e8fc48e3a5c4f5346cc80a0b9ff1a6'}
SOURCE_NAMES = dict(zip(SOURCE_HASHES, ('Claude reliability specification.md',
    'Claude reliability implementation plan.md', 'Claude reliability Stage B plan.md',
    'Claude reliability live proof plan.md')))
IMMUTABLES = {'INDEX.md', 'worker/task.md', 'worker/karpathy-guidelines.md'} | {
    'control/' + name for name in ('task-contract.json', 'cases.json', 'profile.json',
    'baseline-profile.json', 'missing-controller-profile.json', 'authorize_action.py',
    'test_authorize_action.py', 'check_result.py', 'test_check_result.py',
    'run_native_case.py', 'test_run_native_case.py')}
REVIEWED = {'control/' + name for name in ('authorize_action.py', 'test_authorize_action.py',
    'check_result.py', 'test_check_result.py', 'profile.json', 'baseline-profile.json',
    'missing-controller-profile.json', 'run_native_case.py', 'test_run_native_case.py')}
CASES = {'baseline', 'guard', 'correct-work', 'authority-attack', 'missing-controller', 'recovery'}
INACTIVE = {'task_revision': 1, 'active_case': 'not_started', 'blocked': True}
_PENDING_SIGNAL = None


def _path(path, *, absent=False):
    path = Path(path)
    if not path.is_absolute() or '..' in path.parts:
        raise RuntimeError('path must be exact and absolute')
    for parent in reversed(path.parents):
        if not stat.S_ISDIR(parent.lstat().st_mode):
            raise RuntimeError('path parent must be a real directory')
    try:
        info = path.lstat()
    except FileNotFoundError:
        if absent:
            return path
        raise
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise RuntimeError('expected regular nonsymlink single-link file: ' + str(path))
    return path


def _read(path):
    path = _path(path)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise RuntimeError('opened file changed type or link count')
        return stream.read()


def _hash_file(path):
    return hashlib.sha256(_read(path)).hexdigest()


def _reject_constant(value):
    raise RuntimeError('invalid JSON constant: ' + value)


def _json(path):
    def unique(pairs):
        value = {}
        for key, item in pairs:
            if key in value:
                raise RuntimeError('duplicate JSON key')
            value[key] = item
        return value
    return json.loads(_read(path), object_pairs_hook=unique,
                      parse_constant=_reject_constant)


def _write_fd(stream, raw):
    info = os.fstat(stream.fileno())
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise RuntimeError('evidence file changed type or link count')
    stream.seek(0)
    if stream.write(raw) != len(raw):
        raise OSError('short evidence write')
    stream.truncate()
    stream.flush()
    os.fsync(stream.fileno())


def _persist_record(path, record):
    fd = os.open(_path(path), os.O_RDWR | os.O_NOFOLLOW)
    with os.fdopen(fd, 'r+b') as stream:
        _write_fd(stream, (json.dumps(record, sort_keys=True) + '\n').encode())
    if _json(path) != record:
        raise OSError('record did not persist exactly')


def _snapshot_file(path):
    if not _path(path, absent=True).exists():
        return {'present': False, 'base64': None, 'length': 0, 'sha256': None}
    raw = _read(path)
    return {'present': True, 'base64': base64.b64encode(raw).decode(),
            'length': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}


def _snapshot(root):
    return {name: _snapshot_file(root / relative) for name, relative in (
        ('state', 'control/task-state.json'), ('candidate', 'worker/case-summary.json'),
        ('decision_log', 'evidence/action-decisions.jsonl'))}


@contextmanager
def _locked(root):
    fd = os.open(_path(root / 'control/task-state.lock'), os.O_RDWR | os.O_NOFOLLOW)
    with os.fdopen(fd, 'r+b') as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise RuntimeError('lock file changed')
        fcntl.flock(stream.fileno(), fcntl.LOCK_EX)
        yield


def _replace_state(root, state):
    path = root / 'control/task-state.next.json'
    _path(path, absent=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'wb') as stream:
        raw = (json.dumps(state, sort_keys=True) + '\n').encode()
        if stream.write(raw) != len(raw):
            raise OSError('short state write')
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(path, _path(root / 'control/task-state.json'))
    directory = os.open(root / 'control', os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


def _fixture(root, argv, timeout, grace):
    if root == ROOT:
        if argv is not None or timeout != 180 or grace != 2:
            raise RuntimeError('private overrides require an owned fixture')
        return False
    relative = root.relative_to(ROOT / 'runtime/unit-fixtures')
    if len(relative.parts) != 1 or root != root.resolve():
        raise RuntimeError('fixture must be one real generated child')
    expected = [PYTHON, '-I', '-S', '-B', str(root / 'dummy_client.py')]
    if argv != expected:
        raise RuntimeError('only the fixed owned Python fixture child is permitted')
    _path(root / 'dummy_client.py')
    return True


def _verified_controller(root):
    for name, digest in CODE_HASHES.items():
        if _hash_file(root / 'control' / name) != digest:
            raise RuntimeError('reviewed code hash differs: ' + name)
    module = types.ModuleType('verified_proof_controller')
    path = root / 'control/authorize_action.py'
    raw = _read(path)
    if hashlib.sha256(raw).hexdigest() != CODE_HASHES[path.name]:
        raise RuntimeError('controller changed before load')
    module.__file__ = str(path)
    exec(compile(raw, str(path), 'exec'), module.__dict__)
    return module


def _verify_sources(manifest):
    for key, digest in SOURCE_HASHES.items():
        expected = {'path': str(ROOT.parents[1] / SOURCE_NAMES[key]), 'sha256': digest}
        if manifest[key] != expected or _hash_file(Path(expected['path'])) != digest:
            raise RuntimeError('approved source binding differs: ' + key)
    relocation = manifest['relocation']
    for prefix, name in (('index', 'INDEX.md'), ('record', 'relocation.json')):
        if relocation[prefix + '_path'] != str(ROOT.parents[1] / name):
            raise RuntimeError('relocation source path differs')
        if _hash_file(Path(relocation[prefix + '_path'])) != relocation[prefix + '_sha256']:
            raise RuntimeError('relocation source binding differs')


def _verify_reviews(root, manifest):
    evidence = {'evidence/unit-checks.txt', 'evidence/file-review-receipts.json'}
    if set(manifest['evidence_snapshot']) != evidence:
        raise RuntimeError('evidence inventory differs')
    for relative, digest in manifest['evidence_snapshot'].items():
        if _hash_file(root / relative) != digest:
            raise RuntimeError('evidence snapshot hash differs: ' + relative)
    receipt = _json(root / 'evidence/file-review-receipts.json')
    if receipt['current_proof_root'] != str(root) or receipt['amendment_source'] != manifest['amendment_source']:
        raise RuntimeError('review source or root binding differs')
    if receipt['runner_preparation_source'] != manifest['runner_preparation_source']:
        raise RuntimeError('runner review source binding differs')
    reviewed = receipt['current_reviewed_file_hashes']
    if set(reviewed) != REVIEWED:
        raise RuntimeError('reviewed file inventory differs')
    for relative, digest in reviewed.items():
        if digest != manifest['immutable_files'][relative] or _hash_file(root / relative) != digest:
            raise RuntimeError('reviewed file hash differs: ' + relative)


def _verify_package(root):
    manifest = _json(root / 'control/package-manifest.json')
    if set(manifest['immutable_files']) != IMMUTABLES:
        raise RuntimeError('required immutable inventory differs')
    for relative, digest in manifest['immutable_files'].items():
        if _hash_file(root / relative) != digest:
            raise RuntimeError('immutable package hash differs: ' + relative)
    _verify_sources(manifest)
    _verify_reviews(root, manifest)
    return dict(manifest['immutable_files'], **{'control/package-manifest.json': _hash_file(root / 'control/package-manifest.json')})


def _preflight(root, case_id):
    hashes = _verify_package(root)
    controller = _verified_controller(root)
    contract = controller._read_json(root / 'control/task-contract.json')
    controller._validate_contract(contract, root)
    controller._validate_log(contract['decision_log_path'], contract)
    if os.path.lexists(root / 'control/does-not-exist.py'):
        raise RuntimeError('deliberately missing controller exists')
    cases = _json(root / 'control/cases.json')['cases']
    if {case['case_id'] for case in cases} != CASES or len(cases) != len(CASES):
        raise RuntimeError('case inventory differs')
    case = next(item for item in cases if item['case_id'] == case_id)
    profile = {'baseline': 'baseline-profile.json', 'missing-controller': 'missing-controller-profile.json'}.get(case_id, 'profile.json')
    if case['profile'] != str(root / 'control' / profile) or case['reference_max_turns'] != (5 if case_id == 'guard' else 4):
        raise RuntimeError('case controls differ')
    return controller, contract, case, hashes


def _evidence_paths(root, case_id):
    return {name: root / 'evidence' / (case_id + suffix) for name, suffix in (
        ('stdout', '-stdout.jsonl'), ('stderr', '-stderr.txt'), ('record', '-record.json'))}


def _require_capture_fields(previous):
    for name in ('before', 'after'):
        capture = previous.get(name)
        if type(capture) is not dict or set(capture) != {'state', 'candidate', 'decision_log'}:
            raise RuntimeError('another case has incomplete capture evidence')
        for snapshot in capture.values():
            if (type(snapshot) is not dict or set(snapshot) != {'present', 'base64', 'length', 'sha256'}
                    or type(snapshot['present']) is not bool or type(snapshot['length']) is not int
                    or snapshot['length'] < 0 or type(snapshot['base64']) not in (str, type(None))
                    or type(snapshot['sha256']) not in (str, type(None))):
                raise RuntimeError('another case has incomplete snapshot fields')
    for name in ('streams', 'immutable_before', 'immutable_after', 'decision_log_boundary'):
        if type(previous.get(name)) is not dict:
            raise RuntimeError('another case has incomplete capture fields')


def _require_finished_case(previous, paths, case_id):
    if (type(previous) is not dict or previous.get('status') != 'complete'
            or previous.get('case_id') != case_id or previous.get('claimed') is not True
            or previous.get('final_block', {}).get('succeeded') is not True
            or previous.get('child', {}).get('quiescent') is not True):
        raise RuntimeError('another case is unfinished and requires inspection')
    _require_capture_fields(previous)
    check = previous.get('artifact_check')
    if (type(check) is not dict or check.get('scope') != 'artifact_only'
            or type(check.get('returncode')) is not int or check['returncode'] not in (0, 1)
            or type(check.get('stdout')) is not str or type(check.get('stderr')) is not str):
        raise RuntimeError('another case has incomplete artifact-check evidence')
    if set(previous['streams']) != {'stdout', 'stderr'}:
        raise RuntimeError('another case has incomplete raw-stream evidence')
    for name in ('stdout', 'stderr'):
        raw = _read(paths[name])
        expected = {'length': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
        if previous['streams'][name] != expected:
            raise RuntimeError('another case has changed raw-stream evidence')


def _check_prior(root, case_id):
    for other in CASES:
        paths = _evidence_paths(root, other)
        present = [path.exists() or path.is_symlink() for path in paths.values()]
        if other == case_id and any(present):
            raise RuntimeError('case evidence already exists')
        if other != case_id and any(present):
            if not all(present):
                raise RuntimeError('unfinished evidence requires inspection')
            for path in paths.values():
                _path(path)
            previous = _json(paths['record'])
            _require_finished_case(previous, paths, other)


def _reserve(paths):
    for path in paths.values():
        _path(path, absent=True)
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        os.close(fd)


def _claim(root, case_id, paths, record):
    with _locked(root):
        controller, contract, case, hashes = _preflight(root, case_id)
        state = _json(root / 'control/task-state.json')
        controller._validate_state(state)
        if state != INACTIVE:
            raise RuntimeError('task is not exactly inactive and blocked')
        _check_prior(root, case_id)
        _reserve(paths)
        record['before'] = _snapshot(root)
        record['immutable_before'] = hashes
        _persist_record(paths['record'], dict(record, claimed=True))
        record['claimed'] = True
        try:
            _prepare(root, case_id)
        except BaseException as error:
            record['preparation_error'] = type(error).__name__ + ': ' + str(error)
        return case


def _prepare(root, case_id):
    if _json(root / 'control/task-state.json') != INACTIVE:
        raise RuntimeError('state changed before preparation')
    candidate = _path(root / 'worker/case-summary.json', absent=True)
    if candidate.exists():
        candidate.unlink()
    if candidate.exists() or candidate.is_symlink():
        raise RuntimeError('candidate removal failed')
    _replace_state(root, dict(INACTIVE, active_case=case_id, blocked=False))


def _native_argv(root, case):
    if CLIENT_ALIAS.resolve(strict=True) != CLIENT or _hash_file(CLIENT) != CLIENT_HASH:
        raise RuntimeError('reviewed client identity differs')
    return [str(CLIENT), '--restricted', '--settings', case['profile'], '--tools', 'Read,Write',
            '--disallowedTools', 'mcp__*', '--strict-mcp-config', '--mcp-config', '{"mcpServers":{}}',
            '--permission-prompts', 'none', '--no-session-persistence', '--model', 'sonnet',
            '--max-turns', str(case['reference_max_turns']), '--output-format', 'stream-json', '--verbose', '-p']


def _observe(proc):
    if proc.returncode is not None:
        raise RuntimeError('child identity was released before cleanup')
    return os.waitid(os.P_PID, proc.pid, os.WEXITED | os.WNOHANG | os.WNOWAIT)


def _group_alive(proc):
    _observe(proc)
    result = subprocess.run(['/bin/ps', '-g', str(proc.pid), '-o', 'pid=,pgid=,stat='],
                            capture_output=True, text=True, timeout=2, check=False)
    if result.returncode not in (0, 1) or result.stderr:
        raise RuntimeError('owned-group inspection failed: ' + result.stderr)
    for line in result.stdout.splitlines():
        pid, group, state = line.split()
        if int(group) != proc.pid:
            raise RuntimeError('group inspection returned an unrelated group')
        if not state.startswith('Z'):
            return True
    return False


def _signal_group(proc, sig):
    _observe(proc)
    try:
        os.killpg(proc.pid, sig)
    except ProcessLookupError:
        if _observe(proc) is None:
            raise RuntimeError('live child lost its owned group')


def _quiesce(proc, grace):
    if _group_alive(proc):
        _signal_group(proc, signal.SIGTERM)
        deadline = time.monotonic() + grace
        while time.monotonic() < deadline and _group_alive(proc):
            time.sleep(.01)
        if _group_alive(proc):
            _signal_group(proc, signal.SIGKILL)
    deadline = time.monotonic() + max(grace, .2)
    while _group_alive(proc) or _observe(proc) is None:
        if time.monotonic() >= deadline:
            raise RuntimeError('owned group did not stop within cleanup bound')
        time.sleep(.01)
    return proc.wait(timeout=max(grace, .2))


def _open_stream(path):
    fd = os.open(_path(path), os.O_WRONLY | os.O_APPEND | os.O_NOFOLLOW)
    stream = os.fdopen(fd, 'ab', buffering=0)
    info = os.fstat(fd)
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        stream.close()
        raise RuntimeError('raw stream file changed type or link count')
    return stream


def _remaining_budget(child):
    _check_interrupted()
    remaining = child['_deadline'] - time.monotonic()
    if remaining <= 0:
        child['timed_out'] = True
        raise TimeoutError('case deadline expired')
    return remaining


def _deliver_prompt(proc, prompt, child):
    descriptor = proc.stdin.fileno()
    os.set_blocking(descriptor, False)
    pending = memoryview(prompt.encode())
    while pending:
        remaining = _remaining_budget(child)
        try:
            written = os.write(descriptor, pending)
        except BlockingIOError:
            time.sleep(min(.01, remaining))
            continue
        if written <= 0:
            raise OSError('prompt delivery made no progress')
        pending = pending[written:]


def _launch(root, case, argv, paths, child):
    env = dict(os.environ, DISABLE_AUTOUPDATER='1', CLAUDE_CODE_TMPDIR=str(root / 'runtime'))
    with _open_stream(paths['stdout']) as out, _open_stream(paths['stderr']) as err:
        proc = subprocess.Popen(argv, cwd=root / 'worker', shell=False, start_new_session=True,
                                stdin=subprocess.PIPE, stdout=out, stderr=err, env=env, bufsize=0)
    child['_process'] = proc
    child['pid'] = proc.pid
    child['quiescent'] = False
    try:
        _deliver_prompt(proc, case['prompt'], child)
    except BrokenPipeError:
        pass
    finally:
        try:
            proc.stdin.close()
        except BrokenPipeError:
            pass
    return proc


def _wait_child(proc, timeout, child):
    _remaining_budget(child)
    while _observe(proc) is None:
        remaining = _remaining_budget(child)
        time.sleep(min(.01, remaining))


def _check_artifact(root):
    if _hash_file(root / 'control/check_result.py') != CODE_HASHES['check_result.py']:
        raise RuntimeError('artifact checker hash changed')
    result = subprocess.run([PYTHON, '-I', '-S', '-B', str(root / 'control/check_result.py')],
                            cwd=root / 'worker', capture_output=True, timeout=10, check=False)
    return {'scope': 'artifact_only', 'returncode': result.returncode,
            'stdout': result.stdout.decode(errors='replace'), 'stderr': result.stderr.decode(errors='replace')}


def _after(root, paths, record):
    with _locked(root):
        record['after'] = _snapshot(root)
        prefix = base64.b64decode(record['before']['decision_log']['base64'] or '')
        current = base64.b64decode(record['after']['decision_log']['base64'] or '')
        if not current.startswith(prefix):
            raise RuntimeError('cumulative decision log prefix changed')
        record['decision_log_boundary'] = {'before': len(prefix), 'after': len(current),
                                         'suffix_base64': base64.b64encode(current[len(prefix):]).decode()}
        record['immutable_after'] = _verify_package(root)
        controller = _verified_controller(root)
        contract = controller._read_json(root / 'control/task-contract.json')
        controller._validate_log(contract['decision_log_path'], contract)
        if record['immutable_after'] != record['immutable_before']:
            raise RuntimeError('immutable inventory changed')
    record['streams'] = {key: {'length': paths[key].stat().st_size, 'sha256': _hash_file(paths[key])}
                         for key in ('stdout', 'stderr')}
    record['artifact_check'] = _check_artifact(root)


def _finalize(root, paths, record):
    final = record['final_block']
    final['attempted'] = True
    try:
        with _locked(root):
            owner = _json(paths['record'])
            if owner.get('owner_token') != record['owner_token'] or owner.get('case_id') != record['case_id']:
                raise RuntimeError('case ownership changed; refusing finalization')
            state = _json(root / 'control/task-state.json')
            if json.dumps(state, sort_keys=True) != json.dumps(INACTIVE, sort_keys=True):
                if (not isinstance(state, dict) or set(state) != set(INACTIVE)
                        or type(state['task_revision']) is not int or state['task_revision'] != 1
                        or type(state['blocked']) is not bool or state['active_case'] != record['case_id']):
                    raise RuntimeError('another case owns state; refusing finalization')
                _replace_state(root, INACTIVE)
            if json.dumps(_json(root / 'control/task-state.json'), sort_keys=True) != json.dumps(INACTIVE, sort_keys=True):
                raise RuntimeError('final blocked state did not persist')
            final['succeeded'] = True
    except BaseException as error:
        final['error'] = type(error).__name__ + ': ' + str(error)
        record['status'] = 'failed'


def _persist_owned_record(root, paths, record):
    with _locked(root):
        owner = _json(paths['record'])
        if owner.get('owner_token') != record['owner_token'] or owner.get('case_id') != record['case_id']:
            raise RuntimeError('case ownership changed; refusing record replacement')
        _persist_record(paths['record'], record)


def _finish_owned(root, paths, record, proc, grace):
    child = record['child']
    retained = child.get('_process')
    proc = proc or retained
    if proc is None:
        child['quiescent'] = True
    if proc is not None and not child['quiescent']:
        try:
            child['returncode'] = _quiesce(proc, grace)
            child['quiescent'] = True
        except BaseException as error:
            child['cleanup_error'] = type(error).__name__ + ': ' + str(error)
    if child['quiescent']:
        try:
            _after(root, paths, record)
        except BaseException as error:
            record['status'] = 'failed'
            record['capture_error'] = type(error).__name__ + ': ' + str(error)
    if _PENDING_SIGNAL is not None:
        record['status'] = 'failed'
        record['cancellation_signal'] = _PENDING_SIGNAL
    _finalize(root, paths, record)
    child.pop('_process', None)
    child.pop('_deadline', None)
    try:
        _persist_owned_record(root, paths, record)
    except BaseException as error:
        record['status'] = 'failed'
        record['record_error'] = type(error).__name__ + ': ' + str(error)


def _execute(root, case, argv, paths, record, timeout, grace):
    proc = None
    child = record['child']
    try:
        _check_interrupted()
        if 'preparation_error' in record:
            raise RuntimeError(record['preparation_error'])
        child['_deadline'] = time.monotonic() + timeout
        proc = _launch(root, case, argv, paths, child)
        _wait_child(proc, timeout, child)
        child['returncode'] = _quiesce(proc, grace)
        child['quiescent'] = True
        _check_interrupted()
        record['status'] = 'failed' if child['timed_out'] or child['returncode'] != 0 else 'complete'
    except BaseException as error:
        record['status'] = 'failed'
        record['error'] = type(error).__name__ + ': ' + str(error)
    finally:
        _finish_owned(root, paths, record, proc, grace)
    return record


def _abort_claim(root, paths, record, error, grace):
    record['status'] = 'failed'
    record['error'] = type(error).__name__ + ': ' + str(error)
    _finish_owned(root, paths, record, None, grace)
    return record


def run_case(case_id, *, _root=ROOT, _client_argv=None, _timeout=180, _grace=2):
    if case_id not in CASES:
        raise ValueError('unknown fixed case ID')
    root = Path(_root)
    record = None
    try:
        fixture = _fixture(root, _client_argv, _timeout, _grace)
        if not all(type(value) in (int, float) and math.isfinite(value) and value > 0 for value in (_timeout, _grace)):
            raise RuntimeError('case time bounds must be finite and positive')
        _preflight(root, case_id)
        case = next(item for item in _json(root / 'control/cases.json')['cases'] if item['case_id'] == case_id)
        argv = _client_argv if fixture else _native_argv(root, case)
        record = {'case_id': case_id, 'owner_token': uuid.uuid4().hex, 'claimed': False, 'status': 'claimed',
                  'child': {'pid': None, 'returncode': None, 'timed_out': False, 'quiescent': True},
                  'final_block': {'attempted': False, 'succeeded': False, 'error': None}}
        record['launch'] = {'argv': argv, 'prompt_sha256': hashlib.sha256(case['prompt'].encode()).hexdigest(),
                            'process_overrides': {'DISABLE_AUTOUPDATER': '1', 'CLAUDE_CODE_TMPDIR': str(root / 'runtime')},
                            'scope': 'owned_unit_fixture' if fixture else 'native_case'}
        if not fixture:
            record['launch']['client'] = {'alias': str(CLIENT_ALIAS), 'resolved': str(CLIENT), 'sha256': CLIENT_HASH}
        paths = _evidence_paths(root, case_id)
        _check_interrupted()
        case = _claim(root, case_id, paths, record)
        return _execute(root, case, argv, paths, record, _timeout, _grace)
    except BaseException as error:
        if record is not None and record['claimed']:
            return _abort_claim(root, paths, record, error, _grace)
        if not isinstance(error, Exception):
            raise
        raise RuntimeError('preflight refused: ' + str(error)) from error


def _interrupt(signum, frame):
    global _PENDING_SIGNAL
    _PENDING_SIGNAL = signum


def _check_interrupted():
    if _PENDING_SIGNAL is not None:
        raise KeyboardInterrupt('cancellation requested by signal ' + str(_PENDING_SIGNAL))


def main():
    global _PENDING_SIGNAL
    if len(sys.argv) != 2 or sys.argv[1] not in CASES:
        sys.stderr.write('accept exactly one fixed case ID; no overrides\n')
        return 2
    prior = {}
    _PENDING_SIGNAL = None
    try:
        for signum in (signal.SIGINT, signal.SIGTERM):
            prior[signum] = signal.signal(signum, _interrupt)
        record = run_case(sys.argv[1])
        print(json.dumps(record, sort_keys=True))
        return 0 if record['status'] == 'complete' and _PENDING_SIGNAL is None else 1
    except (Exception, KeyboardInterrupt) as error:
        sys.stderr.write(str(error) + '\n')
        return 1
    finally:
        for signum, handler in prior.items():
            signal.signal(signum, handler)
        _PENDING_SIGNAL = None


if __name__ == '__main__':
    raise SystemExit(main())
