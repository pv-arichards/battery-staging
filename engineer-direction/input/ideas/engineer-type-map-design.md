---
title: "Which types of engineer in or near AI fit Jackson: map design"
type: design
created: 2026-11-03
updated: 2026-11-03
tags: [engineer-types, ai-ml, fit-map]
status: approved
author: mixed
---

# Which types of engineer in or near AI fit Jackson: map design

## Research Question

Which types of engineer in or near AI and machine learning fit Jackson best, judged against his own recorded words and his questionnaire marks?

- "Types" covers roles where AI is only part of the job, and hardware-side roles.
- The question can be answered "no": a type can come out as a poor fit.
- A "mark" is a button he pressed on a questionnaire item: Like, Unsure or Dislike. Marks are never "what he said".
- A "fit rating" is the result for each type: strong, partial or poor.

## Relevance (brief)

His goal, in his words: "what type of engineer that I want to be in the AI space". His questionnaire is finished, but no question was ever linked to an engineer type, so it cannot yet point to one. O*NET's own interest questionnaire (O*NET is the US government's official database of job descriptions) scores each question toward one of six interest areas, according to its documentation; this questionnaire was not built that way. Also, 117 of his 152 marks are Like, and a Like has only one level, so his written words carry more weight than his marks.

He is not changing jobs: "I am not looking for a new job." This is research only.

## Method

Type: mixed. Some parts are fixed before any scoring. One part may change as the work goes, with every change logged.

Steps:

1. Build the list of engineer types from official job definitions and technical sources about the work.
2. Link each of his 152 answers to the types it belongs to. Each link is sourced, checked by a second agent, and visible to him.
3. Give each type a fit rating: where his Likes and Dislikes land, with his written words weighing most.
4. Run a short pick-one-over-the-other round, only where the top types tie.
5. Explain the 4 items he marked as not understood, answer the 3 questions he asked back on the questionnaire, and let him re-mark those 7.

Locked before scoring (no change once scoring starts):
- The rule for linking his answers to types (step 2): each link needs a source, a second-agent check, and is visible to him.
- The fit rule (step 3): Likes and Dislikes decide, his written words weigh most, and the result is strong, partial or poor.

May be revised, each change logged:
- The fit judgement drawn from his written words for a given type. Each fit rating must cite his exact words or his marks.

## Data Sources / Material Basis

About the work:
- Official job definitions (for example, O*NET task lists).
- Technical sources about the work itself: official engineering docs, standards (for example, from NIST, the US standards agency), textbooks, research papers.
- Pay ranges: any reliable pay source.

About Jackson:
- His recorded words (engineer-direction-record.md).
- His audited statements (ledger-2026-11-02.md).
- His 152 marks, his ranking and his written answers (questionnaire-answers-2026-11-02.md).

All three live in `../../../drafts/` (the jackson-richards drafts folder) and are linked, not copied.

## Output Target

- One map document in `engineer-direction/`: every type with what the work is, its fit rating, and the evidence.
- One web page showing two views of the same map: cards sorted by fit, and a side-by-side table. Click a type for detail.
- The pick round, where needed.
- He cuts the map down.

## Expected Results

- Every type carries a fit rating: strong, partial or poor.
- Every fit rating cites his exact words or his marks.
- A type can come out poor; that is a valid result.
- Ties at the top are settled by the pick round.

## Ethical / Methodological Risks

| Risk | Guard |
|---|---|
| My reading gets sold as his words | Exact quotes only. My readings are labelled in words. Marks are never called "said". |
| Official lists miss newer AI roles | Technical sources fill the gaps, each cited. |
| Links between his answers and types are judgement | Each link is sourced, checked by a second agent, and he can correct it. |
| Research drifts back into job hunting | Hard rule below, checked in review. |

Hard rule: no job postings, no companies to apply to, no job growth or outlook, anywhere in this research. Pay ranges are allowed.

## Feasibility

- Time frame: Not decided.
- Effort and cost: Not decided.

## Scope Boundaries (what is left out)

In scope: engineer types, their day-to-day work, and senior hands-on growth paths (tech lead, architect, staff engineer: senior roles that stay technical instead of managing people). Hardware-side AI roles are included.

Not investigated: people-manager roles; military aircraft and defense systems; job postings; companies to apply to; applying for jobs; job growth or outlook; picking an employer.

## Entry format

Each type gets one entry. Rules:

- Bottom line first: what it is, fit, pay, and one thing to weigh.
- Then "what you'd do, and why it would be fun", combined in one list.
- Then details and sources.
- Short. Plain words. No codes. My readings marked in words.
- No "unglamorous parts".

Approved example (accuracy fixes after the check: his quotes now exact, his word "fun" restored, jargon explained):

### AI evaluation engineer — strong fit
Builds the tests that prove whether an AI system does its job, and finds out why it fails.
Pay: about $170,000–$375,000 a year (total pay for machine learning and AI engineers; half of reported pay falls in this range).
One thing to weigh: the job means reading a lot of AI output, and you've said you want "less time spent in code review of agent slop".

**What you'd do, and why it would be fun**
- Turn real failures into tests so the same mistake can't come back. In your draft you asked how to get a model that is reliable because it is "forced to be due to the mechanisms put in place"; my reading: tests are how you measure whether those mechanisms work.
- Decide what "good" means for an AI feature, then build the data and scoring to measure it. Your definition of reliable AI — "the likelihood of agents returning what my prompts specifies increasing over time" — is this kind of measurement (my reading).
- Build the checkers: code checks where possible, AI judges where needed. You marked Like on designing tests that score an AI system, and on making AI output easy to check.
- Dig into why an agent failed: a real mistake, or a broken test. You marked Like on diagnosing why an AI system or agent failed.
- Run the tests many times and on every change, because AI answers vary from run to run. In your draft you wrote that you like the idea of data that can "teach us how to build a systematic flow of self improvement"; the sources describe the same loop: "failures become test cases, test cases prevent regressions" (a regression is an old mistake coming back).

**Details**
- Pay: Levels.fyi, machine learning and AI software engineers (US), total pay including stock and bonus, self-reported by 5,839 people, updated 2026-11-02; median $250,888. No pay data exists for this exact title, so this is the closest group. Government figures (US Bureau of Labor Statistics, May 2025) for the nearest official jobs (data scientist, research scientist, software developer) give medians of $120,230–$140,300.
- Fit is my judgement, by the rule: your written words first, your Like/Dislike marks second. No Dislike mark touches this work.
- Sources: platform.claude.com/docs/en/test-and-evaluate/define-success; developers.openai.com/api/docs/guides/evaluation-best-practices; anthropic.com/engineering/demystifying-evals-for-ai-agents; levels.fyi/t/software-engineer/focus/ml-ai; bls.gov/ooh (data scientists, research scientists, software developers).

## Next Step

His sign-off on this document. Then the research-plan step (writing-research-plan) turns this design into a step-by-step plan for his approval. The map itself is built only after that plan is approved.
