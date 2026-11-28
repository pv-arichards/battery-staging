---
title: "Check receipt: Task 4 type list, round 2 re-check"
type: check
created: 2026-11-03
author: llm
---

# Receipt: Task 4 re-check (round 2, final)

**Verdict: FAIL.** All round-1 fixes are in and the mechanical checks pass. The independent search found 4 more kinds of AI/ML engineering work with no type, no fold and no entry in the "add as types?" list. Stop Criterion 4 needs "missing: 0".

**missing (internal): 0** (my own script, re-run this turn)
**missing: 4** (plus 4 borderline items, not counted)

## Files read
- `engineer-direction/knowledge/synthesis/engineer-type-list.md` (all 255 lines, 31 types)
- `checks/engineer-type-map-task-04-check.md` (round 1, all)
- `knowledge/sources/onet-occupations-checked.md` (68 rows, parsed by script), `technical-role-families.md` (role-families table, "Pages not opened" section, read; 26 families), `senior-hands-on-paths.md` (3 paths, read)
- I did not read the plan or any build notes before Check 3. The Check 3 search ran from arXiv pages, not from the list's reasoning.

## Check 1: round-1 findings fixed?
| Round-1 item | Result |
|---|---|
| 4 missing families (speech, recommender, reinforcement learning, federated) | Fixed: types 27 to 30, families 22 to 25, descriptions match the family rows |
| MLOps contradiction | Fixed: type 31, family 26; description says sources do not name it as one job; fold listed in decide item 7 |
| Check 3 fix 1 (opinion phrases in types 3, 4) | Fixed: both descriptions are the plain O*NET wording |
| Check 3 fix 2 (type 1 name) | Fixed: "Computer and information research scientist", source column says the row does not mention AI; decide item 10 |
| Check 3 fix 3 (header "missing: 0") | Fixed: marked internal, says it is not the stop-criterion result |
| Check 3 fix 4 (family 16 in type 14 source column) | Fixed: "family 16 folded in" in type 14 |
| Check 4 items 1 to 6 | All added: decide items 4, 5, 6, 7, 8, 9, 12 |
| Borderline four | Distributed training, Green AI, bias and fairness are in "add as types?"; MLOps became type 31. Neuromorphic stays there with "no source yet" |

## Check 2: script (python3 -I, this turn)
- O*NET rows in source: 68. Rows in list table: 68. Missing 0. Row number, title and code mismatches: 0. Verdict kind list vs source: 0 differences. Counts 7 listed + 12 folded + 49 left out = 68.
- Every left-out row has a reason.
- Families: 26 in source, 26 in list disposition table, and each of 1 to 26 is named in some type's source column.
- Paths: Tech lead, Architect, Staff engineer, 3 of 3 present.
- Types: 31 rows, numbers 1 to 31 in order, 31 unique slugs, all kebab-case. Every slug used in the disposition tables exists. Batch count ceil(31/5) = 7, matches the header.
- **missing (internal): 0.**

## Check 3: independent search
O*NET OnLine was searched in round 1 (artificial intelligence, machine learning). I did not repeat it; I did not find an AI-work occupation outside the 68 rows plus the six already in decide item 12.

Technical sources opened this turn (abstract pages, read this turn). Kinds of work in or near AI/ML with no type, fold or "add as types?" entry:
1. **Generative image model engineer** (models that make new images). Type 20 only covers recognising and boxing objects. Source: Ho, Jain, Abbeel, "Denoising Diffusion Probabilistic Models", https://arxiv.org/abs/2006.11239
2. **Graph and knowledge-graph engineer** (networks and data stores built on linked entities). No type mentions graphs. Sources: Battaglia et al., "Relational inductive biases, deep learning, and graph networks", https://arxiv.org/abs/1806.01261 ; Hogan et al., "Knowledge Graphs", https://arxiv.org/abs/2003.02320 (covers building, quality-checking and publishing them)
3. **Time-series forecasting and anomaly-detection engineer.** Not covered by type 2 (O*NET text is generic) or type 14 (data drift is about inputs, not predicting a series). Sources: Lim et al., "Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting", https://arxiv.org/abs/1912.09363 ; Chalapathy and Chawla, "Deep Learning for Anomaly Detection: A Survey", https://arxiv.org/abs/1901.03407
4. **Automated machine learning engineer** (software that searches for model designs). Type 12 is hand-run training. Source: Elsken, Metzen, Hutter, "Neural Architecture Search: A Survey", https://arxiv.org/abs/1808.05377

Borderline (not counted; fold with a written reason or add):
- Multimodal models (images matched to text): Radford et al., CLIP, https://arxiv.org/abs/2103.00020. Sits between types 19 and 20.
- Medical image segmentation: Ronneberger et al., U-Net, https://arxiv.org/abs/1505.04597. Type 20 mentions recognition and detection only; type 17 is device software.
- Large-scale distributed training: ZeRO, https://arxiv.org/abs/1910.02054 (second source for the Megatron candidate already on the add list; both can now go into a family).
- Green AI, https://arxiv.org/abs/1907.10597, opened: position paper about reporting cost and efficiency. Already on the add list.
Foundation-model work (Bommasani et al., https://arxiv.org/abs/2108.07258, opened) is a survey of many areas; not a separate type.

**missing: 4**

## Check 4: descriptions
- Banned words ("careers", "job posting", "apply for", "apply to", "salary", "outlook", "openings"): 0 hits in the list (script). PASS.
- Types 1 to 7 and 14 match their O*NET and family rows (compared against the source file text). Types 8 to 31 match their family rows (row text read this turn from the families table). Type 14's added clause on data stores and warehouses comes from O*NET rows 16 and 48.
- Plain words: each technical term is explained in the same sentence. PASS.
- Minor: type 17 and type 31 admit thin or non-job sources in the description, which is honest; no change needed.

## Check 5: "For Jackson to decide" covers every judgement call?
Not yet. Gaps:
1. Folds of rows 8, 9 (electrical, electronics engineers) into `ai-hardware-engineer`, row 14 into `robotics-engineer`, and rows 16, 48 into type 14 are decisions of the same kind as item 6 (non-AI rows folded into AI-named types) but item 6 lists only security, statistics and programmer rows. Add "rows 8, 9, 14, 16 and 48".
2. Row 53 (IT Project Managers) is left out as "project and people-manager role". A project manager is not necessarily a people manager. Add it with rows 36 and 37 as a scope call, or move it to "left out: not engineering".
3. Rows 38, 46, 60 are left out as "no description or tasks to judge" (a source-quality call, not a scope call). Add one line.
4. Rows 31 and 43 (automotive, biomedical engineers) are left out "as own type" while their AI part goes to types 16 and 17. Add to item 8 or item 6.
5. Item 11 (thin types) omits type 23 (second source is the docs front page only) and type 18 (first source abstract only). Add 18 and 23.
6. Items 1 to 4 above need a decision line once added.

## Required fixes before PASS
1. Add the 4 kinds in Check 3 with sources: first add a family row each to `technical-role-families.md` (two sources per area; abstract pages above give one or two), then add types 32 to 35 or a written fold for each; update counts (types, batches, families table) and re-run.
2. Settle the borderline items (multimodal, medical segmentation, distributed training) as types or written folds.
3. Add the five Check 5 gaps to "For Jackson to decide".
4. Have a checker re-run the independent search for "missing: 0". Further sweeps in other areas (simulation and digital twins, speech synthesis, search and ranking beyond recommenders, AI for chip design) are not covered by this search; I did not open sources for them. Search these too.
