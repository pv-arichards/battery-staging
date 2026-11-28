# Battery agent help — constraints draft

Status: written constraints and proposed verification; no runtime enforcement claimed. Updated 2026-11-12. Sources: REQUESTS.md, U08–U09; supplied Global Contract; Battery AGENTS.md. ˢʳᶜ

## Governing limits

U11 and CLIENT-DIRECTIONS.md supersede earlier tracker and candidate-DoD wording. Current help callers are Codex/Claude; keep tracking local and push nothing before Battery MVP passes. Determine DoDs by actual interview/grilling, not this document's candidate checks. ˢʳᶜ

1. Preserve the requested outcome, exact user decisions and unresolved work; drafts, confidence and votes cannot grant user authority. Source: U05, U09; Battery AGENTS.md, “You are never the client”. ˢʳᶜ
2. Maintain request → requirement → acceptance → task/evidence links and the live TODO before dependent work. Source: U09. ˢʳᶜ
3. Keep capability-map, spec, plan, task, implementation and release approvals distinct. Source: invoked spec-driven-development, “The Gated Workflow”. ˢʳᶜ
4. Preserve current verification requirements, failures and client-controlled exceptions. A passing report must concern the actual requested behavior. Source: Global Contract, “Verify”; Battery AGENTS.md, “Test what Jackson asked for”. ˢʳᶜ
5. Match existing Battery precedent and reuse only where suitable; no adjacent refactor or speculative framework. Sources: U07–U08; karpathy-guidelines, “Simplicity First”; code-simplification, “Scope to What Changed”. ˢʳᶜ
6. Measure efficiency without dropping needed work. No cost, latency, coverage, context, concurrency or retry threshold is invented or silently ratcheted. Sources: U08; performance-optimization, “Correctness gates the metric”; Global Contract, “Never guess”. ˢʳᶜ
7. Use the required Battery review route for formal readiness; a source audit, self-review or structural script cannot substitute. Sources: Battery AGENTS.md, “Plans pass review in three rounds at most”; bat-code-review-workflow, “Stations, in order”. ˢʳᶜ
8. Keep company access, model identity, source availability and provider failure explicit; no unverified cross-model independence or universal host coverage claim. Sources: U03–U04; Jury, Step 7; supervisor evidence map, “Action routes”. ˢʳᶜ
9. Git writes require the user's specific authorization. No code, dependency install, settings change, external send or activation follows from this documentation draft. Sources: Battery AGENTS.md, “Git writes wait for Jackson's yes”; current authorization in U09; doubt-driven-development, “Cross-model escalation”. ˢʳᶜ
10. Protect instructions, permissions, holds and open work through delegation and context recovery. Source: context-engineering, “Restartable Session Boundaries”; U09. ˢʳᶜ
11. Maintain the long-range decision map and dependency frontier locally; execute only eligible authorized pieces, retain opportunities and verify integration separately. U11 pauses the earlier GitHub tracker convention; Battery one-file rules remain applicable. ˢʳᶜ
12. Estimate todos with an explicit basis/uncertainty to inform attention, helpers, council size and review depth; do not turn rough effort estimates into measured facts or fixed unvetted allocations. Source: U11. ˢʳᶜ
13. Use By-the-Book sources and justify any other basis. Log, document and triage failures; prioritize preventive planning for Battery reliability while preserving simplicity and resource/context efficiency. Source: U11. ˢʳᶜ
14. Separate Jury ownership from related work while preserving the same governing rules and uniform skill baseline across opened chats; record transfers and dependencies rather than silently dropping or duplicating work. Source: U12–U13; AGENT-WORK-CONTRACT.md. ˢʳᶜ

## Proposed enforcement record

These are proposed (mine) acceptance checks, not installed controls. ⁱⁿᶠ Next: specify executable checks against the selected host/stack before calling them enforced.

| Dimension | Required observation | Mechanism/status | When to verify |
|---|---|---|---|
| Requirement retention | Each request has a requirement/disposition; no lost active obligation after resume. | Document trace/readback now; behavioral recovery trial pending. | Intake changes, delegation, resume, completion. |
| Evidence integrity | Decisive claims match opened applicable sources/current outcomes; stale or altered inputs invalidate affected results. | Human/source inspection now; current-state check pending. | Before judgment and dependent action. |
| Correctness | Known violations rejected; valid work succeeds; checker failure is visible. | Fixture/runner selection pending; no tests reported as passing. | Proposed module acceptance and integration. |
| Provider access | Actual permitted record retrieval and complete result; outages and missing seats visible. | CLI/interface discovery partial; authenticated end-to-end proof pending. | Provider acceptance and changed configuration. |
| Model diversity | Selected/observed underlying model distinguished from app name; unknown identity retained. | Provider-specific identity evidence pending. | Each run where diversity is claimed. |
| Resource use | Total/per-provider calls, tokens, available cache usage, actual cost, elapsed time and process memory where available; missing metrics explicit. | Baseline and instruments not selected; no savings claim. | Representative old/new comparisons. |
| Context sufficiency | Governing decisions, permissions and relevant original evidence survive focused briefs and recovery. | Inventory/retrieval checks proposed; behavioral comparison pending. | Brief creation, changes and resume. |
| Review and user approval | Real required review evidence and exact applicable user answer; no fabricated receipt. | First run stopped without a verdict; U77 SPEC run completed BLOCKED; U91 scheduling-question run completed REPORTED with40/40 helpers. U78/U92 source reconciliations are retained; no final independent clearance. See SESSION-RECORD-REVIEW-OUTCOME.md and SCHEDULING-REVIEW-OUTCOME.md. | Each approval gate. |
| Scope and safeguard changes | Changed requirements/checks/permissions remain attributable and explicitly accepted where needed. | Diff/record review proposed; protection mechanism unselected. | Before dependent work or release. |

## Numbers and exceptions

No numeric service budget or performance baseline has been measured or accepted in this draft. Generic skill examples such as coverage percentages, frontend timing targets and retry counts are not this initiative's targets. Sources: REQUESTS.md; constraint-driven-development, “Detect before you ask”; U08's measurement requirement. ˢʳᶜ

No exception has been granted by this document. Before adopting one, record its exact rule, scope, reason, authority, owner, expiry/review condition and affected evidence; do not invent an expiry. Source: Global Contract, “Ask, never assume”; constraint-driven-development, “Exceptions”, subject to user authority. ˢʳᶜ

Constraint-driven-development's default guesses, warn-first period, silent tightening and automatic ratchets do not override the user's existing evidence, approval or failure-reporting rules. Source: supplied skill, Steps 2/6/7; Global Contract. ˢʳᶜ

## Current applicability

No service stack, running web URL or production code exists in this draft package. Frontend budgets, accessibility scanners, dependency installs and generic test-coverage percentages therefore remain unselected rather than copied as pretend enforcement. Source: actual workspace inventory and SPEC.md, “Technical sections”. ˢʳᶜ

Current continuation: U94 reiterates carrying authorized work forward until the objective is met. No approval or readiness check is waived. Goal-tool status remains the older BLOCKED state; direct chat work continues and the exposed goal-update API has no active/resume status. Source: work/review-scheduling/continuation-correction-source.json, actual get_goal result and current tool schema. ˢʳᶜ
