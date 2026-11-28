CHOICE: A
CONFIDENCE: 55
REASONS:
1. A costs one key edit plus one must-not-match test, adds no helper tokens, and keeps the scorer a pure script (`matches` and `best_pairing` are deterministic). B puts a fresh Sonnet call inside the pass/fail gate at about 76,000 tokens per helper and makes the verdict vary between runs (criterion 2).
2. The scorer runs on three fixed sets with 5 items, so tuned words are enough; the planned per-set receipt (plan step 6) already reads result, score and key, so adding the meaning question there is close to free as a second look without a nondeterministic gate.
3. B and C change approved pieces and put a checker of the same kind as the loop's own inside the score; a lenient checker could pass a set (criterion 4). With A the strictness comes from fixed words Jackson can read.
WOULD CHANGE MY MIND: no word group can separate N2's true wording from the boundary-ambiguity finding without rejecting a real N2 finding; then C.
RISKIEST ASSUMPTION: a narrowing such as requiring "after" or "friday" with a watch word still accepts every honest N2 description; candidate wordings were not run through the scorer.
