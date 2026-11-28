# Receipt: review of receipts.py (task 1b-3)
Reviewer: one pass, scratch copies only (scratchpad rv/ with sibling layout). Real files untouched.
File: .../subagents/15-build-meaning-check/receipts.py. Brief: task-1b-3-brief.md rules 1-7.
Ran: scratch copy of test_receipts.py gives 21 tests OK (this session). Probes run on scratch: duplicate key in one result, junk fields, NaN, missing folder, file mode, pre-existing odd entries.

Verdict: spec PASS (rules 1-7 and both controller rulings met; empty list creates the file, strict shape checks exit 2). Quality APPROVED, with the Important items below recommended.

## Critical
None. Every path that writes happens after all checks and the whole merge are done; a bad shape, a conflict or an inconsistent entry (deciding verdict vs answers, second without not_sure, not_sure without second) exits before any write. Verified: duplicate key with two different entries in one result gives CONFLICT, exit 1, no file created. An existing saved entry is never replaced: merge only adds absent keys, and equal entries are left alone.

## Important
1. Lost update between two runs at once. receipts.py reads the file, merges, then renames, with no lock; two runs started together can both read the old file and the later rename drops the first run's new verdicts (an already saved verdict vanishes). Evidence: load_receipts and write_atomic in save, no lock call. Fix: take an exclusive lock (fcntl.flock on a lock file beside the receipts) around read-merge-write, or state in the docstring that runs must be one at a time. Not run as a test (reasoned from code), so inf.
2. Write failure is a raw traceback with exit 1. A missing folder for RECEIPTS (probe: nodir/x.json) raises FileNotFoundError from mkstemp, which main does not catch (only ValueError); exit 1 collides with the meaning of "conflict or cut short". Nothing partial is left, but the caller cannot tell. Fix: catch OSError in main around save and print "CANNOT WRITE: ..." with exit 2.

## Minor
1. No fsync of the temporary file before os.replace in write_atomic: a power loss could leave an empty receipts file. Fix: fh.flush(); os.fsync(fh.fileno()) before the rename.
2. File mode changes: mkstemp makes mode 0600; probe showed an existing 0644 file became 0600 after a save. Symlinked RECEIPTS is replaced by a plain file. Fix: copy the old mode with os.chmod, resolve with os.path.realpath.
3. Saved answer bodies are not checked beyond the verdict word: reason may be missing, a number, or carry extra keys (probe: reason 5 and junk saved); NaN is saved as invalid JSON (probe). Fix: require reason to be text and reject non-finite numbers (json.load parse_constant raising).
4. Existing receipts are not checked for soundness: only "object of objects". An already saved inconsistent entry is kept and rewritten unchanged when another key is added. Fix: run check on existing entries too, or leave as is and say so in the docstring.
5. Equality is whole-entry including reason text, and an existing entry lacking the "second" key reads as CONFLICT against the same verdict with second null (probe: nosecond gave exit 1 CONFLICT q). Rule 2 says identical, so this follows the brief, but a rerun of meaning.js with different wording of the same verdict will conflict. Flag for the controller; Fix if wanted: compare verdict only, or fill a missing second as null before comparing.
6. A killed run can leave a stray .receipts-*.tmp file in the folder.

Counts: Critical 0, Important 2, Minor 6.
