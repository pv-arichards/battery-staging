# Check receipt: repeated-asks themes and table

- Date: 2026-11-04
- Checker model: claude-sonnet-5-5 (independent, read-only on the data)
- Files checked: drafts/repeated-asks-data/corrections-final.jsonl (704 rows), drafts/repeated-asks-data/themes.json (29 themes), drafts/jackson-repeated-asks.md (table at end)
- Verdict: PASS

## 1. Sample (Python random.seed(7), random.sample of 70 ids)
- Integrity: 704 ids, every id in exactly one theme, none missing or duplicated.
- Misplaced: 1 of 70 (1.4%), threshold is under 10%.
- Misplaced id: 127 ("You are documenting them, and you're giving them to me to approve you to go make corrections"). Placed in theme 13 (does work/grades itself). Better theme: "Repeats the same mistakes and patches symptoms..." (mistake logging and approved fixes).
- Borderline, counted as YES (weak fit): 97 (T25, "have u updated anything yet?"), 50 (T18, stale files), 597 (T16, "think more like a human"), 600 (T5), 322 (T3), 307 and 634 (T26, more dismissal/prompt-request than "didn't answer").

## 2. Example ids
All 58 example ids (2 per theme) are inside their own theme and clearly show it. Weakest: 445 (theme 24 "Overcomplicates", about adding work before shipping) is acceptable.

## 3. Theme names
Names match the quotes. Soft spots: theme 26 "Doesn't answer the question I asked" is a thin bucket (6 msgs) that also holds dismissal quotes (634). Theme "apologies" in the padding name was not separately checked against quotes.

## 4. Table
- Quotes: all 58 table quotes (29 rows x 2) are exact substrings of a quote in corrections-final.jsonl, and the date shown matches that quote's date. 0 mismatches.
- Counts: re-counted by script (distinct msg and distinct at[:10] per theme). All 29 rows match on both columns. Totals match the intro: 704 corrections, 474 distinct messages, 16 days (2026-06-09 to 2026-11-04).
- Not checked (source not in the given files): intro claims "69 transcripts" and "1,827 messages". Only extract.py exists; I did not rerun it on ~/.claude.

## Misplaced ids
127
