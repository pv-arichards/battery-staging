---
title: "Reliability grouping of the 32 engineer types"
type: synthesis
created: 2026-11-03
updated: 2026-11-03
status: draft
author: llm
hypothesis: "jobs about making AI reliable will rate highest"
tags: [task-06, reliability, pre-registered, engineer-type-map]
sources: ["[[technical-2026-role-families]]", "[[onet-2026-ai-occupations]]"]
---

# Reliability grouping (Task 6)

Status: draft for Review point 2; locked only after his yes.

This file sorts each of the 32 types on the type list into "reliability" or "not reliability". It reads only the type list and the source files. It does not use his answers, and it records nothing about how well any type suits him or what it pays.

## His definition of reliable AI, quoted exactly from the plan

"it deals only in facts, deep research, and official docs or the best pracs and examples set by reputable sources and high quality repos. the likelihood of agents returning what my prompts specifies increasing over time is the ideal to where less re-prompting, less time spent in code review of agent slop, hand holding and watching for agents skipping steps in order to satisfy their defaults of doing the bare minimum whether correct or not."

## The test sentence

Proposal: Jackson reads and approves this sentence at Review point 2.

> A type is "reliability" if its main daily work is measuring, testing, constraining or checking an AI system's answers or actions against what was asked for, so that wrong or off-spec output is caught or prevented.

How the sentence follows from his definition and the sources:
- His definition is about output matching what he specified, and about less re-checking by hand. The sentence turns that into work a person does: check output against a stated target.
- The technical sources describe this work as defining a target score and grading answers (AI evaluation, source family 1), measuring and managing the ways a system goes wrong (risk and safety, family 2), and running AI-written code against automatic unit tests (AI coding tools, family 19).
- "Main daily work" is the line. A type that only does checking as one step inside building, training, running or tuning a model is "not reliability".
- The test needs an AI system as the thing checked. Checking ordinary software, chips or factory processes does not count.

## The verdicts

Source rows: "O*NET row N" is the row number in `knowledge/sources/onet-occupations-checked.md`. "Family N" is the family number in `knowledge/sources/technical-role-families.md`; where a family has two rows, "first" or "second" says which one. Types marked "borderline" are the ones most likely to be argued either way.

| # | Type | Verdict | One sentence of reason | Source row it rests on |
|---|---|---|---|---|
| 1 | Computer and information research scientist | not reliability | The work is inventing or improving hardware and software with math models, and the row says nothing about checking AI output. | O*NET row 1 |
| 2 | Machine learning and data scientist | not reliability | The main work is getting answers from data and testing the models built for that, not checking that AI output matches a request. | O*NET row 2 |
| 3 | Software engineer | not reliability | The main work is designing, building and fixing software, with no AI-output checking in the row. | O*NET row 3 |
| 4 | Software tester | not reliability (borderline) | The main work is testing and recording bugs in ordinary software, and the row does not say the thing tested is AI. | O*NET row 4 |
| 5 | Systems architect | not reliability | The main work is designing whole systems and watching them run, not checking an AI system's answers. | O*NET row 5 |
| 6 | AI hardware engineer | not reliability | The main work is designing and programming the chips that run AI fast, which is speed, not output checking. | O*NET row 6; family 8 (first row) |
| 7 | Robotics engineer | not reliability | The main work is building robots and their software, with no AI-output checking described. | O*NET row 7; family 10 |
| 8 | Embedded machine learning engineer | not reliability | The main work is shrinking a trained model and running it on a tiny computer. | Family 9 |
| 9 | AI security engineer | not reliability (borderline) | The main work is defending against deliberate attacks and finding weak spots, which is guarding against an opponent, not checking ordinary output against a request. | Family 7 (first row) |
| 10 | AI evaluation engineer | reliability | The main work is defining "good" with numbers, building test cases and grading a model's answers, which is exactly checking output against what was asked. | Family 1 (first row and second row) |
| 11 | AI risk and safety engineer | reliability | The main work is identifying and measuring the ways an AI system goes wrong, including breaking when real data differs from training data, and managing them. | Family 2 (second row) |
| 12 | Model training engineer | not reliability | The main work is running the training loop that teaches a model; checking on held-out data is one step inside it. | Family 3 (first row) |
| 13 | AI serving engineer | not reliability | The main work is keeping answers fast for many users at once. | Family 4 (first row) |
| 14 | AI data pipeline engineer | not reliability | The main work is building and scheduling the chain of steps that moves data; checking the data is one step inside it, and it checks data, not the AI's answers. | Family 5 (second row) |
| 15 | AI agent and tooling engineer | not reliability | The main work is building agents and writing tool descriptions; having one model check another is only one pattern among several. | Family 6 (first row) |
| 16 | Self-driving car machine learning engineer | not reliability | The main work is training a network that steers a vehicle. | Family 11 (first row) |
| 17 | Medical-device AI software engineer | not reliability (borderline, thin basis) | The row describes developing AI in regulated devices through release and monitoring, but it comes from a regulator page, not from a description of daily work, so checking cannot be shown to be the main work. | Family 11 (second row) |
| 18 | Retrieval engineer for language-model apps | not reliability | The main work is connecting a model to documents and tuning how often the search misses, which is improving a search step, not checking the model's answers. | Family 12 (second row) |
| 19 | Natural language processing engineer | not reliability | The main work is pre-training and fine-tuning language models. | Family 13 (second row) |
| 20 | Computer vision engineer | not reliability | The main work is building networks that recognise and box objects in images. | Family 14 (first row) |
| 21 | Model optimization engineer | not reliability | The main work is making models smaller and faster for low-power chips. | Family 15 (first row) |
| 22 | Interpretability engineer | not reliability (borderline) | The main work is finding out what happens inside a model and testing explanations of it, which is understanding the model, not checking its output against a request. | Family 17 (first row) |
| 23 | AI chip verification engineer | not reliability | The main work is testing chip designs before they are built, so the thing checked is the chip, not an AI system's answers. | Family 18 (second row) |
| 24 | AI coding tools engineer | reliability (borderline) | The sources for this type describe checking AI-written code by running it against unit tests, so a solution counts only if it passes, though the type also builds those tools. | Family 19 (second row) |
| 25 | Bioinformatics machine learning engineer | not reliability | The main work is building networks that predict protein shapes. | Family 20 (first row) |
| 26 | Remote sensing machine learning engineer | not reliability | The main work is applying deep learning to satellite and aircraft images. | Family 21 (first row) |
| 27 | Speech recognition engineer | not reliability | The main work is building systems that turn speech into text; the error rate is how the system is scored, not the daily job. | Family 22 (second row) |
| 28 | Recommender-systems engineer | not reliability | The main work is building the two models that pick and order what each user sees. | Family 23 (first row) |
| 29 | Reinforcement learning engineer | not reliability | The main work is training a program to act by trial and reward. | Family 24 (first row) |
| 30 | Federated and privacy-preserving learning engineer | not reliability | The main work is training one shared model while data stays on people's devices. | Family 25 (first row) |
| 31 | MLOps engineer | not reliability (borderline) | The main work is automating the path from experiment to running service, with evaluation, validation and monitoring as steps inside that chain, and the sources do not present it as a named job focused on checking. | Family 26 (first row) |
| 32 | Aerospace engineer | not reliability | The main work is designing, building and testing aircraft and spacecraft, which is not an AI system. | O*NET row 30 |

Totals: 32 types, 32 verdicts. Reliability: 3 (types 10, 11, 24). Not reliability: 29.

## Weak spots in this grouping

- Several rows were read as an abstract page or an overview page only, so what they say about daily work is thin (the type list marks these). Types 22, 24 and 31 depend most on that. Fix: Jackson reads the borderline rows at Review point 2 and says which way each goes.
- Type 24 is the closest call: it is the only "reliability" verdict whose type also builds the thing it checks. Fix: if Jackson judges "main daily work" strictly, move it to "not reliability" before the lock; then two types are reliability.
- Types 4 and 9 could be argued in if the test were looser (checking any software, or guarding against attacks). Fix: the test sentence says the thing checked must be an AI system and the check must be against what was asked for; Jackson can widen either part at Review point 2.
- These are my readings of the source rows, not a ruling from the sources ⁱⁿᶠ. Fix: the separate checker for this task re-reads the rows and writes a receipt.

## Files in `output/data-analysis/` right now

- `extract-his-answers.py`
- `his-answers-extract.csv`
- `his-answers-extract.log`
- `his-ranking.csv`
- `his-written-answers.csv`

Status: draft for Review point 2; locked only after his yes.
