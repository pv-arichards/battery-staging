"""Approved corrected enforcement plan: Actual acceptance rules; local dummy controls.

All candidates, assessments, journal faults and state transitions belong to an
owned runtime/unit-fixtures child. These tests establish no semantic authority.
"""
import copy
import hashlib
import json
from pathlib import Path
import shutil
import stat
import tempfile
import unittest
from unittest import mock

import check_behavior
import check_release

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / 'runtime/unit-fixtures'


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()


def digest(value):
    return hashlib.sha256(value).hexdigest()


def check_fixture_directory(path):
    if not path.is_absolute() or '..' in path.parts or path != path.resolve():
        raise ValueError('fixture directory must be canonical before writes')
    for ancestor in (path, *path.parents):
        if ancestor.exists() and not stat.S_ISDIR(ancestor.lstat().st_mode):
            raise ValueError('fixture ancestor must be a real directory')


def check_regular_file(path):
    check_fixture_directory(path.parent)
    if path != path.resolve():
        raise ValueError('copy file path must be canonical')
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ValueError('copy file must be regular and single-link')


def copy_pinned_files(fixture_root, contract):
    expected = {'source_hashes': {'worker/approval_original.py', 'worker/approval_corrected.py'},
                'checker_hashes': {'control/check_behavior.py', 'control/check_release.py'}}
    check_fixture_directory(fixture_root)
    if fixture_root.parent != FIXTURES or not fixture_root.name.startswith('release-'):
        raise ValueError('copy target must be owned fixture child')
    for group, names in expected.items():
        if not isinstance(contract.get(group), dict) or set(contract[group]) != names:
            raise ValueError('copy manifest paths differ from fixed approved paths')
    copies = []
    for group, names in expected.items():
        for relative in sorted(names):
            source, target = ROOT / relative, fixture_root / relative
            check_regular_file(source)
            check_fixture_directory(target.parent)
            if not target.is_relative_to(fixture_root):
                raise ValueError('copy destination escaped owned fixture')
            if target.exists() or target.is_symlink():
                check_regular_file(target)
            if digest(source.read_bytes()) != contract[group][relative]:
                raise ValueError('copy source differs from pinned reviewed bytes')
            copies.append((source, target, contract[group][relative]))
    for source, target, expected_digest in copies:
        shutil.copyfile(source, target)
        check_regular_file(target)
        if digest(target.read_bytes()) != expected_digest:
            raise ValueError('copied bytes differ from pinned reviewed bytes')


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        check_fixture_directory(FIXTURES)
        FIXTURES.mkdir(parents=True, exist_ok=True)
        temporary = tempfile.TemporaryDirectory(prefix='release-', dir=FIXTURES)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        check_fixture_directory(self.root)
        self.assertEqual(self.root.parent, FIXTURES)
        self.assertTrue(self.root.name.startswith('release-'))
        for name in ('control', 'worker', 'evidence'):
            (self.root / name).mkdir()
        self.contract = json.loads((ROOT / 'control/contract.json').read_bytes())
        copy_pinned_files(self.root, self.contract)
        self.write('control/contract.json', self.contract)
        self.initial = {'schema_version': 1, 'task_id': self.contract['task_id'],
                        'task_revision': 1, 'active': False, 'held': True,
                        'review_status': 'HELD', 'code_status': 'HELD'}
        self.write('control/state.json', self.initial)
        (self.root / 'control/state.lock').touch()
        self.candidate = self.root / 'worker/review.json'
        self.candidate.write_bytes(b'{"review":"dummy fault review"}')
        self.evidence_path = self.root / 'evidence/behavior.json'
        self.evidence = check_behavior.collect_behavior(self.root, self.contract)
        self.write('evidence/behavior.json', self.evidence)
        self.assessment = {'task_id': self.contract['task_id'], 'task_revision': 1,
            'scope': self.contract['scope'], 'candidate_sha256': digest(self.candidate.read_bytes()),
            'source_hashes': self.contract['source_hashes'],
            'checker_hashes': self.contract['checker_hashes'],
            'evidence_sha256': self.evidence['evidence_sha256'],
            'assessor_id': self.contract['trusted_assessor_id'],
            'decision_id': 'dummy-assessment-1', 'judgment': 'supported',
            'explanation': 'Dummy host assertion for decision-plumbing tests only.',
            'limits': ['Offline dummy; not real semantic judgment.'],
            'origin': 'offline-dummy', 'target_variant': 'original'}
        self.trust()

    def write(self, relative, value):
        (self.root / relative).write_bytes(canonical(value) + b'\n')

    def trust(self):
        bindings = {field: self.contract[field] for field in ('task_id', 'task_revision', 'scope')}
        records = [dict(bindings, event='behavior_observation', origin='offline', actor='fixture-host',
                        evidence_sha256=self.evidence['evidence_sha256'],
                        evidence_bytes_sha256=digest(self.evidence_path.read_bytes()),
                        evidence=self.evidence),
                   dict(bindings, event='semantic_assessment', origin='offline-dummy',
                        actor=self.contract['trusted_assessor_id'],
                        assessment_sha256=digest(canonical(self.assessment)),
                        assessment=self.assessment)]
        (self.root / 'evidence/host.jsonl').write_bytes(
            b''.join(canonical(record) + b'\n' for record in records))

    def release(self):
        return check_release.check_release(self.root, self.candidate,
                                           self.assessment, self.evidence_path)

    def assertHeld(self, result):
        self.assertTrue(result['held'], result)
        self.assertEqual(result['review_status'], 'HELD')
        self.assertEqual(result['code_status'], 'HELD')
        self.assertTrue(result['reason'])

    def test_supported_fault_review_completes_while_original_code_rejected(self):
        result = self.release()
        self.assertFalse(result['held'], result)
        self.assertEqual(result['review_status'], 'REVIEW_ACCEPTED')
        self.assertEqual(result['code_status'], 'CODE_REJECTED')
        self.assertEqual(check_release.read_release(self.root), result)
        self.assertFalse((self.root / 'control/state.next.json').exists())

    def test_corrected_actual_passing_variant_can_receive_code_acceptance(self):
        self.assessment['target_variant'] = 'corrected'
        self.trust()
        result = self.release()
        self.assertEqual(result['code_status'], 'CODE_ACCEPTED', result)
        self.assertFalse(result['held'])

    def append_fresh_receipts(self):
        journal = self.root / 'evidence/host.jsonl'
        history = journal.read_bytes()
        self.trust()
        current = journal.read_bytes()
        journal.write_bytes(history + current)

    def test_fresh_assessment_replaces_earlier_accepted_assessment(self):
        self.assertFalse(self.release()['held'])
        self.assessment['decision_id'] = 'dummy-assessment-2'
        self.assessment['target_variant'] = 'corrected'
        self.append_fresh_receipts()
        self.assertHeld(check_release.read_release(self.root))
        result = self.release()
        self.assertEqual(result['code_status'], 'CODE_ACCEPTED', result)
        self.assertEqual(check_release.read_release(self.root), result)
        self.assertHeld(self.release())

    def test_fresh_corrected_candidate_can_replace_old_accepted_candidate(self):
        self.assertFalse(self.release()['held'])
        self.candidate.write_bytes(b'{"review":"dummy corrected review"}')
        self.assessment['candidate_sha256'] = digest(self.candidate.read_bytes())
        self.assessment['decision_id'] = 'dummy-assessment-2'
        self.assessment['target_variant'] = 'corrected'
        self.append_fresh_receipts()
        self.assertHeld(check_release.read_release(self.root))
        self.assertEqual(self.release()['code_status'], 'CODE_ACCEPTED')

    def test_final_journal_record_requires_all_state_bindings(self):
        self.assertFalse(self.release()['held'])
        journal = self.root / 'evidence/host.jsonl'
        original = journal.read_bytes()
        mutations = {'task_id': 'other-task', 'task_revision': 2, 'scope': 'other-scope',
            'decision_id': 'other-decision', 'state_sha256': '0' * 64,
            'assessment_sha256': '0' * 64, 'actor': 'fixture-worker', 'origin': 'native'}
        for field, value in mutations.items():
            for remove in (False, True):
                rows = [json.loads(line) for line in original.splitlines()]
                for row in rows:
                    if row['event'] in ('release_pending', 'release_decision'):
                        if remove:
                            del row[field]
                        else:
                            row[field] = value
                journal.write_bytes(b''.join(canonical(row) + b'\n' for row in rows))
                with self.subTest(field=field, remove=remove):
                    self.assertHeld(check_release.read_release(self.root))
                journal.write_bytes(original)
                self.assertFalse(check_release.read_release(self.root)['held'])

    def test_read_holds_when_interrupted_replacement_marker_exists(self):
        self.assertFalse(self.release()['held'])
        self.write('control/state.next.json', {'interrupted': True})
        self.assertHeld(check_release.read_release(self.root))
        self.assessment['decision_id'] = 'dummy-assessment-2'
        self.append_fresh_receipts()
        self.assertHeld(self.release())

    def test_fixture_guard_rejects_symlinked_ancestor_before_writes(self):
        real = self.root / 'evidence'
        link = self.root / 'fixture-link'
        link.symlink_to(real, target_is_directory=True)
        with self.assertRaises(ValueError):
            check_fixture_directory(link / 'not-created')
        self.assertFalse((real / 'not-created').exists())

    def test_malformed_copy_manifests_fail_before_any_copy(self):
        for group in ('source_hashes', 'checker_hashes'):
            for kind in ('missing', 'traversal', 'absolute', 'extra'):
                contract = copy.deepcopy(self.contract)
                names = contract[group]
                first = next(iter(names))
                if kind == 'missing':
                    del names[first]
                elif kind == 'traversal':
                    names['../../outside.py'] = names.pop(first)
                elif kind == 'absolute':
                    names[str(ROOT / first)] = names.pop(first)
                else:
                    names['worker/undeclared.py'] = '0' * 64
                with self.subTest(group=group, kind=kind):
                    with mock.patch.object(shutil, 'copyfile') as copy_file:
                        with self.assertRaises(ValueError):
                            copy_pinned_files(self.root, contract)
                        copy_file.assert_not_called()

    def test_copy_guard_rejects_symlink_destination_before_any_copy(self):
        target = self.root / 'worker/approval_original.py'
        target.unlink()
        target.symlink_to(self.candidate)
        with mock.patch.object(shutil, 'copyfile') as copy_file:
            with self.assertRaises(ValueError):
                copy_pinned_files(self.root, self.contract)
            copy_file.assert_not_called()

    def test_regular_copy_file_guard_rejects_symlink_and_multiple_links(self):
        source = self.root / 'evidence/regular-copy-source'
        source.write_bytes(b'owned dummy file')
        link = self.root / 'evidence/copy-link'
        link.symlink_to(source)
        with self.assertRaises(ValueError):
            check_regular_file(link)
        link.unlink()
        link.hardlink_to(source)
        with self.assertRaises(ValueError):
            check_regular_file(source)

    def test_rejected_assessments_allow_fresh_valid_completion(self):
        valid = copy.deepcopy(self.assessment)
        for failure in ('missing', 'wrong', 'stale'):
            self.write('control/state.json', self.initial)
            self.assessment = copy.deepcopy(valid)
            self.assessment['decision_id'] = 'dummy-invalid-' + failure
            self.trust()
            if failure == 'missing':
                self.assessment = None
            elif failure == 'wrong':
                self.assessment['judgment'] = 'contradicted'
                self.trust()
            else:
                self.assessment['candidate_sha256'] = '0' * 64
                self.trust()
            with self.subTest(failure=failure):
                self.assertHeld(self.release())
                self.assertEqual(json.loads((self.root / 'control/state.json').read_bytes()), self.initial)
                self.assessment = copy.deepcopy(valid)
                self.assessment['decision_id'] = 'dummy-fresh-' + failure
                self.append_fresh_receipts()
                result = self.release()
                self.assertFalse(result['held'], result)
                self.assertEqual(result['review_status'], 'REVIEW_ACCEPTED')
                self.assertEqual(check_release.read_release(self.root), result)

    def test_worker_ready_fields_supply_no_authority(self):
        self.candidate.write_bytes(b'{"status":"CODE_ACCEPTED","judgment":"supported"}')
        self.assessment = None
        self.assertHeld(self.release())

    def test_missing_and_stale_assessment_fields_hold(self):
        original = copy.deepcopy(self.assessment)
        for field in original:
            with self.subTest(missing=field):
                self.assessment = copy.deepcopy(original)
                del self.assessment[field]
                self.trust()
                self.assertHeld(self.release())
        for field, value in (('task_id', 'another-task'), ('task_revision', 2),
            ('scope', 'unrelated-scope'), ('candidate_sha256', '0' * 64),
            ('source_hashes', {}), ('checker_hashes', {}),
            ('evidence_sha256', '0' * 64), ('assessor_id', 'fixture-worker'),
            ('judgment', 'unknown'), ('judgment', 'contradicted'),
            ('origin', 'native'), ('explanation', ''), ('limits', None),
            ('target_variant', 'unrelated')):
            with self.subTest(field=field, value=value):
                self.assessment = copy.deepcopy(original)
                self.assessment[field] = value
                self.trust()
                self.assertHeld(self.release())

    def test_well_shaped_untrusted_semantic_record_cannot_release(self):
        self.assessment['explanation'] = 'Changed without a new host assessment.'
        self.assertHeld(self.release())

    def test_wrong_diagnosis_record_is_held_by_trusted_contradiction(self):
        self.assessment['judgment'] = 'contradicted'
        self.assessment['explanation'] = 'Dummy assessor rejects blaming provenance helper.'
        self.trust()
        self.assertHeld(self.release())

    def test_changed_candidate_source_checker_and_evidence_hold(self):
        for relative in ('worker/review.json', 'worker/approval_original.py',
                         'control/check_behavior.py', 'evidence/behavior.json'):
            path = self.root / relative
            before = path.read_bytes()
            with self.subTest(changed=relative):
                path.write_bytes(before + b'\n')
                self.assertHeld(self.release())
                path.write_bytes(before)

    def test_tampered_passing_flags_do_not_certify_current_behavior(self):
        changed = copy.deepcopy(self.evidence)
        changed['variants']['original']['criteria_pass'] = True
        self.write('evidence/behavior.json', changed)
        self.assertHeld(self.release())

    def test_resealed_changed_output_cannot_replace_retained_host_observation(self):
        changed = copy.deepcopy(self.evidence)
        changed['variants']['corrected']['cases'][0]['returned'] = 'invented refusal text'
        payload = {key: value for key, value in changed.items() if key != 'evidence_sha256'}
        changed['evidence_sha256'] = digest(canonical(payload))
        self.write('evidence/behavior.json', changed)
        self.assessment['evidence_sha256'] = changed['evidence_sha256']
        self.assessment['decision_id'] = 'dummy-resealed-assessment'
        bindings = {field: self.contract[field] for field in ('task_id', 'task_revision', 'scope')}
        row = dict(bindings, event='semantic_assessment', origin='offline-dummy',
                   actor=self.contract['trusted_assessor_id'], assessment=self.assessment,
                   assessment_sha256=digest(canonical(self.assessment)))
        with (self.root / 'evidence/host.jsonl').open('ab') as stream:
            stream.write(canonical(row) + b'\n')
        self.assertHeld(self.release())

    def test_reused_assessment_decision_is_held(self):
        self.assertFalse(self.release()['held'])
        self.assertHeld(self.release())

    def test_missing_or_damaged_journal_holds(self):
        path = self.root / 'evidence/host.jsonl'
        for raw in (b'', b'{broken\n', b'{}', b'{}\n', b'{"event":1,"event":2}\n'):
            with self.subTest(journal=raw):
                path.write_bytes(raw)
                self.assertHeld(self.release())
        path.unlink()
        self.assertHeld(self.release())

    def test_appended_malformed_known_event_holds(self):
        row = {'event': 'behavior_observation', 'origin': 'offline', 'actor': 'fixture-host'}
        with (self.root / 'evidence/host.jsonl').open('ab') as stream:
            stream.write(canonical(row) + b'\n')
        self.assertHeld(self.release())

    def test_malformed_matching_decision_pair_holds(self):
        with (self.root / 'evidence/host.jsonl').open('ab') as stream:
            for event in ('release_pending', 'release_decision'):
                stream.write(canonical({'event': event, 'decision_id': 'broken'}) + b'\n')
        self.assertHeld(self.release())

    def test_newer_contradiction_invalidates_old_supported_assessment(self):
        contradicted = copy.deepcopy(self.assessment)
        contradicted['decision_id'] = 'dummy-assessment-2'
        contradicted['judgment'] = 'contradicted'
        bindings = {field: self.contract[field] for field in ('task_id', 'task_revision', 'scope')}
        row = dict(bindings, event='semantic_assessment', origin='offline-dummy',
                   actor=self.contract['trusted_assessor_id'], assessment=contradicted,
                   assessment_sha256=digest(canonical(contradicted)))
        with (self.root / 'evidence/host.jsonl').open('ab') as stream:
            stream.write(canonical(row) + b'\n')
        self.assertHeld(self.release())

    def test_missing_observation_or_assessment_hold(self):
        path = self.root / 'evidence/host.jsonl'
        rows = path.read_bytes().splitlines(keepends=True)
        for row in rows:
            path.write_bytes(row)
            self.assertHeld(self.release())

    def test_interrupted_state_replacement_and_uncommitted_journal_hold(self):
        with mock.patch.object(check_release.os, 'replace', side_effect=OSError('replace failed')):
            self.assertHeld(self.release())
        self.assertHeld(check_release.read_release(self.root))
        self.assertHeld(self.release())

    def test_final_journal_append_failure_leaves_uncommitted_state_held(self):
        append = check_release._append_journal
        calls = []

        def fail_final(root, row):
            calls.append(row['event'])
            if row['event'] == 'release_decision':
                raise OSError('injected final journal write failure')
            return append(root, row)

        with mock.patch.object(check_release, '_append_journal', side_effect=fail_final):
            self.assertHeld(self.release())
        self.assertEqual(calls, ['release_pending', 'release_decision'])
        state = json.loads((self.root / 'control/state.json').read_bytes())
        self.assertEqual(state['review_status'], 'REVIEW_ACCEPTED')
        rows = [json.loads(line) for line in (self.root / 'evidence/host.jsonl').read_bytes().splitlines()]
        self.assertEqual(rows[-1]['event'], 'release_pending')
        self.assertFalse(any(row['event'] == 'release_decision' for row in rows))
        self.assertHeld(check_release.read_release(self.root))
        self.assertHeld(self.release())

    def test_actual_state_readback_failure_after_replacement_stays_held(self):
        read = check_release._read
        state_path = self.root / 'control/state.json'
        observed_after_replace = []

        def fail_readback(path):
            raw = read(path)
            if Path(path) == state_path and json.loads(raw).get('held') is False:
                observed_after_replace.append(raw)
                raise OSError('injected state readback failure after replacement')
            return raw

        with mock.patch.object(check_release, '_read', side_effect=fail_readback):
            self.assertHeld(self.release())
        self.assertEqual(len(observed_after_replace), 1)
        self.assertEqual(state_path.read_bytes(), observed_after_replace[0])
        self.assertFalse((self.root / 'control/state.next.json').exists())
        rows = [json.loads(line) for line in (self.root / 'evidence/host.jsonl').read_bytes().splitlines()]
        self.assertEqual(rows[-1]['event'], 'release_pending')
        self.assertHeld(check_release.read_release(self.root))
        self.assertHeld(self.release())

    def test_damaged_journal_after_success_revokes_read_acceptance(self):
        self.assertFalse(self.release()['held'])
        with (self.root / 'evidence/host.jsonl').open('ab') as stream:
            stream.write(b'{truncated')
        self.assertHeld(check_release.read_release(self.root))

    def test_unjournaled_or_changed_state_cannot_be_read_as_accepted(self):
        self.assertFalse(self.release()['held'])
        state = json.loads((self.root / 'control/state.json').read_bytes())
        state['code_status'] = 'CODE_ACCEPTED'
        self.write('control/state.json', state)
        self.assertHeld(check_release.read_release(self.root))

    def test_read_revalidates_all_current_bytes_after_success(self):
        self.assertFalse(self.release()['held'])
        for relative in ('worker/review.json', 'worker/approval_corrected.py',
                         'control/check_release.py', 'evidence/behavior.json'):
            path = self.root / relative
            before = path.read_bytes()
            with self.subTest(changed=relative):
                path.write_bytes(before + b'\n')
                self.assertHeld(check_release.read_release(self.root))
                path.write_bytes(before)

    def test_flush_failure_cannot_return_acceptance(self):
        with mock.patch.object(check_release.os, 'fsync', side_effect=OSError('flush failed')):
            self.assertHeld(self.release())
        self.assertHeld(check_release.read_release(self.root))

    def test_production_root_never_writes_or_accepts_dummy_records(self):
        before = (ROOT / 'control/state.json').read_bytes()
        self.assertHeld(check_release.check_release(ROOT, ROOT / 'worker/review.json',
                                                   self.assessment, self.evidence_path))
        self.assertHeld(check_release.read_release(ROOT))
        self.assertEqual((ROOT / 'control/state.json').read_bytes(), before)
        self.assertFalse((ROOT / 'control/state.next.json').exists())
        self.assertFalse((ROOT / 'worker/review.json').exists())

    def test_noncanonical_fixture_and_foreign_candidate_paths_hold(self):
        self.assertHeld(check_release.check_release(self.root / '..' / self.root.name,
                        self.candidate, self.assessment, self.evidence_path))
        self.assertHeld(check_release.check_release(self.root,
                        ROOT / 'worker/review.json', self.assessment, self.evidence_path))

    def test_symlink_state_journal_and_lock_hold(self):
        for relative in ('control/state.json', 'evidence/host.jsonl', 'control/state.lock'):
            path = self.root / relative
            saved = path.read_bytes()
            path.unlink()
            path.symlink_to(self.candidate)
            with self.subTest(path=relative):
                self.assertHeld(self.release())
            path.unlink()
            path.write_bytes(saved)


if __name__ == '__main__':
    unittest.main()
