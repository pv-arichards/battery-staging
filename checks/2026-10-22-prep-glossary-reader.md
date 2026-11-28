# Reader gate: glossary (brand-new hire test)

Gate: reader. Page: site/glossary.html. Reviewer: agent 19-haiku-audit-reader-4pages. Review only; no site edits.
Verdict: REVISE.

## TL;DR
The page's purpose is to explain words. For a new hire, 9 of the first 15 cards say "Not in our docs", and those include KITT, Unit of Work, Fact Store and PI. Most of the page is a repeated "Not in our docs" message, so the defined cards are hard to find. Fix: lead with the defined words, collapse the undefined list, and cut the repeated boilerplate.

## Measurements (method: visible text from site/glossary.html)
| Measure | Value | How |
|---|---|---|
| Words, all text, extractor A | 12,249 | extract_text.py |
| Words, all text, extractor B | 12,477 | count_default_visible.py |
| Words visible on load | 12,229 | count_default_visible.py |
| "Not in our docs; question queued. See Q-GLOSSARY" | 270 times, about 2,430 words | grep |
| "Click to flip" | 323 times, about 970 words | grep |
| "Not in our docs" label (all) | 542 | grep |
| "seen N×" counts | 296 | grep |
| Cards in the first 15 | 9 of 15 say "Not in our docs" | read |

Cards with a definition: 53 (per the page's own TL;DR, verified on screen).

## Read coverage
- Read in full: the first screen (TL;DR, the first 15 cards, the naming conflicts section).
- Sampled: middle 4,500 characters (cards from HTTP to lifecycle gate).
- Not read: the remaining A to Z list. [NV]

## Terms I cannot follow
This page has no glossary links of its own. It links 270 cards to questions.html#q-glossary (verified in HTML). That target exists (id q-glossary, verified).
- KITT, Unit of Work, Fact Store, Portfolio Intelligence, PI, PlanView, ADR, initiative owner: "Not in our docs". The new hire cannot learn them here.
- "seen 264x" and "seen 161x": the page does not say what "seen" counts (documents, messages, or mentions). Not explained.
- "TL;DR", "Pinned", "Click to flip": UI words, fine for a reader.
- "Used in KITT's work": the label sits over a Slack quote, so the label is misleading. The quote is an opinion, not a use.
- "source marks: PROPOSED", "source marks: 'Concrete first example already scoped'": "source marks" is not explained.
- "DB op", "history rows", "change event", "atomic", "snapshot", "JSONB", "correlation_id": Not linked and not explained.
- "BFF": defined in a card as "legacy BFF (Backend-for-Frontend)". OK inside that card. Not linked from the Used-in-KITT text.
- "Squire" is not on this page; it appears on canopy. [NV]

## Confusing sentences
1. "TL;DR: 323 words and names show up in our docs. Only 53 have a meaning written in a source. The other 270 are queued as one question." "queued as one question" is internal wording. Fix: "The other 270 have no definition in our sources. See the list under 'Not defined'."
2. "Not in our docs seen 161x" on PlanView. The label says the term is not defined, and "seen 161x" says it appears often. Both are true but read as a contradiction. Fix: one label: "Not defined in our sources (appears 161 times)".
3. "Commit once: final changes only, one atomic DB op to Mutation Store; history rows + change event with same commit." Four technical terms in one line. Fix: "Changes save all at once, or not at all. The change is logged with the same save." [Judgment: plain rewrite; confirm with Opus that it keeps the source's meaning.]
4. "PI: two expansions. 'Portfolio Intelligence (PI)' (Confluence) ... The '(2030)' is not an expansion of PI." "expansion" is jargon for "what the letters stand for." Fix: "PI: what the letters stand for. Sources disagree."
5. "No source states outright that PI stands for Portfolio Intelligence, so the PI card shows no expansion. Not resolved here." Fix: "No source says what PI stands for. Not resolved here."
6. "Naming guidance on one page: 'Use the term Policy Engine consistently' (the source marks: 'Avoid: Rule Engine. Rules and Policy Engine.')" "source marks" again. Fix: "The page says: 'Use the term Policy Engine consistently. Avoid: Rule Engine.'"

## Repetition
- "Not in our docs; question queued. See Q-GLOSSARY" 270 times (about 2,430 words). Fix: one group heading and one sentence: "No definition in our sources. Questions are on the Questions page."
- "Click to flip" 323 times. Fix: one line at the top.
- "seen N x" 296 times. Fix: cut or explain once.
- "Used in KITT's work" repeated on 40-plus cards. Fix: rename to "What the source says".

## Word count
12K words. Cards: 323. Defined cards: 53. Target for a new hire: under 1,500 words [Judgment].

## Top 5 cuts
1. The 270 undefined cards (about 2,430 words of boilerplate). Replace with a single alphabetical list of names.
2. "Click to flip" (323 times, about 970 words). Keep one line at the top.
3. "seen N x" counts (296). Cut.
4. "Used in KITT's work" label. Rename or drop.
5. The "Everything else" A to Z list of undefined terms. Replace with the name list from cut 1.

## Findings
- R-001 · blocker · lens: audience. 9 of the first 15 cards are undefined, including KITT, Unit of Work, Fact Store and PI, which the other pages use most. Fix: put the defined cards first and say in one line which terms are not defined in sources.
- R-002 · blocker · lens: brevity. About 2,430 words of repeated "Not in our docs" text and 970 words of "Click to flip". Fix: collapse (cuts 1 and 2).
- R-003 · weakens · lens: audience. Four technical terms in one sentence on the Mutation Store card. Fix: plain rewrite (confusing sentence 3), checked against the source.
- R-004 · weakens · lens: audience. No links to glossary from the other three pages, and the 270 links all go to one questions anchor. Fix: link terms from timeline, path-ahead and canopy to their own cards; keep the Q link as a second link.
- R-005 · polish · lens: audience. "seen N x" has no meaning. Fix: cut or explain once.

## Verdict
REVISE. Top 3 fixes:
1. Lead with the 53 defined cards. Put KITT, Unit of Work, Fact Store and PI first, with one line each on what the sources say.
2. Replace the 270 "Not in our docs" cards with one list and one sentence.
3. Rewrite the four technical terms on the Mutation Store card in plain words, and check each against its source.
