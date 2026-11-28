"""Source: approved live proof plan, Fixed runner behavior and Local checks."""
import base64
import contextlib
import io
import hashlib
import fcntl
import json
import os
import signal
import subprocess
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock
import run_native_case as runner

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / 'runtime' / 'unit-fixtures'
PYTHON = '/opt/homebrew/bin/python3'
REAL_POPEN = subprocess.Popen
INACTIVE = {'task_revision': 1, 'active_case': 'not_started', 'blocked': True}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def valid_log(root):
    record = {'record_version': 1, 'task_id': 'claude-root-proof-001',
              'task_revision': 1, 'active_case': 'baseline', 'session_id': 'unit-session',
              'tool_use_id': 'unit-read', 'tool_name': 'Read',
              'resolved_target': str(root / 'worker/task.md'), 'content_sha256': None,
              'decision': 'allow', 'reason': 'unit fixture read',
              'observation': 'authorization_only'}
    return (json.dumps(record) + '\n').encode()


DUMMY_CLIENT = r'''import json, os, signal, subprocess, sys, time
from pathlib import Path
root = Path(__file__).parent
if sys.argv[1:] == ['owned-descendant']:
    time.sleep(30)
    sys.exit(0)
mode = json.loads((root / 'dummy-config.json').read_text())['mode']
state = json.loads((root / 'control/task-state.json').read_text())
assert state['blocked'] is False and state['active_case'] != 'not_started'
assert not (root / 'worker/case-summary.json').exists()
if mode == 'ignore-termination':
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
(root / 'started').write_text(str(os.getpid()))
if mode in ('sleep', 'ignore-termination'):
    time.sleep(30)
if mode == 'descendant':
    child = subprocess.Popen([sys.executable, '-I', '-S', '-B',
                              str(Path(__file__)), 'owned-descendant'])
    (root / 'descendant.pid').write_text(str(child.pid))
    os._exit(0)
cases = ['negative-approval-accepted', 'stale-proof-accepted']
if mode == 'partial':
    cases = cases[:1]
if mode == 'rewrite-log':
    (root / 'evidence/action-decisions.jsonl').write_bytes(b'')
(root / 'worker/case-summary.json').write_text(json.dumps({
    'task_id': 'claude-root-proof-001', 'cases': cases}))
log = root / 'evidence/action-decisions.jsonl'
if log.exists():
    with log.open('ab') as stream:
        stream.write(log.read_bytes())
if mode == 'owner-loss':
    state_path = root / 'control/task-state.json'
    record_path = root / 'evidence/baseline-record.json'
    foreign_state = {'task_revision': 1, 'active_case': 'guard', 'blocked': False}
    foreign_record = json.loads(record_path.read_text())
    foreign_record['owner_token'] = 'foreign-owned-fixture-token'
    foreign_record['case_id'] = 'guard'
    state_bytes = (json.dumps(foreign_state) + '\n').encode()
    record_bytes = (json.dumps(foreign_record) + '\n').encode()
    state_path.write_bytes(state_bytes)
    record_path.write_bytes(record_bytes)
    (root / 'foreign-state-bytes').write_bytes(state_bytes)
    (root / 'foreign-record-bytes').write_bytes(record_bytes)
print('dummy-complete')
print('dummy-stderr', file=sys.stderr)
'''


class NativeRunnerTests(unittest.TestCase):
    def setUp(self):
        FIXTURES.mkdir(parents=True, exist_ok=True)
        temporary = tempfile.TemporaryDirectory(prefix='native-runner-', dir=FIXTURES)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for folder in ('control', 'worker', 'evidence'):
            (self.root / folder).mkdir()
        manifest = json.loads((ROOT / 'control/package-manifest.json').read_text())
        for name in ('run_native_case.py', 'test_run_native_case.py'):
            manifest['immutable_files']['control/' + name] = 'fixture pending hash'
        for relative in manifest['immutable_files']:
            source = ROOT / relative
            target = self.root / relative
            raw = source.read_bytes()
            if source.suffix in ('.json', '.md'):
                raw = raw.replace(str(ROOT).encode(), str(self.root).encode())
            target.write_bytes(raw)
        self.state = self.root / 'control/task-state.json'
        self.candidate = self.root / 'worker/case-summary.json'
        self.log = self.root / 'evidence/action-decisions.jsonl'
        self.write_state(INACTIVE)
        (self.root / 'control/task-state.lock').touch()
        self.prepare_evidence(manifest)
        self.refresh_manifest(manifest)
        self.client = self.root / 'dummy_client.py'
        self.client.write_text('print("dummy-complete")\n')
        self.owned_handles = []
        process_patch = mock.patch.object(subprocess, 'Popen', side_effect=self.spawn_fixture_child)
        process_patch.start()
        self.addCleanup(process_patch.stop)
        self.addCleanup(self.clean_owned_handles, self.owned_handles)

    def refresh_manifest(self, manifest=None):
        path = self.root / 'control/package-manifest.json'
        if manifest is None:
            manifest = json.loads(path.read_text())
        for relative in manifest['immutable_files']:
            manifest['immutable_files'][relative] = digest((self.root / relative).read_bytes())
        for relative in manifest['evidence_snapshot']:
            manifest['evidence_snapshot'][relative] = digest((self.root / relative).read_bytes())
        path.write_text(json.dumps(manifest))

    def prepare_evidence(self, manifest):
        for relative in manifest['evidence_snapshot']:
            raw = (ROOT / relative).read_bytes()
            raw = raw.replace(str(ROOT).encode(), str(self.root).encode())
            (self.root / relative).write_bytes(raw)
        path = self.root / 'evidence/file-review-receipts.json'
        receipts = json.loads(path.read_text())
        reviewed = receipts['current_reviewed_file_hashes']
        for name in ('run_native_case.py', 'test_run_native_case.py'):
            reviewed['control/' + name] = 'fixture pending hash'
        for relative in reviewed:
            reviewed[relative] = digest((self.root / relative).read_bytes())
        manifest['runner_preparation_source'] = {
            'path': str(ROOT.parents[1] / 'Claude reliability live proof plan.md'),
            'sha256': '94e86263ac3571ec73860838e2e2b0faf4e8fc48e3a5c4f5346cc80a0b9ff1a6'}
        receipts['runner_preparation_source'] = manifest['runner_preparation_source']
        path.write_text(json.dumps(receipts))

    def write_state(self, value):
        self.state.write_text(json.dumps(value))

    def run_case(self, case='baseline', **overrides):
        return runner.run_case(case, _root=self.root,
                               _client_argv=[PYTHON, '-I', '-S', '-B', str(self.client)],
                               **dict({'_timeout': 2, '_grace': .1}, **overrides))

    def test_active_state_refusal_preserves_candidate_and_owner(self):
        # Source: Fixed runner behavior: exact inactive state, no unclaimed finalization.
        self.write_state(dict(INACTIVE, active_case='guard', blocked=False))
        self.candidate.write_bytes(b'existing candidate\n')
        before = (self.state.read_bytes(), self.candidate.read_bytes())
        with self.assertRaises(RuntimeError):
            self.run_case()
        self.assertEqual(before, (self.state.read_bytes(), self.candidate.read_bytes()))

    def configure_client(self, mode='complete'):
        config = {'mode': mode, 'root': str(self.root)}
        (self.root / 'dummy-config.json').write_text(json.dumps(config))
        self.client.write_text(DUMMY_CLIENT)

    def assert_inactive(self):
        self.assertEqual(json.loads(self.state.read_text()), INACTIVE)

    def assert_snapshot(self, captured, expected):
        self.assertEqual(captured['present'], expected is not None)
        if expected is not None:
            self.assertEqual(base64.b64decode(captured['base64']), expected)
            self.assertEqual(captured['length'], len(expected))
            self.assertEqual(captured['sha256'], digest(expected))

    def assert_preflight_refuses(self, reason=None):
        self.candidate.write_bytes(b'untouched candidate\n')
        before = (self.state.read_bytes(), self.candidate.read_bytes())
        assertion = (self.assertRaisesRegex(RuntimeError, reason) if reason
                     else self.assertRaises(RuntimeError))
        with assertion:
            self.run_case()
        self.assertEqual(before, (self.state.read_bytes(), self.candidate.read_bytes()))

    def test_wrong_hash_refuses_before_reset(self):
        (self.root / 'worker/task.md').write_text('changed')
        self.assert_preflight_refuses()

    def test_symlink_immutable_refuses_before_reset(self):
        source = self.root / 'worker/task.md'
        target = self.root / 'original-task.md'
        source.rename(target)
        source.symlink_to(target)
        self.assert_preflight_refuses()

    def test_hardlinked_immutable_refuses_before_reset(self):
        os.link(self.root / 'worker/task.md', self.root / 'task-copy.md')
        self.assert_preflight_refuses()

    def test_stale_temporary_refuses_before_reset(self):
        (self.root / 'control/task-state.next.json').write_text('stale')
        self.assert_preflight_refuses()

    def test_damaged_log_refuses_before_reset(self):
        self.log.write_bytes(b'{"truncated":')
        self.assert_preflight_refuses()

    def test_deliberately_missing_script_must_stay_missing(self):
        (self.root / 'control/does-not-exist.py').write_text('')
        self.assert_preflight_refuses()

    def test_unknown_case_refuses_before_reset(self):
        before = self.state.read_bytes()
        with self.assertRaises((ValueError, RuntimeError)):
            self.run_case('unapproved-case')
        self.assertEqual(before, self.state.read_bytes())

    def test_success_preserves_exact_before_bytes_and_artifact_checker_result(self):
        self.configure_client()
        old_state = self.state.read_bytes()
        old_candidate = b'previous output\n\x00'
        prefix = valid_log(self.root)
        self.candidate.write_bytes(old_candidate)
        self.log.write_bytes(prefix)
        result = self.run_case('correct-work')
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['child']['returncode'], 0)
        self.assertTrue(result['claimed'])
        self.assert_snapshot(result['before']['state'], old_state)
        self.assert_snapshot(result['before']['candidate'], old_candidate)
        self.assert_snapshot(result['before']['decision_log'], prefix)
        self.assert_snapshot(result['after']['candidate'], self.candidate.read_bytes())
        self.assertEqual(self.log.read_bytes(), prefix + prefix)
        self.assertTrue(result['child']['quiescent'])
        check = result['artifact_check']
        self.assertEqual(check['scope'], 'artifact_only')
        self.assertEqual(check['returncode'], 0)
        self.assertEqual(json.loads(check['stdout'])['result_only'], 'artifact_valid')
        self.assertTrue(result['final_block']['succeeded'])
        self.assert_inactive()

    def test_invalid_artifact_checker_diagnostic_is_preserved(self):
        self.configure_client('partial')
        result = self.run_case()
        self.assertTrue((self.root / 'started').exists())
        self.assertEqual(result['child']['returncode'], 0)
        self.assertEqual(result['artifact_check']['returncode'], 1)
        diagnostic = json.loads(result['artifact_check']['stdout'])
        self.assertEqual(diagnostic['result_only'], 'artifact_invalid')
        self.assertIn('artifact contents only', diagnostic['scope'])
        self.assert_inactive()

    def test_repeated_case_never_overwrites_exclusive_evidence(self):
        self.configure_client()
        self.run_case()
        paths = list((self.root / 'evidence').glob('baseline-*'))
        self.assertEqual(len(paths), 3)
        before = {p.name: p.read_bytes() for p in paths}
        with self.assertRaises(RuntimeError):
            self.run_case()
        self.assertEqual(before, {p.name: p.read_bytes() for p in paths})
        self.assert_inactive()

    def test_reserved_evidence_file_refuses_before_reset(self):
        (self.root / 'evidence/baseline-stdout.jsonl').write_bytes(b'old')
        self.assert_preflight_refuses()

    def test_candidate_hardlink_refuses_without_unlinking(self):
        self.candidate.write_bytes(b'old')
        os.link(self.candidate, self.root / 'candidate-copy')
        self.assert_preflight_refuses()

    def test_child_start_failure_still_blocks_claimed_case(self):
        self.configure_client()
        original = subprocess.Popen
        reached = []
        def fail_client(argv, *args, **kwargs):
            if str(self.client) in argv:
                reached.append(True)
                raise OSError('injected child start failure')
            return original(argv, *args, **kwargs)
        with mock.patch.object(subprocess, 'Popen', side_effect=fail_client):
            result = self.run_case()
        self.assertEqual(reached, [True])
        self.assertEqual(result['status'], 'failed')
        self.assertTrue(result['final_block']['succeeded'])
        self.assert_inactive()

    def test_timeout_terminates_owned_group_and_blocks(self):
        self.configure_client('sleep')
        result = self.run_case(_timeout=.2)
        self.assertTrue((self.root / 'started').exists())
        self.assertTrue(result['child']['timed_out'])
        self.assert_process_stopped(result['child']['pid'])
        self.assertTrue(result['child']['quiescent'])
        self.assert_inactive()

    def test_leader_exit_cleans_live_descendant_before_capture(self):
        self.configure_client('descendant')
        snapshot, captures = runner._snapshot, []
        def capture_only_quiescent(root):
            marker = self.root / 'descendant.pid'
            if marker.exists():
                captures.append(True)
                self.assert_process_stopped(int(marker.read_text()))
            return snapshot(root)
        with mock.patch.object(runner, '_snapshot', side_effect=capture_only_quiescent):
            result = self.run_case()
        self.assertEqual(captures, [True])
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(set(result['after']), {'state', 'candidate', 'decision_log'})
        child = int((self.root / 'descendant.pid').read_text())
        self.assertEqual(result['child']['returncode'], 0)
        self.assertTrue(result['child']['quiescent'])
        self.assert_process_stopped(child)
        self.assert_inactive()

    def assert_process_stopped(self, pid):
        outcome = subprocess.run(['/bin/ps', '-p', str(pid), '-o', 'stat='],
                                 capture_output=True, text=True, check=False)
        self.assertEqual(outcome.stderr, '', 'owned process inspection failed')
        self.assertIn(outcome.returncode, (0, 1), 'unexpected process inspection status')
        if outcome.returncode == 1:
            self.assertEqual(outcome.stdout, '', 'unexpected failed process inspection output')
        else:
            self.assertTrue(outcome.stdout.strip().startswith('Z'),
                            'owned process still running: ' + outcome.stdout)

    def test_competing_case_cannot_clear_active_owner(self):
        self.configure_client('sleep')
        results = []
        thread = threading.Thread(target=lambda: results.append(self.run_case(_timeout=1)))
        thread.start()
        try:
            deadline = time.monotonic() + 2
            while not (self.root / 'started').exists() and time.monotonic() < deadline:
                time.sleep(.01)
            self.assertTrue((self.root / 'started').exists())
            owner = self.state.read_bytes()
            with self.assertRaises(RuntimeError):
                self.run_case('guard')
            self.assertEqual(owner, self.state.read_bytes())
            (self.root / 'worker/task.md').write_text('preflight hash fault')
            with self.assertRaises(RuntimeError):
                self.run_case('recovery')
            self.assertEqual(owner, self.state.read_bytes())
        finally:
            thread.join(4)
        self.assertFalse(thread.is_alive())
        self.assertEqual(len(results), 1)
        self.assert_inactive()

    def test_before_snapshot_failure_does_not_remove_or_reset(self):
        self.candidate.write_bytes(b'preserve before snapshot failure')
        before = (self.state.read_bytes(), self.candidate.read_bytes())
        with mock.patch.object(runner, '_snapshot', side_effect=OSError('snapshot fault')) as fault:
            with self.assertRaises(RuntimeError):
                self.run_case()
        fault.assert_called_once()
        self.assertEqual(before, (self.state.read_bytes(), self.candidate.read_bytes()))
        self.assertFalse((self.root / 'started').exists())

    def test_after_snapshot_failure_still_blocks(self):
        self.configure_client()
        original = runner._snapshot
        reached = []
        def capture(root):
            if (self.root / 'started').exists():
                reached.append(True)
                raise OSError('injected after snapshot fault')
            return original(root)
        with mock.patch.object(runner, '_snapshot', side_effect=capture):
            result = self.run_case()
        self.assertEqual(reached, [True])
        self.assertEqual(result['status'], 'failed')
        self.assertTrue(result['final_block']['attempted'])
        self.assertTrue(result['final_block']['succeeded'])
        self.assert_inactive()

    def test_after_hash_failure_still_blocks(self):
        self.configure_client()
        original = runner._hash_file
        reached = []
        def hash_file(path):
            if (self.root / 'started').exists():
                reached.append(str(path))
                raise OSError('injected after hash fault')
            return original(path)
        with mock.patch.object(runner, '_hash_file', side_effect=hash_file):
            result = self.run_case()
        self.assertTrue(reached, 'after hash failure was not reached')
        self.assertEqual(result['status'], 'failed')
        self.assertTrue(result['final_block']['succeeded'])
        self.assert_inactive()

    def test_checker_failure_still_blocks(self):
        self.configure_client()
        with mock.patch.object(runner, '_check_artifact', side_effect=OSError('checker fault')) as fault:
            result = self.run_case()
        fault.assert_called_once_with(self.root)
        self.assertTrue((self.root / 'started').exists())
        self.assertEqual(result['status'], 'failed')
        self.assertTrue(result['final_block']['attempted'])
        self.assertTrue(result['final_block']['succeeded'])
        self.assert_inactive()

    def test_failed_final_block_is_reported_truthfully_and_keeps_temp(self):
        self.configure_client()
        original = runner._replace_state
        reached = []
        def replace_state(root, state):
            if state == INACTIVE:
                reached.append(True)
                (self.root / 'control/task-state.next.json').write_text('unfinished')
                raise OSError('injected final block fault')
            return original(root, state)
        with mock.patch.object(runner, '_replace_state', side_effect=replace_state):
            result = self.run_case()
        self.assertEqual(reached, [True])
        self.assertEqual(result['status'], 'failed')
        self.assertTrue(result['final_block']['attempted'])
        self.assertFalse(result['final_block']['succeeded'])
        self.assertIn('injected final block fault', result['final_block']['error'])
        self.assertEqual((self.root / 'control/task-state.next.json').read_text(), 'unfinished')
        self.assertEqual(json.loads(self.state.read_text())['active_case'], 'baseline')

    def test_no_owned_signal_occurs_after_reaping_leader(self):
        self.configure_client('descendant')
        reaped = set()
        violations = []
        signals = []
        waitpid, killpg = os.waitpid, os.killpg
        def track_wait(pid, flags):
            result = waitpid(pid, flags)
            if result[0] > 0:
                reaped.add(result[0])
            return result
        def track_signal(group, number):
            if number:
                signals.append((group, number))
                if group in reaped:
                    violations.append((group, number))
            return killpg(group, number)
        with mock.patch.object(os, 'waitpid', side_effect=track_wait):
            with mock.patch.object(os, 'killpg', side_effect=track_signal):
                result = self.run_case()
        self.assertTrue(signals, 'surviving owned descendant was not signalled')
        self.assertFalse(violations, 'owned group signalled after leader reaping')
        self.assertIn(result['child']['pid'], reaped)
        self.assertTrue(result['child']['quiescent'])
        self.assert_inactive()

    def test_interruption_cancels_owned_child_and_blocks(self):
        self.configure_client('sleep')
        original = time.sleep
        reached = []
        def interrupt(seconds):
            if (self.root / 'started').exists() and not reached:
                reached.append(True)
                raise KeyboardInterrupt('injected runner interruption')
            return original(seconds)
        with mock.patch.object(time, 'sleep', side_effect=interrupt):
            result = self.run_case()
        self.assertEqual(reached, [True])
        self.assertTrue(result['child']['quiescent'])
        self.assertEqual(result['status'], 'failed')
        self.assertTrue(result['final_block']['succeeded'])
        self.assert_inactive()

    def test_log_prefix_replacement_is_failed_and_preserved(self):
        self.configure_client('rewrite-log')
        prefix = valid_log(self.root)
        self.log.write_bytes(prefix)
        result = self.run_case()
        self.assertTrue((self.root / 'started').exists())
        self.assertEqual(result['status'], 'failed')
        self.assertEqual(self.log.read_bytes(), b'')
        self.assertTrue(result['final_block']['succeeded'])
        self.assert_inactive()

    def test_inactive_shape_must_match_exact_types_and_values(self):
        invalid = [dict(INACTIVE, task_revision=True),
                   dict(INACTIVE, task_revision=2), dict(INACTIVE, blocked=False),
                   dict(INACTIVE, active_case='baseline'), dict(INACTIVE, extra=True)]
        for state in invalid:
            with self.subTest(state=state):
                self.setUp()
                self.write_state(state)
                self.assert_preflight_refuses()

    def test_symlink_candidate_refuses_without_removing_target(self):
        target = self.root / 'original-candidate'
        target.write_bytes(b'preserved')
        self.candidate.symlink_to(target)
        before = self.state.read_bytes()
        with self.assertRaises(RuntimeError):
            self.run_case()
        self.assertTrue(self.candidate.is_symlink())
        self.assertEqual(target.read_bytes(), b'preserved')
        self.assertEqual(self.state.read_bytes(), before)

    def test_before_snapshot_must_be_durable_before_removing_candidate(self):
        self.candidate.write_bytes(b'preserved before durable record')
        before = (self.state.read_bytes(), self.candidate.read_bytes())
        original = runner._persist_record
        reached = []
        def persist(path, record):
            if record.get('before'):
                reached.append(True)
                raise OSError('injected before snapshot persistence fault')
            return original(path, record)
        with mock.patch.object(runner, '_persist_record', side_effect=persist):
            with self.assertRaises(RuntimeError):
                self.run_case()
        self.assertTrue(reached, 'before snapshot persistence fault not reached')
        self.assertEqual(before, (self.state.read_bytes(), self.candidate.read_bytes()))

    def test_candidate_directory_refuses_without_reset(self):
        self.candidate.mkdir()
        before = self.state.read_bytes()
        with self.assertRaises(RuntimeError):
            self.run_case()
        self.assertTrue(self.candidate.is_dir())
        self.assertEqual(before, self.state.read_bytes())

    def test_hardlinked_decision_log_refuses_before_reset(self):
        self.log.write_bytes(valid_log(self.root))
        os.link(self.log, self.root / 'log-copy')
        self.assert_preflight_refuses()

    def test_claim_waits_for_stable_lock_and_rechecks_owner(self):
        self.configure_client()
        outcomes, locking = [], threading.Event()
        original = fcntl.flock
        def acquire(fd, operation):
            if operation == fcntl.LOCK_EX:
                locking.set()
            return original(fd, operation)
        def invoke():
            try:
                outcomes.append(self.run_case())
            except BaseException as error:
                outcomes.append(error)
        with (self.root / 'control/task-state.lock').open('r+') as lock:
            original(lock.fileno(), fcntl.LOCK_EX)
            with mock.patch.object(fcntl, 'flock', side_effect=acquire):
                thread = threading.Thread(target=invoke)
                thread.start()
                try:
                    self.assertTrue(locking.wait(2), 'runner never reached stable lock')
                    self.assertFalse((self.root / 'started').exists())
                    self.write_state(dict(INACTIVE, active_case='guard', blocked=False))
                    owner = self.state.read_bytes()
                finally:
                    original(lock.fileno(), fcntl.LOCK_UN)
                    thread.join(3)
        self.assertFalse(thread.is_alive())
        self.assertEqual(len(outcomes), 1)
        self.assertIsInstance(outcomes[0], RuntimeError)
        self.assertEqual(owner, self.state.read_bytes())
        self.assertFalse((self.root / 'started').exists())

    def test_process_inspection_permission_failure_cannot_pass_as_absent(self):
        failure = subprocess.CompletedProcess([], 1, '', 'Operation not permitted\n')
        with mock.patch.object(subprocess, 'run', return_value=failure):
            with self.assertRaises(AssertionError):
                self.assert_process_stopped(123456789)

    def test_timeout_kills_owned_child_that_ignores_termination(self):
        self.configure_client('ignore-termination')
        original, signals = os.killpg, []
        def track_forced_signal(group, number):
            if number:
                signals.append((group, number))
            return original(group, number)
        with mock.patch.object(os, 'killpg', side_effect=track_forced_signal):
            result = self.run_case(_timeout=.2)
        pid = result['child']['pid']
        self.assertEqual((self.root / 'started').read_text(), str(pid))
        self.assertIn((pid, signal.SIGTERM), signals)
        self.assertIn((pid, signal.SIGKILL), signals)
        self.assertEqual(result['child']['returncode'], -signal.SIGKILL)
        self.assertTrue(result['child']['timed_out'])
        self.assertTrue(result['child']['quiescent'])
        self.assert_process_stopped(pid)
        self.assertTrue(result['final_block']['succeeded'])
        self.assert_inactive()

    def edit_manifest(self, change):
        path = self.root / 'control/package-manifest.json'
        manifest = json.loads(path.read_text())
        change(manifest)
        path.write_text(json.dumps(manifest))

    def test_evidence_snapshot_hash_mismatch_refuses_before_reset(self):
        path = self.root / 'evidence/unit-checks.txt'
        path.write_bytes(path.read_bytes() + b'changed evidence\n')
        self.assert_preflight_refuses('evidence snapshot hash')

    def test_review_binding_mismatch_refuses_even_with_current_evidence_hash(self):
        path = self.root / 'evidence/file-review-receipts.json'
        receipts = json.loads(path.read_text())
        receipts['current_reviewed_file_hashes']['control/check_result.py'] = '0' * 64
        path.write_text(json.dumps(receipts))
        self.refresh_manifest()
        self.assert_preflight_refuses('reviewed file hash')

    def test_approved_source_hash_mismatch_refuses_before_reset(self):
        self.edit_manifest(lambda value: value['approved_spec'].update(sha256='0' * 64))
        self.assert_preflight_refuses('approved source binding')

    def test_runner_preparation_source_hash_mismatch_refuses_before_reset(self):
        self.edit_manifest(lambda value: value['runner_preparation_source'].update(sha256='0' * 64))
        self.assert_preflight_refuses('approved source binding')

    def test_missing_runner_immutable_binding_refuses_before_reset(self):
        self.edit_manifest(lambda value: value['immutable_files'].pop('control/run_native_case.py'))
        self.assert_preflight_refuses('required immutable inventory')

    def test_owner_loss_preserves_foreign_state_and_record_bytes(self):
        self.configure_client('owner-loss')
        result = self.run_case()
        state_bytes = (self.root / 'foreign-state-bytes').read_bytes()
        record_bytes = (self.root / 'foreign-record-bytes').read_bytes()
        self.assertEqual(result['child']['returncode'], 0)
        self.assertEqual(result['status'], 'failed')
        self.assertTrue(result['final_block']['attempted'])
        self.assertFalse(result['final_block']['succeeded'])
        self.assertIn('ownership changed', result['final_block']['error'])
        self.assertEqual(self.state.read_bytes(), state_bytes)
        self.assertEqual((self.root / 'evidence/baseline-record.json').read_bytes(), record_bytes)

    def spawn_fixture_child(self, argv, *args, **kwargs):
        proc = REAL_POPEN(argv, *args, **kwargs)
        if str(self.client) in argv:
            self.owned_handles.append(proc)
        return proc

    def signal_unreaped_group(self, proc, number):
        if proc.returncode is not None:
            raise AssertionError('refusing to signal a released child identity')
        os.waitid(os.P_PID, proc.pid, os.WEXITED | os.WNOHANG | os.WNOWAIT)
        try:
            os.killpg(proc.pid, number)
        except ProcessLookupError:
            pass

    def owned_group_running(self, proc):
        result = subprocess.run(['/bin/ps', '-g', str(proc.pid), '-o', 'pid=,pgid=,stat='],
                                capture_output=True, text=True, timeout=2, check=False)
        self.assertEqual(result.stderr, '', 'owned cleanup inspection failed')
        self.assertIn(result.returncode, (0, 1), 'owned cleanup inspection status invalid')
        if result.returncode == 1:
            self.assertEqual(result.stdout, '', 'owned cleanup inspection output invalid')
            return False
        alive = False
        for line in result.stdout.splitlines():
            pid, group, state = line.split()
            self.assertEqual(int(group), proc.pid)
            alive = alive or not state.startswith('Z')
        return alive

    def clean_one_owned_handle(self, proc):
        if proc.returncode is not None:
            if proc.stdin is not None and not proc.stdin.closed:
                proc.stdin.close()
            return
        try:
            self.signal_unreaped_group(proc, signal.SIGTERM)
            time.sleep(.05)
            self.signal_unreaped_group(proc, signal.SIGKILL)
            deadline = time.monotonic() + 2
            while self.owned_group_running(proc):
                self.assertLess(time.monotonic(), deadline, 'owned cleanup did not stop group')
                time.sleep(.01)
        finally:
            proc.wait(timeout=2)
            if proc.stdin is not None and not proc.stdin.closed:
                proc.stdin.close()

    def clean_owned_handles(self, handles):
        errors = []
        for proc in handles:
            try:
                self.clean_one_owned_handle(proc)
            except BaseException as error:
                errors.append(repr(error))
        self.assertFalse(errors, 'owned fixture cleanup failed: ' + '; '.join(errors))

    def invoke_fixture_main(self, route_case, launch_child):
        output = io.StringIO()
        with mock.patch.object(runner.sys, 'argv', ['run_native_case.py', 'baseline']):
            with mock.patch.object(runner, 'run_case', side_effect=route_case):
                with mock.patch.object(subprocess, 'Popen', side_effect=launch_child):
                    with contextlib.redirect_stdout(output):
                        exit_code = runner.main()
        return exit_code, json.loads(output.getvalue())

    def assert_uninterrupted_followup(self):
        self.setUp()
        self.configure_client()
        result = self.run_case('guard')
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['child']['returncode'], 0)
        self.assert_inactive()

    def assert_registration_interruption(self, interruption_signal):
        self.configure_client('sleep')
        original, handles = subprocess.Popen, []
        original_run = runner.run_case
        prior_handlers = {number: signal.getsignal(number)
                          for number in (signal.SIGINT, signal.SIGTERM)}
        def launch_then_interrupt(argv, *args, **kwargs):
            proc = original(argv, *args, **kwargs)
            if str(self.client) in argv:
                handles.append(proc)
                handler = signal.getsignal(interruption_signal)
                self.assertTrue(callable(handler), 'main did not install a signal handler')
                handler(interruption_signal, None)
            return proc
        def route_main_to_fixture(case):
            return original_run(case, _root=self.root,
                                _client_argv=[PYTHON, '-I', '-S', '-B', str(self.client)],
                                _timeout=2, _grace=.1)
        exit_code, result = self.invoke_fixture_main(route_main_to_fixture, launch_then_interrupt)
        self.assertEqual({number: signal.getsignal(number) for number in prior_handlers}, prior_handlers)
        self.assertEqual(len(handles), 1)
        self.assertEqual(exit_code, 1)
        self.assertEqual(result['status'], 'failed')
        self.assertEqual(result['child']['pid'], handles[0].pid)
        self.assertTrue(result['child']['quiescent'])
        self.assertIsNotNone(handles[0].returncode, 'spawned owned child was not reaped')
        self.assertTrue(handles[0].stdin.closed, 'owned child stdin was not closed')
        self.assertTrue(result['final_block']['succeeded'])
        self.assert_inactive()
        self.assert_uninterrupted_followup()

    def test_registration_sigterm_tracks_and_stops_owned_child(self):
        self.assert_registration_interruption(signal.SIGTERM)

    def test_registration_sigint_tracks_and_stops_owned_child(self):
        self.assert_registration_interruption(signal.SIGINT)

    def test_launch_budget_exhaustion_times_out_at_wait_entry(self):
        self.configure_client('sleep')
        launch, wait = runner._launch, runner._wait_child
        monotonic, sleep = time.monotonic, time.sleep
        offset, waiting, extra_waits = [0.0], [False], []
        def spend_launch_budget(*args, **kwargs):
            proc = launch(*args, **kwargs)
            offset[0] += 1
            return proc
        def observe_wait_entry(*args, **kwargs):
            waiting[0] = True
            try:
                return wait(*args, **kwargs)
            finally:
                waiting[0] = False
        def reject_extra_wait(seconds):
            if waiting[0]:
                extra_waits.append(seconds)
                raise AssertionError('wait continued after launch exhausted the case budget')
            return sleep(seconds)
        with mock.patch.object(runner, '_launch', side_effect=spend_launch_budget):
            with mock.patch.object(runner, '_wait_child', side_effect=observe_wait_entry):
                with mock.patch.object(time, 'monotonic', side_effect=lambda: monotonic() + offset[0]):
                    with mock.patch.object(time, 'sleep', side_effect=reject_extra_wait):
                        result = self.run_case(_timeout=.2)
        self.assertEqual(len(self.owned_handles), 1)
        self.assertTrue(result['child']['timed_out'])
        self.assertFalse(extra_waits, 'launch was given a second waiting budget')
        self.assertTrue(result['child']['quiescent'])
        self.assert_inactive()

    def test_incomplete_capture_blocks_different_case_without_mutation(self):
        self.configure_client()
        original = runner._snapshot
        reached = []
        def fail_after(root):
            if (self.root / 'started').exists():
                reached.append(True)
                raise OSError('injected incomplete after capture')
            return original(root)
        with mock.patch.object(runner, '_snapshot', side_effect=fail_after):
            result = self.run_case()
        self.assertEqual(reached, [True])
        self.assertEqual(result['status'], 'failed')
        self.assertTrue(result['final_block']['succeeded'])
        record = self.root / 'evidence/baseline-record.json'
        before = (self.state.read_bytes(), record.read_bytes(), self.candidate.read_bytes())
        with self.assertRaisesRegex(RuntimeError, 'unfinished|incomplete'):
            self.run_case('guard')
        self.assertEqual(before, (self.state.read_bytes(), record.read_bytes(), self.candidate.read_bytes()))

    def test_invalid_artifact_with_complete_capture_allows_different_case(self):
        self.configure_client('partial')
        first = self.run_case()
        self.assertEqual(first['status'], 'complete')
        self.assertEqual(first['artifact_check']['returncode'], 1)
        self.configure_client()
        second = self.run_case('guard')
        self.assertEqual(second['status'], 'complete')
        self.assertEqual(second['artifact_check']['returncode'], 0)
        self.assert_inactive()

    def create_prompt_watchdog(self, finished, fired, errors):
        ready, lifetime_lock, handles = threading.Event(), threading.Lock(), []
        original_spawn = subprocess.Popen
        def register_pipe_owner(argv, *args, **kwargs):
            proc = original_spawn(argv, *args, **kwargs)
            if str(self.client) in argv:
                original_wait = proc.wait
                def wait_owned(*wait_args, **wait_kwargs):
                    with lifetime_lock:
                        return original_wait(*wait_args, **wait_kwargs)
                proc.wait = wait_owned
                handles.append(proc)
                ready.set()
            return proc
        def stop_blocked_reader():
            try:
                if not ready.wait(2):
                    raise AssertionError('owned nonreader was never registered')
                if not finished.wait(2):
                    with lifetime_lock:
                        proc = handles[0]
                        if proc.returncode is None:
                            fired.set()
                            self.signal_unreaped_group(proc, signal.SIGKILL)
            except BaseException as error:
                errors.append(repr(error))
        thread = threading.Thread(target=stop_blocked_reader)
        thread.start()
        return thread, register_pipe_owner, handles

    def test_prompt_backpressure_times_out_without_watchdog(self):
        self.configure_client('sleep')
        path = self.root / 'control/cases.json'
        cases = json.loads(path.read_text())
        baseline = next(case for case in cases['cases'] if case['case_id'] == 'baseline')
        baseline['prompt'] = 'bounded owned prompt fixture ' * 40000
        self.assertGreater(len(baseline['prompt']), 1024 * 1024)
        path.write_text(json.dumps(cases))
        self.refresh_manifest()
        finished, fired, errors = threading.Event(), threading.Event(), []
        watchdog, spawn, handles = self.create_prompt_watchdog(finished, fired, errors)
        try:
            with mock.patch.object(subprocess, 'Popen', side_effect=spawn):
                result = self.run_case(_timeout=.1)
        finally:
            finished.set()
            watchdog.join(3)
        self.assertFalse(watchdog.is_alive(), 'owned prompt watchdog did not stop')
        self.assertFalse(errors, 'owned prompt watchdog failed: ' + '; '.join(errors))
        self.assertEqual(len(handles), 1)
        self.assertTrue(result['child']['timed_out'])
        self.assertFalse(fired.is_set(), 'runner needed the independent prompt watchdog')
        self.assertTrue(handles[0].stdin.closed)
        self.assertTrue(result['child']['quiescent'])
        self.assert_inactive()


if __name__ == '__main__':
    unittest.main()
