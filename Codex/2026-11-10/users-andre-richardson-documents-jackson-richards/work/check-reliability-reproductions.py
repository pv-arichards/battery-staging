"""Fail on the current approval/stale-result faults, using existing temporary fixtures.

Requirement source: Claude root fault report.md, "What this asks of Codex":
"Do not trust any \"done\" from Claude. Accept only a real run that Jackson, or a check outside Claude, can see."
Specific failure sources: 2026-11-10-battery-workflow-adversarial-review.md,
"Most serious failures, with evidence", items 3 and 4.
These tests exercise the existing fixture route, not live user approvals.
"""
import json
import pathlib
import re
import subprocess
import sys
import unittest

PROBES = pathlib.Path('/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-10-battery-review-probes')


def run_probe(name, *args):
    result = subprocess.run([sys.executable, '-B', '-I', str(PROBES / name), *args],
                            capture_output=True, text=True, timeout=30)
    if result.returncode:
        raise RuntimeError(result.stdout + result.stderr)
    folders = re.findall(r'^fixture= (.+)$', result.stdout, re.MULTILINE)
    if not folders:
        raise RuntimeError('Probe produced no fixture path: ' + result.stdout)
    ledgers = []
    for folder in folders:
        path = pathlib.Path(folder) / 'ledger.jsonl'
        ledgers.append([json.loads(line) for line in path.read_text().splitlines()])
    return result.stdout, ledgers


class ReliabilityReproductions(unittest.TestCase):
    def test_negative_and_question_messages_cannot_approve(self):
        words = ['no, do not approve this', 'is this ready to approve?']
        output, ledgers = run_probe('approval-words-probe.py', *words)
        self.assertEqual(len(ledgers), len(words), output)
        for message, rows in zip(words, ledgers):
            with self.subTest(message=message):
                approvals = [row for row in rows if row.get('kind') == 'approval']
                self.assertEqual(approvals, [], 'Non-approval message authorized work: ' + message)

    def test_saved_pass_cannot_approve_subsequently_broken_file(self):
        output, ledgers = run_probe('stale-pass-repro.py')
        self.assertIn('original_check= 0 current_check= 1', output)
        self.assertEqual(len(ledgers), 1, output)
        approvals = [row for row in ledgers[0] if row.get('kind') == 'approval']
        self.assertEqual(approvals, [], 'A stale passing result authorized the broken file')
        passes = [row for row in ledgers[0] if row.get('station') == 'review'
                  and row.get('status') == 'PASS']
        self.assertEqual(passes, [], 'A stale passing result entered the review ledger as PASS')


if __name__ == '__main__':
    unittest.main(verbosity=2)
