# Estimating Battery work — research findings

2026-11-12. Working research, not approved estimation policy, model allocation, execution authority or independent review. Jackson rejected the premature estimation question and instructed: “Do research on how estimation works. Don't vibe this. You should know better.” Source: current exact reply. ˢʳᶜ

## Findings first

Software sizing, forecasting resource use and choosing a capable model are different problems in the sources below. Microsoft defines points as relative work; GAO estimates costs from defined scope and data; RouteLLM learns comparative model performance from examples. None supplies a tested Battery points-to-model conversion. Sources: Microsoft Work Items; GAO chapter 10; RouteLLM section 3, opened below. ˢʳᶜ

The previous question is withdrawn, not answered or approved. Points per partition remain Jackson's requirement; their scale, calibration and routing meaning remain unsettled. Source: exact earlier blueprint instruction in BLUEPRINT-NOTES, “Earlier blueprint instruction,” and current rejection. ˢʳᶜ

## What established methods actually provide

| Method | Basis and limitation |
|---|---|
| Relative sizing | Microsoft defines effort/story points/size as relative required work, separately from acceptance criteria and value. This describes software planning, not measured agent runtime. [Work Items, Epics and Features / User Stories](https://microsoft.github.io/code-with-engineering-playbook/documentation/guidance/work-items/). ˢʳᶜ |
| Refinement before sizing | Scrum defines refinement as breaking down and clarifying items, including size. The people doing the work size it. This section supplies no Battery scale or resource mapping. [Scrum Guide, Product Backlog](https://scrumguides.org/scrum-guide.html#product-backlog). ˢʳᶜ |
| Analogy | Use actual cost of comparable work, adjusting for justified differences. Weak comparability and subjective adjustment undermine the result. [GAO chapter 10, Analogy Cost Estimating Method](https://www.gao.gov/assets/d20195G.pdf#page=115). ˢʳᶜ |
| Bottom-up estimation | Estimate detailed work components and combine them. Requires sufficient detail; omissions, accumulated errors and estimation expense are limitations. [GAO chapter 10, Engineering Build-Up](https://www.gao.gov/assets/d20195G.pdf#page=118). ˢʳᶜ |
| Statistical estimation | Derive relationships between costs and their drivers from historical data; disclose statistics, assumptions and sources. A guessed multiplier is not that method. [GAO chapter 10, Parametric Cost Estimating Method](https://www.gao.gov/assets/d20195G.pdf#page=120). ˢʳᶜ |
| Uncertainty and updating | Show ranges and their drivers; update as data or conditions change. Dependencies matter when combining uncertainty. [GAO chapters 10–12 and 15](https://www.gao.gov/assets/d20195G.pdf). ˢʳᶜ |
| Structured expert judgment | Jørgensen recommends historical justification, explicit uncertainty, re-estimation and distinguishing forecasts from budgets. Planning Poker reveals separate estimates simultaneously, then discusses differences; the seminar also warns against excessive discussion. This is human-team guidance, not evidence that several LLMs produce independent or accurate estimates. [Simula seminar, recommendations / checklists / Planning Poker](https://web-backend.simula.no/sites/default/files/publications/Simula.SE.186.pdf). ˢʳᶜ |

GAO's “point estimate” means one numerical cost estimate; it does not mean story points. Its chapter 10 develops a cost estimate using the methods above. Source: opened chapter heading and method descriptions. ˢʳᶜ

## Evidence specific to agents

- **Asking the model for minutes is not calibration.** AgentTime compares forecasts with separate measured runs on 222 tasks. Forecasts generally overestimated runtime. Its limitations include single runs per task/duration, serving-speed effects, a small model roster and one duration-instruction wording. This preprint is evidence against trusting unaudited self-estimates, not a validated Battery forecast or provider ranking. [AgentTime, sections 3, 4.2 and 6](https://arxiv.org/html/2610.09944v2). ˢʳᶜ
- **Human task hours are not agent runtime.** METR explicitly distinguishes its human-duration-based success horizon from how long an AI works, and warns about measurement precision. The source is a researcher note with less review than METR research posts. [METR, Clarifying limitations of time horizon](https://metr.org/notes/2026-01-22-time-horizon-limitations/). ˢʳᶜ
- **Model routing has empirical precedents.** RouteLLM trains on response preference comparisons, then selects between models using predicted comparative performance and a cost threshold. It studies query-to-answer routing; that does not establish end-to-end tool execution, supervisor/Jury handoffs or Battery DoD compliance. [RouteLLM, sections 3–4](https://arxiv.org/html/2406.18665v4). ˢʳᶜ
- **More workers have costs and dependency limits.** Anthropic reports substantial token overhead and identifies shared-context and tightly dependent work as poor fits for its research system's parallel approach. Its measurements describe that system, not Battery. [Anthropic, multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system). ˢʳᶜ
- **Consequences remain visible.** Microsoft assesses risk through likelihood and impact, with mitigation and contingency planning. This supports recording consequences rather than hiding them inside a size number; it does not establish Battery's review threshold. [Microsoft Risk Management, General Guidance](https://microsoft.github.io/code-with-engineering-playbook/agile-development/advanced-topics/backlog-management/risk-management/). ˢʳᶜ

## Pre-mortem before the Battery proposal

These are anticipated failures, not observed Battery measurements. ⁱⁿᶠ Reason: no estimation experiment was run for this research. Fix: challenge these cases during the approved policy review and later calibration.

- Fails if points become invented minutes or model tiers → guard by retaining the comparison basis and separate measured cost/time evidence. Next: reject unsupported conversions.
- Fails if a cheap first attempt creates expensive correction → guard by counting retries, integration and required review. Next: compare total accepted completion cost.
- Fails if splitting work hides a shared blocker → guard by recording dependencies and integration work. Next: challenge the combined schedule, not only each partition.
- Fails if a low-size permission change receives weak scrutiny → guard by recording consequences independently. Next: include a consequential small change in the routing review.
- Fails if estimation becomes another large subsystem → guard by extending existing task records first. Next: require measured need before adding a learned router or forecasting service.

## Candidate approaches — no selection implied

| Approach | Benefit | Cost / guard |
|---|---|---|
| Points plus expert judgment | Small administrative burden; directly preserves per-piece sizing. | Resource predictions remain judgment until checked. Guard: name analogous tasks, assumptions and uncertainty; compare with actuals. |
| Points plus measured completion history — proposed first evaluation | Connects size to observed results while keeping cost, time and consequences distinguishable. | Needs representative accepted work and versioned records. Guard: mark missing history explicitly; authorize bounded calibration before numeric routing. |
| Learned model router | Research precedent for automated cost/quality tradeoffs. | Training, evaluation and maintenance burden; query-routing evidence does not validate agent workflow routing. Guard: defer unless simpler recorded rules prove inadequate. |

Provisional preference: evaluate the middle approach using the existing task record, not a new service. ⁱⁿᶠ Reason: external sources establish methods, but cannot prove which implementation meets Battery's approved quality/cost requirements. Fix: obtain policy review and permission for representative calibration before choosing numerical rules.

### How that evaluation would work

This is a proposed Battery adaptation, not a sourced claim of proven operation. ⁱⁿᶠ Reason: the native supervised workflow and comparable measurements remain unproved. Fix: review these steps against the existing role contracts and approved DoDs before execution.

1. **Define the complete partition.** Name its accepted result, inputs, dependencies, permissions and required evidence; include research, verification and integration effort. Do not estimate only typing the change.
2. **Find comparable accepted work.** Record what makes it comparable and what changed, including task family, model/effort, tools and harness version. With no comparable evidence, label the estimate uncalibrated; propose bounded discovery rather than invent precision.
3. **Size relatively; forecast separately.** Attach the required points to explicit local comparison tasks once anchors/scale are approved. Forecast cost and elapsed time only from adequate evidence, with assumptions and ranges. Do not label a guessed range “80% confidence.”
4. **Choose permitted resources against the completion standard.** Compare evidence for capable options, including correction and review overhead. Keep consequence/authority checks visible. Do not assume more points require more agents or that a nominally stronger model always wins.
5. **Use existing review roles.** Claude proposes the task breakdown and basis; Codex challenges them in plan review. Preserve the required Jury route and its owner's protocol. No extra routine estimator/checker is proposed.
6. **Record actual accepted completion.** Preserve failures and retries as well as successful runs; separate worker runtime, elapsed waiting and review cost where observable. Reassess remaining work when scope, evidence, dependencies or the model/harness change; preserve the original forecast for comparison.

Concrete distinction, not an estimate: editing one approval condition may be a small change with serious consequences; updating many independent descriptions may be larger repetitive work with different risks. Neither example establishes a point value, model assignment or review threshold. ⁱⁿᶠ Reason: these are illustrative cases, not measured Battery tasks. Fix: test the approved method against actual examples before routing work.

## Read bounds and unfinished work

- Direct primary-source reads: Microsoft substantive work-item/risk sections; Scrum Product Backlog section; GAO selected analogy/build-up/parametric/sensitivity/dependency/update passages; Simula selected terminology, historical-data, checklist and Planning Poker passages; AgentTime abstract, setup, forecasting and limitations; RouteLLM formulation and routing-overhead passages; METR limitations opening; Anthropic architecture/dependency/overhead passages. These are bounded reads, not full-book or full-appendix reviews. Sources: this turn's returned source text. ˢʳᶜ
- Broad combined web responses were truncated; unread portions were not used as evidence. GAO's 476-page report and paper appendices were not read end to end. Source: actual tool output and bounded reads above. ˢʳᶜ
- Initial research was direct; its background-researcher step remains unfulfilled. Jackson subsequently authorized one fresh GPT-6.1-sol/high-effort/read-only challenge of ESTIMATION-PREPARATION, now completed with five findings; ESTIMATION-DRAFT-CHALLENGE records source coverage and limits. This does not retrospectively fulfill delegated research, independently re-review root's corrections or provide formal Battery clearance. Sources: exact answer in BLUEPRINT-NOTES, actual dispatch/result and saved challenge. ˢʳᶜ
- No calibration run, point scale, model roster, numerical forecast, budget, review threshold or allocation formula was selected or activated. Source: this turn's research/documentation actions. ˢʳᶜ

Next: preserve revision-specific correction checks, resolve the required re-review route, then address residual policy choices before any authorized calibration. Do not ask Jackson to supply facts that research or completed-work records can establish.
