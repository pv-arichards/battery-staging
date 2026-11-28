#!/usr/bin/env python3
"""v2 builder: writes ../kitt-catch-up-slides.html (fewer, fuller slides).
Facts come only from ../kitt-catch-up.html and ../sections/*.md. Link table, [[KEY|label]] filler and the
diagram SVG are reused from build_slides_v1.py (the first deck's builder)."""
import re, html, pathlib
import build_slides_v1 as v1
from build_slides_v1 import L, fill

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "kitt-catch-up-slides.html"

PARTS = [  # key, name  (key = display number)
    (0, "Title and roadmap"), (1, "In one minute"), (2, "What Squire was supposed to tell you about KITT"),
    (3, "What KITT is building"), (4, "Who’s who"), (5, "Key terms"), (6, "Progress so far"),
    (7, "Last 30 days"), (8, "Documents to read first"), (9, "Gaps and disagreements"),
]
SLIDES = []


def esc(t):
    return html.escape(t, quote=True)


def card(label, text, cls=""):
    return '<div class="card %s"><h3>%s</h3><p>%s</p></div>' % (cls, label, text)


def cards(items, n=3):
    return '<div class="cards c%d">%s</div>' % (n, "".join(card(*i) for i in items))


def kv(rows):
    return '<div class="kv">%s</div>' % "".join(
        '<div class="row"><div class="k">%s</div><div class="v">%s</div></div>' % r for r in rows)


def steps(items, n=4):
    return '<ol class="steps c%d">%s</ol>' % (n, "".join(
        '<li><span class="num">%02d</span><h3>%s</h3><p>%s</p></li>' % (i, t, x) for i, (t, x) in enumerate(items, 1)))


def ctx(text):
    return '<p class="ctx">%s</p>' % text


def compare(items, axis, n=None):
    n = n or len(items)
    return '<div class="cards c%d">%s</div><p class="axis"><b>Axis of disagreement:</b> %s</p>' % (
        n, "".join(card(*i) for i in items), axis)


def split(main, side, cls=''):
    return '<div class="split %s">' % cls + '<div class="mainblk">%s</div><div class="side">%s</div></div>' % (main, side)


def S(part, title, context, body, src, group=None, kind="content"):
    SLIDES.append(dict(part=part, title=title, ctx=context, body=body, src=src, group=group, kind=kind))


def DIV(part, frame):
    SLIDES.append(dict(part=part, title=dict(PARTS)[part], ctx=frame, body="", src="", group=None, kind="divider"))


# ---------------- Part 0 ----------------
SLIDES.append(dict(part=0, title="KITT catch-up for Jackson", kind="title", ctx="", group=None,
    src="Source: kitt-catch-up.html (built 2026-11-10) and the five research files in <code>agent-workspace/.../reports/sections/</code>.",
    body="TITLE"))
SLIDES.append(dict(part=0, title="How this deck is laid out", kind="roadmap", ctx="", group=None,
    src="Source: kitt-catch-up.html, header notes.", body=
    steps([
        ("Get the picture", "In one minute; What Squire was supposed to tell you about KITT; What KITT is building."),
        ("Know the people, words and dates", "Who’s who; Key terms; Progress so far."),
        ("Check, read, find the gaps", "Last 30 days; Documents to read first; Gaps and disagreements."),
    ], 3) + cards([
        ("How to read the marks", "<q>(summary)</q> marks an agent-written summary. <q>(wording mine)</q> marks a plain-words gloss added by the agent. Each point links to its source. Nothing is added from memory: all facts come from the five research files in <code>agent-workspace/.../reports/sections/</code>."),
        ("Where local files are cited", "<b>SQ</b> = /Users/andre.richardson/squire; <b>SD</b> = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard. Local files are cited by path plus a quote where the research notes carried one; where they did not, the point says so."),
    ], 2)))

# ---------------- Part 1 ----------------
DIV(1, "KITT is a Project 2030 team that is building the fact (mutation) store and policy functionality. (summary)")
S(1, "KITT, the Fact Store, the Policy Engine and Slice 1",
  "<b>What this means:</b> KITT’s own description of its job is two things, the fact store and policy functionality; the Fact Store is the one place writes go through, the Policy Engine checks information against policies, and Slice 1 is the first policy check. (summary)",
  cards([
    ("What KITT is", "One of ten <q>foundation capabilities</q> teams in Project 2030 (the PlanviewOne rebuild). Areas: Governance, <q>Rules &amp; Policy</q>, <q>Mutation Store</q>. Lead: Elijah Manor. PM: Bhavin Patel. <q>Org Structure</q> is a page on Confluence (the company wiki; wording mine)."),
    ("In its own words", "<q>Our team (KITT) is building the fact (mutation) store and policy functionality.</q> Ryan Niemeyer, 2026-10-30, [[PMALL_INTRO|Slack #p1-pd-pm-all]] (a private Slack chat channel; wording mine)."),
    ("The Fact Store", "Meant to be the <q>authoritative fact system of record and single write substrate</q> for Project 2030. Plain meaning: one place where every platform write goes through; a system of record is the place treated as the true copy. (summary) Its design page, ADR-0021 (ADR = a written design decision; wording mine), is still marked PROPOSED."),
    ("The Policy Engine and Slice 1", "The Policy Engine checks information against customer-defined policies; its first version only warns: it <q>should not automatically block work</q>. (summary) Slice 1 (the first build) is a policy check that finds initiatives with no linked outcome. (Pages disagree on one policy or two; see Gaps and disagreements.)"),
  ], 2),
  "Sources: [[ORG|Org Structure]]; [[PMALL_INTRO|Slack #p1-pd-pm-all]]; [[ADR21|ADR-0021]]; [[GOV|Governance in PI]]; [[S1P|S1 - Policies]]")
S(1, "Where the work stands",
  "<b>What this means:</b> Pull requests for the Fact Store storage engine and first policy work merged on 2026-11-06 and the first policy screen on 2026-11-09, but the Confluence pages read do not say the Fact Store is built or running. (summary)",
  split(
    "<h3>Code is moving</h3><p>(summary) Both merged on 2026-11-06: a PR (pull request, a proposed code change; wording mine) for the fact store’s storage engine in the Framework repo (#104), and one for the first fact store and policy work in the Capabilities repo (#64). The first policy screen in the dovetail repo (#10444) merged 2026-11-09. Framework and Capabilities are back-end code, dovetail is front-end code (Squire’s repo list; the lane labels are marked guesses in that list). A repo is a shared code folder (wording mine).</p>",
    card("Still open", "Nothing in the Confluence pages read says the Fact Store is built or running.") +
    card("Unit of Work", "Which team takes it is not settled. Slack: <q>A team is coming over to take the Unit of Work</q> (Elijah, 2026-10-21). Per Squire’s glossary draft: <q>They all commit or none do</q>.")),
  "Sources: [[PR104|PR #104]], [[PR64|PR #64]], [[PR10444|PR #10444]]; [[ORG|Confluence section]] (summary); Elijah, 2026-10-21, [[KITT_UOW|Slack #team-kitt]]")

# ---------------- Part 2 ----------------
DIV(2, "Squire was meant to give Jackson one refreshable page so he never misses his job, especially what KITT is doing and planning. (summary)")
S(2, "What Squire was asked to do",
  "<b>What this means:</b> Jackson asked for a page he can keep refreshing that shows what is happening with his job and his team’s work, with meeting decisions, a who-is-who and the architecture flow. (summary)",
  kv([
    ("Goal", "One page so you never miss your job, <q>especially what his team (KITT, inside Portfolio Intelligence / \"2030\") is doing and planning.</q> <code>SQ/REQUIREMENTS.md</code>"),
    ("First message", "<q>constantly able to refresh and get update[d] information on what's happening with my job so that I'm not missing anything.</q> <code>SQ/PROMPT.md</code>, quoting message M01"),
    ("Over time", "<q>An over time summary of what is happening and state of the work and what my team is working on/planning so I'm as up to date as possible.</q> <code>SQ/ASKS-VERBATIM.md</code>, M06.3"),
    ("Meetings", "The <q>decisions and action items from meetings</q>, with transcript notes as the source. <code>SQ/PROMPT.md</code>"),
    ("Also wanted", "Who is who, a glossary, <q>a wiki of everything team KITT and Platform Foundations own</q>, meeting history, links and docs, to-dos from manager or senior, <q>the team's GitHub repositories, and what each one is for</q>, <q>the overall flow of the system architecture</q>. <code>SD/docs/adr/0026-he-wants-one-place-to-see-the.md</code>"),
  ]),
  "Sources: <code>SQ/REQUIREMENTS.md</code>; <code>SQ/PROMPT.md</code>; <code>SQ/ASKS-VERBATIM.md</code>; <code>SD/docs/adr/0026-he-wants-one-place-to-see-the.md</code>")
S(2, "How the page was shaped",
  "<b>What this means:</b> The page order puts a short <q>Needs you</q> strip first, and the KITT widget is one of six home-page widgets; which items are yours and which the team’s is still open. (summary)",
  cards([
    ("Questions you could ask", "A <q>Questions you could ask</q> section: meeting-fit questions that add views backend-heavy engineers may miss, for example UX mocks using custom components not in PVDS. (summary) <code>SQ/ASKS-VERBATIM.md</code>; <code>SQ/REQUIREMENTS.md</code>"),
    ("Page order", "A short <q>Needs you</q> strip, then team topics with new-since-last-visit markers, then a <q>what changed</q> feed. <code>SQ/REQUIREMENTS.md</code>"),
    ("Home-page widgets", "Later naming: six widgets (Advisory, Primacy, Focals, Flux, KITT, Itinerary). KITT widget: <q>mine primary, team secondary. both visible.</q> Open: which items are yours and which the team’s. After the 2026-11-03 refresh it showed 7 lanes (counts 50, 0, 0, 0, 0, 12, 0), 2 shown plus <q>+5 more</q>. <code>SD/workspace/scratch/widget-expectations.md</code>; <code>SD/docs/reference/SPEC.md</code> (no quote for the counts in the notes)"),
  ], 3),
  "Sources: <code>SQ/ASKS-VERBATIM.md</code>; <code>SQ/REQUIREMENTS.md</code>; <code>SD/workspace/scratch/widget-expectations.md</code>; <code>SD/docs/reference/SPEC.md</code>")
S(2, "What Squire watches for KITT",
  "<b>What this means:</b> Squire’s KITT sources are four Slack channels and five repos Jackson supplied on 2026-11-04; the lane labels on those repos are marked guesses, and the team is to be confirmed from channel context, never by name alone. (summary)",
  cards([
    ("Confirm the team", "Confirm the team <q>via the context discussed in the channels</q>, never by name alone. <code>SQ/PROMPT.md</code>"),
    ("Slack sources", "#team-kitt, #2030-policy-engine-arch, #2030-policy-engine-pm, #2030-policy-engine-ux (hub #pv-arichards-dash). (summary) <code>SQ/REQUIREMENTS.md</code>"),
    ("Team-change watch: five repos", "Supplied by you on 2026-11-04: ps-p0/Planview.Framework (back end), ps-p0/Planview.Capabilities (back end), ps-p0/policy-playground (front end), ps-p0/Planview.Runtime, pv-platforma/dovetail projects/PI (front end). The lane labels are marked guesses. (summary) <code>SD/sq-private/kitt-repos.json</code>; <code>SD/sq-private/notes/sources-from-jackson.md</code>"),
  ], 3),
  "Sources: <code>SQ/PROMPT.md</code>; <code>SQ/REQUIREMENTS.md</code>; <code>SD/sq-private/kitt-repos.json</code>; <code>SD/sq-private/notes/sources-from-jackson.md</code>")
S(2, "Pending items and other recorded KITT facts",
  "<b>What this means:</b> A LeanKit board is pending and feeds Primacy, and Squire’s notes record Ryan Niemeyer’s 2026-10-30 sentence and KITT roadmap items, the latter read from a cut-off search excerpt. (summary)",
  cards([
    ("Pending", "The LeanKit board https://planview.leankit.com/board/2537253766 feeds Primacy. <code>SD/sq-private/leankit.json</code>"),
    ("Also recorded as KITT facts", "Squire’s notes cite Ryan Niemeyer’s 2026-10-30 sentence in a draft that is pending your sign-off; a 10-29 description you approved is in <code>SD/sq-private/config.local.json</code> (text not quoted in the research)."),
    ("Roadmap items in the notes", "Separately, Squire’s notes list roadmap items for KITT (Facts Mutation Store, Workflow Rule Engine, Business Rule Engine, Business Rules / Workflow Rules / Policy, Write Back - Policy), read from a cut-off search excerpt. (summary)"),
  ], 3),
  "Sources: <code>SD/sq-private/leankit.json</code>; <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code>; <code>SD/sq-private/config.local.json</code>")

# ---------------- Part 3 ----------------
DIV(3, "The Fact Store is the one place writes go through; the Policy Engine checks data against policies; Slice 1 is the first policy check. (summary)")
S(3, "The Fact Store: what it is and is not",
  "<b>What this means:</b> The Fact Store is meant to be the single write path, per customer environment; it keeps facts only and is not the governance path, and replacing today’s systems of record comes later. (summary)",
  kv([
    ("What it is", "One place where every platform write goes through, in order, per customer environment (a <q>tenant</q>). Quote: <q>the single write pass</q> and <q>each tenant is standalone</q>."),
    ("What it stores", "(summary) Facts only. <q>It is not the calculation store.</q> Each capability keeps its own derived data."),
    ("What it is not", "(summary) <q>It’s the write path, not the governance path.</q> Rule engines and authorization run on top of it."),
    ("Later", "(summary) Over time it is meant to replace today’s systems of record (AdaptiveWork on Oracle, Portfolios on SQL Server), but that is later: <q>a downstream consequence, sequenced by separate decisions</q>."),
    ("Where the data lives", "(summary) A <q>metadata store plus many tenant-sharded relational data stores</q> (customer data split across ordinary databases by customer; wording mine); the data stores are PostgreSQL (a database product; wording mine); about 200 groups (sets of tenants) per store. The metadata store tracks which tenant lives in which data store; its technology is not chosen yet (DynamoDB, S3, ElastiCache named as candidates; storage services, wording mine)."),
  ]),
  "Source: [[ADR21|ADR-0021]]")
DIAG = v1.DIAGRAM
DIAG = re.sub(r"<figcaption>.*?</figcaption>", "<figcaption>A write passes through four ordered steps, and reads come only from replicas. Dashed arrows are plans or options, not settled flows.</figcaption>", DIAG, flags=re.S)
S(3, "How a write and a policy check flow",
  "<b>What this means:</b> Every write goes in through the Fact Writer, takes four ordered steps, and is read back from a replica through the Fact Reader; how a policy check gets its data is not settled: a policy REST route is planned to call the policy SDK, which calls the fact reader, but Shawn said it is still up in the air. (summary)",
  split(DIAG,
    card("Four steps (summary)", "1. Resolve the tenant. 2. One ordered write pass. 3. Copy to at most two read replicas (read-only copies of the database). 4. <q>Emit an absolute-value fact event</q> (a message announcing a fact’s new value; wording mine). <q>Reads are never served from the writing (primary) node</q>.") +
    card("Fact Reader and Fact Writer", "The read door and write door to the Fact Store (named on other teams’ dependency rows). In the 2026-11-04 walkthrough: facts are registered by type (for example policy), which creates the database tables; reads come from a replica, writes go to the primary. (summary)") +
    card("The policy path", "Per the 2026-11-04 meeting (summary), a policy REST route calls the policy SDK, which calls the fact reader. Shawn Lacroix also said <q>That's still up in the air about how we get that data.</q>"), "fig"),
  "Sources: [[ADR21|ADR-0021]]; [[NEB|Nebula plan]]; [[T1104|Teams transcript 2026-11-04]]; Bhavin Patel, [[T1022|Teams transcript 2026-10-22]]; [[LEDGER|Ledger HLD]]; [[S1G|S1-G]]; Shawn Lacroix, 2026-11-04 meeting, summarized in <code>agent-workspace/.../reports/sections/3-teams.md</code>")
S(3, "A related proposal, and the read side",
  "<b>What this means:</b> Not stated in the sources: that ADR-0030 is KITT’s; it is a separate proposal (author Moshe Torban per the research notes) in which the Fact Store acts as host for commit-time packages. (summary)",
  cards([
    ("ADR-0030: what it proposes", "(summary) At commit time, the Fact Store runs each capability’s small <q>package</q>, and writes notifications to an <q>outbox</q> table that a <q>relay</q> publishes to an event stream. Status PROPOSED, ten open questions all owner <q>TBD</q>."),
    ("The words in it", "Outbox and relay: a waiting list of messages and the worker that sends them on; an event stream is the feed they are sent to (wording mine). A <q>package</q> is a capability’s small piece of code that the Fact Store runs (wording mine)."),
  ], 2),
  "Source: [[ADR30|ADR-0030]]")
S(3, "The Policy Engine",
  "<b>What this means:</b> The Policy Engine runs customer-defined if-then policies, results come in five kinds, and Shawn said that for future rules an LLM cannot be used because checks must be repeatable. (summary)",
  cards([
    ("What it is", "It <q>evaluates information against customer-defined policies</q>. Plain meaning: <q>When something happens or reaches a condition, then take an approved response.</q>"),
    ("Policy shape and results", "(summary) One generic policy shape (ID, name, type, owner, status, version, scope, target object, trigger, condition, threshold, severity, response). Results (the possible outcomes of a policy check; wording mine): Pass, Warn, Noncompliant, Conditional, Unknown. <q>The system should not report a false pass when required data is missing or stale.</q>"),
    ("Life cycle and name", "(summary) Draft, In review, Active, Paused, Retired; each change makes a new version. Naming rule on that page: use <q>Policy Engine</q>; avoid <q>Rule Engine</q>."),
    ("Repeatable (Shawn Lacroix, on future rules)", "<q>we can't use an LLM here because it has to be repeatable, deterministic every time.</q> LLM = an AI language model; deterministic = same answer every time (wording mine)."),
  ], 2),
  "Sources: [[GOV|Governance in PI]]; Shawn Lacroix, [[T1021UI|Teams transcript 2026-10-21 design walkthrough]]")
S(3, "Slice 1, step by step",
  "<b>What this means:</b> Slice 1 is the first policy check; on 2026-10-21 Slack said two hardcoded policies and the same-day team meeting agreed to treat Slice 1 as one policy for now, and by 2026-10-28 four checks were listed, so the count is a disagreement (see Gaps). (summary)",
  steps([
    ("What it is", "(summary) The first build. Confluence defines one policy, the Outcome Alignment Policy: <q>Every in-scope initiative should have one or more valid linked outcomes.</q> Pass/Fail only, warn-only; 15 story pages (B3-1 to B3-6 policy object; C2-1 to C2-9 evaluation)."),
    ("The 2026-10-22 demo", "One predefined <q>outcome alignment</q> policy, evaluated every 24 hours or on demand, with a version tab and filters. (summary) <q>policy reads only data and it doesn't change anything in the source system.</q> (Bhavin Patel)"),
    ("Where the UI stops", "(summary) <q>as soon as the evaluation result displays, slice one stop.</q> New versions, notify-when-complete and create-policy are past Slice 1. (Bhavin Patel, 2026-10-21)"),
    ("How many policies", "2026-10-21: <q>2 Hardcoded policies for the slice 1</q> ([[PM_2POL|Slack]]); same-day meeting: <q>just consider there is only one policy.</q> ([[T1021WK|Teams]]). 2026-10-28: four checks listed; Elijah disputed that 3 and 4 were ever in Slice 1; Bhavin: stretch ([[PM_4CHK|Slack]])."),
  ], 4),
  "Sources: [[S1P|S1 - Policies]]; Bhavin Patel, [[T1022|Teams transcript 2026-10-22]]; [[T1021UI|Teams transcript 2026-10-21]]; [[PM_2POL|Slack]]; [[T1021WK|Teams 10-21 weekly]]; [[PM_4CHK|Slack]]")

# ---------------- Part 4 ----------------
DIV(4, "KITT’s members are listed two ways that do not match: Jackson’s list and the Confluence org page. (summary)")
S(4, "Two team lists, side by side",
  "<b>What this means:</b> Jackson’s list and the Confluence KITT column agree on five people, and differ on Josh Bush and Darren Martin (list only) and on Stuart Will, Bhavin Patel and Andre Richardson (column only); they are not reconciled. (summary)",
  compare([
    ("On both lists", "<b>Elijah Manor</b>: Yes (reviewer) / Lead.<br><b>Ryan Niemeyer</b>: Yes / Member.<br><b>Ryan Baumgardner</b>: Yes / Member.<br><b>Shawn Lacroix</b>: Yes / Member (written <q>Shawn LaCroix</q>).<br><b>Eric Totte</b>: Yes / Member."),
    ("Jackson’s list only", "<b>Josh Bush</b>: Yes / not in the column (appears as <q>Votes For</q> on ADR-0021).<br><b>Darren Martin</b>: Yes / not in the column (appears as <q>Votes For</q> on ADR-0021)."),
    ("Confluence column only", "<b>Stuart Will</b>: out (Jackson’s answer) / Member.<br><b>Bhavin Patel</b>: not on the list given / PM.<br><b>Andre Richardson</b>: not on the list given / Member."),
  ], "who counts as a KITT member: Jackson’s list (his answer in the task brief; not in the Squire files; quoted in <code>agent-workspace/.../reports/sections/1-squire.md</code> as <q>Josh Bush, Darren Martin, Ryan Niemeyer, Ryan Baumgardner, Shawn Lacroix, Eric Totte, Elijah Manor (reviewer)</q>) vs the Confluence Org Structure KITT column. Not reconciled; none picked."),
  "Sources: [[ORG|Org Structure]]; [[ADR21|ADR-0021]]; Jackson’s list: task brief")
S(4, "Roles on the team",
  "<b>What this means:</b> Elijah Manor leads and Bhavin Patel is PM; Ryan Baumgardner works on the front end and Ryan Niemeyer on the back end (Jackson, 2026-10-29); outside architects answer questions. (summary)",
  kv([
    ("Lead", "Elijah Manor, also described as Jackson’s manager; he runs the team meetings and grants transcript access. (summary)"),
    ("PM", "Bhavin Patel (product manager); organizes the <q>Weekly - PM &amp; KITT Dev Team</q> meeting; asked for a weekly 30-minute PM-Dev call."),
    ("Front / back end", "Ryan Baumgardner (<q>Ryan B</q>) is front end; Ryan Niemeyer (<q>Ryan N</q>) is back end (Jackson, 2026-10-29). Ryan B is also called <q>my senior</q> by Jackson. (summary)"),
    ("Who did what (as recorded)", "Eric Totte wrote the Confluence page <q>Fact Store - what is settled, and ten open questions</q> and slice-1-what-we-need.html; Josh Bush shared <q>Slice_1_Questions</q>; Darren Martin worked on the master store (branch factstore-master-store); Shawn Lacroix on branch fact-writer-and-unit-of-work. (summary) Those three files were not opened."),
    ("Architects outside the team", "Daniel (Daniel Rubinstein, author of ADR-0021) and Aaron (Aaron Luther) answer questions."),
  ]),
  "Sources: [[ORG|Org Structure]]; [[PM_CALL|Slack #2030-policy-engine-pm]]; [[ADR21|ADR-0021]]; <code>SD/sq-private/people.json</code> (no quote in the notes); <code>SD/sq-private/research/source-map-2026-10-29.md</code>; <code>SQ/research/week-2026-10-15/team-kitt.md</code>; <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code>")
S(4, "Teams that depend on KITT",
  "<b>What this means:</b> Aurora and Nebula say they depend on the Fact Store, Matrix’s gateway sits in front of KITT reads, Arrow’s enrichment sits beside the Fact Reader, and Catapult consumes Opportunities. (summary)",
  cards([
    ("Aurora", "Ontology, Outcome Management; lead Viktor Gustafsson. <q>we have a very clear dependency on Fact Store.</q> (Viktor Gustafsson, relayed by Elijah, 2026-10-22)"),
    ("Nebula", "Insight Engine, Ontology Mapping. Depends on KITT for Opportunities in the Fact Store, policy-violation events from <q>KITT: Policy Governance</q>, and <q>Fact Reader and Fact Writer, Fact Store</q>. The plan says: <q>Confirm with KITT before starting so we do not build against a moving shape.</q>"),
    ("Matrix", "Gateway, REST API &amp; MCP; lead Chaitanya N. The Gateway sits in front of KITT reads."),
    ("Arrow", "Ingestion, Arrow Flight; Enrichment. In the read flow, enrichment sits beside the Fact Reader. First fact store demo to another team: <q>this is the first time we have shown the fact store to any other team</q>."),
    ("Catapult", "Decision Queue UI: consumes Opportunities."),
  ], 3),
  "Sources: [[ORG|Org Structure]]; [[KITT_AUR|Slack #team-kitt]]; [[NEB|Nebula plan]]; [[LIVE|Live doc 2026-11-06]]; Elijah, 2026-11-04, [[PM_DEMO|Slack #2030-policy-engine-pm]]")
S(4, "Other teams KITT touches",
  "<b>What this means:</b> Cerebro owns the Ledger that policy results can be emitted to, KITT’s store enforces Nima’s permissions, and the design team finished the proposed policy-management design; who takes Unit of Work is a disagreement. (summary)",
  cards([
    ("Cerebro and the Ledger", "Cerebro owns the Ledger (<q>Owner Cerebro Team</q>), the <q>immutable, append-only record of every governed decision</q>; policy results can be emitted to it."),
    ("Keystone and Nima", "Keystone (Authentication / Authorization; lead John Mathis) and Nima (the authorization system; <q>Nima is the authority</q>): KITT’s store enforces Nima’s permissions. The page read does not say Keystone owns Nima."),
    ("Design / UI team", "Finished the proposed policy-management design: <q>all set with the proposed design for policy management</q> (Bhavin, 2026-10-16)."),
    ("Other teams named on the org page", "Catapult, Keystone, Matrix, Aurora, Arrow, Cerebro, Apollo, Design System. The list is from Squire’s glossary draft (not yet signed off); the org page is cited alongside it on the source page, and the org page research (5-docs.md) did not confirm Apollo or Design System. Unit of Work is shown differently in two sources; see Gaps and disagreements."),
  ], 2),
  "Sources: [[LEDGER|Ledger HLD]]; [[S1G|S1-G]]; [[ORG|Org Structure]]; [[ADR21|ADR-0021]]; [[PM_DESIGN|Slack #2030-policy-engine-pm]]; <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code> (draft not yet signed off)")

# ---------------- Part 5 ----------------
DIV(5, "Most terms come from ADR-0021 and Governance in PI; a few have no definition in the sources. (summary)")
S(5, "The Fact Store’s vocabulary",
  "<b>What this means:</b> Fact Store is the newer name for what the org page still calls the Mutation Store; Slack states the rename, the Confluence pages read do not. (summary)",
  kv([
    ("KITT", "The team: lead Elijah Manor, PM Bhavin Patel; areas Governance, Rules &amp; Policy, Mutation Store. [[ORG|Org Structure]]"),
    ("Fact Store", "The one write-and-record system for platform data. Renamed from <q>mutation store</q>: <q>also, we're calling it the fact store</q> (Josh Bush, 2026-10-22). [[ADR21|ADR-0021]]; [[KITT_FS|Slack #team-kitt]]"),
    ("Fact / Mutation Store", "<b>Fact:</b> a saved record of data (<q>the mutations</q>). <b>Mutation Store:</b> KITT’s area name on the org page; the Confluence pages read do not state that Fact Store is its new name; the Slack quote above does."),
    ("Fact Reader / Fact Writer", "The read door and write door to the Fact Store. [[NEB|Nebula plan]]"),
    ("Tenant / Group", "<b>Tenant:</b> one customer in one environment. <b>Group:</b> a set of tenants stored together (a storage grouping only). [[ADR21|ADR-0021]]"),
    ("Write pass / System of record / Nima", "<b>Write pass:</b> the single ordered step every write goes through. <b>System of record (SoR):</b> the place treated as the true copy. <b>Nima:</b> the authorization system whose permissions the store enforces. [[ADR21|ADR-0021]]"),
  ]),
  "Sources: [[ORG|Org Structure]]; [[ADR21|ADR-0021]]; [[KITT_FS|Slack #team-kitt]]; [[NEB|Nebula plan]]")
S(5, "Policy and Slice 1 vocabulary",
  "<b>What this means:</b> Slice 1’s policy ties Initiatives to Outcomes in a many-to-many link, and policy results can go to the Ledger owned by Cerebro. (summary)",
  kv([
    ("Policy Engine / Atomic check", "<b>Policy Engine:</b> if-then checks on portfolio data with an explained result. <b>Atomic check:</b> one policy test on one item using its current data. [[GOV|Governance in PI]]"),
    ("Slice 1", "The first build; see What KITT is building. [[S1P|S1 - Policies]]"),
    ("Initiative / Outcome", "A work item and the result it should serve; many-to-many link. [[S1P|S1 - Policies]]"),
    ("Ledger", "Append-only record of decisions (Cerebro team). [[S1G|S1-G]]"),
    ("Proposal terms", "<b>Host / Package / Outbox / Relay / Change record / Notification:</b> defined in a table on the ADR-0030 page. [[ADR30|ADR-0030]]"),
    ("Squire’s note: Policy, Unit of Work", "<b>Policy:</b> <q>applies_to, predicate, effect (warn, block, escalate)</q>. <b>Unit of Work:</b> <q>They all commit or none do</q>. <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code> (draft, not yet signed off)"),
  ]),
  "Sources: [[GOV|Governance in PI]]; [[S1P|S1 - Policies]]; [[S1G|S1-G]]; [[ADR30|ADR-0030]]; <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code>")
S(5, "Terms without a definition",
  "<b>What this means:</b> Not stated in the sources: definitions for Unit of Work (on Confluence), WBS, and the terms below; the research notes name them but do not define them. (summary)",
  cards([
    ("<q>fax store</q>", "In the 2026-10-28 notes means Fact Store. <code>SD/docs/adr/0025-fax-store-in-the-2026-10-28.md</code> (title; no quote)"),
    ("Listed, not defined", "Other terms Squire’s glossary draft lists, without definitions in the research notes: BRE, WRE, Policy Governance, Consistency Orchestrator, Onetology, Service Fabric, Dovetail, PVDS, Scotty. Gap; fix: read <code>SD/docs/reference/GLOSSARY.md</code> (not read)."),
    ("Unit of Work and WBS", "<b>Unit of Work:</b> no definition found on the Confluence pages read. <b>WBS:</b> appears on the live doc as <q>Transform Common WBS to PI Initiatives</q>, not defined there. [[LIVE|Live doc]]"),
  ], 3),
  "Sources: <code>SD/docs/adr/0025-fax-store-in-the-2026-10-28.md</code>; <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code>; [[LIVE|Live doc]]")

# ---------------- Part 6 ----------------
DIV(6, "Dated milestones from July 2026 to 2026-11-10, from the Fact Store design to the first merged code. (summary)")
S(6, "July to 2026-10-28",
  "<b>What this means:</b> The Fact Store design (ADR-0021) was dated in July, the Slice 1 policy pages were still IN PROGRESS and NOT STARTED in early October, and the first policy decisions, demo and pull request came between 2026-10-21 and 2026-10-27. (summary)",
  steps([
    ("July", "2026-07-09: ADR-0021 (Fact Store) dated; author Daniel Rubinstein; last updated 2026-10-23; status PROPOSED, 5 <q>Votes For</q>. 2026-07-20: ADR-0008 (Topaz as policy engine) marked <q>Rejected — 2026-07-20</q> in a search summary (page not opened)."),
    ("Early October", "<q>S1 - Policies</q> page last updated 2026-10-06, status IN PROGRESS; the Slice 1 policy story pages show <q>NOT STARTED</q> in their summaries (dated 2026-10-06). 2026-10-16: design team finished the proposed policy-management design."),
    ("2026-10-21 and 10-22", "10-21: Bhavin’s decision <q>2 Hardcoded policies for the slice 1</q>; same day: design walkthrough, weekly PM &amp; KITT meeting, Slice 1 Figma section published. 10-22: weekly demo showed the policy screens built by KITT devs; team settled on the name <q>fact store</q>; Ryan Niemeyer posted four branches (Framework, Capabilities, policy-playground, Runtime) holding the work."),
    ("2026-10-26 to 10-28", "10-26: Shawn Lacroix’s back-end to-dos: DynamoDB for the store, reader hits the database directly, policy APIs as a thin gateway wrapper, move policy evaluation to the new repo. 10-27: Ryan Baumgardner opened the first policy pull request (<q>initial API and UI for policies</q>). 10-28: Bhavin listed four Slice 1 checks; Elijah disputed that checks 3 and 4 were ever in Slice 1; Bhavin: stretch goals."),
  ], 4),
  "Sources: [[ADR21|ADR-0021]]; [[ADR08|ADR-0008]]; [[S1P|S1 - Policies]]; [[S1C23|S1 C2-3]]; [[PM_DESIGN|Slack]]; [[PM_2POL|Slack]]; [[UX_FIGMA|Slack #2030-policy-engine-ux]]; [[T1022|Teams transcript]]; [[KITT_FS|Slack]]; [[KITT_BR|Slack]]; <q>make the reader hit db directly and not grpc</q>, [[KITT_SHAWN|Slack #team-kitt]]; <code>SD/config.local.json</code> (no quote in the notes); [[PR10444|dovetail PR #10444]]; <q>In Slice 1 we have following Policies checks:</q>, [[PM_4CHK|Slack]]")
S(6, "2026-11-01 to 2026-11-10",
  "<b>What this means:</b> By 2026-11-06 the Fact Store storage engine and first Fact Store and policy work had merged (PR #64 says it is far from complete), and on 2026-11-09 the first policy screen merged. (summary)",
  steps([
    ("2026-11-01 to 11-04", "11-01: ADR-0030 (enrichment at commit) last updated, PROPOSED. 11-03: Ryan Niemeyer’s next-week notes: review fact contracts, read at a snapshot id, policy run columns, run policy evaluation every 24 hours instead of eventing. 11-04: fact reader contract walkthrough with the enrichment team; first fact store demo to another team (Arrow, Enrichment)."),
    ("2026-11-05 and 11-06", "11-05/06: Framework PR #104 (storage engine) and Capabilities PR #64 (initial fact store and early policy work) merged 2026-11-06; PR #64 says it is far from complete (no tests, primary keys not correct, hardcoded policy). 11-06: Nebula plan: all Insight Engine cards <q>NEW REQUESTS</q>, unassigned, size 0; KITT event contract <q>may not exist yet</q>."),
    ("2026-11-09 and 11-10", "11-09: dovetail PR #10444 (policy grid) merged; PR #10531 (toolbar and filter) opened. 11-10: Org Structure page last updated."),
  ], 3),
  "Sources: [[ADR30|ADR-0030]]; <q>policy evaluation - just run 24 hours instead of eventing initiating schedule</q>, [[KITT_RN|Slack]]; [[T1104|Teams transcript]]; [[PM_DEMO|Slack]]; [[PR104|PR #104]]; [[PR64|PR #64]]; [[NEB|Nebula plan]]; [[PR10444|PR #10444]]; [[PR10531|PR #10531]]; [[ORG|Org Structure]]")

# ---------------- Part 7 ----------------
DIV(7, "Slack, Teams meetings and GitHub for 2026-10-11 to 2026-11-10: what KITT settled, showed and merged. (summary)")
S(7, "Slack: #team-kitt, first half",
  "<b>What this means:</b> In #team-kitt the team settled on the name “fact store”, shared its branches, was told Aurora depends on it, and listed back-end next steps. (summary)",
  cards([
    ("2026-10-22 · The name", "Settled on <q>fact store</q> (earlier <q>mutation store</q> / <q>master store</q>). (summary) <q>also, we're calling it the fact store</q>, jbush. [[KITT_FS|link]]"),
    ("2026-10-22 · Branches", "Ryan Niemeyer posted the four branches with the current fact store work. (summary) <q>Branches from our current state:</q> [[KITT_BR|link]]"),
    ("2026-10-22 · Aurora", "Aurora says it depends on the fact store and asked when it could read and write. (summary) <q>we have a very clear dependency on Fact Store.</q> [[KITT_AUR|link]]"),
    ("2026-10-26 · Back-end to-dos", "Shawn Lacroix’s backend to-dos. (summary) <q>make the reader hit db directly and not grpc</q> [[KITT_SHAWN|link]]"),
    ("2026-10-27 · Policy Engine’s job", "Josh Bush on what the Policy Engine is responsible for. (summary) <q>creating rules and making sure that we have local copies of the data</q> [[KITT_JOSH|link]]"),
    ("2026-11-03 · Next week", "Ryan Niemeyer’s next-week notes. (summary) <q>policy evaluation - just run 24 hours instead of eventing initiating schedule</q> [[KITT_RN|link]]"),
  ], 3),
  "Source: Slack #team-kitt (links in the cards)", group="Slack")
S(7, "Slack: #team-kitt, second half",
  "<b>What this means:</b> Late in the window the team questioned the tenant in the fact identity, what <code>InScope</code> means, and whether the Insight Engine demo overlaps the policy engine’s job. (summary)",
  cards([
    ("2026-11-05 · Tenant in the fact identity", "Architecture reportedly rejected estate id (tenant) in the fact identity; type was <q>a maybe</q>. (summary) <q>estate id is a no go from architecture</q>, jbush. [[KITT_ESTATE|link]]"),
    ("2026-11-09 · InScope", "Eric Totte found the meaning of <code>Initiative.InScope</code> is disputed between PMs. (summary) <q>Initiative.InScope</q> mystery into PM's disagreeing [[KITT_INSCOPE|link]]"),
    ("2026-11-09 · Overlap?", "Shawn Lacroix questioned whether the Insight Engine demo overlaps the policy engine’s job. (summary) <q>Seems to be doing what the policy engine's job is?</q> [[KITT_OVERLAP|link]]"),
  ], 3),
  "Source: Slack #team-kitt (links in the cards)", group="Slack")
S(7, "Slack: #2030-policy-engine-pm",
  "<b>What this means:</b> In the PM channel Bhavin set the weekly PM-Dev call, the Slice 1 policy count moved from two hardcoded policies to four listed checks (3 and 4 disputed), and KITT showed the fact store to another team. (summary)",
  cards([
    ("2026-10-13 · PM-Dev call", "Bhavin asked for a weekly 30-minute PM-Dev call (Wednesdays). (summary) <q>30min weekly call PM-Dev on ongoing work and Q&amp;A</q> [[PM_CALL|link]]"),
    ("2026-10-21 · Two hardcoded policies", "Two hardcoded policies for Slice 1. <q>2 Hardcoded policies for the slice 1</q> [[PM_2POL|link]]"),
    ("2026-10-28 · Four checks", "Four policy checks posted; Elijah disputed that 3 and 4 were ever in Slice 1; Bhavin: stretch, added after the UI walkthrough. (summary) <q>In Slice 1 we have following Policies checks:</q> [[PM_4CHK|link]]"),
    ("2026-11-04 · First demo", "First fact store demo to another team (Arrow, Enrichment). <q>this is the first time we have shown the fact store to any other team</q>, Elijah. [[PM_DEMO|link]]"),
    ("2026-11-04 · Knowledge transfer", "KITT tasked with knowledge transfer of AgilePlace information to a CIC team. (summary) <q>help knowledge transfer agileplace information</q>, Elijah. [[PM_KT|link]]"),
    ("2026-11-09 · InScope question", "Eric Totte asked how <code>InScope</code> is defined for Initiatives; thread has 6 replies (not read). (summary) <q>Is this a user or system determined field?</q> [[PM_INSCOPE|link]]"),
  ], 3),
  "Source: Slack #2030-policy-engine-pm (links in the cards)", group="Slack")
S(7, "Slack: #2030-policy-engine-ux and #p1-pd-pm-all, to 11-03",
  "<b>What this means:</b> The design team published the Slice 1 Figma section, and in the all-PM channel KITT introduced itself, the Nebula demo covered authorization checks and a skeleton application was announced. (summary)",
  cards([
    ("ux · 2026-10-21 · Figma", "Kaitlin Noonan published the focused Slice 1 Figma section. (summary) <q>I've created the focused section for slice 1</q> [[UX_FIGMA|link]]"),
    ("ux · 2026-10-19, 10-22 · Comps", "Elijah asked for the Figma comps ahead of the Wednesday policy-management meeting. (summary) <q>would it be possible to share the figma comps in advance</q> [[UX_CHAN|channel link]]; message link not captured"),
    ("all · 2026-10-30 · KITT intro", "Ryan Niemeyer introduced KITT to other devs. <q>Our team (KITT) is building the fact (mutation) store and policy functionality.</q> [[PMALL_INTRO|link]]"),
    ("all · 2026-10-30 · Nebula demo", "Nebula demo on authorization checks for insights. (summary) <q>only show someone an insight if they have access</q>, Chris Hennig. [[PMALL_NEB|link]]"),
    ("all · 2026-11-03 · Skeleton app", "Chris Mobley announced a small cross-team group (Nov 4-13) to get a skeleton end-to-end application running. (summary) <q>getting a \"skeleton\" application up and running by the end of next week</q> (as shown in the Slack note) [[PMALL_SKEL|link]]"),
  ], 3),
  "Sources: Slack #2030-policy-engine-ux and #p1-pd-pm-all (links in the cards)", group="Slack")
S(7, "Slack: #p1-pd-pm-all on 2026-11-09, and quiet channels",
  "<b>What this means:</b> On 2026-11-09 the Insight Engine demo and Daniel Rubinstein\u2019s comment bear on what the Fact Reader should supply; three other channels were quiet. (summary)",
  cards([
    ("all · 2026-11-09 · Insight Engine", "Insight Engine demo uses embeddings to cut LLM calls for suggested initiative-outcome links. (summary) <q>comparing embeddings of the outcomes and initiatives</q>, Chris Hennig. [[PMALL_EMB|link]]"),
    ("all · 2026-11-09 · Enrichment", "Daniel Rubinstein said Enrichment, not Fact Reader, should supply initiatives. (summary) <q>use Enrichment instead of Fact Reader</q> [[PMALL_ENR|link]]"),
    ("#2030-policy-engine-arch", "No messages returned for the window (empty result, no error). Slack read tool, summarized in <code>agent-workspace/.../reports/sections/2-slack.md</code>."),
    ("#p1-kitt-cat-key", "Only check-in chatter in the window; no work topics. (summary) <q>Half day for flight to Chicago. Returning 10/21</q> [[CATKEY|channel link]]; message link not captured"),
    ("#scotty-ai-orchestration", "No topic discussion; channel made public 2026-10-22. <q>made this channel *public*</q>, slackbot, [[SCOTTY|link]]"),
  ], 3),
  "Sources: Slack #p1-pd-pm-all (links in the cards) and the quiet channels", group="Slack")
S(7, "Teams: the 2026-10-21 and 2026-10-22 meetings",
  "<b>What this means:</b> The 2026-10-21 meetings fixed what is in Slice 1 (new versions, notify-when-complete and create-policy are past it; one policy for now) and the 2026-10-22 demo showed the screens. (summary)",
  cards([
    ("10-21 · UI Walkthrough with Design Team", "<q>Policy Mgmt. – UI Walkthrough with Design Team</q>. (summary) Design showed the policy screens; most is past Slice 1. Decision: new versions, notify-when-complete and create-policy are past Slice 1. Actions: design to build a Slice 1-only version plus a <q>future vision</q> section; Bhavin to try another policy example; <q>Last synced</q> button to be removed. Open, not settled: policy IDs as prefixed text vs a number. <q>Right, because it's hard-coded, there's no way to create a new one.</q> (Elijah Manor); <q>No, this is not in the slice one.</q> (Bhavin Patel) [[T1021UI|transcript]]"),
    ("10-21 · Weekly - PM &amp; KITT Dev Team", "(summary) The team agreed to treat Slice 1 as one outcome-alignment policy for now. Action: Bhavin to check with Erik Peterson about the other direction. Decision: show what exists now at the next morning’s PI demo; Bhavin records it and talks over it. <q>just consider there is only one policy.</q> (Bhavin Patel); <q>You show this and then you show the real thing later and then you've shown progress.</q> (Josh Bush) [[T1021WK|transcript]]"),
    ("10-22 · PI Weekly Demo", "<q>Portfolio Intelligence (2030) Weekly Demo</q>. (summary) Bhavin showed the policy screens. <q>just a big thanks to Kit Dev team and the UI team to make this happen that quickly.</q> [[T1022|transcript]]"),
  ], 3),
  "Sources: [[T1021UI|transcript 10-21 UI]]; [[T1021WK|transcript 10-21 weekly]]; [[T1022|transcript 10-22]]", group="Teams meetings")
S(7, "Teams: the enrichment team and the gateway demo",
  "<b>What this means:</b> The enrichment team asked to meet KITT about the fact reader, and the 2026-11-04 walkthrough covered the fact reader, policy cadence and who owns the REST API; the 2026-11-05 demo showed the Matrix gateway calling the fact reader and writer. (summary)",
  cards([
    ("10-29 · PI Weekly Demo", "(KITT not a presenter). (summary) Enrichment team to meet KITT about the fact reader and policy governance. <q>we will have a meeting with Elijah and team for fact reader</q> (Sudheera Ravichettu) [[T1029|transcript]]"),
    ("11-04 · Factreader contract discussion", "(summary) Josh and Shawn walked the enrichment team through the fact reader. Position: <q>I don't think that we need enrichment from you at the moment.</q> (Josh Bush); policies run on a <q>24-hour cadence</q>. API ownership: the plan is a REST module per capability that the gateway loads; Dhiraj Kumar said Matrix owns the REST API, MCP tool and identity translation for initiatives; Josh said it was unsettled. (summary) Actions: enrichment team to talk to Daniel <q>tomorrow</q>; another meeting once KITT knows what policy data needs enrichment. [[T1104|transcript]]"),
    ("11-05 · PI Weekly Demo", "(attendee list not checked). (summary) Matrix gateway demo of a generic create/read/update/delete API calling the fact reader and writer. <q>So that's the reason why we wanted to go ahead with path 1 to start with.</q> (Priyanka Ghosh) [[T1105|transcript]]"),
  ], 3),
  "Sources: [[T1029|transcript 10-29]]; [[T1104|transcript 11-04]]; [[T1105|transcript 11-05]]", group="Teams meetings")
S(7, "Teams: chat and calendar only",
  "<b>What this means:</b> These meetings have no transcript, so only chat lines and calendar entries are on record, and chat lines are not a record of what was decided aloud. (summary)",
  cards([
    ("2026-10-28 · Weekly - PM &amp; KITT Dev Team (chat)", "No transcript; meeting chat only. <q>We aren't missing just the data, we are missing the capability that provides it from the architecture.</q> (Darren Martin) Same chat: Bhavin held off on a weekly grooming meeting: <q>I will hold off on setting up the weekly grooming meeting for now, but let's keep the weekly team meeting on the schedule.</q> [[CH1028|chat]]"),
    ("2026-11-09 · KITT Chat", "No transcript; meeting chat only. <q>If we have bandwidth for someone to dig into policy stuff that would prob make Bhavin happy</q> (Elijah Manor) [[CH1109A|chat]]. Same chat: <q>would it be helpful for me to make another meeting with Daniel this week?</q> (Elijah Manor) [[CH1109B|chat]]"),
    ("2026-10-26 · KITT Chat", "No transcript; chat only: Eric Totte shared the Confluence folder where other teams post low-level designs <q>once we settle on any contracts</q>. (summary) [[CH1026|chat]]"),
    ("Calendar only", "Governance Quick Sync on 10-14, 10-21, 10-28 all cancelled (<q>We have stuff to do. This was intended for when we didn't have stuff to do :)</q>); LearnKit weekly learning sessions (not project meetings); KITT Chat 11-02 and Weekly 10-14 and 11-04 with no transcript. (summary) Outlook calendar, summarized in <code>agent-workspace/.../reports/sections/3-teams.md</code>"),
  ], 2),
  "Sources: [[CH1028|chat 10-28]]; [[CH1109A|chat 11-09]]; [[CH1109B|chat 11-09]]; [[CH1026|chat 10-26]]; <code>agent-workspace/.../reports/sections/3-teams.md</code>", group="Teams meetings")
S(7, "GitHub: Capabilities and Framework",
  "<b>What this means:</b> Framework #104 (storage engine) and Capabilities #64 (first fact store and policy work) merged on 2026-11-06 and #67 was closed without merging; the commit counts show 1 commit by pv-slacroix in each repo and none by other named team logins. (summary)",
  cards([
    ("Capabilities #64", "<q>Initial factstore and early policy work</q> (pv-slacroix): created 2026-11-05, merged 2026-11-06; approved by dmartin-planview, pv-rniemeyer, vrimkus. (summary) [[PR64|PR #64]]"),
    ("Capabilities #67", "<q>Fix review findings on the fact store and policy engine (#64)</q> (dmartin-planview): created and closed 2026-11-06, not merged. (summary) [[PR67|PR #67]]"),
    ("Framework #104", "<q>Add the storage engine for the fact store</q> (pv-slacroix): created 2026-11-04, merged 2026-11-06; the write path, the reader’s server side, per-tenant id blocks and the DynamoDB metadata store. Approved by stp-pv, pv-rniemeyer, dmartin-planview. (summary) [[PR104|PR #104]]"),
    ("Commits in the window", "Commits on the default branch in the window: Capabilities 43 (1 by pv-slacroix, 0 by other named team logins), Framework 83 (1 by pv-slacroix, 0 by other named team logins); 4 commits touch projects/PI in dovetail (2 dawik, 1 pv-rbaumgardner, 1 PushkarChandPlanView). <code>gh api</code> results, summarized in <code>agent-workspace/.../reports/sections/4-github.md</code>"),
  ], 2),
  "Sources: [[PR64|PR #64]]; [[PR67|PR #67]]; [[PR104|PR #104]]; <code>agent-workspace/.../reports/sections/4-github.md</code>", group="GitHub")
S(7, "GitHub: dovetail (front end)",
  "<b>What this means:</b> dovetail #10444 (policy grid) merged on 2026-11-09 and #10531 (toolbar and filter) was opened the same day; other authors’ pull requests on projects/PI are context, not named team members. (summary)",
  cards([
    ("dovetail #10444", "<q>feat(PI): initial policy api and ui scaffolding with policy grid</q> (Ryan Baumgardner): created 2026-10-27, merged 2026-11-09. (summary) [[PR10444|PR #10444]]"),
    ("dovetail #10531", "<q>feat(PI): adds initial policy toolbar and filter</q> (Ryan Baumgardner): created 2026-11-09, open. (summary) [[PR10531|PR #10531]]"),
    ("Other authors’ PRs", "Other authors’ dovetail PRs touching projects/PI (context, not named team members): #10443, #10499, #10513, #10533, #10535 (Outcome Tracking). [[PR10443|dovetail PR #10443]] (same pattern for the other numbers); <code>agent-workspace/.../reports/sections/4-github.md</code>"),
  ], 3),
  "Sources: [[PR10444|PR #10444]]; [[PR10531|PR #10531]]; [[PR10443|PR #10443]]; <code>agent-workspace/.../reports/sections/4-github.md</code>", group="GitHub")

# ---------------- Part 8 ----------------
DIV(8, "Start with the pages that say who is on KITT, how the Fact Store is designed and what the Policy Engine is. (summary)")
S(8, "Pages to read first",
  "<b>What this means:</b> Org Structure says who is on KITT, ADR-0021 is the Fact Store design, Governance in PI defines the Policy Engine, and S1 - Policies is the Slice 1 policy and its 15 story pages. (summary)",
  kv([
    ("[[ORG|Org Structure - Foundation Capabilities]]", "Who is on KITT and which teams own what (Confluence, PlanviewOne, updated 2026-11-10)."),
    ("[[ADR21|ADR-0021 Fact Store]]", "The design of the Fact Store (Confluence, status PROPOSED, updated 2026-10-23)."),
    ("[[GOV|Governance in PI: Definition, Policy Engine, and MVP Scope]]", "What the Policy Engine is and its first version (updated 2026-10-16)."),
    ("[[S1P|S1 - Policies]]", "The Slice 1 policy and its 15 story pages (updated 2026-10-06)."),
    ("[[NEB|Nebula Execution Plan]]", "What another team needs from KITT (updated 2026-11-06)."),
    ("[[ADR30|ADR-0030 Capture enrichment at the commit]]", "A related proposal (updated 2026-11-01)."),
    ("[[LIVE|Live doc 2026-11-06]]", "Draft sequence diagrams of the read flow (Fact Reader, gateway, enrichment)."),
  ]),
  "Sources: the linked Confluence pages")
S(8, "Code, recordings and what was not opened",
  "<b>What this means:</b> The merged code and two Teams transcripts show how the Fact Store and Slice 1 are described in code and aloud; three items in Squire’s notes were not opened. (summary)",
  kv([
    ("[[PR104|Framework PR #104]] and [[PR64|Capabilities PR #64]]", "Merged fact store code (PR #64 is described as first work, far from complete)."),
    ("[[T1104|Teams transcript: Factreader contract discussion, 2026-11-04]]", "A spoken walkthrough of the fact reader by Josh and Shawn."),
    ("[[T1021UI|Teams transcript: Policy Mgmt UI Walkthrough, 2026-10-21]]", "What Slice 1 does and does not include."),
    ("Not opened in this research", "Listed in Squire’s notes: Eric Totte’s Confluence page <q>Fact Store - what is settled, and ten open questions</q>, Josh Bush’s <q>Slice_1_Questions</q>, slice-1-what-we-need.html. <code>SQ/research/week-2026-10-15/team-kitt.md</code>"),
  ]),
  "Sources: the linked pages and transcripts; <code>SQ/research/week-2026-10-15/team-kitt.md</code>")

# ---------------- Part 9 ----------------
DIV(9, "Where sources disagree, both sides are shown and none is picked; where there is a gap, it is shown as a gap with a fix. (summary)")
def dis(title, a, b, axis):
    return ("<h3 class='dt'>%s</h3>" % title) + compare([("Source A", a), ("Source B", b)], axis, 2)
DISCTX = "<b>What this means:</b> Both sides of each disagreement are shown and none is picked. (summary)"
S(9, "Disagreements: who is on the team, and who owns Unit of Work",
  DISCTX,
  dis("Team list", "Jackson’s list: Josh Bush, Darren Martin, Ryan Niemeyer, Ryan Baumgardner, Shawn Lacroix, Eric Totte, Elijah Manor (reviewer); Stuart Will out. (task brief)",
      "[[ORG|Org Structure]]: lead Elijah Manor; members Ryan Baumgardner, Stuart Will, Shawn LaCroix, Eric Totte, Andre Richardson, Ryan Niemeyer; PM Bhavin Patel. Josh Bush and Darren Martin not in that column.",
      "who is on the team.") +
  dis("Who owns Unit of Work", "[[ORG|Org Structure]]: <q>Unit Of Work Tracker</q> is a Lumen area (lead Oren Tamam).",
      "Squire’s notes: it sits in the <q>TBD column</q>. Elijah 2026-10-21: <q>A team is coming over to take the Unit of Work</q>; you (2026-10-22): <q>I don't know which team is taking Unit of Work.</q>",
      "which team owns it."),
  "Sources: task brief; [[ORG|Org Structure]]; [[KITT_UOW|Slack]]; <code>SQ/ASKS-VERBATIM.md</code>")
S(9, "Disagreements: Slice 1 policies and status",
  DISCTX,
  dis("Slice 1: how many policies", "[[S1P|S1 - Policies]]: one policy, the Outcome Alignment Policy. [[T1021WK|Teams 2026-10-21]]: <q>just consider there is only one policy.</q>",
      "Bhavin 2026-10-21: <q>2 Hardcoded policies for the slice 1</q> ([[PM_2POL|Slack]]). 2026-10-28: four checks listed ([[PM_4CHK|Slack]]); Elijah disputed that 3 and 4 were ever in Slice 1; Bhavin: stretch.",
      "one policy or two (or four) in Slice 1.") +
  dis("Slice 1 status", "[[S1P|S1 - Policies]]: IN PROGRESS; story pages <q>NOT STARTED</q> ([[S1C23|S1 C2-3]]).",
      "[[S1C|S1-C]]: summary says <q>C2 - Policy Evaluation - Bhavin Patel DONE</q>. Not reconciled.",
      "whether evaluation is done."),
  "Sources: [[S1P|S1 - Policies]]; [[T1021WK|Teams 2026-10-21]]; [[PM_2POL|Slack]]; [[PM_4CHK|Slack]]; [[S1C23|S1 C2-3]]; [[S1C|S1-C]]")
S(9, "Disagreements: is the store built, and where does it keep data",
  DISCTX,
  dis("Is the Fact Store built?", "<code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code>: ADR-0030 <q>describes a system that does not exist yet</q>; a shared HTML guide (10-28) describes a running one with Postgres and an outbox relay to Kafka. Build status unclear. Confluence pages read do not say it is built.",
      "[[PR104|Framework PR #104]] merged 2026-11-06 (storage engine) and the [[T1104|2026-11-04 walkthrough]] describe the fact reader and write path; [[PR64|PR #64]] says it is far from complete.",
      "whether the Fact Store exists yet.") +
  dis("Where the store keeps data", "[[ADR21|ADR-0021]]: PostgreSQL data stores; metadata store technology not chosen (DynamoDB a candidate).",
      "[[KITT_SHAWN|Slack 2026-10-26]]: Shawn’s to-do list includes <q>DynamoDB for the store</q> (summary). [[PR104|PR #104]]: metadata store on DynamoDB.",
      "what technology holds the metadata."),
  "Sources: <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code>; [[PR104|PR #104]]; [[T1104|transcript 2026-11-04]]; [[PR64|PR #64]]; [[ADR21|ADR-0021]]; [[KITT_SHAWN|Slack 2026-10-26]]")
S(9, "Disagreement: Mutation Store or Fact Store",
  DISCTX + " The one claim about the rename that could not be checked is shown below the strip.",
  dis("Mutation Store vs Fact Store", "[[KITT_FS|Slack]]: <q>also, we're calling it the fact store</q>.",
      "[[ORG|Org Structure]] still lists <q>Mutation Store</q>; the Confluence pages read do not state the rename.",
      "what the store is called.") +
  cards([("Unverified claim (Glean)", "Glean returned an AI-generated <q>Team Activity Digest</q> that claims Slack renamed Mutation Store to Fact Store; unverified, not used as fact.")], 1),
  "Sources: [[KITT_FS|Slack]]; [[ORG|Org Structure]]; <code>agent-workspace/.../reports/sections/5-docs.md</code>")
GAPSRC = "Source: gaps in the research notes"
S(9, "Gaps: what was not found",
  "<b>What this means:</b> Each gap is shown as a gap, not filled, with the fix the research notes propose. (summary)",
  cards([
    ("No mission statement", "No written KITT mission statement found. Searched: Glean review (<code>SD/sq-private/notes/2026-11-04-glean-review-facts-page-dod.md</code>). Fix: ask Elijah Manor."),
    ("No KITT page", "No Confluence page titled <q>KITT</q> and no KITT team home page found in PSP0, PlanviewOne or PortfolioIntelligence. Fix: ask for the team space or read #team-kitt."),
    ("Unit of Work", "No Confluence page defines it. Fix: ask Elijah or read the Matrix overview deck."),
    ("Who wrote the pages", "Whether ADR-0021 and Governance in PI were written by KITT is not stated (authors shown: Daniel Rubinstein and Bhavin Patel). Fix: ask Elijah which pages KITT owns."),
    ("Your to-dos", "No to-dos assigned to you by your senior (Ryan B) were found. <code>SD/sq-private/research/source-map-2026-10-29.md</code> Fix: ask Ryan B."),
    ("GitHub", "No PRs found where Eric Totte, Josh Bush or Elijah Manor is author, reviewer or involved; the pv-slacroix login has no profile name, so its match to Shawn Lacroix is by login only (unconfirmed). Team repos ps-p0/pv-intel-infra definitions could not be read (HTTP 403 SSO). Fix: ask for other logins."),
  ], 3),
  "Sources: <code>SD/sq-private/research/source-map-2026-10-29.md</code>; <code>agent-workspace/.../reports/sections/4-github.md</code>; Confluence section of the research notes")
S(9, "Gaps: what was not read",
  "<b>What this means:</b> Each gap is shown as a gap, not filled, with the fix the research notes propose. (summary)",
  cards([
    ("Teams records", "No transcripts for Weekly PM &amp; KITT on 10-14, 10-28, 11-04, or KITT Chat 10-26, 11-02, 11-09; the 2026-10-20 Slice 1 meeting and the 2026-10-21 <q>Fact Store meet</q> were not found. Chat lines are not a record of what was decided aloud. Calendar search was incomplete after 2026-11-03. Fix: ask Elijah or Bhavin for the transcripts or check whether transcription was on."),
    ("Slack threads", "Threads were not opened (InScope thread 6 replies; Insight Engine demo thread 7 replies; skeleton-app thread 8 replies); no DMs; Josh Bush and Darren Martin in other channels not checked. Fix: read with the thread tool."),
    ("Squire’s draft", "Squire’s glossary draft (SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md) is unapproved; its org and roadmap facts are search excerpts. Fix: open the SharePoint sheet and the Org page."),
    ("Squire files not read", "Meetings data, channel-docs files, confluence/INDEX.md, GLOSSARY.md, USER-STORIES.md, parts of config.local.json. Fix: read them if meeting-level detail is needed."),
    ("Pages left unread", "ADR-0019, ADR-0020, ADR-0002, ADR-0033, ADR-0034, Ledger SDK/LLD, Enrichment HLD/LLD, and others. Fix: read ADR-0019 and ADR-0020 for the rule-engine design."),
  ], 3),
  "Sources: <code>agent-workspace/.../reports/sections/1-squire.md</code>, <code>2-slack.md</code>, <code>3-teams.md</code>, <code>5-docs.md</code>")


TITLE_HTML = """<h1>KITT catch-up for Jackson</h1>
<dl class="meta"><div><dt>Built</dt><dd>2026-11-10</dd></div><div><dt>From</dt><dd>Squire notes, Slack, Teams transcripts, GitHub and Confluence/Glean</dd></div><div><dt>Last-30-days window</dt><dd>2026-10-11 to 2026-11-10</dd></div></dl>
<p class="lead">Each point links to its source.</p>
<h2 class="agenda-h">Agenda</h2><ol class="agenda">%s</ol>"""

PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>KITT catch-up slides</title>
<style>
:root{--bg:#E3EDF0;--fg:#0B1620;--mute:#45505C;--card:#C5C7CC;--card2:#B0B2B8;--line:#537B8E;--accent:#2A5367;--ctx:#9AB7C1;--ctxfg:#0B1620;--btn:#C5C7CC}
@media(prefers-color-scheme:dark){:root{--bg:#0B1620;--fg:#E3EDF0;--mute:#9AB7C1;--card:#183346;--card2:#142834;--line:#2A5367;--accent:#9AB7C1;--ctx:#2A5367;--ctxfg:#E3EDF0;--btn:#183346}}
*{box-sizing:border-box}
html{font-size:clamp(15px,1.57vw,26px)}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:1rem/1.4 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;display:flex;flex-direction:column;height:100dvh}
#stage{flex:1;min-height:0;position:relative}
.slide{position:absolute;inset:0;display:flex;flex-direction:column;padding:.7rem 2.6rem .4rem}
.slide[hidden]{display:none}
.top{display:flex;justify-content:space-between;gap:1rem;font-size:.75rem;color:var(--mute);border-bottom:1px solid var(--line);padding-bottom:.3rem}
.main{flex:1;min-height:0;overflow:auto;padding-top:.5rem}
h1{font-size:2.6rem;line-height:1.1;margin:1.4rem 0 .8rem}
h2.title{font-size:1.55rem;line-height:1.2;margin:.1rem 0 .5rem}
h3{margin:0 0 .25rem;font-size:.8rem;text-transform:uppercase;letter-spacing:.04em;color:var(--accent)}
p{margin:0}
.ctx{background:var(--ctx);color:var(--ctxfg);padding:.5rem .8rem;margin:0 0 .6rem}
.ctx a{color:var(--ctxfg)}
.lead{color:var(--mute);margin:.2rem 0 .8rem}
h2.agenda-h{font-size:1.1rem;margin:.6rem 0 .3rem}
ol.agenda{margin:0;padding-left:1.4rem;columns:2;column-gap:2rem}
ol.agenda li{margin:.2rem 0}
dl.meta{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin:0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:.6rem 0}
dl.meta dt{font-size:.75rem;text-transform:uppercase;letter-spacing:.04em;color:var(--accent)}
dl.meta dd{margin:0}
a{color:var(--accent)}
q{font-style:italic}
code{font-size:.8em;background:var(--card2);color:var(--fg);padding:0 .2em;overflow-wrap:anywhere}
.card code{background:var(--card2)}
.cards{display:grid;gap:.6rem}
.c1{grid-template-columns:1fr}.c2{grid-template-columns:repeat(2,1fr)}.c3{grid-template-columns:repeat(3,1fr)}.c4{grid-template-columns:repeat(4,1fr)}
.card{background:var(--card);border:1px solid var(--line);padding:.4rem .6rem}
.card p{font-size:1rem;line-height:1.35}
.card p,.card h3{color:inherit}
.card h3{color:var(--accent)}
.kv .row{display:grid;grid-template-columns:14rem 1fr;gap:1rem;padding:.4rem 0;border-bottom:1px solid var(--line)}
.kv .k{font-weight:700}
ol.steps{list-style:none;margin:0 0 .6rem;padding:0;display:grid;gap:.8rem}
ol.steps.c3{grid-template-columns:repeat(3,1fr)}ol.steps.c4{grid-template-columns:repeat(4,1fr)}
ol.steps li{border-top:2px solid var(--line);padding-top:.3rem}
ol.steps .num{display:block;font-size:1.8rem;font-weight:700;color:var(--accent);line-height:1.1}
ol.steps h3{color:var(--fg);font-size:.9rem}
.axis{background:var(--card2);color:var(--fg);padding:.4rem .7rem;margin:.4rem 0 .5rem;border-top:1px solid var(--line)}
h3.dt{margin:.3rem 0 0;color:var(--fg);font-size:.95rem}
.split{display:grid;grid-template-columns:2fr 1fr;gap:.8rem}.split.fig{grid-template-columns:minmax(0,440px) 1fr}
.split .side{display:grid;gap:.5rem;align-content:start}
.split .mainblk>h3{margin-bottom:.3rem}
.fig{margin:0;display:flex;flex-direction:column;align-items:center}
.fig svg{width:100%;max-width:440px;max-height:48vh;height:auto;color:var(--fg)}
.fig figcaption{margin-top:.3rem;font-size:.85rem;color:var(--fg);text-align:center}
.divider .main{display:flex;flex-direction:column;justify-content:center}
.divider .partno{font-size:1.1rem;color:var(--accent);text-transform:uppercase;letter-spacing:.08em;margin:0}
.divider h2{font-size:2.6rem;line-height:1.1;margin:.2rem 0 .8rem}
.divider .frame{font-size:1.2rem;max-width:44rem;border-top:1px solid var(--line);padding-top:.6rem}
footer.src{font-size:.72rem;line-height:1.3;color:var(--mute);border-top:1px solid var(--line);padding-top:.3rem;margin-top:.3rem;overflow-wrap:anywhere}
#bar{display:flex;align-items:center;gap:.6rem;padding:.4rem 1rem;border-top:1px solid var(--line);background:var(--card)}
#bar button{font:inherit;font-size:.9rem;color:var(--fg);background:var(--btn);border:1px solid var(--line);padding:.25rem .9rem;cursor:pointer}
#bar button:disabled{color:var(--mute);cursor:default}
#bar .hint{margin-left:auto;font-size:.72rem;color:var(--mute)}
#bar{color:var(--fg)}
button:focus-visible,a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#index{position:fixed;left:.6rem;bottom:3.2rem;max-width:min(38rem,calc(100vw - 1.2rem));max-height:70dvh;overflow:auto;background:var(--bg);color:var(--fg);border:1px solid var(--line);padding:.5rem 1rem}
#index[hidden]{display:none}
#index ul{list-style:none;padding:0;margin:0}
#index li{margin:.25rem 0}
#index .subs{font-size:.85rem;color:var(--mute)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
@media(max-width:700px){
.slide{padding:.5rem .9rem .3rem}
h1{font-size:1.9rem}
h2.title{font-size:1.2rem}
.divider h2{font-size:1.8rem}
.c1,.c2,.c3,.c4,ol.steps.c3,ol.steps.c4,.split,dl.meta{grid-template-columns:1fr}
.kv .row{grid-template-columns:1fr;gap:.1rem}
ol.agenda{columns:1}
#bar .hint{display:none}
.fig svg{max-height:44vh}
}
</style></head><body>
<div id="stage">
@@SLIDES@@
</div>
<div id="bar">
<button id="back" type="button">Back</button><button id="next" type="button">Next</button>
<button id="idxbtn" type="button" aria-expanded="false" aria-controls="index">Sections</button>
<span class="hint">Left/Right, PageUp/PageDown, Home/End</span>
</div>
<nav id="index" aria-label="Section index" hidden><ul>@@INDEX@@</ul></nav>
<div id="status" class="sr" role="status" aria-live="polite"></div>
<script>
(function(){
var slides=Array.prototype.slice.call(document.querySelectorAll('.slide'));
var ids=slides.map(function(s){return s.id});
var cur=0,back=document.getElementById('back'),next=document.getElementById('next');
var idx=document.getElementById('index'),idxbtn=document.getElementById('idxbtn'),status=document.getElementById('status');
function show(i){
  if(i<0)i=0; if(i>=slides.length)i=slides.length-1;
  slides.forEach(function(s,k){s.hidden=(k!==i)});
  cur=i; back.disabled=(i===0); next.disabled=(i===slides.length-1);
  status.textContent='Slide '+(i+1)+' of '+slides.length+': '+slides[i].getAttribute('data-title');
  document.title=slides[i].getAttribute('data-title')+' - KITT catch-up slides';
}
function go(i){
  if(i<0||i>=slides.length)return;
  show(i);
  if(location.hash!=='#'+ids[i]) location.hash=ids[i];
}
function fromHash(){var k=ids.indexOf(location.hash.slice(1)); show(k>=0?k:0);}
function setIndex(open){idx.hidden=!open; idxbtn.setAttribute('aria-expanded',open?'true':'false');}
back.addEventListener('click',function(){go(cur-1)});
next.addEventListener('click',function(){go(cur+1)});
idxbtn.addEventListener('click',function(){setIndex(idx.hidden)});
idx.addEventListener('click',function(e){if(e.target.closest('a'))setIndex(false)});
window.addEventListener('hashchange',fromHash);
document.addEventListener('keydown',function(e){
  if(e.ctrlKey||e.metaKey||e.altKey||e.shiftKey)return;
  var k=e.key;
  if(k==='Escape'){setIndex(false);return;}
  if(k==='ArrowRight'||k==='PageDown')go(cur+1);
  else if(k==='ArrowLeft'||k==='PageUp')go(cur-1);
  else if(k==='Home')go(0);
  else if(k==='End')go(slides.length-1);
  else return;
  e.preventDefault();
});
fromHash();
})();
</script>
</body></html>
"""


def build():
    names = dict(PARTS)
    counters = {}
    for sl in SLIDES:
        counters[sl["part"]] = counters.get(sl["part"], 0) + 1
        sl["id"] = "s%d-%d" % (sl["part"], counters[sl["part"]])
    first = {}
    for sl in SLIDES:
        first.setdefault(sl["part"], sl["id"])
    agenda = "".join('<li><a href="#%s">%s</a></li>' % (first[k], esc(names[k])) for k, _ in PARTS if k)
    total = len(SLIDES)
    out = []
    for i, sl in enumerate(SLIDES, 1):
        secname = names[sl["part"]]
        if sl["part"] == 7:
            secname = "Last 30 days (2026-10-11 to 2026-11-10)"
        kind = sl["kind"]
        if kind == "title":
            inner = TITLE_HTML % agenda
        elif kind == "divider":
            inner = '<p class="partno">Part %d</p><h2>%s</h2><p class="frame ctx-frame">%s</p>' % (sl["part"], sl["title"], sl["ctx"])
        elif kind == "roadmap":
            inner = '<h2 class="title">%s</h2>%s' % (sl["title"], sl["body"])
        else:
            inner = '<h2 class="title">%s</h2>%s%s' % (sl["title"], ctx(sl["ctx"]), sl["body"])
        grp = ' data-group="%s"' % sl["group"] if sl["group"] else ""
        out.append('<section class="slide %s" id="%s" data-title="%s" data-kind="%s"%s hidden>'
                   '<div class="top"><span class="secname">%s</span><span class="num">slide %d of %d</span></div>'
                   '<div class="main">%s</div><footer class="src">%s</footer></section>'
                   % (kind, sl["id"], esc(re.sub("<[^>]+>", "", sl["title"])), kind, grp, esc(secname), i, total,
                      fill(inner), fill(sl["src"] or "Source: kitt-catch-up.html")))
    idx = []
    for k, nm in PARTS:
        ids = [s for s in SLIDES if s["part"] == k]
        label = ("%d. %s" % (k, esc(nm))) if k else esc(nm)
        li = '<li><a href="#%s">%s</a>' % (ids[0]["id"], label)
        if k == 7:
            seen, subs = [], []
            for s in ids:
                if s["group"] and s["group"] not in seen:
                    seen.append(s["group"])
                    subs.append('<a href="#%s">%s</a>' % (s["id"], s["group"]))
            li += '<span class="subs"> — ' + " / ".join(subs) + "</span>"
        idx.append(li + "</li>")
    OUT.write_text(PAGE.replace("@@SLIDES@@", "\n".join(out)).replace("@@INDEX@@", "".join(idx)), encoding="utf-8")
    cnt = {}
    for sl in SLIDES:
        cnt[sl["part"]] = cnt.get(sl["part"], 0) + 1
    print("wrote", OUT, "slides:", total)
    for k, nm in PARTS:
        print(" ", k, nm, cnt[k])


if __name__ == "__main__":
    build()
