"""Section f (Part 2): Last 30 days, 2026-10-11 to 2026-11-10. 47 source points on 8 slides.

Every sentence is built from phrases in reports/kitt-catch-up.html section 6 and the section files in
reports/sections/ (2-slack, 2-slack-gaps, 3-teams, 3-teams-gaps, 4-github, 4-github-gaps and the
term meanings from 5-docs / 5-docs-gaps). Where a gaps file corrects a point, the correction is used.
"(summary)" marks a retelling. The grouping by theme is mine.
"""

SK = "https://planview.slack.com/archives/"
K = SK + "C0BLM0R93QW/"
PM = SK + "C0C7Y8S25J8/"
UX = SK + "C0C78QDKFL4"
PP = SK + "C0C5TTCDJJX/"

# #team-kitt
L_NAME = (K + "p1792682502387729", "Slack #team-kitt, 2026-10-22, the name")
L_BRANCH = (K + "p1792686555214239", "Slack #team-kitt, 2026-10-22, the four branches")
L_AURORA = (K + "p1792677374913019", "Slack #team-kitt, 2026-10-22, Aurora's dependency")
L_TODO = (K + "p1793024455647619", "Slack #team-kitt, 2026-10-26, backend to-dos")
L_JOSH = (K + "p1793137548967119", "Slack #team-kitt, 2026-10-27, Policy Engine duties")
L_RYAN = (K + "p1793724577500209", "Slack #team-kitt, 2026-11-03, next-week notes")
L_ESTATE = (K + "p1793897038170679", "Slack #team-kitt, 2026-11-05, estate id")
L_INSCOPE_K = (K + "p1794249968407869", "Slack #team-kitt, 2026-11-09, InScope")
L_INSIGHT_Q = (K + "p1794251765871769", "Slack #team-kitt, 2026-11-09, Insight question")
L_INSCOPE_MAP = (PM + "p1794247413989739", "Slack #2030-policy-engine-pm, 2026-11-09, Eric's reply")
L_INSCOPE_OK = (PM + "p1794248779143449", "Slack #2030-policy-engine-pm, 2026-11-09, Bhavin's Correct")
L_RETENTION = (K + "p1794255709658249", "Slack #team-kitt, 2026-11-09, retention reply")
L_RYAN_REPLY = (K + "p1794252007881419", "Slack #team-kitt, 2026-11-09, Ryan's reply")
L_SCOTTY_VIDEO = (SK + "C0C48SC94Q1/p1793098216283859", "Slack #scotty-ai-orchestration, 2026-10-27, video")
L_SCOTTY_TOKEN = (K + "p1793140963617239", "Slack #team-kitt, 2026-10-27, Scotty and the token budget")
# #2030-policy-engine-pm
L_CALL = (PM + "p1791906718807919", "Slack #2030-policy-engine-pm, 2026-10-13, weekly call")
L_HARD = (PM + "p1792601770379909", "Slack #2030-policy-engine-pm, 2026-10-21, two hardcoded policies")
L_FOUR = (PM + "p1793202062471419", "Slack #2030-policy-engine-pm, 2026-10-28, four policy checks")
L_FOUR_REPLY = (PM + "p1793213506432399", "Slack #2030-policy-engine-pm, 2026-10-28, Bhavin's reply to Elijah")
L_DEMO1 = (PM + "p1793804934091849", "Slack #2030-policy-engine-pm, 2026-11-04, first fact store demo")
L_AGILE = (PM + "p1793809954928479", "Slack #2030-policy-engine-pm, 2026-11-04, AgilePlace knowledge transfer")
L_INSCOPE_PM = (PM + "p1794239941709539", "Slack #2030-policy-engine-pm, 2026-11-09, InScope")
L_INSCOPE_ANS = (PM + "p1794245460114759", "Slack #2030-policy-engine-pm, 2026-11-09, Bhavin's answer")
# #2030-policy-engine-ux
L_FIGMA = (UX + "/p1792611228614039", "Slack #2030-policy-engine-ux, 2026-10-21, the Slice 1 Figma section")
L_COMPS_CH = (UX, "Slack #2030-policy-engine-ux (channel)")
L_COMPS_MSG = (UX + "/p1792416511009979", "Slack #2030-policy-engine-ux, 2026-10-19, Elijah's request")
L_POC_MSG = (UX + "/p1792678112012259", "Slack #2030-policy-engine-ux, 2026-10-22, Elijah's follow-up")
# #p1-pd-pm-all
L_INTRO = (PP + "p1793367542011789", "Slack #p1-pd-pm-all, 2026-10-30, KITT introduced")
L_NEBULA = (PP + "p1793376996179159", "Slack #p1-pd-pm-all, 2026-10-30, Nebula demo")
L_SKELETON = (PP + "p1793730271396049", "Slack #p1-pd-pm-all, 2026-11-03, skeleton application")
L_INSIGHT = (PP + "p1794233664251289", "Slack #p1-pd-pm-all, 2026-11-09, Insight Engine demo")
L_DANIEL = (PP + "p1794235512303379", "Slack #p1-pd-pm-all, 2026-11-09, Daniel")
L_DANIEL_REPLY = (PP + "p1794236435414859", "Slack #p1-pd-pm-all, 2026-11-09, Chris's reply")
# other channels
L_CATKEY_CH = (SK + "C0BUDV9H4R5", "Slack #p1-kitt-cat-key (channel)")
L_CATKEY_MSG = (SK + "C0BUDV9H4R5/p1791982989863049", "Slack #p1-kitt-cat-key, 2026-10-14")
L_SCOTTY = (SK + "C0C48SC94Q1/p1792684761448089", "Slack #scotty-ai-orchestration, 2026-10-22")
L_ARCH = ("file:reports/sections/2-slack.md", "Slack digest notes: #2030-policy-engine-arch")
# Teams
L_UI = ("https://graph.microsoft.com/v1.0/users/ab8fe3e0-011d-42fb-8e82-d6a8f09bcac1/onlineMeetings/MSphYjhmZTNlMC0wMTFkLTQyZmItOGU4Mi1kNmE4ZjA5YmNhYzEqMCoqMTk6bWVldGluZ19ZV0V3TmpOaE16VXRPVGN6T0MwMFpEQXdMV0UwWmpVdFl6bGtZMlZtTkRsbE16bGhAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWVdFd05qTmhNelV0T1Rjek9DMDBaREF3TFdFMFpqVXRZemxrWTJWbU5EbGxNemxoQHRocmVhZC52MqEw2TxmNWM0M2U1NS03YjlmLTQxZjYtOTVkYy1hNjM1NzdhNjMwZjMtMTc5MjU5MzIwNC1UcmFuc2NyaXB0VjLA/content", "Teams transcript: Policy Mgmt UI Walkthrough, 2026-10-21")
L_WEEKLY = ("https://graph.microsoft.com/v1.0/users/ab8fe3e0-011d-42fb-8e82-d6a8f09bcac1/onlineMeetings/MSphYjhmZTNlMC0wMTFkLTQyZmItOGU4Mi1kNmE4ZjA5YmNhYzEqMCoqMTk6bWVldGluZ19PREV3TWpGalpqRXRNMk0yWkMwME16WTBMV0V4TVRBdE9HSmpNbUU0TlRJelkyTmpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfT0RFd01qRmpaakV0TTJNMlpDMDBNelkwTFdFeE1UQXRPR0pqTW1FNE5USXpZMk5qQHRocmVhZC52MqEw2TxmNzZhZDQzMi1iNjRjLTQyYWEtOGJhMi0yZDNhNGM4MGEyMjQtMTc5MjU5NjY3OC1UcmFuc2NyaXB0VjLA/content", "Teams transcript: Weekly PM and KITT Dev Team, 2026-10-21")
L_D1022 = ("https://graph.microsoft.com/v1.0/users/21050fda-537f-431e-b8af-4b6d68025ca9/onlineMeetings/MSoyMTA1MGZkYS01MzdmLTQzMWUtYjhhZi00YjZkNjgwMjVjYTkqMCoqMTk6bWVldGluZ19Oak16TmpRMFl6Z3ROMk13WVMwMFpqVTRMV0l5TlRRdE1UZGtZekV5WlRFNE56RTVAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfTmpNek5qUTBZemd0TjJNd1lTMDBaalU0TFdJeU5UUXRNVGRrWXpFeVpURTROekU1QHRocmVhZC52MqEw2TxmNGY5NmM0Zi0zMzViLTRlMjItOTMyNy01OTMwOWJkNGE4ZWItMTc5MjY3NzY5OC1UcmFuc2NyaXB0VjLA/content", "Teams transcript: PI Weekly Demo, 2026-10-22")
L_D1029 = ("https://graph.microsoft.com/v1.0/users/21050fda-537f-431e-b8af-4b6d68025ca9/onlineMeetings/MSoyMTA1MGZkYS01MzdmLTQzMWUtYjhhZi00YjZkNjgwMjVjYTkqMCoqMTk6bWVldGluZ19Oak16TmpRMFl6Z3ROMk13WVMwMFpqVTRMV0l5TlRRdE1UZGtZekV5WlRFNE56RTVAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfTmpNek5qUTBZemd0TjJNd1lTMDBaalU0TFdJeU5UUXRNVGRrWXpFeVpURTROekU1QHRocmVhZC52MqEw2Tw4ZTY2YzU2YS04MGYzLTQ5MzMtOTk1MC00OTExOGYwZmExMWMtMTc5MzI4MjU0NC1UcmFuc2NyaXB0VjLA/content", "Teams transcript: PI Weekly Demo, 2026-10-29")
L_FACTREADER = ("https://graph.microsoft.com/v1.0/users/eace516d-c955-44df-92d3-72127b9f02fb/onlineMeetings/MSplYWNlNTE2ZC1jOTU1LTQ0ZGYtOTJkMy03MjEyN2I5ZjAyZmIqMCoqMTk6bWVldGluZ19aakEwTnpreU5tUXRNekU0WlMwME1EZzRMVGhoT0RBdFpEVTJaREUyTVdJME5tTXpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWmpBME56a3lObVF0TXpFNFpTMDBNRGc0TFRoaE9EQXRaRFUyWkRFMk1XSTBObU16QHRocmVhZC52MqEw2TxjMTcxZDliYi1kYzJhLTRjMWMtYWE4NS02YzBlNzViOWU1NDctMTc5MzgwNDYyNy1UcmFuc2NyaXB0VjLA/content", "Teams transcript: Factreader contract discussion, 2026-11-04")
L_D1105 = ("https://graph.microsoft.com/v1.0/users/21050fda-537f-431e-b8af-4b6d68025ca9/onlineMeetings/MSoyMTA1MGZkYS01MzdmLTQzMWUtYjhhZi00YjZkNjgwMjVjYTkqMCoqMTk6bWVldGluZ19Oak16TmpRMFl6Z3ROMk13WVMwMFpqVTRMV0l5TlRRdE1UZGtZekV5WlRFNE56RTVAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfTmpNek5qUTBZemd0TjJNd1lTMDBaalU0TFdJeU5UUXRNVGRrWXpFeVpURTROekU1QHRocmVhZC52MqEw2Tw4YzkwNDI2MS01NTBlLTQwOWQtYmRkOS1lZjQzYTYyY2FjNDctMTc5Mzg5MTAwOC1UcmFuc2NyaXB0VjLA/content", "Teams transcript: PI Weekly Demo, 2026-11-05")
L_C1028 = ("https://teams.cloud.microsoft/l/message/19:meeting_ODEwMjFjZjEtM2M2ZC00MzY0LWExMTAtOGJjMmE4NTIzY2Nj@thread.v2/1793201969762?context=%7B%22contextType%22%3A%22chat%22%7D", "Teams chat: Weekly PM and KITT Dev Team, 2026-10-28")
L_C1109A = ("https://teams.cloud.microsoft/l/message/19:meeting_NDE4ZmUyYjctYmFiOC00MzQ3LTg5MzMtNDFiYzMxMmU1ZDYy@thread.v2/1794235935903?context=%7B%22contextType%22%3A%22chat%22%7D", "Teams chat: KITT Chat, 2026-11-09, first message")
L_C1109B = ("https://teams.cloud.microsoft/l/message/19:meeting_NDE4ZmUyYjctYmFiOC00MzQ3LTg5MzMtNDFiYzMxMmU1ZDYy@thread.v2/1794236615774?context=%7B%22contextType%22%3A%22chat%22%7D", "Teams chat: KITT Chat, 2026-11-09, second message")
L_C1026 = ("https://teams.cloud.microsoft/l/message/19:meeting_NDE4ZmUyYjctYmFiOC00MzQ3LTg5MzMtNDFiYzMxMmU1ZDYy@thread.v2/1793023571476?context=%7B%22contextType%22%3A%22chat%22%7D", "Teams chat: KITT Chat, 2026-10-26")
L_CAL = ("file:reports/sections/3-teams.md", "Teams and calendar notes (calendar-only meetings)")
# GitHub
L_PR64 = ("https://github.com/ps-p0/Planview.Capabilities/pull/64", "Capabilities change #64")
L_PR67 = ("https://github.com/ps-p0/Planview.Capabilities/pull/67", "Capabilities change #67")
L_PR104 = ("https://github.com/ps-p0/Planview.Framework/pull/104", "Framework change #104")
L_PR10444 = ("https://github.com/pv-platforma/dovetail/pull/10444", "dovetail change #10444")
L_PR10531 = ("https://github.com/pv-platforma/dovetail/pull/10531", "dovetail change #10531")
L_PR10499 = ("https://github.com/pv-platforma/dovetail/pull/10499", "dovetail #10499")
L_PR10513 = ("https://github.com/pv-platforma/dovetail/pull/10513", "dovetail #10513")
L_PR10533 = ("https://github.com/pv-platforma/dovetail/pull/10533", "dovetail #10533")
L_PR10535 = ("https://github.com/pv-platforma/dovetail/pull/10535", "dovetail #10535")
L_PR10443 = ("https://github.com/pv-platforma/dovetail/pull/10443", "dovetail #10443")
L_COMMITS = ("file:reports/sections/4-github.md", "GitHub notes: commits and counts")

T_TEAMS = ("Teams, action item, demo", "Not stated in the sources")
T_KITT = ("KITT", "one of ten \"foundation capabilities\" teams")
T_FACTSTORE = ("fact store", "the one write-and-record system for platform data")
T_SLICE1 = ("Slice 1", "the first build: a policy check that finds initiatives with no linked outcome (the pages disagree on how many policies it has)")
T_INITIATIVE = ("initiative, outcome", "initiative: a work item; outcome: the result it should serve")
T_POLICY_ENGINE = ("Policy Engine", "if-then checks on portfolio data with an explained result")
T_FACT_READER = ("Fact Reader, Fact Writer", "the read door and write door to the Fact Store")
T_TENANT = ("tenant", "one customer in one environment")
T_REPO = ("repo", "a shared code folder (the page marks this wording as its own)")
T_PI = ("PI Weekly Demo, PI demo", "short for \"Portfolio Intelligence (2030) Weekly Demo\"")
T_ENRICH = ("Enrichment", "beside the Fact Reader in the read flow; nothing more stated")
T_GATEWAY = ("Gateway", "sits in front of KITT reads (Matrix team)")
T_AURORA = ("Aurora", "team: Ontology, Outcome Management; lead Viktor Gustafsson")
T_NEBULA = ("Nebula, Insight Engine", "Nebula is a team: Insight Engine, Ontology Mapping")
T_MATRIX = ("Matrix, Gateway", "a team: Gateway, REST API and MCP; its Gateway sits in front of KITT reads")
T_ARROW = ("Arrow", "a team: Ingestion, Arrow Flight; Enrichment")
T_LLM = ("LLM", "an AI language model (wording mine, on the page)")
T_PR = ("PR, pull request", "a pull request, a proposed code change (wording mine, on the page)")
T_MERGED = ("merged", "Not stated in the sources")

SLIDES = [
    {"id": "f1", "style": "key-concept", "content": True,
     "where": "Part 2 · Last 30 days: 2026-10-11 to 2026-11-10",
     "title": "What did the team's own chat say it was building and deciding?",
     "context": ("These are six messages from #team-kitt, the team's private Slack chat channel, dated 2026-10-22 to "
                 "2026-11-05. How the messages connect to each other is not stated in the sources. (summary)"),
     "points": [
         {"date": "2026-10-22", "label": "The name in Slack",
          "text": "Josh Bush wrote that the team is calling it the \"fact store\"; the sources also use \"mutation store\" and \"master store\", and the Confluence pages read do not state a rename. (summary)",
          "quote": "also, we're calling it the fact store", "by": "Josh Bush, 2026-10-22",
          "link": L_NAME},
         {"date": "2026-10-22", "label": "Four branches posted",
          "text": "Ryan Niemeyer posted four branches, named Framework, Capabilities, policy-playground and Runtime, that hold the current fact store work. (summary)",
          "quote": "Branches from our current state:", "by": "Ryan Niemeyer, 2026-10-22",
          "plain": "In everyday words: Ryan was showing where the current fact store work sits, in four named branches. (summary)",
          "link": L_BRANCH},
         {"date": "2026-10-26", "label": "Backend to-dos from Shawn Lacroix",
          "text": "Shawn Lacroix listed backend to-dos: DynamoDB for the store, the reader hitting the database directly, policy APIs as a thin Gateway wrapper, and moving policy evaluation to the new repo. (summary)",
          "quote": "make the reader hit db directly and not grpc", "by": "Shawn Lacroix, 2026-10-26",
          "plain": "In everyday words: the reader (what that is is not stated in the sources) should get data straight from the database and not through gRPC. (summary)",
          "link": L_TODO},
         {"date": "2026-10-27", "label": "What the Policy Engine is responsible for",
          "text": "Josh Bush described what the Policy Engine is responsible for, and added that it also creates schedules for running the rules. (summary)",
          "quote": "creating rules and making sure that we have local copies of the data", "by": "Josh Bush, 2026-10-27",
          "plain": "In everyday words: the Policy Engine makes the rules and keeps its own copies of the data. (summary)",
          "link": L_JOSH},
         {"date": "2026-11-03", "label": "Ryan Niemeyer's notes for the next week",
          "text": "Ryan Niemeyer's end-of-week notes list what to do next week: review fact contracts (register, write, read, errors), reading at a snapshot id, policy run columns, whether to keep eventing, and running policy evaluation every 24 hours. (summary)",
          "quote": "policy evaluation - just run 24 hours instead of eventing initiating schedule", "by": "Ryan Niemeyer, 2026-11-03",
          "plain": "In everyday words: Ryan's note says to run the policy checks every 24 hours rather than have \"eventing\" start a schedule. (summary)",
          "link": L_RYAN},
         {"date": "2026-11-05", "label": "Estate id: reportedly a no from architecture",
          "text": "Josh Bush wrote that it sounds like \"estate id is a no go from architecture\" (\"tentant\" is struck through in his message); the page says architecture reportedly rejected the estate id in the fact identity. The earlier summary said the type was \"a maybe\"; a later check found that is not in this message but in Ryan Niemeyer's 2026-11-03 notes: \"estate, type in the identity (wait on architecture meeting on Tuesday)\". (summary)",
          "plain": "In everyday words: Josh reported that it sounds as if architecture has said no to the estate id. (summary)",
          "links": [L_ESTATE, L_RYAN]},
     ],
     "terms": [
         ("#team-kitt", "the team's private Slack chat channel (the page calls a Slack channel \"a private Slack chat channel\", wording its own)"),
         T_FACTSTORE,
         ("mutation store", "KITT's area name on the org page; only Slack says Fact Store is its new name"),
         ("master store, backend, API, wrapper, the reader, policy evaluation, policy APIs", "Not stated in the sources"),
         ("branch", "Not stated in the sources"),
         ("Framework, Capabilities", "back-end code (Squire's repo list; labels marked guesses)"),
         ("policy-playground, Runtime", "named as KITT repos on Squire's list; policy-playground is labelled front end, a marked guess"),
         T_REPO,
         ("DynamoDB", "named on the design page as a candidate for the metadata store; Shawn's to-do says only \"the store\""),
         ("Gateway", "Not stated what Shawn meant; the Matrix team's Gateway sits in front of KITT reads"),
         T_POLICY_ENGINE,
         ("gRPC", "Not stated in the sources"),
         ("snapshot id", "a version is a snapshot id, so it jumps (not 1, 2, 3), and facts changed together share it"),
         ("fact contracts, eventing, fact identity, policy run columns", "Not stated in the sources"),
         ("estate id", "Not stated in the sources; the page puts \"tenant\" beside it"),
         T_TENANT,
         ("architecture", "Not stated in the sources who or what this means; Ryan's note mentions an \"architecture meeting on Tuesday\""),
     ],
     "sources": [L_NAME, L_BRANCH, L_TODO, L_JOSH, L_RYAN, L_ESTATE]},

    {"id": "f2", "style": "comparison", "content": True,
     "where": "Part 2 · Last 30 days: 2026-10-11 to 2026-11-10",
     "title": "How many policies is the first build, Slice 1, meant to have?",
     "context": ("Three sources in this window give different counts: two hardcoded policies (Slack, 2026-10-21), \"only one policy\" "
                 "(Teams, 2026-10-21) and four checks (Slack, 2026-10-28). The sources give different counts; this deck does not pick one. (summary)"),
     "points": [
         {"label": "Two hardcoded policies (Slack, 2026-10-21)",
          "text": "Bhavin Patel wrote that Slice 1 has two hardcoded policies: an initiative with no outcome, and an outcome with no initiatives. (summary)",
          "quote": "2 Hardcoded policies for the slice 1", "by": "Bhavin Patel, 2026-10-21",
          "plain": "In everyday words: Bhavin's reason was that both objects must be checked the other way round, so there are two policies for two objects. (summary)",
          "link": L_HARD},
         {"label": "One policy for now (Teams, 2026-10-21)",
          "text": "In the weekly PM and KITT meeting, the team agreed to treat Slice 1 as one outcome-alignment policy for now. Action item: Bhavin to check with Erik Peterson about the other direction. (summary)",
          "quote": "just consider there is only one policy.", "by": "Bhavin Patel, Teams, 2026-10-21",
          "link": L_WEEKLY},
         {"label": "Four checks (Slack, 2026-10-28)",
          "text": "Bhavin wrote \"In Slice 1 we have following Policies checks:\" and listed four; checks 3 and 4 are Forecast Cost Variance and Critical Resource Over-allocation. Elijah Manor disputed that 3 and 4 were ever in Slice 1. Bhavin replied that they were not in Slice 1 and that he added them after the UI walkthrough meeting; Elijah had asked whether they were stretch goals. (summary)",
          "plain": "In everyday words: Bhavin introduced a list of four policy checks as Slice 1, the first build. (summary)",
          "links": [L_FOUR, L_FOUR_REPLY]},
     ],
     "axis": "How many policy checks belong in Slice 1: one, two or four.",
     "terms": [
         T_SLICE1, T_INITIATIVE, T_KITT, ("PM", "Not stated in the sources"),
         ("policy", "if-then checks on portfolio data with an explained result (the Policy Engine's meaning)"),
         ("hardcoded", "Not stated in the sources"),
         ("outcome-alignment policy", "Not stated in the sources beyond the Slice 1 definition above"),
         ("stretch goals", "in Elijah's words, ones to do \"if we have bandwidth and that data is available\""),
         ("UI walkthrough", "Not stated which meeting; a Teams meeting on 2026-10-21 is titled \"Policy Mgmt. - UI Walkthrough with Design Team\""),
         ("Forecast Cost Variance, Critical Resource Over-allocation", "Not stated in the sources"),
         ("Erik Peterson", "Not stated in the sources who he is in KITT's work"),
     ],
     "sources": [L_HARD, L_WEEKLY, L_FOUR, L_FOUR_REPLY]},

    {"id": "f3", "style": "key-concept", "content": True,
     "where": "Part 2 · Last 30 days: 2026-10-11 to 2026-11-10",
     "title": "What happened with the policy screens and the design meetings?",
     "context": ("These six items run from the design files (2026-10-19) to the weekly demo (2026-10-22). The 2026-10-21 weekly meeting planned "
                 "what to show at the next morning's demo, and on 2026-10-22 Bhavin showed the policy screens at the weekly demo. (summary)"),
     "points": [
         {"date": "2026-10-19", "label": "Elijah asks for the Figma comps",
          "text": "Elijah Manor asked for the Figma comps ahead of the Wednesday policy-management meeting. A later check found that on 2026-10-22 he wrote that the earlier POC was from before \"our meeting yesterday\". (summary)",
          "quote": "would it be possible to share the figma comps in advance", "by": "Elijah Manor, 2026-10-19",
          "plain": "In everyday words: Elijah asked for the Figma comps to be shared before the meeting. (summary)",
          "links": [L_COMPS_CH, L_COMPS_MSG, L_POC_MSG]},
         {"date": "2026-10-21", "label": "Slice 1 Figma section published",
          "text": "Kaitlin Noonan published the focused Slice 1 Figma section, with notes on main screens, evaluations and states. (summary)",
          "quote": "I've created the focused section for slice 1", "by": "Kaitlin Noonan, 2026-10-21",
          "plain": "In everyday words: Kaitlin said she had created the focused Figma section for the first build. (summary)",
          "link": L_FIGMA},
         {"date": "2026-10-21", "label": "UI walkthrough with the design team",
          "text": "Design showed the policy screens; most of it is past Slice 1. (summary)",
          "quote": "Right, because it's hard-coded, there's no way to create a new one.", "by": "Elijah Manor, Teams, 2026-10-21",
          "plain": "In everyday words: Elijah said that because it is hard-coded there is no way to create a new one (what hard-coded means is not stated in the sources). (summary)",
          "link": L_UI},
         {"date": "2026-10-21", "label": "Decision and action items from the walkthrough",
          "text": "Decision: new versions, notify-when-complete and create-policy are past Slice 1; Bhavin said \"No, this is not in the slice one.\" Action items: design to build a Slice 1-only version plus a \"future vision\" section; Bhavin to try another policy example; the \"Last synced\" button to be removed. Open, not settled: policy IDs as prefixed text or as a number. (summary)",
          "plain": "In everyday words: Bhavin said that this is not part of the first build, Slice 1. (summary)",
          "link": L_UI},
         {"date": "2026-10-21", "label": "Show what exists now",
          "text": "In the weekly PM and KITT meeting the team decided to show what exists now at the next morning's PI demo; Bhavin records it and talks over it. (summary)",
          "quote": "You show this and then you show the real thing later and then you've shown progress.", "by": "Josh Bush, Teams, 2026-10-21",
          "link": L_WEEKLY},
         {"date": "2026-10-22", "label": "Weekly demo of the policy screens",
          "text": "Bhavin showed the policy screens at the Portfolio Intelligence (2030) Weekly Demo. (summary)",
          "quote": "just a big thanks to Kit Dev team and the UI team to make this happen that quickly.", "by": "speaker not named in the notes, Teams, 2026-10-22",
          "plain": "In everyday words: the speaker thanked the \"Kit Dev team\" (the notes' spelling) and the UI team for doing this so quickly. (summary)",
          "link": L_D1022},
     ],
     "terms": [
         T_KITT, ("Figma, comps, evaluations, states", "Not stated in the sources"),
         ("POC", "Not stated in the sources"),
         T_SLICE1,
         ("hardcoded", "Not stated in the sources"),
         ("UI", "Not stated in the sources"),
         ("policy ID", "Not stated in the sources"),
         ("Last synced button", "Not stated in the sources"),
         ("future vision", "a section the design team was asked to add; nothing more is stated"),
         T_PI,
         ("Wednesday policy-management meeting", "Not stated in the sources which meeting this was"),
         ("Last synced, notify-when-complete, create-policy, prefixed text, versions, policy example", "Not stated in the sources"),
         ("hard-coded", "Not stated in the sources"),
         ("PM", "Not stated in the sources"), ("Kit Dev team", "Not stated in the sources"),
     ],
     "sources": [L_COMPS_CH, L_COMPS_MSG, L_POC_MSG, L_FIGMA, L_UI, L_WEEKLY, L_D1022]},

    {"id": "f4", "style": "key-concept", "content": True,
     "where": "Part 2 · Last 30 days: 2026-10-11 to 2026-11-10",
     "title": "Which other teams asked about or used the Fact Store this month?",
     "context": ("These seven dated items show teams outside KITT asking about, seeing or building on the Fact Store or its reader. The 2026-10-29 demo "
                 "promised a meeting with Elijah's team about the fact reader, and the 2026-11-04 Factreader contract discussion is that meeting. (summary)"),
     "points": [
         {"date": "2026-10-22", "label": "Aurora's dependency",
          "text": "Aurora asked when it could read and write. Its message says: \"we have a very clear dependency on Fact Store.\" The words are Viktor Gustafsson's, pasted by Elijah. (summary)",
          "plain": "In everyday words: the message says Aurora relies on the Fact Store. (summary)",
          "link": L_AURORA},
         {"date": "2026-10-29", "label": "Enrichment team to meet KITT",
          "text": "At the PI Weekly Demo, where KITT was not a presenter, the Enrichment team said it would meet KITT about the fact reader and policy governance. (summary)",
          "quote": "we will have a meeting with Elijah and team for fact reader", "by": "Sudheera Ravichettu, Teams, 2026-10-29",
          "link": L_D1029},
         {"date": "2026-10-30", "label": "KITT introduced to other developers",
          "text": "Ryan Niemeyer introduced KITT to other developers. (summary)",
          "quote": "Our team (KITT) is building the fact (mutation) store and policy functionality.", "by": "Ryan Niemeyer, 2026-10-30",
          "plain": "In everyday words: Ryan told other developers that KITT is building the Fact Store, which the team also calls the mutation store, and the features for policies. (summary)",
          "link": L_INTRO},
         {"date": "2026-11-04", "label": "First demo to another team",
          "text": "Elijah Manor wrote that this was the first time the fact store had been shown to any other team. An earlier note named Arrow and Enrichment as that team; a later check did not find that in the message, so it is unverified. (summary)",
          "quote": "this is the first time we have shown the fact store to any other team", "by": "Elijah Manor, 2026-11-04",
          "link": L_DEMO1},
         {"date": "2026-11-04", "label": "Factreader contract discussion",
          "text": "Josh Bush and Shawn Lacroix walked the Enrichment team through the fact reader. Josh Bush said \"I don't think that we need enrichment from you at the moment.\" The notes also record that policies are only evaluated on a 24-hour cadence (speaker not named). (summary)",
          "plain": "In everyday words: Josh said he does not think KITT needs enrichment from the Enrichment team right now (what enrichment is is not stated in the sources). (summary)",
          "link": L_FACTREADER},
         {"date": "2026-11-04", "label": "Who owns the API is unsettled",
          "text": "Shawn Lacroix described the plan that each capability exposes a REST module that the gateway loads. Dhiraj Kumar said the Matrix team owns the REST API, MCP tool and identity translation for initiatives (initiative: a work item); Josh said it was unsettled. Action items: the Enrichment team to talk to Daniel (an architect, per the Teams notes) \"tomorrow\", and another meeting once KITT knows what policy data needs enrichment. (summary)",
          "link": L_FACTREADER},
         {"date": "2026-11-05", "label": "Matrix gateway demo",
          "text": "At the PI Weekly Demo, the Matrix team showed a generic create, read, update and delete API that calls the fact reader and writer (in memory for now, per the Teams notes). The notes do not say whether KITT people attended. (summary)",
          "quote": "So that's the reason why we wanted to go ahead with path 1 to start with.", "by": "Priyanka Ghosh, Teams, 2026-11-05",
          "plain": "In everyday words: Priyanka Ghosh explained why \"we\" began with the first of two routes (who \"we\" is is not stated in the sources). (summary)",
          "link": L_D1105},
     ],
     "terms": [
         T_AURORA, T_FACTSTORE, ("Fact Reader, Fact Writer, Enrichment", "read and write doors to the Fact Store; Enrichment: beside the Fact Reader in the read flow, nothing more stated"), T_PI, T_MATRIX, T_ARROW,
         ("mutation store", "KITT's area name on the org page; only Slack says Fact Store is its new name"),
         ("policy governance", "Not stated in the sources"),
         ("24-hour cadence", "Not stated in the sources"),
         ("REST module, REST API, API, MCP tool, identity translation, SDK", "Not stated in the sources"),
         ("capability", "Not stated in the sources"),
         ("path 1, path 2", "path 1: direct to the fact reader and writer; path 2: a registered SDK per capability"),
         
     ],
     "sources": [L_AURORA, L_D1029, L_INTRO, L_DEMO1, L_FACTREADER, L_D1105]},

    {"id": "f5", "style": "key-concept", "content": True,
     "where": "Part 2 · Last 30 days: 2026-10-11 to 2026-11-10",
     "title": "What did other teams' demos and open questions raise for KITT?",
     "context": ("Some of these are other teams' demos (2026-10-30 to 2026-11-09) and some are questions KITT members asked on 2026-11-09. "
                 "Under Daniel Rubinstein's message, Chris Hennig replied that the Insight Engine will use Enrichment to fetch initiatives. "
                 "Other links between the items are not stated in the sources. (summary)"),
     "points": [
         {"date": "2026-10-30", "label": "Nebula demo on who may see an insight",
          "text": "At a Nebula team demo, Chris Hennig described the plan for checking access before showing insights: a system token, insights tagged with the entities they came from, and an insight shown only if the user can access all of them. (summary)",
          "quote": "only show someone an insight if they have access", "by": "Chris Hennig, 2026-10-30",
          "link": L_NEBULA},
         {"date": "2026-11-03", "label": "A small group to build a skeleton application",
          "text": "Chris Mobley announced a small cross-team group (November 4 to 13) to get a skeleton end-to-end application running. (summary)",
          "quote": "getting a \"skeleton\" application up and running by the end of next week", "by": "Chris Mobley, 2026-11-03 (as shown in the Slack note)",
          "link": L_SKELETON},
         {"date": "2026-11-09", "label": "Insight Engine demo",
          "text": "The Insight Engine demo uses embeddings to cut the number of LLM calls for suggested links between initiatives and outcomes. (summary)",
          "quote": "comparing embeddings of the outcomes and initiatives", "by": "Chris Hennig, 2026-11-09",
          "plain": "In everyday words: the demo compares the outcomes and the initiatives using embeddings, so it makes fewer calls to a language model when suggesting links. (summary)",
          "link": L_INSIGHT},
         {"date": "2026-11-09", "label": "Daniel Rubinstein thinks the intent was Enrichment instead of Fact Reader",
          "text": "Daniel Rubinstein wrote \"I think the intent was to use Enrichment instead of Fact Reader\". Chris Hennig replied that the Insight Engine will use Enrichment to fetch the initiatives, and the fact writer and reader to write and read the insights themselves. (summary)",
          "links": [L_DANIEL, L_DANIEL_REPLY]},
         {"date": "2026-11-09", "label": "Does the Insight Engine demo overlap the Policy Engine?",
          "text": "Shawn Lacroix questioned whether the Insight Engine demo overlaps the Policy Engine's job. (summary)",
          "quote": "Seems to be doing what the policy engine's job is?", "by": "Shawn Lacroix, 2026-11-09",
          "plain": "In everyday words: Shawn asked whether the demo is already doing the Policy Engine's job. (summary)",
          "link": L_INSIGHT_Q},
         {"date": "2026-11-09", "label": "Eric Totte on what InScope means (team chat)",
          "text": "Eric Totte wrote \"Think I've drilled down the Initiative.InScope mystery into PM's disagreeing and need to talk to each other.\" A later check found the five replies were about policy retention, not InScope. (summary)",
          "links": [L_INSCOPE_K, L_RETENTION]},
         {"date": "2026-11-09", "label": "Eric Totte on what InScope means (PM channel)",
          "text": "Eric Totte asked how InScope is defined for initiatives, and whether it is a user or system determined field. A later read of the thread found Bhavin saying the in-scope flag is managed at initiative level in the estate-level products; Eric said in scope will be a mapping from the estate product that Nebula supplies, and Bhavin replied \"Correct!\". (summary)",
          "links": [L_INSCOPE_PM, L_INSCOPE_ANS, L_INSCOPE_MAP, L_INSCOPE_OK]},
     ],
     "terms": [
         T_NEBULA,
         ("insight, entities, tagged, mapping, flag, field, retention", "Not stated in the sources"),
         ("#p1-pd-pm-all, #team-kitt, #2030-policy-engine-pm", "private Slack chat channels"),
         ("skeleton application, end-to-end", "Not stated in the sources"),
         ("embeddings", "Not stated in the sources"), T_LLM, T_ENRICH, T_FACT_READER, T_POLICY_ENGINE, T_INITIATIVE,
         ("ontology router", "Not stated in the sources"),
         ("InScope", "Not stated in the sources"),
         ("PM", "Not stated in the sources"), ("estate-level products", "Not stated in the sources"),
         ("system token", "Not stated in the sources"),
     ],
     "sources": [L_NEBULA, L_SKELETON, L_INSIGHT, L_DANIEL, L_DANIEL_REPLY, L_INSIGHT_Q,
                 L_INSCOPE_K, L_RETENTION, L_INSCOPE_PM, L_INSCOPE_ANS, L_INSCOPE_MAP, L_INSCOPE_OK]},

    {"id": "f6", "style": "key-concept", "content": True,
     "where": "Part 2 · Last 30 days: 2026-10-11 to 2026-11-10",
     "title": "What do the meeting chats and the calendar show about how the team works week to week?",
     "context": ("These are a Slack request, tasks and chat lines from meetings with no transcript, and a calendar listing. For the chat-only meetings, "
                 "the sources say chat lines are not a record of what was decided aloud. (summary)"),
     "points": [
         {"label": "A weekly call (Slack, 2026-10-13)",
          "text": "Bhavin Patel asked for a weekly 30-minute PM-Dev call (Wednesdays) on ongoing work and Q&A. (summary)",
          "link": L_CALL},
         {"label": "KITT Chat (Teams, 2026-10-26)",
          "text": "No transcript; chat only. Eric Totte shared the Confluence folder where other teams post low-level designs. (summary)",
          "quote": "Looks like other teams are updating here, once we settle on any contracts, etc.", "by": "Eric Totte, Teams chat, 2026-10-26",
          "plain": "In everyday words: Eric pointed out that other teams are updating the folder, and mentioned settling on contracts. (summary)",
          "link": L_C1026},
         {"label": "A missing capability (Teams chat, 2026-10-28)",
          "text": "No transcript; meeting chat only. Darren Martin wrote: (summary)",
          "quote": "We aren't missing just the data, we are missing the capability that provides it from the architecture.", "by": "Darren Martin, Teams chat, 2026-10-28",
          "plain": "In everyday words: Darren wrote that what is missing is not only data but the capability, from the architecture, that provides it. (summary)",
          "link": L_C1028},
         {"label": "No weekly grooming meeting yet (Teams chat, 2026-10-28)",
          "text": "In the same chat, Bhavin held off on setting up a weekly grooming meeting for now and said let's keep the weekly team meeting on the schedule. (summary)",
          "link": L_C1028},
         {"label": "AgilePlace knowledge transfer (Slack, 2026-11-04)",
          "text": "Elijah Manor wrote that \"we've been tasked (starting today)\" to help with knowledge transfer of AgilePlace information to the team in the CIC who is taking over. (summary)",
          "link": L_AGILE},
         {"label": "Someone to dig into policy (KITT Chat, 2026-11-09)",
          "text": "No transcript; meeting chat only. Elijah Manor raised having someone dig into policy work. (summary)",
          "quote": "If we have bandwidth for someone to dig into policy stuff that would prob make Bhavin happy", "by": "Elijah Manor, Teams chat, 2026-11-09",
          "plain": "In everyday words: Elijah said that if someone has spare time (\"bandwidth\"), having them dig into policy work would probably make Bhavin happy. (summary)",
          "link": L_C1109A},
         {"label": "Another meeting with Daniel (KITT Chat, 2026-11-09)",
          "text": "In the same chat, Elijah offered to make another meeting with Daniel this week. This was proposed in the chat, not agreed. (summary)",
          "link": L_C1109B},
         {"label": "Calendar only",
          "text": "Governance Quick Sync on 10-14, 10-21 and 10-28 was cancelled each time. LearnKit sessions (10-16, 10-23, 10-30, 11-06) are weekly learning sessions, not project meetings. KITT Chat on 11-02 and the Weekly meetings on 10-14 and 11-04 have no transcript. A later check did not find the 11-02 KITT Chat in its calendar listing and did not re-check it. (summary)",
          "quote": "We have stuff to do. This was intended for when we didn't have stuff to do :)", "by": "calendar text",
          "link": L_CAL},
     ],
     "terms": [
         ("PM-Dev call, bandwidth", "Not stated in the sources"),
         ("architecture", "Not stated in the sources"), ("Daniel", "an architect in the 11-04 notes; which Daniel here is not stated"),
         T_KITT, ("#2030-policy-engine-pm, #team-kitt", "private Slack chat channels"),
         ("Confluence", "the company wiki (the page's wording)"),
         ("low-level designs, contracts", "Not stated in the sources"),
         ("capability", "Not stated in the sources"),
         ("grooming", "Not stated in the sources"),
         ("AgilePlace, CIC", "Not stated in the sources"),
         ("knowledge transfer", "Not stated in the sources"),
         ("transcript", "Not stated in the sources"),
         ("Governance Quick Sync", "Not stated in the sources beyond its cancellations"),
         ("Calendar only", "a calendar entry exists but no transcript or chat was read"),
         ("LearnKit", "weekly learning sessions (not project meetings)"),
     ],
     "sources": [L_CALL, L_C1026, L_C1028, L_AGILE, L_C1109A, L_C1109B, L_CAL]},

    {"id": "f7", "style": "key-concept", "content": True,
     "where": "Part 2 · Last 30 days: 2026-10-11 to 2026-11-10",
     "title": "Which chat channels had no work discussion in this window?",
     "context": ("Of the seven Slack channels checked, three produced no work discussion in the window: one returned no messages, one held only check-in chatter, "
                 "and one held no topic discussion, only join notices, its being made public and one video post with no text. How they relate to KITT's work is not stated in the sources. (summary)"),
     "points": [
         {"label": "#2030-policy-engine-arch",
          "text": "No messages returned for the window; an empty result, no error. (summary)",
          "link": L_ARCH},
         {"label": "#p1-kitt-cat-key",
          "text": "Only check-in chatter (greetings, lunch, out-of-office) in the window; no work topics. (summary)",
          "quote": "Half day for flight to Chicago. Returning 10/21", "by": "andre.richardson, 2026-10-14",
          "links": [L_CATKEY_CH, L_CATKEY_MSG]},
         {"label": "#scotty-ai-orchestration",
          "text": "No topic discussion; the channel was made public on 2026-10-22, and on 2026-10-27 Jordi posted a video, no text, with reactions. A related message in #team-kitt on 2026-10-27 has Eric Totte writing \"fyi - Scotty does factor into our monthly token budget.\" (summary)",
          "quote": "made this channel *public*", "by": "slackbot, 2026-10-22",
          "links": [L_SCOTTY, L_SCOTTY_VIDEO, L_SCOTTY_TOKEN]},
     ],
     "terms": [
         ("Slack channel", "a Slack chat channel; #scotty-ai-orchestration is public, the other two are private"),
         ("Scotty", "Not stated in the sources"),
         ("token budget", "Not stated in the sources"),
         ("slackbot", "Not stated in the sources"),
     ],
     "sources": [L_ARCH, L_CATKEY_CH, L_CATKEY_MSG, L_SCOTTY, L_SCOTTY_VIDEO, L_SCOTTY_TOKEN]},

    {"id": "f8", "style": "key-concept", "content": True,
     "where": "Part 2 · Last 30 days: 2026-10-11 to 2026-11-10",
     "title": "What proposed code changes did the team and others make?",
     "context": ("Framework #104 and Capabilities #64 were both merged on 2026-11-06, and a file in #64 states that the Framework version it uses is the first "
                 "with the storage engine from #104. Neither description names the other. (summary)"),
     "points": [
         {"label": "Capabilities #64 (pv-slacroix)",
          "text": "\"Initial factstore and early policy work\", created 2026-11-05 and merged 2026-11-06; approved by dmartin-planview, pv-rniemeyer and vrimkus. The description says it is far from complete: no tests, primary keys not correct, hardcoded policy. A link between the login pv-slacroix and the name Shawn Lacroix is not confirmed. (summary)",
          "link": L_PR64},
         {"label": "Capabilities #67 (dmartin-planview)",
          "text": "\"Fix review findings on the fact store and policy engine (#64)\", created and closed 2026-11-06, not merged; it fixes four Copilot review comments on #64. (summary)",
          "link": L_PR67},
         {"label": "Framework #104 (pv-slacroix)",
          "text": "\"Add the storage engine for the fact store\", created 2026-11-04 and merged 2026-11-06: the write path, the reader's server side, per-tenant id blocks and the DynamoDB metadata store. Approved by stp-pv, pv-rniemeyer and dmartin-planview. (summary)",
          "link": L_PR104},
         {"label": "dovetail #10444 (Ryan Baumgardner)",
          "text": "\"feat(PI): initial policy api and ui scaffolding with policy grid\", created 2026-10-27 and merged 2026-11-09: the first data model for policies, a local-only call to get all policies, and the first screen with the policy grid. Which server answers that call is not stated. (summary)",
          "link": L_PR10444},
         {"label": "dovetail #10531 (Ryan Baumgardner)",
          "text": "\"feat(PI): adds initial policy toolbar and filter\", created 2026-11-09 and still open. (summary)",
          "link": L_PR10531},
         {"label": "Commits on each default branch",
          "text": "In the window: Capabilities 43 (1 by pv-slacroix), Framework 83 (1 by pv-slacroix), and 4 touching projects/PI in dovetail (2 dawik, 1 pv-rbaumgardner, 1 PushkarChandPlanView). A later check found 60 pull requests created in Capabilities and 65 in Framework, by many authors; this list is only the team's. (summary)",
          "link": L_COMMITS},
         {"label": "Other authors' dovetail changes",
          "text": "Context, not named team members: #10443, #10499, #10513, #10533 and #10535, listed on the page under Outcome Tracking. (summary)",
          "links": [L_PR10443, L_PR10499, L_PR10513, L_PR10533, L_PR10535]},
     ],
     "terms": [
         T_PR, T_MERGED, T_REPO, T_FACT_READER, T_FACTSTORE, T_POLICY_ENGINE,
         ("storage engine, primary keys, hardcoded", "Not stated in the sources"),
         ("approved, created, open, closed, API, UI, data model, scaffolding, feat(PI), default branch", "Not stated in the sources"),
         ("pv-slacroix, dmartin-planview and the other logins", "GitHub login names; matched to a person only where the profile shows it"),
         ("Framework, Capabilities", "back-end code (Squire's repo list; labels marked guesses)"),
         ("dovetail", "front-end code (Squire's repo list; label marked a guess)"),
         ("write path, reader's server side", "Not stated in the sources"),
         ("per-tenant id blocks", "Not stated in the sources"),
         T_TENANT,
         ("metadata store", "tracks which tenant lives in which data store"),
         ("DynamoDB", "named as a candidate on the design page; the change description says the metadata store is on DynamoDB"),
         ("Copilot review comments", "Not stated in the sources"),
         ("projects/PI, Outcome Tracking, grid, toolbar, filter", "Not stated in the sources"),
         ("pv-slacroix and other logins", "GitHub user names; a login is matched to a name only where the GitHub profile shows it"),
     ],
     "sources": [L_PR64, L_PR67, L_PR104, L_PR10444, L_PR10531, L_COMMITS, L_PR10443, L_PR10499, L_PR10513, L_PR10533, L_PR10535]},
]


# ---- split slides so each fits the client's two screen sizes (BRIEF "fit"); same points, same words ----
def _blob(pts, extra=""):
    ks = ("label", "text", "quote", "plain", "by")
    links = " ".join(u[1] for p in pts for u in ([p["link"]] if "link" in p else []) + p.get("links", []))
    return " ".join(" ".join(str(p.get(k, "")) for k in ks) for p in pts).lower() + " " + links.lower() + " " + extra.lower()


def _split(sl, chunks):
    out = []
    for new_id, title, ctx, idx in chunks:
        pts = [sl["points"][i] for i in idx]
        blob = _blob(pts, new_id + ' ' + title + ' ' + ctx)
        terms = [t for t in sl["terms"] if any((w.strip().lower() in blob) if len(w.strip()) > 3 else bool(__import__("re").search(r"\b" + w.strip().lower() + r"\b", blob)) for w in t[0].split(","))]
        vis = (title + " " + ctx + " " + blob).lower()
        terms = [(", ".join(w2 for w2 in [x.strip() for x in w.split(",")] if w2.lower() in vis or w2.lower().rstrip("s") in vis), m) for w, m in terms]
        terms = [(w, m) for w, m in terms if w]
        ns = [w for w, m in terms if m == 'Not stated in the sources']
        terms = [x for x in terms if x[1] != 'Not stated in the sources'] + ([(', '.join(ns), 'Not stated in the sources')] if ns else [])
        seen, srcs = set(), []
        for p in pts:
            for u in ([p["link"]] if "link" in p else []) + p.get("links", []):
                if u[0] not in seen:
                    seen.add(u[0]); srcs.append(u)
        pts = [dict(p, label=(p['date'] + ' · ' + p['label']) if 'date' in p else p['label']) for p in pts]
        sty = sl['style'] if sl['style'] == 'comparison' else ('key-concept' if new_id in ('f8a', 'f8b') else ('four-column-process' if len(pts) == 4 else 'numbered-process'))
        d = dict(sl, style=sty, id=new_id, title=title, context=ctx, points=pts, terms=terms, sources=srcs)
        out.append(d)
    return out


_W = "Part 2 · Last 30 days: 2026-10-11 to 2026-11-10"
SPLITS = {
    "f1": [("f1a", "What did the team's own chat say about the name and the backend work?",
            "These three messages from #team-kitt, the team's private Slack chat channel, are dated 2026-10-22 to 2026-10-26. How they connect is not stated in the sources. (summary)", [0, 1, 2]),
           ("f1b", "What did the team's own chat say about the Policy Engine, next-week notes and the estate id?",
            "These three messages from #team-kitt are dated 2026-10-27 to 2026-11-05. How they connect is not stated in the sources. (summary)", [3, 4, 5])],
    "f3": [("f3a", "What happened with the Figma designs and the walkthrough of the policy screens?",
            "These three items are dated 2026-10-19 to 2026-10-21; one also uses a 2026-10-22 message. Links between them are not stated in the sources. (summary)", [0, 1, 2]),
           ("f3b", "What was decided at the walkthrough and the weekly meeting, and what was shown at the weekly demo?",
            "The 2026-10-21 weekly meeting planned what to show at the next morning's demo. By the dates, that is the 2026-10-22 Weekly Demo, where Bhavin showed the policy screens. How the walkthrough decisions connect to these is not stated in the sources. (summary)", [3, 4, 5])],
    "f4": [("f4a", "Which other teams asked about, saw or were told about the Fact Store?",
            "Four dated items about the Fact Store and teams outside KITT; no other link is stated in the sources. (summary)", [0, 1, 2, 3]),
           ("f4b", "What came out of the Factreader contract discussion and the Matrix demo?",
            "At the 2026-10-29 demo, Sudheera Ravichettu said the Enrichment team would meet KITT about the fact reader; the 2026-11-04 Factreader contract discussion is that meeting (per the Teams notes). How the Matrix demo connects is not stated in the sources. (summary)", [4, 5, 6])],
    "f5": [("f5a", "What was shown or announced in #p1-pd-pm-all?",
            "These three items are from the #p1-pd-pm-all channel, dated 2026-10-30 to 2026-11-09. How they connect is not stated in the sources. (summary)", [0, 1, 2]),
           ("f5b", "What was said on 2026-11-09 about initiatives, the Insight Engine and InScope?",
            "Under Daniel Rubinstein's message, Chris Hennig replied about how the Insight Engine will get initiatives and write insights; other links are not stated in the sources. (summary)", [3, 4, 5, 6])],
    "f6": [("f6a", "What did the 10-13 to 10-28 chats and requests say?",
            "These are a Slack request and chat lines from meetings with no transcript, dated 2026-10-13 to 2026-10-28. The sources say chat lines are not a record of what was decided aloud. (summary)", [0, 1, 2, 3]),
           ("f6b", "What do the Slack task, the 11-09 chat and the calendar show?",
            "The Slack task and the chat lines are dated 2026-11-04 and 2026-11-09; the calendar entries named here are dated from 2026-10-14 to 2026-11-06. The sources say chat lines are not a record of what was decided aloud. (summary)", [4, 5, 6, 7])],
    "f8": [("f8a", "What proposed code changes touched the fact store?",
            "Framework #104 and Capabilities #64 were both merged on 2026-11-06, and a file in #64 states that the Framework version it uses is the first with the storage engine from #104. Neither description names the other. (summary)", [0, 1, 2]),
           ("f8b", "What proposed code changes touched the policy screens, and how much else happened?",
            "The first dovetail change is the first policy screen and the second adds its toolbar and filter; the rest is context. How these connect to the Capabilities code is not stated in the sources. (summary)", [3, 4, 5, 6])],
}
_new = []
for _s in SLIDES:
    _new += _split(_s, SPLITS[_s["id"]]) if _s["id"] in SPLITS else [_s]
SLIDES = _new
