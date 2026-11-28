# 3. Teams meetings: team KITT, 2026-10-11 to 2026-11-10

Method: Glean search (meeting transcripts and Teams meeting chats) plus the Outlook calendar tool. Each transcript below was opened and read in full through Glean read_document. Dates are as shown in the calendar (UTC). All quotes are copied from the transcript text. Items marked "(summary)" are my plain-words summary, not a quote.

## Meetings with a transcript I read in full

### 2026-10-21, "Policy Mgmt. – UI Walkthrough with Design Team" (Bhavin Patel, design team, KITT devs)
- (summary) Design showed the policy screens for the first slice: one policy grid, a side panel, an evaluation tab, new-version flow, run-evaluation flow, and a create-policy screen. Design said most of it is beyond the first slice.
- Quote: "as soon as the evaluation result displays, slice one stop" (Bhavin Patel, on where slice one ends). Elijah Manor: "Right, because it's hard-coded, there's no way to create a new one."
- Decision (stated): new versions, notify-when-complete, and create-policy are past slice one. Bhavin: "No, this is not in the slice one." A version is made when the condition changes, not the name. Quote: "The one policy can have only one version at a time active."
- Open point (stated): policy IDs shown as prefixed text. Darren Martin: "we're going to start as a number." Josh Bush argued for prefixes so a pasted ID shows what it is. Elijah Manor: "I think we could probably move on. We could figure that out." Not settled.
- Shawn Lacroix on future rules: "we can't use an LLM here because it has to be repeatable, deterministic every time." Action items (stated): design to build a slice-one-only version plus a "future vision" section; Bhavin to try another policy example against a generic results grid; "Last synced" button to be removed.
- Link: https://graph.microsoft.com/v1.0/users/ab8fe3e0-011d-42fb-8e82-d6a8f09bcac1/onlineMeetings/MSphYjhmZTNlMC0wMTFkLTQyZmItOGU4Mi1kNmE4ZjA5YmNhYzEqMCoqMTk6bWVldGluZ19ZV0V3TmpOaE16VXRPVGN6T0MwMFpEQXdMV0UwWmpVdFl6bGtZMlZtTkRsbE16bGhAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWVdFd05qTmhNelV0T1Rjek9DMDBaREF3TFdFMFpqVXRZemxrWTJWbU5EbGxNemxoQHRocmVhZC52MqEw2TxmNWM0M2U1NS03YjlmLTQxZjYtOTVkYy1hNjM1NzdhNjMwZjMtMTc5MjU5MzIwNC1UcmFuc2NyaXB0VjLA/content

### 2026-10-21, "Weekly - PM & KITT Dev Team" (organizer Bhavin Patel; attendees per calendar: Bhavin, Darren, Eric, Josh, both Ryans, Shawn, Elijah, Stuart Will, Alex Glabman, Andre)
- (summary) Slice-one scope: the PM wiki mentions two rules (initiative with no outcome, and outcome with no initiative). The team agreed to treat slice one as one outcome-alignment policy for now.
- Quote: "But that is out of scope for slice one." (Shawn Lacroix, on outcomes with no initiative). Bhavin Patel: "just consider there is only one policy." Elijah Manor: "Right on that architecture side, we only wanted one way, not both ways".
- Action item (stated): Bhavin to check with Erik Peterson about the other direction. Shawn warned that fixed grid headers would make a second rule harder to add.
- (summary) Demo plan for the next morning's PI weekly demo: Ryan Baumgardner showed the policy screens (editable policy, versions, evaluation results, filters) built from the PM design components; Eric Totte had made a single-file HTML copy using local storage so Bhavin could record it himself. Quote: "And this code is in our temporary repo that once we have somewhere to put this, we'll put this." (Shawn Lacroix). Josh Bush on pacing: "You show this and then you show the real thing later and then you've shown progress."
- Decision (stated): show what exists now; Bhavin records it and talks over it. Bhavin will arrange a second, more detailed UI round after design finishes work for other teams (past slice one).
- Link: https://graph.microsoft.com/v1.0/users/ab8fe3e0-011d-42fb-8e82-d6a8f09bcac1/onlineMeetings/MSphYjhmZTNlMC0wMTFkLTQyZmItOGU4Mi1kNmE4ZjA5YmNhYzEqMCoqMTk6bWVldGluZ19PREV3TWpGalpqRXRNMk0yWkMwME16WTBMV0V4TVRBdE9HSmpNbUU0TlRJelkyTmpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfT0RFd01qRmpaakV0TTJNMlpDMDBNelkwTFdFeE1UQXRPR0pqTW1FNE5USXpZMk5qQHRocmVhZC52MqEw2TxmNzZhZDQzMi1iNjRjLTQyYWEtOGJhMi0yZDNhNGM4MGEyMjQtMTc5MjU5NjY3OC1UcmFuc2NyaXB0VjLA/content

### 2026-10-22, "Portfolio Intelligence (2030) Weekly Demo" (whole PI group; Bhavin presented the KITT policy work; 142 listed participants including all seven KITT people and Andre)
- (summary) Bhavin showed the policy screens built by the KITT dev team: one predefined "outcome alignment" policy, evaluated every 24 hours or on demand, with a version tab and filters.
- Quote: "So at this point, policy reads only data and it doesn't change anything in the source system." (Bhavin Patel). Quote: "just a big thanks to Kit Dev team and the UI team to make this happen that quickly."
- (summary) Other items in the same meeting that touch KITT's world but were presented by other teams: UI shell move out of the dovetail repo (Doug Neiner); Scotty AI orchestration intro (Jordi Boehme); how to run Planview.Capabilities locally and capability template packs (Steffen Pingel, Vince Rimkus).
- Link: https://graph.microsoft.com/v1.0/users/21050fda-537f-431e-b8af-4b6d68025ca9/onlineMeetings/MSoyMTA1MGZkYS01MzdmLTQzMWUtYjhhZi00YjZkNjgwMjVjYTkqMCoqMTk6bWVldGluZ19Oak16TmpRMFl6Z3ROMk13WVMwMFpqVTRMV0l5TlRRdE1UZGtZekV5WlRFNE56RTVAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfTmpNek5qUTBZemd0TjJNd1lTMDBaalU0TFdJeU5UUXRNVGRrWXpFeVpURTROekU1QHRocmVhZC52MqEw2TxmNGY5NmM0Zi0zMzViLTRlMjItOTMyNy01OTMwOWJkNGE4ZWItMTc5MjY3NzY5OC1UcmFuc2NyaXB0VjLA/content

### 2026-10-29, "Portfolio Intelligence (2030) Weekly Demo" (PI group; KITT was not a presenter)
- (summary) Teams Matrix and Ledger/Gateway status. Sudheera Ravichettu said the enrichment team will meet KITT about the fact reader and policy governance.
- Quote: "we will have a meeting with Elijah and team for fact reader" (Sudheera Ravichettu). That meeting is the 2026-11-04 Factreader contract discussion below.
- Link: https://graph.microsoft.com/v1.0/users/21050fda-537f-431e-b8af-4b6d68025ca9/onlineMeetings/MSoyMTA1MGZkYS01MzdmLTQzMWUtYjhhZi00YjZkNjgwMjVjYTkqMCoqMTk6bWVldGluZ19Oak16TmpRMFl6Z3ROMk13WVMwMFpqVTRMV0l5TlRRdE1UZGtZekV5WlRFNE56RTVAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfTmpNek5qUTBZemd0TjJNd1lTMDBaalU0TFdJeU5UUXRNVGRrWXpFeVpURTROekU1QHRocmVhZC52MqEw2Tw4ZTY2YzU2YS04MGYzLTQ5MzMtOTk1MC00OTExOGYwZmExMWMtMTc5MzI4MjU0NC1UcmFuc2NyaXB0VjLA/content

### 2026-11-04, "Factreader contract discussion" (KITT: Josh Bush, Shawn Lacroix, Ryan Niemeyer joined late, Elijah Manor; plus the enrichment team, Dhiraj Kumar, Sudheera Ravichettu, Kishlay Kumar, others)
- (summary) Josh and Shawn walked the enrichment team through the Fact Store "fact reader": facts are registered by type (for example policy), which creates the database tables; reads come from a replica and writes go to the primary; the schema lives in a separate metadata database in Dynamo; tenant is resolved for the caller. Quote: "On the generic fact reader mutation store facts, I guess we're calling it the fact store" (Shawn Lacroix).
- Quote on the read side (Shawn Lacroix): "we have just get by ID." and "we have an IQueryable here". Josh Bush: "The fact reader has a, is like just the interface for getting the data from the database that we have internally."
- Decision/position (stated): Josh Bush: "I don't think that we need enrichment from you at the moment." Policy evaluation runs on a schedule now: "policies are only being evaluated on a 24-hour cadence". Josh also said policy will become an enrichment consumer later (budget-type rules). The first rule is whether an initiative/outcome link exists, and "That's still up in the air about how we get that data." (Shawn Lacroix).
- (summary) API ownership: Shawn described the plan that each capability exposes a REST module that the gateway loads (for policy, a policy REST route that calls the policy SDK, which calls the fact reader). Dhiraj Kumar said the Matrix team owns the REST API, MCP tool and identity translation for initiatives; Josh said it was unsettled.
- Action items (stated): enrichment team to talk to Daniel (architect) "tomorrow" and report back; another meeting with Elijah once KITT knows what policy data needs enrichment.
- Link: https://graph.microsoft.com/v1.0/users/eace516d-c955-44df-92d3-72127b9f02fb/onlineMeetings/MSplYWNlNTE2ZC1jOTU1LTQ0ZGYtOTJkMy03MjEyN2I5ZjAyZmIqMCoqMTk6bWVldGluZ19aakEwTnpreU5tUXRNekU0WlMwME1EZzRMVGhoT0RBdFpEVTJaREUyTVdJME5tTXpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWmpBME56a3lObVF0TXpFNFpTMDBNRGc0TFRoaE9EQXRaRFUyWkRFMk1XSTBObU16QHRocmVhZC52MqEw2TxjMTcxZDliYi1kYzJhLTRjMWMtYWE4NS02YzBlNzViOWU1NDctMTc5MzgwNDYyNy1UcmFuc2NyaXB0VjLA/content

### 2026-11-05, "Portfolio Intelligence (2030) Weekly Demo" (PI group; Matrix/gateway team presenting; the transcript text does not show whether KITT people attended, I did not check the attendee list)
- (summary) Matrix gateway demo of a generic create/read/update/delete API that calls the fact reader and writer (in memory for now). It shows how KITT's Fact Store is used by another team.
- Quote: "So that's the reason why we wanted to go ahead with path 1 to start with." (Priyanka Ghosh). Path 1 is the generic route that reads and writes the fact reader/writer directly; path 2 is a registered SDK per capability.
- Link: https://graph.microsoft.com/v1.0/users/21050fda-537f-431e-b8af-4b6d68025ca9/onlineMeetings/MSoyMTA1MGZkYS01MzdmLTQzMWUtYjhhZi00YjZkNjgwMjVjYTkqMCoqMTk6bWVldGluZ19Oak16TmpRMFl6Z3ROMk13WVMwMFpqVTRMV0l5TlRRdE1UZGtZekV5WlRFNE56RTVAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfTmpNek5qUTBZemd0TjJNd1lTMDBaalU0TFdJeU5UUXRNVGRrWXpFeVpURTROekU1QHRocmVhZC52MqEw2Tw4YzkwNDI2MS01NTBlLTQwOWQtYmRkOS1lZjQzYTYyY2FjNDctMTc5Mzg5MTAwOC1UcmFuc2NyaXB0VjLA/content

## KITT meetings found with no transcript (meeting chat messages only; this is what the chat shows, not what was said aloud)

### 2026-10-28, "Weekly - PM & KITT Dev Team" (no transcript found; chat thread read via search)
- (summary) Chat after the meeting: Darren said the data gap is a missing capability, not just missing data; Shawn worried about balancing policy detail talks against core Fact Store basics; Bhavin held off on a weekly grooming meeting.
- Quote: "We aren't missing just the data, we are missing the capability that provides it from the architecture." (Darren Martin). Quote: "I will hold off on setting up the weekly grooming meeting for now, but let's keep the weekly team meeting on the schedule." (Bhavin Patel).
- Link: https://teams.cloud.microsoft/l/message/19:meeting_ODEwMjFjZjEtM2M2ZC00MzY0LWExMTAtOGJjMmE4NTIzY2Nj@thread.v2/1793201969762?context=%7B%22contextType%22%3A%22chat%22%7D

### 2026-11-09, "KITT Chat" (organizer Elijah Manor; calendar says "Beginning of the week pow-wow to figure out what we are doing this week"; no transcript found)
- (summary) Chat during the meeting: Elijah raised having someone dig into policy work, and offered another meeting with Daniel.
- Quote: "If we have bandwidth for someone to dig into policy stuff that would prob make Bhavin happy" (Elijah Manor). Quote: "would it be helpful for me to make another meeting with Daniel this week?" (Elijah Manor).
- Links: https://teams.cloud.microsoft/l/message/19:meeting_NDE4ZmUyYjctYmFiOC00MzQ3LTg5MzMtNDFiYzMxMmU1ZDYy@thread.v2/1794235935903?context=%7B%22contextType%22%3A%22chat%22%7D and https://teams.cloud.microsoft/l/message/19:meeting_NDE4ZmUyYjctYmFiOC00MzQ3LTg5MzMtNDFiYzMxMmU1ZDYy@thread.v2/1794236615774?context=%7B%22contextType%22%3A%22chat%22%7D

### 2026-10-26, "KITT Chat" (no transcript found)
- (summary) Chat only: Eric Totte shared the Confluence folder where other teams are posting low-level designs "once we settle on any contracts". No decisions stated in what I saw.
- Link: https://teams.cloud.microsoft/l/message/19:meeting_NDE4ZmUyYjctYmFiOC00MzQ3LTg5MzMtNDFiYzMxMmU1ZDYy@thread.v2/1793023571476?context=%7B%22contextType%22%3A%22chat%22%7D

## Calendar-only (no transcript, no chat read)
- 2026-10-14 "Weekly - PM & KITT Dev Team" (calendar event is listed; only an Alex Glabman chat line "I plan to join soon" turned up).
- 2026-10-14, 10-21, 10-28 "Governance Quick Sync" (organizer Elijah Manor): all three are marked cancelled in the calendar. Calendar text: "We have stuff to do. This was intended for when we didn't have stuff to do :)".
- 2026-11-02 "KITT Chat" (calendar event only; 2026-11-02 is also a company "Unplugged Day" in the calendar).
- 2026-11-04 "Weekly - PM & KITT Dev Team" (calendar event; only small chat lines turned up, none about KITT work).
- 2026-10-16, 10-23, 10-30, 11-06 "LearnKit" and "LearnKit afterparty" (weekly learning time, organizer Josh Bush; not project meetings).

## Gaps
- 2026-10-20 "slice 1 of fact store / mutation store" meeting: only seen as a Slack line from Ryan Niemeyer ("Starting a meeting to discuss slice 1 of fact store / mutation store", https://planview.slack.com/archives/C0BLM0R93QW/p1792517528501199). No Teams calendar event or transcript turned up. Fix: ask Ryan Niemeyer for the meeting name, then search that title.
- 2026-10-21 morning "Fact Store meet" and "design meeting": a Slack line from Eric Totte asks Elijah Manor to unlock the transcript ("please unlock/share transcript for Fact Store meet this AM", https://planview.slack.com/archives/C0BLM0R93QW/p1792613086270339); Elijah answered "DONE". My transcript searches did not return that meeting. Fix: ask Elijah or Eric for the link, or search by the exact meeting title.
- 2026-10-21 Slack thread (Elijah): "A team is coming over to take the Unit of Work" and Shawn "Part of mutation store* is going to someone else" (https://planview.slack.com/archives/C0BLM0R93QW/p1792588010345789). This is Slack, not a Teams transcript; no Teams source read for it.
- 2026-11-04 Fact Store share with another team: Slack only (Elijah Manor, "We are about to share the fact store with another team", https://planview.slack.com/archives/C0C7Y8S25J8/p1793804126061519). No Teams transcript found.
- Transcripts not found for: Weekly PM & KITT Dev Team on 10-14, 10-28, 11-04; KITT Chat on 10-26, 11-02, 11-09; 1-on-1s. The search result for these gave calendar events and chat lines only. Fix: ask Elijah Manor or Bhavin Patel (meeting owners) to share the transcripts, or check whether recording/transcription was turned on.
- The Glean search for the first query ("KITT meeting transcript recap", Teams app filter) returned nothing; results came from queries by meeting title instead. Transcripts under titles I did not guess could still be missing. Calendar search returned only the first 25 events for 2026-10-11 to 2026-11-03 (output stopped at 2026-11-03 20:00); a second calendar query for "KITT" from 2026-11-03 returned 11-04, 11-09, 11-11. Events from 2026-11-03 to 2026-11-10 that do not contain "KITT" in the title were not listed.
- Slack channel talk (for example "2030-policy-engine-pm" and "team-kitt") was outside the "Teams meetings" scope and are not summarised here beyond the items above.
- The 2026-11-05 PI demo attendee list was not checked, so I cannot say which KITT members attended that one.
- Not visible to me: the content of any meeting without a transcript. Chat lines are not a record of what was decided aloud.
