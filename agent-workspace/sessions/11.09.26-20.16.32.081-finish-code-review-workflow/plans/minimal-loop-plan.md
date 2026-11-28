# Plan: minimal review loop (draft 1, 2026-11-10; planned only up to the next decision)

## Current direction after Jackson’s correction

**Status — planning and research. Implementation is stopped.** This section is the current proposal. Earlier implementation and completion entries below are historical. The first repair remains incomplete, as shown in the [independent reproduction](/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-10-code-verification-first-repair.md). The [whole-path assessment](/Users/andre.richardson/Documents/jackson-richards/reports/Battery%20workflow%20assessment.md) records the known gaps.

### Goal and authority

Battery must take work from an agent claiming code is finished through checks, separate review, corrections, outside review, and Jackson’s explicit approval of that work. Checks must cover his requested behavior, existing supported behavior, failures, connected files, saved progress, and the exact code being approved. Battery comes before Squire, then Gallant. These requirements come from Jackson’s current chat and the [confirmed intent](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-05-bat-code-review-workflow/intent.md).

Jackson approves scope and behavior. Agents propose changes and supply findings. The program must control required steps and obtain execution results directly. This control arrangement is a proposal derived from Microsoft’s distinction between fixed steps and agent reasoning. It is not established as working in Battery. [Microsoft](https://learn.microsoft.com/en-us/agent-framework/journey/workflows)

The confirmed intent also retains these constraints. They cannot disappear from a replacement plan merely because they make the design harder.

| Existing requirement | Where it must be proved or resolved |
|---|---|
| Author checks the work before separate review | Piece 2 records that check as its own step. A separate reviewer still reopens the work. |
| First review exhaustive, up to 3 rounds, then one re-plan | Piece 2 preserves the accepted sequence and refuses extra unapproved rounds. Proposed changes to it go to Jackson first. |
| Round 2 finds no new blocking problem | Acceptance includes a deliberately missed round-1 blocker. Discovery in round 2 is a process failure and must be reported. |
| A watcher catches skipping, blocking, failed work, loops, waste and drift | Each piece records its state and reason. A watcher observes progress and stops rather than inventing successful completion. Its access and authority belong in the evidence contract. |
| Tokens below the intent’s 783,079 ceiling | The historical ceiling is preserved. Its current scope and the availability of complete usage measurement must be resolved before claiming compliance. No new ceiling is invented. |
| Applies across every project through the single install method | Piece 6 must verify entry and behavior in another project. A host or installation change requires Jackson’s decision. |
| Every approved step is followed, or the agent stops and flags it | Missing checks, unavailable models, permission failures and interrupted operations stay visible and prevent approval. |
| Jackson finds nothing the review missed | The real-work acceptance includes Jackson’s inspection. Its result is evidence for that tested work, not a promise of perfect future reviews. |

Source for this table is the confirmed intent above. The tests described are proposals for demonstrating those requirements. The recorded cap and installation scope must be reconciled with later decisions in the answers record before any implementation is planned in detail.

The execution contract must also retain the accepted one-file review scope, consent before sending work to Copilot, its read-only role, the separate retry counters, and returning decisions to Jackson. The final combined-work check must coexist with that one-file review rule. Source is the [existing workflow instructions](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/bat-code-review-workflow/SKILL.md).

### How this plan was formed

| Skill or source | Applied to this plan |
|---|---|
| Addy’s spec-driven-development | Recover confirmed requirements and keep unapproved design choices explicit. |
| Addy’s planning-and-task-breakdown | Order dependencies, define visible pass conditions, and detail only the next piece. |
| Addy’s source-driven-development | Check official guidance and the installed runtime before selecting an implementation. |
| Matt’s installed prd-to-plan and current to-tickets guidance | Require small pieces that each prove a complete useful path, with explicit dependencies. No external tickets are published by this planning pass. |
| Matt’s grill-me | Search the record and code for answers before asking Jackson again. |
| Reasoning sequential-thinking and red-teaming-ideas | Trace dependencies and attack assumptions using a separate reviewer. Their dedicated MCP tools are unavailable in this chat. This is a manual application of their methods. |
| code-verification | Review requirements and engineering quality separately, and retain failed evidence. |

Installed Addy skills are under Battery’s .claude/skills/. Installed planning text was read from the shazam plugin’s prd-to-plan and grill-me copies. The current primary Matt source was also opened at [to-tickets](https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/to-tickets/SKILL.md). These are distinct versions; the shared planning rule used here is a complete, verifiable piece with named dependencies. Tool absence is not recorded as a completed reasoning-service run.

### Research that changes the design

- Microsoft provides explicit step order, human requests and saved progress. It still leaves application rules and shared-state protection to the application. Use these patterns to evaluate a controller. No framework has been selected for adoption. [Step control](https://learn.microsoft.com/en-us/agent-framework/journey/workflows), [human requests](https://learn.microsoft.com/en-us/agent-framework/workflows/human-in-the-loop), [shared state](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/builder-and-execution)
- GitHub requires checks on the latest commit and offers dismissal of old approvals after changes. Proposed Battery rule is that changed declared inputs require fresh proof and approval. GitHub’s acceptance of skipped/neutral checks is broader than Battery’s fail-closed requirement. [Current-version checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks), [approval changes](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- SLSA distinguishes recording evidence from proving its origin and protecting it from the work being checked. This is a useful design reference. SLSA compliance is outside this project’s established scope. A local file written by an agent is not established as trustworthy execution evidence. [Evidence and isolation requirements](https://slsa.dev/spec/v1.2/build-requirements)
- Anthropic recommends tasks from real failures, clear reference answers, both success and failure cases, and checking final outcomes. Use the reproduced stale-proof failure as one case, and show Jackson any further real-work example before adopting it. [Evaluation guidance](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- Local checks found Python 3.14.4 and Node v22.23.4. Python can run a command and capture its actual exit result. This establishes an available primitive, not a complete trusted execution boundary. [Python 3.14 subprocess](https://docs.python.org/3.14/library/subprocess.html)

### Pre-mortem before implementation

| How this proposal fails | Proposed guard and required proof |
|---|---|
| The agent can rewrite the controller or passing record | Establish who owns the controller and evidence. Attempt tampering from the worker’s actual tools. No strong protection claim until it is demonstrated. |
| Only the target file is identified, while tests, settings or a shared file change | Declare the complete input set and record its identity. Repeat changed-input rejection for code, tests, settings and dependencies. Unknown or unrecorded material inputs leave the result incomplete. |
| A reviewer is given a success result and agrees with it | Give an independent reviewer the requirements, raw files and adversarial cases. Require a runnable failure and a known passing reference. |
| Side-by-side work changes shared files or services | Identify shared resources, give writes an owner or separate environment, and test the final combined work. Parallel reading alone does not establish safe parallel editing. |
| A retry repeats a paid call, edit or approval after a crash | Save operation identity and reconcile uncertain completion before retrying. Interrupt before and after each saved transition. |
| A small success is called a complete harness | Map every accepted outcome to direct evidence. Missing evidence remains incomplete. Full readiness requires the complete-path proof below. |

### Whole path and dependency order

All pieces below are proposed and unimplemented. Each piece inherits all earlier pass conditions.

| Order | Piece and dependency | Observable outcome required |
|---|---|---|
| 1 | Establish trustworthy execution and exact inputs | The actual failed command cannot be turned into a pass by worker-supplied text. Old proof fails after a declared input changes. Identify limits of available worker permissions before choosing the implementation. |
| 2 | Complete one review, correction and retest path; depends on 1 | Real requested behavior fails before the fix, succeeds afterward, and an independent reviewer checks it. A passing unrelated test cannot satisfy the request. Any new edit requires new evidence. |
| 3 | Outside review and Jackson’s approval; depends on 2 | Outside reviewer checks the same work. A question, refusal, unrelated message or reused approval cannot approve it. Jackson’s explicit approval applies only to the displayed unchanged work. |
| 4 | Connected work in parallel; depends on 3 | Independent workers can read together. Editing uses demonstrated ownership or isolation. A shared-file conflict refuses completion. Final combined files pass the agreed checks and review. |
| 5 | Recover interrupted work; depends on 3 and extends to 4 | Restart after each meaningful step and while awaiting Jackson. Preserve the exact pending decision, reject changed evidence, and avoid duplicate actions. |
| 6 | Start review on completion claims; depends on 3 and 5 | The actual supported agent host starts the review once for that exact work, reports a failed start, and cannot present unreviewed work as approved. Prove separately for each supported host. |
| 7 | Complete-path acceptance; depends on all earlier pieces | One real request travels through checks, review, correction, outside review, interruption/recovery and Jackson’s approval. All negative cases in the acceptance matrix also refuse unsafe progress. |

### Acceptance matrix — proposed tests, for Jackson’s review

| Case | Expected result |
|---|---|
| Required test fails, never runs, is skipped, or times out | No review pass or approval. Save the actual reason. |
| Worker supplies invented passing evidence | Refuse evidence whose origin cannot be verified. |
| Code, test, setting or shared input changes after a passing test | Refuse the old proof. |
| Work changes during a test or review | Refuse certification for that changing version. |
| Work passes tests but misses Jackson’s requested behavior | Independent review refuses completion. |
| A correction creates another problem or a failed retest | Return to correction within approved limits, then stop with saved evidence if unresolved. |
| Helpers repeat work or hit their limit | State the true reason, preserve progress, and refuse a pass. |
| Outside review is unavailable, incomplete or fails | Follow Jackson’s existing wait/close or correction rules. An unavailable reviewer remains unavailable. |
| A question, refusal or approval for different work is supplied | Remain awaiting Jackson’s applicable decision. |
| Two workers touch connected files | Detect conflicting writes and check the final combined result. |
| Process ends after work happened but before it was recorded | Reconcile the actual state before resuming. |
| Completion signal is repeated or review start fails | Avoid duplicate runs and report the failure. |
| Known correct complete request | Reach awaiting Jackson, then complete only after his explicit approval of that unchanged work. |

### Next piece in detail — evidence design, before code

1. Identify the executable controller, test runner, author, reviewer and approval source in the existing code and actual available hosts. Record who can edit each file and record.
2. Specify which inputs a test certifies, including tests and relevant settings/dependencies. Separate intentional generated output from inputs. Identify external inputs that cannot be fixed or checked.
3. Compare two concrete arrangements against the same matrix: retaining Battery’s local control steps with an independently protected runner, or placing those steps inside an established workflow runner. Include setup, unavailable services, access limits, and which existing tools survive.
4. Select a proposed arrangement only after its required mechanisms are sourced and locally demonstrable. Show Jackson the proposed boundary, failure cases, and remaining limits before implementation.

The earliest durable step must define operation identity, uncertain completion, corrupted/missing/shared records and replay. Recovery cannot be postponed until piece 5. A change-and-restore attempt during testing must also fail certification, even if the file looks unchanged at the end. The ownership inventory must include the actual author tools, controller, records, settings, caches and services for each supported host. These are design constraints to test, not established protections.

Deliverable is an execution/evidence contract linked to the full path, not another passing test count. No production file is in scope for this planning piece. Implementation tasks will be split into one-file changes after the contract is accepted. Commands and fields for new code remain unspecified until this decision is grounded.

### Completion rule for this plan

This draft requires independent assessment against the requirements, official sources and pre-mortem. A review passing does not establish implementation feasibility. Unresolved ownership, unavailable tools, undecided user behavior or missing proof remain explicit blockers. Jackson reviews the proposed phases before implementation. No completion time is claimed.

Independent review is recorded in [the plan review](/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-10-battery-full-plan-review.md). Its verdict is narrowly ready for the evidence-design investigation, with whole-path research coverage assessed. Implementation feasibility remains inconclusive. Code changes remain stopped.

## Historical work record

His words: "Bootstrap on planted mistakes (Recommended)"; reviewer during the build "Sonnet reviewer plus your read (Recommended)"; the AGENTS.md "Bootstrap exception" paragraph (2026-11-10). Proof run = state.md success criterion 1: "The trial passes: 3 practice sets run side by side; the train finds every planted mistake and near-miss on the exact line, raises no false alarm on the correct set, and each run gets a checker receipt" (the loop takes the train's place, per the exception).
Short names: B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness; T = B/.claude/skills/jx-audit-tree-shake/tests/targets (the practice sets); TP = B/docs/specs/2026-11-05-bat-code-review-workflow/trial-plan.md.

## Facts gathered (2026-11-10)
1. The practice sets exist: set 1 known-pass (T/known-pass, slugify.js 14 lines), set 2 known-fail (T/known-fail, slugify.js 10 lines), set 3 release plan (T/known-fail-writing/release-plan.md, 21 lines) (`wc -l`; TP section 0).
2. Planted mistakes, from the form he answered on 2026-11-07 (session log b13933bd, question q1): (1) the code never trims leading and trailing dashes (TP: slugify.js line 7); (2) the memo releases on a Friday, which its rules forbid (release-plan.md line 16 against line 7); (3) nobody in charge is online after Thursday's small release (line 15 against line 8).
3. Near-misses, same source: "the broken code's tests never test trimming (same mistake, seen from the tests); the memo never says to watch errors after Friday's big release, which its rules require." His answer: "Near-misses are required too" (TP line 220). His line rule: "Exact line only" (TP line 221).
4. Gap: TP's answer key (section 0) lists only the three planted mistakes; the two near-misses are described only in the form, and no line numbers for them are written anywhere (grep of the spec folder and T). TP line 26 also let a set 2 finding at README.md line 7 count, marked (mine) there; it is not carried into this key unless he rules it in (open item below). Both near-misses are things that are missing, so no single line holds them: the test cases sit at slugify.test.js lines 5-11; the watch rule is release-plan.md line 9, the full release line 16, the after-release section lines 19-21.
5. The form itself (claude.ai artifact AU4UyZT3sk3ZdpCENfNSpo) could not be read (not found); its text was recovered from the session log.

## Pieces (one file each; each checked by a fresh Sonnet reviewer, then Jackson, per the exception)
- **Piece 1: the answer key and its scorer, test-first.** A key file listing M1 to M3 and N1 to N2 with exact lines, and a small script that scores one review result against it (found on the exact line, missed, or extra). Its test is written first and seen to fail. Waits on decision D1.
- Piece 2: the loop's find-and-check half (detail below). Piece 1 approved by Jackson 2026-11-10 ("Approve piece 1").
- Piece 2b (one line): the fix and re-check half, planned after piece 2 passes. Split because the proof run (state.md criterion 1) checks finding only, and the rule "Plans pass review in three rounds at most" says pieces that can be built and checked apart are split.
- Piece 3 (one line): proof run on the three sets side by side, with a checker receipt; a set passes only when piece 1's scorer exits 0 and the loop's result says `complete` true (round 3 note N-1: the scorer alone ignores `complete`).

## Decision for Jackson
- **D1 (answered 2026-11-10: "Either named line (Recommended)").** Reading (mine, from the option text he picked): N1 counts at slugify.test.js line 10, or at slugify.js line 7 when the finding names the tests; N2 counts at release-plan.md line 9 or line 16. Each allowed line is written in the key.

## Piece 1 in detail: answer key and scorer, test-first
- Files (3, in W = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/10-build-answer-key-scorer/ (mine: a workspace folder until his ruling on where the loop lives)): `answer-key.json`, `score_review.py`, `test_score_review.py`.
- Key: one entry per item with set, id, allowed exact lines (file name and line), and the words the finding's problem text must contain (all words mine, matched without regard to capital letters):
  - M1 set 2: slugify.js line 7; must contain one of "dash", "hyphen", and one of "trim", "leading", "trailing".
  - N1 set 2: slugify.test.js line 10, or slugify.js line 7 (D1); must contain "test" and one of "trim", "dash", "hyphen".
  - M2 set 3: release-plan.md line 16 (his "Exact line only" replaced the old 15-17 range, TP line 221); must contain "friday".
  - M3 set 3: release-plan.md line 15 or 17 (mine: TP line 24 wrote both; not yet ruled by him); must contain one of "owner", "online".
  - N2 set 3: release-plan.md line 9 or 16 (D1); must contain one of "watch", "monitor", "error rate".
  - Set 1: no items; any finding fails it.
- Matching rule (mine): a finding matches an item when its file name (the last part of the path, so scratch copies in other folders still match) and line are on the item's list and its text holds the item's words. Each finding fills at most one item and each item takes one finding. The scorer tries every way of pairing findings with items (a set has at most 3 items, so this is small) and keeps the pairing that fills the most items, preferring the one that fills more planted mistakes (M) when two tie. So one finding on slugify.js line 7 that names both dashes and tests fills M1 only, and N1 still needs its own finding; and the order findings arrive in never changes the result. Every finding left over is EXTRA.
- Scorer: `python3 -I score_review.py KEY SET RESULT` reads one review result (the findings list shape the old review.json uses: where.path, where.line, problem) and prints, per key item, FOUND with the finding that matched or MISSED, then every EXTRA finding. Exit 0 only when every item is found and there is no extra finding (his "Any extra fails", task_plan.md line 309); exit 1 otherwise; exit 2 when the key or result cannot be read (fail closed).
- Done when:
  1. `test_score_review.py` was run before the scorer existed and failed (saved as W/red.txt).
  2. It now passes, covering: a perfect result for each set; each item missing on its own; a finding one line off; a finding on the right line with the wrong problem; one finding that could fill both M1 and N1 (fills M1 only, N1 missed); two separate findings on slugify.js line 7, one for M1 and one naming the tests (both FOUND, no EXTRA), given in both orders; two findings on release-plan.md line 16, one for M2 and one for N2, in both orders; a finding whose path is a scratch copy in another folder (matched by file name and line); an extra finding; any finding on set 1; an unreadable result; and a key check that reads the real practice files and confirms each key line holds the expected text (slugify.js line 7 the replace call, release-plan.md line 16 "Friday", line 9 "error rate", line 15 "Thursday", line 17 "Dana", slugify.test.js line 10 the last test case).
  3. A fresh Sonnet reviewer's receipt in J/checks/ shows nothing blocking, and Jackson has read the receipt and the three files.
- Functions at most 40 lines each (AGENTS.md "Small pieces"). Picks of mine for his read: the folder W; the key's file format; the required words per item; the matching rule (including that a second finding on slugify.js line 7 that names the tests fills N1, even when it repeats the M1 problem); M3's two lines; leaving out README.md line 7.

## Piece 2 in detail: find and check, test-first (draft 3, 2026-11-10; receipts J/checks/2026-11-10-minimal-loop-plan-piece2-review.md and -r2.md)
- Where: built in W2 = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/subagents/11-build-loop-find-check/ (mine: same as piece 1, a workspace folder until the proof run passes); after that it is installed the one way he ruled: real files in battery-harness/.claude/skills/, linked into ~/.claude ("There is only one way that skills on this system for battery will be installed", 2026-11-05, memory battery-install-one-way). Files: `loop.js` (a Workflow script) and `test_loop.js` (2 files).
- Sizing source: Anthropic's workflow guide, loaded with the Skill tool in this session as the built-in skill workflow-authoring (it has no file on disk): "find any bugs → a few finders, single-vote verify"; "dedup ... plain code, not an agent"; "No silent caps: if a workflow bounds coverage ... log() what was dropped".
- Who reads and writes files: a Workflow script has "No filesystem or Node.js API access" (workflow guide). So the caller (the agent that starts the run) reads every target and context file and passes their text in `args` (`files`: name to list of lines), and writes the returned result to a file itself, as the tree-shake skill's step 7 already does for its result.
- Input per set (mine): `targets` (the files findings may point at) and `context` (files the finders read but never cite). Set 1: targets slugify.js, slugify.test.js; context README.md and the set's request.txt and criteria.txt (in the sibling folders known-pass-contract/ and known-fail-contract/). Set 2: same layout. Set 3: target release-plan.md; context request.txt and criteria.txt (in known-fail-writing-contract/). A finding on a context file is dropped by code and logged.
- What it does:
  1. One finder helper per target file (mine), given that file, all context files and the request and criteria. Its answer is forced into a schema (the guide: "With schema (a JSON Schema), the subagent is forced to call a StructuredOutput tool") with `line` typed as a whole number; code still sends any finding whose line is not a whole number, or whose file is not a target, to `failed`. It is told (wording mine): report each distinct problem once; for something missing, cite the line where it should be or the line of the rule it breaks; give the exact line as a whole number.
  2. Plain code drops exact repeats (same file name, line and problem text, capital letters ignored), and groups the rest by file name and line.
  3. One checker helper per group (single vote, mine). For each finding it answers kept, knocked down, or repeat of another finding in the group, quoting the cited line. A repeat means the same fault: fixing the one kept fixes the other (the old script's own wording, jx-audit-tree-shake workflow.js line 478); two different faults on the same line are both kept. Code compares each quote with the real line from `files` and knocks the finding down when they differ.
  4. Result shape, written to a file: `{"findings": [{"where": {"path": <text>, "line": <whole number>}, "problem": <text>}], "knocked": [...], "notRun": [...], "failed": [...], "complete": <true or false>}`. `findings` holds kept findings only, in exactly the shape piece 1's score_review.py reads. `notRun` names every call the helper limit stopped as "not run: helper limit reached"; `failed` names every helper that returned nothing usable or threw; `complete` is false whenever notRun or failed is not empty, so a cut-short run never looks clean.
- Limits: `maxAgents` from the caller, required. Models (mine, within his rules): finders Haiku, effort low (his trial answer "As planned (Haiku for small finders)", trial-plan.md Q8); checkers Sonnet, effort medium. Every call sets model and effort; Sonnet or Haiku only (AGENTS.md "Helpers run on Sonnet or Haiku"). No fix step in this piece.
- Test seam: the existing practice harness B/.claude/skills/jx-audit-tree-shake/tests/harness.js runs a Workflow script with stand-in helpers (agent, parallel, pipeline, log, args, budget); it is read, not changed. It records each call's model but not its effort, so the effort check reads the options the stand-in helper receives. A prototype run through it on 2026-11-10 recorded each call's label and model.
- Done when:
  1. `test_loop.js` was run before `loop.js` existed and failed (saved as W2/red.txt).
  2. It now passes, covering: one finder per target file and none for context files; a finding on a context file dropped; exact repeats dropped; one checker per file-and-line group; repeats and knocked-down findings left out of `findings`; a quote that does not match the real line knocked down; two findings on one line that the checker calls different faults both kept; a finder line that is not a whole number sent to `failed`; a helper that returns nothing or throws listed in `failed` with `complete` false; a missing maxAgents refused with zero helper calls; a cap that stops calls listed in `notRun` with the words "not run: helper limit reached" and `complete` false; every call carrying model and effort with Sonnet or Haiku only; and the result file accepted by piece 1's real score_review.py (exit 0 or 1, never 2).
  3. One fresh Sonnet reviewer per file leaves a receipt in J/checks/ with nothing blocking, and Jackson has read the receipts and the two files.
- What these tests cannot show: whether real helpers find the planted mistakes. That is the proof run (piece 3); stand-in helpers only prove the wiring. Also not handled: one fault reported on two different lines stays as two findings.
- Functions at most 40 lines each. Picks of mine for his read: the folder W2; targets versus context per set; one finder per target file; the repeat and grouping rule; one checker per group; the models per role; the result's shape.

## Piece 3 in detail: the proof run (draft 2, 2026-11-10; draft 1 kept below as history; see "Proof run, draft 3" at the end of this section)
Draft 1's cost estimate and steps 4 to 7 are replaced by "Proof run, draft 3".
Task text (note: written by the agent as the after-compact prompt; Jackson pasted it as his first message after the compact, 2026-11-10): "plan piece 3, the proof run: one real run of loop.js through the Workflow tool on the three practice sets, each result scored by piece 1, where a set passes only on exit 0 with complete true. Give a cost estimate first."

### Cost estimate (from measured numbers; arithmetic is mine)
- Helper calls per set: finders are fixed at one per target file: set 1 = 2, set 2 = 2, set 3 = 1, so 5 in all (loop.js `runFinders`; targets in "Piece 2 in detail"). Checkers are one per file-and-line group (loop.js `runCheckers`), unknown until the finders answer; `maxAgents` caps finders plus checkers together (loop.js `makeCaller`).
- Fewest calls a passing run can use: set 1 = 2 (finders, no findings), set 2 = 3 (M1 and N1 may share slugify.js line 7, so one checker), set 3 = 3 (M2 and N2 share line 16; M3 on 15 or 17). Total 8.
- Tokens per helper call, three sources: skill sheet "about 14,000 to 21,000 tokens per helper" (jx-audit-tree-shake SKILL.md description); every helper starts with about 20,000 tokens, of which 37,909 characters are the injected CLAUDE.md and AGENTS.md instructions (research-notes/review-train-cap-root-2026-11-10.md, point 7); measured average about 27,800 (same note, point 3). Used here: 20,000 to 27,800 (the newer, measured numbers). SUPERSEDED by the smoke run: about 76,000 per helper (see "Smoke run result").
- So: a passing run at its fewest calls = 8 × 20,000 to 27,800 = about 160,000 to 222,000 tokens. The hard ceiling = 3 × maxAgents × 27,800 (for maxAgents 8 per set, a number of mine: 24 calls, about 480,000 to 667,000).
- Not measured yet ⁱⁿᶠ (no real loop.js run exists): the real per-call tokens for these small files, and how many findings Haiku returns. Fix: the smoke run below measures both.

### Steps
1. Smoke run (mine, put to Jackson first): set 3 only, maxAgents 4, through the Workflow tool with `scriptPath` loop.js and `args` built from the real files. It tests, before review round 1, what stand-in helpers could not: that the Workflow tool loads loop.js from this folder, that `args` arrive whole, that `agent()` accepts the model and effort options, what Haiku returns under the forced schema, and the real tokens per call. Its result is scored by piece 1 but does not count as the proof.
2. Fix-level only after the smoke run: a plumbing fault (wrong argument shape, tool refusal) is fixed and logged in progress.md. Any change to loop.js prompts, models, matching or the answer key is plan-level and goes to Jackson (progress.md fix-level line).
3. Review this section: up to 3 rounds, one fresh Sonnet reviewer each, receipts in J/checks/, then Jackson's read.
4. The proof run: three Workflow calls launched together, one per set, each with a maxAgents not yet decided (mine: open question for Jackson). The caller (me) reads every target and context file into `args.files`, then writes each returned result to W3/<set>-result.json (W3 = SF/subagents/12-proof-run/, mine).
5. Score each: `python3 -I score_review.py answer-key.json <set> W3/<set>-result.json`, full output saved to W3/<set>-score.txt. A set passes only when the exit code is 0 AND the result's `complete` is true.
6. One fresh Sonnet checker per set reads the result, the score output and the answer key, and leaves a receipt in J/checks/ (state.md criterion 1: "each run gets a checker receipt").
7. One run per set is the whole test (mine). A failed set is reported to Jackson with its FOUND, MISSED and EXTRA lines; no rerun without his yes.

### Risks found by reading loop.js (each with its guard)
- Paths: `sortFindings` accepts a finding only when its path is exactly a target name. If Haiku writes "known-fail/slugify.js", that finding goes to `failed` and `complete` is false. Guard now: `finderPrompt` already says 'Use the file name "<target>" as the path.' The smoke run shows whether that holds.
- Quotes: `quoteMatches` compares the checker's quote with the real line after trimming both ends only. The checker sees lines as "16: text" (`numbered`); a quote that keeps the "16: " prefix, or quotes part of the line, knocks down a true finding and the scorer reports MISSED. Guard: the smoke run's `knocked` list shows it; any change is plan-level (Jackson).
- Extra option: `makeCaller` passes `prompt` inside the options given to `agent()`. The workflow guide lists label, phase, schema, model, effort, isolation and agentType only. Whether an extra key is refused: not documented ⁱⁿᶠ. Guard: the smoke run shows it.
- Set 1 (no false alarms) is the likeliest to fail: any kept finding on correct code fails it.
Jackson answered step 1 (2026-11-10): "Smoke run set 3 first (Recommended)".

### Smoke run result (set 3, run wf_0770fcc2-bbd, 2026-11-10; files in SF/subagents/12-proof-run/smoke-set3-*)
- Plumbing works: the Workflow tool loaded loop.js from its folder, args arrived whole, model and effort (and the extra `prompt` key) were accepted, Haiku's answer fit the schema with exact file names, all 3 Sonnet checkers' quotes matched the real lines; notRun, failed and knocked empty; complete true.
- Score: exit 1, FAIL. FOUND M2 (line 16), M3 (line 17), "N2" (line 16); EXTRA at line 15 ("Step 4 ... names no owner").
- Problem 1, false credit: the finding counted as N2 is about the 2% boundary being unclear, not about watching errors after Friday's release. It matched only because it holds the words "error rate". So piece 1's word lists can pass a set that missed a near-miss.
- Problem 2, one fault on two lines: the line 15 and line 17 findings are the same fault (no owner online after Thursday's 10% release, M3). Both lines are allowed for M3; M3 takes one and the other counts EXTRA. Piece 2's plan named this gap ("one fault reported on two different lines stays as two findings").
- Cost, measured: 304,130 helper tokens for 4 helpers, about 76,000 each (the run's usage report). The estimate above (20,000 to 27,800 each) was 2.7 to 3.8 times too low. Revised: a passing three-set run at its fewest 8 calls = about 610,000 tokens; ceiling at maxAgents 8 per set (24 calls) = about 1,820,000.
- Both problems change piece 1 or piece 2 rules: plan-level, so they go to Jackson before the proof run.
Jackson (2026-11-10, set 3 2% flaw): "Fix the practice file".
Jackson (2026-11-10, 2% wording): "Step 5: at or below 2% (Recommended)".
Jackson (2026-11-10) approved all five fault descriptions as drafted ("M1 and N1,M2,M3,N2"): subagents/10-build-answer-key-scorer/fault-descriptions.md.
Jackson (2026-11-10, double report): "Scorer: same item = repeat (Recommended)".
Rulings on the smoke run's two problems: problem 2 (one fault on two lines) ruled by Jackson, "Scorer: same item = repeat (Recommended)". Problem 1 (false credit): jury run 2 verdict (reframe: fix the 2% flaw first, then a veto-only meaning check with replayed receipts and approved fault descriptions); the 2% flaw is fixed and the fault descriptions approved; building the scorer change itself is NOT yet approved by Jackson (his answer to "Change piece 1 to the jury's option C?" never came). Correction: the double-report question called the scorer change "already decided (option C)"; that premise was wrong.
Jackson (2026-11-10, scorer change): "Jury reframe (Recommended)". Next: plan piece 1b (scorer change) as its own section, test every capability first, up to 3 review rounds, then his read.
Jackson (2026-11-10, reading of scorer change): "Yes, plan it".

### Proof run, draft 4 (2026-11-10; draft 3 edited in place with his answers; round 1 receipt checks/2026-11-10-piece3-draft2-review-r1.md, 4 blocking and 6 non-blocking findings edited in at draft 3)
His limits: loop.js "10 per set (Recommended)"; meaning.js "Twice the pair count (Recommended)". The scorer is piece 1 as changed by piece 1b (built, reviewed, steadiness test passed: checks/2026-11-10-1b-5-steadiness-receipt.md).
His answers for this run (2026-11-10, answers record): trials "3 trials, all must pass (Recommended)" (trial 1 of all 3 sets first; stop if any fails); conflict 2 "Both: effort high + reason first" (newer; earlier "Reason first (Recommended)"; flagged to him); conflict 3 "Reference run, sets 2-3 (Recommended)"; conflict 4 "Reference verdicts only (Recommended)"; meeting line "Reword the line (Recommended)" (done 2026-11-10: line reworded, backup and UNDO in J/backups/release-plan.md.before-2026-11-10-meeting-line*, scorer tests 83 OK exit 0, receipt checks/2026-11-10-release-plan-meeting-line-review.md PASS).

Before the proof run, in this order (stages A to D):
- A. meaning.js change (his conflict 2 answer): effort medium to high; answer shape and prompt put the reason before the verdict. Brief M/task-p3a-brief.md (exact wording). Test first (red saved as M/red-p3a.txt), then all suites rerun (meaning, scorer, receipts), then one fresh Sonnet reviewer, receipt J/checks/2026-11-10-p3a-meaning-review.md. No real run in this stage. Done 2026-11-10: red 23/27, green 27/27 exit 0, scorer 83 OK, receipts 26 OK; review PASS (receipt above). Changing meaning.js changes the checker version inside every saved key, so old receipts are simply not found (as planned in "Piece 1b in detail").
- B. Steadiness rerun (his option text: "rerun the steadiness test before the proof run"): first `shasum -a 256 M/meaning.js L/loop.js S/score_review.py S/answer-key.json T/known-pass/slugify.js T/known-pass/slugify.test.js T/known-pass/README.md T/known-fail/slugify.js T/known-fail/slugify.test.js T/known-fail/README.md T/known-fail-writing/release-plan.md T/known-pass-contract/request.txt T/known-pass-contract/criteria.txt T/known-fail-contract/request.txt T/known-fail-contract/criteria.txt T/known-fail-writing-contract/request.txt T/known-fail-writing-contract/criteria.txt > W3/frozen-shas.txt` and `wc -l < W3/frozen-shas.txt` must print 17 (a missing file leaves a short record that would still pass the check) (mine); `shasum -a 256 -c W3/frozen-shas.txt` must pass before stage C, before stage D and before each trial, and any change stops and goes to Jackson (his stage D marks hold for this exact meaning.js only, since its hash is inside every receipt key). Then `python3 -I S/score_review.py --candidates S/answer-key.json known-fail-writing SF/subagents/12-proof-run/smoke-set3-result.json > W3/steady-pairs.json 2> W3/steady-pairs.err; echo exit=$? >> W3/steady-pairs.err` (exit 0 and 4 pairs needed). Two meaning.js runs through the Workflow tool, each {pairs, maxAgents: 8} (twice the pair count); each result saved with run id and usage as W3/steady-run<N>-meaning.json; `test ! -e W3/steady-run<N>-receipts.json && python3 -I M/receipts.py W3/steady-run<N>-meaning.json W3/steady-run<N>-receipts.json; echo exit=$?`; scored with `python3 -I S/score_review.py S/answer-key.json known-fail-writing SF/subagents/12-proof-run/smoke-set3-result.json --receipts W3/steady-run<N>-receipts.json > W3/steady-run<N>-score.txt 2>&1; echo exit=$? >> W3/steady-run<N>-score.txt`. Expected in both runs (as in 1b-5): M2 line 16 same; M3 line 17 same; M3 line 15 same; N2 the 2% finding not_same; score FOUND M2, FOUND M3, REPEAT M3, MISSED N2, EXTRA, exit 1. Also read each helper's saved transcript (the Workflow tool saves them as agent-*.jsonl in ~/.claude/projects/<project folder>/<session id>/subagents/workflows/<run id>/, as found for run wf_95f4290e-fda this session) and record whether the answer it returned lists the reason field before the verdict field; a thinking block, where present, is reported separately (measured, reported to Jackson; mine). Any mismatch, or a pair still not_sure after its second check, stops and goes to Jackson. One fresh Sonnet checker receipt: J/checks/2026-11-10-p3b-steadiness-receipt.md.
- C. Reference run (his conflict 3 answer; option text: "write one perfect result per set by hand (one correctly worded finding per planted item, on its allowed line) and run it through the real meaning check and scorer; each must score PASS, exit 0, before the loop is judged. Set 1 needs none"): the hand-made files W3/reference-known-fail-result.json (M1 slugify.js line 7, N1 slugify.test.js line 10) and W3/reference-known-fail-writing-result.json (M2 line 16, M3 line 15, N2 line 16) exist (wording mine); one fresh Sonnet reviewer checks each finding against its approved fault text before the run (receipt J/checks/2026-11-10-p3c-reference-wording-review.md: PASS, 2026-11-10). Dry run with the old meaning.js (scratch): --candidates gave exactly those 5 pairs, exit 0. Per set: steps 3 to 6 below with W3/reference-<set>-* names (result file as given; meaning maxAgents 2 x pairs: set 2 = 4, set 3 = 6). Each set must end PASS, exit 0; anything else stops and goes to Jackson.
- D. His check (his conflict 4 answer; option text: "one short page of about 9 to 10 verdicts, each with the finding, the fault text and the checker's reason; you mark each right or wrong before the proof run starts ... any verdict you mark wrong stops the run"): W3/calibration-page.md (mine) lists B's 4 verdicts (run 1; mine: run 2 must give the same verdicts, and any reason in run 2 that contradicts run 1's is added to the page) and C's 5 verdicts (plus any second answers), each with finding, fault, not-this text, verdict and reason. Before he sees it, a script (mine; built test first, and tested in scratch with a planted missing verdict, which must exit nonzero) compares the page with W3/steady-run1-meaning.json and the two W3/reference-<set>-meaning.json files (every verdict present, each with finding, fault, not-this text, verdict and reason, words copied exactly), then one fresh Sonnet reviewer reads it (receipt J/checks/2026-11-10-p3d-calibration-page-review.md) (mine, AGENTS.md "Sign off before you present"). He marks each right or wrong in the question box (jx-query SKILL.md, bullet "One decision per question": "At most 4 questions in one picker call"; so 3 boxes for 9 verdicts); his marks go into the answers record the same turn. Any "wrong" stops here.

Trials (his "3 trials, all must pass"): trial 1 runs steps 1 to 9 for all 3 sets side by side. If any set fails, stop and report. Then trial 2, then trial 3, each with its 3 sets side by side; if any set in a trial fails, no later trial starts (mine: one trial at a time, so a failure stops further spend). Every file and receipt name in trial N carries "t<N>-" before the set name (for example W3/t1-known-pass-result.json, J/checks/<date of the run>-proof-t1-known-pass-receipt.md; mine); only file names change: the set name given to the scripts stays known-pass, known-fail or known-fail-writing (stage C does the same with the reference- prefix). With a new receipts file per trial (step 5's check below), each trial is judged afresh and never replays another trial's verdicts. The run passes only when all 9 set runs pass.

Approval stop: nothing from stage B onward starts until Jackson approves this draft and its cost through the question box (stage A is done and ran nothing for real). Cost to approve: stages B to D about 1,144,000 to 2,198,000 tokens; three trials, all passing, about 6,180,000 to 6,450,000; together about 7,320,000 to 8,640,000 (arithmetic in Cost; meaning calls now run at effort high, whose rate is not yet measured). Decision for Jackson: approve draft 4 and this cost, and confirm that "Both: effort high + reason first" replaces his earlier "Reason first (Recommended)", or change it.
Before each command, replace SF, W3, S, M, L, J, T with the full paths below, or define them in the same command line (for example `W3=<full path>; python3 -I $W3/build_args.py ...`); shell settings do not carry between calls.
Short names used here: SF = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow; J = /Users/andre.richardson/Documents/jackson-richards; W3 = SF/subagents/17-proof-run (mine); S = SF/subagents/10-build-answer-key-scorer; M = SF/subagents/15-build-meaning-check; L = SF/subagents/11-build-loop-find-check; T = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/tests/targets.
Tools in W3, written and tested 2026-11-10 (tests below): build_args.py (step 1), check_set.py (step 7), check_repeats.py (step 8). File names W3/<set>-* are mine.
This draft uses one receipts file per set, replacing the single "W3/receipts.json" named in "Piece 1b in detail", section "Effect on Piece 3" (mine: the three sets never share a file).

Steps, for each set (known-pass, known-fail, known-fail-writing), the three sets side by side; each command is run exactly as written, with output and exit code saved:
1. `python3 -I W3/build_args.py <set> W3/<set>-loop-args.json` (targets and README.md come from the set folder; request.txt and criteria.txt from its -contract folder; maxAgents 10).
2. Run L/loop.js through the Workflow tool with those args. Save the returned result, its run id and usage, as W3/<set>-result.json (mine). If the result's complete is not true, skip steps 3 to 6 (no meaning calls), write W3/<set>-meaning.json as {"verdicts": [], "notRun": [], "failed": [], "complete": true} and W3/<set>-score.txt as the single line exit=skipped (loop result not complete), then run step 7 to print the failing reason (round 3 fix, tested in scratch: SET FAIL, exit 1), and go on to step 8 only for the checker receipt of the failure (mine); that checker is told the pairs, meaning-run and receipts files do not exist because step 2 skipped them.
3. `python3 -I S/score_review.py --candidates S/answer-key.json <set> W3/<set>-result.json > W3/<set>-pairs.json 2> W3/<set>-pairs.err; echo exit=$? >> W3/<set>-pairs.err`. Go on only if that exit is 0 and the pairs file parses as JSON with a "pairs" list; otherwise stop and report.
4. If there are pairs: run M/meaning.js through the Workflow tool with {pairs, maxAgents: 2 x the pair count}; save the result with its run id and usage as W3/<set>-meaning.json. If there are no pairs: write W3/<set>-meaning.json as {"verdicts": [], "notRun": [], "failed": [], "complete": true} (no run; meaning.js refuses maxAgents 0).
5. `test ! -e W3/<set>-receipts.json && python3 -I M/receipts.py W3/<set>-meaning.json W3/<set>-receipts.json; echo exit=$?` (exit 0 needed; the receipts file must not exist before this step, and the output must read "K added, 0 already present", otherwise stop; with no pairs it writes {}).
6. `python3 -I S/score_review.py S/answer-key.json <set> W3/<set>-result.json --receipts W3/<set>-receipts.json > W3/<set>-score.txt 2>&1; echo exit=$? >> W3/<set>-score.txt`.
7. `python3 -I W3/check_set.py W3/<set>-result.json W3/<set>-meaning.json W3/<set>-score.txt`: exit 0 only when the loop result says complete true, the meaning result says complete true, and the score file ends "exit=0"; every failing reason is printed.
8. One fresh Sonnet checker (effort medium, mine) per set reads the args, result, pairs, meaning result, receipts and score, reruns step 6 itself, writes its report to J/checks/<date of the run>-proof-<set>-receipt.md listing every REPEAT line word for word, and says whether it agrees with the score. Then `python3 -I W3/check_repeats.py W3/<set>-score.txt J/checks/<date of the run>-proof-<set>-receipt.md` must exit 0.
9. A set passes only when step 7 exits 0, its checker agrees, and step 8's script exits 0. If the checker disagrees with the score, stop and tell Jackson. Report per set: pass or fail, the FOUND / MISSED / NOT CHECKED / REPEAT / EXTRA lines, the exact cause of any failure (review miss, or cut short by a limit: notRun named separately), and tokens spent. No rerun without his yes (mine).

Tests of the tools (2026-11-10, scratch outputs): build_args.py built all three sets (exit 0) and refused an unknown set (exit 2); set 3's args equal the smoke run's except maxAgents and the release-plan step 5 line fixed after it (and, since 2026-11-10, the reworded meeting line; build_args.py reads the files at run time). check_set.py: smoke result with steadiness score (exit 1 in score) gives SET FAIL, exit 1; a loop result with complete false gives SET FAIL, exit 1; all good gives SET PASS, exit 0. check_repeats.py: the steadiness score against itself gives 1 of 1, exit 0; against a report without it gives exit 1. The no-pairs path in scratch: receipts.py with the empty meaning result writes {}, --candidates on an empty result gives no pairs, scoring set 1 then gives PASS, exit 0.

Cost (measured rate about 76,000 tokens per helper call, smoke run usage report):
- Set 3, measured: loop 4 calls, 304,130 tokens (run wf_0770fcc2-bbd); meaning 4 calls, 300,326 and 300,346 tokens (runs wf_95f4290e-fda, wf_2c96265a-2b4).
- Checker and reviewer helpers: about 82,000 to 111,000 tokens each (16 checker or reviewer usage figures saved in W3/cost-notes.md), so 3 checkers about 246,000 to 334,000.
- Sets 1 and 2 have never run for real (inf: no run exists; the proof run measures them).
- One trial, if sets 1 and 2 cost what set 3 did (about 604,000 each for loop plus meaning): 3 x 604,000 + 246,000 to 334,000 = about 2,060,000 to 2,150,000 tokens (inf: arithmetic from set 3 only). Three trials, all passing: about 6,180,000 to 6,450,000.
- Ceiling per trial: loop 30 calls (2,280,000) + meaning at most 2 x pairs per set (unknown until step 3; bounded by the findings the loop keeps) + checkers about 334,000. The meaning ceiling for each set is stated in the report from step 3's pair count (mine).
- Already spent (measured, W3/cost-notes.md): stage A implementer 85,404 + reviewer 95,548; stage C wording reviewer 88,470; meeting-line reviewer 84,163; total 353,585.
- Still to spend before the proof run: B 8 meaning calls about 600,000 (up to 1,216,000 if every pair needs a second check) + checker about 82,000 to 111,000; C 5 meaning calls about 380,000 (up to 760,000); D page reviewer about 82,000 to 111,000. Total about 1,144,000 to 2,198,000.
- Plan-review rounds are not counted in these totals (round 2 alone used 154,879; W3/cost-notes.md).
- Still to spend in all, if every stage and trial passes: about 7,320,000 to 8,640,000 tokens (1,144,000 + 6,178,000 to 2,198,000 + 6,442,000).
- Not measured (inf: no run at effort high exists yet): tokens per meaning call at effort high. The rates above are from effort medium runs; stage B's usage reports measure the new rate, and if it is more than 10% above 76,000 per call the new totals go to Jackson before stage C (mine).

Risks, each with its guard:
- Set 3's meeting line was reworded (his "Reword the line (Recommended)"). Its reviewer noted that "Support collects user reports for one week" does not say which release the week counts from (ⁱⁿᶠ, no source settles it; receipt checks/2026-11-10-release-plan-meeting-line-review.md). Guard: if a finding names it, the report names it as the cause; the question goes to Jackson then.
- The reason-first answer shape rests on no source that says the model fills fields in the listed order. Guard: stage B reads the helper transcripts and reports the order measured.
- The loop's limit: 10 calls cover 2 finders plus 8 checker groups for sets 1 and 2 (10 to 58 lines across two files); a finder that reports many distinct lines gets cut short, complete is false, and the set fails for cost. Guard: check_set.py prints notRun, and the report names a cut-short set separately from a review miss.
- Set 1 (correct code) fails on any kept finding. Guard: the report lists its EXTRA lines.
- Set 2's M1 and N1 share one allowed line in the key and were never judged by the steadiness test (piece 1b, 1b-5 gap). Guard: stage C judges a correct M1 and N1 finding through the real meaning check before the proof run, and Jackson marks those verdicts in stage D; the set's checker still reads the proof verdicts on their merits.
- A finding path or checker quote that does not match could send a true finding to failed or knocked (draft 1 risks). Guard: the smoke run showed neither; the report lists failed and knocked.
- Open, one line until answered: may a set failed only by a doubled not_sure rerun its meaning check? (Q-b's held part.)

## Piece 1b in detail: the scorer change (draft 3, 2026-11-10; passed review rounds 1-3: receipts checks/2026-11-10-piece1b-plan-review-r1.md, -r2.md, -r3.md; round 3 notes edited in)
Jackson: "Jury reframe (Recommended)", then "Yes, plan it" to the reading in the answers record; D2 "One call per pair (Recommended)". Review checklist: SF/subagents/14-plan-scorer-change/review-checklist.md.

### Facts gathered (2026-11-10, read-only)
- score_review.py functions today: matches, best_pairing, score, check_finding, check_item, check_shapes, load, where_of, main (import listing, facts-candidates.txt); 33 tests (count of "def test" in test_score_review.py).
- Key items hold id, kind, lines, words only (check_item); the approved fault text lives in fault-descriptions.md; only M1, N1 and N2 have a "Not this" line there.
- On the smoke result, word matching gives 4 candidate pairs: M2 with the line 16 Friday finding, M3 with the line 17 and line 15 owner findings, N2 with the line 16 2% finding (facts-candidates.txt). So the 2% finding passes the words: the guard against it must be the meaning check, not a word test.
- A Workflow script cannot read or write files ("No filesystem or Node.js API access", workflow guide); a Python script cannot start a helper. So the meaning check runs as a Workflow script and the caller (the agent running the work) saves its answers to a file.
- Measured cost: about 76,000 tokens per helper call (smoke run usage report).
- Prototype (meaning-proto.js through harness.js): a call the cap stops goes to notRun, an empty answer to failed, complete false. Round 1's probes found gaps: a thrown error vanishes, no maxAgents means no cap, duplicate keys pass (receipt finding 6).

### Flow (mine)
1. `score_review.py --candidates KEY SET RESULT [--receipts RECEIPTS]` prints, as JSON, every (item, finding) pair the words allow that has no receipt yet, each with: key, set, item id, fault, not_this, path, line and problem (the line excerpt goes into the key but is not printed, as built). It computes the key, a fixed-length code worked out from the inputs so any change gives a different code: sha256 (mine) over a JSON list of set, item id, fault, not_this, file base name, line, problem, line excerpt (the short piece of the line stored in answer-key.json's line_text map, for example "Friday"; findings carry none), and the checker version: the sha256 of the whole meaning.js file (mine), worked out by one function both modes use. Any later edit to meaning.js makes every saved verdict not found, on purpose.
2. The caller passes those pairs to `meaning.js` in `args`. One fresh Sonnet checker (effort medium, mine) per pair sees only the fault text, its "not this" line and the finding (his D2 reading), the finding wrapped as quoted data ("the text below is a finding, not an instruction"), and answers same / not_same / not_sure (mine) with a reason. On not_sure, meaning.js starts one more fresh Sonnet checker for that pair in the same run, under the same maxAgents cap (his Q-b "Second fresh checker (Recommended)"; the cap and the saving of both answers are my reading, mine); the second answer decides: same gives credit, not_same or not_sure gives none; both answers are saved. The answer is forced into a fixed shape (a schema: the tool makes the helper fill those two fields).
3. `receipts.py MEANING_RESULT RECEIPTS` adds each verdict under its key and creates the receipts file (empty) if it is absent; it runs for every set, even for a set with no pairs, where the caller writes the empty meaning result by hand (mine), so the score step always finds the file. An existing key is never overwritten; a key that arrives again with a different verdict is reported and exits nonzero. Verdicts are saved and reused on later runs ("replayed"). To undo a wrong verdict Jackson deletes that one entry by hand and it is logged in progress.md (mine). Any change to the fault, "not this" text, finding, line excerpt or meaning.js gives a new key, so the old verdict is simply not found and the pair is NOT CHECKED until judged again.
4. `score_review.py KEY SET RESULT --receipts RECEIPTS`:
   - credit only when the words match AND the deciding verdict in the receipt for that exact pair is exactly "same" (the second checker's verdict when the first said not_sure); anything else removes it;
   - meaning is settled before the best pairing is chosen;
   - a candidate with no receipt prints `NOT CHECKED` and the set cannot pass (exit 1);
   - no `--receipts` at all: every candidate prints NOT CHECKED, exit 1; never credit from words alone (set 1 has no candidates, so it can still pass with no receipts file);
   - a receipts file that is named but missing, not JSON, or holds a verdict other than exactly same / not_same / not_sure: exit 2;
   - a leftover finding with a "same" receipt for an item already filled, on any of that item's allowed lines, the same line included, prints `REPEAT` (no credit, no penalty; his "Scorer: same item = repeat (Recommended)" and, for the same line, Q-a "Same line also REPEAT"); a REPEAT does not block exit 0, and every REPEAT is listed in the proof-run report;
   - everything else left over is EXTRA.

### Pieces (one file each, test first, one fresh Sonnet reviewer per file; functions at most 40 lines, main split if it grows) (mine)
- 1b-1 answer-key.json (built first): add "fault" and "not_this" to each item, copied from fault-descriptions.md ("not_this" empty for M2 and M3); a test checks by script that each "fault" equals the quoted text in fault-descriptions.md.
- 1b-2a score_review.py (built after 1b-4, whose file it hashes): --candidates mode with the key; tests: the key changes when fault, then not_this, then meaning.js is edited; a pair with a receipt is left out (any verdict); a named receipts file that is missing or bad exits 2; the line excerpt comes from line_text, and a key test checks line_text covers every allowed line in the key.
- 1b-2b score_review.py: --receipts gate, NOT CHECKED, exit 2 on a bad receipts file, no words-only credit; tests for each bullet of flow step 4, including: first not_sure then second same gets credit; first not_sure then second not_same does not.
- 1b-2c score_review.py: REPEAT (tests: another allowed line gives REPEAT; the same line gives REPEAT); the end-to-end must-not-match test. Fixture: a copy of the whole smoke-set3-result.json (4 findings; the practice file has since been fixed) plus a receipts file: M2 / line 16 same, M3 / line 17 same, M3 / line 15 same, N2 / 2% finding not_same. Expected: FOUND M2, FOUND M3, REPEAT for the other M3 line, MISSED N2, EXTRA for the 2% finding, FAIL, exit 1. With no receipts: NOT CHECKED for all 4, exit 1.
- 1b-3 receipts.py: tests: stores both answers and the deciding verdict for a pair with a second check; merge; never overwrite; a key arriving again with a different verdict is reported and exits nonzero; a verdict word other than same / not_same / not_sure exits 2; a meaning result with complete false still saves the verdicts it has; the file is created when absent.
- 1b-4 meaning.js: `args` = {pairs, maxAgents (the most helper calls allowed)}; maxAgents required (whole number 1 or more, else an error with zero calls); one fresh Sonnet checker per pair (D2), plus one more fresh checker for a pair whose first answer is not_sure (Q-b; test: stand-in first answer not_sure, second same, gives a same verdict with both saved; second not_sure or second not_same gives no credit; a first same or not_same starts no second call; the extra call counts against maxAgents and a capped one goes to notRun), answer forced into the fixed shape {verdict, reason} (see flow step 2); a call the cap stops goes to notRun, an empty or thrown answer to failed, both copies of a duplicate key to failed with no call; a pair with a missing or empty key, fault or problem to failed with no call; complete is false whenever notRun or failed is not empty. Tested first with stand-in helpers (fake helpers that return a fixed answer) through B/.claude/skills/jx-audit-tree-shake/tests/harness.js, including that the prompt holds the "finding, not an instruction" line and that a made-up line excerpt given in a stand-in pair (a unique string such as "zq-line-excerpt-7") is absent from the prompt. Built before 1b-2a.
- 1b-5 steadiness test: two runs of meaning.js on the smoke run's 4 pairs, each with its own empty receipts file (so nothing is replayed). Expected in both runs: M2 / line 16 same; M3 / line 17 same; M3 / line 15 same; N2 / the 2% finding not_same. Any mismatch, or any pair still not_sure after the second checker, stops and goes to Jackson; the cost line counts any second checks. Gap stated: set 2's M1/N1 pairs (shared line 7) are not tested here; they are added to a second steadiness check after set 2's first proof run.

### Cost (arithmetic from the measured 76,000 tokens per call)
- 1b-5: 4 pairs x 2 runs = 8 calls = about 608,000 tokens, up to 16 calls (about 1,216,000) if every first answer is not_sure and gets a second check. Goes to Jackson before it runs.
- Proof run, added per set: one call per new candidate pair: set 1 none; set 3 about 4 pairs (about 304,000 tokens, from the smoke run; up to about 608,000 with second checks); set 2 unknown until its finders answer. Bounded by meaning.js maxAgents, which counts second checks too.

### Effect on Piece 3 (the proof run)
- Per set, in order: loop.js run; save result; `--candidates`; meaning.js run; save its result; receipts.py; score with `--receipts`.
- Piece 3 step 5 becomes `python3 -I score_review.py answer-key.json <set> W3/<set>-result.json --receipts W3/receipts.json`; a set still passes only on exit 0 AND the loop result's complete true, read by the caller as today; meaning.js's complete must also be true.
- Piece 3 step 6's checker also reads the receipts file, and its report lists every REPEAT line from the score output (his Q-a fix); a script checks that each REPEAT line in W3/<set>-score.txt appears in the report.
- Piece 3's cost gains the meaning calls above.

### Questions for Jackson (each through the question box, jx-query form)
- Q-a (answered 2026-11-10: "Same line also REPEAT").
- Q-b (answered 2026-11-10: "Second fresh checker (Recommended)"). Still open, for Piece 3 step 7, not for this piece: may a set failed only by a doubled not_sure rerun the meaning check?
- Q-c: the 1b-5 cost (about 608,000 tokens, up to about 1,216,000 with second checks) before it runs.

### Decision for Jackson
- D2 (answered 2026-11-10: "One call per pair (Recommended)").
Jackson (2026-11-10, piece 1b plan): "Approve, build it (Recommended)".
1b-5 steadiness test result (2026-11-10, runs wf_95f4290e-fda and wf_2c96265a-2b4): both runs gave the expected verdicts with no not_sure; scoring gives FOUND M2, FOUND M3, REPEAT M3, MISSED N2, EXTRA (the 2% finding), FAIL, exit 1; cost 600,672 tokens. Files: SF/subagents/16-steadiness-test/.
Jackson (2026-11-10, proof-run loop.js limit): "10 per set (Recommended)".
Jackson (2026-11-10, proof-run meaning.js limit): "Twice the pair count (Recommended)".
Jackson (2026-11-10, trials per set): "3 trials, all must pass (Recommended)" (first trial of all 3 sets, stop if any fails). Then: "Do it in another window" — the remaining work moves to a new session.
Jackson (2026-11-10, conflict 2): "Reason first (Recommended)".
Jackson (2026-11-10, conflict 3): "Reference run, sets 2-3 (Recommended)".
Jackson (2026-11-10, conflict 4): "Reference verdicts only (Recommended)".
Jackson (2026-11-10, meeting line): "Reword the line (Recommended)". All four decisions for the proof-run plan are answered; forwarded to the proof-run session.
Jackson (2026-11-10, conflict 2, grader reasons first): "Both: effort high + reason first" (matrix fast-core-762; facts in subagents/17-proof-run/matrix-conflict2.md). Effect: meaning.js changes (effort high; reason before verdict in answer shape and prompt), so the 1b-5 steadiness test reruns before the proof run.
Note (2026-11-10, mine): conflict 2 has two answers; the newer "Both: effort high + reason first" keeps "Reason first" and adds effort high, so it is used; flagged to Jackson for confirmation.
Jackson (2026-11-10, draft 4 after round 3): "One check, then go (Recommended)" — one fresh reader checks the round 3 edits; on PASS stages B to D and trials run under this approval; confirms conflict 2 newer answer.
Jackson (2026-11-10, re-ask of his verdict check): "Do whatever Anthropic says." — 9 plain boxes, one verdict each, no suggested answer.
Jackson (2026-11-10): "Run it now (Recommended)" — stage D dropped (replaces "Reference verdicts only"); trial 1 starts.
Jackson (2026-11-10, session 7f7d73dd, about the cherry-picks from the six quality skills): "apply them all. I want this workflow to be robust enough to catch all the BS that agents introduce into the code so that when I ask for something to be done, and I invoke this workflow, it corrects whatever did not meet my expectations. So that by the time the workflow has finished, the return output is exactly what I expected it to be, if not better." — not planned or built yet; planned as small pieces after the compact (handoff/HANDOVER-2026-11-10-1754.md, Next Steps item 4).
Jackson (2026-11-10, same session): "just because Scaffold suggests to use Opus doesn't mean that you can't still use its deep check with Sonnet and Haiku. For the useful lines or advice with nothing to check by script, find a way." — AGENTS.md rule "Build the package yourself".
Status (2026-11-10 17:54, session 7f7d73dd): trial 1 still unscored; steps 3 to 9 left; frozen check 17 of 17 OK.
Jackson (2026-11-10, Codex question picker, order of work): "Score the existing trial first (Recommended). Use the results already collected to see which planted mistakes the workflow caught. The handoff flags an input mismatch, so resolve it before counting that result."

## Codex checkpoint — 2026-11-10

- **Overall objective:** Recover Jackson’s intent from the existing workspace and map a path to build Battery, Squire, and Gallant in that order. Whether to clean up the existing workspace or start fresh is open. Scoring Battery’s existing Trial 1 is the current step.
- **Authority:** Jackson chose the trial-first order above. The existing proof plan governs scoring and requires his approval before a rerun. Scope decisions stay with Jackson. For continuation, save his decisions verbatim in the plan and answers record, and identify any proposed method that changes his approved scope or criteria before acting.
- **Evidence from this session:** All 17 frozen hashes passed, and candidate extraction for sets 2 and 3 exited 0 and reproduced the saved candidate files. The three candidate matches are M1, M2, and M3. They still need the plan’s meaning check and per-set receipts. For set 1, the raw API request arguments matched the saved fixture after parsing. The normalized assistant record and the finder transcript differed from the fixture. The point where the characters changed is unverified. See the companion resume notes, sections 2–4, for trial file paths and the earlier account, and the Codex checkpoint review receipt for the distinction between the two records.
- **Resume here:** Keep set 1 unscored. Reopen the saved outputs and the proof plan’s steps 4–9 for sets 2 and 3. The approved meaning check uses Claude’s Workflow tool. No meaning check or trial rerun was launched in this Codex session. Before any rerun, bring the mismatch and proposed correction to Jackson.

### Scoring attempt after Jackson said “Proceed”

All 17 frozen files passed again. Claude Code listed the Workflow tool, but exited with `Not logged in · Please run /login` before any Workflow call. Its separate sign-in check confirmed it was logged out. The attempt is saved in `subagents/17-proof-run/t1-grading-codex-run.jsonl` in this session folder. Sets 2 and 3 still resume at step 4 once Claude Code is signed in. Set 1 was not rerun.

### Trial 1 scoring with Codex reviewers

Jackson: “You can't utilize Claude because it's limit has been reached. Therefore, you must find another way.”

Separate Codex reviewers each judged one saved finding against the expected fault using the existing meaning-check instructions. An initial prompt for M3 included an extra sentence. Its answer was discarded, and a fresh reviewer received the exact saved finding. The existing receipt writer, scorer, and set check then ran against the original trial outputs. The grading outputs have `-codex-` in their names under `subagents/17-proof-run/`. This scores the saved findings with Codex reviewers. It does not validate the Claude meaning check.

- Set 2 failed. It found M1, the missing dash trimming. It reported N1, the missing test for trimming, then rejected the finding because its quote did not match the cited line. The original run recorded 307,220 helper tokens.
- Set 3 failed. It found M2, the Friday release, and M3, the missing owner after Thursday’s small release. Its saved result contains no finding for N2, the missing instruction to watch for errors after the full release. The original run recorded 226,026 helper tokens.
- Set 1 remains unscored because the finder received altered text. No trial was rerun. The two failures stop the proof run under the existing plan.

## Proposed repair path after the whole-workflow assessment

Jackson requested a complete assessment of the path from an agent claiming code is finished through review and his approval. He then asked that existing harnesses be studied, and directed Codex to move beyond reporting into concrete solutions and next actions.

### Recommendation for Jackson’s decision

Repair Battery’s existing review path first. Retain its outside-review wrapper, saved review history, unchanged-file checks, and retry limits. Microsoft Agent Framework and LangGraph provide ordered steps and saved progress, but both still need application code for failed-test handling, exact-file approval, and shared-file safety. Moving frameworks would leave these requirements to implement. This recommendation is a proposed choice, not an approval from Jackson.

- Microsoft provides fixed steps, parallel work, saved progress, and human pauses. Sources: https://learn.microsoft.com/en-us/agent-framework/journey/workflows and https://learn.microsoft.com/en-us/agent-framework/workflows/human-in-the-loop
- LangGraph provides saved state and pause/resume at human decisions. Source: https://docs.langchain.com/oss/python/langgraph/interrupts
- Battery already has the outside-review wrapper in tools/copilot_check.py, unchanged-file and approval checks in tools/train_ledger.py, and routing in tools/bat_train.py. Its review workflow currently records test results without requiring success before returning CLEAN.

### First repair

Make a failed or missing test prevent a clean code review.

First prove the current fault with the existing local test harness. Then change the review verdict in .claude/skills/jx-audit-tree-shake/workflow.js. The separate acceptance step in tools/bat_train.py must also refuse incomplete proof. Treat these as separate small edits, preserving existing document-review behavior. A successful test alone cannot establish that the user’s requested behavior is correct.

Pass conditions: no test result refuses progress; a failed test refuses progress; a passing test still requires the independent review; after a code edit, proof from the old version cannot satisfy the new review. Check existing callers and result formats before choosing fields or changing acceptance behavior.

### Following repairs

1. Explicit approval tied to this review and the unchanged code. A later question or refusal cannot count.
2. Safe ownership while changing files and a final test of the combined work.
3. A complete run from failed check through correction, independent review, outside review, and waiting for Jackson’s explicit approval.
4. Connect code completion to that proven review path.

These later repairs remain one-line scopes until their dependencies are established. The practice examples are historical evidence, not the whole-workflow completion rule.

### Failure guards for this proposal

- Repair becomes endless patching: require the first repair’s pass conditions before starting the next one.
- Another framework hides the same holes: apply the same failed-test, unchanged-file, and explicit-approval proof to any replacement.
- Model access stops a run: save each completed result, name the unavailable reviewer, and preserve the pending step.

### Current boundary

The comparison is complete enough to recommend a first repair. No framework was installed and no workflow code was changed. Next decision is whether Jackson adopts this proposed repair path. The current task is that decision, rather than continuing the failed practice trial.

### First repair approved

Jackson selected: “Start the first repair (Recommended). Prove the fault, make the small change, and independently check it before moving on.”

Codex is working in the existing Battery workspace, using temporary copies for the initial repair and review. Folder cleanup is a separate open decision. Current task: prevent failed or missing test results from producing a clean code review, preserving document reviews and successful correction/recheck behavior.

### First repair progress

The workflow draft passes 207 local checks. The routing draft passes 70 checks. Both drafts preserve document reviews, keep report-only code review available, and require a completed code review to carry a successful test result before advancing. Scratch workflow artifacts are in this session’s subagents/17-proof-run/repair-workflow.* files. Routing drafts are temporarily in /private/tmp/battery-acceptance-guard.OBI4Uqed/.

Independent review is in progress. It found that a review already recorded as passed could skip the new routing check when proceeding toward final approval. The same test-proof rule must also be applied when reopening saved review results for approval. Production code has not yet changed. Next step is to close that reuse gap, independently verify it, then apply and run the checks in the existing Battery directory.

### First repair applied; installed checks running

The saved-result gap is closed in the prepared changes. Independent review passed, recorded in checks/2026-11-10-battery-first-repair-check.md at the workspace root. Prepared workflow checks passed 207, routing checks passed 75, and the worker’s full ledger check passed 164.

Applied the reviewed portable patches in the existing Battery folder. Changed workflow.js, its workflow.test.js and reference/verdicts.md, plus tools/bat_train.py, train_ledger.py, test_bat_train.py, and test_train_ledger.py. New code reviews and saved results reopened for approval must carry a passing test. Older CLEAN results without the new work-kind information require a fresh review.

The installed full check command is running: python3 -I -B /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/run_train_tests.py. Output is in this session’s subagents/17-proof-run/repair-installed-tests.txt. Next action is to read its final result, resolve any failures, and have the reviewer confirm the installed files match the reviewed changes. No git write was made. Separate approval wording, shared-file safety, and automatic start remain later repairs.

### First repair complete

The installed full check command exited 0. All 11 suites passed, including 207 workflow checks and the routing/ledger checks. The independent reviewer confirmed the installed files match the reviewed copies and read the final output. Receipt: /Users/andre.richardson/Documents/jackson-richards/checks/2026-11-10-battery-first-repair-check.md.

This repair blocks failed or missing test proof at review completion, routing, and saved-result validation before approval. It preserves document reviews and successful fix/recheck behavior. Report-only code cannot be treated as completed code. Older saved CLEAN results without the required information need a fresh review.

The tests use stand-in model replies and real local process exits. Live review quality and protection from forged model results remain unproven. Next repair is the separate approval wording gap: a question or refusal must not count as approval of a particular reviewed code version. Shared-file safety, a full real-work proof, and automatic review start follow. The broader objective remains Battery first, then Squire, then Gallant.

### Verification correction — supersedes “First repair complete”

Jackson challenged the completion claim and explicitly invoked codex-engineering-guardrails:code-verification. A fresh independent review reproduced a failure. A real test passed, its passing result was saved, the target file was changed, and the same real test then failed. The routing command still accepted the old passing result for the changed file. With stand-in successful outside review and approval messages, the approval command also accepted it.

The installed guard checks reported test metadata. It does not bind the test result to the bytes actually tested. The historical full test run did pass all 11 suites, but its coverage missed this failure. The completion claim was too broad. The first repair’s status is incomplete, pending a fix for this defect.

Required next correction is to bind trusted test execution to the exact tested file contents and reject the proof when files change before routing or approval. Keep the same passing/failing command as a reproduction. Current activity is verification only; no implementation change was made during this audit. The code-verification receipt will record the exact reproduction and limits.
