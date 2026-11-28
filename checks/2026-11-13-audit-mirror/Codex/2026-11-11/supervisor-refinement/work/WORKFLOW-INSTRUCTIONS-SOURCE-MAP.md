# Draft review workflow — instruction source map

Source-backed discovery only. This records the existing draft instructions and their execution gaps; it is not a replacement workflow, proposed protocol, review run, clearance or re-plan approval. Prepared by /root/recheck_spec_r2, assigned GPT-6.1-sol/high under the existing helper exception. No native or external model/service experiment; only assigned GPT-helper discovery. No review/test run or source edit occurred. Source: dispatch and discovery tool history. ˢʳᶜ

## Current user direction

Exact direction supplied by the coordinator:

> I want you to utilize the instructions that are a part of the code review workflow that is still in draft. That is the way I want agents to be reviewing their work, so that you don't keep running into this draft three issue. It's the whole reason why I created it this way, because agents always went into draft three, because they're not being diligent enough to catch all their errors in one go. So find that and follow that.

This asks agents to use the draft's instructions. Discovery did not activate the native workflow, establish its compatibility, approve a new recovery/correction design, release R3 code/tests, or establish that every future error will be caught. Source: exact direction and coordinator's bounded discovery assignment. ˢʳᶜ

## Primary instruction and contract sources

B below denotes /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness. S below denotes /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow. These are path abbreviations in this source map only. ˢʳᶜ

| Actual source | Named location and relevance | Read depth |
|---|---|---|
| [Train instructions](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/bat-code-review-workflow/SKILL.md) | “Stations, in order”; “Big work in pieces”; “When a command stops”; “When Jackson answers a stop”; “Bringing Jackson a decision”; “Watcher.” Defines the whole train, not just tree-shake. | Full. |
| [Actual review runner](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/workflow.js) | `roundJobs`, `finderPrompt`, `findRound`, `judge`, `knock`, `rootOne`, `testFirst`, `fixCause`, `afterGate`, `runCouncil`, `lastRoundVerdict`, `finish`, `main`. Supplies actual prompts, branching and verdicts. | All 1,050 lines in bounded reads. |
| [Tree-shake entry](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/jx-audit-tree-shake/SKILL.md) and reference/inputs.md, reference/verdicts.md, reference/helpers.md in that folder | “Orders,” “Proof of use,” “What each round reads,” “Result fields,” actual argument and helper contracts. | Full, reopening truncated aggregate outputs. |
| [Routing glue](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/bat_train.py) | Module docstring; `after_review`, `check_clean_review`, `record_review`, `check_replan_approved`, `after_copilot`, `route_copilot_fail`, `route_cannot_check`. | All 536 lines in bounded reads. |
| B/.claude/agents/jx-finder.md, jx-refuter.md, jx-investigator.md, jx-fixer.md, jx-runner.md, jx-council.md | Actual pinned persona instructions, capabilities, watcher hooks and turn limits. | All six files fully. |
| [Battery rules](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md) | “Plans pass review in three rounds at most”; “Work from the record, not from memory”; “Point to rules by name”; bootstrap exception. | Full earlier in this task context; relevant current sections reopened for discovery. |
| B/docs/specs/2026-11-05-bat-code-review-workflow/intent.md, spec.md, state.md | Confirmed intent; draft SDLC/specification; dated current state and unbuilt accepted changes. | Full. |
| [Shared exact answers](/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/memory/jackson-answers-record.md) | Entries beginning “His clarification (exact, 2026-11-05),” “Draft limit,” “Edit review,” “Train reads,” and the done-list correction. | Relevant exact entries opened, not entire file/transcripts. |
| S/plans/minimal-loop-plan.md | “Current direction after Jackson’s correction” through “Completion rule for this plan.” Preserves full path and accepted exhaustive-first-review requirement; planning/research, implementation stopped. | Current proposal fully; historical sections partly. |

These depths describe this helper's actual reads, not certification of the sources' own historical claims or complete formal-skill execution. Source: discovery outputs. ˢʳᶜ

## Existing review instructions to apply

- **Contract first:** preserve Jackson's exact request and accepted done-criteria; one file per review run, connected files identified separately. The train's contract station precedes review. Source: train “Stations, in order.” ˢʳᶜ
- **Do the exhaustive work before round 2:** write the checklist first; check all script-checkable lines; build/attack checkable prototypes before review within actual execution permission. Round 1 exhausts the source/work; later rounds are crumbs/triple check. Source: Battery “Plans pass review in three rounds at most.” ˢʳᶜ
- **Whole first-round discovery:** every piece gets correctness/readability/design/security/waste questions; whole-work lenses cover request, contradiction, silent failure, test gaps and supplied rules. A finding needs a concrete failure path. Source: `roundJobs`, `FIVE_AREAS`, `finderPrompt`; finder orders. ˢʳᶜ
- **Finish discovery before challenging findings:** all finder returns/retries finish, then dedupe, then independent refutation. Unread pieces block in the same round. Source: `findRound`, `runFinders`, `reportRound`. ˢʳᶜ
- **Challenge, do not rubber-stamp:** fresh refuters reopen bytes. High findings get three refuters, requiring two supporting judgments; others get one. Unjudgeable findings remain unresolved. Source: `judge`, `knock`, `recheck`; refuter orders. ˢʳᶜ
- **Find the cause:** dedupe equivalent faults; join shared causes; verify assumptions, rival cause, propagation and a falsifiable prediction; state evidence grade and bounded fix proof. Source: `dedupe`, `joinCauses`, `rootOne`; investigator “Root mode.” ˢʳᶜ
- **Fix and independently verify:** in authorized built-work fix mode, another helper writes the behavior test without the proposed root/fix; see it fail for the named cause before repair; repair the class within approved files; read changes back; independent feature check; same test must pass; round-wide check after all fixes; later readback/refutation. Source: `testStepPrompt`, `testFirst`, `fixPrompt`, `fixCause`, `featureCheckStep`, `afterGate`; fixer/runner personas. ˢʳᶜ
- **Preserve stops:** no CLEAN with open findings, missing coverage, cap hit or absent/failed required current check. Final round makes no fixes. Stalled cases receive the design/risk/testing council. REPLAN requires the same fault remaining through all three rounds and then Jackson's approval before re-run; other unresolved final results go to him. Source: `finish`, `runCouncil`, `lastRoundVerdict`; train stop/resume sections; routing code. ˢʳᶜ
- **Finish the whole train only through its remaining stations:** record actual review/trace, read-only outside review with required send consent, current fingerprint and Jackson's explicit approval. A set of hand-launched helpers is not that full execution. Source: train “Stations, in order.” ˢʳᶜ

No claim is made that these finite mechanisms guarantee discovery of all errors. The source itself reports missing coverage and blocked runs as failures, not success. Source: runner `finish`/`reportRound`; current state and minimal-loop proposal. ˢʳᶜ

## Newer accepted instructions versus executable draft

1. **Writing reread:** the shared record's “Edits, whole plan re-read” and later “Split by kind” entries accept rereading the whole writing in rounds 2/3, retaining changed-function-plus-callers for built work. `state.md`, “Open items,” records this as answered but unbuilt. The actual runner's `roundJobs` still uses changed ranges for both kinds after round 1. Preserve the newer client rule; do not claim the existing script implements it. Sources: exact record entries; state; runner. ˢʳᶜ
2. **Headings/functions versus line pointers:** current Battery “Point to rules by name” forbids line-number pointers for changing material. Runner schemas, `QUOTE`, `checkOutsideFinding`, `rangeJobs` and persona instructions require exact path/line fields, ranges and quoted path:line evidence. The source conflict is observable; this discovery neither rewrites the schema nor treats the old requirement as a waiver of the newer rule. Sources: reopened rule; actual runner; refuter order 3. ˢʳᶜ
3. **Old SDLC draft versus later accepted scope:** workflow spec.md still contains Glean modules/questions, while confirmed intent and current train say “Copilot replaces Glean.” The old spec's awaiting-gates status does not replace later exact decisions. Sources: fully opened intent/spec/train. ˢʳᶜ
4. **Prompt drift:** finder order 3 names request/contradiction/rules as the exact lens names, while the runner adds silent-failure/test-gaps. Fixer orders 7/10 retain add-a-check language; actual runner supplies the separate test-first prompt and forbids editing that new test. These are static source differences, not newly reproduced runtime failures. Sources: actual personas, `LENS_HELP`, `testStepPrompt`, `fixPrompt`; helpers reference explicitly discloses the older fixer wording. ˢʳᶜ

## Indispensable runtime requirements and current tool gap

The canonical tree-shake “Orders” requires **Claude Code's Workflow tool** with `scriptPath` and JSON args. The actual script depends on host-provided `agent`, `parallel`, `pipeline`, `phase`, `log` and `args`; it is not presented as an ordinary stand-alone Node command. Its model validation allows only Sonnet/Haiku. The skill explicitly calls its Codex version planned, not built. Source: fully read runner and skill “Orders.” ˢʳᶜ

The coordinator reports that this turn's enabled-tool metadata search for Workflow/scriptPath/the skill name returned `[]`. This narrow result does not prove that no external route exists, but no usable native Workflow entry point in this chat is established. GPT-helper permission does not alter the runner's model whitelist or supply the missing Workflow runtime. No adapter, CLI substitute, native run or experiment was attempted. Source: coordinator's discovery message; runner `MODELS_OK`/`checkArgs`; skill “Orders.” ˢʳᶜ

Read-only preparation here can recover the exact request and accepted criteria, enumerate the single-file target and connected sources, inventory required coverage/source contradictions, and preserve already observed raw evidence and runtime gaps. These are the existing contract/input/discovery obligations, not a new review route or completed train station. Execution-dependent steps remain held under their actual permissions. Sources: train contract station; finder/refuter/investigator instructions; bounded discovery assignment. ˢʳᶜ

The `.agents` copies are not interchangeable with the canonical `.claude` sources. Static diffs show B/.agents/skills/bat-code-review-workflow/SKILL.md rewrites Claude paths to `.Codex`; its tree-shake entry claims “Codex's Workflow tool” while still calling the Codex version planned/unbuilt. Its workflow.js lacks `.claude`'s newer `latestCheck`, `kind`, `fix` and check-evidence result additions. The ~/.claude/skills links actually target the .claude folders. Source: opened .agents sheet, exact `diff -u` outputs and `ls -ld` link output. No compatibility or enforcement claim is drawn from the copied text. ˢʳᶜ

## Lookup/read limitations

The coordinator reports two initially guessed candidate-document paths were absent. That was a lookup failure, not evidence that the draft was absent; actual train/spec/state/persona sources are located above. Their guessed names were not supplied to this helper, so this record does not invent them. Source: coordinator's closeout discovery message. ˢʳᶜ

Historical task_plan.md was searched and read in portions; some aggregate outputs truncated and the entire historical log was not completed. Later historical minimal-loop sections were only partly read. `.agents` train changes and runner differences were inspected by static diff; that alternate runner was not independently read in full. train_ledger.py, train_watcher.py and copilot_check.py were identified through the train/route sources but not fully opened in this bounded lookup. No fresh official-runtime-doc verification, original-transcript audit, model experiment or runtime-readiness certification occurred. Source: discovery tool inventory. ˢʳᶜ

Next: coordinator integrates the actual draft instructions and explicit source/runtime conflicts. This source map supplies no new protocol design or authority. Any following narrow record check is limited to exact user-word fidelity and no unapproved authority expansion; it is not a fourth model review. Source: coordinator's latest bounded record-integration assignment. ˢʳᶜ
