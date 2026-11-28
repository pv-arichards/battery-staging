# Receipt: facts audit of content/path-ahead.json
Auditor: 28d-sonnet-audit-content-path-ahead (independent; content not edited)
Content: pv-arichards/battery-harness/pv-kitt/meeting-prep-2026-10-22/content/path-ahead.json (builder 22d)

## VERDICT: FAIL
17 of 31 units need a text change (16 OVERSTATED, 1 WRONG); plus 2 code-in-text violations. 14 SUPPORTED. 0 STATUS-MISMATCH.

## Counts
Units audited: 31 = lesson headline + 4 points, split.before 6, split.now 6, next_steps 5, open 6, conflicts 2, scope_key 1.
| Verdict | Count |
|---|---|
| SUPPORTED | 14 |
| OVERSTATED | 16 |
| WRONG | 1 |
| STATUS-MISMATCH | 0 |

## Scripted checks (run this turn)
- Words: lesson (headline + points) 104 (limit 150) PASS. Visible (lesson + all item text) 712 (limit 1,200) PASS; with conflict text 812 PASS.
- Every fact_id exists with verify ok: PASS. Every item status equals labels-final for all its facts: PASS (0 mismatches).
- Dates: all 6 "before" items cite facts dated Sep 28 to Oct 7 (earlier than Oct 15): PASS. All 6 "now" items cite facts dated Oct 16 to Oct 22: PASS.
- next_steps owner named in source: 4 of 5 PASS. FB-047 FAIL: the quote is passive ("all the teams will get a skill"); no deliverer is named, Jordi Boehme only said it.
- Unit of Work conflict (FA-142, FA-164, FA-151): attributed per speaker, not resolved: PASS. Framing issue below (row C1).
- No ids or codes in any text: FAIL. Found: "NEW-1" (scope_key "Policy slice"), "Q03" (open[3] text), "FA-141" (open[3] detail).

## Non-SUPPORTED units (replacement text is what the quote supports)
| # | Unit | Verdict | Problem (quote evidence) | Replacement |
|---|---|---|---|---|
| 1 | lesson.headline | OVERSTATED | "disputed": no quote shows anyone disputing. FA-142 says a team is coming; FA-164 says "We lost UoW responsibility"; FA-151 answers blocking only. | Slice one is kept small; Slack says another team is taking the Unit of Work. |
| 2 | lesson.points[0] | WRONG | "mostly Bhavin's" appears in no quote. 'kept aside for now' is an altered quote; FE-011 says "we keep that aside for now". | Oct 5, Bhavin: slice one leaves out the full authorizing form, AI and document policy creation, 'we keep that aside for now'; it is one policy, checked, with the result shown. |
| 3 | lesson.points[1] | OVERSTATED | "Josh wrote KITT lost it": FA-164 says "We lost UoW responsibility", no KITT. Handle-to-first-name also unproven (see X1). | Oct 21, #team-kitt: elijah wrote 'A team is coming over to take the Unit of Work'; jbush wrote 'We lost UoW responsibility'. elijah asked 'does that block us?' and etotte wrote 'i dont think so (blocking)'. Not resolved. |
| 4 | lesson.points[2] | OVERSTATED | FC-192 begins "I've heard the idea of, you know, initially we're just going to run it once a day". Dropped "I've heard the idea of"; "slice one's check" is not said (Elijah: "for a policy"; Bhavin then says different intervals are "Not in slice one"). | Oct 21, Elijah: 'I've heard the idea of ... initially we're just going to run it once a day', started by hand 'because there's really no events coming in'. |
| 5 | lesson.points[3] | OVERSTATED | "Planview-wide" and "the app": Doug said "it" (refers to Ensemble/Planviewone Me only by nearby sentences); the 10-22 demo audience is not stated. | At the Oct 22 PI weekly demo, Doug Neiner said 'we're looking to move it' to 'more of an application host'. |
| 6 | before[2] FE-091 | OVERSTATED | Sentence "Later, on Oct 21, a Slack message says part of it is going to someone else" has no fact id; source is FA-141 (slacroix, 'Part of mutation store* is going to someone else'). | Add FA-141 to fact_ids, or cut the sentence. |
| 7 | before[4] FE-213 | OVERSTATED | Quote: "so I think as we iterate through ... we're able to invalidate hypotheses, and we've landed on a solution that we can build this MVP system out of". "I think" dropped. | Oct 7, Alex Little: 'I think as we iterate through and continue to work with real data ... we've landed on a solution that we can build this MVP system out of'. |
| 8 | before[5] FD-452 | OVERSTATED | Subject "Portfolio Intelligence" is supplied; quote is "It's going to be built initially on top of these three estates..." and "It" follows a sentence about the platform/architecture. | Sep 28, Aaron Luther, describing the architecture: 'It's going to be built initially on top of these three estates, adaptive work, Portfolios, and Data Fabric.' |
| 9 | now[0] FC-192 | OVERSTATED | Same dropped "I've heard the idea of". Detail quote 'every 24 hour' is cut where Bhavin continues "or user can also do the on-demand" (Oct 22 L0029). | Oct 21, Elijah: 'I've heard the idea of, you know, initially we're just going to run it once a day, because there's really no events coming in, so we have to manually sort of kick it off'. Detail: Oct 22, Bhavin: 'we are evaluating the policy in a slice one, every 24 hour, or user can also do the on-demand'. |
| 10 | now[4] FB-033/034 | OVERSTATED | Quotes are exact but Doug also says the goals are why "we're even considering doing this" (L0060); hedge dropped. "the app" not in quote. | Oct 22 demo, Doug Neiner: 'we're looking to move it' to 'more of an application host that can support any number of features'; 'we're going to remove Ensemble, Planviewone, and PI from the dovetail mono repo', as goals of why 'we're even considering doing this'. |
| 11 | next[0] FB-047 | OVERSTATED | No owner named: "all the teams will get a skill" is passive. | Keep text; owner: "not named in the quote (Jordi Boehme said it)". |
| 12 | next[2] FC-121 | OVERSTATED | Quote begins "If that proves inaccurate, then sorry ahead of time, but we will be working with the catapult team ..."; conditional dropped. | Oct 21, Wendy Willard: 'If that proves inaccurate, then sorry ahead of time, but we will be working with the catapult team to build shareable components for anything that doesn't exist in PV DS today'. |
| 13 | next[3] FC-284 | OVERSTATED | Quote: "she can pull together, we'll do like a future vision section ..." ("she" = Kaitlin by the prior line); "can" hedge and who dropped; owner shown only as Wendy. | Oct 21, Wendy Willard, of Kaitlin: 'she can pull together, we'll do like a future vision section that shouldn't be considered, you know, ready for Dev'. Owner: Kaitlin Noonan ('she can pull together'); Wendy said 'we'll do'. |
| 14 | next[4] FC-288 | OVERSTATED | Quote: "this is what I'll swap in for those other ones that we can have it more targeted for slice one"; "will be" turns "we can have" into a certainty. | Oct 21, Kaitlin Noonan: 'this is what I'll swap in for those other ones that we can have it more targeted for slice one'. |
| 15 | open[0] FA-148/151 | OVERSTATED | "Eric answered": FA-151 (09:38) is not marked as a reply to FA-148 (09:37) in the source line; adjacency only. | Oct 21, elijah wrote 'if another team does unit of work does that block us?'; a minute later etotte wrote 'i dont think so (blocking)'. |
| 16 | conflicts[0] | OVERSTATED (framing) | Side B quotes do not speak to who owns the Unit of Work, so "Who owns ... going forward" with sides A/B reads as a disagreement the quotes do not show. Attribution is correct, nothing resolved. | Topic: "Unit of Work: what each Slack message on Oct 21 says". Keep both sides' text as is (names per X1). |
| 17 | scope_key["Planview"] and ["Policy slice"] | OVERSTATED + CODE | "company-wide meeting": only the Oct 7 meeting says "broader to the company"; Sep 28, Oct 16 page, Oct 22 demo do not. "(see NEW-1)" is a code. | Planview: "said in a Portfolio Intelligence meeting, demo, or page". Policy slice: "said in a policy-slice meeting; no source says whether this is KITT's work". |

## Rule violation on an otherwise SUPPORTED unit
| Unit | Problem | Replacement |
|---|---|---|
| open[3] FA-192 | Text ends "(Q03)"; detail contains "FA-141". Facts themselves hold (FA-192 is in the same Slack thread as FA-141, thread_ts 1792588010.345). | Text: "...'not sure where that stops'. Our docs do not say where it stops." Detail: "The 'Part of mutation store*' message is shown under conflicts." |

## Cross-cutting note X1 (names)
Slack handles etotte and jbush are written "Eric" and "Josh" (lesson, now[3], open[0], conflicts[0]). No source read states that handle = person (questions-for-superiors Q14/Q-PEOPLE say roles are not stated). Use the handle, or add "(Slack name)" at first use. Not counted as separate rows.

## SUPPORTED (quote read; context read for meeting quotes)
before: FE-011/066 (gloss "policy-writing form" fits Oct 5 L0084 context), FE-028, FE-145 (room label "Room - Pollock - ATX" shown as a room, correct). now: FC-174/211, FF-156, FA-142/164, FB-047. next: FC-016/017. open: FA-153, FA-040, FC-216, FE-055. conflicts[1] (Oct 5 vs Oct 21 mutation store, two different speakers, both quoted).

## Limits
- Slack quotes checked against facts.json one-line quotes only; thread context outside W was not read. Reply links (FA-151 to FA-148) are unverified.
- Negative claims ("Our docs do not say", "No later source found") not re-searched.
- Detail quotes without fact ids checked against transcripts: 'Eventually, it'll also just automatically run when the events come in' (Oct 21 L0110), 'There's not going to be a huge refactor' (Oct 22 L0064), 'it will look very much the same' (L0065): present and correct. 'is not the long-term goal' (Oct 5 L0152) present.
- FA-156 (elijah, 09:52, "it's a bit of a mess" about UoW in several channels) is not used; not an error.
