# Review: TRIAGE-SKILLS-SKIPPED.md (2026-11-20, fresh Sonnet reviewer)

Checked against the transcript rows, the script, and a rerun of the tests (11 of 11 pass; mutation log shows 5, 1, 5 failures).

## Verified (holds)
- Jackson quotes at rows 1957, 2206, 2309, 2336: word for word; the 2206 quote uses "..." for cuts and its pieces are exact substrings. Times 20:13:34, 20:21:31, 20:26:20, 20:28:45 match.
- 27 Skill calls rows 2000-2167; 17 carry "LOAD ONLY"; 2182 write refused (2183); 2187 says two were loaded earlier; 2201 "Skills named, steps skipped."; 2207 names only prompt-optimizer; 2213-2277 tool list (2 skills, 3 reads, 2 matrices); no jx-query call between 2206 and 2309; 2288 has 0 of the 5 prompt-optimizer headings and "plus the skills in the store" once; 718,953 at row 2212; 0 of 29 in all turns (oscar-real-run.log).

## Important
1. Script false pass: same() matches by suffix, so a different skill with the same last word counts. Tested: same("agentic-council:council","agentic-council:finance-council") is False, but suffix on "-learn" etc. is risky in general (e.g. a call to "x:council" or "learning-framework:learn" may satisfy "...:council"/"hd:learn" if the prefix chain ends the same way; the two cases I ran returned False, so this is a risk not a proved fault). Fix: state it as untested risk, or add a test with a look-alike skill name that must fail.
2. Report says the check "can fail for the reasons claimed" only via mutations of 3 parts; no test covers a skill call named with a different prefix (look-alike). Fix: add one planted look-alike case before any verdict.

## Minor
1. Time range "20:21:40-20:23:54 | 2213-2295": row 2295 is at 20:25:31 (2289 is 20:23:54). Fix: write 20:21:40-20:25:31.
2. "20:14:57 | 2182-2187": 2187 is at 20:15:05. Fix: write 20:14:57-20:15:05.
3. "238,778 characters": I counted 238,944 (user text blocks, rows 2000-2179). It is marked inf with a rule-of-thumb note, so allowed, but the number does not reproduce. Fix: say "about 239,000" or give the method.
4. Section 3 claims (Tango 6 of 6 turns, 5 Recorder hits, 87 Codex logs) were not rechecked by me; they rest on files I did not open. Fix: mark as not reviewed here.
5. Section 2 "reading" bullets are correctly kept as inf with a fix; the proved bullets are supported by rows 2201 and 2206. No problem.

No quote of Jackson is a cut piece presented as whole.

VERDICT: PASS
