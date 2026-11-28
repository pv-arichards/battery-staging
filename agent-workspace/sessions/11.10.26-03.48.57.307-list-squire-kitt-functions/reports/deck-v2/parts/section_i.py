"""Section i: 9. Gaps and disagreements (19 points: 7 disagreement rows, 12 gap items)."""
import re
from pathlib import Path

_page = (Path(__file__).resolve().parents[3] / "reports/kitt-catch-up.html").read_text()
_s9 = _page[_page.index('<section id="s9">'):]
_html_links = [u.replace("&amp;", "&") for u in re.findall(r'href="(http[^"]+)"', _s9)]
TEAMS_1021 = next(u for u in _html_links if "ab8fe3e0-011d" in u)
TEAMS_1104 = next(u for u in _html_links if "eace516d-c955" in u)

W = "https://innotas.atlassian.net/wiki/spaces/"
L_ORG = (W + "PlanviewOne/pages/8972697698", "Org Structure page")
L_S1 = (W + "PSP0/pages/8948940802", "S1 - Policies page")
L_S1C23 = (W + "PSP0/pages/8972861460", "S1 C2-3 story page")
L_S1C = (W + "PSP0/pages/8863744033", "S1-C page")
L_ADR21 = (W + "PSP0/pages/8657993850", "ADR-0021, the Fact Store design page")
L_TEAMS1021 = (TEAMS_1021, "Teams meeting transcript, 2026-10-21")
L_TEAMS1104 = (TEAMS_1104, "Teams meeting transcript, 2026-11-04 walkthrough")
L_SLK_1021 = ("https://planview.slack.com/archives/C0C7Y8S25J8/p1792601770379909", "Slack message, 2026-10-21 (Slice 1 policies)")
L_SLK_1028 = ("https://planview.slack.com/archives/C0C7Y8S25J8/p1793202062471419", "Slack message, 2026-10-28 (four checks)")
L_SLK_FACT = ("https://planview.slack.com/archives/C0BLM0R93QW/p1792682502387729", "Slack message about the Fact Store name")
L_SLK_DYNAMO = ("https://planview.slack.com/archives/C0BLM0R93QW/p1793024455647619", "Slack message, 2026-10-26 (Shawn's to-do list)")
L_SLK_UOW = ("https://planview.slack.com/archives/C0BLM0R93QW/p1792588010345789", "Slack message about Unit of Work")
L_PR104 = ("https://github.com/ps-p0/Planview.Framework/pull/104", "Framework PR #104")
L_PR64 = ("https://github.com/ps-p0/Planview.Capabilities/pull/64", "Capabilities PR #64")
SDN = "file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/"
L_GLOSSARY = (SDN + "2026-11-04-glossary-and-scope-draft.md", "Squire's glossary draft (private notes file)")
L_GLEAN = (SDN + "2026-11-04-glean-review-facts-page-dod.md", "Glean review notes (private notes file)")
L_SRCMAP = ("file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/research/source-map-2026-10-29.md",
            "Source map, 2026-10-29 (private research file)")
L_ASKS = ("file:../../../../../squire/ASKS-VERBATIM.md", "Squire's file of your asks, word for word")
L_PAGE = ("file:reports/kitt-catch-up.html", "The KITT catch-up page (section 9 and its Confluence section)")
L_SQ1 = ("file:reports/sections/1-squire.md", "Research notes on Squire (section 1)")
L_SL = ("file:reports/sections/2-slack.md", "Research notes on Slack")
L_SL2 = ("file:reports/sections/2-slack-gaps.md", "Later research notes on Slack gaps")
L_TM = ("file:reports/sections/3-teams.md", "Research notes on Teams")
L_TM2 = ("file:reports/sections/3-teams-gaps.md", "Later research notes on Teams gaps")
L_GH = ("file:reports/sections/4-github.md", "Research notes on GitHub")
L_DOCS = ("file:reports/sections/5-docs.md", "Research notes on Confluence and Glean")

CTX_DIS = ("The catch-up page lists the places where its sources disagree, with both sides shown and none picked. "
           "Not stated in the sources: why they disagree. (summary)")
CTX_GAP = ("The catch-up page lists these as gaps: things it could not find or did not read. "
           "It shows them as gaps, not filled in, and gives a fix for each. (summary)")

T_ORG = ("Org Structure", "a page on Confluence (the company wiki)")
T_CONF = ("Confluence", "the company wiki (the catch-up page's wording)")
T_KITT = ("KITT", "the team: lead Elijah Manor, product manager Bhavin Patel; areas Governance, Rules & Policy, Mutation Store")
T_SQUIRE = ("Squire", "Not stated in the sources (the catch-up page calls its research files \"Squire notes\")")
T_SLACK = ("Slack, Teams", "Not stated in the sources (the catch-up page names them as places it searched)")
T_FS = ("Fact Store", "meant to be the one place where information is saved and kept")
T_MS = ("Mutation Store", "KITT's area name on the org page; the Confluence pages read do not state that Fact Store is its new name")
T_S1 = ("Slice 1", "the first build")
T_POL = ("policy", "a check run on information; the Policy Engine \"evaluates information against customer-defined policies\"")
T_ADR = ("ADR", "a written design decision (the catch-up page's wording); \"architecture decision record\" (Squire's glossary draft)")
T_PR = ("PR (pull request)", "a proposed code change (the catch-up page's wording)")
T_MERGED = ("merged", "Not stated in the sources")
T_UOW = ("Unit of Work", "\"They all commit or none do\" (Squire's glossary draft, not yet signed off); no Confluence page read defines it")

SLIDES = [{'id': 'i1',
  'style': 'comparison',
  'content': True,
  'where': 'Part 3 · Gaps and disagreements',
  'title': 'Who is on the KITT team?',
  'context': "Jackson's own list and the Org Structure page name different people for KITT; the catch-up "
             'page shows both and picks none. Not stated in the sources: why they differ. (summary)',
  'axis': 'Which people are on the KITT team',
  'points': [{'label': "Jackson's list (task brief)",
              'text': 'Josh Bush, Darren Martin, Ryan Niemeyer, Ryan Baumgardner, Shawn Lacroix, Eric Totte '
                      'and Elijah Manor (reviewer). Stuart Will is out. (summary)',
              'link': ('file:reports/kitt-catch-up.html',
                       'The KITT catch-up page (section 9 and its Confluence section)')},
             {'label': 'The Org Structure page',
              'text': 'Lead: Elijah Manor. Members: Ryan Baumgardner, Stuart Will, Shawn LaCroix, Eric '
                      'Totte, Andre Richardson, Ryan Niemeyer. Product manager: Bhavin Patel. (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698',
                       'Org Structure page')},
             {'label': 'Who that page leaves out',
              'text': 'Josh Bush and Darren Martin are not in that column of the Org Structure page. '
                      '(summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698',
                       'Org Structure page')}],
  'terms': [('KITT',
             'the team: lead Elijah Manor, product manager Bhavin Patel; areas Governance, Rules & Policy, '
             'Mutation Store'),
            ('Org Structure', 'a page on Confluence (the company wiki)'),
            ('Confluence', "the company wiki (the catch-up page's wording)"),
            ('task brief', 'Not stated in the sources'),
            ('reviewer', 'Not stated in the sources')],
  'sources': [('file:reports/kitt-catch-up.html',
               'The KITT catch-up page (section 9 and its Confluence section)'),
              ('https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698',
               'Org Structure page')]},
 {'id': 'i2',
  'style': 'comparison',
  'content': True,
  'where': 'Part 3 · Gaps and disagreements',
  'title': 'How many policies does the first build (Slice 1) have?',
  'context': 'A Confluence page and a Teams meeting say Slice 1 has one policy, while Slack messages say two '
             'and later list four checks; the catch-up page shows all three and picks none. (summary)',
  'axis': 'How many policies Slice 1 has: one, or two (with four checks listed later)',
  'points': [{'label': 'The S1 - Policies page says one',
              'text': 'One policy, the Outcome Alignment Policy. (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802',
                       'S1 - Policies page')},
             {'label': 'A Teams meeting, 2026-10-21, says one',
              'text': 'In the meeting transcript, Bhavin Patel said to treat Slice 1 as having one policy. '
                      '(summary)',
              'quote': 'just consider there is only one policy.',
              'by': 'Bhavin Patel, Teams, 2026-10-21',
              'link': ('https://graph.microsoft.com/v1.0/users/ab8fe3e0-011d-42fb-8e82-d6a8f09bcac1/onlineMeetings/MSphYjhmZTNlMC0wMTFkLTQyZmItOGU4Mi1kNmE4ZjA5YmNhYzEqMCoqMTk6bWVldGluZ19PREV3TWpGalpqRXRNMk0yWkMwME16WTBMV0V4TVRBdE9HSmpNbUU0TlRJelkyTmpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfT0RFd01qRmpaakV0TTJNMlpDMDBNelkwTFdFeE1UQXRPR0pqTW1FNE5USXpZMk5qQHRocmVhZC52MqEw2TxmNzZhZDQzMi1iNjRjLTQyYWEtOGJhMi0yZDNhNGM4MGEyMjQtMTc5MjU5NjY3OC1UcmFuc2NyaXB0VjLA/content',
                       'Teams meeting transcript, 2026-10-21')},
             {'label': 'Slack says two, then four checks',
              'text': 'On 2026-10-21 Bhavin wrote that Slice 1 has two policies built into the code. On '
                      '2026-10-28 four checks were listed. Elijah disputed that checks 3 and 4 were ever in '
                      'Slice 1; Bhavin said they are a stretch. (summary)',
              'quote': '2 Hardcoded policies for the slice 1',
              'by': 'Bhavin, Slack, 2026-10-21',
              'plain': 'In everyday words: two checks built into the code. (summary)',
              'links': [('https://planview.slack.com/archives/C0C7Y8S25J8/p1792601770379909',
                         'Slack message, 2026-10-21 (Slice 1 policies)'),
                        ('https://planview.slack.com/archives/C0C7Y8S25J8/p1793202062471419',
                         'Slack message, 2026-10-28 (four checks)')]}],
  'terms': [('Slice 1', 'the first build'),
            ('policy',
             'a check run on information; the Policy Engine "evaluates information against customer-defined '
             'policies"'),
            ('Outcome Alignment Policy', 'Not stated in the sources'),
            ('hardcoded', 'Not stated in the sources; the plain line on this slide, \"built into the code\", is our plain retelling'),
            ('stretch', 'Not stated in the sources'),
            ('Teams transcript', 'Not stated in the sources'),
            ('Slack, Teams', 'Not stated in the sources')],
  'sources': [('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802', 'S1 - Policies page'),
              ('https://graph.microsoft.com/v1.0/users/ab8fe3e0-011d-42fb-8e82-d6a8f09bcac1/onlineMeetings/MSphYjhmZTNlMC0wMTFkLTQyZmItOGU4Mi1kNmE4ZjA5YmNhYzEqMCoqMTk6bWVldGluZ19PREV3TWpGalpqRXRNMk0yWkMwME16WTBMV0V4TVRBdE9HSmpNbUU0TlRJelkyTmpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfT0RFd01qRmpaakV0TTJNMlpDMDBNelkwTFdFeE1UQXRPR0pqTW1FNE5USXpZMk5qQHRocmVhZC52MqEw2TxmNzZhZDQzMi1iNjRjLTQyYWEtOGJhMi0yZDNhNGM4MGEyMjQtMTc5MjU5NjY3OC1UcmFuc2NyaXB0VjLA/content',
               'Teams meeting transcript, 2026-10-21'),
              ('https://planview.slack.com/archives/C0C7Y8S25J8/p1792601770379909',
               'Slack message, 2026-10-21 (Slice 1 policies)'),
              ('https://planview.slack.com/archives/C0C7Y8S25J8/p1793202062471419',
               'Slack message, 2026-10-28 (four checks)')]},
 {'id': 'i3',
  'style': 'comparison',
  'content': True,
  'where': 'Part 3 · Gaps and disagreements',
  'title': 'Where does Slice 1 stand: in progress, not started, or done?',
  'context': 'The sources give three different statuses for Slice 1 work, and the catch-up page says they '
             'are not reconciled. (summary)',
  'axis': 'Whether Slice 1 work is in progress, not started, or done',
  'points': [{'label': 'The S1 - Policies page',
              'text': 'Status: IN PROGRESS. (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802',
                       'S1 - Policies page')},
             {'label': 'The story pages',
              'text': 'The story pages are marked "NOT STARTED" (page S1 C2-3). (summary)',
              'quote': 'NOT STARTED',
              'by': 'S1 C2-3 page',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8972861460',
                       'S1 C2-3 story page')},
             {'label': 'The S1-C page',
              'text': 'Its summary line says that item C2, Policy Evaluation, owned by Bhavin Patel, is '
                      'DONE. (summary)',
              'quote': 'C2 - Policy Evaluation - Bhavin Patel DONE',
              'by': 'S1-C page',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8863744033', 'S1-C page')}],
  'terms': [('Slice 1', 'the first build'),
            ('story pages', 'Not stated in the sources'),
            ('S1-C, C2', 'Not stated in the sources'),
            ('Policy Evaluation', 'Not stated in the sources')],
  'sources': [('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802', 'S1 - Policies page'),
              ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8972861460', 'S1 C2-3 story page'),
              ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8863744033', 'S1-C page')]},
 {'id': 'i4',
  'style': 'comparison',
  'content': True,
  'where': 'Part 3 · Gaps and disagreements',
  'title': 'Is the Fact Store already built?',
  'context': 'A Squire note says the build status is unclear, two code changes say different things about '
             'how far along it is, and no source settles it; the catch-up page shows them side by side. '
             '(summary)',
  'axis': 'Whether the Fact Store is built: unclear, merged, or far from complete',
  'points': [{'label': "Squire's notes: build status unclear",
              'text': 'The draft says ADR-0030 (a written design decision) describes a system that does not '
                      'exist yet. A shared guide (2026-10-28) describes a running one, with Postgres and an '
                      'outbox relay to Kafka. Build status unclear. The Confluence pages read do not say it '
                      'is built. (summary)',
              'quote': 'describes a system that does not exist yet',
              'by': "ADR-0030, as quoted in Squire's glossary draft",
              'plain': 'In everyday words: the written decision talks about something not yet made. '
                       '(summary)',
              'link': ('file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/2026-11-04-glossary-and-scope-draft.md',
                       "Squire's glossary draft (private notes file)")},
             {'label': 'Code merged and a walkthrough',
              'text': 'A proposed code change (PR #104 in the Framework repo, a shared code folder) for the '
                      "Fact Store's storage engine was merged on 2026-11-06. "
                      'The 2026-11-04 walkthrough describes the fact reader and the write path. (summary)',
              'links': [('https://github.com/ps-p0/Planview.Framework/pull/104', 'Framework PR #104'),
                        ('https://graph.microsoft.com/v1.0/users/eace516d-c955-44df-92d3-72127b9f02fb/onlineMeetings/MSplYWNlNTE2ZC1jOTU1LTQ0ZGYtOTJkMy03MjEyN2I5ZjAyZmIqMCoqMTk6bWVldGluZ19aakEwTnpreU5tUXRNekU0WlMwME1EZzRMVGhoT0RBdFpEVTJaREUyTVdJME5tTXpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWmpBME56a3lObVF0TXpFNFpTMDBNRGc0TFRoaE9EQXRaRFUyWkRFMk1XSTBObU16QHRocmVhZC52MqEw2TxjMTcxZDliYi1kYzJhLTRjMWMtYWE4NS02YzBlNzViOWU1NDctMTc5MzgwNDYyNy1UcmFuc2NyaXB0VjLA/content',
                         'Teams meeting transcript, 2026-11-04 walkthrough')]},
             {'label': 'A code change says far from complete',
              'text': 'The proposed code change Capabilities PR #64 says it is far from complete. (summary)',
              'link': ('https://github.com/ps-p0/Planview.Capabilities/pull/64', 'Capabilities PR #64')}],
  'terms': [('Fact Store', 'meant to be the one place where information is saved and kept'),
            ('Squire',
             'Not stated in the sources (the catch-up page calls its research files "Squire notes")'),
            ('ADR',
             'a written design decision (the catch-up page\'s wording); "architecture decision record" '
             "(Squire's glossary draft)"),
            ('PR (pull request)', "a proposed code change (the catch-up page's wording)"),
            ('merged', 'Not stated in the sources'),
            ('Postgres', "PostgreSQL (a database product; the catch-up page's wording)"),
            ('outbox, relay',
             "a waiting list of messages and the worker that sends them on (the catch-up page's wording)"),
            ('fact reader', 'the read door to the Fact Store'),
            ('repo', "a shared code folder (the catch-up page's wording)"),
            ('Kafka, write path, storage engine', 'Not stated in the sources'),
            ('Slack, Teams', 'Not stated in the sources'),
            ('Confluence', "the company wiki (the catch-up page's wording)")],
  'sources': [('file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/2026-11-04-glossary-and-scope-draft.md',
               "Squire's glossary draft (private notes file)"),
              ('https://github.com/ps-p0/Planview.Framework/pull/104', 'Framework PR #104'),
              ('https://graph.microsoft.com/v1.0/users/eace516d-c955-44df-92d3-72127b9f02fb/onlineMeetings/MSplYWNlNTE2ZC1jOTU1LTQ0ZGYtOTJkMy03MjEyN2I5ZjAyZmIqMCoqMTk6bWVldGluZ19aakEwTnpreU5tUXRNekU0WlMwME1EZzRMVGhoT0RBdFpEVTJaREUyTVdJME5tTXpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWmpBME56a3lObVF0TXpFNFpTMDBNRGc0TFRoaE9EQXRaRFUyWkRFMk1XSTBObU16QHRocmVhZC52MqEw2TxjMTcxZDliYi1kYzJhLTRjMWMtYWE4NS02YzBlNzViOWU1NDctMTc5MzgwNDYyNy1UcmFuc2NyaXB0VjLA/content',
               'Teams meeting transcript, 2026-11-04 walkthrough'),
              ('https://github.com/ps-p0/Planview.Capabilities/pull/64', 'Capabilities PR #64')]},
 {'id': 'i5',
  'style': 'comparison',
  'content': True,
  'where': 'Part 3 · Gaps and disagreements',
  'title': 'Where does the Fact Store keep its data?',
  'context': 'The design page, a Slack to-do list and a code change give different answers on the metadata '
             "store's technology; the catch-up page shows all three and picks none. (summary)",
  'axis': "Whether the metadata store's technology is chosen, and whether it is DynamoDB",
  'points': [{'label': 'ADR-0021 (design page)',
              'text': "PostgreSQL data stores. The metadata store's technology is not chosen; DynamoDB is a "
                      'candidate. (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850',
                       'ADR-0021, the Fact Store design page')},
             {'label': 'Slack, 2026-10-26',
              'text': 'Shawn\'s to-do list includes "DynamoDB for the store". (summary)',
              'quote': 'DynamoDB for the store',
              'by': "Shawn's to-do list, Slack, 2026-10-26",
              'link': ('https://planview.slack.com/archives/C0BLM0R93QW/p1793024455647619',
                       "Slack message, 2026-10-26 (Shawn's to-do list)")},
             {'label': 'Framework PR #104',
              'text': 'The metadata store is on DynamoDB. (summary)',
              'link': ('https://github.com/ps-p0/Planview.Framework/pull/104', 'Framework PR #104')}],
  'terms': [('metadata store', 'tracks which tenant lives in which data store'),
            ('tenant', 'one customer in one environment'),
            ('PostgreSQL', "a database product (the catch-up page's wording)"),
            ('DynamoDB', "a storage service (the catch-up page's wording for DynamoDB, S3, ElastiCache)"),
            ('Fact Store', 'meant to be the one place where information is saved and kept'),
            ('ADR',
             'a written design decision (the catch-up page\'s wording); "architecture decision record" '
             "(Squire's glossary draft)"),
            ('PR (pull request)', "a proposed code change (the catch-up page's wording)"),
            ('Slack, Teams', 'Not stated in the sources'),
            ('Framework',
             'Not stated in the sources; the catch-up page calls Framework and Capabilities back-end code, '
             'with the lane labels marked as guesses')],
  'sources': [('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850',
               'ADR-0021, the Fact Store design page'),
              ('https://planview.slack.com/archives/C0BLM0R93QW/p1793024455647619',
               "Slack message, 2026-10-26 (Shawn's to-do list)"),
              ('https://github.com/ps-p0/Planview.Framework/pull/104', 'Framework PR #104')]},
 {'id': 'i6',
  'style': 'comparison',
  'content': True,
  'where': 'Part 3 · Gaps and disagreements',
  'title': 'Who owns the Unit of Work?',
  'context': "The Org Structure page, Squire's notes and the Slack messages place Unit of Work with three "
             'different owners or none; the catch-up page shows all three and picks none. (summary)',
  'axis': 'Which team owns Unit of Work',
  'points': [{'label': 'The Org Structure page',
              'text': '"Unit Of Work Tracker" is a Lumen area (lead: Oren Tamam). (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698',
                       'Org Structure page')},
             {'label': "Squire's notes",
              'text': 'In Squire\'s notes, Unit of Work sits in the "TBD column". (summary)',
              'quote': 'TBD column',
              'by': "Squire's notes",
              'link': ('file:reports/sections/1-squire.md', 'Research notes on Squire (section 1)')},
             {'label': 'Slack, 2026-10-21 and 2026-10-22',
              'text': 'Elijah said a team is coming to take the Unit of Work. You answered the next day that '
                      'you did not know which one. (summary)',
              'quote': 'A team is coming over to take the Unit of Work',
              'by': 'Elijah, 2026-10-21',
              'links': [('https://planview.slack.com/archives/C0BLM0R93QW/p1792588010345789',
                         'Slack message about Unit of Work'),
                        ('file:../../../../../squire/ASKS-VERBATIM.md',
                         "Squire's file of your asks, word for word")]}],
  'terms': [('Unit of Work',
             '"They all commit or none do" (Squire\'s glossary draft, not yet signed off); no Confluence '
             'page read defines it'),
            ('Org Structure', 'a page on Confluence (the company wiki)'),
            ('Confluence', "the company wiki (the catch-up page's wording)"),
            ('Squire',
             'Not stated in the sources (the catch-up page calls its research files "Squire notes")'),
            ('Lumen', 'Not stated in the sources'),
            ('TBD', 'Not stated in the sources'),
            ('Slack, Teams', 'Not stated in the sources')],
  'sources': [('https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698',
               'Org Structure page'),
              ('file:reports/sections/1-squire.md', 'Research notes on Squire (section 1)'),
              ('https://planview.slack.com/archives/C0BLM0R93QW/p1792588010345789',
               'Slack message about Unit of Work'),
              ('file:../../../../../squire/ASKS-VERBATIM.md', "Squire's file of your asks, word for word")]},
 {'id': 'i7',
  'style': 'comparison',
  'content': True,
  'where': 'Part 3 · Gaps and disagreements',
  'title': 'Is the Mutation Store now called the Fact Store?',
  'context': 'A Slack message says the team calls it the Fact Store, while the Org Structure page still says '
             'Mutation Store; the catch-up page shows both and notes that the pages read do not state the '
             'rename. (summary)',
  'axis': 'Whether Mutation Store was renamed Fact Store',
  'points': [{'label': 'Slack says it is called the Fact Store',
              'text': 'A Slack message says the team is calling it the Fact Store. (summary)',
              'quote': "also, we're calling it the fact store",
              'by': 'Slack',
              'link': ('https://planview.slack.com/archives/C0BLM0R93QW/p1792682502387729',
                       'Slack message about the Fact Store name')},
             {'label': 'The Org Structure page still says Mutation Store',
              'text': 'The Org Structure page still lists "Mutation Store". (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698',
                       'Org Structure page')},
             {'label': 'The pages read do not state the rename',
              'text': 'The Confluence pages read do not state the rename. (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698',
                       'Org Structure page')}],
  'terms': [('Mutation Store',
             "KITT's area name on the org page; the Confluence pages read do not state that Fact Store is "
             'its new name'),
            ('Fact Store', 'meant to be the one place where information is saved and kept'),
            ('Org Structure', 'a page on Confluence (the company wiki)'),
            ('Confluence', "the company wiki (the catch-up page's wording)"),
            ('Slack, Teams', 'Not stated in the sources')],
  'sources': [('https://planview.slack.com/archives/C0BLM0R93QW/p1792682502387729',
               'Slack message about the Fact Store name'),
              ('https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698',
               'Org Structure page')]},
 {'id': 'i8',
  'style': 'key-concept',
  'content': True,
  'where': 'Part 3 · Gaps and disagreements',
  'title': 'What was not found about KITT?',
  'context': 'These are three things the research looked for and did not find. The catch-up page shows them '
             'as gaps, not filled in, each with a fix. (summary)',
  'points': [{'label': 'No mission statement',
              'text': 'No written KITT mission statement was found (searched: the Glean review). Fix: ask '
                      'Elijah Manor. (summary)',
              'link': ('file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/2026-11-04-glean-review-facts-page-dod.md',
                       'Glean review notes (private notes file)')},
             {'label': 'No KITT page',
              'text': 'No Confluence page titled "KITT", and no KITT team home page, was found in PSP0, '
                      'PlanviewOne or PortfolioIntelligence. Fix: ask for the team space or read #team-kitt. '
                      '(summary)',
              'link': ('file:reports/sections/5-docs.md', 'Research notes on Confluence and Glean')},
             {'label': 'No page defines Unit of Work',
              'text': 'No Confluence page defines Unit of Work. Fix: ask Elijah or read the Matrix overview '
                      'deck. (summary)',
              'link': ('file:reports/sections/5-docs.md', 'Research notes on Confluence and Glean')}],
  'terms': [('KITT',
             'the team: lead Elijah Manor, product manager Bhavin Patel; areas Governance, Rules & Policy, '
             'Mutation Store'),
            ('Confluence', "the company wiki (the catch-up page's wording)"),
            ('Unit of Work',
             '"They all commit or none do" (Squire\'s glossary draft, not yet signed off); no Confluence '
             'page read defines it'),
            ('Glean, PSP0, PlanviewOne, PortfolioIntelligence, Governance in PI, #team-kitt, Matrix overview '
             'deck, mission statement',
             'Not stated in the sources'),
            ('Slack, Teams', 'Not stated in the sources')],
  'sources': [('file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/2026-11-04-glean-review-facts-page-dod.md',
               'Glean review notes (private notes file)'),
              ('file:reports/sections/5-docs.md', 'Research notes on Confluence and Glean')]},
 {'id': 'i9',
  'style': 'key-concept',
  'content': True,
  'where': 'Part 3 · Gaps and disagreements',
  'title': 'What could not be checked in GitHub, Teams and Slack?',
  'context': 'These are three places the research could not fully see: GitHub, Teams and Slack. The catch-up '
             'page shows them as gaps, not filled in, each with a fix. (summary)',
  'points': [{'label': 'GitHub',
              'text': 'No code changes found where Eric Totte, Josh Bush or Elijah Manor is author, reviewer '
                      'or involved. The pv-slacroix login has no profile name, so its match to Shawn Lacroix '
                      "is by login only (unconfirmed). The team repos' definitions (ps-p0/pv-intel-infra) "
                      'could not be read (HTTP 403 SSO). Fix: ask for other logins. (summary)',
              'links': [('file:reports/sections/4-github.md', 'Research notes on GitHub'),
                        ('file:reports/sections/1-squire.md', 'Research notes on Squire (section 1)')]},
             {'label': 'Teams',
              'text': 'No transcripts found for Weekly PM & KITT on 10-14, 10-28 and 11-04, or for KITT Chat '
                      'on 10-26, 11-02 and 11-09. The 2026-10-20 Slice 1 meeting and the 2026-10-21 "Fact '
                      'Store meet" were not found. Chat lines are not a record of what was decided aloud. '
                      'Calendar search was incomplete after 2026-11-03. Fix: ask Elijah or Bhavin for the '
                      'transcripts or check whether transcription was on. (summary) A later file listed the '
                      'full calendar (11-03 to 11-10) and still found no transcript for KITT Chat on 10-26 '
                      'and 11-09, or Weekly PM & KITT on 10-14, 10-28, 11-04; KITT Chat 11-02 did not appear '
                      'in it and was not re-checked. (summary)',
              'links': [('file:reports/sections/3-teams.md', 'Research notes on Teams'),
                        ('file:reports/sections/3-teams-gaps.md', 'Later research notes on Teams gaps')]},
             {'label': 'Slack',
              'text': 'Threads not opened (InScope, 6 replies; Insight Engine demo, 7; skeleton-app, 8). No '
                      'DMs were read. Josh Bush and Darren Martin in other channels were not checked. Fix: '
                      'read with the thread tool. (summary) A later file shows the threads were read '
                      'afterwards; Josh, Darren and DMs are still not checked. (summary)',
              'links': [('file:reports/sections/2-slack.md', 'Research notes on Slack'),
                        ('file:reports/sections/2-slack-gaps.md', 'Later research notes on Slack gaps')]}],
  'terms': [('repo', "a shared code folder (the catch-up page's wording)"),
            ('Slice 1', 'the first build'),
            ('Fact Store', 'meant to be the one place where information is saved and kept'),
            ('login, HTTP 403 SSO, transcript, Weekly PM & KITT, KITT Chat, InScope, Insight Engine, '
             'skeleton-app, DMs, thread tool, reviewer, author, Slack, Teams',
             'Not stated in the sources')],
  'sources': [('file:reports/sections/4-github.md', 'Research notes on GitHub'),
              ('file:reports/sections/1-squire.md', 'Research notes on Squire (section 1)'),
              ('file:reports/sections/3-teams.md', 'Research notes on Teams'),
              ('file:reports/sections/3-teams-gaps.md', 'Later research notes on Teams gaps'),
              ('file:reports/sections/2-slack.md', 'Research notes on Slack'),
              ('file:reports/sections/2-slack-gaps.md', 'Later research notes on Slack gaps')]},
 {'id': 'i10',
  'style': 'key-concept',
  'content': True,
  'where': 'Part 3 · Gaps and disagreements',
  'title': 'What else was left unanswered, and what was left unread in Squire?',
  'context': 'These are three open questions about who owns or wrote what and what was assigned, plus the '
             'files in Squire that were not read. The catch-up page shows them as gaps, not filled in, each '
             'with a fix. (summary)',
  'points': [{'label': 'Who wrote which pages',
              'text': 'Not stated whether KITT wrote ADR-0021 and Governance in PI (authors shown: Daniel '
                      'Rubinstein and Bhavin Patel). Fix: ask Elijah which pages KITT owns. (summary)',
              'links': [('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850',
                         'ADR-0021, the Fact Store design page'),
                        ('file:reports/sections/5-docs.md', 'Research notes on Confluence and Glean')]},
             {'label': 'No to-dos from your senior',
              'text': 'No to-dos from your senior (Ryan B) were found. Fix: ask Ryan B. (summary)',
              'link': ('file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/research/source-map-2026-10-29.md',
                       'Source map, 2026-10-29 (private research file)')},
             {'label': 'Not read in Squire',
              'text': 'Not read: meetings data, channel-docs files, confluence/INDEX.md, GLOSSARY.md, '
                      'USER-STORIES.md, and parts of config.local.json. Fix: read them if meeting-level '
                      'detail is needed. (summary)',
              'link': ('file:reports/sections/1-squire.md', 'Research notes on Squire (section 1)')}],
  'terms': [('KITT',
             'the team: lead Elijah Manor, product manager Bhavin Patel; areas Governance, Rules & Policy, '
             'Mutation Store'),
            ('ADR',
             'a written design decision (the catch-up page\'s wording); "architecture decision record" '
             "(Squire's glossary draft)"),
            ('Squire',
             'Not stated in the sources (the catch-up page calls its research files "Squire notes")'),
            ('Governance in PI, config.local.json, channel-docs', 'Not stated in the sources')],
  'sources': [('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850',
               'ADR-0021, the Fact Store design page'),
              ('file:reports/sections/5-docs.md', 'Research notes on Confluence and Glean'),
              ('file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/research/source-map-2026-10-29.md',
               'Source map, 2026-10-29 (private research file)'),
              ('file:reports/sections/1-squire.md', 'Research notes on Squire (section 1)')]},
 {'id': 'i11',
  'style': 'key-concept',
  'content': True,
  'where': 'Part 3 · Gaps and disagreements',
  'title': 'What is unapproved or unverified?',
  'context': 'These are three things that are unapproved, unread or unverified. The catch-up page shows them '
             'as gaps, not filled in, and gives a fix for two of the three. (summary)',
  'points': [{'label': "Squire's glossary draft is unapproved",
              'text': "Squire's glossary draft is unapproved; its org and roadmap facts are search excerpts. "
                      'Fix: open the SharePoint sheet and the Org page. (summary)',
              'link': ('file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/2026-11-04-glossary-and-scope-draft.md',
                       "Squire's glossary draft (private notes file)")},
             {'label': 'Pages left unread',
              'text': 'Left unread: ADR-0019, ADR-0020, ADR-0002, ADR-0033, ADR-0034, Ledger SDK/LLD, '
                      'Enrichment HLD/LLD, and others (later notes say ADR-0019, ADR-0020, ADR-0002 '
                      "and the Enrichment HLD were read). "
                      "Squire's glossary draft says it opened ADR-0033 in full; the Confluence "
                      'research notes say it was not opened. Not reconciled. (summary)',
              'links': [('file:reports/sections/5-docs.md', 'Research notes on Confluence and Glean'),
                        ('file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/2026-11-04-glossary-and-scope-draft.md',
                         "Squire's glossary draft (private notes file)")]},
             {'label': 'An unverified Glean digest',
              'text': 'Glean returned an AI-generated "Team Activity Digest" claiming Slack renamed Mutation '
                      'Store to Fact Store. Unverified; not used as fact. (summary)',
              'link': ('file:reports/sections/5-docs.md', 'Research notes on Confluence and Glean')}],
  'terms': [('Squire',
             'Not stated in the sources (the catch-up page calls its research files "Squire notes")'),
            ('Mutation Store',
             "KITT's area name on the org page; the Confluence pages read do not state that Fact Store is "
             'its new name'),
            ('Fact Store', 'meant to be the one place where information is saved and kept'),
            ('ADR',
             'a written design decision (the catch-up page\'s wording); "architecture decision record" '
             "(Squire's glossary draft)"),
            ('SharePoint, Glean, LLD, HLD, SDK, rule-engine', 'Not stated in the sources'),
            ('Ledger', 'append-only record of decisions (Cerebro team)'),
            ('Slack, Teams', 'Not stated in the sources'),
            ('search excerpts', 'Not stated in the sources'),
            ('Org page',
             'a page on Confluence (the company wiki), as the catch-up page describes Org Structure'),
            ('Team Activity Digest', 'Not stated in the sources; called AI-generated')],
  'sources': [('file:../../../pv-arichards/battery-harness/pv-engineering/squire-dashboard/sq-private/notes/2026-11-04-glossary-and-scope-draft.md',
               "Squire's glossary draft (private notes file)"),
              ('file:reports/sections/5-docs.md', 'Research notes on Confluence and Glean')]}]
