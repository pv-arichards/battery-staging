Verdict: PASS

Scope: lines 26 and 27 of piece-1-goal-sources.md (live file).

## Checked and correct (opened this session)
- Diff t4-line26 -> t4-line27: only change is line 26, label appended: ` ˢʳᶜ (docs/adr/README.md line 3; /Users/andre.richardson/squire/REQUIREMENTS.md line 11)`.
- Diff t4-line27 -> t4-line28: only change is line 27, label appended: ` ˢʳᶜ (feasibility file line 5; MDN glossary; squire-dashboard README.md line 8)`.
- Live lines 26 and 27 match the "after" text shown by those diffs.
- ADR README.md line 3 ends "The newest decision wins where two conflict." Quote "The newest decision wins" is exact.
- /Users/andre.richardson/squire/REQUIREMENTS.md line 11 starts "- R1. **Newest information wins.**" Quote exact.
- squire-contribution-digest-feasibility.md line 5 contains "the Refresh handler, underlying data fetch, and cache behavior remain unverified because the Squire repository was unavailable here." The line's quote "remain unverified because the Squire repository was unavailable here" is exact.
- squire-dashboard README.md line 8: "3. Press **Refresh** on the page to update it. Stop the server with Ctrl-C." Quote exact.
- MDN quote: record.md line 12 (Q1 S1) holds the exact sentence, and C1 (line 21) restates it.
- The brief file named in line 27 exists in Downloads (10362 bytes) and, like the feasibility file, is about the Squire contribution digest.

## Blocking
None.

## Non-blocking
1. Line 26 tension: the line says the old-Squire quote "counts as unchecked until its check passes," yet the label is ˢʳᶜ. Under the project's definition (ˢʳᶜ = opened this session) the label is true: REQUIREMENTS.md line 11 was opened and matches exactly. But the line's own rule, the quotes-file check, has not run, so a reader may see the two statements as conflicting. Fix: change the label to "ˢʳᶜ (opened and matched this session; the jx-research quote check not yet run)" or add a sentence that ˢʳᶜ here means "opened this session", not "check passed".
2. Line 26's label sits after the whole line, but its sources back only the two rule quotes. Rule parts (stop 1 shows both versions, no winner if a copy was not opened) are design choices. Fix: place the label right after the quote sentence, or mark those design parts "(mine)" per the rules.
3. Line 27's "cover one feature" is backed by the brief's header only loosely, and the brief is not cited in the label. Fix: add "brief header" to the label's source list.
