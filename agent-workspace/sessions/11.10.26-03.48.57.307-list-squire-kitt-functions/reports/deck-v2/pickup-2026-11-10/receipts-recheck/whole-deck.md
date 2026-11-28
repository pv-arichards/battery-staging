Blocking: 0 still there, 4 gone, 0 changed but not fixed, 0 cannot tell. Non-blocking: 14 still there, 9 gone, 2 changed but not fixed, 0 cannot tell.

# Recheck of the two FAIL receipts against the deck as it stands today

Deck = D = /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions/reports/deck-v2/kitt-catch-up-slides.html (78 slides, ids s0-1 ... s3-18).
Source page = P = .../reports/kitt-catch-up.html.
Receipt 1 = check-kitt-deck-v2-final-2026-11-10.md. Receipt 2 = check-kitt-deck-v2-final-r2-2026-11-10.md.
Method: dumped the text of every slide of D (all 78) and of P, then searched both by exact words; opened the pictures of s2-9, s2-15, s2-17, s1-6, s2-25, s1-10, s2-14, s1-16, s1-20, s2-5 (the text in the pictures matches the text in the file). I did not run build.py or any test.

Counting note: receipt 1 says "Non-blocking: 17" but lists more rows than that, and three rows repeat the same fault (storage engine three times, Elijah wording twice). Below I list every row once as written (25 non-blocking lines, including the two extra items receipt 2 added), so the counts above are per line, duplicates included. The receipt-2 line "about 17 small wording notes" is really receipt 1's "Non-blocking: 17"; receipt 2 itself holds one blocking item still open plus two small ones (the Squire quote and the "two notes disagree" gloss).

---------------------------------------------------------------------
## A. BLOCKING items

### B1. PlanviewOne explained two opposite ways (receipt 1, Check 2 clash 1 and Check 3 s1-3/s1-10/s3-14) - GONE
Receipt text: "PlanviewOne explained in opposite directions" with s1-3 words `PlanviewOne: the rebuild that Project 2030 is`. Receipt 2: FIXED.
Today, every place PlanviewOne is explained in D (grep of whole deck):
- s0-3 word list: `the product Project 2030 rebuilds ("the PlanviewOne rebuild", catch-up page)`
- s1-3 body: `in Project 2030, the rebuild of PlanviewOne` ; s1-3 word list: `the product Project 2030 rebuilds ("the PlanviewOne rebuild", catch-up page)`
- s1-10 word list: `one of ten "foundation capabilities" teams in Project 2030 (the PlanviewOne rebuild)` (KITT) and `the product Project 2030 rebuilds ("the PlanviewOne rebuild", catch-up page)` (PlanviewOne)
- s1-11, s1-12, s1-13, s1-17: `one of ten "foundation capabilities" teams in Project 2030 (the PlanviewOne rebuild)`
- s3-3, s3-14, s3-18: `the product Project 2030 rebuilds ("the PlanviewOne rebuild", catch-up page)`
- s2-29 (a quoted page title): `Adopt a Workflow Rule Engine for PlanviewOne, Riding Over ADR-0019's Business Rule Engine.`
Source page P: `KITT is one of ten foundation capabilities teams in Project 2030 (the PlanviewOne rebuild)`.
Do they agree? Yes. The old text `the rebuild that Project 2030 is` is no longer on any slide (searched).
Side note (inferred): s0-3 and s3-3 also say "a Confluence page in the PlanviewOne space" / "A Confluence page in PlanviewOne"; the s0-3 link address contains `/spaces/PlanviewOne/`, so "space" there is a Confluence space name, a second use of the word that the word list does not mention. Not a clash.

### B2. Squire explained several ways (Check 2 clash 2; Check 3 s1-20 `Squire is not defined`) - GONE
Receipt 2: FIXED in the deck "with a quote caveat". Today the Squire word-list line is the same on all 14 slides that list it (s1-4, s1-10, s1-12, s1-18, s1-20, s1-24, s1-25, s2-6, s2-23, s3-6, s3-10, s3-12, s3-16, s3-17):
`a notes tool meant to be "One local page" so you miss nothing in your job (its REQUIREMENTS.md)`
Searched whole deck for `Squire is not defined`, `catch-up tool`, `SQ and SD`: no hits.
Other places Squire is described in running text: s2-23 body `Squire's goal was one page so you never miss your job.`; s0-2 `what Squire was meant to tell you`; s1-10 `the settings file where Squire keeps its own team group`. These agree in meaning.
Source: /Users/andre.richardson/squire/REQUIREMENTS.md under "## Goal": `One local page so Andre never misses what is happening in his job` (so the quoted words "One local page" are word for word in a primary file, which clears receipt 2's caveat that the old quote was not verbatim). P line: `Goal: one page so you never miss your job, especially what his team (KITT, inside Portfolio Intelligence / "2030") is doing and planning. SQ/REQUIREMENTS.md`.
"a notes tool" is the deck's own wording (inferred: not in REQUIREMENTS.md or P).

### B3. Mutation Store to Fact Store rename shown as settled on some slides, unsettled on others (Check 2 clash 3; receipt 2 item 3 "NOT FIXED (partly)") - GONE
Receipt 2 named two leftovers: s2-5 text `The team settled on the name "fact store".` with label `Weekly demo and the new name`, and s2-9 label `The name is settled`.
Today:
- s2-5 label: `Weekly demo and the name in Slack`; text: `Josh Bush wrote that the team is calling it the "fact store".`
- s2-9 label: `The name in Slack`; text: `Josh Bush wrote that the team is calling it the "fact store"; the sources also use "mutation store" and "master store", and the Confluence pages read do not state a rename.`
- Searches for `settled on`, `The name is settled`, `new name`, `Renamed from` over the deck: none found (the only "settled" hits are `Which team takes the "Unit of Work" ... is not settled`, `Open, not settled: policy IDs`, `have settled in every capability` and a page title "what is settled", none about the name).
Every place the rename is explained, quoted:
- Word list for "Mutation Store" on s1-3, s1-27, s2-9, s2-14, s3-13, s3-17: `KITT's area name on the org page; Slack: "calling it the fact store"; Confluence does not state a rename`
- s1-19: `a Slack message from Josh Bush says "we" now call it the Fact Store` and `The catch-up page says it was renamed from "mutation store"; the Confluence pages read do not confirm that.`
- s1-20: `A Slack message says "we" now call the Mutation Store the Fact Store.` and `The Confluence pages read do not state that Fact Store is its new name; the Slack message does. The overview slide set quoted here, updated 2026-09-28, does not say whether Fact Store has fully replaced the old name.`
- s2-29: `says the roadmap's name "Facts Mutation Store" has "not caught up" with the team's newer name, "Fact Store"; another research file says only that Fact Store "appears to be" the newer name.`
- s3-13: `A Slack message says the team calls it the Fact Store, while the Org Structure page still says Mutation Store; the catch-up page shows both and notes that the pages read do not state the rename.`
- s3-17: `Glean returned an AI-generated "Team Activity Digest" claiming Slack renamed Mutation Store to Fact Store. Unverified; not used as fact.`
- s1-3 and s2-14 (running text): `KITT builds the Fact Store, which the team also calls the mutation store` / `Ryan told other developers that KITT is building the Fact Store, which the team also calls the mutation store`.
They now agree: all attribute the new name to Slack and say Confluence does not state it.
Source P: `Renamed from mutation store: also, we're calling it the fact store (Josh Bush, 2026-10-22)` (Key terms row); `The Confluence pages read do not state that Fact Store is its new name; the Slack quote above does.`; and under Gaps `Org Structure still lists Mutation Store; the Confluence pages read do not state the rename.` Note P itself also says, in its dated list, `team settled on the name fact store` and `#team-kitt: settled on fact store (earlier mutation store / master store)`; the deck no longer repeats that "settled" wording.
One leftover that is flatter than the rest (not a blocking item, but worth knowing): s1-14 and s2-9 word list for "master store": `an earlier name for the fact store (research note, section 2 (Slack))` states it without "Slack says". It cites the Slack research note.

### B4. Fact Reader / Enrichment word list read as if Enrichment were a door (receipt 1 Check 1 f4a/f4b and Check 3 s2-14/s2-15; receipt 2 item 4) - GONE
Receipt text: `Fact Reader, Enrichment: read and write doors to the Fact Store; Enrichment: beside the Fact Reader in the read flow`.
Today, s2-14 and s2-15 word lists have separate lines:
- `Fact Reader` : `the read door to the Fact Store (catch-up page)`
- `Enrichment` : `Not stated in the sources (where it fits is open)`
Every place Fact Reader and Enrichment are explained (word-list lines):
- Fact Reader: `the read door to the Fact Store (catch-up page)` on s1-16, s1-27, s2-5 (`The Fact Reader is the read door to the Fact Store`), s2-7, s2-14, s2-15; s3-5 and s3-10 (`fact reader`) same words. Fact Reader + Fact Writer together: `the read and write doors to the Fact Store (catch-up page)` on s1-7, s1-15, s2-17; `the read door and write door to the Fact Store` on s3-4; `Fact Writer: the write door to the Fact Store (catch-up page)` on s1-25.
- Enrichment: `Not stated in the sources (where it fits is open)` on s1-7, s1-16, s2-7, s2-14, s2-15, s2-17, s3-4, s3-18; s2-6: `A proposal page title; "enrichment" is not defined`; s3-5: `enrichment / interface / database` -> `Not stated in the sources`.
They agree. Source P: `Fact Reader and Fact Writer are the read door and write door to the Fact Store` and `in the read flow, enrichment sits beside the Fact Reader`.
Receipt 2's side note that "two notes disagree" was the deck's own reading in the word list: that phrase is gone from the word list (now "where it fits is open"). It is still in the body of s1-16 as `Two notes differ.` - see N2.

---------------------------------------------------------------------
## B. NON-BLOCKING items (every row of receipt 1, then the two extra notes from receipt 2)

N1. c7, s1-16 Arrow card "Over-attributed" - STILL THERE
Receipt: `In that transcript KITT said "we have not had any discussions about the fact reader consuming enrichment directly"`.
Today s1-16: `In that transcript KITT said "we have not had any discussions about the fact reader consuming enrichment directly"; Arrow's team understood the Fact Reader would use it.` Unchanged. (Receipt says the source file records the speaker as not certain; P does not carry this quote at all - I found no match in P.)

N2. c7, s1-16 "Two notes differ" - STILL THERE
Receipt: `Two notes differ. The Live doc puts enrichment beside the Fact Reader.`
Today s1-16: `Two notes differ. The Live doc puts enrichment beside the Fact Reader. A research note, drawing on Arrow's Enrichment page (draft v0.4) and a 2026-11-04 transcript, says Enrichment is hosted in the Gateway and Policy Governance hosts.` Unchanged. P (Arrow row) only says `in the read flow, enrichment sits beside the Fact Reader`; it does not say two notes differ.

N3. e4 term vs e5 term, "storage engine" (Check 1) - GONE
Receipt: e5 `storage engine: The part behind the Fact Store that holds the data (change #104 summary)`.
Today every place storage engine is explained: s2-7, s2-21, s3-5, s3-10 each list `storage engine` -> `Not stated in the sources`. `holds the data` appears nowhere (searched). s1-4 uses the words in text with no definition. They agree. P: `PR #104 Add the storage engine for the fact store ... the write path, the reader's server side, per-tenant id blocks and the DynamoDB metadata store`.

N4. f1a, s2-9 "Soft clash" - GONE
Receipt: `The team settled on the name "fact store". Earlier names were "mutation store" and "master store".`
Today s2-9: `Josh Bush wrote that the team is calling it the "fact store"; the sources also use "mutation store" and "master store", and the Confluence pages read do not state a rename.` Prefix asked for is in the same spirit (attributed to Josh Bush / Slack). See B3.

N5. f4a/f4b body text, optional hedge on Josh attribution (s2-15) - STILL THERE (optional)
Today s2-15: `Josh Bush said "I don't think that we need enrichment from you at the moment." The notes also record that policies are only evaluated on a 24-hour cadence (speaker not named).` No hedge on Josh; the "(speaker not named)" is only on the 24-hour line, as before. `the 2026-11-04 Factreader contract discussion is that meeting (per the Teams notes)` is still present.

N6. Frame s0-3 "Where to start" footer (Check 1) - CHANGED BUT NOT FIXED
Receipt: footer lists "section 9" though nothing from section 9 is used; lists ADR-0021 twice.
Today s0-3 Sources list: `Org Structure page`, `ADR-0021, the Fact Store design page`, `Governance in PI page`, `The KITT catch-up page (section 9 and section 8)`. ADR-0021 now appears once (fixed). "section 9" is still listed (still wrong, because the three slide points all come from section 8: body `Section 8 of the catch-up lists 11 points to read first. These are its first three`).

N7. Frame s2-30 Elijah wording (Check 1 "Frame s1-27 / s2-30 / s3-18"; Check 2 #10 repeats it) - STILL THERE
Today s2-30: `On 2026-10-28 Elijah said he did not remember 3 or 4 being part of the story; Bhavin: stretch goals.`
Other slides: s2-6 `Elijah disputed that checks 3 and 4 were ever in Slice 1.`; s2-11 `Elijah Manor disputed that 3 and 4 were ever in Slice 1.`; s3-8 `Elijah disputed that checks 3 and 4 were ever in Slice 1`. So the same event is still worded two ways. Source P (three places): `Elijah disputed that checks 3 and 4 were ever in Slice 1`; P has no "did not remember". (s1-27 and s3-18 do not mention it.)

N8. b3, s1-7 (Check 1) - STILL THERE
Today s1-7: `a related proposal describes extra work at save time` and `Status PROPOSED, with ten open questions, all with owner "TBD".` Neither nit changed ("extra work" is the deck's retelling; P says `at commit time, the Fact Store runs each capability's small package`). The other "ten open questions" is still on s1-14, s3-6, s3-18: `"Fact Store - what is settled, and ten open questions"` (Eric Totte's page); no "(a different page from Eric's)" note was added on s1-7.

N9. e2, s2-4 plain line unattributed (Check 1) - GONE
Today s2-4: `In everyday words: Bhavin's post says Slice 1 has two policies, "initiative with no outcome" and "outcome with no initiatives".` (attributed to Bhavin's post, as asked).

N10. Check 2 #4 "Jackson" vs "you" for the same person - STILL THERE
Today: s1-18 `Elijah said a team is coming to take it. On 2026-10-22 Jackson said he does not know which team that is.`; s3-12 `Elijah said a team is coming to take the Unit of Work. You answered the next day that you did not know which one.`
s1-13 `Ryan B is also called "my senior" by Jackson.` vs s3-16 `No to-dos from your senior (Ryan B) were found.`
s1-10 `Jackson's own list` vs s2-23 `Your first message`; s3-7 `Jackson's own list and the Org Structure page name different people` (Part 3 also mixes forms: s3-7 "Jackson", s3-12 "You").
Deck title s0-1: `Your team, KITT`. Not unified.

N11. Check 2 #5 pages "left unread" - GONE
Today s3-17: `Left unread: ADR-0019, ADR-0020, ADR-0002, ADR-0033, ADR-0034, Ledger SDK/LLD, Enrichment HLD/LLD, and others (later notes say ADR-0019, ADR-0020, ADR-0002 and the Enrichment HLD were read).`; s3-18: `Later notes: ADR-0019, ADR-0020, ADR-0002 and the Enrichment HLD were read.` Both now carry the correction.

N12. Check 2 #6 Slice 1 policy count - STILL THERE (receipt called it "Consistent, minor")
Today s1-4: `The pages disagree on whether Slice 1 has one policy or two; Part 3 shows both sides.` s2-11: `How many policy checks belong in Slice 1: one, two or four.` s3-8: `How many policies Slice 1 has: one, or two (with four checks listed later)`. s1-4 still leaves out the four-check list.

N13. Check 2 #7 "merged" never explained - STILL THERE
Today `merged` -> `Not stated in the sources` on s1-4, s2-8 (`merged, cards, KITT event contract`), s2-7 and s2-21 (inside longer lists), s3-5, s3-10. "PR" is explained as `a pull request, a proposed code change` (s1-27, s2-6, s2-8, s2-22, s2-30, s3-10, s3-11). Receipt's fix was conditional ("only if sourced"), so this is unchanged by choice (inferred).

N14. Check 2 #9 "storage engine" defined on e5 only - GONE (same as N3).

N15. Check 2 #10 "How Elijah's 10-28 statement is worded" - STILL THERE (same as N7).

N16. Check 3 s2-12 POC "Possible wrong sense" - CHANGED BUT NOT FIXED
Receipt: `POC: "proof of life": a working test of the whole design through a single workflow`; fix: "short for proof of life or proof of concept (draft); what Elijah meant here is not stated".
Today s2-12 word list: `POC` -> `Squire's glossary draft says "proof of life" (draft); your answer: "probably proof of concept"`. Body: `on 2026-10-22 he wrote that the earlier POC was from before "our meeting yesterday"`. Now both senses appear, but the slide still does not say that what Elijah meant here is not stated. Also: the quote `your answer: "probably proof of concept"` - I could not find it in P, in the folder /Users/andre.richardson/squire, or in the deck's other source files (it exists only in D and build.py in the deck folder). Source of that quote: CANNOT TELL from files. Fix: say where it came from (message or file) or drop it. The draft's row is `POC / Proof of Concept | "Proof of life." A functional test of the end-to-end architecture through a single workflow ...` (squire-dashboard/sq-private/notes/2026-11-04-glossary-and-scope-draft.md, row 5). s2-29 also uses `carries the POC and MVP toward the longer-term vision`.

N17. Check 3 policy evaluation sense shift (s2-9, s2-10, s3-9) - STILL THERE
Today identical on all three: `Policy Governance's Policy Eval part turns policy facts into checks that can be run, and runs them (draft)`. s2-10 uses it for the act (`running policy evaluation every 24 hours`, quote `policy evaluation - just run 24 hours instead of eventing initiating schedule`); s3-9 uses it as a page title (`C2 - Policy Evaluation - Bhavin Patel DONE`). No clarifying line added.

N18. Check 3 s2-7 storage engine "holds the data" - GONE (same as N3). s2-7 now: `storage engine` -> `Not stated in the sources`.

N19. Check 3 s2-10 stray term `repo` - STILL THERE
Today s2-10 word list still has `repo` -> `a shared code folder (the page marks this wording as its own)`; the slide text has no word "repo" (searched title, cards and quotes).

N20. Check 4 s2-9, s2-15 numbered cards cramped - STILL THERE (numerals); the second half is out of date
Pictures today: the numerals "1 2 3" still sit on the top edge of each card, touching the top of the card just above the date heading (s2-9 and s2-15). The receipt's second half (card bottoms about 9px above a "Words on this slide" block) no longer applies as written: the words block is now a panel at the right of the slide, not under the cards, and card bottoms end well above the footer.

N21. Check 4 s2-17 four-column "Tight" - GONE (as described)
Picture today: four cards, no numerals; card bottoms are at different heights but nothing touches the footer, and the words are in the right-hand panel, so "second card's bottom about 10px above the terms line" is no longer true.

N22. Check 4 s1-6, s2-25 unbalanced - STILL THERE
Pictures today: on both, the left card is short and a large empty area sits under it, while the right column runs down to near the bottom.

N23. Check 4 s1-10 gap - STILL THERE (receipt said "None needed")
Picture today: large empty band under the "axis of disagreement" box. Receipt said fine, not broken.

N24. Receipt 2 item 2 caveat: Squire quote not word for word - GONE
See B2: words in quotes are now `"One local page"`, a fragment found in /Users/andre.richardson/squire/REQUIREMENTS.md.

N25. Receipt 2 CANON note: Enrichment "two notes disagree" is the deck's reading - GONE (in the word list)
See B4: word list now `Not stated in the sources (where it fits is open)`. (The same idea survives in the body of s1-16, counted in N2.)

---------------------------------------------------------------------
## C. Rows the receipts marked OK or n/a - rechecked for still being true
All still present today, wording unchanged unless noted:
- c7 other sentences (s1-16): Matrix, Cerebro, `Elijah's 2026-11-04 Slack message, which does not name Arrow`, `draft v0.4`, `two research files disagree on whether the Ledger HLD page was read later`. The exact "Real text" string with "yes," is not on s1-16 now (s2-14 has `this is the first time we have shown the fact store to any other team` without "yes,"; P has it without "yes," too).
- d2 (s1-20): `The overview slide set quoted here, updated 2026-09-28, does not say whether Fact Store has fully replaced the old name.` present.
- d6 (s1-24): `The rulebook a Decision is checked against` present.
- d7 (s1-25): `gives meanings to eight of them: seven on the next slide, the Consistency Orchestrator on this slide`, `distributed cache`, `holds a query until` present.
- e4 (s2-6): `Elijah disputed that checks 3 and 4 were ever in Slice 1.` present.
- e5/e6 (s2-7): `a summary names Arrow and Enrichment, but the Slack message does not` present (s2-14 has the matching `a later check did not find that in the message, so it is unverified`).
- f5a/f5b (s2-17; s2-16 does not hold it): `A later check found the five replies were about policy retention, not InScope.` present on s2-17.
- Check 2 #8 (Fact Store wording, dates): the Fact Store word-list line `"the one write-and-record system for platform data" (ADR-0021)` is the same wherever it appears; running text still varies in strength (s1-3 `the one place where information is saved and kept`, s1-19 `The one place that both saves and records the platform's data`, s3-3 `the one place that holds the true copy of the facts`) but not in meaning (inferred). Dates for the rename (2026-10-22), Ryan quote (2026-10-30), merges (2026-11-06, 2026-11-09), Org page (2026-11-10) agree on every slide I searched.
- Check 4 OK slides (s2-11, s2-3, s1-4, s1-16, s0-1): I opened s1-16 only; it shows no overlap or cut-off text.

---------------------------------------------------------------------
## D. Not done
- Opened pictures for only these slides: s2-9, s2-15, s2-17, s1-6, s2-25, s1-10, s2-14, s1-16, s1-20, s2-5. The other slides the receipts name (s0-3, s1-3, s1-4, s1-7, s2-4, s2-6, s2-7, s2-12, s2-30, s3-3, s3-9, s3-12, s3-13, s3-14, s3-17, s3-18, and the Check 4 OK slides s0-1, s1-4, s2-3, s2-11) were checked from the slide text in the HTML file only, not from their pictures. Reason: the findings on them are about words, and the pictures show the same words (confirmed on the ten I opened). The word panel on each slide scrolls, so pictures show only the top of it.
- Did not check the 3440x1440 pictures (not asked).
- Did not look for the origin of the quote `your answer: "probably proof of concept"` beyond P, /Users/andre.richardson/squire and the deck folder (see N16).
- Did not rebuild the deck or run any test (not allowed). I also did not check that the deck file matches build.py output, so "today" means the HTML file as it stands.
- The unrelated text of slides not named in the receipts was not audited.
- Temporary text dumps were written to the scratchpad folder only (outside the project), for searching; no other file was created.
