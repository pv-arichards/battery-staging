# Jury — successor continuity research and proposed gate

Historical investigation/preparation record: retain its findings and dated receipts. Current policy and next action are in SPEC.md/TODO.md; current review outcome is INDEPENDENT-REVIEW-OUTCOME.md. Old pending questions or “this turn” test claims below are not current instructions or fresh checks. U62/U64/E01 and the used U74 grant supersede older status. No independent clearance is implied. ˢʳᶜ

Status: researched proposal, not approved implementation, completed DoDs or independent review. Scope: Jury's requester/successor case obligations, not Battery-wide session supervision. Authority: U43 confirms successor inheritance; U44 directs continued authorized progress. Sources: REQUESTS.md; SPEC.md, “Status vocabulary and authority”. ˢʳᶜ

## Accepted requirement

U45 subsequently confirms the proposed advancement gate: prevent the successor from advancing the affected Jury case until current obligations are recovered and takeover recorded. The missing-record/conflicting-ownership recovery explanation was part of the recommendation accepted. The branch table below remains proposed verification detail, not demonstrated behavior or wholesale implementation approval. Source: REQUESTS.md U45 and preceding question/recommendation. ˢʳᶜ

The requesting agent owns the next action and returned evidence; Jury handles reassessment. A successor inherits that responsibility. Case persistence does not require agents to stay running, and only Jackson resolves the case. Sources: U17–U18/U43 and the question U43 answered. ˢʳᶜ

## Local precedent inspected and checked

Squire has a local resume-note generator, documented in [Decision 22](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/docs/adr/0022-one-resume-note-resume-md-built-automatically.md). Its [resume_note.py](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/tools/resume_note.py), functions `build`, `check`, `main`, derives a note from the decision index, optional handoff, file fingerprints and optional automatic session note. `check` compares saved text with regenerated text. ˢʳᶜ

Ran the existing [test_resume_note.py](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/tools/test_resume_note.py) this turn with Python's `-B` flag. All 17 tests passed using temporary fixture directories. This verifies those existing cases, not Jury ownership transfer or live hook execution. Evidence: [SUCCESSION-CHECK.json](SUCCESSION-CHECK.json). ˢʳᶜ

Important gaps in that precedent: a missing handoff/session note can appear as `(none)`; the validator checks correspondence with sources, not their substantive truth; `write` directly opens the destination for writing; the code supplies no Jury owner-transfer or competing-owner control. Source: the inspected `build`, `check` and `write` implementations. ˢʳᶜ

Reuse candidate (mine): the source-derived, freshness-checked resume pattern. Do not copy its Squire paths, permit missing mandatory Jury obligations, assume crash-safe saving, or treat fingerprints as proof that requirements were met. ⁱⁿᶠ Fix: specify the minimum Jury obligations and prove the additional controls before choosing implementation reuse.

## Supervisor work that fits

The supervisor specification requires the current scope, exact decisions, evidence, unfinished work, next permitted action and authority limits to be recoverable. Its “Change and recovery” section invalidates affected earlier proof when inputs change; its “Known failure paths and existing guards” section warns against treating recovered memory as authority. These are documented requirements, not demonstrated enforcement. [Supervisor SPEC, gate and recovery sections](/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md). ˢʳᶜ

Fit: Jury can provide its case identity, ownership and next-action evidence for that recovery process. Boundary: Jury should not create a second general session supervisor or claim the supervisor already guarantees its handoffs. Proposed interface remains unimplemented. ⁱⁿᶠ Fix: keep the case obligation local to Jury and confirm the actual integration boundary with the supervisor's accepted design before connecting it.

## Official host capabilities and counterexamples

- Codex documents `SessionStart` for startup/resume/clear/compact/fork and adding context. It says `SubagentStart` does not stop a subagent when `continue:false` is supplied. Its tool-coverage section warns that specialized tool paths may opt out of hooks, so hooks are not a complete enforcement boundary. [OpenAI hooks, “SessionStart”, “SubagentStart”, “Tool coverage”](https://learn.chatgpt.com/docs/hooks). These are documentation findings; installed behavior and coverage here have not been tested. ˢʳᶜ
- Claude documents session-start context loading and waiting for startup hooks before the first model response. For static context it points to CLAUDE.md and advises keeping startup hooks fast. [Claude hooks, “SessionStart”](https://code.claude.com/docs/en/hooks#sessionstart). Actual Jury hook configuration and successor behavior remain untested. ˢʳᶜ
- Battery's `CLAUDE.md` contains `@AGENTS.md`; its jx-handoff skill directs source-linked recovery records and restart verification. This establishes an existing instruction convention, not proof that every provider/caller or current session followed it. [Battery CLAUDE.md](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/CLAUDE.md), [jx-handoff](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-handoff/SKILL.md). ˢʳᶜ

## Gate rule accepted; mechanism and proof remain open

U45 accepts recovery of current obligations and recorded takeover before affected-case advancement. A reminder can load the pointer, but the actual control route and objective checks still need specification; no host-wide hook or universal interception claim is selected. Source for accepted rule: REQUESTS.md U45. ˢʳᶜ Proposed mechanism remains unproven. ⁱⁿᶠ Fix: specify and verify the supported enforcement route against that accepted rule before implementation approval.

| Condition | Proposed allowed/refused behavior | Proposed acceptance evidence |
|---|---|---|
| Current case found; obligations and authority readable; successor ownership recorded. | Continue the next permitted action; preserve decisions, holds and required evidence. | A fresh successor recovers the expected open work and performs only its permitted next action. |
| Mandatory case record, permission or obligation is missing/contradictory. | Hold advancement of the affected case; identify missing evidence and a recovery owner. | Missing-record case cannot look complete or silently acquire permission. |
| Relevant work/evidence has changed. | Recheck affected results and update the pending action before relying on them. | Old passing evidence cannot authorize the changed case; unaffected evidence remains usable. |
| Another live agent still owns the same action. | Expose the conflict and serialize ownership transfer before dependent advancement. | Two attempted successors cannot both perform the same exclusive next action. |
| Transfer/save fails or acknowledgement is uncertain. | Keep the previous valid case history; mark ownership/operation outcome uncertain; reconcile before repeating the action. | Interrupted transfer cannot discard obligations, double-count work or invent a new owner. |

These cases are proposed interview material, not agreed DoDs or implemented transitions. ⁱⁿᶠ Fix: confirm the rule and demonstrate the selected cases on the actual caller surfaces.

```mermaid
flowchart TD
  A[Successor takes over] --> B[Find the saved Jury case]
  B --> C{Record complete and current?}
  C -- No --> H[Hold affected case and identify recovery action]
  C -- Yes --> D{Ownership transfer recorded without conflict?}
  D -- No --> H
  D -- Yes --> E[Continue the next permitted action]
  E --> F[Return observed evidence to Jury]
  F --> G[Reassess or prepare Jackson's closure decision]
```

Diagram scope: proposed logical flow only; no host enforcement or outcome proof. ⁱⁿᶠ Fix: validate it against Jackson's accepted rule and actual adapters before implementation.

## Pre-mortem and limits

- Fails if a source-derived note faithfully copies a bad/stale decision → guard with original client-source and relevant current-work checks. ⁱⁿᶠ Fix: include a copied-but-wrong-source scenario in acceptance evidence.
- Fails if recording ownership is mistaken for exclusive ownership → guard with a single authoritative transfer and conflict check. ⁱⁿᶠ Fix: inspect existing locking/claim precedent before selecting a mechanism; prove competing-successor behavior.
- Fails if end-of-session saving is the only persistence → guard with saved obligations at critical case transitions and recovery after an abrupt stop. ⁱⁿᶠ Fix: specify required save boundaries and test interruption before and after transfer.
- Fails if stale hook/context evidence is treated as continuing permission → guard by checking actual action scope and case revision at the controlled transition. ⁱⁿᶠ Fix: test that changed permission invalidates the affected continuation.

No new hook, agent, provider call, installation or general supervisor was activated. The 17-test pass concerns the existing Squire fixture behavior only. Full Jury successor acceptance, crash/race tests, provider adapters and required formal review remain outstanding. Source: commands performed this turn and the inspected test scope. ˢʳᶜ

## Related-work update

The reasoning-compatibility chat now has an inspected [JX launch receipt](/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-skill-compatibility/outputs/JX-WORKFLOW-HANDOFF-CHECK.json) proving one Sonnet/medium Workflow launch and retrieval of an invalid-input BLOCKED result, with zero helpers. Its [precedents report](/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-skill-compatibility/outputs/REFINEMENT-IMPLEMENTATION-PRECEDENTS.md) retains the limits. This is new evidence of a possible runner route, not a completed audit, repair, review-train pass or permission to run one here. It corrects the earlier practical logged-out blocker as a current global assumption; direct collaboration options still do not list Sonnet/Haiku. ˢʳᶜ

Next dependency: investigate that narrow existing runner route when formal review becomes eligible; preserve the actual authorization boundary and do not duplicate the compatibility owner's work. Proposed integration action, not a live invocation. ⁱⁿᶠ Fix: read the complete applicable runner contract and permitted review scope before dispatch.
