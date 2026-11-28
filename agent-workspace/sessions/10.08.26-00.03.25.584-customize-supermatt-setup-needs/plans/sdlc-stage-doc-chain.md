---
name: sdlc-stage-doc-chain
kind: plan
task: sequence-sdlc-stages-docs
state: SUPERSEDED 2026-10-08T11:44:24-04:00: the built vault files are the record (/Users/andre.richardson/Documents/jackson-richards/pv-arichards/solemn-vault/.claude/skills/10x-team/SKILL.md, docs/agents/issue-tracker.md). Later rulings changed the locations in this draft (.10x/ is settings only; tickets in GitHub Issues; records under docs/).
written_at: 2026-10-08T04:52:00-04:00
supersedes: the stage table drafted at 04:26 (it is wrong in the ways listed under "What the 04:26 draft got wrong")
---

# Chain of the 10x-Team SDLC with the Supermatt skills

TARGET CHANGED 10.08.26 05:2x (Andre): the setup goes in `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/solemn-vault`, not jackson-richards. That repo has git (one commit), one file (README.md), no code, no CLAUDE.md or AGENTS.md. So the git and Discovery collisions below no longer apply there; the rest stand. Nothing is written yet.

Sources, all opened this turn (paths in `subagents/28-check-sdlc-chain-claims/` receipt): the 13 skills under `10x-Team` (`10x-team`, `cto`, `product-manager`, `principal-architect`, `staff-engineer`, `engineering-manager`, `senior-engineer`, `sde`, `dba`, `security-engineer`, `qa-engineer`, `devops-engineer`, `sre`) and the Supermatt skills `setup-supermatt-skills` (with its three templates), `to-spec`, `to-tickets`, `triage`, `implement`, `qa`, `code-review`, `grilling`, `domain-modeling`, `wayfinder`.

## The unit
10x-Team's unit is a **feature** with a `<feature-slug>`. Its phases 0 to 6 run on the feature. Supermatt's unit is `.scratch/<feature-slug>/`, holding `spec.md` and `issues/NN-slug.md`. The same slug can name both. Supermatt's tickets are the output of 10x Phase 3 (planning), not a thing that goes through all seven phases. Whether Andre means the feature or each ticket by "a ticket goes through these stages" is open (question 1).

## The chain, derived from what each skill reads and writes
| Phase | Roles (order inside the phase) | Needs first | Writes (gate) | Supermatt skill that fits |
|---|---|---|---|---|
| 0 Brainstorm | all | `.10x/` exists | `.10x/specs/YYYY-MM-DD-<topic>-design.md`, `.10x/status.md`, `.10x/handoff.md`; Andre's review is the gate | `grilling`, `grill-me` (questions); `to-spec` would write a second spec: collision |
| 1 Strategy | CTO, PM | Phase 0 approved | `decisions/cto/<slug>.md`, `decisions/product-manager/<slug>.md`, both `_index.md`, status, handoff | none |
| 2 Design | architect, staff engineer | Phase 1 gate | ADR `.10x/adrs/NNN-<title>.md`, `decisions/architect/`, `decisions/staff-engineer/`, `_index.md`s, status, handoff. "NO ADR = NO IMPLEMENTATION" | `domain-modeling` (glossary; its ADR rules collide) |
| 3 Planning | EM, senior engineer | Phase 2 gate with ADR | `decisions/engineering-manager/`, `decisions/senior-engineer/`, `_index.md`s, status with full task list, handoff | `to-tickets` writes the tickets here, so tickets exist only after the ADR |
| 4 Implementation | DBA, then SDE (+ senior engineer) | ADR exists (Phase 4 gate) and a frontier ticket | `decisions/dba/`, `decisions/sde/`, `_index.md`s, status, handoff | `implement` per ticket (tdd, QA, code-review inside it) |
| 5 Verification | security, then QA | Phase 4 gate | `decisions/security/`, `decisions/qa/`, `.10x/reviews/YYYY-MM-DD-security-review.md`, `.10x/reviews/YYYY-MM-DD-qa-report.md`, status, handoff | `qa`, `code-review` feed the reports |
| 6 Delivery | DevOps, then SRE | QA and security sign-off | `decisions/devops/`, `decisions/sre/`, `_index.md`s, status "Delivery Complete", handoff | `/ship-pr` merges and closes tickets |

Order inside a phase is derived from the role skills' own read lists: `qa-engineer` reads `decisions/security/`; `devops-engineer` reads `decisions/qa/`; `sre` reads `decisions/devops/`. `.10x/handoff.md` holds one Current Handoff, so the last role in a phase must be the one the next phase reads: QA closes Phase 5, SRE closes Phase 6. DBA and SDE each list the other as upstream; the skills do not say which goes first. Schema first is my reading.

## What the 04:26 draft got wrong
1. It said the `Status:` line holds the current stage. In Supermatt, `Status:` holds the triage state (needs-triage, needs-info, ready-for-agent, ready-for-human, wontfix), and `triage` expects exactly one. Stage names there would break triage and `implement`'s frontier test. The phase of a feature lives in `.10x/status.md`.
2. It omitted `decisions/qa/` and `decisions/security/` from the verification stage, and every `_index.md` update.
3. It numbered stages 1 to 7; the skill numbers phases 0 to 6.
4. It never said what each stage needs before it starts.

## Collisions between the two systems (found by reading both)
- **ADRs.** 10x: mandatory for every feature, `.10x/adrs/NNN-<title>.md`, full template with alternatives. Supermatt `domain-modeling`: `docs/adr/0001-slug.md`, one to three sentences, offered only when hard to reverse, surprising and a real trade-off. Two places, two numbering widths, opposite rules. Supermatt skills read `docs/adr/`, so a conflict with a `.10x/adrs/` ADR would never be flagged.
- **Specs.** 10x `.10x/specs/YYYY-MM-DD-<topic>-design.md` against Supermatt `.scratch/<slug>/spec.md`, written by `to-spec`. `to-tickets` accepts a spec path, so one can point to the other.
- **Scaling.** 10x's "Scaling to Task Size" lets an agent write fewer documents and skip the ADR for some fixes. Andre's rule ("only i say which gets skipped") overrides it: the stage doc must say no agent applies the scaling rule.
- **Single shared files.** `.10x/status.md` and `.10x/handoff.md` are one file each, not per feature. Two features in flight, or two agents, overwrite each other's phase and handoff. Andre: "As long as there are no collisions, then fine."
- **Discovery trap.** Every role skill stops when `.10x/` is missing but code exists, and `10x-team` then scans the code and writes `[DISCOVERED]` decisions. `/Users/andre.richardson/Documents/jackson-richards/hooks-build/` has Python files, so the first role skill run would read it. That is "information from other files" that Andre ruled out. A pre-made `.10x/` stops the trap; whether to make one is Andre's.
- **Git.** The gates say "Commit state files: `state(...)`". `implement`, `code-review` and `qa` pin fixed points with git. `/Users/andre.richardson/Documents/jackson-richards` is not a git repository (verified: `git rev-parse` fails).
- **Merge timing.** `implement` leaves tickets open until `/ship-pr` merges and closes them. If each ticket merges at the end of Phase 4, code reaches the default branch before Phase 5 security and QA, against the 10x line "DO NOT ship without QA and Security sign-off". An integration branch per feature would hold it.
- **Task size.** `10x-team` Phase 3: tasks no bigger than half a day. `engineering-manager`: nothing bigger than 3 days. `to-tickets`: each ticket fits one fresh context window.

## Open decisions for Andre (round 1, then round 2)
1. The unit that goes through the phases: the feature, or each ticket.
2. Where the stage docs live: `.10x/` at the root (the skills' hard-coded paths), the ticket's folder, or one docs folder; the last two need every role skill's paths changed.
3. Git: initialise a repository, run without one, or defer the commit gates until one exists.
4. Round 2: which ADR and spec location is canonical; how many features may be in flight; when a ticket's code merges; whether to pre-make `.10x/`.

## Contradictions inside the 10x-Team skills themselves (receipt claims 11, 13, 14)
- Phase 4 says no code without an ADR "regardless of task size"; "Scaling to Task Size" says pure bug fixes can skip the ADR. Andre's rule settles it: no skipping unless he says.
- "After EVERY phase" write state, but Phase 0 has no gate list and no role decision file. Phase 0 writes the spec, status and handoff only.
- Task size: half a day (`10x-team`) against 3 days (`engineering-manager`).

## Sources outside the skills (checked by subagent 28; receipt: `subagents/28-check-sdlc-chain-claims/verification-receipts/2026-10-08-0449-sdlc-chain-claims.md`)
- [Sourced] NIST SP 800-218 (SSDF): practices meant to fit into whatever SDLC an organization uses. [Inference] that it therefore "defines no phases": NIST groups practices into four groups and never states that outright.
- [Unverified] ISO/IEC/IEEE 12207: the ISO pages were blocked. The one readable page (IEEE's description of the 2026 edition) says users "construct a suitable life cycle model, composed of stages that use selected processes". So no model is required; "not aligned to any stage" has no tier-1 text.
- [Inference] The seven phases are the 10x-Team plugin's convention, not an industry standard; the two standards leave the model open.
- [Sourced, two ladders only] GitLab's and Dropbox's engineering ladders widen scope with level, alongside skill and judgement criteria; the tiers do not line up between them. "Typical" is not supported by two ladders.

## Receipt corrections applied (claims 18, 20, 22)
- `to-tickets` local ticket opens with a `# <NN>: <title>` heading, then `Status: ready-for-agent`, then an optional `Blocked by:` line.
- `implement` creates a branch only when on the default branch, runs QA in a fresh sub-agent, and calls `code-review` directly.
- `code-review` takes its fixed point from the user or the default-branch rule, then resolves `git merge-base`; it needs a resolving ref and a non-empty diff.
