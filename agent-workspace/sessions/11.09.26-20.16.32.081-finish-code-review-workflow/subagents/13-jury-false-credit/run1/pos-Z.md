CHOICE: none: A, plus widen the job of the checker receipt already planned for each set so it also reads each FOUND pairing for same fault or not, as a recorded receipt; the scorer alone stays the pass rule. No new helper run, no new gate.
CONFIDENCE: 55
REASONS:
1. A is cheapest and fixes the observed case: drop "error rate" from N2 and add the real finding as a must-not-match test; a few lines, no tokens; `matches` stays plain substring logic, identical every run (criterion 2).
2. B and C add cost and nondeterminism: a per-pairing Sonnet checker costs about 76,000 tokens per helper, and making its verdict a pass condition means the same input can pass once and fail the next; a lenient checker could make the test easier (criterion 4).
3. The receipt checker already planned (plan step 6) can read each pairing at no extra run, recorded for Jackson, so nothing is hidden, without changing the scorer's pass rule; narrowing words still touches piece 1 and needs his yes, but B and C change the pass rule too, a bigger change.
WOULD CHANGE MY MIND: narrowing N2 still lets the false finding match, or a second false credit turns up that no practical word group excludes; then C, with the checker only vetoing.
RISKIEST ASSUMPTION: only three fixed sets are scored, so word groups can be hand-tuned; M2's "friday" and M3's "owner"/"online" were not checked for the same weakness. Fix: run every item's words against every stored finding.
