# Proposal under review: how to finish the router-plan audit

1. Do not resume the stopped report-only audit run wf_a89ab01a-7ca with a cap of 70 helpers.
2. Instead, first put to Jackson, one multiple-choice question at a time, the plan's own-choice items marked "(mine)" and the two scope additions the audit flagged (Task 8 and Question 1 of the plan), and move check-commands.sh into the plan folder so a fixer may repair it.
3. Then run the plan through Jackson's review train exactly as its skill describes: open a train run in the ledger, write the contract (his request word for word and criteria from his words), run the tree-shake audit with fix: true (up to 3 rounds, then re-plan once or give up), with a helper cap above 40 that Jackson approves first with its cost, then the read-only Copilot review with his yes, then his approval.
4. Cost basis: the stopped run used 1,304,915 tokens over 40 helper calls (about 32,600 each). A fix-mode run's call count is unknown before round 1; an estimate of 150 to 250 calls (about 5 to 8 million tokens) is offered as an estimate only.

Evidence the proposal relies on (sent with it): the research record (record.md) and its resume-order test (test-2.txt); the audit's verdicts page (verdicts.md); the review-train skill (bat-code-review-workflow SKILL.md); the plan under audit (plan.md); Battery's rules file (AGENTS.md).
