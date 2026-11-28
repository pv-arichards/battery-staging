# Research record
QUESTION: What does Anthropic's official guidance say about grading evaluations of model output (code-based matching vs model-based grading, rubrics, grader reliability), and does the minimal review loop's scorer and proof-run plan fit it?
SUCCESS: Quoted Anthropic doc text on grading methods, model-based grading practices (rubrics, reasoning, reliability checks) and test-case design, each mapped to the scorer (score_review.py + meaning.js) and the proof-run plan, with gaps named
STARTED: 2026-11-10T06:44:17

## Search log
Mode: Thorough, run in the main agent (no jx-researcher helper approved).
Plan: decision = whether the scorer and the proof-run plan match Anthropic's grading guidance before the proof run. Subquestions: (a) which grading method fits; (b) how model graders should be run and checked; (c) how test tasks should be designed; (d) how many runs. Rival answer: one run per set with a deterministic scorer is enough. Cap: 2 rounds.
- Anthropic develop test cases evaluations grading code-based model-based rubric | 2026-11-10 | opened S1 (docs page, .md) | none | -
- Anthropic demystifying evals for AI agents graders | 2026-11-10 | opened S2 | none | -
- (counter-search) Anthropic evals single trial deterministic grader enough no need multiple trials temperature 0 | 2026-11-10 | leads only: the summary pointed to S2 and the glossary; no Anthropic page found supporting one run per test | none | dry round, stopped

## Quotes
Q1 S1 "Fastest and most reliable, extremely scalable, but also lacks nuance for more complex judgments that require less rule-based rigidity."
Q2 S1 "Fast and flexible, scalable and suitable for complex judgment. Test to ensure reliability first, then scale."
Q3 S1 "Have detailed, clear rubrics"
Q4 S1 "so that it reasons before it produces an evaluation score"
Q5 S1 "More questions with slightly lower signal automated grading is better than fewer questions with high-quality human hand-graded evals."
Q6 S2 "Because model outputs vary between runs, we run multiple trials to produce more consistent results."
Q7 S2 "A good task is one where two domain experts would independently reach the same pass/fail verdict."
Q8 S2 "a known working output that passes all graders"
Q9 S2 "Requires calibration with human graders for accuracy"
Q10 S2 "Everything the grader checks should be clear from the task description"
Q11 S2 "Test both the cases where a behavior should occur"
Q12 S3 line 11 "3 practice sets run side by side; the train finds every planted mistake and near-miss on the exact line"
Q13 S4 line 12 "const JUDGE = { model: 'sonnet', effort: 'medium' };"
Q14 S4 line 16 "properties: { verdict: { type: 'string', enum: WORDS }, reason: { type: 'string' } },"

## Claims
C1 FACT [Q1, Q2]: Anthropic ranks code-based grading as the most reliable but weak on nuance, and LLM-based grading as suited to complex judgment, to be tested for reliability first, then scaled. The scorer's word floor plus a meaning check matches this split.
C2 FACT [Q3]: Anthropic advises detailed, clear rubrics for model graders; the approved fault descriptions with their "not this" lines play that role.
C3 FACT [Q4, Q13, Q14]: Anthropic advises letting the grader reason before it scores; meaning.js asks for the verdict field before the reason field and sets effort medium, so the reasoning-first advice is not clearly met.
C4 FACT [Q6, Q12]: Anthropic runs multiple trials per task because outputs vary between runs; the proof run as defined runs each of the 3 sets once.
C5 FACT [Q7, Q10]: Anthropic says a good task gets the same pass/fail from two experts and everything graded must be clear from the task; set 3's 2% wording broke this and was fixed, and its "following Wednesday" line is still open.
C6 FACT [Q8]: Anthropic advises a reference solution, a known working output that passes all graders, to prove the graders are set up right; the proof-run plan has no such step run through the real meaning check.
C7 FACT [Q9]: Anthropic lists calibration against human graders as a requirement for model-based graders; no human (Jackson) calibration of meaning-check verdicts is in the plan.
C8 FACT [Q5]: Anthropic prefers more test questions over fewer; the practice sets hold 5 key items in 3 sets.
C9 FACT [Q11]: Anthropic advises testing cases where a behaviour should occur and where it should not; set 1 (correct code, no items) covers the second.
C10 INFERENCE [Q6, Q12]: Under Battery's rule "Anthropic's advice wins, with Jackson's approval", C4 conflicts with state.md criterion 1 and goes to Jackson before the proof run.

