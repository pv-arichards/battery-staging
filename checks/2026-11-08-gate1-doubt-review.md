# Gate 1 doubt review (adversarial, fresh reviewer)

Date: 2026-11-08. Artifact: `pv-arichards/battery-harness/tools/gate_reviews.py` (110 lines) and `tools/test_gate_reviews.py` (99 lines), both read in full.
Rules read: `hooks.md` saved copy at `docs/specs/2026-11-05-bat-code-review-workflow/research_notes/sandbox/source-hooks.md` (matcher rules 273-337, input fields 735-785, exit codes 787-1037, PreToolUse 1745-1966, PostToolUse 2222-2275, PostToolUseFailure 2341-2402, SubagentStart 2602-2640).
Test run: the 10 tests pass (`python3 tools/test_gate_reviews.py -v`, Python 3.14.4). Passing is not the question; every finding below is something the tests do not catch.
Probes: piped JSON into the hook with GATE_DIR set inside `.../scratchpad/gate-review/` (scripts `h.sh`, dirs `g1`..`g26`, `gc`). No file edited. Label `ˢʳᶜ` = seen in a file or command output this session; `ⁱⁿᶠ` = not verified.
Wiring: no settings file names this hook (grep for `gate_reviews` finds only the two files, `run_train_tests.py:14` and `state.md:20`); `state.md:20` says "NOT switched on". So everything about how Claude Code runs it is untested in real use. ˢʳᶜ

Severity: HIGH = the gate can be passed or the session wrecked in ordinary use. MEDIUM = wrong answers in plausible cases. LOW = hygiene.

## HIGH

**H1. A failed log write on an edit silently lets the next helper start through.** `gate_reviews.py:75-79` writes the edit row, `:39-42` can raise, `:102-103` turns that into exit 2. On `PostToolUse` exit 2 does NOT block (hooks.md:1014: "Shows stderr to Claude; the tool already ran"), and the edit is never recorded. Probe U1: GATE_DIR unwritable at edit time gives `exit=2 ... PermissionError`; then the helper start on that same file gives `exit=0`. ˢʳᶜ The "fail closed" claim (docstring `:13`) only covers errors that happen on the helper start itself, not errors that lose the evidence earlier.
Fix: (a) on the helper start, refuse if the session log is missing or unreadable AND the session has run any tools (write a session-start row on first event so absence is detectable), or (b) stop trusting the log alone: at the helper start, `os.stat` every file the prompt names and refuse if its mtime is newer than the last logged run (works with no log at all, see M4). Add a test with an unwritable GATE_DIR.

**H2. Only exit code 2 blocks; every other failure lets the helper start.** Hooks.md:793 and :885 ("Exit code 1 ... is a non-blocking error"), :891 (a timed-out PreToolUse hook does not block), :916-961 (only `"onFailure": "block"` on a command hook, v2.1.295 or later, changes that). ˢʳᶜ The `try/except` at `:97-103` cannot help when Python does not start (missing `python3`, exit 127), when the script path is wrong, when it times out, or when `sys.stderr.write` fails at `:105` (outside the `try`, would end as exit 1). The settings snippet does not exist yet, so nothing sets `onFailure`.
Fix: ship the exact settings block with the artifact: `"onFailure": "block"` on the Agent group, an explicit `timeout`, absolute interpreter path; add a real-use test that points the hook at a missing script and shows the helper start is refused. Move `:105` inside a `try` that still returns 2.

**H3. The gate can be walked around by starting helpers another way.** The code only judges `tool_name == "Agent"` (`:85`). Hooks.md:1747 lists `Workflow` as its own tool name, and :2604 says a helper can be resumed (a message to an existing helper), neither of which is `Agent`. ˢʳᶜ I found no line in hooks.md saying Workflow-started helpers pass through an `Agent` PreToolUse call; `grep Workflow` returns only :1747 and :2819. So whether the Workflow tool bypasses the gate is `ⁱⁿᶠ`, and Jackson's own work order uses Workflow (memory file "Orchestrate, don't do hard work").
Fix: before wiring, capture a real PreToolUse payload for a Workflow run and a SendMessage resume. If they bypass: add them to the matcher (`Agent|Workflow|SendMessage`) and test the prompt/script/message text for named files by scanning every string in `tool_input` (`json.dumps(tool_input)`), not only `prompt` (`:86`).

**H4. "Run" detection is a substring guess that is both easy to fake and wrong on real runs.** `is_run` (`:45-49`) checks only whether a mark appears anywhere in the command, after a prefix list (`:24-27`). Probes (all `ˢʳᶜ`):
- T4 `true # probe` after the edit: helper start allowed. T5 `touch test_x`: allowed. T6 `cd /w && cat test_x.md`: allowed (the read-only prefix check only looks at the start).
- T7 `cat x && python3 -m unittest`: NOT counted (starts with `cat `), so a real run is refused.
- T8 `python3 tools/check_merge.py` (this repo's own checks) is not a run. T9 `npx vitest run`, `go test ./...`, `make test` are not runs.
- A failing run counts (test at `test_gate_reviews.py:64-67`); that includes a run that never started or broke on import, since `:80` takes any PostToolUseFailure for Bash. The docstring `:9-10` gives a reason, but no quoted ask from Jackson.
The marks list is labelled "(mine, for Jackson's review)" at `:24`; under AGENTS.md "You are never the client" it is a placeholder to cut and ask. Same for the unlabelled choices at `:68` (name match), `:62-69` (any run clears every file), and the failing-run rule.
Fix: ask Jackson what counts as a run (options: named scripts only; any command that names the changed file or a test that imports it; or a logged exit code of 0 or of an assertion failure only). Then match on the parsed first program and script path, not substrings, and log the exit information (`tool_response` / `error` first line `Exit code N`, hooks.md:2381-2384).

**H5. The gate asks for a "test or prototype run" on files that cannot have one, which pushes straight to H4's trick.** Repo rules require a fresh reviewer for plans, specs and research notes (AGENTS.md "Plans pass review in three drafts", root CLAUDE.md "checked by a separate agent"). Those files are written with Write, then named in the reviewer prompt, so `:68` refuses them until some command containing a mark runs. The honest way out is a fake run. Same for a brief file the main agent writes and tells the helper to read (the brief is the changed file, `:68`).
Fix: ask Jackson which kinds of file the gate covers. Options: code files only (by suffix); or any file, but let a script check (citation, quote, link checks the repo already has) count as a run once those are in the marks list. Add a test for a markdown plan and for a brief file.

## MEDIUM

**M1. Name matching: false refusals and misses.** `:68` does `basename in prompt` (plain substring). Probes: changed `/w/a.md`, prompt "Review the file data.md" gives exit 2 (T1); changed `/w/notes`, prompt "take notes of the findings" gives exit 2 (T2). Common names (`README.md`, `SKILL.md`, `index.md`) match any other file of that name. Misses: macOS default disks ignore case, but `:68` is case-sensitive: changed `/w/Fit-Analysis.md`, prompt `/w/fit-analysis.md` gives exit 0 (T3; whether this volume ignores case is `ⁱⁿᶠ`, `diskutil info /` not run). A prompt that names a folder ("everything under /w/sub/") or uses a wildcard is not matched (T10). `/tmp` versus `/private/tmp` is only rescued by the base-name fallback (T8-style probe U8).
Fix: pull path-like tokens from the prompt, compare `os.path.normcase(os.path.realpath(...))`, require word boundaries for bare names, and treat a named folder as naming every changed file under it. Tests for each.

**M2. Not every refusal is logged, against the contract.** Refusals in `main` (`:102-103`) never reach `refusals.jsonl`; the only `append` to it is `:90-91`. Probe T12: `garbage` input gives exit 2 and no gate directory at all. ˢʳᶜ The test at `test_gate_reviews.py:90-95` covers only the review-without-run path.
Fix: in the `except`, best-effort append `{gate:"gate-error", error, session, ts}` inside its own `try`, and still return 2. Test it.

**M3. One bad log line blocks every helper start for the rest of the session.** `rows()` (`:52-57`) parses every line without a guard. Probe U2: a truncated line gives `BLOCKED gate error: JSONDecodeError` for a prompt that names nothing. ˢʳᶜ The message does not say which file to fix. Rows missing `kind`/`path`/`ts` also raise (`:64-66`). (I could not reproduce partial lines from concurrency: 150 parallel hook runs gave 150 clean rows, probe `gc`; so the trigger would be a crash mid-write or hand edit.)
Fix: keep failing closed, but put the log path and the line number in the reason, and say how to clear it. Optionally tolerate only a last unterminated line.

**M4. The log is blind to everything that is not a Claude file tool, and to timing.** Stated in part at docstring `:14-15`. More: (a) Bash edits (`sed -i`, `cat >`, `git checkout`) and Jackson's own edits never log (hooks.md:2235-2236 says a PostToolUse `Edit|Write` hook does not fire when Bash rewrites the file) ˢʳᶜ, so an old "run after" row clears a file that changed since. (b) Timestamps are hook time (`:78`, `:83`), not tool start time: a test started before an edit and finished after it is logged as "after". (c) Edit and helper start in the same turn: PostToolUse for parallel calls fires concurrently (hooks.md:2405) ˢʳᶜ, so the helper's PreToolUse can run before the edit is written. My simulation (`gc`: 150 edit + 150 start processes launched together) let 92 starts through and refused 58; that shows the shape of the race, not Claude Code's real scheduling (`ⁱⁿᶠ`).
Fix: record a content hash (sha256) for each changed file at edit time and again at run time; refuse when the current hash differs from the hash at the last run. That removes the timestamp, the Bash-edit and the race problems together. Cheaper step: `os.stat` mtime check at the helper start (see H1).

**M5. Helper activity is counted as the main session.** The code never reads `agent_id` or `agent_type` (grep finds neither). Hooks.md:750-755 says those fields appear when "the hook fires inside a subagent", so these hooks do fire for helpers. ˢʳᶜ Result: a helper's own edits (for example a reviewer writing a receipt in `checks/`) become "files the main session changed", and a helper's test run clears the main session's edits. Contract says "a file the main session changed". Whether helpers share the parent `session_id` is `ⁱⁿᶠ` (not stated in the saved page).
Fix: capture a real helper payload; log `agent_id` on every row; count only rows with no `agent_id` (or an equal one). Add a test with `agent_id` set.

**M6. Session separation has holes.** `:36`: `str(session) or "no-session"`: `str(None)` is `"None"`, so the fallback is dead and every payload without a `session_id` shares `None.jsonl` (probe T11, file `g11/None.jsonl`). The `re.sub` makes `a.b`, `a_b` and `a/b` one session (probe U5: an edit in `a.b` refused a start in `a_b`). Real ids are likely UUIDs so exposure is low (`ⁱⁿᶠ`), but "keep sessions apart" is a contract line. Whether `session_id` survives resume, clear or compact is `ⁱⁿᶠ` (hooks.md:294 lists those as SessionStart reasons but does not say); if it changes, earlier edits are forgotten and the gate opens.
Fix: on a helper start, refuse when `session_id` is missing; build the file name from a hash of the id; test resume/clear with real payloads before wiring.

**M7. Log folder choice.** `:31` uses `GATE_DIR` unresolved: a relative value resolves against whatever directory the hook starts in. Probe U6: edit logged under one directory, helper start from another directory gives exit 0, so the log is split. ˢʳᶜ The default (`:32`) is built from `abspath(__file__)`, not `realpath`; the repo's rule "skills/agents live in battery-harness/.claude, linked into ~/.claude" (memory) suggests symlinked installs, where the folder would move (`ⁱⁿᶠ`, not tested). The default also writes `*.jsonl` into `jackson-richards/checks/`, the folder of check receipts, from every project the hook is wired into.
Fix: `os.path.realpath(os.path.abspath(...))` for both; ignore a relative GATE_DIR (refuse); move logs out of `checks/` or into a named subfolder documented in its index.

**M8. Path handling.** `:78` resolves a relative `file_path` or `notebook_path` against the hook's working folder (probe U7: `nb/a.ipynb` logged as `/nb/a.ipynb`). Hooks.md says paths are "always absolute" for Write, Edit and Read only (about line 1777 and :2252); NotebookEdit and MultiEdit are not named, and MultiEdit appears nowhere in the page (grep). ˢʳᶜ No `normcase`/`realpath` (see M1).
Fix: join with `payload["cwd"]`, realpath it, and drop `MultiEdit` from `CHANGING` unless a real payload proves it exists.

## LOW

- **L1.** Background Bash (`run_in_background`, hooks.md:779) is logged as a run when it is launched, before it has produced anything (`ⁱⁿᶠ` on exact PostToolUse timing). Fix: skip those commands or wait for completion.
- **L2.** Runs from `!` commands Jackson types, or from the Monitor tool, never log (hooks.md:390 says a `Bash` PostToolUse hook does not run for Monitor). A real test is refused. Fix: say so in the refusal message.
- **L3.** The refusal reason (`:88-89`) does not tell Claude which test command would count, so the likely next step is the H4 trick. Fix: print the marks, or the approved command, in the reason.
- **L4.** `:69` uses `>=` between two `time.time()` floats; a clock change makes order wrong. Use a counter in the row.
- **L5.** Logs grow forever and are read whole on every helper start (`:52-57`). Fix: one file per session is fine; add a cleanup note.

## Tests (`test_gate_reviews.py`)

- **T-1.** Fail-closed is tested only with the text `not json` (`:84-88`). Not tested: an error inside `handle` on a real helper payload, unwritable folder (H1), corrupt log (M3), non-object input, missing `session_id` (M6), missing script (H2).
- **T-2.** No test of "must not refuse helper starts that name no changed file" beyond one unrelated name (`:73-77`); no near-miss names (M1).
- **T-3.** Session isolation tested one way only (`:79-82`): no test that a second session's edit leaves the first session's starts alone.
- **T-4.** Payloads are hand-made (`:22-39`) with no `tool_use_id`, `cwd`, `permission_mode` or `agent_id`; none is a captured real payload, and nothing exercises the settings wiring. Root CLAUDE.md: "Tests must prove behavior in real use, not just pass." ˢʳᶜ
- **T-5.** No test names the Jackson ask it enforces (AGENTS.md "Test what Jackson asked for"): the file's header gives one quote for all ten. Tests `:64`, `:69`, `:53` rest on author choices (failing run counts, name-only match, run-before-edit) with no label.
- **T-6.** Hygiene: `setUp` makes a temp folder it never removes (`:17`); `:94` leaves a file open (ResourceWarning seen in the run output).

## What I could not break

- Concurrent appends: 150 parallel edit runs produced 150 well-formed rows and 58 refusal rows matching the 58 exit-2 results (`gc`). ˢʳᶜ
- Non-ASCII paths and a lone surrogate in a prompt under `LC_ALL=C`, `POSIX`, `ISO8859-1` on Python 3.14.4 did not make the hook fall open (U3, U4); an older Python might (`ⁱⁿᶠ`).
- Matcher string for the edit tools: `Write|Edit|MultiEdit|NotebookEdit` is the exact-list form (hooks.md:280), and `Agent` is the documented name (hooks.md:1747, fields `prompt` at :1921). ˢʳᶜ

## Order I would fix in

1. H2 + H1 (the gate must not open on its own failure), 2. H4 + H5 as questions to Jackson, 3. H3 after capturing real Workflow/SendMessage payloads, 4. M4's content-hash change (removes M4a-c and part of H1), 5. M2, M3, M5-M8, 6. tests T-1 to T-5 alongside each fix.
