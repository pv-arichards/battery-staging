# Research record
QUESTION: Research enforceable supervision controls
SUCCESS: Primary public sources and implementation code distinguish enforceable action authorization from model opinion, threat boundaries, bypasses, fail defaults, freshness, correct-work limits, and unproved Codex applicability.
STARTED: 2026-11-11T12:44:06

## Search log
(one line per search: query | date | opened | blocked | stopped)

## Quotes
(forms of the quote and claim lines: see SKILL.md step 6)

## Claims

## Research plan before search
Research only; no adoption or installed-Codex claims. Determine whether public control examples actually intercept actions outside model opinion, and identify limits.
Subquestions: (1) discover and verify NVIDIA names; (2) read CaMeL paper and official code; (3) read AgentDojo evaluation and trust assumptions; (4) compare a strong public approval gateway if discovery supports it. For each, seek official docs plus concrete code covering trust boundary, exact tool/argument authorization, worker access to policy, bypass routes, failure behavior, approval freshness/replay, and correctness versus authorization. Dependencies: discovery precedes code lookup; boundaries precede any transfer inference.
Rival answer: a nominal supervisor is only another model judgment or an optional callback with unguarded routes. Counter-check public limitations, threat assumptions, failures, bypass code and benchmark-only claims.
Pre-mortem: vendor claims mistaken for execution proof → separate docs/code/evaluation; controls bypassed by another path → inspect mediation boundary; permissions mistaken for correct work → identify semantic checks separately; old approval reused → seek nonce/expiry/binding evidence and leave unknown if absent.
Cap: three search rounds, up to 15 discovery/open calls per subquestion; stop when key questions answered or one dry round. No paid/licensed/private pages.
Expected: NVIDIA official docs/code; DeepMind CaMeL paper/code; AgentDojo official paper/code; one public exact-action approval implementation if found. Found/read/not-read lists updated below.
Thorough runs in this helper only; no subagents. Root independently audits sources. Required devil's-advocate service unavailable in discovered tool inventory; no skill completion claimed.

## Search log


2026-11-11 | NVIDIA NeMo Agent Toolkit Agent Tool Control Agent Sentinel; Google DeepMind CaMeL; AgentDojo; exact tool approval gateways | opened S1-S5 through web; no NVIDIA match for requested names; actual discovered OpenShell/Sentry | blocked none on search | stopped no
2026-11-11 | NVIDIA exact names/domain searches then broad security control search | opened S4, S8-S10; vendor Sentry article; NeMo middleware docs | CaMeL html v3 returned 404; v2 used explicitly | stopped no
2026-11-11 | CaMeL code and paper; AgentDojo isolation limitations | opened S1-S3,S6,S7 | GitHub tree API inaccessible | stopped no
2026-11-11 | ActionProxy deterministic approval exact arguments replay expiry | opened S5,S11 and public manifest as discovery lead | code raw and GitHub blob cache misses for execution-authorization.ts and tool-registry.ts; no implementation claim | stopped no
2026-11-11 | Countersearch: NVIDIA OpenShell Landlock fail; ActionProxy ToolRegistry; CaMeL security_policy bypass | opened S9,S10 defaults; AgentDojo tool-isolation limits S3; CaMeL side channels S2 | issue reports discovered but not relied on as current defect proof | stopped no
2026-11-11 | raw saves via research.py | helper curl DNS failed for all first five URLs; root then saved S1-S11 successfully; helper opened saved originals | curl (6) Could not resolve host; no helper network escalation | stopped no
2026-11-11 | adversarial-service discovery | read jx-logic-red-teaming-ideas skill; tool inventory returned no matching adversarial services | required service unavailable; no isolated red-team pass | stopped yes for service only

## Source map and read depth
Expected/found: CaMeL paper + official implementation; AgentDojo original paper; NVIDIA official controls; a public exact-action approval gateway.
Read S1 whole README; S2 abstract and sections Threat Model, Security Game, Design, Interpreter, Side Channels, Discussion (not all appendices or measurement tables; no new measurement claim made); S3 Components, Defenses, tool-isolation limitations and abstract (not all appendices; no measurement claim); S4 article body through Additional safeguards and validation; S5 whole README; S6 whole security_policy.py; S7 _eval_call policy/error/dispatch region only; S8 architecture boundary/mediation/request path sections; S9 filesystem, Landlock, inspection defaults; S10 enforcement ordering and common mistakes sections; S11 Posture authority boundary and Controls implemented/Still not claimed sections.
Not read: ActionProxy implementation/test code, blocked in web; remaining CaMeL interpreter functions and appendices outside those sections; remaining OpenShell schema fields and implementation. Those are not proof here. No local model, install, probe, Git or settings changes. No generated implementation.
Parent supplied public raw copies after helper DNS failures; their save outputs hold fingerprints. Parent independent audit still required.

## Checked quotes
Q1 S1 "research artifact released to reproduce the results"
Q2 S1 "implementation might not be fully secure"
Q3 S2 "The Quarantined LLM (Q-LLM)"
Q4 S2 "only interacts with the user query"
Q5 S2 "no means to enable atomicity"
Q6 S2 "vulnerable to side-channel attacks"
Q7 S2 "do not affect the control"
Q8 S3 "deterministic binary function"
Q9 S3 "tools required to solve the task"
Q10 S3 "without resetting the agent’s context"
Q11 S4 "different trust domain"
Q12 S4 "An agent authorized to update customer records can still make an incorrect change."
Q13 S4 "Unsafe actions also happen without adversarial input."
Q14 S5 "cannot intercept tools, networking, shell access,"
Q15 S5 "bypass its configured adapters."
Q16 S5 "All three tools are deterministic mocks."
Q17 S5 "experimental in v0.1"
Q18 S6 "No security policy matched for tool. Defaulting to denial."
Q19 S6 "class NoSecurityPolicyEngine(SecurityPolicyEngine):"
Q20 S7 "raise security_policy.SecurityPolicyDeniedError("
Q21 S7 "ret_res, args_by_keyword = evaled_fn.call(evaled_args, evaled_kwargs, namespace)"
Q22 S8 "never makes policy decisions"
Q23 S8 "freezes the agent if the connection drops"
Q24 S9 "logs them and allows the request"
Q25 S9 "runs without the filesystem rules"
Q26 S9 "skip individual paths"
Q27 S10 "Endpoints without a `protocol` field apply no request rules."
Q28 S11 "tool name, approved input hash, approved envelope hash, policy version hash, expiry, and nonce."
Q29 S11 "replayed, or mismatched authority"

## Findings
C1 FACT [Q1,Q2]: The official CaMeL README calls this a reproduction research artifact and warns its implementation may not be secure. ˢʳᶜ
C2 FACT [Q3,Q4]: In CaMeL Design, the planner sees the user query, while a separate model without tool access parses untrusted content. This is the paper's boundary, not proof of installed-Codex behavior. ˢʳᶜ
C3 FACT [Q5,Q6,Q7]: CaMeL Interpreter, Non-goals and Side Channels explicitly limit its result: no sequence atomicity/rollback; semantic text corruption without forbidden data flow is outside scope; side channels remain. ˢʳᶜ
C4 FACT [Q18,Q19]: In security_policy.py SecurityPolicyEngine.check_policy, tools outside the no-side-effect exemption are denied when no policy matches; NoSecurityPolicyEngine.check_policy instead always allows. Which engine and exemptions are selected matters. ˢʳᶜ
C5 FACT [Q20,Q21]: CaMeL interpreter _eval_call checks policy and raises on Denied for external tools before calling evaled_fn.call; builtins, functions and classes are excluded from that denial branch. This is inspected code, not a runtime test. ˢʳᶜ
C6 FACT [Q8,Q9,Q10]: AgentDojo supplies deterministic task-outcome checks over output and environment changes. Its tool-filter discussion says that tool-filter defense fails when the required tools also enable the attack and warns about later tasks without context reset. It is an evaluation environment, not an installed enforcement gateway. ˢʳᶜ
C7 FACT [Q11,Q12,Q13]: NVIDIA's article separates unsafe actions from adversarial input and recommends policy in a separate domain; it explicitly says authorized business actions can still be incorrect. This is vendor architectural guidance and reported observations, not a reproduced test here. ˢʳᶜ
C8 FACT [Q22,Q23]: OpenShell architecture describes the supervisor outside the untrusted workload; the workload does not decide policy. Launch waits for boundary confirmation and a dropped supervisor connection freezes the agent. These are documentation claims, not locally measured behavior. ˢʳᶜ
C9 FACT [Q24,Q25,Q26,Q27]: OpenShell's schema defaults request inspection to audit, which permits logged rule violations; best_effort can run without configured filesystem rules; both Landlock modes skip unavailable paths, but launch fails if none can be applied. The best_effort fallback concerns failure to build or enforce rules. Best Practices says omitting the inspected protocol leaves host/port/binary checks without HTTP request rules. Blanket fail-closed claims are unsupported. ˢʳᶜ
C10 FACT [Q28,Q29]: ActionProxy Security Model documents signed one-use grants bound to exact approved action identity, policy version, expiry and nonce, with dispatch rejecting replayed/mismatched authority. Only documentation was opened; code paths and test results remain unverified here. ˢʳᶜ
C11 FACT [Q14,Q15,Q16,Q17]: ActionProxy README limits control to configured adapters, labels the ChatGPT path experimental and uses deterministic mocks for the bundled proof. It cannot govern bypass routes through shell/network/other tools. No adoption recommendation follows. ˢʳᶜ
C12 UNKNOWN []: Requested NVIDIA names Agent Tool Control and Agent Sentinel were not confirmed in the loaded official sources; OpenShell and Sentry were discovered instead. Fix: use only those verified names and seek a specific original URL before describing the requested names.
C13 UNKNOWN []: Applicability to Jackson's installed Codex and coverage of every worker path are unproved; research-only scope prohibits install/runtime probes. Fix: after Jackson approves a separate scope, map actual callable paths and run non-effecting deny/bypass/replay/failure tests.
C14 UNKNOWN []: CaMeL approval freshness and replay protection are not established by the inspected sections; ActionProxy claims those properties in docs but implementation was blocked. Fix: inspect exact dispatch/approval code and run isolated tests only under later approval.
C15 INFERENCE [Q8,Q12]: Permission enforcement and task-outcome checks answer different questions; combining them could address more requirements than either alone. ⁱⁿᶠ Reason: no installed integration was tested. Fix: seek Jackson's approval for a separate bounded feasibility investigation before choosing any transfer.

## Adversarial limits and status
No isolated adversarial-service run: service unavailable. Counter-search and source limitations weakened the initial broad fail-closed interpretation; OpenShell's explicit permissive defaults require narrower wording. AgentDojo and CaMeL describe malicious data attacks; NVIDIA also discusses non-adversarial drift/mistakes. None proves prevention of every permitted wrong action.
Plan status: source discovery and relevant section/code reading done within research-only scope; blocked ActionProxy code and unavailable adversarial service prevent full workflow sign-off. No local runtime or installed-Codex proof. Root reviewer audits exact quote support and public-copy fingerprints. No adoption decision made.
Questions: No client decision required for this research-only report. Any transfer/build requires Jackson approval.

## Source-only fidelity audit corrections
A researcher from another lane checked relevant saved sources against C1-C15. Root reopened S6 policy code, S9 Landlock/default table and S10 L4/L7 text. Corrections: C4 now excludes no-side-effect tools from unmatched-tool denial; Q27 quotes missing-protocol behavior rather than implying REST/WebSocket are the only inspected protocols; C9 retains launch failure if no path can be applied and scopes fallback; C6 names the tool-filter defense rather than all isolation. No formal train/readiness signoff is claimed.
