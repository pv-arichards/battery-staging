# Fact-check receipt: collector handoff claims, second pass (full reads)

**Suggested save path:** `jackson-richards/checks/2026-11-12-HHMM-collector-handoff-claims-v2.md`. I have Read only and no clock, so the coordinator fills in HHMM and saves it.

This supersedes my first report. I executed nothing, and every "ran OK" below comes from reading output files, not from running them. The first report's "unhashed files" note (the review-manifest packet's hash coverage) is corrected under claim 4 below.

## Read coverage

All paths are under `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-skill-compatibility/`.

| File | Lines read | Coverage |
|---|---|---|
| `work/…/harvest_his_words.py` | 1–400, 401–765 (764 code lines) | **Entire** |
| `outputs/COLLECTOR-FOLLOWUP.diff` | 1–400 (first pass), 400–507 | **Entire** (the last hunk ends with 3 lines of context) |
| `work/…/test_harvest_codex.py` | 1–150 (first pass), 151–600, 601–1050, 1051–1258 | **Entire** |
| `work/…/test_harvest_his_words.py` | 1–40 (first pass), 41–490, 491–629 | **Entire** |
| `COLLECTOR-HANDOFF-FILES.json` and `COLLECTOR-HANDOFF-CHECK-OUTPUT.txt` | all | Entire (new this pass) |
| The other 9 listed files | all | Entire (first pass) |

**Still omitted or unavailable:**
- The canonical baseline file, so I cannot compare it against the diff header's `canonical-baseline`.
- Any recomputation of hashes or byte counts.
- `workflow.js`, `AGENTS.md`, the skills and the run trace (not on my list).
- The public Codex sources the code cites (`item_metadata.rs`, `models.rs`, issue 58450, `types.rs`). I cannot fetch them.
- Any runtime execution.

**Spot-check that the diff matches the source:** `CACHE_VERSION = 12`, `route_line`, `claude_flaw`, `decode_line` and `finish_log` agree between the two. I did not compare them line by line.

## Evidence classes used below

- **Static consistency** means files agree with each other when read.
- **Recorded runtime** means an output file shows a test run.
- **Historical self-report** means a receipt boolean written by the producer.

## Claims table

| Claim | Verdict | URL (local path) | Verbatim excerpt | Fix |
|---|---|---|---|---|
| 1. "The handoff is prepared." | **Holds** (static), with the limit "prepared, not accepted" | `outputs/COLLECTOR-CLAUDE-HANDOFF.md`; `outputs/COLLECTOR-HANDOFF-FILES.json`; `outputs/COLLECTOR-HANDOFF-LOCAL-VERIFICATION.json` | Handoff: "Handoff preparation is verified separately; it does not assert all ten compact-readiness gates passed." Local verification: "This is handoff preparation, not acceptance." Files manifest: `"file": ".../COLLECTOR-CLAUDE-HANDOFF.md", "sha256": "bb3459954fe6edb753a5b77a62708dc38b21dea5de4d221e60e09483bc937b71", "bytes": 9720` | Keep the claim. Add: "prepared, not accepted; the repair is unreviewed and the canonical Codex harvest is still broken." |
| 2a. "A fresh Sonnet checker found no blocking handoff issues" | **Overstated** | `outputs/COLLECTOR-HANDOFF-CHECKER-RECEIPT.json` | "NO BLOCKING HANDOFF FINDINGS". Its limits: "I did not open the candidate code, the test files, the synthetic test output, `AGENTS.md`, the skills, `workflow.js` or the run trace." And: "I did not recompute hashes, byte counts or line counts." | Reword: "A Sonnet checker (`claude-sonnet-5-5` per its receipt) read five handoff files and reported no blocking findings, with five non-blocking notes. It did not read the paste text, `COLLECTOR-HANDOFF-FILES.json`, the code or the tests." Drop "fresh", because freshness is not evidenced; the receipt shows only a model ID and a read list. |
| 2b. "the full suite passed **147 tests** this turn" | **Count holds; "this turn" still unverified** | `outputs/COLLECTOR-HANDOFF-CHECK-OUTPUT.txt`; `work/…/COLLECTOR-SYNTHETIC-FINAL-TESTS.txt`; `work/…/COLLECTOR-SYNTHETIC-FINAL-CHECK.json` | Check output: "Ran 147 tests in 3.067s". Final tests: "Ran 147 tests in 2.463s". Check JSON: `"tests_run": 147, "failures": 0, "errors": 0, "skipped": 0` | Say "147 tests passed in recorded runs, with no date or command in the output files". Add "mechanical evidence only". See the counting note below. |
| 3. "Nothing is installed; the normal review remains stopped pending your direct Claude message." | **Holds as a consistent historical self-report; live state unverified** | `outputs/COLLECTOR-HANDOFF-LOCAL-VERIFICATION.json`; `outputs/COLLECTOR-FOLLOWUP-REVIEW-MANIFEST.json`; handoff line 79 | `"normal_review_restarted": false`, `"installation_performed": false`. Manifest: "2026-11-11-9eb30f66 remains stopped; no retry/resume/pass fabricated." Handoff: "No review restart or installation was performed to prepare this handoff." | Say "the receipts record…". I cannot inspect the live filesystem or trace (no Bash, no trace access). |
| 4a. "It points Claude to the checked handoff" | **Overstated on "checked", holds on "points"** | `outputs/COLLECTOR-CLAUDE-PASTE.txt`; checker receipt; `outputs/COLLECTOR-HANDOFF-FILES.json` | Paste: "Read /Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-skill-compatibility/outputs/COLLECTOR-CLAUDE-HANDOFF.md and follow its bounded handoff." Files manifest: `"file": ".../COLLECTOR-CLAUDE-PASTE.txt", "sha256": "9e9923f112a2d7329e0a69a2d05ea24299b6261b3b41466e499668bec9409d96", "bytes": 659` | Say "points to the handoff file that the checker read; the paste itself and the hash manifest were not read by the checker." Add a pointer to `COLLECTOR-HANDOFF-FILES.json` in the handoff, otherwise Claude has no instruction to verify the handoff's own hash. |
| 4b. "preserves the normal review, Copilot and separate installation approval" | **Holds** (my direct read of the paste), with one apparent contradiction reconciled below | `outputs/COLLECTOR-CLAUDE-PASTE.txt` | "I authorize one fresh normal collector review from station 4 for train 2026-11-11-9eb30f66." And: "Keep the existing 40-helper limit, run the full test suite, preserve Copilot and separate installation approval, and stop if the normal train refuses." | Add a carve-out to the paste's "do not read or share real conversation evidence" (see reconciliation 2). |

**Test counting for 2b.**
- In `COLLECTOR-HANDOFF-CHECK-OUTPUT.txt`, lines 1–190 hold 95 two-line Codex test entries. Lines 191–254 hold 52 `test_harvest_his_words` entries, with the resource warnings inside them. 95 + 52 = 147, matching "Ran 147".
- In `COLLECTOR-SYNTHETIC-FINAL-TESTS.txt`, the file `test_harvest_his_words` appears first (52 entries) and `test_harvest_codex` second (95 entries). The two outputs list modules in different order and show different run times (2.463s vs 3.067s). So at least two executions exist.
- Neither file records the command or a timestamp. The "newer" output's `test_harvest_codex`-first order is consistent with the `discover -p 'test_harvest*.py'` command in the args, but I cannot prove it.
- The "newer" output also prints `ResourceWarning: unclosed file` for the old test file's `open(self.out).read()` calls. Those are warnings, not failures.

**Hash coverage correction (supersedes the first report's "unhashed" note).**
- `COLLECTOR-HANDOFF-FILES.json` hashes the handoff, args, helper instructions, review manifest and paste.
- It does not hash itself, the diff, the local-verification JSON, the checker receipt or the check output.
- `COLLECTOR-FOLLOWUP-REVIEW-MANIFEST.json` hashes the five data files only.
- The checker did not read the handoff-files manifest. Its "four files unhashed" note was accurate for the five files it read.
- I cannot recompute any hash. `handoff_file_hashes_match: true` is therefore a self-report.

## Reconciling the apparent contradictions

1. **Step 1 reads the Battery files and run trace before step 2's "read only" list.**
   - Helper instructions line 3 and handoff step 8 say train instructions and tools are "governing machinery, not extra review data". That resolves it for instructions and tools.
   - It does not explicitly cover the run trace.
   - Handoff line 68 forbids neighboring raw logs, which the trace is not, but the trace is not clearly allowed to helpers either.
   - **Residual ambiguity:** the handoff should say the coordinator may read the trace and helpers may not.
2. **The paste's "do not read or share real conversation evidence" against its request to record the message via "the canonical approval reader".**
   - Handoff line 27 says the reader "scans Claude roots; a direct typed user message … is required".
   - The reconciling reading is that the prohibition covers review data and sharing with helpers or Copilot, not the approval reader's read of the one typed message.
   - The paste does not say this. **Fix:** add "except the canonical approval reader's read of this message".
3. **Helper instructions mention "newtest helpers", but the args list no `newtest` role.**
   - Local verification says `"newtest_is_jx_fixer_call_label": true`.
   - That reconciles the checker's non-blocking note, but it is a self-report.
   - I did not read `workflow.js`, so it stays unverified.
4. **"approved three-file source packet" against the five-file manifest.**
   - The manifest authority line reads "A13 permits the approved source plus derived code/tests and synthetic results".
   - Five files are three code/test files plus two synthetic results, so that is plausible.
   - The A13 approval itself is not available to me. Still unverified.
5. **Step 7 calls `--append-subagent-system-prompt-file` "verified", while the step itself requires inspecting actual child activity.**
   - Nothing I read shows the mechanism was verified.
   - **Fix:** reword to "to be verified".
6. **Handoff line 19 ("carry existing report-rerun permission forward") against the paste's "separate installation approval".** These are different trains and gates. No contradiction.

## Code and test audit findings

These are static observations. I ran nothing.

**F1. Possible sub-second ordering defect (untested, not executed).**
- `create_time_iso` (lines 341–359) strips trailing zeros and omits the fraction for whole seconds, for example `…:15Z` or `…:20.1Z`.
- `collect_messages` finishes with `out.sort()` (line 624), a plain string sort over `(ts, src, t, session)`.
- String order puts `…15.5Z` before `…15Z`, and `…20.123Z` before `…20.1Z`, because `.` is less than `Z`. That inverts the true time order.
- Outer log timestamps are millisecond format, so mixed sources inside one second could also invert.
- No test puts two `create_time` messages in the same second.
- The requirement "oldest first / preserve original timestamps" is exposed to this.
- **Fix:** sort on `parse_since(ts)` with the string as tie-break, and add a same-second test.
- **Status:** still unverified at runtime, but the logic follows directly from the code.

**F2. Claude-path behavior changes that the handoff's "without losing existing Claude behavior" and "Preserved legacy Claude behavior" labels understate.**
- The diff shows `-  with open(path, encoding="utf-8", errors="ignore") as f:` replaced by strict byte decoding. Bad bytes now make a line damaged and the run INCOMPLETE.
- A Claude message with a missing or unreadable timestamp was formerly kept with `d.get("timestamp", "")` and is now refused. The diff shows the line `-                entries.append([d.get("timestamp", ""), src, t, session])`.
- Duplicate detection formerly folded whitespace with `-            text_key = re.sub(r"\s+", " ", t)` and now compares exact text.
- These changes are fail-closed and arguably consistent with "exact whole text".
- They are covered only by new tests (`Utf8DamageTests`, `ClaudeExactnessTests`, `ExactDuplicateTests`).
- Several of those are tagged "CR1+CR2" or "CR3" rather than "Preventive choice". I cannot tell from the files whether the whitespace and UTF-8 rules were stated client requirements.
- **Fix:** list these three Claude-path changes explicitly in the handoff and tag them as scope-adjacent choices for the reviewer.

**F3. Permissive or disjunctive assertions (no weakened existing tests seen).**
- `assertWholeOrRefused` accepts either "kept whole" or "refused and incomplete".
- `test_malformed_reserved_wrappers_are_incomplete` and `test_mixed_or_unknown_content_is_incomplete` only assert `assertLost` when no rows appear.
- `test_agent_created_thread_multi_answer_picker_is_still_not_split` and `test_multi_answer_picker_is_never_split` check only that individual answers are absent. They would pass if the message were silently dropped with `complete` true.
- `test_a_user_message_with_no_usable_time_is_incomplete` has `assertTrue(not rows or not rep["complete"])` before a stricter `assertLost`. That is fine.
- **Fix:** make the picker tests assert `assertLost` or an exact output.

**F4. Tests coupled to implementation constants.**
- Examples: `assertGreater(h.CACHE_VERSION, 5)` and `assertGreater(h.CACHE_VERSION, 8)`.
- `test_a_poisoned_entry_from_any_earlier_parser_version_is_re_read` covers versions 1–8 only. The loader compares `v == CACHE_VERSION`, so versions 9–11 also re-read.
- The 64-digit fraction and mocked `get_int_max_str_digits=50` tests encode a design choice, not a client requirement.
- The suite also has many behavior-level tests: CLI exit code 3, INCOMPLETE on stderr, per-log gating and `--since` boundaries.
- The mix means the suite is not purely mirroring the code, but part of it is.

**F5. "Regression tests, written BEFORE the fix".**
- That is the docstring of `test_harvest_codex.py`.
- The file also contains later `create_time`, UTF-8, surrogate and precision tests, plus `CACHE_VERSION` 12 coupling.
- I cannot verify ordering. At best the statement applies to the original subset.
- **Fix:** remove or qualify the docstring.

**F6. Module-under-test provenance.**
- `PYTHONPATH` exposes the canonical `tools/` directory, which contains a module of the same name.
- Tests do `sys.path.insert(0, scratch dir)` and run the CLI by the scratch path, so the candidate should be imported.
- No output prints `h.__file__`.
- The Codex-support tests would fail against the canonical collector, so passing them is strong indirect evidence that the candidate was used.
- **Fix:** add a test asserting `h.__file__` is the scratch path.

**F7. Python-version portability.**
- The nine-digit and 64-digit fraction tests depend on `datetime.fromisoformat` accepting more than 6 fractional digits (Python 3.11+).
- The mock tests use `mock.patch.object(sys, "get_int_max_str_digits")`, which requires that attribute.
- The recorded runs passed, but the interpreter version is not recorded.
- **Status:** unverified for Battery's `python3`.

**F8. Unverified external schema claims.**
- The code cites `item_metadata.rs`, `models.rs`, the `agent_created_thread` label ("publicly documented"), issue 58450 and `types.rs`.
- The acceptance logic rests on these.
- I cannot fetch them within my boundary. **Still unverified.**
- **Fix:** keep the "unknown historical provenance is not proven human" fail-closed stance, and have the reviewer open the sources.

**F9. Receipts and self-asserted booleans.**
- `existing_tests_unchanged`, `canonical_sources_unchanged` and `stopped_review_packet_unchanged` come from the producer.
- I have no baseline to compare. Still unverified.

**F10. Receipt facts I could check statically.**
- Candidate length is 764 lines, matching `"lines": 764` in the args.
- Test file length is 1258 lines, matching the handoff.
- `functions_over_40_lines: []` is consistent. The longest function, `harvest`, is about 38 lines including its docstring.

**F11. Outcome versus metric.**
- The 147 passes are synthetic.
- Real-message checks were "performed locally but … NOT supplied for Claude review or independent verification" (handoff line 13).
- The user-visible outcome (the collector accepting real Codex approvals) is therefore not independently evidenced.
- The handoff discloses this. The answer's claim 2 states the number without that qualifier.

## What I tried to break

- **Claim 2 count.**
  - I counted entries in both test-output files: 95 + 52 = 147 in each.
  - I looked for a mismatch with the receipts and found none.
  - I looked for dates or commands to bind the run to "this turn" and found none.
  - I noticed the two outputs differ in module order and duration. That shows at least two runs, but they are undated.
- **Claim 2 "fresh checker".**
  - I looked for anything beyond a model ID and a read list. Nothing proves independence or newness.
  - The checker's own limits show a narrow scope, and it never saw the code, the tests or the hash manifest.
- **Claim 3.**
  - I looked for any record of a resume, install or pass. Three files say none occurred.
  - I could not check live state.
  - Note that HANDOFF-FILES.json and the local-verification JSON do not hash or reference the final test output, so a later change would not show up there.
- **Claim 4.**
  - I read the paste against the handoff.
  - It preserves Copilot and separate installation approval, but one clause ("do not read … real conversation evidence") conflicts with the approval-reader step unless carved out.
  - The paste was not in the checker's read list.
- **Hash manifests.**
  - I retracted my first-pass "unhashed" note because `HANDOFF-FILES.json` exists.
  - It is not referenced by the handoff or paste, and I cannot recompute its hashes.
- **Whole-code audit.**
  - I walked the fail-closed paths: conflict handling, mixed provenance, picker wrappers, create_time range and sign handling, and cache version.
  - I found F1 (sort order) as a genuine static defect candidate and F2 as undisclosed Claude behavior changes.
- **Weakened tests or assertions.**
  - In what I read, I saw no deleted or skipped tests and no `skip` decorators.
  - The existing test file reads as an ordinary suite, but I have no baseline.
  - New tests have permissive branches (F3). This is a snapshot observation, not a proof of absence.
- **Boundary relabeling.**
  - The tests use temp HOME or explicit roots, and the CLI tests pass `-I` and use temp paths.
  - I saw no read of real home directories in the tests.
  - The one canonical dependency is `copilot_check`, imported via `PYTHONPATH`. Its test replaces the harvest path with a fake.
- **Metric versus outcome.** The 147 passes are mechanical. The real-log outcome is unchecked and the handoff says so.

**Overall:**
- **Holds:** claims 1, 3 (as a self-report) and 4b.
- **Overstated:** 2a and 4a. "This turn" in 2b is still unverified.
- **Not evidenced:** the handoff does not establish that the repair is correct, only that the packet and mechanical tests are consistent.
- **Open items:** F1, F2, F3, F6 and F8 remain before any acceptance. None of this is a motive judgment; these are observed practices in the files, plus things I could not verify.
