Verdict: PASS

## Checked and correct (opened this session)
- fin-line17: `diff piece-1-before-fin-line17.md piece-1-before-fin-line26.md` printed only `17c17`. The only added text is "(wording mine, approved by his "Save all four (Recommended)")" after "the quotes stay marked unchecked". One line changed, mark with source added.
- fin-line26: `diff piece-1-before-fin-line26.md piece-1-goal-sources.md` printed only `26c26`. The only added text is "(rule mine, from the Battery rule "Fail closed; nothing fails silently")" after "never settled silently". One line changed, mark with source added.
- Source 1: jackson-answers-record.md line 509 holds the question "Q0 again" with the answer "Save all four (Recommen..." (grep output cut at 300 characters; the answer text is there).
- Source 2: AGENTS.md line 79 is `### Fail closed; nothing fails silently`.
- Whole file: `wc -l` gives 29; line 1 is "# Squire KITT prompt (refined, draft for review)", unchanged.
- No other lines differ across the two steps, so no new problem was added.

## Blocking
None.

## Non-blocking
None.
