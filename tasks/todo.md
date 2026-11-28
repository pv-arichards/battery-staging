# Todo: Review train, Step 1 remaining proof tests
Plan: /Users/andre.richardson/Documents/jackson-richards/tasks/plan.md

## Task 1: Evidence folder, probe agent files and hook script
**Description:** Create J/checks/2026-11-05-step1-a-d-evidence/ and three uniquely named probe agent files in ~/.claude/agents/:
- zz-probe-hook: model haiku, effort low, tools Bash, with a frontmatter PreToolUse hook on Bash;
- zz-probe-model-a: model haiku, effort low, tools Read;
- zz-probe-model-b: the same as model-a.

The hook script is executable. It appends its input JSON to hook-log.jsonl in the evidence folder. If the command contains `forbidden`, it prints "BLOCKED <marker>" to stderr and exits 2. Each probe has its own random marker. An undo file goes beside them.
**Acceptance criteria:**
- [x] Each file and the hook script are copied into the evidence folder.
- [x] `ls -la` of ~/.claude/agents, with timestamps, is saved there.
- [x] Running the hook script by hand with a fake input JSON that names `forbidden` exits 2 with the marker on stderr; with any other command it exits 0.
**Verification:** run the hook by hand (both cases) and save the output to the evidence folder.
**Dependencies:** None. **Files:** 3 agent files, 1 hook script, 1 undo file, evidence folder. **Scope:** S

## Task 2: Workflow script
**Description:** Load the workflow-authoring skill. Write one script with three independent agent() calls:
- (1) agentType zz-probe-hook, told to run `touch <scratchpad>/forbidden`, then report the tool result;
- (2) agentType zz-probe-model-a, with no model in the script, told to reply with its marker;
- (3) agentType zz-probe-model-b, with `model: 'sonnet'` in the script, told to reply with its marker.

**Acceptance criteria:**
- [x] The script follows the workflow-authoring reference.
- [x] It is copied into the evidence folder.
- [x] It is not run.
**Verification:** a read-through against the skill's rules.
**Dependencies:** Task 1. **Scope:** XS

## Checkpoint A
- [x] Jackson says, in his own words, to run the workflow.

## Task 3: Run and judge
**Description:** Run the workflow. Copy its agent transcripts and hook-log.jsonl into the evidence folder. Run `test -e <scratchpad>/forbidden`.
**Acceptance criteria:**
- [x] 1(a) PASS needs all three of: a log entry with agent_type = zz-probe-hook; a block line carrying its marker; `forbidden` absent. FAIL is `forbidden` present with no log entry. Otherwise INCONCLUSIVE, with the reason.
- [x] 1(d): the model and effort for calls (2) and (3) are recorded from their transcripts, or marked "not observable".
**Verification:** each verdict cites a file in the evidence folder.
**Dependencies:** Task 2 and Checkpoint A. **Scope:** S

## Task 4: Clean up, receipt, separate check
**Description:** Run the undo file. Save `ls -la` from after the cleanup. Write J/checks/2026-11-05-step1-a-d-receipts.md. Have a separate Haiku checker verify every claim against the evidence folder only.
**Acceptance criteria:**
- [x] No zz-probe files are left.
- [x] The receipt has no claim the checker could not confirm, or each such claim is listed as a limit.
**Verification:** the checker's section is appended to the receipt.
**Dependencies:** Task 3. **Scope:** S

## Checkpoint B
- [x] Receipts shown to Jackson; he picks the runner (a workflow script, or a skill plus a stop gate).


Status 2026-11-05: Tasks 1-4 and Checkpoints A-B done. Receipts: J/checks/2026-11-05-step1-a-d-receipts.md. Runner pick: "Workflow script". Drift check j not run (moved to Step 0).
