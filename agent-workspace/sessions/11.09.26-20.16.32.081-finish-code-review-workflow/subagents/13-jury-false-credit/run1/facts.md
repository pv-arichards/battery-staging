Fact checks by the foreman:
- Dropping "error rate" from N2's word group makes the observed false-credit finding stop matching (it contains neither "watch" nor "monitor"): verified, script run on subagents/12-proof-run/smoke-set3-result.json against answer-key.json.
- In the smoke run, the other three findings each matched only their true item (line 16 -> M2, line 17 -> M3, line 15 -> M3); no false match from M2's "friday" or M3's "owner"/"online" was observed: verified for those 4 findings only.
- A true N2 finding worded, for example, "no error-rate check after Friday's release" contains neither "watch" nor "monitor", so narrowing N2 to those two words would miss it: verified as a string fact; whether real finders word it that way is unverifiable.
- The per-set Sonnet checker receipt is already planned (minimal-loop-plan.md, "Piece 3 in detail", step 6), so a pairing check folded into it needs no new helper: verified.
- Each helper cost about 76,000 tokens in the smoke run: verified (Workflow usage report, run wf_0770fcc2-bbd).
- Whether a Sonnet checker gives the same verdict twice on the same pairing: unverifiable (never tested).
