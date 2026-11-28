---
title: "Check receipt: Task 4 type list"
type: check
created: 2026-11-03
author: llm
---

# Receipt: Task 4 (engineer type list) checked independently

**Verdict: FAIL.** Mechanical checks pass. The independent search found kinds of AI/ML engineering work with no type and no fold, so Stop Criterion 4 is not met. Fix the findings, then have a checker re-run the search.

**missing (internal): 0**
**missing: 4** (plus 4 borderline items listed under Check 2; not counted in the 4)

## Files read
- Plan: `input/ideas/engineer-type-map-plan.md` (Task 4, Stop Criterion, Decisions he made before sign-off, scope lines)
- `knowledge/synthesis/engineer-type-list.md` (all 226 lines)
- Inputs, opened by script and by sampled reading: `knowledge/sources/onet-occupations-checked.md`, `technical-role-families.md`, `senior-hands-on-paths.md`
- I did not read how the list was built (no build notes or logs). Part 2 search was run from the web, not from the list's reasoning.

## Check 1: mechanical (script run this turn, `python3 -I`)
| Test | Result |
|---|---|
| O*NET rows in source file | 68, numbers unique, codes unique |
| Rows in list disposition table | 68; row number, title and code all match the source: 0 mismatches |
| Rows missing from list | 0 |
| Verdict kind (listed / folded / left out) list vs source | 0 differences; counts 7 listed, 12 folded, 49 left out = 68 |
| Left-out rows without a reason | 0 |
| Fold and listed targets that are real slugs | all valid |
| Families 1 to 21 in list disposition table | 21 of 21 |
| Senior paths (Tech lead, Architect, Staff engineer) | 3 of 3, each marked step-up path with reason |
| Types in table | 26, matches header "Type count: 26" |
| Batch count | ceil(26/5) = 6, matches header |
| Slugs | 26 unique, all kebab-case |
| Every type has a source-rows entry | 26 of 26 |
| Every listed/folded O*NET row appears in some type's source column | yes (0 not found) |
| Families named in type source columns | 20 of 21; **family 16 is not named in any type's source column** (it is folded into type 14 only in the notes and disposition table) |

## Check 2: Stop criterion part 4, independent search
O*NET OnLine searches opened (all pages read this turn):
- https://www.onetonline.org/find/quick?s=artificial%20intelligence (188 results) and https://www.onetonline.org/find/quick?s=machine%20learning (395 results). Every computer, data, hardware, embedded and robotics title in them is among the 68 rows. Military titles (Special Forces, Air Crew, Artillery and Missile Crew and others) not counted: out of scope. Titles outside the groups that O*NET returns and the file has no row for: 17-2112.01 Human Factors Engineers and Ergonomists (page https://www.onetonline.org/link/summary/17-2112.01 opened: people-and-technology design, no AI mention), 13-1081.01 Logistics Engineers, 17-2021.00 Agricultural Engineers, 19-4012.01 Precision Agriculture Technicians, 17-2131.00 Materials Engineers, 17-2161.00 Nuclear Engineers. I do not count these as AI engineering types (none is AI work by its own page or title); they belong in "For Jackson to decide" item 6 as occupations outside the groups.

Technical sources opened, kinds of work not covered by any of the 26 types or folds:
1. **Speech recognition engineer** (audio to text). Type 19 covers written language only. Source: Radford et al., "Robust Speech Recognition via Large-Scale Weak Supervision", https://arxiv.org/abs/2212.04356 (abstract page).
2. **Recommender-systems engineer** (candidate model then ranking model for what to show a user). No type or fold. Source: Covington et al., "Deep Neural Networks for YouTube Recommendations", https://research.google/pubs/deep-neural-networks-for-youtube-recommendations/ (abstract page).
3. **Reinforcement learning engineer** (learns a control policy from reward). Robotics and self-driving types do not describe it; only type 11 mentions reward cheating as a safety problem. Source: Mnih et al., "Playing Atari with Deep Reinforcement Learning", https://arxiv.org/abs/1312.5602 (abstract page).
4. **Federated and privacy-preserving learning engineer** (train a shared model without moving private data off devices). Type 9 covers attacks, type 12 training in general; neither covers this. Source: McMahan et al., "Communication-Efficient Learning of Deep Networks from Decentralized Data", https://arxiv.org/abs/1602.05629 (abstract page).

Borderline (could be folded with a written reason; I did not count them, Jackson or the builder decides):
- Large-scale distributed training (splitting one model across hundreds of GPUs): Megatron-LM, https://arxiv.org/abs/1909.08053. Type 12 does not mention it.
- MLOps: Google Cloud architecture page, https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning, describes ML engineers building pipelines and production components as a named role. This contradicts the list's table line "No source describes it as one job" (candidate table, MLOps row).
- Energy and cost of AI ("Green AI"): https://arxiv.org/abs/1907.10597. Type 21 covers fast low-power chips but not measuring carbon or cost; it fits his impact gauge.
- Bias and fairness in AI: NIST SP 1270, https://www.nist.gov/publications/towards-standard-identifying-and-managing-bias-artificial-intelligence. Possibly inside type 11, but the list never says so.
Known open item the list itself reports: neuromorphic hardware (no family). Not counted in my 4; it still needs two sources.

**missing: 4**

Fix: for each of items 1 to 4, add a family row to `technical-role-families.md` (second source per area still needed, I read abstract pages only), then add a type or a written fold; re-run this check. Decide the borderline four the same way.

## Check 3: descriptions and banned content
- Search of the list for "careers", "job posting", "apply for", "apply to", "salary", "outlook", "openings", "hiring", "growth", "pay": 0 hits. "demand" and "earnings" appear once, in the sentence saying none was read. PASS.
- Descriptions are supported by their source rows (read family rows 2, 9, 10, 11, 12 and O*NET rows 1, 4, 5 in full; others compared by script on row presence and sampled). Plain words: terms are explained in the same sentence.
- Fixes:
  1. Type 3 description ends "the base that AI-building roles grow from" and type 4 ends "the closest official match to checking AI output". Both are the builder's opinion, not in the O*NET row text. Cut from the description column (keep in notes, marked as reading).
  2. Type 1 is named "AI research scientist" but O*NET row 1's text (copied in the source file) does not mention AI. Rename to "Computer and information research scientist" or add: "AI is my reading".
  3. Header says "missing: 0" from the builder's own run. Replace with the checker's result once N is 0.
  4. Add family 16 to type 14's source column.

## Check 4: "For Jackson to decide" completeness
Judgement calls written as settled that should be his:
1. Left out as "not AI work" before rating (rows 10, 15, 18, 19, 22, 23, 32, 34, 35, 39, 40, 44, 45, 51, 52, 54, 55, 56, 66, 67 and others). His gauge judges "AI work" per type (yes / partly / no) and "either" software or hardware is enough, so pruning by AI relevance here decides the gauge for him. Add one item: "49 rows left out; the 'not AI work' ones could stay as types and be rated 'no'".
2. Science vs engineer line: rows 26, 41, 49, 59 left out as "science role, not engineering", yet rows 1 and 2 (also science roles) are listed. Inconsistent; add to the list.
3. Folding non-AI rows into AI-named types (rows 11, 21, 24, 25, 17, 20 into types 9, 2, 3). Only the type 6 / 2+12 / 16 merges are in item 4. Add these.
4. Family 11 split into two types (16 and 17) is not listed as a merge choice.
5. Candidate-table "Covered by" rulings (MLOps, ML research engineer, red-team, governance, alignment) are settled prose; MLOps is contradicted by a source (Check 2). Add to item 4.
6. Item 6 lists 5 occupations outside the groups; add the six from Check 2 and say the group boundary was "related lists of nine pages".
Items 1 to 3 of his own list (aerospace, step-up paths, technician rows) and the thin-types item are correctly flagged.

## Required fixes before PASS
1. Add the 4 missing kinds (with sources) and settle the 4 borderline ones; re-run the independent search until "missing: 0".
2. Apply the four edits in Check 3.
3. Add the six items in Check 4 to "For Jackson to decide".
