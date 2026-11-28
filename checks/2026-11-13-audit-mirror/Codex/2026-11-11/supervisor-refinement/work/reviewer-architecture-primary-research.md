# Reviewer architecture — primary-source research

Research handback for independent checking; no gate change or A/B selection. The assigned comparison is **A:** detailed internal Codex review, with Copilot participating only through Jury; **B:** that same internal review and Jury help, plus a separate outside Copilot review. Source: parent research assignment. ˢʳᶜ

## Answer supported by the evidence

The local outside step adds a separately recorded, read-only judgment against the supplied completion criteria. It does **not** add command execution or automatic proof that a quoted passage establishes a criterion. Internal review already specifies source reading, independent challenges, cause investigation, separately authored failing tests for code, and re-execution after repairs. Sources: [Copilot wrapper](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/copilot_check.py), `build_prompt`, `build_command`, `parse_criteria_lines`, `parse_final_answer`; [Codex instructions](/Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/outputs/CODEX-REVIEW-INSTRUCTIONS.md), “Separate duplicates and challenge findings,” “Establish the intended failing test separately,” and “Correct within scope and independently recheck.” ˢʳᶜ

The research does not establish which complete local arrangement is better. The papers studied different tasks, models and review permissions; no paired A/B outcome record was supplied or produced here. Model variety, separate contexts, distinct evidence access and task-specific checks must be examined separately. A service name is not evidence of independent mistakes. Sources: public-source findings and applicability limits below; local Jury “Model variety confirmed — U64.” ˢʳᶜ

## Local mechanisms: overlap and differences

| Question | A: internal review plus Jury | B: same, plus outside Copilot |
|---|---|---|
| Detailed review | Retains the internal staged procedure, including separate roles and code test execution. | Same internal procedure. |
| Help deciding disputed questions | Jury requires all three assessments, checked evidence, substantive dissent examination and reconsideration when verified evidence could change the decision. | Same Jury process. |
| Additional final artifact check | No separate outside Copilot criterion check by the comparison's definition. | Copilot reads the supplied targets and answers every completion criterion, with quotations or a cannot-check reason. |
| Additional executable proof | None supplied merely by Jury agreement. | The outside wrapper denies shell/write/URL tools; it reads supplied check output rather than executing it. |
| Model diversity | Jury requires at least two approved underlying models across three voting seats; a same-model agreeing pair is permitted and must be shown. | Same Jury rule; outside Copilot auto-selects a model checked against its allowed list. Its brand alone does not establish a different underlying model from other participants. |
| Independent decision authority | Jury returns a recommendation; Jackson closes the case. | Existing train additionally requires the outside pass before final client approval; this research grants no waiver. |

Sources for table: assigned A/B definitions; [Codex instructions](/Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/outputs/CODEX-REVIEW-INSTRUCTIONS.md), the named stages above and “Obtain the required outside review”; [Jury SPEC](/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/SPEC.md), U22–U26, U39 and “Model variety confirmed — U64”; [Jury controls](/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/JURY-CONTROL-DRAFT.md), “Proposed bounded stages”; wrapper `build_command`, `_check_chosen_model`, `_check_model_names`; [original train](/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/bat-code-review-workflow/SKILL.md), “Stations, in order.” ˢʳᶜ

**Where B repeats work:** its request, completion criteria, current target and check output overlap material already required internally. **Where B changes the process:** it obtains another separately recorded judgment in a restricted work folder and routes failure/cannot-check results through the outside-review rules. Source: original train, contract/self-review/outside-review stations; wrapper `make_workdir`, `build_prompt`, `parse_final_answer`. ˢʳᶜ Whether that extra judgment finds otherwise missed faults, instead of repeating the same conclusions, is unmeasured here. ⁱⁿᶠ Fix: compare its verified incremental findings with the completed internal/Jury record on the same approved cases.

### What the wrapper actually validates

`parse_criteria_lines` checks recognized criterion IDs, duplicate answers, status, quote presence/length and normalized quote occurrence in sent text; `parse_final_answer` checks missing answers and verdict/status consistency. It receives criterion IDs rather than criterion meanings. The model is instructed to judge meaning, but these parser checks do not themselves establish that a quote supports the criterion. `_check_record` separately checks execution/result structure, reported edits, usage, model names, tools, skill execution and final-answer structure. Source: wrapper named functions. ˢʳᶜ

This distinguishes an evidence-format guard from a truth guarantee. It does not establish an actual Copilot false judgment, a full accepted run or a bypass of the other checks. Source: same function signatures/control flow and limited probe provenance below. ˢʳᶜ

### When another acceptance reviewer could add value

A standalone acceptance reviewer could add distinct value **if** it checks the finished artifact against the complete approved request after the last correction, reaches its initial judgment without prior verdicts, and contributes verified evidence or requirements coverage absent from the internal/Jury record. That is a conditional interpretation, not a measured local benefit. ⁱⁿᶠ Fix: establish the actual input, coverage and incremental-finding record; guard against counting a fresh session or a PASS label as distinct evidence.

It could duplicate Jury **if** Jury already performs that same current-artifact acceptance check, with the same authoritative sources, independent initial judgment and required failure handling, and the outside pass adds no verified finding or missing obligation. No supplied Jury runtime record establishes that equivalence. ⁱⁿᶠ Fix: compare performed duties and evidence item by item; guard against removing a required gate merely because both stages use multiple agents or read the same artifact.

## Primary public evidence, including counterevidence

Each item records the actual reading depth. Quoted excerpts are short and verbatim. Findings concern the authors' tested systems; applicability statements are separate.

### Direct code-review research

- **OpenAI, [A Practical Approach to Verifying Code at Scale](https://alignment.openai.com/scaling-code-verification/)**. Read: complete short article. Excerpt: “catching more critical issues and raising fewer false alarms.” OpenAI reports improvements from repository access and code execution, then further gains from dedicated reviewer training. Its generator and reviewer use the same underlying model in different tasks; the authors disclose no clean direct measurement of whether a verification advantage persists. This is first-party deployment research, not independent Battery evaluation. ˢʳᶜ **Application:** supports investigating evidence access and reviewer task design, rather than treating a different brand as necessary or sufficient. ⁱⁿᶠ Fix: compare actual task/context/tool differences in the approved local routes.

- **Anthropic, [Bringing Code Review to Claude Code](https://claude.com/resources/articles/code-review)**. Read: substantive article through “Getting started.” Excerpt: “verify bugs to filter out false positives”. The described production arrangement searches in parallel, verifies candidates, ranks severity and retains human approval. This documents a staged multi-agent review mechanism; its vendor-reported adoption/findings figures are not a controlled comparison with Jury or Battery. ˢʳᶜ **Application:** demonstrates that “multi-agent” can mean specialized discovery and verification, rather than a majority vote on whether work passes. ⁱⁿᶠ Fix: compare role duties and retained proof, not agent counts.

- **Xiang et al., [Cross-Model LLM Code Review](https://arxiv.org/html/2607.21656v1)**. Read: introduction, methodology/task/prompt discussion, results, discussion and limitations; not references in full. Excerpt: “the reviewer always emits a final program”. On 116 paired LiveCodeBench tasks with the named model pair, some review assignments improved correctness while another regressed it. The direct comparison between the two cross-model orderings was not significant after multiple-comparison correction. Reviewers could not execute tests. The authors exclude generalization to repository-scale fixes or multi-file review and distinguish interpretive explanations from measurements. ˢʳᶜ **Application limit:** outside Copilot is read-only, so rewrite-induced regression is not direct evidence against that stage. These are not current-model rankings. ⁱⁿᶠ Fix: use verified findings and downstream outcomes for the actual read-only arrangement.

### Debate, voting, diversity and context

- **Du et al., [author project page for Improving Factuality and Reasoning through Multiagent Debate](https://composable-models.github.io/llm_debate/)**. Read: complete page; this is the authors' primary research summary, not a claim of reading the complete paper. Excerpt: “multiple instances of the same language model”. The authors report gains over single-agent generation on reasoning/factuality benchmarks using critique and debate. ˢʳᶜ **Limit:** does not compare an already staged, source-checking internal review plus Jury with that same arrangement plus an outside criterion check. ⁱⁿᶠ Fix: retain it as evidence that debate can help under studied conditions, not proof that A replaces B.

- **Choi et al., [Debate or Vote?](https://arxiv.org/html/2508.17536v1)**. Read: setup/formalization, main comparison/results, and appendices F–H; not all mathematical proofs or section 6. Excerpt: “Majority Voting alone accounts for most of the performance gains”. The authors separate voting from communication. Their theory assumes homogeneous agents and their principal protocol is simultaneous talk; limitations warn against transferring that theory directly to mixed agents or other communication patterns. This qualification concerns the theory, not all empirical experiments: the paper separately identifies a heterogeneous-agent extension in section 6. Its answer-extraction analysis also identifies formatting as an evaluation confound. ˢʳᶜ **Limit:** this is not proof that evidence-based challenges or local Jury reconsideration are useless. ⁱⁿᶠ Fix: examine independent drafts, evidence changes and correction outcomes separately from final agreement.

- **Kaesberg et al., [Voting or Consensus?](https://arxiv.org/html/2502.19130v1)**. Read: introduction/setup, results sections 4.2–4.3, conclusion and limitations; other experimental sections partial. Excerpt: “agents are agreeable and often only improve the answer from the first agent”. The authors find task-dependent effects of the decision protocol. Independent initial drafting improved average StrategyQA performance in that experiment; effects varied by protocol, with no clear majority-voting improvement. In challenge experiments, supplying discussion history reduces willingness to challenge, without establishing a universal effect across settings. Sampled task subsets and remaining answer convergence limit the work. ˢʳᶜ **Application:** supports checking whether a later reviewer receives prior verdicts/rationales, rather than calling a fresh session independent by default. ⁱⁿᶠ Fix: retain exact supplied inputs and compare blind judgments before sharing conclusions.

- **Kim et al., [Correlated Errors in Large Language Models](https://arxiv.org/html/2506.07962v1)**. Read: abstract, methods, results and LLM-as-judge case study; not all appendices/regressions. Excerpt: “using multiple different models is not a panacea”. Their leaderboard/resume analyses find correlated mistakes, including across distinct providers, and distorted model judging associated with that correlation. Their error-agreement measure conditions on both models being wrong; it is not a measurement of these local reviewers. ˢʳᶜ **Application:** different models may diversify a panel without proving independent errors; same-model agreement is also not proof of correctness. ⁱⁿᶠ Fix: record joint misses on approved cases with independently checked answers.

### Judge bias and executable verification

- **Zheng et al., [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/html/2306.05685v4)**. Read: judge types, limitations/mitigations and agreement-study introduction; not the full paper/appendices. Excerpt: “high consistency may not imply high accuracy”. The authors demonstrate position/verbosity effects and examples of misleading answer context; independent reference generation helps in their math examples. They explicitly say their limited data cannot determine self-enhancement bias, despite observed preferences. ˢʳᶜ **Limit:** paired-answer preference bias is not an established failure rate for this single-target criterion wrapper. ⁱⁿᶠ Fix: check current tasks with independently validated answers; investigate order effects only where comparisons actually exist.

- **Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)**. Read: evaluation structure, grader types, coding-agent evaluation and task/criterion-quality guidance; remaining article partial. Excerpt: “Requires calibration with human graders for accuracy”. The article distinguishes deterministic, model and human graders; it describes executing tests for coding outcomes and checking transcripts for other behaviors. ˢʳᶜ **Application:** a vote or reading of saved output cannot establish that the target currently passes an unexecuted check. ⁱⁿᶠ Fix: retain execution evidence tied to the reviewed state and keep non-executable judgments explicit.

## Evidence that could distinguish A from B

These are research questions, not approved test criteria or authorization to run experiments. No outcome, cost or speed ranking is assigned. ⁱⁿᶠ Fix: have Jackson approve any comparison's success criteria and execution scope before running it.

| Needed evidence | What it would answer |
|---|---|
| Outside findings checked against the exact post-internal-review artifact, including false alarms and cannot-checks | Whether B contributes verified findings that A missed. |
| Jury inputs and per-seat independent drafts before evidence sharing | Whether A supplies an independent final-artifact check or only deliberates on a prior summary. |
| Actual underlying model identities, joint misses, prompt/context and accessible sources | Whether apparent service/model variety changes error overlap. |
| Current executable behavior, source receipts and human-checked writing criteria | Whether agreement corresponds to requested outcomes. |
| Corrections caused by each stage, required rechecks and remaining escaped faults | Whether more findings improve the final work rather than create rework/noise. |
| Actual calls, usage, waiting time and human checking effort | The local resource tradeoff, without importing benchmark prices or timings. |

Basis: the specific applicability gaps recorded above and the local source mechanisms. These proposed observations do not select a gate policy. ⁱⁿᶠ Fix: use them to frame the next authorized research/decision, not to remove the existing outside requirement.

## Failure modes and guards before any policy proposal

- Fails if A's Jury majority repeats a mistaken common brief → guard by opening decisive sources, preserving blind initial assessments and examining substantive dissent. Local controls specify those duties; runtime proof remains absent. Sources: Jury controls, “Purpose and accepted constraints” and “Proposed bounded stages.” ˢʳᶜ Future outcome is unproved. ⁱⁿᶠ Fix: verify actual inputs/actions before claiming those safeguards work.
- Fails if B adds another confident verdict over the same incomplete evidence → guard by stating each stage's distinct checks and measuring verified incremental findings. ⁱⁿᶠ Fix: obtain the comparison evidence above before claiming benefit.
- Fails if either arrangement treats a green record or quotation as semantic proof → guard by independently checking what the evidence establishes and retaining actual execution where required. Sources: wrapper parsing functions; Codex instructions, reviewer/test stages. ˢʳᶜ
- Fails if research silently changes the required train → guard by preserving the outside-review and client-approval gates until Jackson changes them. Source: original train, outside-review/approval stations. ˢʳᶜ

## Status, read limits and deviation disclosure

The internal-result **document reports** a passed one-use writing review, no program-test claim, an approved but held outside send and outstanding final approval. This research opened that summary but did not independently replay its role receipts or substantiate its entire pass. Source: [Internal result](/Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/outputs/INTERNAL-REVIEW-RESULT.md), main section and “Remaining required gates.” ˢʳᶜ Jury SPEC and controls were read at relevant sections, not as a full historical intake. ˢʳᶜ

Local rules opened: Battery AGENTS.md; current client directions; shared agent work contract; research skill; original train's station sequence; relevant wrapper functions. A combined uniform-baseline skill read was truncated; no full-baseline-read or completed interview/grilling/review workflow is claimed. The intended Du arXiv HTML version returned 404; the complete author project page was read instead. Sources: actual read/fetch tool records. ˢʳᶜ

**Scope deviation:** before the parent clarified the existing test-execution hold, this researcher executed the following local in-memory parser call. It should not have been run under the assigned research boundary. No model/service call, outside send, installation or repository-code change occurred in that command. It is retained as provenance, not an authorized regression test, Copilot false-pass observation or complete gate-bypass demonstration. Source: `exec_command` output chunk `f6b485`, executed this research turn. ˢʳᶜ

```python
import importlib.util
p='/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/copilot_check.py'
s=importlib.util.spec_from_file_location('review_check',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
answer='C1: MET - "The program leaves the backup folder empty."\nVERDICT: PASS'
print(m.parse_final_answer(answer, ['C1'], m.norm('The program leaves the backup folder empty.')))
print('Criterion intended for this control: every deleted original has a restorable backup. Parser receives criterion IDs, not criterion meanings.')
```

Observed output:

```text
('PASS', {'C1': {'status': 'MET', 'quote': 'The program leaves the backup folder empty.'}}, [])
Criterion intended for this control: every deleted original has a restorable backup. Parser receives criterion IDs, not criterion meanings.
```

The parent instructed no further parser/test/probe execution; that hold is preserved. Static source inspection independently supports the narrow parser limitation. Source: parent correction and wrapper function signatures. ˢʳᶜ

Next step: parent independently checks key claims and decides how to present the unresolved gate decision. This file is research evidence, not formal review clearance. Questions for Jackson belong in the parent's applicable question workflow; no decision is selected here. Source: parent assignment and correction. ˢʳᶜ
