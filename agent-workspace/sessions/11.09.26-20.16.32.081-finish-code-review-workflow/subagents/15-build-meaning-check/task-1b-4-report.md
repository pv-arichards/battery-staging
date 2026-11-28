# Task 1b-4 report: meaning.js

Status: DONE_WITH_CONCERNS (concerns are small choices of mine, below).

Files (all in this folder): meaning.js, test_meaning.js, red.txt (run before meaning.js existed: 0/23 passed, every test failed on the missing file), this report.
Final run: `node test_meaning.js; echo "exit=$?"` gave 23/23 passed, exit=0.

Test coverage: every item in the brief's test list has at least one test (one call per pair with sonnet/medium/Judge; prompt contents; "zq-line-excerpt-7" never in a prompt; not_sure then same/not_same/not_sure; first same or not_same starts no second call; cap on first call and on second call; empty/bad word/throw on both calls; missing or empty key, fault, problem; duplicate keys; bad maxAgents; non-array pairs; complete flag; header and 40-line check). Stand-in helpers only prove wiring.

Concerns (all choices of mine, labelled):
1. (mine) notRun and failed entries are strings: `key + ': not run: helper limit reached'`; failed entries are `key + ': <reason>'` (or `(no key): ...`). The brief said the key goes to notRun "with the words"; piece 1b's score_review.py --candidates should treat them as strings.
2. (mine) A pair that is not an object goes to failed as "(no key): pair is not an object". Brief did not say.
3. (mine) A reason that is not a string is stored as ''. The verdict word alone decides usability.
4. (mine) Prompt also tells the helper to judge by meaning, not matching words, and gives path and line as "path X, line N" labels.
5. Duplicate keys count only keys that are non-empty strings; a number key goes to failed as "missing or empty key".
6. The 40-line test copies loop's method (function ends at the first `}` at column 0); meaning.js's longest function is judgePair at about 18 lines.
