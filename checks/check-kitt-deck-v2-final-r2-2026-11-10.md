# Final check round 2: KITT catch-up deck v2, 2026-11-10

Checker: fresh Sonnet (low), read-only except this file. S = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions
Re-checks blocking items 1-4 of /Users/andre.richardson/Documents/jackson-richards/checks/check-kitt-deck-v2-final-2026-11-10.md.
Commands run: the resolve_terms listing (word list for the six words), grep of the built deck, a tag-stripped text search of the built deck, test_slice.py --full.

## Blocking items

| # | Item | Verdict | Evidence (exact quotes) |
|---|---|---|---|
| 1 | PlanviewOne wrong way round | FIXED | resolve_terms on s0-3, s1-3, s1-10, s3-3, s3-14, s3-18: `the product Project 2030 rebuilds ("the PlanviewOne rebuild", catch-up page)`. grep of the deck for "the rebuild that Project 2030 is": no hits. Source (kitt-catch-up.html): `Project 2030 (the PlanviewOne rebuild)`; matches. (parts/glossary.py line 207 still holds the old text `the rebuild that Project 2030 is`, but CANON overrides it; it is dead text, not rendered.) |
| 2 | Squire explained several ways | FIXED in the deck, with a quote caveat | Every Squire term (s1-4, 1-10, 1-12, 1-18, 1-20, 1-24, 1-25, 2-6, 2-23, 3-6, 3-10, 3-12, 3-16, 3-17) reads `a notes tool whose goal was "one page so he never misses his job" (Squire's notes)`. grep for "catch-up tool": no hits; "Squire is not defined": no hits. Caveat: the quoted words are not word for word in a primary source. REQUIREMENTS.md line 7 says `One local page so Andre never misses what is happening in his job`; the words in quotes are the research note's retelling (reports/sections/1-squire.md: `one page so he never misses his job`), and the catch-up page says `one page so you never miss your job`. "a notes tool" is the deck's own wording. Non-blocking. Fix: quote REQUIREMENTS.md line 7 or drop the quote marks. |
| 3 | Rename settled vs unsettled | NOT FIXED (partly) | Fixed: s1-3 / s1-27 / s2-9 / s2-14 / s3-13 / s3-17 word list reads `KITT's area name on the org page; Slack: "calling it the fact store"; Confluence does not state a rename`. s2-9 text reads `Josh Bush wrote that the team is calling it the "fact store"; the sources also use "mutation store" and "master store", and the Confluence pages read do not state a rename.` (matches 2-slack.md "calling it the fact store"). s2-28 `Renamed from` no longer renders (CANON). Still stated as settled: s2-5 text `The team settled on the name "fact store".` and its label `Weekly demo and the new name`; s2-9 label `The name is settled` (parts/section_f.py line 109). grep "settled on the name" on the built deck: 1 hit (s2-5). The 2-slack.md summary row says "settled on the name", but the first check asked for this to be reworded to "Slack: the team is calling it the fact store" and s3-13 says the Confluence pages do not state it. Fix: s2-5 text to `Josh Bush wrote that the team is calling it the "fact store"`, label to `Weekly demo and the name`; s2-9 label to `The name in Slack`. |
| 4 | Fact Reader / Enrichment term wrong sense | FIXED | s2-14 and s2-15 now list `Fact Reader | the read door to the Fact Store (catch-up page)` and `Enrichment | Not stated in the sources (two notes disagree on where it sits)` as separate lines. s2-17 `Fact Reader, Fact Writer | the read and write doors to the Fact Store (catch-up page)`. Source (kitt-catch-up.html): `Fact Reader and Fact Writer are the read door and write door to the Fact Store`. Matches. |

## CANON check against sources

| Word | Meaning in deck | Source | Result |
|---|---|---|---|
| planviewone | the product Project 2030 rebuilds ("the PlanviewOne rebuild") | kitt-catch-up.html `(the PlanviewOne rebuild)` | OK |
| squire | notes tool ... "one page so he never misses his job" | see item 2 | Quote not verbatim from a primary source (non-blocking) |
| fact store | "the one write-and-record system for platform data" (ADR-0021) | kitt-catch-up.html, same words found | OK |
| mutation store | KITT's area name on the org page; Slack: "calling it the fact store"; Confluence does not state a rename | catch-up s4 `areas Governance, Rules & Policy, Mutation Store` (Org Structure); 2-slack.md quote | OK |
| fact reader / fact writer | the read door / write door to the Fact Store | kitt-catch-up.html, quoted above | OK |
| enrichment | Not stated (two notes disagree on where it sits) | 5-docs-gaps.md lines 174-179 say where it fits is open (`we need to have a conversation ... to better understand where enrichment fits`); the research note never says the notes "disagree" | "not stated" OK; "two notes disagree" is the deck's reading (non-blocking, carried from round 1) |
| storage engine | Not stated in the sources | not in the asked list; unchanged | not re-checked |

## test_slice.py --full

`SUMMARY: 10 passed, 0 failed`

## Verdict

Items 1, 2 (caveat), 4: fixed. Item 3: not fully fixed, two places on s2-5 and s2-9 still say the name is settled.

**FAIL**

## Not done

- Did not re-run the round-1 non-blocking items (Jackson/you, POC, storage engine, spacing).
- Did not open screenshots; the layout was not changed in this round.
- Slack originals not reopened; sources are the research files, kitt-catch-up.html and REQUIREMENTS.md.
- Did not edit any deck file (read-only).
