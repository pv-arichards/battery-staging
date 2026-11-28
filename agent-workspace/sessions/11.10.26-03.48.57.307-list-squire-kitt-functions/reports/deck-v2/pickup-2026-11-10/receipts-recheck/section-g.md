Blocking: 0 still there, 2 gone, 0 changed but not fixed, 0 cannot tell. Non-blocking: 2 still there, 4 gone, 1 changed but not fixed, 0 cannot tell. New: 2.

# Recheck of receipt check-kitt-deck-v2-section-g-r3-2026-11-10.md against the deck today

Read-only check. Nothing but this file was written. Date of check: 2026-11-10.

## How the slides were matched

The receipt names slides g5, g6, g7 (section g = source section 7, "What Squire was supposed to tell you about KITT", 7 slides g1-g7). In the deck file, section g is Part 2 and the slides carry ids s2-23 to s2-29. I matched by title, word for word, against parts/section_g.py:
- g5 "Which code folders does Squire watch for KITT?" = s2-27
- g6 "What do Squire's notes record as the description of KITT's work?" = s2-28
- g7 "What roadmap items do Squire's notes list for KITT?" = s2-29
- g2 "What else was the Squire page meant to hold?" = s2-24 (needed only for the receipt's last "Not done" line about PVDS)

The deck words below were read from the deck file (kitt-catch-up-slides.html), not from parts/section_g.py, because the deck file was built later and its word lists come through glossary.py. I opened the pictures 57-s2-27.png, 58-s2-28.png, 59-s2-29.png (2056x1329) and what I see matches the deck file words in every case below. s2-29's right-hand words panel runs past the bottom: the picture shows the cue "Scroll for more words and sources" and the last two terms (search excerpt end, Write Back - Policy) and the Sources list are below the fold. That is the deck's normal scrolling panel, not a fault.

Sources opened this session: the receipt (all 90 lines); the glossary draft /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/2026-11-04-glossary-and-scope-draft.md (184 lines; the lines I quote are in the "Conflicts" item 3, rows 6, 40, 41, 71, 87, 88, 91, Part 3 sentences 1 and 3, and the caveat paragraph); kitt-repos.json; sources-from-jackson.md; source-map-2026-10-29.md; config.local.json; reports/sections/1-squire.md, 1-squire-gaps.md, 2-slack.md, 5-docs.md; the catch-up page kitt-catch-up.html (section s7, all 14 points, extracted by script); parts/section_g.py and parts/section_g-trace.md.

---

## BLOCKING items

### B1. g7 term and context "Facts Mutation Store" (receipt: "FALSE 'Not stated'")
Receipt quote: `Not stated in the sources: whether it is the same as the Fact Store.` (term) and `Not stated in the sources: how these items connect to the descriptions on the previous slide.` (context). Slide: g7 = s2-29.

Deck words today:
- Context: "Squire's notes list roadmap items for KITT, read from a cut-off search excerpt. Squire's glossary draft (not yet final) says the roadmap's name "Facts Mutation Store" has "not caught up" with the team's newer name, "Fact Store"; another research file says only that Fact Store "appears to be" the newer name. (summary)"
- Term "Facts Mutation Store": "Squire's glossary draft (not yet final): "The Org page (2026-11-04) and the TechnicalRoadmap (2026-11-03) say "Mutation Store" / "Facts Mutation Store"" and "the Org page and roadmap have not caught up" with "Fact Store". Another research file says Fact Store "appears to be its newer name" and that "the Confluence pages I read do not state the rename"."

Source words that settle it:
- Glossary draft, Conflicts item 3: `The Org page (2026-11-04) and the TechnicalRoadmap (2026-11-03) say "Mutation Store" / "Facts Mutation Store".` and `So the team uses "Fact Store" now; the Org page and roadmap have not caught up.` Both quotes on the slide are exact.
- reports/sections/5-docs.md: `Mutation Store: KITT's area name on the org page; Fact Store appears to be its newer name. ⁱⁿᶠ (the Confluence pages I read do not state the rename). Fix: confirm with Elijah.` Both quotes on the slide are exact.
- grep of the deck file for "whether it is the same" and for the old g7 context line: no match. The only deck hit for "how these items connect" is g2 (s2-24), an unrelated sentence.

Verdict: GONE. Both false "Not stated" lines are removed and replaced with the receipt's own suggested fix (draft words plus the 5-docs.md hedge). The old trace row is also replaced: section_g-trace.md now has rows for "words read this turn in the real glossary draft line 140" and for the 5-docs.md quotes (receipt item R1-13 "row 103 still carries the false 'not stated'": gone for the same reason).

### B2. g7 terms "roadmap, the engines" (receipt: "FALSE 'Not stated'")
Receipt quote: `roadmap, the engines, Write Back - Policy, search excerpt -> Not stated in the sources`. Slide: s2-29.

Deck words today (each now its own term):
- "roadmap": "Squire's glossary draft (not yet final): "The durable sequence: the intended progression of capabilities that carries the POC and MVP toward the longer-term vision.""
- "Business Rule Engine": "Squire's glossary draft (not yet final): "Evaluates rules, returns approve or reject. Same engine, different rule sets": mutation rules in the Governed Mutator, customer policies in Policy Governance."
- "Workflow Rule Engine": "Squire's glossary draft (not yet final): ADR-0020 title: "Adopt a Workflow Rule Engine for PlanviewOne, Riding Over ADR-0019's Business Rule Engine.""
- "search excerpt": "a piece of text shown only in search results, not the full page opened (the draft calls it "search text") (draft)"
- "Write Back - Policy": "Not stated in the sources"

Source words that settle it (glossary draft):
- Row 6 Roadmap: `The durable sequence: the intended progression of capabilities that carries the POC and MVP toward the longer-term vision.` exact.
- Row 71 BRE: `"Evaluates rules, returns approve or reject. Same engine, different rule sets": mutation rules in the Governed Mutator, customer policies in Policy Governance.` exact.
- Row 87 WRE: `ADR-0020 title: "Adopt a Workflow Rule Engine for PlanviewOne, Riding Over ADR-0019's Business Rule Engine."` exact (the deck uses the first sentence only, as the receipt asked).
- "search excerpt": draft header lines say `"yes (search text)" = the passage was shown to me only as Glean search text, not as a full page open` and `Seen as Glean search text only: ... the TechnicalRoadmap sheet`. The slide's meaning matches.
- "Write Back - Policy": grep of the draft for "Write Back" finds only Part 3 sentence 3, the item list, and no definition. So "Not stated in the sources" is still true.

Verdict: GONE. The picture shows roadmap, Business Rule Engine and Workflow Rule Engine with the draft's words.

Small point on "roadmap" (inferred): the draft row 6 is the glossary's meaning of the word; the g7 items come from a spreadsheet called TechnicalRoadmap. The slide labels it as "Squire's glossary draft", which is what the receipt asked for. No fix needed.

---

## NON-BLOCKING items

### NB1. g5 Runtime label (receipt: "added gap vs the linked file")
Receipt: `The page the slide links labels Runtime "back end" ... Non-blocking: add "(back end)" to Runtime, or note "no label shown on the catch-up page"`. Slide: s2-27.

Deck words today: "Squire's team-change watch covers five KITT code folders (repositories), supplied by you on 2026-11-04: ps-p0/Planview.Framework (back end), ps-p0/Planview.Capabilities (back end), ps-p0/policy-playground (front end), ps-p0/Planview.Runtime (no label shown), pv-platforma/dovetail projects/PI (front end). (summary)" Links on that point: kitt-repos.json and sources-from-jackson.md.

Source words: kitt-repos.json: `"repo": "ps-p0/Planview.Runtime", ... "lane": "back end"`. The catch-up page, point 12: `ps-p0/Planview.Runtime, pv-platforma/dovetail projects/PI (front end).` (no label on Runtime). sources-from-jackson.md lists Runtime with no label (`ps-p0/Planview.Runtime (branch fix/postgres-clustering-cleanup-query)`).

Verdict: CHANGED BUT NOT FIXED. What is still wrong: the slide says Runtime has "no label shown" but does not say where. The first file linked on that very point (kitt-repos.json) does show a label ("back end") for Runtime. The receipt's second fix option was to say the label is missing on the catch-up page; the slide dropped that place name, so a reader who opens kitt-repos.json finds a label the slide says is not shown. Fix: "(no label on the catch-up page; kitt-repos.json says back end)" or simply "(back end)".

### NB2. g5 "dovetail" term said "Not stated in the sources"
Receipt: `g5 term line back end, front end, ps-p0, pv-platforma, dovetail, projects/PI -> Not stated in the sources ... Non-blocking: split "dovetail" out with the draft's words and add the draft to g5 sources`. Slide: s2-27.

Deck words today: term "dovetail": "Squire's glossary draft (not yet final): "A front end component integration infrastructure. It allows applications, written in React using Typescript, to be quickly and easily embedded into other Planview applications."" The remaining line reads "back end, front end, ps-p0, pv-platforma, projects/PI" -> "Not stated in the sources". The Sources list on the slide now includes "Squire's glossary and scope draft" (also seen in the picture).

Source words: draft row 88: `"A front end component integration infrastructure. It allows applications, written in React using Typescript, to be quickly and easily embedded into other Planview applications."` exact.

Verdict: GONE.

### NB3. g6 point 1 has no plain line (receipt: "missing")
Receipt: `The quote has "fact (mutation) store" and "policy functionality" and has no plain line ... Non-blocking: add "In everyday words: his team is building the Fact Store and policy features. (summary)"`. Slide: s2-28.

Deck words today: point "Ryan Niemeyer's own words": "His Slack message about KITT. (summary)", quote "Our team (KITT) is building the fact (mutation) store and policy functionality.", by "Ryan Niemeyer, 2026-10-30". No "In everyday words" line on this point (picture confirms). Only point 2 has one. The trace row 95 for this point says "(plain line removed to fit)", so someone removed it on purpose. The Words panel does define "Fact Store" and "policy".

Verdict: STILL THERE. The receipt's own fix (an "In everyday words" line) is not applied. Whether the Words panel is enough is a judgment call for the person who owns the rule in parts/CHECKER_BRIEF.md (I did not re-read it this turn).

### NB4. g6 point 2 "pending sign-off" wording (receipt: "same meaning, with one source gap")
Receipt: `draft line 177 does not say "pending sign-off" ... Non-blocking: say "pending, per the research notes: the draft says a check is still open before it goes to you as final"`. Slide: s2-28.

Deck words today: "Squire's draft has a longer sentence citing that message. The notes say it is pending your sign-off; the draft says a check is open before it goes to you as final; one line says "Approved short description". (summary)"

Source words: draft caveat paragraph: `Fix still open: open the spreadsheet in SharePoint before this goes to Jackson as final.` 1-squire.md: `Note: that draft is marked as pending Jackson's final sign-off at :177`. The deck now attributes "pending your sign-off" to "the notes" and the "check is open" to the draft, which is what the receipt asked. "Approved short description" appears in 1-squire.md (`Approved short description: building ...`) and not in the draft (case-insensitive grep for "approved" in the draft: no match), and the slide says "one line says", which is accurate.

Verdict: GONE.

### NB5. g6 point 3: config.local.json not linked (receipt)
Receipt: `the HTML links only the draft file, so config.local.json is not linked; adding its link would help the reader`. Slide: s2-28.

Deck words today: "A 10-29 description you approved is in config.local.json; its text is not quoted. (summary)". Sources list in the picture and file: "Squire's glossary and scope draft", "Slack #p1-pd-pm-all, 2026-10-30", "Fact Store page (ADR-0021)", "Squire's settings file (config.local.json)". config.local.json `kitt_focus._about`: `approved by Andre on 2026-10-29`.

Verdict: GONE.

### NB6. g6 plain line drops "(UI to API to backend)" and leaves "end to end" unexplained (round 2 N4, "PARTLY"; also Check 3 row "end to end")
Receipt: `Non-blocking: write "end to end (from the screen to the back end)"`. Slide: s2-28.

Deck words today: "In everyday words: building the Fact Store and policy features, pushing for something end to end that can clear a path for others. (summary)". The Words panel lists "UI, API, backend" under "Not stated in the sources".

Verdict: STILL THERE. Unchanged from the receipt. (The quote just above the plain line still holds "(UI to API to backend)", so the meaning is reachable, but the plain line itself is as the receipt left it.)

### NB7. PVDS on g2 contradicts the draft (receipt's last "Not done" line)
Receipt: `the PVDS definition at draft row 91 ... contradicts g2's ("UX mocks, custom components, PVDS", "Not stated in the sources"): someone should check g2.` Slide: s2-24.

Deck words today: term "PVDS": "Squire's glossary draft (not yet final): "Planview Design System: "PVDS is Planview's forward-looking design system, shared across products."""; the "Not stated" line now lists "decisions, action items, transcript notes, glossary, wiki, Platform Foundations, GitHub, system architecture, backend-heavy engineers, UX mocks, custom components" without PVDS. Sources on s2-24 include the draft (L_DRAFT in section_g.py g2 sources).

Source words: draft row 91: `Planview Design System: "PVDS is Planview's forward-looking design system, shared across products."` exact.

Verdict: GONE. I did not re-read the other g2 words for other problems (out of the receipt's list; see "Not done").

### Round 2 items the receipt marked fixed or accepted (regression check only)
- N1 policy/Decision (s2-28): deck words match draft rows 41 and 40 exactly. Still fixed.
- N2 "two have a stated limit": same words on s2-28. Still fixed.
- N3 "citing that message": same on s2-28. Still fixed.
- N6 g7 three points split one sentence: unchanged, receipt accepted it.
- R1-7 Fact Store/ADR-0021: s2-28 term now reads "the one write-and-record system for platform data" (ADR-0021); 5-docs.md has the same words; ADR-0021 link is in Sources. The 'Renamed from "mutation store"' words the receipt saw before were dropped from the deck's term; that rename is now carried on s2-29 instead. Not a problem.
- R1-9 team-change watch: s2-27 sentence and term present. Still fixed.
- R1-11 sign-off listed: s2-28 lists "sign-off" under "Not stated in the sources". Still fixed.

---

## NEW problems seen on these slides

NEW-1 (s2-29, cosmetic, visible in the picture): in the "Facts Mutation Store" term the nested quote marks pile up: `say "Mutation Store" / "Facts Mutation Store""`. A stray extra closing quote mark follows "Facts Mutation Store" in the line (the line also has `"Mutation Store"` inside an outer quote). Reader sees `"Facts Mutation Store""`. Fix: drop the inner quote marks or use single quotes inside.

NEW-2 (s2-27, same class as the receipt's blocking B2, inferred): the line "back end, front end, ps-p0, pv-platforma, projects/PI" -> "Not stated in the sources" lists "ps-p0". The glossary draft row 1 says `PS-P0 | Product Strategy Phase 0. G2: the name for this initiative and team.` Whether the GitHub organization "ps-p0" is that same thing the draft's PS-P0 is not stated in what I read (inferred: probably the same name, but no file I opened says so). So I cannot call "Not stated" false; I can only say the draft defines a PS-P0 that is not mentioned. Fix: ask the person who knows (the draft's author), or check whether any source ties the repo organization to the PS-P0 name before editing the line.

---

## Not done
- g1-g4 (s2-23 to s2-26) were not re-read; the receipt did not re-read them line by line either and its scope was g5-g7. Only s2-24's PVDS term was checked.
- I did not re-read parts/CHECKER_BRIEF.md or BRIEF.md this turn, so NB3 (the "a quote with a technical word gets a plain line" rule) rests on the receipt's quote of that rule, not on my own read of the brief.
- I did not open the ADR-0021 or the TechnicalRoadmap pages themselves (no web access allowed in this task); the source for both is the draft and 5-docs.md, which both say they saw them only as search text.
- I did not run build.py or check_part.py (forbidden), so I do not know whether check_part.py still reports "0 problems" for section g.
- Pictures were opened for s2-27, s2-28, s2-29 only (the three slides the receipt's blocking and most non-blocking items name). s2-24's picture was not opened; its deck words were read from the deck file.
