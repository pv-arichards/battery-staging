"""Section h (source heading 8. Documents to read first), Part 3. Generated data; see section_h-trace.md."""

SLIDES = [{'id': 'h1',
  'style': 'key-concept',
  'content': True,
  'where': 'Part 3 · 8. Documents to read first',
  'title': 'Which pages explain who is on my team and what it is building?',
  'context': 'These four Confluence pages are listed to read first: who is on KITT, the design of the Fact '
             'Store, what the Policy Engine is, and the Slice 1 policy. How the four pages connect to one '
             'another: Not stated in the sources. (summary)',
  'points': [{'label': 'Org Structure - Foundation Capabilities',
              'text': 'Who is on KITT and which teams own what. A Confluence page in PlanviewOne, updated '
                      '2026-11-10. (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698',
                       'Org Structure - Foundation Capabilities page')},
             {'label': 'ADR-0021 Fact Store',
              'text': 'The design of the Fact Store, which is meant to be the one place that holds the true '
                      'copy of the facts. Status PROPOSED; updated 2026-10-23. (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850',
                       'ADR-0021 Fact Store page')},
             {'label': 'Governance in PI: Definition, Policy Engine, and MVP Scope',
              'text': 'What the Policy Engine is and its first version, which should give warnings and '
                      'advice and should not stop work by itself. Updated 2026-10-16. (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737',
                       'Governance in PI page')},
             {'label': 'S1 - Policies',
              'text': 'The Slice 1 policy and its 15 story pages. Updated 2026-10-06. Pages disagree on one '
                      'policy or two; see section 9 (Part 3). (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802',
                       'S1 - Policies page')}],
  'terms': [('Confluence',
             "the company wiki (the source page's own note says the wording is the page author's)"),
            ('KITT', 'the team: its lead is Elijah Manor and its product manager is Bhavin Patel'),
            ('PlanviewOne',
             'what Project 2030 rebuilds ("the PlanviewOne rebuild"); nothing more is stated in the sources'),
            ('Fact Store', 'the one write-and-record system for platform data'),
            ('platform', 'Not stated in the sources'),
            ('ADR', "a written design decision (the catch-up page's wording)"),
            ('PROPOSED', 'Not stated in the sources (it is the status shown on the page)'),
            ('Policy Engine', 'if-then checks on portfolio data with an explained result'),
            ('PI', 'Portfolio Intelligence'),
            ('MVP', 'Not stated in the sources'),
            ('Slice 1', 'the first build'),
            ('story pages', 'Not stated in the sources'),
            ('in scope', 'Not stated in the sources')],
  'sources': [('https://innotas.atlassian.net/wiki/spaces/PlanviewOne/pages/8972697698',
               'Org Structure - Foundation Capabilities page'),
              ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850', 'ADR-0021 Fact Store page'),
              ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8823668737', 'Governance in PI page'),
              ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8948940802', 'S1 - Policies page')]},
 {'id': 'h2',
  'style': 'main-side-cards',
  'content': True,
  'where': 'Part 3 · 8. Documents to read first',
  'title': 'Which related pages show what other teams need from KITT?',
  'context': 'Three more Confluence pages are listed: one says what another team needs from KITT, one is a '
             'related proposal, and one holds draft diagrams of the read flow. How the proposal and the '
             "diagrams relate to KITT's own work: Not stated in the sources. (summary)",
  'points': [{'label': 'Nebula Execution Plan',
              'text': "What another team needs from KITT. Updated 2026-11-06. KITT's Fact Reader and Fact "
                      'Writer are the read door and write door to the Fact Store; they are named in other '
                      "teams' lists of what they depend on. The plan marks several KITT dependencies "
                      '"(inferred)". (summary)',
              'quote': 'Confirm with KITT before starting so we do not build against a moving shape.',
              'by': 'Nebula Execution Plan page',
              'plain': 'In everyday words: the plan says to check with KITT before starting, so that nobody '
                       'builds against something that is still changing. (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543',
                       'Nebula Execution Plan page')},
             {'label': 'ADR-0030 Capture enrichment at the commit',
              'text': 'A related proposal, updated 2026-11-01. Its author is Moshe Torban, who is not stated '
                      'to be on KITT. Its status is PROPOSED. It describes the Fact Store acting as "host": '
                      'it runs each capability\'s small "package" at commit. (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9053306899',
                       'ADR-0030 Capture enrichment at the commit page')},
             {'label': 'Live doc 2026-11-06',
              'text': 'Draft sequence diagrams of the read flow (Fact Reader, gateway, enrichment). In the '
                      'read flow, the gateway sits in front of KITT reads and enrichment sits beside the '
                      'Fact Reader. In the draft diagram of reading initiatives, "KITT - Fact Reader" and '
                      '"KITT - Fact Store" give saved facts to Nebula\'s mapping step. (summary)',
              'link': ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9096331265',
                       'Live doc 2026-11-06 page')}],
  'terms': [('Nebula',
             'Nebula (Insight Engine, Ontology Mapping) depends on KITT; what Nebula is beyond that: Not '
             'stated in the sources'),
            ('Fact Reader / Fact Writer', 'the read door and write door to the Fact Store'),
            ('Fact Store', 'the one write-and-record system for platform data'),
            ('ADR', "a written design decision (the catch-up page's wording)"),
            ('PROPOSED', 'Not stated in the sources (it is the status shown on the page)'),
            ('enrichment', 'Not stated in the sources'),
            ('commit', 'Not stated in the sources'),
            ('host', 'Not stated in the sources (defined in a table on the ADR-0030 page)'),
            ('package', 'Not stated in the sources (defined in a table on the ADR-0030 page)'),
            ('capability', 'Not stated in the sources'),
            ('sequence diagrams', 'Not stated in the sources'),
            ('read flow', 'Not stated in the sources'),
            ('gateway',
             'Manpreet Kaur calls it "the front door, orchestrator and identity translator" (a paraphrase in '
             "Squire's glossary notes)"),
            ('mapping step', 'Not stated in the sources')],
  'sources': [('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9097281543',
               'Nebula Execution Plan page'),
              ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9053306899',
               'ADR-0030 Capture enrichment at the commit page'),
              ('https://innotas.atlassian.net/wiki/spaces/PSP0/pages/9096331265',
               'Live doc 2026-11-06 page')]},
 {'id': 'h3',
  'style': 'key-concept',
  'content': True,
  'where': 'Part 3 · 8. Documents to read first',
  'title': 'Which code and meeting transcripts should I open?',
  'context': 'The source page also lists merged code for the Fact Store and two Teams meeting transcripts. '
             'How the code and the meetings relate to each other: Not stated in the sources. (summary)',
  'points': [{'label': 'Fact Store code',
              'text': 'Two code changes that were merged: Framework change '
                      '#104 and Capabilities change #64. Both were merged on 2026-11-06. #104 is the storage '
                      'engine behind the Fact Store. #64 is described as first work on the Fact Store and '
                      'policy, and the source says it is far from complete. (summary)',
              'links': [('https://github.com/ps-p0/Planview.Framework/pull/104', 'Framework change #104'),
                        ('https://github.com/ps-p0/Planview.Capabilities/pull/64',
                         'Capabilities change #64')]},
             {'label': 'Factreader contract discussion, 2026-11-04',
              'text': 'A spoken walkthrough of the fact reader by Josh and Shawn. They walked the enrichment '
                      'team through it. Josh Bush described the fact reader as "just the interface for '
                      'getting the data from the database that we have internally". (summary)',
              'link': ('https://graph.microsoft.com/v1.0/users/eace516d-c955-44df-92d3-72127b9f02fb/onlineMeetings/MSplYWNlNTE2ZC1jOTU1LTQ0ZGYtOTJkMy03MjEyN2I5ZjAyZmIqMCoqMTk6bWVldGluZ19aakEwTnpreU5tUXRNekU0WlMwME1EZzRMVGhoT0RBdFpEVTJaREUyTVdJME5tTXpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWmpBME56a3lObVF0TXpFNFpTMDBNRGc0TFRoaE9EQXRaRFUyWkRFMk1XSTBObU16QHRocmVhZC52MqEw2TxjMTcxZDliYi1kYzJhLTRjMWMtYWE4NS02YzBlNzViOWU1NDctMTc5MzgwNDYyNy1UcmFuc2NyaXB0VjLA/content',
                       'Teams transcript: Factreader contract discussion, 2026-11-04')},
             {'label': 'Policy Mgmt UI Walkthrough, 2026-10-21',
              'text': 'What Slice 1 does and does not include. The design team showed the policy screens for '
                      'the first slice, and said most of it is beyond the first slice. Bhavin Patel said the '
                      'first build ends as soon as the evaluation result displays. (summary)',
              'link': ('https://graph.microsoft.com/v1.0/users/ab8fe3e0-011d-42fb-8e82-d6a8f09bcac1/onlineMeetings/MSphYjhmZTNlMC0wMTFkLTQyZmItOGU4Mi1kNmE4ZjA5YmNhYzEqMCoqMTk6bWVldGluZ19ZV0V3TmpOaE16VXRPVGN6T0MwMFpEQXdMV0UwWmpVdFl6bGtZMlZtTkRsbE16bGhAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWVdFd05qTmhNelV0T1Rjek9DMDBaREF3TFdFMFpqVXRZemxrWTJWbU5EbGxNemxoQHRocmVhZC52MqEw2TxmNWM0M2U1NS03YjlmLTQxZjYtOTVkYy1hNjM1NzdhNjMwZjMtMTc5MjU5MzIwNC1UcmFuc2NyaXB0VjLA/content',
                       'Teams transcript: Policy Mgmt UI Walkthrough, 2026-10-21')}],
  'terms': [('code change (PR)', "pull request, a proposed code change (the catch-up page's wording)"),
            ('merged',
             'Not stated in the sources'),
            ('Teams transcript', 'Not stated in the sources'),
            ('Framework / Capabilities',
             "back-end code (Squire's repo list; the page marks these labels as guesses)"),
            ('storage engine', 'Not stated in the sources'),
            ('Fact Store', 'the one write-and-record system for platform data'),
            ('fact reader', 'the read door to the Fact Store'),
            ('enrichment / interface / database', 'Not stated in the sources'),
            ('Slice 1', 'the first build'),
            ('UI / Mgmt / evaluation result', 'Not stated in the sources')],
  'sources': [('https://github.com/ps-p0/Planview.Framework/pull/104', 'Framework change #104'),
              ('https://github.com/ps-p0/Planview.Capabilities/pull/64', 'Capabilities change #64'),
              ('https://graph.microsoft.com/v1.0/users/eace516d-c955-44df-92d3-72127b9f02fb/onlineMeetings/MSplYWNlNTE2ZC1jOTU1LTQ0ZGYtOTJkMy03MjEyN2I5ZjAyZmIqMCoqMTk6bWVldGluZ19aakEwTnpreU5tUXRNekU0WlMwME1EZzRMVGhoT0RBdFpEVTJaREUyTVdJME5tTXpAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWmpBME56a3lObVF0TXpFNFpTMDBNRGc0TFRoaE9EQXRaRFUyWkRFMk1XSTBObU16QHRocmVhZC52MqEw2TxjMTcxZDliYi1kYzJhLTRjMWMtYWE4NS02YzBlNzViOWU1NDctMTc5MzgwNDYyNy1UcmFuc2NyaXB0VjLA/content',
               'Teams transcript: Factreader contract discussion, 2026-11-04'),
              ('https://graph.microsoft.com/v1.0/users/ab8fe3e0-011d-42fb-8e82-d6a8f09bcac1/onlineMeetings/MSphYjhmZTNlMC0wMTFkLTQyZmItOGU4Mi1kNmE4ZjA5YmNhYzEqMCoqMTk6bWVldGluZ19ZV0V3TmpOaE16VXRPVGN6T0MwMFpEQXdMV0UwWmpVdFl6bGtZMlZtTkRsbE16bGhAdGhyZWFkLnYy/transcripts/ktVizIrGAAAAjPB7lQTZRTE5Om1lZXRpbmdfWVdFd05qTmhNelV0T1Rjek9DMDBaREF3TFdFMFpqVXRZemxrWTJWbU5EbGxNemxoQHRocmVhZC52MqEw2TxmNWM0M2U1NS03YjlmLTQxZjYtOTVkYy1hNjM1NzdhNjMwZjMtMTc5MjU5MzIwNC1UcmFuc2NyaXB0VjLA/content',
               'Teams transcript: Policy Mgmt UI Walkthrough, 2026-10-21')]},
 {'id': 'h4',
  'style': 'key-concept',
  'content': True,
  'where': 'Part 3 · 8. Documents to read first',
  'title': 'Which documents were listed but never opened?',
  'context': "The source page ends with three items that were listed in Squire's notes but not opened in "
             'this research. How they relate to the other documents on the list: Not stated in the sources. '
             '(summary)',
  'points': [{'label': "Eric Totte's Confluence page",
              'text': '"Fact Store - what is settled, and ten open questions" was not opened. Squire\'s '
                      'research notes record a failed fetch with a "not found" error; the likely cause, a '
                      'restricted page, is unconfirmed. (summary)',
              'links': [('file:/Users/andre.richardson/squire/research/week-2026-10-15/team-kitt.md',
                         "Squire's notes on team KITT (week of 2026-10-15)"),
                        ('https://innotas.atlassian.net/wiki/spaces/~557058393fecdd6bed43209086581d396c2ec6/pages/9012248583/Fact+Store+what+is+settled+and+ten+open+questions',
                         "Eric Totte's Confluence page (could not be fetched)")]},
             {'label': 'Josh Bush\'s "Slice_1_Questions"',
              'text': "Not opened. Squire's research notes record that only an index line for it exists. "
                      '(summary)',
              'link': ('file:/Users/andre.richardson/squire/research/week-2026-10-15/team-kitt.md',
                       "Squire's notes on team KITT (week of 2026-10-15)")},
             {'label': 'slice-1-what-we-need.html',
              'text': "Not opened. Squire's research notes record that the file is not on the research "
                      'machine. (summary)',
              'link': ('file:/Users/andre.richardson/squire/research/week-2026-10-15/team-kitt.md',
                       "Squire's notes on team KITT (week of 2026-10-15)")}],
  'terms': [('Squire',
             'Not stated in the sources (the source page lists "Squire notes" among where it was built '
             'from)'),
            ('Confluence',
             "the company wiki (the source page's own note says the wording is the page author's)"),
            ('index line', 'Not stated in the sources'),
            ('research machine', 'the source says "this Mac"; which Mac: Not stated in the sources')],
  'sources': [('file:/Users/andre.richardson/squire/research/week-2026-10-15/team-kitt.md',
               "Squire's notes on team KITT (week of 2026-10-15)"),
              ('https://innotas.atlassian.net/wiki/spaces/~557058393fecdd6bed43209086581d396c2ec6/pages/9012248583/Fact+Store+what+is+settled+and+ten+open+questions',
               "Eric Totte's Confluence page (could not be fetched)")]}]
