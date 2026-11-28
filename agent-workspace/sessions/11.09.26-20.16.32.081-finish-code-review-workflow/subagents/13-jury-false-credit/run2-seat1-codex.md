CHOICE: none: A plus the already planned semantic checker, with an immutable receipt bound to the exact inputs; identical inputs replay that receipt, and missing, rejected, or failed checks prevent passing.
CONFIDENCE: 86
REASONS:
- Word matching cannot establish the fault: score_review.py `matches` accepts substrings, and `best_pairing` maximizes matches. smoke-set3-score.txt demonstrates boundary ambiguity receiving N2 credit for missing post-release monitoring.
- A supplies a repeatable regression guard; B and C introduce fresh semantic judgments without specifying how identical inputs retain identical outcomes. score_review.py `score` currently makes that outcome deterministic.
- minimal-loop-plan.md, “Steps” in Piece 3, already requires one fresh Sonnet checker per set. Reuse that checker to validate every pairing against explicit fault descriptions; answer-key.json currently contains only locations and word groups.
WOULD CHANGE MY MIND: Evidence that C already binds and replays checker receipts for identical inputs, with missing receipts, disagreements, and checker errors preventing a pass.
RISKIEST ASSUMPTION: The approved fault descriptions are precise enough for the checker to distinguish a missing requirement from a related but different complaint; freezing a mistaken receipt would preserve false credit.