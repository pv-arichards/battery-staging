CHOICE: C
CONFIDENCE: 82
REASONS:
1. `score_review.py::matches` and `smoke-set3-score.txt` demonstrate false N2 credit from “error rate” alone. Narrower groups plus the actual regression case prevent that known error from recurring.
2. `score_review.py::matches` checks substrings, not the asserted fault; different wording can still satisfy narrower groups incorrectly. Checking each pairing against an explicit fault description addresses that remaining gap.
3. `score_review.py::score` already requires every item and zero extras; a conjunctive meaning gate preserves those demands. `minimal-loop-plan.md`, “Piece 3 in detail,” already budgets one checker per set, so checking all pairings in that receipt can avoid additional helper calls.
WOULD CHANGE MY MIND: Repeated checks of identical findings and fault descriptions produce conflicting pass/fail judgments; I would require recorded, immutable adjudications and deterministic replay instead.
RISKIEST ASSUMPTION: The fresh semantic checker is sufficiently consistent. C does not itself guarantee identical outcomes; missing, malformed, or negative checker receipts must block passage, and failed attempts must remain visible.