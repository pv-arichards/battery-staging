# Receipt: audit of battery expert brief

Date: 2026-10-22
Auditor: independent agent (read-only except this file)
Verdict: **FAIL** (2 PASS, 3 FAIL). The brief needs the fixes below before Andre builds on it.

## Inputs read in full
- Brief: `agent-workspace/sessions/10.22.26-battery-expertise/research/00-expert-brief.md` (152 lines)
- Reports 01 (235 lines), 02 (279), 03 (260), 04 (167) in the same folder
- Verifier journal `.../wf_48bc609d-119/journal.jsonl` (17 rows; verify rows 12, 13, 14 = 35 checks each, index 0-based)
- Battery: `CLAUDE.md`, `AGENTS.md`, `docs/agents/{issue-tracker,triage-labels,domain}.md`, `.claude/settings.local.json`, `README.md`, all 15 SKILL.md frontmatters, full bodies of `implement`, `ship-pr`, and `10x-team` lines 54-90, 254-272, 405-480 plus greps
- Also read for check 4: memory files `rubrix-deprecated-for-battery.md`, `build-in-vetted-partitions.md`
- One live fetch to settle a doubtful sub-claim: harness-design-long-running-apps (see check 1)

Index mapping used: 01 finding n = verify row 12 index n. 02 numbered finding N = row 13 index N-1. 03's findings array has 35 items against 38 in its report; 03 verify indices map to the findings array, not the report numbering (report items C5, D3, D14 were never verified; the brief does not use them).

## Check 1: [Sourced] claims trace to "holds" findings. PASS (with notes)
Every [Sourced] claim in brief lines 14-64 and 73-98 maps to a finding with verdict "holds". Overstated findings are not used by the brief:
- 01#4 (workflows "later definition"), 01#21 (80% variance is BrowseComp only), 01#32 ("weakest area"): not used. The brief never cites the 15x/80% figure or "weakest".
- 02#15 (n16, reviewer subagents at xhigh/max, not high): not used.
- 03 idx 2, 25, 34 (name-matches-directory, exit-2 event dependence, "with gates"): not used. Brief line 61 explicitly says hook edit safety is not covered.
- Brief line 45 ("a newer model removed the need for resets") rests on 01#13, whose verifier note only said "model-specific". I fetched the source: it says Opus 4.5 removed the behaviour and resets were dropped. Claim holds, scoped to Opus 4.5.

Notes (not failures, fix when editing):
- Line 57, feature column "(AGENTS.md via import)" leans on 03 idx 27, verdict overstated: Claude Code now reads AGENTS.md directly when there is no CLAUDE.md; the import is documented for when CLAUDE.md also exists. Reword.
- Line 36: labelled [Sourced, community] yet says "treat as unverified". Source was opened (01#33 holds) but it is secondhand. Use one label.
- Claims with no label and no source: line 58 "Still advisory."; line 98 "Rubrix is described as long contracts" (no source named; 02 report line 30 is the researcher's own inference, and rubrix files were unreadable per 04 line 12).
- Line 5 label legend omits the labels the brief actually uses: [Unverified] (line 62), [Sourced, community] (line 36), [Local, skill list] (line 92).

## Check 2: [Local] claims about battery files. FAIL
Confirmed true: CLAUDE.md is the single line `@AGENTS.md`; AGENTS.md is 17 lines; AGENTS.md line 17 is the "Use these, not the plugin originals" line; seven phases and `docs/progress/<slug>.md` (issue-tracker lines 49-58); domain.md lines 49-53 ADR conflict flag; 10x-team is 525 lines; 13 descriptions start "You MUST use this" (12 role skills + 10x-team); none of those 13 has `disable-model-invocation`; `implement` and `ship-pr` do; role skills run 150-200 lines (150, 152, 153, 158, 158, 159, 161, 163, 166, 175, 180, 200); license files present; ADR template sits in 10x-team Phase 2 (lines 312-340); ship-pr waits on CI before squash merge.

Errors:
1. **Wrong line number.** Brief lines 75 and 85 cite issue-tracker.md line 57 for "Only Andre can skip a phase". It is line 58. Line 57 is the progress-file rule.
2. **Wrong claim: independent judge.** Line 82 says no statement that a separate fresh-context agent runs verification, and defers to "check the body". The bodies answer it. `implement/SKILL.md` spawns a sub-agent to QA "in a fresh context: this context wrote them, so it shares their blind spots", then calls `supermatt:code-review`. `10x-team/SKILL.md` line 265 has a "Fresh-agent check" sub-agent with a written brief. Phase 5 (lines 415-440) itself is "Think as QA/Security" role-play in one context, so the true finding is split: fresh-context judges exist at spec and implement stages, not in Phase 5.
3. **Wrong claim: no sensors.** Line 80 says "Everything read is a guide. No ... test gate". `implement` requires "the repository's full required gate", `&&`-chained so a red check stops the commit; ship-pr stops unless progress file records Verification complete and CI is green; 10x-team has per-phase HARD-GATE checklists. These are prose-enforced, not hooks, so the true statement is "sensors exist only as prose".
4. **Wrong claim: delegation criteria and return contracts.** Line 84 says not seen. 10x-team line 265 gives a sub-agent brief with report items and "Under 300 words"; implement specifies the QA sub-agent's inputs, what to withhold, and "report back without changing repository files". Line 84 admits skill bodies were not read, so "missing" was asserted from headings only.
5. **Count error.** Line 104 says 365 skills; report 04 line 8 says 355 (29 + 326). Verified: 326 plugin SKILL.md files, 27 in `~/.claude/skills` that resolve, 2 project = 29.
6. **Omission that affects the risk list.** 10x-team's state protocol (lines 54-87: `docs/handoff/`, per-role `docs/decisions/<role>/`, and "At Project Start" reads every role folder's `_index.md`) is not in section 4. It is a context-cost risk and a state design the brief says is missing.
7. Line 96 labels "the task and the vault contract say Jackson" as [Local]; no battery file shows this. Source it or label [Inference].
8. Not an error, worth noting: ship-pr treats "no CI" as green (step 8). Against the fail-closed rule in the workspace CLAUDE.md this belongs in "at risk".

## Check 3: local skill inventory (04) sample. PASS
Sampled 35 skills across all five groups. Every path resolves; every evidence quote exists in the file (fact-checking's quote is line-wrapped across lines 61-62, so a single-line grep misses it). Behaviour claims checked and true:
- writing-for-agents (pointers section), writing-great-skills (`disable-model-invocation: true`), writing-skills ("Match the Form to the Failure" line 461; "NO SKILL WITHOUT A FAILING TEST FIRST"), skill-creator (opt-out line 26; with-skill/baseline runs), skill-creation-guide (recurrence/automation/duplication)
- harness-setup (manifest approval line 174; `${CLAUDE_PLUGIN_ROOT}` dependency), harness-review (used/unused/bypassed/drifted line 95), hd-setup (five layers, additive-only guardrail line 46), hd-review (budget-check.sh line 57), hd-maintain (hash-checked apply), harness and evolve (Korean; model names "fable/opus/sonnet"), harness-architect `commands/harness-setup.md` (31,179 bytes, quote present), harnesskit architect/insights/apply (`.harnesskit/` state, proposals with diffs), harness-init (map not encyclopedia, ratchet), agent-harness-construction, retro (`scripts/session-evidence.mjs`)
- verify (fresh-context subagent, three-line return, "Uncertain means drop"), verification-before-completion, fact-checking, jury (`disable-model-invocation: true`, blind votes), loop (fresh subagent per iteration), claude-md-improver, claims-verification, grilling local (house refinement dated 2026-09-10) and supermatt (at most four frontier questions, smallest option), research, wayfinder, setup-supermatt-skills, domain-modeling
- hook-development, plugin-structure, hookify writing-rules, claude-automation-recommender, prompt-optimizer (ECC components confirmed)
Path errors: none. The only fault in 04 is outside the sample set's scope: the brief's 365 (check 2).

## Check 4: section 6 done-condition questions. FAIL
Answerable from files or this session, so they should be restated as confirmations, not asked cold:
- **Q3 supervised or unattended**: memory `build-in-vetted-partitions` (Andre approves each partition), `implement` ("A pull request stays open for a human to merge"), 10x-team line 81 (Andre starts `/implement`, `/ship-pr`). Counter-signal: triage-labels line 11 `ready-for-agent` = "ready for an AFK agent". Ask only to confirm which applies.
- **Q5 phases forced or advisory**: 10x-team line 468 "Every feature goes through every phase" plus HARD-GATE blocks. They are forced in prose today. The open question is whether to enforce mechanically (that is Q4).
- **Q6 where state lives**: 10x-team lines 54-82 already define `docs/progress/`, `docs/handoff/`, `docs/decisions/`, GitHub issues. Open question is only whether that is enough.
- **Q7 role skills as personas or subagents**: 10x-team "Role Switching Rules" and "Think as ..." show personas in one session. "Intentional MUST descriptions": the session skill list shows the plugin originals carry the identical text, so inherited. Only "keep or soften" is Jackson's.
- **Q13 dynamic workflows available**: this very audit chain ran as a workflow (`wf_48bc609d-119`). Availability is established; ask only whether to convert the 7-phase flow.
- **Q1 / Q9**: memory `rubrix-deprecated-for-battery` records Jackson saying rubrix is being deprecated in favour of battery. The brief (line 3, Q1) treats battery's purpose as unknown. The question that remains is which rubrix pieces migrate.
- Q8: whether the two plugins are enabled is observable (listed in this session); only the "stay enabled" decision is his.

Missing done conditions, given the brief's own principles:
- Stop conditions and human checkpoints per phase, plus spend/iteration limits (principle 8). Q10 covers budget only.
- Eval pass threshold and baseline: "better than rubrix" needs a defined task set and bar (principle 10; 01 report line 32).
- Who judges battery changes and what receipt (principle 2). Workspace rule says `checks/` receipt; the brief should state it as a done condition.
- Permission policy for remote GitHub actions (principle 11), beyond Q3's mention.
- Audit of the inherited third-party skills (brief line 97) and what failing it means.
- What happens when a check cannot be established (workspace "fail closed" rule), e.g. ship-pr treating missing CI as green.
- 04 questions dropped in the merge: rigor level per new skill (writing-skills vs skill-creator), whether Korean-source skills are acceptable references, upstream-update reconciliation for edited copies, whether vault/session-memory rules are in scope.

## Check 5: internal contradictions. FAIL
1. Line 137: Q1 "Removes questions 9 and 10 for a single-user case". Q9 is rubrix carry-over and Q10 is model/effort/budget; neither depends on team size. The intended targets are probably Q14 (and Q12/13). Wrong cross-reference.
2. Lines 80/84 vs lines 74 and 76: the brief credits phase gates and ship-pr's CI wait, then says no gates, no test gate, no delegation criteria (see check 2 items 2-4).
3. Line 3 says every claim carries a URL or a file path read; lines 58 and 98 carry neither, and lines 82/84 are conclusions from unread bodies.
4. Line 3 ("goals ... not known") vs memory fact that battery replaces rubrix (check 4).
5. Line 36: [Sourced] label with "treat as unverified" in the same sentence.
6. Line 70 says headings and frontmatter of SKILL.md were read; section 4 nevertheless states what the skills lack (lines 82-84).

## Required fixes (line numbers in the brief)
| Line | Fix |
|---|---|
| 75, 85 | issue-tracker.md line 57 -> 58 |
| 80 | Replace "No ... test gate" with: sensors exist only as prose (implement full required gate, QA sub-agent, ship-pr CI wait, 10x-team HARD-GATEs); no hook or script enforces any |
| 82 | Replace with: fresh-context judges exist at spec (10x-team line 265) and implement (QA + code-review); Phase 5 is single-context role-play. Remove "check the body" |
| 84 | Delete or correct: delegation brief and return limit exist at 10x-team line 265 and in implement; limits on spawn count/effort still absent (verify by grep before saying) |
| 104 | 365 -> 355 |
| 137 | Fix the "questions 9 and 10" reference |
| 36 | Single label; drop the [Sourced]/"unverified" clash |
| 5 | Add the labels actually used to the legend |
| 57 | Reword "(AGENTS.md via import)" per 03 idx 27 |
| 58, 98 | Add source or [Inference] label |
| 96 | Source or relabel |
| Section 4 | Add 10x-team state protocol (docs/handoff, docs/decisions, start-of-project reads of 12 role folders) and ship-pr's no-CI-is-green rule |
| Section 6 | Restate Q3, Q5, Q6, Q7, Q13, Q1/Q9 as confirmations with the file evidence above; add the missing done conditions listed in check 4 |
