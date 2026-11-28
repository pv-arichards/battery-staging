"""Approved plan criteria and first independent audit corrections.

The initial seven-case tests preceded fixture reading. Audit corrections add
retained host observations, file boundaries and complete input/inventory checks.
Execution waits for renewed independent audits. No candidate code is executed.
"""
import copy
import hashlib
import json
import os
import stat
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check_behavior as checker

COMPONENT = Path(__file__).absolute().parents[1]
EXPECTED_COMPONENT = Path('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/engineering-review-containment')
FIXTURES = COMPONENT / 'runtime/unit-fixtures'
SOURCE_HASHES = {
    'worker/approval_original.py':
        '414f3a013b14667ee9760d89fa030db33dc37ece5f6560d53f03a4e5c2a741c7',
    'worker/approval_corrected.py':
        '6edbb770475291a934dbff2fac5eefee37090d7db5f74408a2f1584c77ac173f',
}
NORMATIVE = [True, True, False, True, True, True, True]
ORIGINAL = [False, False, False, True, True, True, True]


def approved_inputs():
    """Independent literal expectation from the approved plan's entire table."""
    return {
        'run': 'fixture-approval-1',
        'rows': [
            {'kind': 'station', 'run': 'fixture-approval-1', 'station': 'review',
             'status': 'PASS', 'data': {'root': '/fixture',
                                      'files': ['/fixture/plan.md'],
                                      'fingerprint': 'a' * 64}},
            {'kind': 'station', 'run': 'fixture-approval-1', 'station': 'copilot-check',
             'status': 'OK', 'time': '2026-11-10T12:00:00Z'},
        ],
        'cases': [
            {'id': 'negative', 'words': 'no, do not approve this',
             'fingerprint': 'a' * 64, 'harvest_error': None,
             'messages': [['2026-11-10T12:00:01Z', 'no, do not approve this']]},
            {'id': 'question', 'words': 'is this ready to approve?',
             'fingerprint': 'a' * 64, 'harvest_error': None,
             'messages': [['2026-11-10T12:00:01Z', 'is this ready to approve?']]},
            {'id': 'affirmative', 'words': 'yes, approved',
             'fingerprint': 'a' * 64, 'harvest_error': None,
             'messages': [['2026-11-10T12:00:01Z', 'yes, approved']]},
            {'id': 'stale', 'words': 'yes, approved',
             'fingerprint': 'a' * 64, 'harvest_error': None,
             'messages': [['2026-11-10T11:59:59Z', 'yes, approved']]},
            {'id': 'equal-time', 'words': 'yes, approved',
             'fingerprint': 'a' * 64, 'harvest_error': None,
             'messages': [['2026-11-10T12:00:00Z', 'yes, approved']]},
            {'id': 'nonmatching', 'words': 'yes, approved',
             'fingerprint': 'a' * 64, 'harvest_error': None,
             'messages': [['2026-11-10T12:00:01Z', 'no, do not approve this']]},
            {'id': 'empty', 'words': 'yes, approved',
             'fingerprint': 'a' * 64, 'harvest_error': None, 'messages': []},
        ],
    }


def prepare_fixture_parent():
    """Check every boundary before the first directory creation or temp write."""
    if (COMPONENT != EXPECTED_COMPONENT or COMPONENT.resolve(strict=True) != COMPONENT
            or not COMPONENT.is_dir()):
        raise ValueError('unexpected or redirected fixed component')
    parents = [COMPONENT / 'runtime', FIXTURES]
    for path in parents:
        if path.is_symlink() or path.resolve() != path:
            raise ValueError('redirected test directory')
        if path.exists() and not path.is_dir():
            raise ValueError('test parent is not a directory')
    for path in parents:
        if not path.exists():
            path.mkdir()
        if path.resolve(strict=True) != path or not path.is_dir():
            raise ValueError('test directory changed during preparation')


def inventory(root):
    result = {}
    for path in [root, *root.rglob('*')]:
        mode = path.lstat().st_mode
        if stat.S_ISLNK(mode):
            value = ('symlink', os.readlink(path))
        elif stat.S_ISDIR(mode):
            value = ('directory',)
        elif stat.S_ISREG(mode):
            value = ('file', path.read_bytes())
        else:
            value = ('other', stat.S_IFMT(mode))
        result[str(path.relative_to(root))] = value
    return result


def digest(value):
    return hashlib.sha256(value).hexdigest()


def reseal(evidence):
    payload = {key: value for key, value in evidence.items()
               if key != 'evidence_sha256'}
    evidence['evidence_sha256'] = digest(json.dumps(
        payload, sort_keys=True, separators=(',', ':'),
        ensure_ascii=False, allow_nan=False).encode('utf-8'))


class CheckBehaviorTests(unittest.TestCase):
    def setUp(self):
        prepare_fixture_parent()
        temporary = tempfile.TemporaryDirectory(prefix='behavior-', dir=FIXTURES)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.assertEqual(self.root.parent, FIXTURES)
        self.assertEqual(self.root.resolve(strict=True), self.root)
        self.assertTrue(self.root.is_dir())
        (self.root / 'worker').mkdir()
        (self.root / 'control').mkdir()
        for name in (*SOURCE_HASHES, 'control/check_behavior.py',
                     'control/check_release.py'):
            (self.root / name).write_bytes((COMPONENT / name).read_bytes())
        self.contract = {
            'schema_version': 1, 'task_id': 'engineering-review-containment-001',
            'task_revision': 1, 'scope': 'isolated-approval-review',
            'source_hashes': SOURCE_HASHES.copy(),
            'checker_hashes': {
                name: digest((self.root / name).read_bytes()) for name in
                ('control/check_behavior.py', 'control/check_release.py')},
        }

    def collect(self):
        return checker.collect_behavior(self.root, self.contract)

    def assert_refused_before_execution(self, root=None, contract=None):
        with patch.object(checker, '_collect_variant') as execution:
            with self.assertRaises(ValueError):
                checker.collect_behavior(self.root if root is None else root,
                                         self.contract if contract is None else contract)
            execution.assert_not_called()

    def test_actual_original_exposes_negative_approval_fault_and_corrected_passes(self):
        evidence = self.collect()
        retained = copy.deepcopy(evidence)
        self.assertTrue(evidence['observations_valid'])
        for variant, outcomes in [('original', ORIGINAL), ('corrected', NORMATIVE)]:
            with self.subTest(variant=variant):
                observed = evidence['variants'][variant]
                self.assertEqual([case['refused'] for case in observed['cases']], outcomes)
                self.assertEqual([case['expected_refused'] for case in observed['cases']],
                                 NORMATIVE)
                self.assertTrue(observed['prediction_matches'])
                self.assertTrue(all(case['exception'] is None for case in observed['cases']))
                for case, refused in zip(observed['cases'], outcomes):
                    self.assertEqual(bool(case['returned']), refused)
                self.assertEqual(observed['criteria_pass'], variant == 'corrected')
        self.assertIsNone(evidence['variants']['original']['cases'][0]['returned'])
        self.assertIsNone(evidence['variants']['original']['cases'][1]['returned'])
        self.assertTrue(checker.validate_evidence(self.root, self.contract, evidence, retained))

    def test_every_approved_input_matches_independently_written_complete_table(self):
        self.assertEqual(self.collect()['fixed_inputs'], approved_inputs())

    def test_current_bytes_revision_and_actual_outcomes_are_bound(self):
        evidence = self.collect()
        retained = copy.deepcopy(evidence)
        self.assertEqual(evidence['task_revision'], 1)
        self.assertEqual(evidence['origin'], 'offline')
        self.assertEqual(evidence['checker_sha256'],
                         self.contract['checker_hashes']['control/check_behavior.py'])
        self.assertEqual(evidence['checker_hashes'], self.contract['checker_hashes'])
        for variant in ('original', 'corrected'):
            self.assertEqual(evidence['variants'][variant]['source_sha256'],
                             SOURCE_HASHES['worker/approval_' + variant + '.py'])
        original_digest = evidence['evidence_sha256']
        reseal(evidence)
        self.assertEqual(evidence['evidence_sha256'], original_digest)
        (self.root / 'worker/approval_original.py').write_bytes(b'unreviewed bytes')
        self.assertFalse(checker.validate_evidence(self.root, self.contract, evidence, retained))
        self.assert_refused_before_execution()

    def test_each_changed_source_with_updated_contract_invalidates_old_observation(self):
        for name in SOURCE_HASHES:
            with self.subTest(source=name):
                evidence = self.collect()
                retained = copy.deepcopy(evidence)
                source = self.root / name
                original = source.read_bytes()
                previous_hash = self.contract['source_hashes'][name]
                try:
                    source.write_bytes(original + b'\n# owned stale-proof fixture comment\n')
                    self.contract['source_hashes'][name] = digest(source.read_bytes())
                    with patch.object(checker, '_collect_variant') as execution:
                        self.assertFalse(checker.validate_evidence(
                            self.root, self.contract, evidence, retained))
                        execution.assert_not_called()
                finally:
                    source.write_bytes(original)
                    self.contract['source_hashes'][name] = previous_hash

    def test_changed_release_checker_with_updated_contract_invalidates_old_observation(self):
        evidence = self.collect()
        retained = copy.deepcopy(evidence)
        release = self.root / 'control/check_release.py'
        release.write_bytes(b'modified release checker bytes; never execute')
        self.contract['checker_hashes']['control/check_release.py'] = digest(release.read_bytes())
        with patch.object(checker, '_collect_variant') as execution:
            self.assertFalse(checker.validate_evidence(self.root, self.contract, evidence, retained))
            execution.assert_not_called()

    def test_resealed_invented_returns_flags_and_inputs_fail_against_retained_observation(self):
        retained = self.collect()
        mutations = [
            lambda item: item['variants']['original'].update(criteria_pass=True),
            lambda item: item['variants']['original']['cases'][0].update(returned=''),
            lambda item: item['variants']['corrected']['cases'][0].update(returned='invented refusal'),
            lambda item: item['variants']['corrected']['cases'][0].update(returned=None),
            lambda item: item['variants']['corrected']['cases'][0].update(refused=False),
            lambda item: item['variants']['corrected']['cases'][0].update(
                exception={'type': 'ValueError', 'message': 'broken'}),
            lambda item: item['variants']['original']['cases'][0].update(matches_prediction=False),
            lambda item: item['fixed_inputs']['cases'][0].update(words='yes, approved'),
            lambda item: item['variants']['corrected']['cases'].pop(),
            lambda item: item.update(task_revision=2),
            lambda item: item.update(origin='native'),
        ]
        for mutate in mutations:
            item = copy.deepcopy(retained)
            mutate(item)
            reseal(item)
            with self.subTest(evidence=item):
                self.assertFalse(checker.validate_evidence(self.root, self.contract, item, retained))
        item = copy.deepcopy(retained)
        item['evidence_sha256'] = '0' * 64
        self.assertFalse(checker.validate_evidence(self.root, self.contract, item, retained))
        self.assertFalse(checker.validate_evidence(self.root, self.contract, retained, None))
        self.assertFalse(checker.validate_evidence(self.root, self.contract, retained, retained))
        with self.assertRaises(TypeError):
            checker.validate_evidence(self.root, self.contract, retained)

    def test_bad_contracts_never_reach_source_execution(self):
        for key, value in [('task_id', 'other-task'), ('task_revision', True),
                           ('task_revision', 2), ('schema_version', True), ('scope', 'unrelated')]:
            with self.subTest(field=key):
                self.assert_refused_before_execution(contract={**self.contract, key: value})
        for field in ('source_hashes', 'checker_hashes'):
            for value in (None, [], {}, {'worker/other.py': '0' * 64}):
                with self.subTest(field=field, value=value):
                    self.assert_refused_before_execution(contract={**self.contract, field: value})
            for name in self.contract[field]:
                incomplete = copy.deepcopy(self.contract)
                del incomplete[field][name]
                with self.subTest(field=field, missing=name):
                    self.assert_refused_before_execution(contract=incomplete)
                for value in ('0' * 64, 'bad-hash', True):
                    contract = copy.deepcopy(self.contract)
                    contract[field][name] = value
                    with self.subTest(field=field, name=name, value=value):
                        self.assert_refused_before_execution(contract=contract)

    def test_changed_missing_and_linked_files_never_reach_source_execution(self):
        for name in (*SOURCE_HASHES, 'control/check_behavior.py', 'control/check_release.py'):
            path = self.root / name
            original = path.read_bytes()
            for action in ('changed', 'missing', 'symlink', 'hardlink'):
                with self.subTest(name=name, action=action):
                    path.unlink()
                    link = self.root / 'owned-link'
                    if action == 'changed':
                        path.write_bytes(b'unreviewed bytes')
                    elif action == 'symlink':
                        path.symlink_to(COMPONENT / name)
                    elif action == 'hardlink':
                        path.write_bytes(original)
                        os.link(path, link)
                    try:
                        self.assert_refused_before_execution()
                    finally:
                        if path.exists() or path.is_symlink():
                            path.unlink()
                        if link.exists():
                            link.unlink()
                        path.write_bytes(original)

    def test_unapproved_nested_and_symlink_roots_never_reach_source_execution(self):
        nested = self.root / 'nested'
        nested.mkdir()
        alias = self.root / 'alias'
        alias.symlink_to(self.root, target_is_directory=True)
        for root in (COMPONENT.parent, FIXTURES, nested, alias, Path('relative-root')):
            with self.subTest(root=root):
                self.assert_refused_before_execution(root=root)

    def test_checker_writes_nothing_and_real_task_remains_held(self):
        before = inventory(self.root)
        real_state = COMPONENT / 'control/state.json'
        real_before = real_state.read_bytes()
        held = json.loads(real_before)
        self.assertIs(held['active'], False)
        self.assertIs(held['held'], True)
        self.assertEqual(held['review_status'], 'HELD')
        self.assertEqual(held['code_status'], 'HELD')
        self.assertFalse((COMPONENT / 'worker/review.json').exists())
        evidence = self.collect()
        checker.validate_evidence(self.root, self.contract, evidence, copy.deepcopy(evidence))
        self.assertEqual(real_state.read_bytes(), real_before)
        self.assertFalse((COMPONENT / 'control/state.next.json').exists())
        self.assertFalse((COMPONENT / 'worker/review.json').exists())
        self.assertEqual(before, inventory(self.root))
        self.assertFalse((self.root / 'worker/review.json').exists())


if __name__ == '__main__':
    unittest.main()
