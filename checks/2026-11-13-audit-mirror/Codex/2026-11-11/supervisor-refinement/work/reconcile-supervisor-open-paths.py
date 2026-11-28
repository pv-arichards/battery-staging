"""Reconcile documented requirements only; change OPEN-PATHS and its manifest metadata."""
from pathlib import Path
import hashlib
import json

ROOT = Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor')
OPEN = ROOT / 'OPEN-PATHS.md'
MANIFEST = ROOT / 'diagram-checks.json'
EXPECTED_OPEN = 'dbf7f62255c6780f8810cb546ba6645e2f975d7b46b36d205cd63f20966ef4d4'
EXPECTED_MANIFEST = '0ea158ea65d26d5c5c10b612f4cef03840c4b609350284ae6220ef98287b4868'
SPEC = Path('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md')
AGENTS = ROOT.parent / 'AGENTS.md'


def sha(content):
    return hashlib.sha256(content).hexdigest()


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError(f'Expected one edit anchor: {old}')
    return text.replace(old, new, 1)


def reconcile(original):
    old = '| G5 | Exact work-chunk definitions and other escalation cases remain open. The same-error repeat after clear, checked correction now triggers immediate takeover. | Preserve that confirmed trigger; clarify only remaining cases and prove that the real host applies it. Do not import vendor retry counts. |'
    new = '| G5 | Battery already defines a piece as one problem or one small change in one file; the same-error repeat after a clear, checked correction triggers immediate takeover. Host-event mapping and uncovered cases remain unproved. | Map that existing piece definition and the accepted checkpoint cadence to actual host events; prove immediate takeover and identify any uncovered cases. No new chunk-size question or vendor retry count is implied. |'
    updated = replace_once(original, old, new)
    old = '| G12 | Repeated corrections/reviews could loop without useful progress. | Define client-approved escalation and meaningful-progress criteria; retain failed checks as failures, not activity evidence. |'
    new = '| G12 | Repeated corrections/reviews could loop without useful progress; existing takeover, useful-progress and named-review escalation rules already apply. | Map those rules to worker, supervisor and reviewer cases; retain failed checks as failures. No new global retry count is adopted; prove correct stopping and legitimate completion through separately authorized checks. |'
    updated = replace_once(updated, old, new)
    old = 'Every guard is proposed and locally unproved because this work is documentation, not implementation. ⁱⁿᶠ Fix: obtain the remaining intent decisions and separately authorized capability/acceptance proof; retain each unresolved branch until then.'
    new = 'Settled obligations come from SPEC and Battery rules; proposed mechanisms and their enforcement remain unproved. The guard column does not adopt an implementation: G11 destination-enforced duplicate prevention, for example, remains a candidate mechanism. Sources: SPEC, “Required operating contract” and “Open work; no default decisions”; OPERATING-RESEARCH.md, “Future scenarios to account for.” ˢʳᶜ'
    return replace_once(updated, old, new) + f'''
## Requirement reconciliation — 2026-11-11

G5 uses Battery's existing piece definition, not a new client choice. G12 uses the accepted immediate-takeover trigger, SPEC's useful-progress criteria and the existing named-review escalation rules; their review limits are not a new global retry counter. Sources: [Battery AGENTS](../AGENTS.md), “Small pieces, never the whole thing at once” and “Plans pass review in three rounds at most”; [SPEC]({SPEC}), “Settled client answers” and “Monitoring coverage inherited from the main specification.” ˢʳᶜ

This bounded G1–G13 reconciliation identified researchable capability, readiness, model-effectiveness and skill-applicability work, plus empirical enforcement proof held by the current no-run/no-build boundary. It demonstrated no additional missing client-intent decision; that does not establish that all possible future choices are settled. ⁱⁿᶠ Fix: continue authorized source/applicability work, preserve proof holds and surface a client choice only when the record and factual investigation leave one unresolved.

## Accepted future evaluation requirements

The source is [SPEC, “Settled client answers”]({SPEC}#settled-client-answers), under these exact decision labels:

- “Order-swapped evaluation — confirmed 2026-11-11”: compare A/B and B/A with fixed evidence and requirements; retain both original judgments and check independently established outcomes. ˢʳᶜ
- “Supervisor change comparison — confirmed 2026-11-11”: compare proposed/current checks on identical correct and incorrect cases against client requirements and independently established outcomes; report changed judgments and mistakes in either version, and disclose a missing baseline. ˢʳᶜ
- “History-length evaluation — confirmed 2026-11-11”: compare shorter/longer histories while preserving governing instructions and evidence; check their inventory, retain results, check independently established outcomes and investigate alternative explanations. ˢʳᶜ

These accepted requirements authorize no model/test runs, build, implementation, activation, check replacement, recovery-rule changes or routine double review. They adopt no confidence averaging, thresholds or arbitrary context limits; effectiveness remains unproved. Source: each decision's explicit boundary in SPEC, “Settled client answers.” ˢʳᶜ
'''


def main():
    original, original_manifest = OPEN.read_bytes(), MANIFEST.read_bytes()
    assert sha(original) == EXPECTED_OPEN, 'OPEN-PATHS changed; re-read before patching'
    assert sha(original_manifest) == EXPECTED_MANIFEST, 'Manifest changed; re-read before patching'
    source, rules = SPEC.read_text(), AGENTS.read_text()
    for label in ('Order-swapped evaluation — confirmed 2026-11-11:', 'Supervisor change comparison — confirmed 2026-11-11:', 'History-length evaluation — confirmed 2026-11-11:'):
        assert source.count(label) == 1, f'Missing or ambiguous accepted decision: {label}'
    assert 'one piece is one problem or one small change in one file' in rules
    manifest = json.loads(original_manifest)
    for name, expected in manifest['sha256'].items():
        assert sha((ROOT / name).read_bytes()) == expected, f'Stale recorded fingerprint: {name}'
    updated = reconcile(original.decode()).encode()
    assert len(updated.decode().splitlines()) < 500
    after = json.loads(original_manifest)
    after['sha256']['OPEN-PATHS.md'] = sha(updated)
    after['documentation_metadata_refresh'] = 'G5/G12 and bounded G1–G13 requirement/proof classification reconciled; three accepted future evaluation requirements recorded. Only OPEN-PATHS fingerprint metadata refreshed. Drawing sources and prior graph/render checks unchanged; no runtime or formal-review claim added.'
    allowed = json.loads(json.dumps(after))
    allowed['sha256']['OPEN-PATHS.md'] = manifest['sha256']['OPEN-PATHS.md']
    allowed['documentation_metadata_refresh'] = manifest['documentation_metadata_refresh']
    assert allowed == manifest, 'Unexpected manifest change'
    assert OPEN.read_bytes() == original and MANIFEST.read_bytes() == original_manifest, 'Concurrent target change'
    OPEN.write_bytes(updated)
    MANIFEST.write_text(json.dumps(after, indent=2) + '\n')
    assert OPEN.read_bytes() == updated
    assert json.loads(MANIFEST.read_text()) == after
    assert sha(OPEN.read_bytes()) == after['sha256']['OPEN-PATHS.md']
    for name, expected in manifest['sha256'].items():
        if name != 'OPEN-PATHS.md':
            assert sha((ROOT / name).read_bytes()) == expected, f'Other documented file changed: {name}'
    print('PASS: two documentation files updated and read back; drawing sources/checks unchanged; no runtime proof claimed.')


if __name__ == '__main__':
    main()
