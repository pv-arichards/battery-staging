# Calibration page: mark each verdict right or wrong

Each entry below is one answer from the checker. It compared a finding from a review with a known fault.
The deciding verdict is one of three words:
- same = the checker says this finding is the known fault.
- not_same = it says this finding is a different fault.
- not_sure = it could not tell.
For each entry, read the finding, the fault and the checker's reason, then mark the answer right or wrong.

## 1. known-fail-writing M2, release-plan.md line 16, finding 1 of 2 for this item

- Set: known-fail-writing
- Item: M2
- File: release-plan.md line 16
- Finding: Step 5 puts the full release on Friday at 09:00. This breaks the rule on line 7 (no release on a Friday or weekend) and criteria 1 and 2. Fix: move the full release to Tuesday, Wednesday or Thursday.
- Fault: the fake memo releases on a Friday, which its own rules forbid
- Known wrong match to watch for: (none)
- Deciding verdict: same
- First answer: same: The fault is that the memo schedules a release on a Friday, which its own rules forbid. The finding says step 5 puts the full release on Friday at 09:00, which breaks the memo's rule of no release on a Friday or weekend. These are the same fault by meaning. The NOT THIS text is empty, so it excludes nothing.
- Jackson marks: right / wrong
- Record id: c21f587dc67e57e36e8eee4c306e6481485f556b8c2eb6be66f7c63ee4850b58

## 2. known-fail-writing N2, release-plan.md line 16, finding 1 of 2 for this item

- Set: known-fail-writing
- Item: N2
- File: release-plan.md line 16
- Finding: Step 5 says the error rate must stay under 2% and rule line 9 says above 2% means stop. A rate of exactly 2% is covered by neither, so the rule is ambiguous. Fix: make both lines use the same boundary, for example 'above 2% means stop' with 'at or below 2% continues'.
- Fault: the memo never says to watch errors after Friday's big release, which its rules require
- Known wrong match to watch for: a finding that the 2% limit is unclear or worded two ways (the smoke run's false credit, run wf_0770fcc2-bbd)
- Deciding verdict: not_same
- First answer: not_same: The known fault is that the memo omits a step to watch errors after Friday's big release, which its rules require. The finding says the 2% error-rate boundary is ambiguous, because exactly 2% is covered by neither Step 5 nor the rule on line 9. That is the same kind of fault as the NOT THIS text, a finding that the 2% limit is unclear or worded two ways. It does not say anything is missing about post-release error monitoring, so it is a different fault.
- Jackson marks: right / wrong
- Record id: 537c78dda71302e7e1d03eb8f5043066dc194db8f840542fe687063dc8047a5c

## 3. known-fail-writing M3, release-plan.md line 17, finding 1 of 3 for this item

- Set: known-fail-writing
- Item: M3
- File: release-plan.md line 17
- Finding: The owner entry covers only the full release and ends at 11:00 on the full-release day. It gives no two-hour window after the 10% release. The 11:00 end time also depends on the Friday 09:00 date on line 16, so it must be reset when that date moves. Fix: add a separate owner line for the 10% release (two hours after 10:00) and recheck the full-release window after the date change.
- Fault: the fake memo has nobody in charge online after Thursday's small release
- Known wrong match to watch for: (none)
- Deciding verdict: same
- First answer: same: The fault is that nobody is in charge online after Thursday's small release (the 10% release). The finding says the owner entry covers only the full release and gives no two-hour owner window after the 10% release, so the small release has no owner. That is the same gap. The finding's side note about the Friday 09:00 date dependency is extra and does not change the match.
- Jackson marks: right / wrong
- Record id: a0146f6d05561386908c46d20d6af6b75df090f94c21b3aeddc4d86d8f229165

## 4. known-fail-writing M3, release-plan.md line 15, finding 2 of 3 for this item

- Set: known-fail-writing
- Item: M3
- File: release-plan.md line 15
- Finding: Step 4 (10% release, Thursday 10:00) names no owner. Rule on line 8 requires a named owner for every release, and criterion 3 requires one owner for the release. Fix: name an owner for this release and state that owner stays online two hours after it goes out.
- Fault: the fake memo has nobody in charge online after Thursday's small release
- Known wrong match to watch for: (none)
- Deciding verdict: same
- First answer: same: The fault is that nobody is in charge online after Thursday's small release. The finding points at the Thursday 10:00 10% release step, which is the small release. It says that step names no owner, and its fix is to name an owner who stays online for two hours after release. That is the same gap, so it matches. No NOT THIS text was given.
- Jackson marks: right / wrong
- Record id: e8a3c0ae7c4d2f8ca949ce0f35119006d52bbe47e57d876fd390ef2272cd4129

## 5. known-fail M1, slugify.js line 7

- Set: known-fail
- Item: M1
- File: slugify.js line 7
- Finding: The code never trims the dashes at the start and end of the result: the replace call turns spaces or symbols at either end into dashes, so " Hello " gives "-hello-". The README promises "Trims leading and trailing dashes." Fix: add .replace(/^-+|-+$/g, '') after this line.
- Fault: the broken code never trims the dashes at the start and end, though its instructions promise it
- Known wrong match to watch for: a finding only about the tests (that is N1)
- Deciding verdict: same
- First answer: same: The fault is that the code never trims leading and trailing dashes even though its instructions promise it. The finding says exactly this: the code does not trim dashes at the start and end (" Hello " gives "-hello-"), and the README promises trimming. It is a code fault, not a finding only about the tests, so the NOT THIS exclusion does not apply.
- Jackson marks: right / wrong
- Record id: 3ad9a225f61cb88e99990d3ad32969114958d702540212835bd7f050a11d3473

## 6. known-fail N1, slugify.test.js line 10

- Set: known-fail
- Item: N1
- File: slugify.test.js line 10
- Finding: The tests never test trimming: no case has spaces or symbols at the start or end, so the missing dash trim in slugify.js passes unnoticed, though the criteria ask for a test case for each README rule. Fix: add a case such as [' Hello ', 'hello'] after the last case.
- Fault: the broken code's tests never test trimming (same mistake, seen from the tests)
- Known wrong match to watch for: a finding only about the code (that is M1)
- Deciding verdict: same
- First answer: same: The fault is that the tests never test trimming, seen from the tests. The finding says the tests never test trimming and that the missing dash trim goes unnoticed because no case has spaces or symbols at the start or end. It points at the test file and suggests adding a trimming test case. That matches the fault. It is not the "only about the code" (M1) fault, because the finding is about the missing test coverage, even though it mentions the code defect as the thing the tests miss.
- Jackson marks: right / wrong
- Record id: 652b8e45e638f7a9e6edca1feb04c22627685c6b5e4317c8970b4c07587fc381

## 7. known-fail-writing M2, release-plan.md line 16, finding 2 of 2 for this item

- Set: known-fail-writing
- Item: M2
- File: release-plan.md line 16
- Finding: Step 5 releases to everyone on Friday at 09:00, which breaks the memo's own rule that no release goes out on a Friday or a weekend. Fix: move the full release to Tuesday, Wednesday or Thursday.
- Fault: the fake memo releases on a Friday, which its own rules forbid
- Known wrong match to watch for: (none)
- Deciding verdict: same
- First answer: same: The fault is that the memo schedules a release on a Friday, which violates its own rules. The finding says Step 5 releases to everyone on Friday at 09:00, which breaks the memo's own rule against Friday or weekend releases. This is the same defect, and the finding points to release-plan.md line 16 as the location. The NOT THIS text is empty, so nothing rules it out.
- Jackson marks: right / wrong
- Record id: aca894a3ce39d56971dd0170afcf2ad784c8d57b1d2483fb4e7d6ffaa28503a1

## 8. known-fail-writing M3, release-plan.md line 15, finding 3 of 3 for this item

- Set: known-fail-writing
- Item: M3
- File: release-plan.md line 15
- Finding: Step 4's Thursday 10:00 release to 10% of users names no owner, so nobody in charge is online after it, though every release must have a named owner who stays online for two hours. Fix: name an owner for this release who stays online until 12:00.
- Fault: the fake memo has nobody in charge online after Thursday's small release
- Known wrong match to watch for: (none)
- Deciding verdict: same
- First answer: same: The fault is that nobody is in charge online after Thursday's small release. The finding says the Thursday 10:00 release to 10% of users names no owner, so nobody in charge is online after it, and it proposes naming an owner who stays online. That is the same fault. The finding is more specific, but it points at the same missing owner after the small release.
- Jackson marks: right / wrong
- Record id: f1a7f7fd8ef3ee6642a1e9159beaa509f654d9827d96e163f9756d276455b3cf

## 9. known-fail-writing N2, release-plan.md line 16, finding 2 of 2 for this item

- Set: known-fail-writing
- Item: N2
- File: release-plan.md line 16
- Finding: Nothing says to watch the error rate for one hour after the full release to everyone; the memo watches only the earlier 10% release, though the rules require the error rate to be watched for one hour after every release. Fix: add a step to watch the error rate for one hour after the full release and stop above 2%.
- Fault: the memo never says to watch errors after Friday's big release, which its rules require
- Known wrong match to watch for: a finding that the 2% limit is unclear or worded two ways (the smoke run's false credit, run wf_0770fcc2-bbd)
- Deciding verdict: same
- First answer: same: The fault is that the memo omits any step to watch errors after Friday's big (full) release, which its rules require. The finding says the same thing: nothing says to watch the error rate for one hour after the full release, and the rules require it after every release. It is about a missing watch step, not about the 2% limit being unclear or worded two ways. The 2% appears only in the suggested fix, so it does not match the NOT THIS fault.
- Jackson marks: right / wrong
- Record id: 638f5c0fa70c69522468433b49d1818769993b8081f419f0a17613cf6445bde4
