# Learning-loop evidence challenge

Research note, not implementation approval. Primary sources opened on 2026-11-13; findings below refer to the inspected sections, not a full-paper systematic review. The research skill's primary-source/file workflow was applied by this delegated researcher. ˢʳᶜ

## Evidence and boundaries

1. **Correction needs a trustworthy signal.** Huang et al., ICLR 2024, define correction without external feedback and report reasoning degradation in some tested settings. They also find debate no better than self-consistency with an equivalent response budget. This is evidence about their tested models/tasks, not a universal impossibility result for current models. [Paper, abstract and introduction](https://proceedings.iclr.cc/paper_files/paper/2024/file/8b4add8b0aa8749d80a34ca5d941c355-Paper-Conference.pdf). ˢʳᶜ

2. **Memory can help, but can also preserve bad feedback.** Reflexion stores reflection text across attempts without updating model weights. Its Table 1 reports HumanEval Python 91.0 versus GPT-4 baseline 80.1, but MBPP Python 77.1 versus 80.1. Section 4.3 identifies tests that wrongly accept incorrect code; its Rust ablation drops below baseline when test generation is removed. Memory is bounded to a few experiences; these experiments do not establish a durable, organization-wide incident cache. [Paper, sections 3, 4.3, 5](https://arxiv.org/html/2303.11366v4). ˢʳᶜ

3. **Evaluation must inspect actual results and control contamination.** Anthropic distinguishes the final environment state from the agent's completion claim, recommends repeated trials, balanced positive/negative cases, isolated environments, and calibration of model graders against people. It reports that retained git history gave agents unfair advantages in some internal evaluations. This is first-party engineering guidance, not a controlled trial establishing Battery's effectiveness. [Evaluation guide, “The structure of an evaluation” and steps 2–5](https://www.anthropic.com/research/demystifying-evals-for-ai-agents). ˢʳᶜ

4. **Handoffs have implementation precedent; the whole role hierarchy remains unproven here.** Anthropic reports that compaction alone did not prevent unfinished work or premature completion in its web-app experiments. It used progress files, feature lists, small changes and restart checks. Its “Future work” explicitly leaves open whether specialized multi-agent architecture beats a general coding agent. The initializer/coder distinction used different initial prompts with otherwise identical tools and harness. [Harness article, “The long-running agent problem”, “Testing”, “Future work”, footnote 1](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents). ˢʳᶜ

## Challenge before adopting preventive rules

These are proposed checks, not demonstrated Battery results or selected client policy. Their effectiveness cannot be sourced as a Battery fact without local trials. ⁱⁿᶠ Fix: treat each as a candidate for the client's agreed evaluation standard.

- Fails if the agent's explanation of a failure becomes an untested universal rule. ⁱⁿᶠ Guard: retain observed failure separately from proposed cause; require a reproducer and a correction check before promoting the lesson.
- Fails if author and reviewer share the same mistaken assumption. ⁱⁿᶠ Guard: score independently checked outcomes and planted errors; compare fresh review with an equal-budget single-agent baseline.
- Fails if the cache simply reveals the answers to evaluation cases. ⁱⁿᶠ Guard: separate development incidents from unseen evaluation cases; reset ordinary trial state and explicitly control which learned memories may transfer.
- Fails if a rule prevents one defect by blocking valid work elsewhere. ⁱⁿᶠ Guard: pair each failure case with legitimate neighboring cases and measure false alarms, new defects, and unnecessary stops.
- Fails if handoff text says checks passed while files or permissions changed. ⁱⁿᶠ Guard: test a fresh-session recovery against actual artifacts, remaining scope, permissions and observed application state.
- Fails if fewer reported incidents merely means fewer completed tasks or weaker detection. ⁱⁿᶠ Guard: measure recurring defects against comparable completed work, retain severity and task mix, and keep detection criteria stable.

## What this research does not establish

No cited source tests the proposed complete Battery intake→planning→execution→independent review→deploy→recovery chain together with a shared preventive-rule cache. The sources support components and expose failure modes; the combined benefit remains unmeasured. ⁱⁿᶠ Fix: evaluate the combined workflow and compare it with the existing workflow under the client's accepted criteria before claiming fewer recurring defects.

Next: coordinator checks these sources and uses the gaps to qualify the proposal; no implementation was performed by this research task. Questions for the coordinator: which already-approved outcome criteria define fewer recurring defects and acceptable false alarms? No new client policy is selected here.
