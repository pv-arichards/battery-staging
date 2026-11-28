Verdict: PASS

## Checked and correct (opened this session)

- t6g diff (before piece-1-before-t6g-models.md, after piece-1-before-t6h-review-train.md): `diff` reported only `28c28`; one line changed, only the parenthetical about Anthropic's models page was appended.
- t6g quotes: grep -F on sources/s3.txt (saved copy of https://platform.claude.com/docs/en/about-claude/models/overview.md, sources.json id S3) found each of the three quotes once, character for character: "For long-running agentic coding and knowledge work", "The best combination of speed and intelligence", "For high-volume, latency-sensitive tasks such as classification, extraction, and routing". They are in the Description row, in the Opus 5.5, Sonnet 5.5 and Haiku 5.5 columns in that order, so the Opus/Sonnet/Haiku assignment is right. Also listed in record.md Q4-Q6.
- t6h diff (before piece-1-before-t6h-review-train.md, after live piece-1-goal-sources.md): `diff` reported only `10c10`; the only addition is "(its official name is bat-code-review-workflow, GLOSSARY.md; "review train" is kept because his confirmed Done when uses it)".
- GLOSSARY.md lines 13-15: names **bat-code-review-workflow** and says "_Avoid_: review train (the old working name)". The added note is consistent with it (it says the official name and keeps the old term for a stated reason).
- piece-4-done-when.md line 1 contains "run through Battery's review train", so "his confirmed Done when uses it" is true (line begins "Done when (confirmed by Jackson, 2026-11-10)").
- Plain words: both additions are one sentence, no new jargon.

## Blocking

None.

## Non-blocking

- The t6g sentence does not carry its own source marker; it names "Anthropic's models page" without the URL. Fix: append the URL https://platform.claude.com/docs/en/about-claude/models/overview.md (or the research record path) if the file's convention wants the link beside the claim.
- The saved page's table also lists Fable 5.2; t6g only quotes the three models named in the line, which is correct. No change needed.
