# Check receipt: deck-v2 glossary (parts/glossary.py)

Checker: fresh Sonnet reviewer, read-only except this file. Date 2026-11-10.
Checked: `S/reports/deck-v2/parts/glossary.py` (76 keys, 65 distinct entries; aliases share an entry) against each entry's file, and against every slide where `build.py` `resolve_terms` would show the entry (slides found by running `build.SLIDES` and splitting each "Not stated" terms line exactly as `resolve_terms` does: on comma, "/" and " and ").

## Check 1: quotes word for word (python3 script)

Script ran `quote in open(file).read()` for all 76 keys (falling back to HTML-strip and whitespace-normalise only if the plain test failed).
Result: `76 entries; bad: []`. All 76 quotes are word for word (every one matched plain, none needed the fallback). Quote ✓ for every row below.
Limit: this proves the quote exists in the file, not that the file is right (the research notes and the glossary draft quote other pages; I did not re-open those pages).

## Check 4 setup: where the words actually appear

- Keys never shown on any slide (dead): `adr`, `adr-0021`, `adr-0030`, `portfolio intelligence / 2030`. The last one can never match: `resolve_terms` splits on "/" so the key is cut before the lookup.
- Two keys on one slide give the same text twice: `registered by type` + `database tables` (slide 9); `noncompliant` + `conditional` + `unknown` (slide 10).

## Table

Meaning column is judged against the quote: SAME = same meaning in everyday words, ADDED = says more than the quote (the extra is in the same source row but outside the quoted words), WRONG = wrong sense on a slide. Label ✓ unless noted. "S" = slide number (0-based list index from `build.SLIDES`).

| Word | Verdict | Quote | Why | Fix |
|---|---|---|---|---|
| walkthrough | **BLOCKING (WRONG sense, S9)** | ✓ "Design showed the policy screens for the first slice" | Meaning says "a Teams meeting (2026-10-21) where the design team showed the policy screens". Slide 9 says "In the 2026-11-04 walkthrough: facts are registered by type..." which is the Fact Reader walk-through by Josh and Shawn for the enrichment team, a different meeting. The reader of S9 is told the wrong meeting. | Drop the bare `walkthrough` key (keep `design walkthrough`, which fits S10 and S11), or give S9 its own wording from the 2026-11-04 note ("Josh and Shawn walked the enrichment team through the Fact Store fact reader"). |
| design walkthrough | OK | ✓ same quote | SAME as quote; fits S10 and S11 (both mean the 2026-10-21 meeting). Label N3 ✓. | none |
| hardcoded, hard-coded | **BLOCKING (ADDED, contradicts S41)** | ✓ "because it's hard-coded, there's no way to create a new one" | The quote uses the word but does not define it. "Fixed in the system ahead of time" is an inference shown with a research-note label. Slide 41's own line says "what hard-coded means is not stated in the sources", and the glossary box then states a meaning on the same slide. | Reword as what the quote says: "in Elijah's sentence: because it is hard-coded, there is no way to create a new one (the notes do not define the word)". Or label as the slide's own retelling (S67 already calls "built into the code" "our plain retelling"). |
| evaluation (alias of policy evaluation) | **BLOCKING (WRONG sense, S11)** | ✓ "compiles policy facts into evaluable checks and runs them" | The shared meaning describes an architecture part ("Policy Governance's Policy Eval part"). Slide 11 uses "evaluation" for the activity and the story pages ("C2-1 to C2-9 for evaluation"; "the evaluation result displays"). | Remove the `evaluation` alias, or give it its own entry from a source that says what an evaluation is in Slice 1 (for example the 3-teams.md demo line: "evaluated every 24 hours or on demand"). |
| policy evaluation | OK (non-blocking note) | ✓ same quote | SAME as quote. Fits S38, S39 ("moving policy evaluation to the new repo", "running policy evaluation every 24 hours") and S68 closely enough. The slide 68 sense is a story item named "C2 - Policy Evaluation", not the Policy Eval part. | Non-blocking: add "(named C2 on the S1-C page)" or leave. |
| pi | **BLOCKING (unsourced sense, S51, S56)** | ✓ "Policy Engine for Portfolio Intelligence (PI)" | Entry is right for the Confluence text. But the slides reach it through `projects/PI` (a folder in the dovetail code, S51 and S56) because `resolve_terms` splits on "/". No source opened says the folder name PI means Portfolio Intelligence. | In slides 51 and 56 change the terms word from `projects/PI` to something that does not split (for example `projects-PI folder`), or add a sourced meaning for the folder. |
| ps-p0, psp0 | **BLOCKING (sense not shown, S56, S73, S77)** | ✓ "Product Strategy Phase 0. G2: the name for this initiative and team." | Slides use ps-p0 as a code-folder owner (`ps-p0/Planview.Framework`, S56) and PSP0 as a Confluence space ("found in PSP0, PlanviewOne or PortfolioIntelligence", S73, S77). The meaning gives only the initiative name. The draft elsewhere says "space PS-P0" (G2 line), so the space sense is sourced, the code-folder sense is not. | Add "also the key of a Confluence space (draft: space PS-P0)" for S73 and S77; for S56 say the folder-name link is not stated in the sources. |
| enrichment | **BLOCKING (contested on S18; team vs part on S9, S36, S64)** | ✓ "plans and runs reads across estates and stitches results" | On S18 the slide says two notes disagree on where Enrichment sits (beside the Fact Reader, or hosted in the Gateway). The glossary states "a Gateway part" as settled. On S9, S36, S64 the slides say "the enrichment team", which is a group of people, not a Gateway part. | Prefix "per the overview slides (2026-09-28):", add "where it sits is disputed, see S18", and for the team slides add "the Enrichment team builds this". |
| adr | OK (dead key) | ✓ | SAME; label CUW ("wording mine") ✓. Never shown (no slide marks "ADR" Not stated). | Non-blocking: delete or leave. |
| adr-0021 | OK (dead key) | ✓ | SAME (title quote plus PROPOSED, both in the file). Never shown. | Non-blocking. |
| adr-0030 | OK (dead key) | ✓ | SAME. Never shown. | Non-blocking. |
| architect | OK | ✓ | SAME; fits S15. | none |
| arrow flight | OK (ADDED, non-blocking) | ✓ | "first slice may bring data in another way" is in the same row (draft row 81) but outside the quoted words. Label ✓. | Non-blocking: widen the quote to include it. |
| bre | OK | ✓ | SAME. Fits S27. | none |
| wre | OK (non-blocking) | ✓ | "(proposed)" comes from the draft row ("ADR-0020 part is (proposed, not yet built)"), outside the quote. "State machine" turned into "handles workflow state" (fine). Fits S27, S28. | Non-blocking: widen quote. |
| c2 | OK | ✓ | SAME; fits S32 and S68. Label CU ✓. | none |
| capability | OK (non-blocking) | ✓ | SAME; the "component" half is in the previous sentence of the same row. Slide 47 quote "we are missing the capability that provides it" may or may not be the same sense; not stated. | Non-blocking: widen quote to include "If it only validates and reads or writes facts, it is a component". |
| channel | OK | ✓ | SAME; label CUW ✓ (wording mine). Fits S55. | none |
| confluence | OK | ✓ | SAME; label CUW ✓. | none |
| create-policy | OK | ✓ | SAME; "past Slice 1" is in the next note line ("Decision (stated)"), outside the quote. Fits S42. | Non-blocking: widen quote. |
| depends on | OK (ADDED, non-blocking) | ✓ | The quote is one message ("we have a very clear dependency on Fact Store"); the meaning is a general definition ("needs something from another team before it can do its own work"). Fits S17 (Aurora, Nebula). | Non-blocking: say "as Aurora uses it:" so it is not read as a general definition. |
| derived data | OK | ✓ | SAME. Fits S7. | none |
| decision | OK (non-blocking) | ✓ | SAME as quote and the sense matches S26 (quotes Squire's draft "The rulebook a Decision is checked against"). Not everyday words ("atomic changeset"). | Non-blocking: add a plain line, for example "a Decision is the one way changes are saved; a changeset is a bundle of changes saved together" and mark it as a gloss. |
| dovetail | OK (ADDED, non-blocking) | ✓ | Quote stops at "A front end component integration infrastructure."; the React and TypeScript part is the next sentence in the same row. | Non-blocking: widen quote. |
| event stream | OK | ✓ | SAME; label CUW ✓. Fits S24. | none |
| package | OK | ✓ | SAME; label CUW ✓. Fits S63. | none |
| host | OK | ✓ | SAME. Fits S63. | none |
| identity translation | OK | ✓ | SAME; row defines PVRN too. Fits S44. | none |
| ingestion | OK | ✓ | SAME ("LLM" turned into "AI language model"). Fits S18. | none |
| initiative, linked outcome | OK | ✓ | SAME; label CU ✓ (this is the page's own entry for "Initiative / Outcome", not "wording mine"). Fits S6. | none |
| insight engine | OK | ✓ | SAME. Fits S17, S22, S74. | none |
| kafka | OK | ✓ | SAME. Fits S69. | none |
| lumen | OK | ✓ | SAME. Fits S20, S71. | none |
| master store | OK | ✓ | SAME; label N2 ✓. Fits S16, S38, S39. | none |
| mutation store | OK (non-blocking) | ✓ | SAME (Elijah, 2026-10-08, in the draft). On S5 and S21 the term is KITT's area name on the org page; the catch-up and S21 say the Confluence pages do not confirm the rename. Meaning is stated flat. | Non-blocking: add "(per a Slack message)". |
| mutation | OK (non-blocking) | ✓ | The quote defines "Fact", with "(the mutations)". Meaning "the saved records of data, in the team's wording" is SAME as that. Only S21 uses it and the sense fits there. The draft also uses "mutation" for a change ("submits a new mutation"), so the glossary line would be wrong if used elsewhere. | Non-blocking: note "in this deck, only the Fact Store sense". |
| mvp | OK (non-blocking) | ✓ | SAME. Source is the company glossary for the initiative; S2 and S62 use it in the page title "MVP Scope" of the Policy Engine page, which says its first version should warn. Related, not identical. | Non-blocking: add "(company glossary meaning)". |
| poc | OK (non-blocking) | ✓ | SAME. Company glossary meaning. S41: "the earlier POC was from before 'our meeting yesterday'" is Elijah using it loosely for an earlier policy demo; the glossary line may overstate it. | Non-blocking: add "(company glossary meaning; Elijah's use on S41 is not defined)". |
| noncompliant, conditional, unknown | OK | ✓ | SAME; label CUW ✓. Fits S10. Same line shows three times. | Non-blocking: merge into one box. |
| ontology router | OK (ADDED, non-blocking) | ✓ | "where a customer's data lives" is from the Estate row (79), outside the quote. Fits S46. | Non-blocking. |
| onetology | OK (ADDED, non-blocking) | ✓ | "one unified ontology" is the first half of the same row, outside the quote "'Onetology' means one entity model." | Non-blocking: widen quote. |
| outcome alignment policy, outcome-alignment policy | OK | ✓ | SAME. Fits S40, S67. | none |
| planviewone | OK (non-blocking) | ✓ | SAME. On S73 "PlanviewOne" is a Confluence space (URL `spaces/PlanviewOne`); meaning gives only the rebuild. | Non-blocking: add "(also a Confluence space)". |
| foundation capabilities | OK | ✓ | SAME; fits S5. | none |
| pm-dev, pm-dev call | OK | ✓ | SAME; label N2 ✓. | none |
| policy governance | OK | ✓ | SAME. Fits S17, S18, S27, S43. | none |
| portfolio intelligence / 2030 | OK (dead key) | ✓ | SAME as quote but can never display ("/" is a split character). | Non-blocking: delete the key or split into two. |
| portfoliointelligence | OK | ✓ | SAME. Fits S73, S77 (a space). | none |
| erik peterson | OK (non-blocking) | ✓ | SAME. S40 says he is someone Bhavin should check with; slide's own line says his KITT role is not stated, and the glossary gives only a Confluence-page-owner role. Not wrong, not the point of S40. | Non-blocking: none needed. |
| proposed | OK | ✓ | SAME; fits S2 and others (PROPOSED status of ADR pages). | none |
| pvds | OK | ✓ | SAME. | none |
| rest module | OK (non-blocking) | ✓ | Source says "Shawn described the plan"; meaning states it as fact. Fits S44. | Non-blocking: say "planned:". |
| search excerpt, search excerpts | OK | ✓ | SAME. Fits S58, S76. | none |
| service fabric | OK | ✓ | SAME. | none |
| stretch, stretch goals | OK | ✓ | SAME. Fits S35, S59, S67. | none |
| forecast cost variance, critical resource over-allocation | OK (non-blocking) | ✓ | SAME as the PM's list; S35 and S40 say Elijah disputed that checks 3 and 4 were ever in Slice 1. | Non-blocking: add "(Bhavin's 10-28 list)". |
| team activity digest | OK | ✓ | SAME. | none |
| topaz | OK (non-blocking) | ✓ | "product" is added; the line only says "Topaz as policy engine". | Non-blocking: say "named as a policy engine in ADR-0008". |
| unit of work tracker | OK (non-blocking) | ✓ | Gives one action ("flips the unit's status...") not what the thing is. | Non-blocking: add from the draft's Consistency Orchestrator row: "holds reads until a unit of work has settled". |
| versions | OK | ✓ | SAME. Fits S42. | none |
| write path | OK (ADDED, non-blocking) | ✓ | "and commits them" is from the same row outside the quote. On S50 "the write path" is the Fact Store's storage engine path; the quote is the Governed Mutator path. Likely related, not stated. | Non-blocking: say "(Governed Mutator's write path in the draft)". |
| governance in pi | OK | ✓ | SAME; "Confluence page" comes from the URL. | none |
| governance quick sync | OK | ✓ | SAME. | none |
| registered by type, database tables | OK (non-blocking) | ✓ | SAME. Same text appears twice on S9. | Non-blocking: merge. |
| demo | OK | ✓ | SAME; fits S11 ("2026-10-22 demo"). | none |

Labels: all 76 keys carry a label that matches the file type (draft for the glossary-draft file, N1/N2/N3/N5 for sections, catch-up for the HTML). The eight "wording mine" glosses (adr, channel, confluence, event stream, package, noncompliant, conditional, unknown) are labelled "the catch-up page's wording" ✓. The other eight catch-up entries (adr-0021, adr-0030, architect, c2, initiative, linked outcome, mutation, planviewone) are labelled "KITT catch-up page" ✓. No label error found. Note: "pi", "foundation capabilities", "derived data" use research-note labels and the quotes are in those notes ✓.

## What I tried to break

- Quote test with a plain substring check on the real files (no normalising first); all 76 passed plain.
- Ran the deck's own `build.SLIDES` and replayed `resolve_terms` splitting to find which slides really show each word, instead of grepping the word. This found the "/" split problem (`projects/PI`, and the dead key `portfolio intelligence / 2030`).
- Read the sentence around each shown word on each slide for same-sense checks, focusing on common words (`evaluation`, `capability`, `demo`, `walkthrough`, `decision`, `mutation`, `enrichment`, `pi`, `proposed`).
- Checked each "ADDED" case by reading the whole source row to see if the extra words are in the same row (they are; no outside invention found except the hard-coded definition and "product" for Topaz).
- Did not find: any case where the quote or label is wrong, any meaning that reverses its quote, or any entry that mixes sources.

## Verdict

**FAIL** (the quotes and labels are all correct; slide-fit is not).

Counts: 76 keys / 65 entries checked. Quotes exact: 76 of 76. Labels correct: 76 of 76. Blocking: 6 entries (walkthrough; hardcoded and hard-coded; evaluation; pi; ps-p0 and psp0; enrichment). No blocking issue: 59 entries (some carry non-blocking notes, marked above; 4 keys are dead).

## Not done

- I did not re-open the Confluence, Slack or Teams pages the research notes and the glossary draft quote; "quote is word for word" means word for word in the file named, not in the original page.
- I did not render `kitt-catch-up-slides.html` to see the boxes as the reader sees them; slide fit was judged from the `build.SLIDES` data and `resolve_terms`.
- I did not check words that are not in the glossary (they stay "Not stated").
- I did not check whether the slides' own "Not stated in the sources" lines are correct.
