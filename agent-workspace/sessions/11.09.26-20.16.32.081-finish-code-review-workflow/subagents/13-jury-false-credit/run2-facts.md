Fact checks by the foreman:
- answer-key.json items hold only id, kind, lines and words; no written fault description exists yet: verified (script listing every item key).
- The practice file's rule line reads "The error rate is watched for one hour after release; above 2% means stop." A finding about the 2% boundary that quotes this rule contains "watched" and "after", so narrowed groups such as ["watch"]+["after"] would still credit it: verified as a string fact (release-plan.md read).
- The observed finding names a real flaw nobody planted: the rule stops only "above 2%", step 5 goes on only if the rate "stays under 2%", so exactly 2% is covered by neither (release-plan.md read). Under "Any extra fails", a reviewer that reports it fails set 3 unless the key or file changes: verified.
- The loop's own checkers already run on Sonnet (loop.js, constant CHECKER: model sonnet, effort medium); finders run on Haiku: verified.
- The per-set Sonnet checker receipt is already planned (minimal-loop-plan.md, "Piece 3 in detail", step 6): verified.
- Whether a Sonnet checker gives the same verdict twice on the same pairing: unverifiable (never tested).
