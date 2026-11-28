# How each KITT source was read the first time, and up to what moment

Record only. Facts, no plan for a refresh. Written 2026-11-10 from: the 11 research notes, the catch-up page, the deck, the three plan files, the session handover, the answers record, and the session transcript (main file plus 117 helper files) read with python3.

## 0. How to read this file

- Folder S = `/Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.10.26-03.48.57.307-list-squire-kitt-functions`. Notes are in `S/reports/sections/`. The answers record is `S/memory/his-words-all.md` (headings in it are UTC; "(inferred)": the answer "Go simple" shows heading `2026-11-10T08:56` and the transcript shows it at 03:56 local, which is 08:56 UTC).
- Transcript = `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/dbd0ca46-348c-4d76-a2c3-ba182046e7f4.jsonl` plus `dbd0ca46-348c-4d76-a2c3-ba182046e7f4/subagents/agent-*.jsonl`. Times below are local = UTC minus 5, as the brief says. The earliest research call in it is 03:56 local on 2026-11-10 and the last source read I found is 06:39 (the Slack channel-name search).
- Time zones inside the notes: Slack notes use US Eastern as the Slack tool printed it (EDT before 2026-11-01, EST from 2026-11-01). Teams, calendar and GitHub times are UTC. Local = UTC minus 5 for those.
- Every helper that pulled or filled gaps ran on Sonnet, effort medium (helper files' `.meta.json`: `"model":"sonnet","effort":"medium"`). The two later helpers (WCAG search; #2030-fact-store-arch search) are also Sonnet; the second has no effort field in its meta (its prompt says "Effort: medium").
- "Pull" = first pass; "gap pass" = the second round (05:14 on) in which the same kind of helper went back to fill the "Gaps" list of its first note. Continuations of a helper (second, third, fourth pass) were sent as messages to the same helper; their tool calls sit in the same helper file.

### Run timeline (local, 2026-11-10)
| Time | What |
|---|---|
| 03:56:30 to 03:56:52 | Five first-pass helpers launched: Squire notes, Slack, Teams, GitHub, Confluence/Glean |
| 03:56:54 to 03:58:21 | Squire, Slack, Confluence reads (notes files saved 03:58:16, 03:58:24, 03:58:37) |
| 03:56:54 to 03:59:48 | Teams reads (note saved 03:59:43) |
| 03:56:54 to 04:05:13 | GitHub reads (note saved 04:05:09) |
| 04:05:35 to 04:11 | `reports/kitt-catch-up.html` built from those five notes and fixed once (file time 04:11) |
| 05:14:04 to 05:14:35 | Five gap-pass helpers launched (Slack, Teams, Confluence/SharePoint, GitHub, Squire) |
| 05:16 to 05:31 | Continuations: Squire 05:16:42; Teams 05:17:28 and 05:21:07; GitHub 05:19:55, 05:21:09, 05:22:33; Confluence 05:20:40, 05:23:29, 05:27:20. Gap notes last saved: Slack 05:16:23, Squire 05:19:21, Teams 05:23:26, GitHub 05:23:36, Confluence 05:31:17 |
| 06:30:54 to 06:31:42 | Jackson chose to let the gap notes count as deck sources (see section 7) |
| 06:34:31 | Jackson allowed reading #2030-fact-store-arch |
| 06:38:57 to 06:39:10 | That channel searched for; not found (note saved 06:50:31 with Jackson's "Closed" line added) |
| 06:5x to 07:56 | Deck v2 built from the notes (`reports/deck-v2/kitt-catch-up-slides.html`, 78 slides) |

The catch-up page (04:11) rests on the first-pass notes only. Its own text: "All facts come from the five research files in reports/sections/; nothing is added from memory." The deck v2 spec (Assumption 2 and Plan open question 1) also uses the gap notes (section 7).

## 1. Squire's own notes

### 1. Places read
Two Squire folders. Shorthand in the notes: SQ = `/Users/andre.richardson/squire` (old Squire); SD = `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard` (new Squire).
First pass (`1-squire.md`, "Gaps" last section says what was read): SQ/REQUIREMENTS.md, SQ/PROMPT.md, SQ/ASKS-VERBATIM.md, SQ/research/week-2026-10-15/team-kitt.md, 2030-policy-engine-pm.md, cross-slack-uow-and-andre.md; SD/docs/adr/0025 and 0026, SD/docs/reference/SPEC.md, SD/docs/specs/2026-10-31-home-screen-proof/spec.md, SD/workspace/scratch/widget-expectations.md, SD/sq-private/config.local.json (lines 20 to 90 and the last `kitt_focus` item not read), SD/sq-private/kitt-repos.json, people.json, leankit.json, notes/sources-from-jackson.md, notes/2026-11-04-glossary-and-scope-draft.md, notes/2026-11-04-glean-review-facts-page-dod.md, research/source-map-2026-10-29.md, data/whos-who.json.
Gap pass (`1-squire-gaps.md`, sections "Files read" and "Second pass E"):
- SD/sq-private/data/meetings: 10 meeting folders, `report.md` and `verified.display.json` read in full for each. Folder ids and titles named in the note: Factreader contract discussion 2026-11-04 (1eef5cb14c7bbeff); Weekly - PM & KITT Dev Team 2026-10-21 (ec9a8708d0502d81); Policy Mgmt. UI Walkthrough 2026-10-21 (80781442b3f52a6c); Updates on Policy Engine from a PM Perspective 2026-10-05 (dafe3508a4debeec); PI Architecture Overview 2026-09-28 (ff2e925564f7a3f8); Placeholder 1 2026-09-22 (f646a9337859b95c); Placeholder 2 2026-09-23 (bc6185d64858e935); Portfolio Intelligence (2030) Weekly Demo 2026-10-22 (2e59332b27fbe28e) and 2026-10-29 (6b23bdf51d110411); Portfolio Intelligence - Product check in 2026-10-07 (61f8d4a2e092808b).
- SQ/data/meetings: 8 folders, hashes identical to SD's (adds nothing).
- SD/sq-private/config.local.json in full (all `kitt_focus`, channel and group list), sources-from-jackson.md, kitt-repos.json, people.json, source-map-2026-10-29.md, SD/sq-private/notes/his-words-all.md (entry "2026-11-04T10:11 (neering-squire-dashboard)", the "from the principal on 10/22" message).
- SQ/research/channel-docs-A.jsonl and -B.jsonl, week-2026-10-15/meetings.md, meetings-inventory.jsonl, -addendum.jsonl, 2030-policy-engine-arch.md, 2030-policy-engine-pm.md, verify-2026-10-22.md, confluence/INDEX.md, confluence/9012248583.md (failed-fetch stub), confluence/8657993850.md (ADR-0021 copy), SQ/data/dashboard.json (old 2026-10-22 build), SD/workspace/research/2026-11-04-facts-about-page/record.md, SQ/ASKS-LEDGER.md, SD docs (adr/README.md, history/2026-10-31/DECISIONS-before-split.md, reference/SPEC.md and others), SD code lines (backend/collect.py, backend/refresh.py, frontend home/data files).

### 2. Tool and search words
Shell commands (`grep -ril`, `find`, `sed`, `cat`) and the Read tool on local files; no web tool. First-pass helper `aa954945a180f4017` made 17 Bash calls. Search words in its prompt: "KITT", "Fact Store", Policy, "Unit of Work", team names. Gap helper `a52905bccaeff55ca` words: slice, kitt_focus, "Fact Store", "Fact Reader", KITT, "Unit of Work", meeting, kitt names.

### 3. Read at, and "read up to"
- First pass 03:56:54 to 03:58:21. Gap pass 05:14:36 to 05:19:28 (continuation message 05:16:42).
- Newest dated item held: 2026-11-04. Examples from the notes: the Factreader contract discussion meeting folder, "2026-11-04 Jackson: team KITT repositories" (sources-from-jackson.md), the glossary draft 2026-11-04, the KITT widget counts "after the 2026-11-03 refresh" (widget-expectations.md). Old Squire's newest data build is `SQ/data/dashboard.json` (file time 10-28 09:19).
- File times I checked now (stat, read-only): config.local.json, kitt-repos.json, sources-from-jackson.md, the glossary draft, people.json, leankit.json are all dated 11-04; his-words-all.md in SD 11-06; SQ files 10-22 to 10-28. `find -newermt "2026-11-10 03:58"` on both Squire folders (excluding .git and node_modules) returned no file. So the Squire files read have not changed since the reads.

### 4. Could not be read, or only partly (quotes)
- "Not found: any written KITT mission statement." / "Not found: which team takes Unit of Work." / "Not found: to-dos assigned to Jackson by his senior (Ryan B)." / "Not found: GitHub ps-p0/pv-intel-infra team definitions (HTTP 403 SSO, source-map:20)." (1-squire.md, "Gaps")
- `slice-1-what-we-need.html`: "NOT on this Mac" (`find` in both Squire copies); only a Slack index line (shared by etotte, 2026-10-20, Slack file F0CBKFW9QV6).
- Confluence "Fact Store - what is settled, and ten open questions" (page 9012248583): local stub says "FETCH FAILED (2 attempts): 404 NOT_FOUND". Slack canvas `Slice_1_Questions` (F0CAKTAV891): only an index line.
- "Raw transcripts (transcript.vtt, lines.txt) of the 10 meetings and extraction.json: not opened; I relied on the checked display file." Three items the checker excluded from the display file (Placeholder 2 summary s6 and action a2; Placeholder 1 decision d3) were read separately; they are not in the section 1 facts.
- Not read: the .tsx/.test/.css Squire code files line by line; SQ/logs; `SD/workspace/research/...` beyond record.md; `/Users/andre.richardson/Downloads/what-we-have.html` (named in the facts-about-page record; "not looked for").
- "Org-page and roadmap facts remain Glean excerpts" (1-squire-gaps.md, "Still not readable").
- Sender of the 2026-10-22 "from the principal" message: "not in the record" (1-squire-gaps.md, "B").
- The glossary draft is "unapproved" (1-squire.md, "Gaps"; the draft says "DRAFT for Jackson").

### 5. Permissions and limits recorded for this source
- Read-only and local; helper prompts say "Read-only research helper. Do not edit anything except the ONE output file named below. No git."
- Jackson's answer 2026-11-10 03:26:52: "Yes; reads allowed (Recommended)" to the question that said facts "stay on this Mac (nothing published, posted or uploaded)". Recorded: `S/memory/his-words-all.md`, heading "2026-11-10T08:27 (cuments-jackson-richards)"; `S/plans/deck-v2-plan.md`, "Jackson's asks, exact", item 5: "Earlier: \"Yes; reads allowed (Recommended)\" (nothing published or uploaded)".
- Jackson 2026-11-10 (Q2 on what stop 1 must open): "Every file, counted (Recommended)" (transcript 03:18:50; the question named all 184 old-Squire files). Later he chose "Yes, simple (Recommended)" (heading "2026-11-10T08:56 (cuments-jackson-richards)") for "Go simple: pull the information and bring you one presentation ... each point linked to its source, gaps left blank, one checker on the finished result, no more specs, scripts or step questions". The 2,031-file full read was set aside under that answer (`S/plans/skipped-ledger.md`, row C5: "the full stop 1 process (2,031-file read, checks a-s, his-words harvest) ... PARKED-BY-HIM").

## 2. Slack

### 1. Places read
Seven channels (names and ids from `2-slack.md`; "Seven channels" and Jackson's list in Squire's `config.local.json` "slack_channels"):
| Channel | Id | Type in notes |
|---|---|---|
| #team-kitt | C0BLM0R93QW | private |
| #2030-policy-engine-arch | C0C3YDWUS5U | private |
| #2030-policy-engine-pm | C0C7Y8S25J8 | private |
| #2030-policy-engine-ux | C0C78QDKFL4 | private |
| #p1-kitt-cat-key | C0BUDV9H4R5 | private |
| #p1-pd-pm-all | C0C5TTCDJJX | private |
| #scotty-ai-orchestration | C0C48SC94Q1 | public |
Also touched outside those seven:
- #temp-p1-get-app-running (C0CFFV9NLLQ): one thread (Ryan Niemeyer, 2026-11-06 09:30:59 EST, "Sharing this doc about fact store usage...") and its attached file "Using facts.html" (Slack file F0CFCPQRDH9, 27.6 KB) read in full at 05:27:36 and 05:27:42 by the Confluence helper (`5-docs-gaps.md`, "Fourth pass, 3"). Found through a Glean search at 05:21:02 ("policy SDK"). This was before Jackson's 06:34 question about #2030-fact-store-arch, which said that channel "is not one of your 7 channels".
- #2030-fact-store-arch: searched for by name, "NOT found" (`6-fact-store-arch.md`); `slack_list_user_channels` listed Jackson's 48 channel names (38 active, 10 archived) at 06:39:10.
- Glean search with `app: slack` ("Slice_1_Questions Josh", 05:19:15) and other Glean searches surfaced Slack excerpts from other channels (for example `#team-kitt` 2026-09-02 and #temp-p1-get-app-running); those are search excerpts only.

### 2. Tool and search words
- First pass, helper `ad94c93dc059591cc`, tool server `plugin_engineering_slack`:
  - `slack_search_channels` for keywords "kitt", "2030-policy-engine", "p1-pd-pm-all", "scotty-ai-orchestration" (03:56:56 to 03:56:58).
  - `slack_read_channel` on each of the 7 channel ids with `oldest = 1791676800` (= 2026-10-11 00:00:00 UTC), `limit 100`, `response_format concise`, no `latest` (so it ran to the moment of the read), 03:57:04 to 03:57:07. #team-kitt took 4 pages (cursors at 03:57:13, 03:57:45, 03:57:48). By my count of timestamped lines in the tool output: #team-kitt 382, #2030-policy-engine-pm 46, #p1-kitt-cat-key 31, #scotty-ai-orchestration 37, #p1-pd-pm-all 22, #2030-policy-engine-ux 7, #2030-policy-engine-arch 0 (the tool said "There are no more messages available").
  - Then one narrow `slack_read_channel` per cited message (oldest = ts minus 1, latest = ts plus 1) to get timestamps for permalinks, 03:57:25 to 03:57:59.
- Gap pass, helper `ae3a025c508af56e8`, a second Slack connection (server id `9ef91dec-6880-4b12-a8fa-bfbbd1a52ed9`), 05:14:41 to 05:15:36: `slack_read_thread` on 26 parent messages (channel id + message ts); `slack_read_channel` with date windows for the three channel-only bullets and for the whole windows of C0C48SC94Q1 and C0C3YDWUS5U (oldest 1791936000 = 2026-10-14, latest 1794400000 = 2026-11-11 12:26 UTC); one `slack_search_public_and_private` with keyword "Aurora" and filters `in:<#C0BLM0R93QW> from:<@U8G1XKC0L> after:2026-11-08`.
- Fact-store-arch helper `af2022c25acce1e01`, 06:38:57 to 06:39:10: `slack_search_channels` (public and private, archived included) with "2030-fact-store-arch", "fact-store-arch", "fact", "store", "2030", "fact-store", "\"fact store\"", on both connections; `slack_list_user_channels`.
- Window stated to the helper: "2026-10-11 to 2026-11-10 (30 days)".

### 3. Read at, and "read up to"
- First pass 03:56:56 to 03:58:00 local; gap pass 05:14:41 to 05:15:36; docs helper's #temp-p1-get-app-running reads 05:27:36 and 05:27:42; channel-name search 06:38:57 to 06:39:10.
- Newest message the tool returned, per channel (my script over the saved tool results; zone as the tool printed):
  - #team-kitt: 2026-11-09 18:34:25 EST.
  - #2030-policy-engine-pm: 2026-11-09 13:26:19 EST.
  - #p1-pd-pm-all: 2026-11-10 01:27:24 EST (Chaitanya, in the Fact Reader thread).
  - #2030-policy-engine-ux: 2026-10-22 10:08:32 EDT.
  - #p1-kitt-cat-key: 2026-10-28 08:55:33 EDT (a ":morning-coffee:" greeting by Elijah; the notes do not use it; the notes' newest cited line there is andre.richardson 2026-10-14 09:03).
  - #scotty-ai-orchestration: 2026-11-04 04:06:03 EST (a join notice).
  - #2030-policy-engine-arch: none.
- Newest item the notes hold, per channel: #team-kitt 2026-11-09 15:28 EST (reply by jbush, "Retention could be a customer value, something config'd"; the notes' newest top-level item is 2026-11-09 14:16, Shawn Lacroix); #2030-policy-engine-pm 2026-11-09 13:26 ("Correct!", Bhavin); #p1-pd-pm-all 2026-11-10 01:27 EST (Chaitanya, "asks whether initiatives and suggested outcomes will be written to the fact store... Unanswered in the window"); #2030-policy-engine-ux 2026-10-22 10:08 EDT (Elijah); #p1-kitt-cat-key 2026-10-14 09:03 EDT; #scotty-ai-orchestration 2026-10-27 06:50 EDT (Jordi's video) and join lines to 2026-10-27.
- The tool output holds #team-kitt messages after the notes' newest one: from about 2026-11-09 16:27 to 18:34 EST. The notes do not use them (they selected "work topics only (8-bullet cap)"). One of them says: "Aaron asking me about WBS and hierarchy support in fact store." (jbush, 2026-11-09 18:08 EST in the tool output). This is in the saved tool result, not in any note.

### 4. Could not be read, or only partly (quotes)
- "Threads were not opened (e.g. InScope thread, 6 replies; Insight Engine demo thread, 7 replies; skeleton-app thread, 8 replies)." (`2-slack.md`, "Gaps"). The gap pass then opened 26 threads (`2-slack-gaps.md`, "Thread additions").
- "#team-kitt has a lot of social/off-topic chat; I selected work topics only (8-bullet cap)." (`2-slack.md`, "Gaps")
- "Not checked: Josh Bush / Darren Martin messages in other channels, DMs, or Glean." (`2-slack.md`, "Gaps"; repeated in `2-slack-gaps.md`, "Still not reachable").
- "Not opened: the Teams meeting link, the Figma files, the Confluence pages, the Claude artifacts, the Insight Engine and Nebula videos (Slack returns file metadata only)." (`2-slack-gaps.md`)
- Permalinks in the first note were "constructed (channel ID + ts), not clicked"; the gap pass reports "confirmed" for all 26 links "(Real text ... )" with 4 corrections: the estate id line really says "Sounds like ~tentant~ estate id is a no go from architecture" and the "type was a maybe" claim "is NOT in this message"; the 11-09 14:16 line "is Shawn Lacroix (slacroix), not Elijah"; the "(Arrow, Enrichment)" label on the 11-04 first-demo bullet "is NOT in this message and has no thread. Unverified"; the InScope quote was trimmed.
- "Whether the 4-policy Slice 1 id clash (POL-002 used twice) was corrected later: not checked." (`2-slack-gaps.md`)
- #2030-policy-engine-arch: "empty, no error" twice (03:57:04 and 05:15:32). #2030-fact-store-arch: "The channel may not exist, may be named differently, or may be a private channel Jackson is not a member of ... I cannot tell which from these results." Then: "Closed. Jackson, 2026-11-10: \"2030-face-store-arch doesnt exist\"." (`6-fact-store-arch.md`)
- Not captured: message-level links for the Elijah 10-19 figma line and the p1-kitt-cat-key 10-14 line in the first note; the gap pass supplies them.
- Page 2 of the "fact" channel search (cursor `Q1VSUkVOVF9QQUdFOjI=`) "was not opened" (`6-fact-store-arch.md`).

### 5. Permissions and limits recorded
- Jackson 2026-10-22 06:51 UTC, answer 4: "- https://planview.slack.com/archives/C0BLM0R93QW - https://planview.slack.com/archives/C0C3YDWUS5U - https://planview.slack.com/archives/C0C7Y8S25J8 - https://planview.slack.com/archives/C0C78QDKFL4 these channels should have the trove of docs. be quadruple sure that separate those that are having to do with my team who to my knowledge is working on Portfolio Intelligence. you must check via the context discussed in the channels" (`S/memory/his-words-all.md`, heading "2026-10-22T06:51 (-pv-kitt-slack-dashboard)").
- Jackson 2026-10-29: "3 check the channels that I have listed under starred in Slack, excluding the Glean and PV A. Richards dash channels." (same file, heading "2026-10-29T08:12 (neering-squire-dashboard)"). The 7-channel list is `slack_channels` in `SD/sq-private/config.local.json` (checked in `1-squire-gaps.md`: team-kitt, 2030-policy-engine-arch, -pm, -ux, p1-kitt-cat-key, p1-pd-pm-all, scotty-ai-orchestration; left out: Glean and pv-arichards-dash C0CC1QKDZ6C).
- Jackson's request for this work: "i need a digest of what they have been talking about in the slack channels i advised for squire, what they have been working on in github, what they have been discussing in teams meetings per the ai transcripts found there." (heading "2026-11-10T06:34 (cuments-jackson-richards)").
- "Yes; reads allowed (Recommended)" (section 1.5 above). Squire's own rule from 2026-10-29, ADR 0042 (file `docs/adr/0042-andre-2026-10-29-no-more-research.md` in SD; the file exists, I listed the folder): "No further meeting, Teams, Slack or GitHub searching unless he says so." Lifted for this work by his "im saying so" (heading "2026-11-10T06:28 (cuments-jackson-richards)"; the lifting is stated in the answers record under "Confirming I understood": "Slack, Teams and GitHub searching is allowed (\"im saying so\")").
- The handover records: "Read-only Slack/Teams/GitHub/Confluence/Glean for this work (\"im saying so\"; \"Yes; reads allowed (Recommended)\") ... Not allowed without his yes: ... reading channels outside his 7." (`S/handoff/HANDOVER-2026-11-10-0532.md`, "What he has already allowed").
- #2030-fact-store-arch: Jackson 2026-11-10 06:34:31 local: "Yes, read it for 30 days (Recommended)" (transcript AskUserQuestion; the handover, file time 05:40, lists it as open question 9). Not in `his-words-all.md` (that file was rebuilt 05:43 local, before the answer).
- Helper prompts: "Never send, post, react, draft or edit anything in Slack or anywhere."

### 6. Time window the deck states
Notes title: "# 2. Slack digest: team KITT, 2026-10-11 to 2026-11-10". Catch-up page: "6. Last 30 days: 2026-10-11 to 2026-11-10". Deck: "Built 2026-11-10 | Covers 2026-10-11 to 2026-11-10" (title slide) and, on the roadmap, "Progress so far, the last 30 days, and what Squire was meant to tell you." Jackson's own words for the length: "30 days digest, start-to-finish onboarding (Recommended)" (heading "2026-11-10T06:38 (cuments-jackson-richards)", answer to "How far back should the digest look?"). The earlier "30 days is fine" in the answers record was about a different feature (the Glean "contribution view"), per the record's own wording.

## 3. Teams meetings and chats

### 1. Places read
Transcripts read in full (first pass, `3-teams.md`; Glean `read_document` on the transcript addresses, 03:57:28 to 03:58:21):
1. 2026-10-21 "Policy Mgmt. – UI Walkthrough with Design Team"
2. 2026-10-21 "Weekly - PM & KITT Dev Team"
3. 2026-10-22 "Portfolio Intelligence (2030) Weekly Demo"
4. 2026-10-29 "Portfolio Intelligence (2030) Weekly Demo"
5. 2026-11-04 "Factreader contract discussion"
6. 2026-11-05 "Portfolio Intelligence (2030) Weekly Demo"
Meeting chats read, without transcripts ("chat lines are not a record of what was decided aloud"): 2026-10-28 "Weekly - PM & KITT Dev Team" (chat), 2026-11-09 "KITT Chat", 2026-10-26 "KITT Chat".
Gap passes (`3-teams-gaps.md`, 05:14 to 05:22), chats read from first to last item through `teams:///chats/{id}/messages`: KITT Chat; Weekly - PM & KITT Dev Team (10-14 to 11-04 17:00 UTC, 20 typed items); Policy Mgmt. - UI Walkthrough; Factreader contract discussion; "Meeting with jbush" 10-29 and 11-04; "Meeting with elijah" 11-03; PI (2030) Weekly Demo chat (50-item cap hit); Phase 0 (Portfolio Intelligence) Closing Celebration (10-28); Portfolio Intelligence - Product check in (newest item 10-09); EAP Weekly Standup; Planview: Sun Life Reverse Demo; SS4SWE: The Art of Asking for Help; "1-on-1 with Andre & Elijah" 10-22; "Meeting with rbaumgardner" 10-26; "Meeting with Andre Richardson" chats listed 10-22 and 10-27. Second-pass note says the 1:1 chats were not read "without a request"; the third-pass table lists them as read (0 typed lines, system events only).
Calendar events read: Outlook calendar 2026-10-11 to 2026-11-10; full listing 11-03 to 11-10 (12 events). 3-teams.md "Calendar-only" lists the KITT items.
Also tried and refused: meeting transcripts for the three ad hoc "Meeting with ..." chats, "FORBIDDEN ... User does not have access to lookup meeting" (code 3003).

### 2. Tool and search words
- First pass, helper `a89f6dadd01a52364`: Glean `search` with type "meeting" and dates 2026-10-11 to 2026-11-11 ("KITT meeting transcript", "Fact Store policy engine"); Glean `search` with `app: teams` ("KITT meeting transcript recap", after 2026-10-10); Glean `search` ("Fact Store policy engine meeting", "KITT fact store policy transcript recap" with `app: o365sharepoint`, "Josh Bush Darren Martin Ryan Niemeyer Elijah Manor meeting" with `app: outlook`, "\"KITT Chat\" transcript", "\"PM & KITT Dev Team\" weekly", "LearnKit Josh Bush transcript", "Fact Store mutation store slice 1 meeting transcript" with `app: outlookcalendar`, "Transcript Fact Store", "Transcript policy engine KITT Elijah Manor Ryan Niemeyer" with `from: Elijah Manor`); Glean `read_document` x8; Microsoft `outlook_calendar_search`: query "KITT" 2026-10-11 to 2026-11-10 (0 hits as returned), "*" 2026-10-11 to 2026-11-11 limit 25, "KITT" after 2026-11-03 limit 25, "Fact Store" 2026-10-11 to 2026-11-11.
- Gap passes, helper `a356f02f5b68b4f9b`: Microsoft `outlook_calendar_search` (full 11-03 to 11-11 listing; 10-20 to 10-22; "Weekly KITT"; "fact store"); `chat_message_search` ("fact store" 10-19 to 10-23; "*" with time windows and `sender` filters such as Elijah Manor and "Josh"; "transcript" 10-20 to 10-22; "mutation OR slice OR \"fact store\" OR facts" 10-19 to 10-23); `teams_list_chats` paged (pages 1 to 6, 25 per page); `read_resource` on `calendar:///events/...`, `meeting-transcript:///events/...` and `teams:///chats/{id}/messages`; Glean `search` ("KITT Chat transcript", "Fact Store meeting transcript", "Transcript Weekly PM & KITT Dev Team", "slice 1 fact store mutation store", "Transcript", "Transcript Meeting with jbush").

### 3. Read at, and "read up to"
- First pass 03:56:54 to 03:59:48 local; gap passes 05:14:40 to 05:22:29.
- Newest transcript held: 2026-11-05 "Portfolio Intelligence (2030) Weekly Demo" (call 15:00 to 15:30 UTC; transcript event 15:03:14 UTC per `3-teams-gaps.md`). Newest KITT-own transcript: 2026-11-04 "Factreader contract discussion" (call 15:00:15 to 15:45:39 UTC).
- Newest chat item: 2026-11-09 KITT Chat, call 14:28 to 15:12 UTC; the note's newest typed lines are "Darren Martin (15:05): 'very cool...'" and Elijah Manor 14:52 and 15:03 UTC. A chat search for 2026-11-06 to 2026-11-10 (05:17:42) returned 3 messages, all in that KITT Chat (my check of the tool result).
- Calendar listing: nothing for 2026-11-10; one later KITT event exists in the first-pass tool output, "Weekly - PM & KITT Dev Team" 2026-11-11 16:30 UTC (my check; 3-teams.md mentions "11-11").
- The first calendar query returned only 25 events and stopped at 2026-11-03 20:00 UTC; the gap pass re-listed 11-03 to 11-10.

### 4. Could not be read, or only partly (quotes)
- "Transcripts not found for: Weekly PM & KITT Dev Team on 10-14, 10-28, 11-04; KITT Chat on 10-26, 11-02, 11-09; 1-on-1s." (`3-teams.md`, "Gaps"). Gap pass: Graph answered "no transcripts" for KITT Chat 10-26 and 11-09; "Cause unknown: not recorded, or visible only to the organizer Elijah Manor".
- 2026-10-20 "slice 1 of fact store / mutation store" meeting: "no calendar event, no Teams chat, no transcript, no recap found." 2026-10-21 morning "Fact Store meet": "exists per Slack (\"DONE\"), but not in my Teams or Glean search." 2026-11-04 "Fact Store share with another team": the note treats it as the same as "Factreader contract discussion" only by timing, marked "ⁱⁿᶠ".
- 2026-11-05 PI demo: "no participant list"; invite lists 142 people including all KITT people.
- 2026-11-02 "KITT Chat" (calendar-only in `3-teams.md`): "did not appear in this listing ... I did not re-check it."
- "Chat list pages 6 onward" later paged to page 6 (all before 2026-10-11); "a page-7 cursor still exists and was not fetched". PI Weekly Demo chat: "the 50-item cap hides older items".
- Recordings (video) not opened; the Claude artifact link in the 11-04 chat not opened.
- 10-29 "Meeting with jbush" and 11-03/11-04 ad hoc chats: chat lines only; transcripts FORBIDDEN.
- Not scoped: "Slack channel talk ... was outside the 'Teams meetings' scope".

### 5. Permissions and limits recorded
- Jackson 2026-10-22: "dont access teams channels, just grab meetings notes and transcripts to keep me always in the know" (heading "2026-10-22T06:51 (-pv-kitt-slack-dashboard)", answer 3). Fact for the record: the gap passes read Teams meeting chats and the chat list (including 1:1 and solo chats with 0 typed lines) with the chat tools, and `3-teams-gaps.md` says of the 1:1s "private to Andre and I did not read them without a request" in the second pass but lists them as read in the third pass. The answers record holds no later Jackson statement on Teams chats (I searched `his-words-all.md` for the words "teams" and "chat" near 2026-11-10; nothing found; this is my reading, not a quote).
- Same "im saying so" and "Yes; reads allowed (Recommended)" as in section 2.5; helper prompts: "Never send, post or edit anything."
- Spec "Boundaries": "Never: publish or upload; git writes (\"no git right now\"); new research; opinion in the deck." (`S/plans/deck-v2-spec.md`)

### 6. Time window the deck states
Same as section 2.6. Notes title: "# 3. Teams meetings: team KITT, 2026-10-11 to 2026-11-10".

## 4. GitHub

### 1. Places read
Only these (helper prompt: "in exactly these repositories ... Do not read other repositories"; Jackson's pick "Capabilities, Framework, dovetail PI (Recommended)"):
- `ps-p0/Planview.Capabilities`: PR #64 "Initial factstore and early policy work" (pv-slacroix, created 2026-11-05 21:57:55Z, merged 2026-11-06 20:44:12Z); PR #67 "Fix review findings on the fact store and policy engine (#64)" (dmartin-planview, created 2026-11-06 15:59:49Z, closed not merged); PR #73 (file list only, 35 files, for the port check); PRs #10, #5, #3 (created before the window, merged or closed inside it, not by team logins); `eng/aspire/ports.json`, `domains/policy/GUIDE.md` and the `main` file tree read through the contents API.
- `ps-p0/Planview.Framework`: PR #104 "Add the storage engine for the fact store" (pv-slacroix, created 2026-11-04 21:35:07Z, merged 2026-11-06 17:49:51Z); PR #11 (old, updated in window).
- `pv-platforma/dovetail`, only `projects/PI/`: PR #10444 "feat(PI): initial policy api and ui scaffolding with policy grid" (pv-rbaumgardner, created 2026-10-27 18:19:30Z, merged 2026-11-09 18:49:50Z); PR #10531 "feat(PI): adds initial policy toolbar and filter" (created 2026-11-09 19:50:18Z, open); other authors' PRs #10443, #10499, #10513 (merged 2026-11-09 20:50:18Z), #10533 (open, created 2026-11-09 20:17:05Z), #10535 (open, created 2026-11-09 22:13:56Z). The 4 commits touching `projects/PI` (6ac1af0c dawik 2026-11-09 #10513; f0e37833 pv-rbaumgardner 2026-11-09 #10444; 38cb2164 PushkarChandPlanView 2026-11-04 #10499; c9cd2839 dawik 2026-11-03 #10443). README, ARCHITECTURE, CONVENTIONS and config files under `projects/PI/` and root files (rspack, README, AGENTS, CLAUDE) read on the default branch `master`.
- GitHub user profiles and org member lists for ps-p0 and pv-platforma (login matching): etotte1, pv-jbush, pv-emanor, elijahmanor, pv-slacroix, slacroix, dmartin-planview, pv-rbaumgardner, pv-rniemeyer, dawik.

### 2. Tool and search words
`gh` command line, read calls only (helper prompt: "`gh api` GET, `gh pr list`, `gh pr view`, `gh search` — never create, comment, review, merge or edit"). First pass, helper `ae41ddbbc01132a01`, 03:56:54 to 04:04:36:
- `gh pr list -R <repo> --state all --search "created:2026-10-11..2026-11-10" --limit 300` for each of the 3 repos (counts in the note: dovetail 166 PRs created in the window, 7 touching projects/PI).
- `gh api search/issues` with `repo:<repo> type:pr author:<login>`, `involves:<login>`, `reviewed-by:<login>`, each with `created:2026-10-11..2026-11-10`, for logins etotte1, pv-slacroix, dmartin-planview, pv-rbaumgardner, pv-jbush, pv-rniemeyer, pv-emanor, elijahmanor; and `involves:<login> updated:>=2026-10-11 created:<2026-10-11`.
- `gh api repos/<repo>/pulls/<n>/files` for every dovetail PR created in the window to find those touching `projects/PI/`.
- `gh api repos/<repo>/commits?since=2026-10-11T00:00:00Z&until=2026-11-11T00:00:00Z` (counts: Capabilities 43, Framework 83) and `commits?path=projects/PI` (4).
- `gh pr view <n> --json ...` for PRs #64, #67, #104, #10443, #10444, #10499, #10513, #10531, #10533, #10535.
- Gap passes, helper `a08c406c32674d7af`, 05:14:40 to 05:23:36: `gh pr list ... --search "updated:2026-10-11..2026-11-10 created:<2026-10-11"` (Capabilities and Framework; dovetail returned 49 PRs, 0 touching projects/PI); `gh pr list ... --search "created:2026-10-11..2026-11-10"` (Capabilities 60, Framework 65); `gh api search/users`, `users/<login>`, `orgs/<org>/members`, `orgs/<org>/members/<login>`; `gh pr view` bodies, comments, reviews; `gh api --paginate pulls/<n>/files` for #64 (191 files), #104, #67, #73, #10444, #10531; `search/code?q=49423+repo:ps-p0/Planview.Capabilities` (0 hits); `contents` and `git/trees` for Capabilities `main` and dovetail `master`.
- Note: the first run of the `involves`/`reviewed-by` searches hit "API rate limit exceeded" (HTTP 403) and was re-run (`4-github.md`, "Gaps").

### 3. Read at, and "read up to"
First pass 03:56:54 to 04:05:13 local (commits pulled 04:03:28); gap passes 05:14:40 to 05:23:36. Newest item held (UTC, from tool output): PR #10535 created 2026-11-09 22:13:56Z (not a team login); PR #10513 merged 2026-11-09 20:50:18Z; for team logins PR #10531 created 2026-11-09 19:50:18Z (open) and PR #10444 merged 2026-11-09 18:49:50Z. The first-pass commit pull ended at `until=2026-11-11T00:00:00Z`.

### 4. Could not be read, or only partly (quotes)
- "No PRs found in any of the three repos where etotte1 (Eric Totte), pv-jbush (Josh Bush), pv-emanor or elijahmanor (Elijah Manor) is author, reviewer or involved ... Their activity may be under a different login or outside these repos." (`4-github.md`, "Gaps")
- "pv-slacroix: no profile name, so the match to Shawn Lacroix is by login only." Gap pass: "NOT CONFIRMED" (a different account `slacroix` has the profile name "Shawn Lacroix" and is not an org member).
- "Other-author PRs in Capabilities and Framework ... were not listed because they are not named team members" (`4-github.md`). The gap pass counted 60 and 65 PRs created in the window respectively ("not 2 as section 4 said", "not 1"); the notes list only a few of them (for example #10, #5, #3 and #11 older ones). No full list of them is saved in the notes.
- "Not checked: PI-related PRs in other dovetail paths; dovetail branch commits other than the default branch; PRs in other repos."
- "ps-p0/pv-intel-infra team definitions" 403 SSO (from `1-squire.md`).
- Not read: `ps-p0/policy-playground` and `ps-p0/Planview.Runtime` (named in Squire's KITT repo list; Jackson's pick covers three repos). `Planview.Launcher` "not read, per instruction".
- "elijahmanor" is "HTTP 404" for membership in both orgs (could mean "not visible to this token").
- The note's claim "the server behind 49423 is still unknown" (policy API port) is marked ⁱⁿᶠ.

### 5. Permissions and limits recorded
- Jackson's words (Glean chat, as quoted in the 03:22:55 question): "Plan view capabilities, plan view framework, and the dovetail section or slice that Ryan B is working in"; his answers "Only the three you named" (heading "2026-11-10T06:49 (cuments-jackson-richards)") and "Capabilities, Framework, dovetail PI (Recommended)" (heading "2026-11-10T08:26 (cuments-jackson-richards)"). Note: that question itself says the match of "the dovetail section or slice that Ryan B is working in" to `projects/PI` rests on "a source-map note, not by you".
- "Yes; reads allowed (Recommended)", "im saying so" (sections 1.5, 2.5). Helper prompt: read-only commands only; Battery rule "Git writes wait for Jackson's yes" (`battery-harness/AGENTS.md`).
- Spec: "Never: ... git writes".

### 6. Time window the deck states
Notes title "# 4. GitHub, 2026-10-11 to 2026-11-10"; the same deck window as section 2.6. The first-pass PI-path check covered "PRs created in the window"; PRs created earlier were checked in the gap pass ("49 PRs ... 0 touch projects/PI/").

## 5. Confluence and other documents

### 1. Places read
Atlassian site `innotas.atlassian.net` (the first pass used cloudId `bdbab702-3518-4b58-9ae4-9f7c20c25946`, later passes the site name). Spaces named in the helper prompt: PSP0 (PS-P0), PlanviewOne, PortfolioIntelligence.
First pass, pages read in full (`5-docs.md`, "Pages read"), base `https://innotas.atlassian.net/wiki`:
- Org Structure - Foundation Capabilities (PlanviewOne, id 8972697698)
- ADR-0021 Fact Store (PSP0, 8657993850)
- ADR-0030 Capture enrichment at the commit (PSP0, 9053306899)
- Governance in PI: Definition, Policy Engine, and MVP Scope (PSP0, 8823668737)
- S1 - Policies (PSP0, 8948940802)
- Nebula Execution Plan: Support the Skeleton Initiative - Insights (PSP0, 9097281543)
- Untitled live doc 2026-11-06 (PSP0, 9096331265)
- Policy engine (PortfolioIntelligence, 8950218753; body empty)
Seen by title or summary only: S1-G (8864235521), Ledger Overview and HLD (9031942157), S1-C (8863744033), S1 B3-x / C2-x story pages (for example 8972861460, 8972697687), ADR-0008 (8602877955), Governed Mutation Substrate (8651472901), Exploration: Governed Mutation Under Agentic Write Load (8650653706), Epic: Rules & Policy Engine (8773369857, 8913846435), Governance: Rules and Policy Engine (8773992460).
Gap passes (`5-docs-gaps.md`): Team\Component Dependencies (Insights Engine) 9088237587 and (PI Ontology Mapping) 9089417248 (Oleksii Mohylin personal space); Insight Engine Implementation Plan 8968470545; Insights Engine: Execution Plan 9077358631; ADR-0028 8945795123; ADR-0029 8975613975; TA Mapping suggestions change tracking 9077620774; Architecture boundary notes 8911224850; HLD: Enrichment & Data Stream Server 9054224386 (read in full, 52,263 of 52,263 characters, by a helper); then 37 pages by four helpers (05:24:41 to 05:25:57), among them 8651472901, 8651407373, 8651046933, 8651603973, 8651669507, 8598781973, 8736768007, 8652587012, 8651210756, 9024241688 (with comments), 8913846435, 8773369857, 8773992460, 8751218720, 8950218753, 8990523470, 8599535618, 8614838276, 8614772739, 8607268896, 9031942157, 8984723521, 9054388225, 9059663880, 8934817805 (with 17 inline comments), 8951103522, 8923873333, and ten UC data-requirement pages (8861319177, 8861253641, 8861220882, 8861155365, 8861155345, 8861057048, 8980561957, 8980955161, 8981184557, 8815312919). Comments read: on 8934817805 and 9024241688; comments found by search only: 8944680977, 8940322823, 9012871170, 9067659268.
SharePoint / Glean-read documents and transcripts: `PI_Architecture_Overview` deck (owner Aaron Luther, updated 2026-09-28; all 30 slides read in the second pass); `Matrix-Team-Overview.pptx` (updated 2026-10-28, 14 slides); six Matrix/Gateway SharePoint transcripts read at 05:27:51: "Gateway - API and MCP" (2026-10-07), "Scope for Gateway - Prep for the meeting with Matrix" (2026-10-13), "Contd. Gateway Journey Mapping - 2" (2026-10-22), "Aligning on contracts and interfaces between Arrow and Matrix" (2026-11-04), "Outcome management API contract" (2026-11-03 per the note; the search excerpt says 2026-11-05), "Gateway API Approach: Integrating Capabilities, Consistency Orchestrator and Generic Entity Endpoint" (2026-11-04). Slack file "Using facts.html" (section 2.1). Glean search excerpts only (not opened): "TechnicalRoadmap" and "Matrix-Team-Overview" sheet snippets, "Gateway - API and MCP" excerpt, "Our understanding of flow for Enrichment needs a discussion" (SharePoint Arrow folder, updated 2026-11-09), "Using the Capability Templates" (PlanviewOne 9049931777).
Other: LeanKit board `https://planview.leankit.com/board/2537253766` (named by Squire; not opened). Glean "Team Activity Digest" and "K.I.T.T. terminology gaps" (AI-generated Glean chat artifacts; seen, "unverified, not used as fact").
Not opened by name: ADR-0019 to 0020 first pass (read later), ADR-0033, ADR-0034, Ledger SDK/LLD, Initiative Mapping pages (first pass), Aurora ADR-0021 (9023815686) and ADR-0027 (8882683907) (only Glean snippets), 36 attachments ("could NOT be opened with the tools available", `LINK_NEEDS_AUTH`/404), drawio 9060417537 (404 as a page).

### 2. Tool and search words
- First pass, helper `a39b2aa5d223609cd`, 03:56:56 to 03:57:32: Atlassian `getAccessibleAtlassianResources`; `searchConfluenceUsingCql`:
  - `type = page AND space in ("PSP0","PlanviewOne","PortfolioIntelligence") AND (title ~ "KITT" OR title ~ "Fact Store" OR title ~ "Policy" OR title ~ "Unit of Work" OR title ~ "Mutation Store" OR title ~ "Fact Writer" OR title ~ "Fact Reader")`, limit 50 (33 hits);
  - `... AND (text ~ "KITT" OR title ~ "Fact" OR title ~ "Unit of Work" OR title ~ "Mutation" OR title ~ "Ledger") ORDER BY lastmodified DESC`, limit 60 (18 hits);
  - `... AND (text ~ "Fact Writer" OR text ~ "Unit of Work" OR text ~ "Mutation Store" OR text ~ "Fact Store") ORDER BY lastmodified DESC`, limit 50 (50 hits, the cap);
  - `getConfluencePage` (markdown) on the 8 ids above; Glean `search` "KITT Fact Store" (num 20) and "\"Unit of Work\" fact store KITT" (`app: confluence`).
- Gap pass, helper `a12238baa1dca3228`: CQL, site-wide: `title ~ "KITT" AND type = page` (0); `text ~ "KITT" AND type = page` (6); `title ~ "Fact Store" OR title ~ "Fact Reader" OR title ~ "Fact Writer" OR title ~ "Mutation Store"` (1); `title ~ "ten open questions" OR title ~ "open questions" AND text ~ "Fact Store"` (0); `text ~ "Fact Reader" OR text ~ "Fact Writer"` (50 cap, later limit 250: 84); `title ~ "policy SDK" OR text ~ "policy SDK" OR title ~ "Policy Engine"` (50 cap); `title ~ "Slice 1 Questions" OR title ~ "Slice_1_Questions" OR title ~ "what we need" OR title ~ "Policy SDK"` (0); `text ~ "Mutation Store"` (50 cap, later 54); `text ~ "policy SDK"` (44); `title ~ "policy SDK"` (0); `id = 9060417537` and `id = 8651964430`. Glean `search`: "Fact Store settled ten open questions", "Slice_1_Questions", "slice-1-what-we-need", "Slice 1 Questions Fact Store mutation store" (`app: confluence`), "Slice_1_Questions Josh" (`app: slack`), "policy SDK" (paged to offset 80; 109 hits seen), "fact store usage" (after 2026-11-04), "\"Using facts\" write-path design-notes factstore GUIDE" (after 2026-11-01); Glean `read_document` on decks, transcripts and three attachments; `find` on disk for `*Slice_1_Questions*`, `*slice-1-what-we-need*`, `*ten-open*`.
- Not run (per the note): `text ~ "Fact Store"` on its own; `text ~ "Policy Engine"` on its own.

### 3. Read at, and "read up to"
First pass 03:56:56 to 03:57:32 local; gap passes 05:14:43 to 05:30:32 (helper reads 05:24:41 to 05:25:57; transcripts 05:27:51 on). "Newest dated item held" (as shown by the tools and quoted in `5-docs.md`, "Progress"): Org Structure "2026-11-10: Org Structure page last updated" (tool showed "about 3 hours ago" at the first read and "16 minutes ago" at the 05:14 gap check; `5-docs-gaps.md` says: "so its content may have changed since 5-docs.md was written"; my reading: the second figure points to about 04:58 local, after the first read at 03:57, (inferred)); Nebula plan 2026-11-06; live doc 2026-11-06; ADR-0030 2026-11-01; Slack file 2026-11-06. Second-pass and later pages carry dates up to 2026-11-09 (SharePoint "Our understanding of flow for Enrichment needs a discussion", excerpt only). In the first-pass CQL output (my check) "ADR-0033 — Use a four-part platform identity: tenant · type · estate · ..." was marked "yesterday at 04:32 PM" and Ledger SDK "22 minutes ago"; neither was opened.

### 4. Could not be read, or only partly (quotes)
- "Unit of Work: no Confluence page defining it found" (`5-docs.md`, "Gaps"); "No page titled 'KITT' and no KITT team home page found in PSP0, PlanviewOne, PortfolioIntelligence (CQL on title ~ \"KITT\" returned none)".
- "CQL `text ~ \"KITT\"` returned few pages; search may be incomplete."
- Eric Totte's "Fact Store - what is settled, and ten open questions" (page 9012248583): "`404 Not Found ... \"code\":\"NOT_FOUND\"`; Glean read_document returned `UNKNOWN_ERROR_LINK`". `Slice_1_Questions` and `slice-1-what-we-need.html`: "not found in Confluence/Glean/local disk".
- "Pages left unread: ADR-0019, ADR-0020, ADR-0002, ADR-0033, ADR-0034, Ledger SDK/LLD, Enrichment HLD/LLD" in the catch-up page's section 9; the gap pass later read ADR-0019, ADR-0020, ADR-0002, Enrichment HLD and the Ledger pages but not ADR-0033 or ADR-0034.
- "I did not satisfy 'read every result': about 40 flagged items remain unopened" (second pass), then third pass "37 pages + Enrichment HLD (38)"; "Not fully readable: 1 draw.io attachment (404 as a page; summary only)"; 36 attachments: "0 opened in full, 36 classified from excerpts, 0 relevant".
- "Search results capped at 50; true count may be higher" (later raised to limit 250).
- Third-pass quotes were "the helper's copy of the page text, not one I checked myself. ⁱⁿᶠ (helper output)" (`5-docs-gaps.md`, "Third pass"); fourth-pass transcript quotes: "all 31 quotes I checked were found word for word"; one not re-checked.
- Glean "policy SDK": a cursor at offset 110 "was still offered; I stopped".
- ADR-0021 exists twice (Daniel Rubinstein's Fact Store page and Vince Rimkus's Aurora page, id 9023815686).
- "Nothing in the pages read says the Fact Store is built or running. ⁱⁿᶠ" (`5-docs.md`).

### 5. Permissions and limits recorded
- Jackson, Q8: "Pertaining, left-outs shown (Recommended)" (heading "2026-11-10T08:30 (cuments-jackson-richards)"), after his earlier words "if it pertains to the team and what we are working on then include it" and "i need to be taught what we are building and all the documentation within confluence. its all too high level and i need it broken down for me to understand" (the first is quoted in the Q7 question at 03:27:43 local, the second in the Q8 question at 03:28:38; the Q7 quote is cited in the question as record line 424). The first helper prompt: "only pages that pertain to KITT and its work (KITT, Fact Store, Policy / policy engine, Unit of Work, Mutation Store)".
- Same "im saying so" and "Yes; reads allowed (Recommended)". Helper prompt: "Never create, edit, comment or publish."

### 6. Time window the deck states
Confluence and Squire notes carry no date window. `5-docs.md` header: "What KITT is building, from Confluence (read 2026-11-10)". The catch-up page's section "5. Progress so far (dated)" and the deck's progress slides use the page dates above.

## 6. Anything else
- Glean search was a tool, not a place: it searched Slack, Teams, Outlook, SharePoint and Confluence content; items found only through it are listed under their places above.
- WebSearch (2) at 06:05:01 and 06:08:47 by helper `a86a78340a5cebb8f` for WCAG contrast; not a KITT source.
- `mcp__ccd_session_mgmt__list_sessions` called once at 03:48:34 (before the research); no other web fetch or `curl` in the transcript.
- A Claude Browser tab opened the local deck at 07:45:54 (not a source).

## 7. What the deck and plan say about their own sources
- Catch-up page `S/reports/kitt-catch-up.html` (file time 04:11): first line "Built 2026-11-10 from Squire notes, Slack, Teams transcripts, GitHub and Confluence/Glean. Each point links to its source." It carries 53 distinct source links (my count by script): 26 Slack message links (#team-kitt 10, #2030-policy-engine-pm 7, #p1-pd-pm-all 5, #2030-policy-engine-ux 2, #p1-kitt-cat-key 1, #scotty-ai-orchestration 1), 12 Confluence pages, 6 Teams transcripts, 5 GitHub PRs (#64, #67, #104, #10444, #10531), 4 Teams chat messages.
- Deck v2 `S/reports/deck-v2/kitt-catch-up-slides.html`: 78 slides; title slide "Built 2026-11-10 | Covers 2026-10-11 to 2026-11-10 | From Squire notes, Slack, Teams, GitHub and Confluence".
- Gap notes count as sources: Jackson 2026-11-10 06:31:42, "Use the follow-ups too (Recommended)", answering "Plan open question 1: may the five gap files count as sources for the deck?" (transcript; not yet in the answers record). The spec (`S/plans/deck-v2-spec.md`, Assumption 2) says content comes only from the catch-up page, the five section files and the five gap files, "no new research"; "Boundaries ... Never: ... new research".
- `6-fact-store-arch.md` produced no facts ("No content from this channel is used").
- `S/plans/skipped-ledger.md` rows B1 to B5 list the first-pass gaps as "OPEN" at the time it was written (05:12 file time); the gap passes of 05:14 to 05:31 were run afterwards. Row B7: "Sensitivity pass (fact-checking skill Step 4: named people, unannounced plans) never run on the page or deck" and B6 "Old-Squire quotes never run through the jx-research check".

## 8. Table

| Place | Tool and search used | Read at (local, 2026-11-10) | Newest item held (with date/time) | Known gaps |
|---|---|---|---|---|
| Squire new (SD): sq-private notes, config, meetings data (10 folders), docs, code | Bash `grep -ril`/`find`/`sed`/`cat`, Read; words: KITT, "Fact Store", Policy, "Unit of Work", slice, kitt_focus | 03:56:54 to 03:58:21; 05:14:36 to 05:19:28 | 2026-11-04 (Factreader meeting folder; sources-from-jackson; glossary draft). Files unchanged since the read (find, now) | No mission statement; raw transcripts not opened; glossary draft unapproved; slice-1-what-we-need.html not on disk; ten-open-questions page 404; Slice_1_Questions canvas not on disk |
| Squire old (SQ): REQUIREMENTS, PROMPT, ASKS, research, data/dashboard.json, meetings copy | same | same | dashboard.json 2026-10-28; research 2026-10-22 | Not read: SQ/logs, code files line by line; 2026-10-21 Fact Store meeting transcript "not saved" |
| Slack #team-kitt C0BLM0R93QW | `slack_read_channel` oldest 2026-10-11 00:00 UTC, 4 pages; later `slack_read_thread` x about 10 | 03:57:04 to 03:57:59; 05:14:41 to 05:15:36 | Notes: 2026-11-09 15:28 EST. Tool returned up to 2026-11-09 18:34:25 EST | Notes use 8 work bullets; later 11-09 messages (WBS, GMD) not in notes; DMs and other channels of Josh/Darren not read |
| Slack #2030-policy-engine-pm C0C7Y8S25J8 | same | same | Notes and tool: 2026-11-09 13:26 EST | InScope thread read in gap pass; no known gap beyond DMs |
| Slack #2030-policy-engine-ux C0C78QDKFL4 | same | same | 2026-10-22 10:08 EDT | none besides note's "message link not captured" (fixed in gap pass) |
| Slack #2030-policy-engine-arch C0C3YDWUS5U | same, twice | 03:57:04; 05:15:32 | none: "empty, no error" | none |
| Slack #p1-kitt-cat-key C0BUDV9H4R5 | same | same | Notes: 2026-10-14 09:03 EDT (tool: 10-28 08:55 EDT) | check-in chatter only |
| Slack #p1-pd-pm-all C0C5TTCDJJX | same | same | 2026-11-10 01:27 EST (Chaitanya; unanswered) | threads read in gap pass |
| Slack #scotty-ai-orchestration C0C48SC94Q1 (public) | same | same | Notes: 2026-10-27 (video, join lines); tool: 2026-11-04 04:06 EST join | none |
| Slack #temp-p1-get-app-running C0CFFV9NLLQ (thread and "Using facts.html") | `slack_read_thread`, `slack_read_file`, found via Glean | 05:27:36; 05:27:42 | 2026-11-06 09:30:59 EST | Not one of Jackson's 7; read before his 06:34 question; write-path.html and design-notes.md not found |
| Slack #2030-fact-store-arch | `slack_search_channels` x8 (keywords above), `slack_list_user_channels` | 06:38:57 to 06:39:10 | none: not found; Jackson: "doesnt exist" | Page 2 of the "fact" search not opened |
| Teams meeting transcripts (6) | Glean `search` type meeting / app teams / outlookcalendar; Glean `read_document` | 03:57:28 to 03:58:21 | 2026-11-05 PI Weekly Demo (call 15:00 to 15:30 UTC); KITT-own: 2026-11-04 Factreader contract discussion | No transcripts for Weekly 10-14/10-28/11-04, KITT Chat 10-26/11-09, 10-20 slice-1 meeting, 10-21 "Fact Store meet", ad hoc "Meeting with ..." (FORBIDDEN) |
| Teams meeting chats and chat list (17 chats) | Microsoft `chat_message_search`, `teams_list_chats` (6 pages), `read_resource teams:///chats/{id}/messages` | 05:14:40 to 05:22:29 | 2026-11-09 KITT Chat, 15:05 UTC (call ended 15:12 UTC) | PI Weekly Demo chat capped at 50 items; chat-list page 7 not fetched; 1:1 chats read (system events only) |
| Outlook calendar | Microsoft `outlook_calendar_search` ("KITT", "*", "Fact Store", "Weekly KITT") | 03:56:58 to 03:58:10; 05:14:40 to 05:15:51 | Events to 2026-11-09 14:30 UTC (KITT Chat); next: 2026-11-11 16:30 UTC Weekly PM & KITT | First listing stopped at 2026-11-03 20:00 UTC; 11-02 KITT Chat not re-checked; 11-05 attendance unknown |
| GitHub ps-p0/Planview.Capabilities | `gh pr list`, `gh api search/issues`, `commits`, `pulls/n/files`, `contents`, `search/code` | 03:57 to 04:04; 05:14:40 to 05:23:26 | PR #64 merged 2026-11-06 20:44:12Z; #67 closed 2026-11-06 | 60 PRs created in window, only team PRs and 3 older ones listed; pv-slacroix = Shawn Lacroix unconfirmed |
| GitHub ps-p0/Planview.Framework | same | same | PR #104 merged 2026-11-06 17:49:51Z | 65 PRs created in window, only #104 and #11 named |
| GitHub pv-platforma/dovetail (projects/PI only) | same plus per-PR file lists | same | #10531 created 2026-11-09 19:50:18Z (open); #10444 merged 2026-11-09 18:49:50Z; others' #10535 created 22:13:56Z | Only PI path; no PRs for Eric, Josh, Elijah; port 49423 server unknown |
| Confluence (PSP0, PlanviewOne, PortfolioIntelligence), 8 pages first pass plus about 50 later pages | Atlassian `searchConfluenceUsingCql` (queries above), `getConfluencePage` | 03:56:56 to 03:57:32; 05:14:43 to 05:30:20 | Org Structure "2026-11-10" (about 3 hours ago at first read; 16 minutes ago at 05:14); Nebula plan and live doc 2026-11-06 | No KITT home page; Unit of Work undefined; ten-open-questions page 404; ADR-0033/0034 not opened; 36 attachments unopened; Org Structure changed after first read |
| SharePoint decks and Matrix/Gateway transcripts (PI_Architecture_Overview; Matrix-Team-Overview; 6 transcripts) | Glean `search`, Glean `read_document` | 05:15:02; 05:17:39; 05:27:51 | Decks 2026-09-28, 2026-10-28; transcripts to 2026-11-04/05; excerpt-only "Our understanding of flow for Enrichment..." 2026-11-09 | Quotes of transcripts rest on helper copies with 31 quotes re-checked; TechnicalRoadmap sheet not opened |
| LeanKit, Figma, claude.ai artifacts, videos/recordings | not opened | none | none | Named in notes only |

## Not done

- I read all 11 notes, the catch-up page (all text except its CSS; the "Documents to read first" and "Gaps and disagreements" sections in full, the rest by search and spot reads), the spec, plan and ledger in full, the handover (parts), and the answers-record lines I quote. I did not read `his-words-all.md` in full (2.8 MB); I found Jackson's words with searches for the phrases above, so a permission statement I did not search for may exist.
- I did not read any tool result in full. I extracted tool calls from all 118 transcript files, and read tool results only where I quote them (Slack newest-message times, GitHub PR times, calendar results, Confluence first-pass search results). Counts like "382 messages" are my script counts of timestamped lines.
- I did not extract every Read and Bash call of the Squire helpers, so the Squire file list comes from the notes, not from the transcript.
- I did not check the deck's 78 slides one by one for stated windows; I read its title and roadmap slides by text search.
- I did not open the other files in the `pickup-2026-11-10` folder (`what-is-still-wrong.md`, `look-here.html`, receipts).
- The "first pull" tool results for the helper reads of Glean `read_document` were saved to files by the tool for large answers; I did not open those files.
- I did not search `his-words-all.md` for Jackson statements about Teams chats beyond the one quoted; the statement "The answers record holds no later Jackson statement on Teams chats" is my reading, not a quote.
