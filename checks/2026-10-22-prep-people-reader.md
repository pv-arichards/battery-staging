# Reader gate receipt: people.html

- Gate: reader. Page: people. Reviewer: 12b-haiku-audit-reader-people (single in-agent reader, not an isolated subagent panel).
- Source read: visible text of `W/site/people.html` only. Extracted with a stripper that drops script, style, head, template, noscript and svg. Extract saved at `W/agents/12b-haiku-audit-reader-people/visible-text-people.txt` (705 lines, 5,064 words).
- Not opened (outside reader scope): `references.html`, `glossary.html`, transcripts, `facts.json`. Footnote targets are therefore [NV].
- Reader verdict: REVISE. Not ready for a brand-new hire.

## TL;DR

The page says 10 people spoke in KITT's meetings. Its own lines show 5 more people with meeting quotes. The page also repeats entries and uses many terms it never defines. Fix the conflict and the undefined terms first.

## 1. Brand-new-hire test: what I cannot follow from the page alone

Fix for every row: add a one-line definition sourced from `glossary.html` (not guessed), or link to it.

| Group | Terms / ideas (where on page) | Fix |
|---|---|---|
| Project words | KITT (TL;DR, every card); Slice 1 / "slice one" (chip, cards); Fact Store (chip, cards); Unit of Work (chip, cards); Policy (chip, cards); "Weekly PM & KITT Dev Team call" and "#team-kitt" (card footers) | Define once at top, or link. |
| Design words | PVDS / Pvds / PV DS / "PVDS components" / "pfdevops components" (lines 83, 230, 245, 462); "comp" / "comps" (lines 62, 212); spinner, modal, toast, "dismiss idea", "type prefix", "side-scroller progress bar", "HTML version", "reset-demo-data button" | Pick one spelling for PVDS and define it. Define UI terms in one line each. |
| Policy and rule words | "POL-001", "POL-002", "OQ11", "warn-only", "evaluation" / "run-evaluation", "versioning" / "new version" / "revision", "authorization check and the business checks" (line 319), "Platform Ledger" (line 439), "ontology" (line 176) | Define each, or cut if only one card uses it. |
| Data and system words | Mutation Store, fact writer, mutator grain, "grain", "tenant", "snapshot_id", "snapshot for what-if", "read-after-write", "replica", "LSN/WAL", "RDS", "sequencer", "primary key", "change event", "event stream", "history rows", "transaction" (lines 176-181, 187, 539-560, 94, 329) | Group under one "tech terms" line or link. Many are only meaningful to engineers already on the project. |
| Codes and IDs | "S1-B", "B1", "B2", "C2-7", "C2-8", "C3", "S1 C2-7" (lines 434-443, 633-638); "ADR-0019" (line 403); "WRE", "BRE" (lines 403, 407); "Nima-gated" (line 403); "F0CAKTAV891" (line 270); "LeanKit card 2525750680" (line 17) | Keep only the code a reader needs to look up. Define the rest. |
| Other projects and names | "Scotty" and "Portfolio Intelligence" (lines 567-576); "Planview.Templates", "template CLI", "template packs", "alpha tag" (lines 167, 617-623); "Metaverse page" and "Chief Architect" (lines 386-388); "four-layer component architecture" (line 581); "Planview.Framework / Infrastructure / Gateway" (line 589); "monorepo" (line 586); "Dominique" (no last name, line 627); "Sravichettu" (line 643) | Define or link. Mark one-off names as "named only". |
| Process words | "confidence poll" and its scale "Comfortable / Confident / Champion" (lines 691-694); "compensation-needed signal", "failed-incomplete", "non-transactional workflow layer", "master mapping", "cutover", "Group move" (lines 397-424) | Define or cut. These cards are about a planning doc, not KITT people. |
| Tool and page words | Slack, Confluence, Figma, ngrok, JetBrains (line 380), `policy-demo.html (848.6 KB)` (line 214), `slice-1-what-we-need.html` (line 154), "Slice_1_Questions doc" (line 267) | Define Confluence, Figma, ngrok once. The file names can stay as link text. |
| Page-maker words | "the builder" (identity notes, lines 64, 109, 233, 494, 562, 591, 676), "merged" | Say who "the builder" is, once, in plain words. |
| Card labels | "Hedge kept:" (81 times), "Identity note:" (7 times), "Ask about:", "Role: not in our docs", "meeting" vs "meeting-notes" vs "slack" vs "confluence" source tags | One short legend at top. Unexplained tags make cards hard to scan. |

## 2. Structure and conflicts (must fix)

- **C1 (blocker): conflict between TL;DR and card groups.** The TL;DR says 10 people spoke in KITT's meetings or channels. The "Others mentioned" section says its people have "no evidence in them of speaking in KITT's meetings or channels" (line 383). Yet five of those cards have "meeting" source lines: Wendy Willard (lines 462-491), Kaitlin Noonan (lines 504-530), Jordi Boehme (lines 570-575), Doug Neiner (lines 599-609), Vince Rimkus (lines 617-623). Fix: define "meeting" on the page and either move these five into the main section or change line 383 and the TL;DR to match.
- **C2 (weakens): the Oct 22 demo is not defined.** Four "Others" cards say the person "presented at the Oct 22 demo" (Jordi, Steffen, Doug, Vince). The page never says whether a demo counts as a KITT meeting. Fix: define the demo in one line, or name it in the source tag.
- **C3 (weakens, [NV]): repeated entries.** 123 non-empty lines appear more than once, for example Elijah's "DONE: the Fact Store meeting transcript was unlocked" (lines 27 and 40). Fail closed: the extract is raw text, so I cannot tell whether the copies are visible. Fix: render the page in the design gate and check. If both show, dedupe in the generator.
- **C4 (weakens): footnotes do not resolve on this page.** Markers run [1] to [160]. Most are bare numbers, such as [16] (line 68) and [104] (line 427). The page says "Footnotes link to References" (line 706), but the link target is not in the visible text. Fix: add a one-line source label beside each marker, or link each to `references.html#n`.
- **C5 (polish): two wordings for one fact.** The card heading reads "Chris Hennig" (line 671). The quoted line reads "Chris Henning" (line 674). The identity note (line 676) explains this. Fix: use the spelling the source uses in the heading and footnote it.
- **C6 (polish): unclear quote.** Line 516: "response type is 'only worn for now' (transcript wording; meaning unclear)". A reader cannot use it. Fix: cut the line, or keep only the parts the page can explain.

## 3. Brevity checks (reviewing-docs and plain-language rules)

Measured on the visible-text extract:

| Check | Result | Cap proposed | Fix |
|---|---|---|---|
| Total words | 5,064 over 30 cards (about 170 per card) | Page total 1,500 after dedupe (unique count [NV]) | Dedupe; cut stub cards (below). |
| Dated entries | 187 (73 slack, 75 meeting, 11 meeting-notes, 28 confluence) | Max 8 entries per card | Keep newest 8; link the rest. |
| Duplicate lines | 123 | 0 | See C3. |
| Lines over 25 words | 12 (longest 29) | 25 words per sentence | Example, extract line 383: "Named or quoted in our sources, with no evidence in them of speaking in KITT's meetings or channels." (27 words). Split into two sentences. |
| Card intro | "Role: not in our docs" on 30 cards | Show once in legend | Save about 120 words. |
| Stub cards | 5 cards say only "Not in our docs; nothing usable found": Beth Weeks, Maika Leibbrandt, Manpreet Kaur, Rachel Austin, Sarah Laue | Cut | Move to one line: "Named only, no usable content: ..." |
| Named-only cards | Alex Little, Chris Hennig, Matt Muyres, Sarah Laue (plus stub cards above) | One line | Same list as above. |
| Repeated sentence | "Spoke in the Weekly PM & KITT Dev Team call or posted in #team-kitt." appears on 10 cards | Once in legend | Save about 150 words. |
| Hedge label | "Hedge kept:" (81 times) | "Hedge:" | Saves about 160 words. Keep the hedge words themselves; the rule requires it. |
| TL;DR | "TL;DR. 10 people spoke in KITT's meetings or channels. Most have no stated role in our docs; a card says so instead of guessing." (about 24 words) | Max 30 words | Pass, but fix C1 first. |
| Passive voice | [NV] not measured | Under 10% of sentences | Run a count on the extract. |
| Flesch Reading Ease | [NV] not computed | 60 or higher (plain-language target 65-75) | Run a readability count on the extract. |

## 4. Fixes, ranked by severity

1. Blocker: C1. Make the TL;DR, the "Others" heading and the five cards agree.
2. Blocker: the project words (KITT, Slice 1, Fact Store, Unit of Work, Policy, PVDS). Add one-line definitions from `glossary.html`.
3. Weakens: C4 footnotes. Add source labels or links.
4. Weakens: C2 define the Oct 22 demo. C3 check for duplicate entries in the render, then dedupe.
5. Polish: brevity cuts in section 3 and the C5 and C6 fixes.

Doubts with fixes:
- Doubt about C3 (duplicates visible?). Fix: render at 1280px in the design gate and count repeated text blocks.
- Doubt about the footnote targets (C4). Fix: open `references.html` in a later reader pass and check each marker resolves.
- Doubt about passive voice and Flesch (section 3). Fix: run a readability count on the extract file.
- Doubt about whether "meeting" means only the Weekly PM & KITT Dev Team call (C1, C2). Fix: ask the page owner to define it on the page.
