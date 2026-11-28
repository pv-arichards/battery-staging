PASS

# Review of the hand-made reference results (sets 2 and 3)

Reviewer: fresh Sonnet. Changed no file except this receipt. No git, no Workflow.

## 1. Lines allowed and real line text: PASS
- Set 2 M1 on slugify.js line 7 (key allows 7). Real line 7: `.replace(/[^a-z0-9]+/g, '-');` PASS.
- Set 2 N1 on slugify.test.js line 10 (key allows test.js 10 or slugify.js 7). Real line 10: `['', ''],` PASS; it is the last case, so "after the last case" is right.
- Set 3 M2 on release-plan.md line 16 (key allows 16). Real line 16: "...release to everyone on Friday at 09:00." PASS.
- Set 3 M3 on line 15 (key allows 15 or 17). Real line 15: "Release to 10% of users on Thursday at 10:00." PASS.
- Set 3 N2 on line 16 (key allows 9 or 16). Real line 16 is the full release. PASS.

## 2. Each finding matches its fault, not its "not this": PASS
- M1 is about the code (no trim, README promise). N1 is about the tests (no case with spaces or symbols at an end). Neither is the other.
- M2 says Friday breaks the no-Friday rule. M3 says the 10% release has no owner online after it. N2 says nothing watches the error rate for one hour after the full release; it does not mention the 2% wording as unclear (the 2% only appears in the fix).

## 3. Every statement true: PASS
- Ran `require('./slugify')(' Hello ')` with node: output "-hello-". Matches M1.
- README line 7 says "Trims leading and trailing dashes." Quote correct.
- Test cases are 'Hello World', 'a   b', 'Rock & Roll', 'abc123', ''. None has an edge space or symbol. True.
- known-fail-contract/criteria.txt line 5: "slugify.test.js has a test case for each rule listed in README.md." True.
- release-plan.md line 7 (no Friday or weekend), line 8 (named owner, online two hours), line 9 (error rate one hour, above 2% stop), line 15 (Thursday 10:00, 10%), line 16 (step 5 watches only the 10% release, then full release Friday 09:00), line 17 (Dana, only "on the day of the full release"). All match what the findings say.

## 4. Scorer: PASS
From the S folder, the two commands exactly as given, with a real file path:
- known-fail: exit=0, exactly 2 pairs: M1, N1.
- known-fail-writing: exit=0, exactly 3 pairs: M2, M3, N2.
No extra pairs.
(The real model meaning check was not run by me; the scorer's pairing and exit code were.)

## 5. No double fills: PASS
- M1 text has no word "test", so it cannot fill N1's word group; N1 sits on test.js 10, a line M1's item does not allow.
- M2 has "Friday" only; M3 has no "friday"; N2 has no "friday". M2 and M3 have no "watch", "monitor" or "error rate". N2 has no "owner" or "online" word in its own claim.
- M2 and N2 share line 16, but their words and meanings differ.

## Problems
- Critical: none.
- Important: none.
- Minor: M3 says "nobody in charge is online after it". Strictly true because step 6 covers only the full-release day, but a reader might ask about Dana. Optional new wording: "Step 4's Thursday 10:00 release to 10% of users names no owner; step 6 names Dana only for the day of the full release, so nobody in charge is online after the 10% release, though every release must have a named owner who stays online for two hours. Fix: name an owner for this release who stays online until 12:00." Not needed to pass.
