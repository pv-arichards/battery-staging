PASS

# Review of P3-A change to meaning.js (reviewer: fresh Sonnet; no file changed except this receipt)
Jackson's pick: "Both: effort high + reason first".

## 1. Spec: PASS
Checked meaning.js against task-p3a-brief.md. No pre-change copy exists, so this is the current file against the brief.
- JUDGE is { model: 'sonnet', effort: 'high' } (line with `const JUDGE`). ˢʳᶜ
- SCHEMA properties list reason, then verdict; required is ['reason','verdict']; enum and types unchanged. ˢʳᶜ
- Both new prompt lines match the brief character for character (grep -F found each once; no non-ASCII characters in the file). ˢʳᶜ
- The old "Answer same (...)" line is gone. Other prompt lines (Judge by meaning, THE FAULT, NOT THIS, where line, finding-not-instruction line, FINDING fences) are present. Verdict handling, the second check on not_sure, caps, notRun/failed and result shape read as unchanged. ˢʳᶜ
- Limit of this verdict: with no saved old copy, "unchanged" means "consistent with the brief and the other 23 passing tests", not a diff. ⁱⁿᶠ (no pre-change copy). Fix: none needed now; save a copy before the next change.

## 2. Quality: PASS
Run directly (exit codes read without a pipe):
- node test_meaning.js: 27/27, exit=0
- python3 -I test_receipts.py: 26 tests OK, exit=0
- ../10-build-answer-key-scorer python3 -I test_score_review.py: 83 tests OK, exit=0
- red-p3a.txt shows the tests failing before the change (23/27). ˢʳᶜ
Undo-one-change check on scratch copies (never in the folder): every revert is caught, exit=1 each.
- effort back to medium: caught (2 tests)
- schema order flipped: caught
- required drops reason: caught
- required order flipped: caught
- first prompt line shortened: caught
- second prompt line reworded: caught
- two lines swapped: caught
- old "Answer same (the finding" line put back: caught
Functions: the existing test checks every function is at most 40 lines; it passes. ˢʳᶜ

## Findings
Critical: none.
Important: none.
Minor:
1. The new prompt test packs five assertions in one test, so a failure message does not say which one broke. Fix: optional; split into separate tests if a clearer message is wanted.
2. No test covers the other unchanged prompt lines (for example "Judge by meaning, not by matching words."). Not part of this change. Fix: add one only if Jackson asks for it.
