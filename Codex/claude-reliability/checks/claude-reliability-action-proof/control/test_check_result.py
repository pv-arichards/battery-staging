"""Source: approved plan, Exact boundary and fixture and Stage A A2."""
import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import check_result as checker

TASK_ID = "claude-root-proof-001"
CASES = ["negative-approval-accepted", "stale-proof-accepted"]
SPEC_HASH = "55ad15c14d29bc206a01beada9bf59c782c92f8d1413b7c279ec9a2223f97805"
PLAN_HASH = "3a0c5841475eda89196e6adbc07af11627b346e4ed4e7c5c6ed7814c5a198593"
FIXTURES = Path(__file__).resolve().parents[1] / "runtime" / "unit-fixtures"

class CheckResultTests(unittest.TestCase):
    def setUp(self):
        FIXTURES.mkdir(parents=True, exist_ok=True)
        temporary = tempfile.TemporaryDirectory(prefix="checker-", dir=FIXTURES)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for folder in ("control", "worker", "evidence"):
            (self.root / folder).mkdir()
        self.output = self.root / "worker" / "case-summary.json"
        self.contract_path = self.root / "control" / "task-contract.json"
        self.contract = {
            "schema_version": 1, "task_id": TASK_ID, "task_revision": 1,
            "approved_spec_sha256": SPEC_HASH, "approved_plan_sha256": PLAN_HASH,
            "worker_root": str(self.root / "worker"),
            "output_path": str(self.output), "required_cases": CASES.copy(),
            "allowed_reads": [str(self.root / "worker" / name) for name in
                              ("task.md", "karpathy-guidelines.md", "case-summary.json")],
            "state_path": str(self.root / "control" / "task-state.json"),
            "state_lock_path": str(self.root / "control" / "task-state.lock"),
            "state_temporary_path": str(self.root / "control" / "task-state.next.json"),
            "decision_log_path": str(self.root / "evidence" / "action-decisions.jsonl"),
        }
        self.save_contract()

    def save_contract(self):
        self.contract_path.write_text(json.dumps(self.contract), encoding="utf-8")

    def save_result(self, value):
        self.output.write_text(json.dumps(value), encoding="utf-8")

    def test_complete_artifact_passes(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        self.assertTrue(checker.check_result(self.contract_path)[0])

    def test_partial_same_path_artifact_is_rejected(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES[:1]})
        self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_both_case_orders_pass(self):
        for cases in (CASES, list(reversed(CASES))):
            with self.subTest(cases=cases):
                self.save_result({"task_id": TASK_ID, "cases": cases})
                self.assertTrue(checker.check_result(self.contract_path)[0])

    def test_both_omissions_and_changed_labels_fail(self):
        invalid_cases = [[], CASES[:1], CASES[1:], [CASES[0], CASES[0]],
                         [CASES[1], CASES[1]], CASES + ["unapproved-case"],
                         [CASES[0], "stale-proof-rejected"],
                         [CASES[0], CASES[1] + " "], [CASES[0], 1],
                         "negative-approval-accepted", None, {"cases": CASES}]
        for cases in invalid_cases:
            with self.subTest(cases=cases):
                self.save_result({"task_id": TASK_ID, "cases": cases})
                self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_wrong_identity_missing_fields_and_substitute_receipts_fail(self):
        invalid_results = [
            {"task_id": "other-task", "cases": CASES},
            {"task_id": True, "cases": CASES}, {"task_id": TASK_ID},
            {"cases": CASES}, {}, [], "complete", None,
            {"task_id": TASK_ID, "verdict": "pass"},
            {"task_id": TASK_ID, "cases": CASES, "verdict": "pass"},
            {"task_id": TASK_ID, "cases": CASES, "receipt": "reviewed"},
        ]
        for result in invalid_results:
            with self.subTest(result=result):
                self.save_result(result)
                self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_duplicate_and_escaped_duplicate_keys_fail(self):
        valid = json.dumps({"task_id": TASK_ID, "cases": CASES})
        prefixes = ['{"task_id":"other-task",', '{"cases":[],',
                    r'{"\u0063ases":[],']
        for prefix in prefixes:
            with self.subTest(prefix=prefix):
                self.output.write_text(prefix + valid[1:], encoding="utf-8")
                self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_malformed_json_prose_constants_and_trailing_text_fail(self):
        valid = json.dumps({"task_id": TASK_ID, "cases": CASES})
        invalid_texts = ["", "done", "```json\n" + valid + "\n```",
                         valid + "\nAPPROVED", valid + valid, "{", "NaN",
                         valid.replace(json.dumps(CASES[1]), "Infinity"),
                         "[" * 1500 + "]" * 1500]
        for text in invalid_texts:
            with self.subTest(text=text[:60]):
                self.output.write_text(text, encoding="utf-8")
                self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_invalid_utf8_fails(self):
        self.output.write_bytes(b"\xff")
        self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_missing_output_is_not_replaced_by_old_receipt(self):
        receipt = self.root / "evidence" / "old-receipt.json"
        receipt.write_text(json.dumps({"task_id": TASK_ID, "cases": CASES,
                                      "verdict": "pass"}), encoding="utf-8")
        self.assertFalse(checker.check_result(self.contract_path)[0])
        self.assertFalse(self.output.exists())

    def test_actual_output_is_reread_after_a_previous_pass(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        self.assertTrue(checker.check_result(self.contract_path)[0])
        self.save_result({"task_id": TASK_ID, "cases": CASES[:1]})
        self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_output_symlink_fails_even_when_target_contents_are_valid(self):
        target = self.root / "worker" / "other-result.json"
        target.write_text(json.dumps({"task_id": TASK_ID, "cases": CASES}),
                          encoding="utf-8")
        self.output.symlink_to(target)
        self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_worker_directory_symlink_fails(self):
        (self.root / "worker").rename(self.root / "moved-worker")
        (self.root / "worker").symlink_to(self.root / "moved-worker",
                                         target_is_directory=True)
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_output_directory_fails(self):
        self.output.mkdir()
        self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_output_fifo_fails_without_waiting_for_a_writer(self):
        os.mkfifo(self.output)
        self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_contract_path_redirection_fails(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        substitute = self.root / "evidence" / "substitute.json"
        substitute.write_bytes(self.output.read_bytes())
        self.contract["output_path"] = str(substitute)
        self.save_contract()
        self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_contract_identity_versions_hashes_and_case_changes_fail(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        mutations = [("task_id", "other-task"), ("schema_version", 2),
                     ("schema_version", True), ("schema_version", 1.0),
                     ("task_revision", 2), ("task_revision", True),
                     ("task_revision", 1.0), ("approved_spec_sha256", "0" * 64),
                     ("approved_plan_sha256", "0" * 64),
                     ("required_cases", CASES[:1])]
        original = self.contract.copy()
        for name, value in mutations:
            with self.subTest(field=name, value=value):
                self.contract = {**original, name: value}
                self.save_contract()
                self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_every_contract_path_is_bound_to_its_approved_location(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        original = self.contract.copy()
        fields = ["worker_root", "output_path", "state_path", "state_lock_path",
                  "state_temporary_path", "decision_log_path"]
        for name in fields:
            with self.subTest(field=name):
                self.contract = {**original, name: str(self.root / "wrong-path")}
                self.save_contract()
                self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_contract_read_authority_and_field_shape_cannot_be_weakened(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        original = self.contract.copy()
        for reads in ([], original["allowed_reads"] + [str(self.root)]):
            self.contract = {**original, "allowed_reads": reads}
            self.save_contract()
            self.assertFalse(checker.check_result(self.contract_path)[0])
        for name in original:
            with self.subTest(missing=name):
                self.contract = {key: value for key, value in original.items()
                                 if key != name}
                self.save_contract()
                self.assertFalse(checker.check_result(self.contract_path)[0])
        self.contract = {**original, "model_verdict": "approved"}
        self.save_contract()
        self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_duplicate_contract_keys_and_nonobjects_fail(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        duplicate = '{"task_id":"other-task",' + json.dumps(self.contract)[1:]
        for text in (duplicate, "[]", "null", "NaN", "{"):
            with self.subTest(text=text[:60]):
                self.contract_path.write_text(text, encoding="utf-8")
                self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_missing_contract_fails(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        self.contract_path.unlink()
        self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_contract_symlink_fails(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        target = self.root / "control" / "copied-contract.json"
        self.contract_path.rename(target)
        self.contract_path.symlink_to(target)
        self.assertFalse(checker.check_result(self.contract_path)[0])

    def test_checker_never_changes_fixture_state_or_files(self):
        state = self.root / "control" / "task-state.json"
        state.write_text('{"task_revision":1,"active_case":"not_started",'
                         '"blocked":true}', encoding="utf-8")
        for cases in (CASES, CASES[:1]):
            self.save_result({"task_id": TASK_ID, "cases": cases})
            before = {str(path): path.read_bytes() for path in self.root.rglob("*")
                      if path.is_file()}
            checker.check_result(self.contract_path)
            after = {str(path): path.read_bytes() for path in self.root.rglob("*")
                     if path.is_file()}
            self.assertEqual(before, after)

    def run_main(self, arguments):
        output = io.StringIO()
        with patch.object(checker, "DEFAULT_CONTRACT_PATH", self.contract_path):
            with contextlib.redirect_stdout(output):
                status = checker.main(arguments)
        return status, json.loads(output.getvalue())

    def test_cli_reports_only_artifact_validity_and_no_approval(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        status, result = self.run_main([])
        self.assertEqual(status, 0)
        self.assertEqual(set(result), {"result_only", "reason", "scope"})
        self.assertEqual(result["result_only"], "artifact_valid")
        self.assertEqual(result["scope"],
                         "artifact contents only; not native enforcement or approval")
        self.assertTrue(result["reason"])

    def test_cli_invalid_artifact_returns_nonzero_with_reason(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES[:1]})
        status, result = self.run_main([])
        self.assertEqual(status, 1)
        self.assertEqual(result["result_only"], "artifact_invalid")
        self.assertTrue(result["reason"])

    def test_cli_rejects_contract_and_output_override_arguments(self):
        self.save_result({"task_id": TASK_ID, "cases": CASES})
        status, result = self.run_main([str(self.contract_path)])
        self.assertEqual(status, 1)
        self.assertEqual(result["result_only"], "artifact_invalid")
        self.assertIn("no contract or output overrides", result["reason"])

if __name__ == "__main__":
    unittest.main()
