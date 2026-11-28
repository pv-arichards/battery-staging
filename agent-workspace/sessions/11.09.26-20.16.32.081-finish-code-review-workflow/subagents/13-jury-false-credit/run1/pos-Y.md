CHOICE: C
CONFIDENCE: 66
REASONS:
1. Word matching cannot tell meaning: score_review.py `matches` fills an item whenever the text holds one word per group; N2 matched a boundary-ambiguity finding because it said "error rate". Narrowing (A) fixes that case, but a differently worded false finding can still pass (criterion 1). Only a meaning check (B) catches the next one.
2. B alone gives up the scorer's fixed result, and a checker can err. Under C the checker can only veto, never add credit (criterion 4), and narrowed words keep the main score deterministic (criterion 2). A checker failure or disagreement must be written out.
3. Added cost is small: the plan already gives each set one Sonnet checker receipt; checking each FOUND pairing extends it. At about 76,000 tokens per helper, one checker per FOUND pairing would be real but bounded, since only three fixed sets are scored.
WOULD CHANGE MY MIND: evidence the checker gives different verdicts on the same pairing across runs; then A with extra negative tests is better.
RISKIEST ASSUMPTION: a Sonnet checker given one item description and one finding judges "same fault or not" reliably; untested.
