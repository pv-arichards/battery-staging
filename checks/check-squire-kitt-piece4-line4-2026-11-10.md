Verdict: PASS

## Checked and correct (opened this session)
1. Diff BEFORE vs EDITED (both 4 lines): `diff` printed only "4c4". Only line 4 changed.
2. Line 1 of EDITED with the prefix "Done when (confirmed by Jackson, 2026-11-10): " removed, compared by python with the text between `: "` and `" (copied` in the record line 474 ("- Correction (2026-11-10, after review finding R1-6)"). Output: `equal bytes: True 979 979`.
3. Record lines cited in line 4:
   - 462 starts: `- On "Do you agree to this exact Done when for stop 1 (the list)?" ... "Yes, that exact sentence (Recommended)"` (his yes to the Done when sentence). Matches.
   - 471 starts: `- On "Where does your separate run go among the stops?" ... "After the list, before the digest (Recommended)"`. Matches. 471 is after 462, so "later in the same file" is true.
   - 472 starts: `  - Order of stops: 1 list of Squire functions; 2 context run (...); 3 digest; 4 onboarding. Each waits for his yes.` It is an indented note line under 471. Matches "a note-taker's line".
4. Quotes of Jackson in line 4: "After the list, before the digest (Recommended)" and "Where does your separate run go among the stops?" both found in record line 471 (python: True True). The order text "1 list, 2 context run, 3 digest, 4 onboarding" is a short form of the note on 472 and is labelled as the note-taker's, not his.
5. Line 4 begins "Open for Jackson (mine):", says whether the two conflict and which order governs "is his to say", and says "Until he says, the agent stops after stop 1 (the list) and asks him in a multiple-choice question, then records his answer word for word." It does not pick an order. It states that the confirmed sentence names only the digest and the onboarding as later stops, which matches the sentence's point (6).
6. Unsourced claims: none found. Every factual statement in line 4 points to a record line or to the confirmed sentence.

## Blocking
None.

## Non-blocking
- Line 4 says "the record gives no times". Lines 462 and 471 carry no date, which is true, but other nearby lines do carry dates. Fix (optional): reword to "lines 462 and 471 carry no date".
- "(mine)" is placed once, at the start. Fix (optional): none needed; the whole sentence is the author's framing and is marked.
