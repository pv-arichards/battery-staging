# Check receipt: unlock-research/wider.md

Date: 2026-11-06. Checker: independent agent (read-only). Verdict: **PASS** (0 blocking).

## Method
- Read wider.md in full; sed/grep -F on every cited saved-file:line (HANDBOOK, AgentLTL, Vigil, hooks reference, skills docs, best-practices, evals, harnesses, Spence, tdd-guard, Probity, superpowers, solver, Reason-Less, Agent-C, SOPBench, AgentSpec, ABC).
- Re-fetched every arXiv paper (2607.25398, 2607.02599, 2606.26524, 2603.20449, 2607.07405, 2512.23738, 2503.08669, 2503.18666, 2602.22302), the three GitHub repos, and the six Anthropic/Spence URLs (all HTTP 200).

## Source existence (check 2): all confirmed
- 2607.25398 "HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following": 65 tasks, 36.2% best strict, 20-124 pages. Matches.
- 2607.02599 AgentLTL: abstract says block-and-warn "improves compliance on five of seven models". Matches.
- 2606.26524 "VIGIL: Runtime Enforcement of Behavioral Specifications in AI Agent Skills": arXiv v1, 25 Jun 2026. The abs-page abstract says only "over 95% recall and a false-positive rate below 10%". The exact "152 labeled runs ... 95.8% recall at 89.6% precision" and "216 ... 34 confirmed" are in the Introduction of the HTML full text (re-fetched, verbatim). See finding F2.
- 2603.20449, 2607.07405 (29.6% to 42.0%, +12.4pp, unreplicated gpt-5.2 test), 2512.23738 (77.4/83.7 to 100), 2503.08669, 2503.18666, 2602.22302: titles/numbers match.
- GitHub nizos/tdd-guard (README quote present; says it "grew into Probity"), nizos/probity (transcript quote present), obra/superpowers ("Mandatory workflows, not suggestions" present). Saved hooks.json contains only SessionStart.

## Quotes and line refs (check 1)
All ~70 file:line refs checked. Every cited line exists and supports the claim, except the items below. Numbers (95.8/89.6, 152, 34/216, 36.2, 5-of-7, 4-of-7, 29.6 to 42.0, 12.4/12.3pp, 78%, 100% vs 5% gate precision, Spence 55/50/100/41/75/67) all match.

## Findings

| # | Sev | Location | Evidence | Fix |
|---|---|---|---|---|
| F1 | Low | wider.md lines 19, 79 | Quoted "can leave a system in an inconsistent state"; source (AgentLTL:685) reads "can leave the system in an inconsistent state". Not verbatim inside quote marks. | Change "a system" to "the system". |
| F2 | Low | wider.md line 84 | Vigil 95.8%/89.6% come from the Introduction, not the abstract; the abstract (abs page) gives different wording (>95% recall, FPR <10%). Line ref `:74` is correct for the saved file. | Add "(Introduction)" so a reader checking the abstract is not confused. |
| F3 | Low | wider.md line 111 | "88-100% hard constraint compliance" uses hyphen; source has en dash "88–100%". | Use the en dash or drop quote marks. |
| F4 | Low | wider.md line 72 | tdd-guard-docs-enforcement.md:10 cited for "denying Read of it"; the deny rule is at line 15 (line 10 is the intro). Also probity-docs-rules.md:10 cited for "deterministic, or AI-validated"; line 10 shows the AI validator, the deterministic fast-path is at line 16. | Correct line numbers to 15 and 10+16. |
| F5 | Low | wider.md line 143 | Section 3 item 3 says best-practices "Machine-verifiable" is "versus judge models". Cited line 664 says nothing about judge models; the contrast is the writer's inference presented beside an Anthropic citation. | Mark the judge-model contrast as ⁱⁿᶠ or delete it. |
| F6 | Medium (non-blocking) | D2, line 183 | D2 cites Vigil's 95.8%/89.6% as its strongest support, but D2 explicitly rejects Vigil's LLM compile step (hand-written rules). Vigil's numbers measure an LLM-compiled monitor detecting violations; they do not transfer to D2's mechanism. Section 5 hedges generally, D2 itself does not. | Add to D2 "for": "Vigil number is for an LLM-compiled monitor, detection only; not evidence for hand-written tables." |
| F7 | Low | D1/D4 fixes | Several fixes are uncited design proposals: "run it twice and require agreement" (D4), "log-only mode first" (D2), "key receipts by agent_id". They are labeled as fixes, but D4's twice-run rule has no source and is not marked NOT ESTABLISHED. | Tag these as proposals (ⁱⁿᶠ) in the design text. |
| F8 | Low | line 62 | "four Svelte skills" not confirmed in Spence file (two skills shown in the sample output; count of four not found by grep). Prompt counts (22, 24) are confirmed. | Verify the skill count in the post or drop "four". |
| F9 | Info | line 29 | Hooks reference URL given as code.claude.com/docs/en/hooks; saved file header says docs.claude.com/en/docs/claude-code/hooks (redirects, HTTP 200). | None needed; optionally note both. |

## Anthropic guidance claims (check 4)
Cite Anthropic pages and say what they say: skills-docs:934 (move rule into hook), :511/:513/:517/:382 (persistence, 5,000-token compaction cap, allowed-tools grants only, disallowed-tools clears next message); hooks reference lines (1545 deny/ask still evaluated, 1280 typed /skill bypasses PreToolUse, 2106 8-continuation cap, 3004 agent hooks experimental, 840 onFailure needs v2.1.295, 1442 bashEditDiff "not to enforce a policy"); best-practices:659/664; evals:226; harnesses:58. All verified verbatim. Section 3 conflicts are fairly stated, with F5 as the one over-reach.

## Designs D1-D4 (check 5)
Each design step traces to a cited fact (hooks events, Probity `after`, plan-validate-execute, Reason-Less gate, AgentLTL pre/post split). No design rests on an unsourced factual claim; uncited items are proposals (F7) and unsettled facts are listed in section 6 as NOT ESTABLISHED. Only F6 weakens a "case for".

## Blocking list
None.
