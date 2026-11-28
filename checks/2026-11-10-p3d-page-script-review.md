PASS

# P3-D review: calibration_page.py and test_calibration_page.py
Folder: /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/17-proof-run
Reviewer: fresh task reviewer. Changed no file except this receipt. Attacks ran on copies in the scratchpad folder.

## Verdict 1, spec: PASS
- Run `python3 -I test_calibration_page.py; echo exit=$?` gave 13 tests OK, exit=0 (ˢʳᶜ, run this turn). red-p3d.txt shows 9 of 13 failed before the script existed, exit=1 (ˢʳᶜ).
- Fields shown match the brief: set, item, file and line, finding, fault, not-this or "(none)", deciding verdict, first answer reason, second answer when present (ˢʳᶜ, page built from the real files, entries 1 to 4).
- Exit 2 on unreadable input, key with no pair, pair with no verdict, complete not true, bad usage: covered by tests that pass (ˢʳᶜ).
- Pair key and "Jackson marks: right / wrong" line: neither weakens the check. The marks line is not checked, so Jackson can mark the page and check still passes. Per-entry block matching is stricter than the brief's whole-page substring match: swapping a reason or fault between entries fails (attacks A, G, H, all exit=1).

## Verdict 2, quality: wrong pages that PASS check (exit 0)
Method: built the page from ../16-steadiness-test/candidates.json + run1-meaning.json, edited copies, ran `check`.
Failed correctly (exit 1): reasons swapped between entries 1 and 2 (A); reasons swapped 3 and 4 (H); faults swapped 1 and 2 (G); entry 4 verdict word changed not_same to same (B).
Wrongly passed (exit 0):
- C: `- Deciding verdict: same (WRONG: really not_same)` passes.
- D: reason with ` NOT.` appended to the end passes.
- J: fault text with `, NOT` appended passes.
- F: a second, contradicting `- Deciding verdict:` line in the same entry passes.
- K: a duplicated `- Key:` line passes.
- I: entry 2 heading deleted and a fake `## 5. extra` heading added: passes (entry 2 fields merge into entry 1's block, count still 4).
- E: entries 1 and 2 swapped in order and renumbered: passes (harmless to content).

## Findings
Important 1: check matches each field by substring (`f"- {label}: {want}" in block`, function missing_in_page), so extra text after a correct field passes (C, D, J, F). This is the exact route for a verdict word to be altered and still pass. Fix: compare whole lines: split the block into lines and require `"- Label: want"` to equal one line exactly, and require each label to appear once per block (rejects F).
Important 2: a malformed input crashes instead of exit 2. A verdict with no `first` gives `KeyError: 'first'` and exit 1 (from check, exit=1; from build, traceback). In check, exit 1 means "page does not match", so a crash looks like a mismatch, against the brief (unreadable input = exit 2). Fix: in expected_fields and load_pair_set, catch KeyError and TypeError and raise Bad with the key name; add a test for it.
Important 3: duplicate verdict keys build without error (5 entries for 4 pairs, entry shown twice) and check passes. Fix: in load_pair_set, raise Bad if `len(verdict_keys) != len(verdicts)`; same for duplicate pair keys (the dict by_key hides them).
Minor 1: I (heading deleted, fake heading added) passes. Fix: after Important 1, also require each block's heading number to match its position and the block's Key to be unique across blocks.
Minor 2: test file leaves a file open (`json.load(open(self.m1))`, ResourceWarning seen in the red run). Fix: use `with open`.
Minor 3: the tests have no case for text appended to a field, which would have caught Important 1. Fix: add one (reason + " NOT" must give exit 1).

## Readability for Jackson (page built from the real files)
Mostly plain, but not enough for a non-technical reader:
- Each entry starts with a 64-character key. It is noise for him. Fix: keep the key in the check but show only the first 8 characters, or move it to a small last line.
- The verdicts are shown as `same` and `not_same`, with an underscore, and nothing says what they mean or what he is marking right or wrong. Fix: add a short intro: "The checker compared a finding to a known fault. 'same' = it says they are the same problem; 'not_same' = different. Mark right if you agree."
- Entries 2 and 3 have the same heading (known-fail-writing M3) with different findings; he cannot tell them apart by heading. Fix: add the file line to the heading, for example "## 3. M3 (release-plan.md line 17)".
- "Not this" shows "(none)" or a long run-id sentence ("the smoke run's false credit, run wf_0770fcc2-bbd") that is the harness's own wording. Fix: put a one-line plain label above it, for example "Known wrong match to watch for".
