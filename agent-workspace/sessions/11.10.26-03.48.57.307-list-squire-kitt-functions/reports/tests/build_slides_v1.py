#!/usr/bin/env python3
"""Builds ../kitt-catch-up-slides.html from the content below.
Facts come only from ../kitt-catch-up.html and ../sections/*.md (nothing added).
Links: [[KEY|label]] becomes an <a>. Transcript URLs are read from the source HTML."""
import re, pathlib, html

HERE = pathlib.Path(__file__).resolve().parent
REPORTS = HERE.parent
SRC = (REPORTS / "kitt-catch-up.html").read_text(encoding="utf-8")
OUT = REPORTS / "kitt-catch-up-slides.html"

CF = "https://innotas.atlassian.net/wiki/spaces/"
SL = "https://planview.slack.com/archives/"
GH = "https://github.com/"
L = {
    "ORG": CF + "PlanviewOne/pages/8972697698",
    "ADR21": CF + "PSP0/pages/8657993850",
    "GOV": CF + "PSP0/pages/8823668737",
    "S1P": CF + "PSP0/pages/8948940802",
    "NEB": CF + "PSP0/pages/9097281543",
    "ADR30": CF + "PSP0/pages/9053306899",
    "LIVE": CF + "PSP0/pages/9096331265",
    "LEDGER": CF + "PSP0/pages/9031942157",
    "S1G": CF + "PSP0/pages/8864235521",
    "S1C23": CF + "PSP0/pages/8972861460",
    "S1C": CF + "PSP0/pages/8863744033",
    "ADR08": CF + "PSP0/pages/8602877955",
    "PMALL_INTRO": SL + "C0C5TTCDJJX/p1793367542011789",
    "PMALL_NEB": SL + "C0C5TTCDJJX/p1793376996179159",
    "PMALL_SKEL": SL + "C0C5TTCDJJX/p1793730271396049",
    "PMALL_EMB": SL + "C0C5TTCDJJX/p1794233664251289",
    "PMALL_ENR": SL + "C0C5TTCDJJX/p1794235512303379",
    "KITT_UOW": SL + "C0BLM0R93QW/p1792588010345789",
    "KITT_FS": SL + "C0BLM0R93QW/p1792682502387729",
    "KITT_BR": SL + "C0BLM0R93QW/p1792686555214239",
    "KITT_AUR": SL + "C0BLM0R93QW/p1792677374913019",
    "KITT_SHAWN": SL + "C0BLM0R93QW/p1793024455647619",
    "KITT_JOSH": SL + "C0BLM0R93QW/p1793137548967119",
    "KITT_RN": SL + "C0BLM0R93QW/p1793724577500209",
    "KITT_ESTATE": SL + "C0BLM0R93QW/p1793897038170679",
    "KITT_INSCOPE": SL + "C0BLM0R93QW/p1794249968407869",
    "KITT_OVERLAP": SL + "C0BLM0R93QW/p1794251765871769",
    "PM_CALL": SL + "C0C7Y8S25J8/p1791906718807919",
    "PM_2POL": SL + "C0C7Y8S25J8/p1792601770379909",
    "PM_4CHK": SL + "C0C7Y8S25J8/p1793202062471419",
    "PM_DEMO": SL + "C0C7Y8S25J8/p1793804934091849",
    "PM_KT": SL + "C0C7Y8S25J8/p1793809954928479",
    "PM_INSCOPE": SL + "C0C7Y8S25J8/p1794239941709539",
    "PM_DESIGN": SL + "C0C7Y8S25J8/p1792161409966769",
    "UX_FIGMA": SL + "C0C78QDKFL4/p1792611228614039",
    "UX_CHAN": SL + "C0C78QDKFL4",
    "CATKEY": SL + "C0BUDV9H4R5",
    "SCOTTY": SL + "C0C48SC94Q1/p1792684761448089",
    "CH1028": "https://teams.cloud.microsoft/l/message/19:meeting_ODEwMjFjZjEtM2M2ZC00MzY0LWExMTAtOGJjMmE4NTIzY2Nj@thread.v2/1793201969762?context=%7B%22contextType%22%3A%22chat%22%7D",
    "CH1109A": "https://teams.cloud.microsoft/l/message/19:meeting_NDE4ZmUyYjctYmFiOC00MzQ3LTg5MzMtNDFiYzMxMmU1ZDYy@thread.v2/1794235935903?context=%7B%22contextType%22%3A%22chat%22%7D",
    "CH1109B": "https://teams.cloud.microsoft/l/message/19:meeting_NDE4ZmUyYjctYmFiOC00MzQ3LTg5MzMtNDFiYzMxMmU1ZDYy@thread.v2/1794236615774?context=%7B%22contextType%22%3A%22chat%22%7D",
    "CH1026": "https://teams.cloud.microsoft/l/message/19:meeting_NDE4ZmUyYjctYmFiOC00MzQ3LTg5MzMtNDFiYzMxMmU1ZDYy@thread.v2/1793023571476?context=%7B%22contextType%22%3A%22chat%22%7D",
    "PR104": GH + "ps-p0/Planview.Framework/pull/104",
    "PR64": GH + "ps-p0/Planview.Capabilities/pull/64",
    "PR67": GH + "ps-p0/Planview.Capabilities/pull/67",
    "PR10444": GH + "pv-platforma/dovetail/pull/10444",
    "PR10531": GH + "pv-platforma/dovetail/pull/10531",
    "PR10443": GH + "pv-platforma/dovetail/pull/10443",
}
# Teams transcript links, read from the source file (distinguishing fragments)
_graph = re.findall(r'https://graph\.microsoft\.com[^"<> ]+', SRC)
def _pick(*frags):
    for u in _graph:
        if all(f in u for f in frags):
            return u
    raise SystemExit("transcript link not found: %r" % (frags,))
L["T1104"] = _pick("eace516d")
L["T1021UI"] = _pick("ab8fe3e0", "bWVldGluZ19ZV0V3")
L["T1021WK"] = _pick("ab8fe3e0", "bWVldGluZ19PREV3")
L["T1022"] = _pick("21050fda", "NGY5NmM0Zi0z")
L["T1029"] = _pick("21050fda", "w4ZTY2YzU2YS04")
L["T1105"] = _pick("21050fda", "w4YzkwNDI2MS01")


def fill(s):
    def rep(m):
        key, label = m.group(1), m.group(2)
        if key not in L:
            raise SystemExit("unknown link key " + key)
        return '<a href="%s">%s</a>' % (html.escape(L[key], quote=True), label)
    return re.sub(r"\[\[([A-Z0-9_]+)\|(.*?)\]\]", rep, s)

SECTIONS = [
    (0, "Title and agenda"), (1, "In one minute"), (2, "What KITT is building"),
    (3, "Who’s who"), (4, "Key terms"), (5, "Progress so far"),
    (6, "Last 30 days"), (7, "Documents to read first"), (8, "Gaps and disagreements"),
    (9, "What Squire was supposed to tell you about KITT"),
]
ORDER = [0, 1, 9, 2, 3, 4, 5, 6, 7, 8]  # internal key -> display position (Squire section goes after "In one minute")
DISP = {k: i for i, k in enumerate(ORDER)}
SLIDES = []  # dicts


def S(sec, title, bullets=None, src="", kicker="", body=None, group=None):
    SLIDES.append(dict(sec=sec, title=title, bullets=bullets or [], src=src,
                       kicker=kicker, body=body, group=group))

# ---------- 0 title + agenda ----------
S(0, "KITT catch-up for Jackson", src="Source: kitt-catch-up.html (built 2026-11-10) and the five research files in <code>agent-workspace/.../reports/sections/</code>.", body="TITLE")
S(0, "How to read the marks", [
    "<q>(summary)</q> marks an agent-written summary. <q>(wording mine)</q> marks a plain-words gloss added by the agent.",
    "Built 2026-11-10 from Squire notes, Slack, Teams transcripts, GitHub and Confluence/Glean. Each point links to its source.",
    "<b>SQ</b> = /Users/andre.richardson/squire; <b>SD</b> = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard.",
    "Local files are cited by path plus a quote where the research notes carried one; where they did not, the point says so.",
    "All facts come from the five research files in <code>agent-workspace/.../reports/sections/</code>; nothing is added from memory.",
], src="Source: kitt-catch-up.html, header notes.")

# ---------- 1 in one minute ----------
S(1, "What KITT is", [
    "KITT is one of ten <q>foundation capabilities</q> teams in Project 2030 (the PlanviewOne rebuild).",
    "Its areas are listed as Governance, <q>Rules &amp; Policy</q>, <q>Mutation Store</q>.",
    "Lead: Elijah Manor. Product manager: Bhavin Patel.",
    "<q>Org Structure</q> is a page on Confluence (the company wiki; wording mine).",
], src="Sources: [[ORG|Org Structure]]")
S(1, "What it is building, in its own words", [
    "<q>Our team (KITT) is building the fact (mutation) store and policy functionality.</q>",
], src="Source: Ryan Niemeyer, 2026-10-30, [[PMALL_INTRO|Slack #p1-pd-pm-all]] (a private Slack chat channel; wording mine)")
S(1, "The Fact Store", [
    "The Fact Store is meant to be the <q>authoritative fact system of record and single write substrate</q> for Project 2030.",
    "Plain meaning: one place where every platform write goes through; a system of record is the place treated as the true copy. (summary)",
    "Its design page, ADR-0021 (ADR = a written design decision; wording mine), is still marked PROPOSED.",
], src="Source: [[ADR21|ADR-0021]]")
S(1, "The Policy Engine", [
    "The Policy Engine checks information against customer-defined policies.",
    "Its first version only warns: it <q>should not automatically block work</q>.",
], src="Source: [[GOV|Governance in PI]]")
S(1, "Slice 1", [
    "(summary) Slice 1 (the first build) is a policy check that finds initiatives with no linked outcome.",
    "(Pages disagree on one policy or two; see Gaps and disagreements.)",
], src="Source: [[S1P|S1 - Policies]]")
S(1, "Code is moving", [
    "(summary) Both merged on 2026-11-06: a PR (pull request, a proposed code change; wording mine) for the fact store’s storage engine in the Framework repo (#104), and one for the first fact store and policy work in the Capabilities repo (#64).",
    "The first policy screen in the dovetail repo (#10444) merged 2026-11-09.",
    "Framework and Capabilities are back-end code, dovetail is front-end code (Squire’s repo list; the lane labels are marked guesses in that list).",
    "A repo is a shared code folder (wording mine).",
], src="Sources: [[PR104|PR #104]], [[PR64|PR #64]], [[PR10444|PR #10444]]")
S(1, "Still open", [
    "Nothing in the Confluence pages read says the Fact Store is built or running.",
    "Which team takes Unit of Work is not settled.",
    "Slack: <q>A team is coming over to take the Unit of Work</q> (Elijah, 2026-10-21).",
    "Unit of Work: <q>They all commit or none do</q>, per Squire’s glossary draft.",
], src="Sources: [[ORG|Confluence section]] (summary); Elijah, 2026-10-21, [[KITT_UOW|Slack #team-kitt]]")

# ---------- 2 what KITT is building ----------
SRC21 = "Source: [[ADR21|ADR-0021]]"
S(2, "What it is", [
    "One place where every platform write goes through, in order, per customer environment (a <q>tenant</q>).",
    "Quote: <q>the single write pass</q> and <q>each tenant is standalone</q>.",
], src=SRC21, kicker="Fact Store")
S(2, "What it stores, and what it is not", [
    "(summary) Facts only. <q>It is not the calculation store.</q> Each capability keeps its own derived data.",
    "(summary) <q>It’s the write path, not the governance path.</q> Rule engines and authorization run on top of it.",
], src=SRC21, kicker="Fact Store")
S(2, "Later, it is meant to replace today’s systems of record", [
    "(summary) Over time it is meant to replace today’s systems of record (AdaptiveWork on Oracle, Portfolios on SQL Server).",
    "But that is later: <q>a downstream consequence, sequenced by separate decisions</q>.",
], src=SRC21, kicker="Fact Store")
S(2, "How a write works: four steps", [
    "(summary) 1. Resolve the tenant.",
    "(summary) 2. One ordered write pass.",
    "(summary) 3. Copy to at most two read replicas (read-only copies of the database).",
    "(summary) 4. <q>Emit an absolute-value fact event</q> (a message announcing a fact’s new value; wording mine).",
    "Reads come only from replicas: <q>Reads are never served from the writing (primary) node</q>.",
], src=SRC21, kicker="Fact Store")
S(2, "A write and a policy check, as the sources state them", kicker="Fact Store and Policy Engine", body="DIAGRAM",
  src="Sources: [[ADR21|ADR-0021]]; [[NEB|Nebula plan]]; [[T1104|Teams transcript 2026-11-04]]; Bhavin Patel, [[T1022|Teams transcript 2026-10-22]]; [[LEDGER|Ledger HLD]]; [[S1G|S1-G]]; Shawn Lacroix, 2026-11-04 meeting, summarized in <code>agent-workspace/.../reports/sections/3-teams.md</code> (see [[T1104|transcript]])")
S(2, "Where the data lives", [
    "(summary) A <q>metadata store plus many tenant-sharded relational data stores</q> (customer data split across ordinary databases by customer; wording mine).",
    "The data stores are PostgreSQL (a database product; wording mine); about 200 groups (sets of tenants) per store.",
    "The metadata store tracks which tenant lives in which data store.",
    "Its technology is not chosen yet (DynamoDB, S3, ElastiCache named as candidates; storage services, wording mine).",
], src=SRC21, kicker="Fact Store")
S(2, "Fact Reader and Fact Writer", [
    "Fact Reader and Fact Writer are the read door and write door to the Fact Store (named on other teams’ dependency rows).",
    "In the 2026-11-04 walkthrough: facts are registered by type (for example policy), which creates the database tables.",
    "Reads come from a replica, writes go to the primary. (summary)",
], src="Sources: [[NEB|Nebula plan]]; [[T1104|Teams transcript 2026-11-04]]", kicker="Fact Store")
S(2, "A related proposal, not stated as KITT’s", [
    "(summary) At commit time, the Fact Store runs each capability’s small <q>package</q>, and writes notifications to an <q>outbox</q> table that a <q>relay</q> publishes to an event stream.",
    "Outbox and relay: a waiting list of messages and the worker that sends them on; an event stream is the feed they are sent to (wording mine).",
    "A <q>package</q> is a capability’s small piece of code that the Fact Store runs (wording mine).",
    "Status PROPOSED, ten open questions all owner <q>TBD</q>.",
], src="Source: [[ADR30|ADR-0030]]", kicker="Fact Store")
S(2, "The Policy Engine: what it is", [
    "It <q>evaluates information against customer-defined policies</q>.",
    "Plain meaning: <q>When something happens or reaches a condition, then take an approved response.</q>",
], src="Source: [[GOV|Governance in PI]]", kicker="Policy Engine")
S(2, "Policy shape and results", [
    "(summary) One generic policy shape (ID, name, type, owner, status, version, scope, target object, trigger, condition, threshold, severity, response).",
    "Results (the possible outcomes of a policy check; wording mine): Pass, Warn, Noncompliant, Conditional, Unknown.",
    "<q>The system should not report a false pass when required data is missing or stale.</q>",
], src="Source: [[GOV|Governance in PI]]", kicker="Policy Engine")
S(2, "Policy life cycle", [
    "(summary) Draft, In review, Active, Paused, Retired; each change makes a new version.",
    "Naming rule on that page: use <q>Policy Engine</q>; avoid <q>Rule Engine</q>.",
], src="Source: [[GOV|Governance in PI]]", kicker="Policy Engine")
S(2, "Policy checks must be repeatable (Shawn Lacroix, on future rules)", [
    "<q>we can't use an LLM here because it has to be repeatable, deterministic every time.</q>",
    "LLM = an AI language model; deterministic = same answer every time (wording mine).",
], src="Source: Shawn Lacroix, [[T1021UI|Teams transcript 2026-10-21 design walkthrough]]", kicker="Policy Engine")
S(2, "Slice 1: what it is", [
    "(summary) The first build. Confluence defines one policy, the Outcome Alignment Policy: <q>Every in-scope initiative should have one or more valid linked outcomes.</q>",
    "Pass/Fail only, warn-only; 15 story pages (B3-1 to B3-6 policy object; C2-1 to C2-9 evaluation).",
], src="Source: [[S1P|S1 - Policies]]", kicker="Slice 1")
S(2, "Slice 1 in the 2026-10-22 demo", [
    "One predefined <q>outcome alignment</q> policy, evaluated every 24 hours or on demand, with a version tab and filters.",
    "(summary) <q>policy reads only data and it doesn't change anything in the source system.</q>",
], src="Source: Bhavin Patel, [[T1022|Teams transcript 2026-10-22]]", kicker="Slice 1")
S(2, "Where Slice 1 stops (UI)", [
    "(summary) <q>as soon as the evaluation result displays, slice one stop.</q>",
    "New versions, notify-when-complete and create-policy are past Slice 1.",
], src="Source: Bhavin Patel, [[T1021UI|Teams transcript 2026-10-21]]", kicker="Slice 1")

# ---------- 3 who's who ----------
S(3, "Two team lists, not reconciled", [
    "Two lists, shown side by side, not reconciled.",
    "Jackson’s list is his answer in the task brief; it is not in the Squire files.",
    "The right-hand column on the next slides is the Confluence org page.",
    "Jackson’s list, quoted in <code>agent-workspace/.../reports/sections/1-squire.md</code>: <q>Josh Bush, Darren Martin, Ryan Niemeyer, Ryan Baumgardner, Shawn Lacroix, Eric Totte, Elijah Manor (reviewer)</q>",
], src="Sources: [[ORG|Org Structure]]; Jackson’s list: task brief, quoted in <code>agent-workspace/.../reports/sections/1-squire.md</code>", kicker="Team list")
TH = "<thead><tr><th>Person</th><th>Jackson’s list</th><th>Confluence Org Structure KITT column</th></tr></thead>"
def tbl(rows):
    return "<table>%s<tbody>%s</tbody></table>" % (TH, "".join(
        "<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % r for r in rows))
S(3, "On both lists", kicker="Team list", body=tbl([
    ("Elijah Manor", "Yes (reviewer)", "Lead"),
    ("Ryan Niemeyer", "Yes", "Member"),
    ("Ryan Baumgardner", "Yes", "Member"),
    ("Shawn Lacroix", "Yes", "Member (written <q>Shawn LaCroix</q>)"),
    ("Eric Totte", "Yes", "Member"),
]), src="Source: [[ORG|Org Structure]]; Jackson’s list: task brief")
S(3, "On Jackson’s list, not in the Confluence column", kicker="Team list", body=tbl([
    ("Josh Bush", "Yes", "Not in the column (appears as <q>Votes For</q> on ADR-0021)"),
    ("Darren Martin", "Yes", "Not in the column (appears as <q>Votes For</q> on ADR-0021)"),
]), src="Sources: [[ORG|Org Structure]]; [[ADR21|ADR-0021]]; Jackson’s list: task brief")
S(3, "In the Confluence column, not on Jackson’s list", kicker="Team list", body=tbl([
    ("Stuart Will", "Out (Jackson’s answer)", "Member"),
    ("Bhavin Patel", "Not on the list given", "PM"),
    ("Andre Richardson", "Not on the list given", "Member"),
]), src="Sources: [[ORG|Org Structure]]; Jackson’s answer: task brief")
S(3, "Lead", [
    "Elijah Manor, also described as Jackson’s manager; he runs the team meetings and grants transcript access. (summary)",
], src="Sources: [[ORG|Org Structure]]; <code>SD/sq-private/people.json</code> (no quote in the notes)", kicker="KITT people")
S(3, "Product manager", [
    "Bhavin Patel (product manager); organizes the <q>Weekly - PM &amp; KITT Dev Team</q> meeting; asked for a weekly 30-minute PM-Dev call.",
], src="Sources: [[ORG|Org Structure]]; [[PM_CALL|Slack #2030-policy-engine-pm]]", kicker="KITT people")
S(3, "Front end and back end", [
    "Ryan Baumgardner (<q>Ryan B</q>) is front end; Ryan Niemeyer (<q>Ryan N</q>) is back end (Jackson, 2026-10-29).",
    "Ryan B is also called <q>my senior</q> by Jackson. (summary)",
], src="Sources: <code>SD/sq-private/research/source-map-2026-10-29.md</code>; <code>SD/sq-private/people.json</code> (no quotes in the notes)", kicker="KITT people")
S(3, "Who did what (as recorded)", [
    "Eric Totte wrote the Confluence page <q>Fact Store - what is settled, and ten open questions</q> and slice-1-what-we-need.html.",
    "Josh Bush shared <q>Slice_1_Questions</q>.",
    "Darren Martin worked on the master store (branch factstore-master-store).",
    "Shawn Lacroix on branch fact-writer-and-unit-of-work. (summary)",
], src="Source: <code>SQ/research/week-2026-10-15/team-kitt.md</code> (research note; those three files were not opened)", kicker="KITT people")
S(3, "Architects outside the team who answer questions", [
    "Daniel (Daniel Rubinstein, author of ADR-0021) and Aaron (Aaron Luther).",
], src="Sources: [[ADR21|ADR-0021]]; <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code>", kicker="KITT people")
S(3, "Aurora", [
    "Aurora (Ontology, Outcome Management; lead Viktor Gustafsson) depends on KITT.",
    "<q>we have a very clear dependency on Fact Store.</q> (Viktor Gustafsson, relayed by Elijah, 2026-10-22)",
], src="Sources: [[ORG|Org Structure]]; [[KITT_AUR|Slack #team-kitt]]", kicker="Other teams")
S(3, "Nebula", [
    "Nebula (Insight Engine, Ontology Mapping) depends on KITT for Opportunities in the Fact Store, policy-violation events from <q>KITT: Policy Governance</q>, and <q>Fact Reader and Fact Writer, Fact Store</q>.",
    "The plan says: <q>Confirm with KITT before starting so we do not build against a moving shape.</q>",
], src="Source: [[NEB|Nebula plan]]", kicker="Other teams")
S(3, "Matrix", [
    "Matrix (Gateway, REST API &amp; MCP; lead Chaitanya N): the Gateway sits in front of KITT reads.",
], src="Sources: [[ORG|Org Structure]]; [[LIVE|Live doc 2026-11-06]]", kicker="Other teams")
S(3, "Arrow", [
    "Arrow (Ingestion, Arrow Flight; Enrichment): in the read flow, enrichment sits beside the Fact Reader.",
    "First fact store demo to another team: <q>this is the first time we have shown the fact store to any other team</q>.",
], src="Sources: [[LIVE|Live doc]]; Elijah, 2026-11-04, [[PM_DEMO|Slack #2030-policy-engine-pm]]", kicker="Other teams")
S(3, "Catapult", [
    "Catapult (Decision Queue UI): consumes Opportunities.",
], src="Sources: [[ORG|Org Structure]]; [[NEB|Nebula plan]]", kicker="Other teams")
S(3, "Cerebro and the Ledger", [
    "Cerebro owns the Ledger (<q>Owner Cerebro Team</q>), the <q>immutable, append-only record of every governed decision</q>.",
    "Policy results can be emitted to it.",
], src="Sources: [[LEDGER|Ledger HLD]]; [[S1G|S1-G]]", kicker="Other teams")
S(3, "Keystone and Nima", [
    "Keystone (Authentication / Authorization; lead John Mathis) and Nima (the authorization system; <q>Nima is the authority</q>): KITT’s store enforces Nima’s permissions.",
    "The page read does not say Keystone owns Nima.",
], src="Sources: [[ORG|Org Structure]]; [[ADR21|ADR-0021]]", kicker="Other teams")
S(3, "Design / UI team", [
    "Finished the proposed policy-management design: <q>all set with the proposed design for policy management</q>.",
], src="Source: Bhavin, 2026-10-16, [[PM_DESIGN|Slack #2030-policy-engine-pm]]", kicker="Other teams")
S(3, "Other teams named on the org page", [
    "Catapult, Keystone, Matrix, Aurora, Arrow, Cerebro, Apollo, Design System.",
    "The list is from Squire’s glossary draft (not yet signed off); the org page is cited alongside it on the source page, and the org page research (5-docs.md) did not confirm Apollo or Design System.",
], src="Sources: <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code> (draft not yet signed off); [[ORG|Org Structure]]", kicker="Other teams")
S(3, "Unit of Work", [
    "Unit of Work is shown differently in two sources; see Gaps and disagreements.",
], src="Source: Gaps and disagreements (the last section of this deck)", kicker="Other teams")

# ---------- 4 key terms ----------
S(4, "KITT and Fact Store", [
    "<b>KITT:</b> the team: lead Elijah Manor, PM Bhavin Patel; areas Governance, Rules &amp; Policy, Mutation Store.",
    "<b>Fact Store:</b> the one write-and-record system for platform data. Renamed from <q>mutation store</q>: <q>also, we're calling it the fact store</q> (Josh Bush, 2026-10-22).",
], src="Sources: [[ORG|Org Structure]]; [[ADR21|ADR-0021]]; [[KITT_FS|Slack #team-kitt]]")
S(4, "Fact and Mutation Store", [
    "<b>Fact:</b> a saved record of data (<q>the mutations</q>).",
    "<b>Mutation Store:</b> KITT’s area name on the org page. The Confluence pages read do not state that Fact Store is its new name; the Slack quote above does.",
], src="Sources: [[ADR21|ADR-0021]]; [[ORG|Org Structure]]; [[KITT_FS|Slack #team-kitt]]")
S(4, "Fact Reader, Fact Writer, Tenant, Group", [
    "<b>Fact Reader / Fact Writer:</b> the read door and write door to the Fact Store.",
    "<b>Tenant:</b> one customer in one environment.",
    "<b>Group:</b> a set of tenants stored together (a storage grouping only).",
], src="Sources: [[NEB|Nebula plan]]; [[ADR21|ADR-0021]]")
S(4, "Write pass, system of record, Nima", [
    "<b>Write pass:</b> the single ordered step every write goes through.",
    "<b>System of record (SoR):</b> the place treated as the true copy.",
    "<b>Nima:</b> the authorization system whose permissions the store enforces.",
], src="Source: [[ADR21|ADR-0021]]")
S(4, "Proposal terms and Policy Engine", [
    "<b>Host / Package / Outbox / Relay / Change record / Notification:</b> defined in a table on the ADR-0030 page.",
    "<b>Policy Engine:</b> if-then checks on portfolio data with an explained result.",
    "<b>Atomic check:</b> one policy test on one item using its current data.",
], src="Sources: [[ADR30|ADR-0030]]; [[GOV|Governance in PI]]")
S(4, "Slice 1, Initiative / Outcome, Ledger", [
    "<b>Slice 1:</b> the first build; see “What KITT is building”.",
    "<b>Initiative / Outcome:</b> a work item and the result it should serve; many-to-many link.",
    "<b>Ledger:</b> append-only record of decisions (Cerebro team).",
], src="Sources: [[S1P|S1 - Policies]]; [[S1G|S1-G]]")
S(4, "Squire’s notes: Policy and Unit of Work", [
    "<b>Policy (Squire’s note):</b> <q>applies_to, predicate, effect (warn, block, escalate)</q>.",
    "<b>Unit of Work:</b> <q>They all commit or none do</q>.",
], src="Source: <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code> (draft, not yet signed off)")
S(4, "More terms, and gaps in the terms", [
    "<b><q>fax store</q></b> in the 2026-10-28 notes means Fact Store.",
    "<b>Other terms Squire’s glossary draft lists, without definitions in the research notes:</b> BRE, WRE, Policy Governance, Consistency Orchestrator, Onetology, Service Fabric, Dovetail, PVDS, Scotty. Gap; fix: read <code>SD/docs/reference/GLOSSARY.md</code> (not read).",
    "<b>Unit of Work:</b> no definition found on the Confluence pages read; <b>WBS:</b> appears on the live doc as <q>Transform Common WBS to PI Initiatives</q>, not defined there.",
], src="Sources: <code>SD/docs/adr/0025-fax-store-in-the-2026-10-28.md</code> (title; no quote); [[LIVE|Live doc]]")

# ---------- 5 progress ----------
S(5, "July 2026", [
    "2026-07-09: ADR-0021 (Fact Store) dated; author Daniel Rubinstein; last updated 2026-10-23; status PROPOSED, 5 <q>Votes For</q>.",
    "2026-07-20: ADR-0008 (Topaz as policy engine) marked <q>Rejected — 2026-07-20</q> in a search summary (page not opened).",
], src="Sources: [[ADR21|ADR-0021]]; [[ADR08|ADR-0008]]")
S(5, "Early October 2026", [
    "<q>S1 - Policies</q> page last updated 2026-10-06, status IN PROGRESS; the Slice 1 policy story pages show <q>NOT STARTED</q> in their summaries (dated 2026-10-06).",
    "2026-10-16: design team finished the proposed policy-management design.",
], src="Sources: [[S1P|S1 - Policies]]; [[S1C23|S1 C2-3]]; [[PM_DESIGN|Slack #2030-policy-engine-pm]]")
S(5, "2026-10-21", [
    "Bhavin’s decision: <q>2 Hardcoded policies for the slice 1</q>.",
    "Same day: design walkthrough, weekly PM &amp; KITT meeting, and the Slice 1 Figma section published.",
], src="Sources: [[PM_2POL|Slack #2030-policy-engine-pm]]; [[UX_FIGMA|Slack #2030-policy-engine-ux]]")
S(5, "2026-10-22", [
    "Weekly demo showed the policy screens built by KITT devs.",
    "Team settled on the name <q>fact store</q>.",
    "Ryan Niemeyer posted four branches (Framework, Capabilities, policy-playground, Runtime) holding the work.",
], src="Sources: [[T1022|Teams transcript]]; [[KITT_FS|Slack]]; [[KITT_BR|Slack]]")
S(5, "2026-10-26 and 2026-10-27", [
    "2026-10-26: Shawn Lacroix’s back-end to-dos: DynamoDB for the store, reader hits the database directly, policy APIs as a thin gateway wrapper, move policy evaluation to the new repo.",
    "2026-10-27: Ryan Baumgardner opened the first policy pull request (<q>initial API and UI for policies</q>).",
], src="Sources: <q>make the reader hit db directly and not grpc</q>, [[KITT_SHAWN|Slack #team-kitt]]; <code>SD/config.local.json</code> (no quote in the notes); [[PR10444|dovetail PR #10444]]")
S(5, "2026-10-28 and 2026-11-01", [
    "2026-10-28: Bhavin listed four Slice 1 checks; Elijah disputed that checks 3 and 4 were ever in Slice 1; Bhavin: stretch goals.",
    "2026-11-01: ADR-0030 (enrichment at commit) last updated, PROPOSED.",
], src="Sources: <q>In Slice 1 we have following Policies checks:</q>, [[PM_4CHK|Slack]]; [[ADR30|ADR-0030]]")
S(5, "2026-11-03 and 2026-11-04", [
    "2026-11-03: Ryan Niemeyer’s next-week notes: review fact contracts, read at a snapshot id, policy run columns, run policy evaluation every 24 hours instead of eventing.",
    "2026-11-04: Fact reader contract walkthrough with the enrichment team; first fact store demo to another team (Arrow, Enrichment).",
], src="Sources: <q>policy evaluation - just run 24 hours instead of eventing initiating schedule</q>, [[KITT_RN|Slack]]; [[T1104|Teams transcript]]; [[PM_DEMO|Slack]]")
S(5, "2026-11-05 to 2026-11-06", [
    "2026-11-05/06: Framework PR #104 (storage engine) and Capabilities PR #64 (initial fact store and early policy work) merged 2026-11-06; PR #64 says it is far from complete (no tests, primary keys not correct, hardcoded policy).",
    "2026-11-06: Nebula plan: all Insight Engine cards <q>NEW REQUESTS</q>, unassigned, size 0; KITT event contract <q>may not exist yet</q>.",
], src="Sources: [[PR104|PR #104]]; [[PR64|PR #64]]; [[NEB|Nebula plan]]")
S(5, "2026-11-09 and 2026-11-10", [
    "2026-11-09: dovetail PR #10444 (policy grid) merged; PR #10531 (toolbar and filter) opened.",
    "2026-11-10: Org Structure page last updated.",
], src="Sources: [[PR10444|PR #10444]]; [[PR10531|PR #10531]]; [[ORG|Org Structure]]")

# ---------- 6 last 30 days ----------
G = "Slack"
S(6, "#team-kitt: the name, the branches, Aurora", [
    "Settled on <q>fact store</q> (earlier <q>mutation store</q> / <q>master store</q>). (summary)",
    "Ryan Niemeyer posted the four branches with the current fact store work, 2026-10-22. (summary)",
    "Aurora says it depends on the fact store and asked when it could read and write, 2026-10-22. (summary)",
], src="Sources: <q>also, we're calling it the fact store</q>, jbush, 2026-10-22, [[KITT_FS|link]]; <q>Branches from our current state:</q>, [[KITT_BR|link]]; <q>we have a very clear dependency on Fact Store.</q>, [[KITT_AUR|link]]", kicker="Slack", group="Slack")
S(6, "#team-kitt: to-dos, policy engine, next week", [
    "Shawn Lacroix’s backend to-dos, 2026-10-26. (summary)",
    "Josh Bush on what the Policy Engine is responsible for, 2026-10-27. (summary)",
    "Ryan Niemeyer’s next-week notes, 2026-11-03. (summary)",
], src="Sources: <q>make the reader hit db directly and not grpc</q>, [[KITT_SHAWN|link]]; <q>creating rules and making sure that we have local copies of the data</q>, [[KITT_JOSH|link]]; <q>policy evaluation - just run 24 hours instead of eventing initiating schedule</q>, [[KITT_RN|link]]", kicker="Slack")
S(6, "#team-kitt: tenant in the fact identity, InScope, overlap", [
    "Architecture reportedly rejected estate id (tenant) in the fact identity; type was <q>a maybe</q>, 2026-11-05. (summary)",
    "Eric Totte found the meaning of <code>Initiative.InScope</code> is disputed between PMs, 2026-11-09. (summary)",
    "Shawn Lacroix questioned whether the Insight Engine demo overlaps the policy engine’s job, 2026-11-09. (summary)",
], src="Sources: <q>estate id is a no go from architecture</q>, jbush, [[KITT_ESTATE|link]]; <q>Initiative.InScope</q> mystery into PM's disagreeing, [[KITT_INSCOPE|link]]; <q>Seems to be doing what the policy engine's job is?</q>, [[KITT_OVERLAP|link]]", kicker="Slack")
S(6, "Quiet Slack channels", [
    "#2030-policy-engine-arch: no messages returned for the window (empty result, no error).",
    "#p1-kitt-cat-key: only check-in chatter in the window; no work topics. (summary)",
    "#scotty-ai-orchestration: no topic discussion; channel made public 2026-10-22.",
], src="Sources: Slack read tool, summarized in <code>agent-workspace/.../reports/sections/2-slack.md</code>; <q>Half day for flight to Chicago. Returning 10/21</q>, [[CATKEY|channel link]]; message link not captured; <q>made this channel *public*</q>, slackbot, [[SCOTTY|link]]", kicker="Slack")
S(6, "#2030-policy-engine-pm: calls and policies", [
    "Bhavin asked for a weekly 30-minute PM-Dev call (Wednesdays), 2026-10-13. (summary)",
    "Two hardcoded policies for Slice 1, 2026-10-21.",
    "Four policy checks posted; Elijah disputed that 3 and 4 were ever in Slice 1; Bhavin: stretch, added after the UI walkthrough, 2026-10-28. (summary)",
], src="Sources: <q>30min weekly call PM-Dev on ongoing work and Q&amp;A</q>, [[PM_CALL|link]]; <q>2 Hardcoded policies for the slice 1</q>, [[PM_2POL|link]]; <q>In Slice 1 we have following Policies checks:</q>, [[PM_4CHK|link]]", kicker="Slack")
S(6, "#2030-policy-engine-pm: demo, transfer, InScope", [
    "First fact store demo to another team (Arrow, Enrichment), 2026-11-04.",
    "KITT tasked with knowledge transfer of AgilePlace information to a CIC team, 2026-11-04. (summary)",
    "Eric Totte asked how <code>InScope</code> is defined for Initiatives; thread has 6 replies (not read), 2026-11-09. (summary)",
], src="Sources: <q>this is the first time we have shown the fact store to any other team</q>, Elijah, [[PM_DEMO|link]]; <q>help knowledge transfer agileplace information</q>, Elijah, [[PM_KT|link]]; <q>Is this a user or system determined field?</q>, [[PM_INSCOPE|link]]", kicker="Slack")
S(6, "#2030-policy-engine-ux: Figma", [
    "Kaitlin Noonan published the focused Slice 1 Figma section, 2026-10-21. (summary)",
    "Elijah asked for the Figma comps ahead of the Wednesday policy-management meeting (2026-10-19, 2026-10-22). (summary)",
], src="Sources: <q>I've created the focused section for slice 1</q>, [[UX_FIGMA|link]]; <q>would it be possible to share the figma comps in advance</q>, [[UX_CHAN|channel link]]; message link not captured", kicker="Slack")
S(6, "#p1-pd-pm-all: KITT intro, Nebula, skeleton app", [
    "Ryan Niemeyer introduced KITT to other devs, 2026-10-30.",
    "Nebula demo on authorization checks for insights, 2026-10-30. (summary)",
    "Chris Mobley announced a small cross-team group (Nov 4-13) to get a skeleton end-to-end application running, 2026-11-03. (summary)",
], src="Sources: <q>Our team (KITT) is building the fact (mutation) store and policy functionality.</q>, [[PMALL_INTRO|link]]; <q>only show someone an insight if they have access</q>, Chris Hennig, [[PMALL_NEB|link]]; <q>getting a \"skeleton\" application up and running by the end of next week</q> (as shown in the Slack note), [[PMALL_SKEL|link]]", kicker="Slack")
S(6, "#p1-pd-pm-all: Insight Engine and Enrichment", [
    "Insight Engine demo uses embeddings to cut LLM calls for suggested initiative-outcome links, 2026-11-09. (summary)",
    "Daniel Rubinstein said Enrichment, not Fact Reader, should supply initiatives, 2026-11-09. (summary)",
], src="Sources: <q>comparing embeddings of the outcomes and initiatives</q>, Chris Hennig, [[PMALL_EMB|link]]; <q>use Enrichment instead of Fact Reader</q>, [[PMALL_ENR|link]]", kicker="Slack")
# Teams
S(6, "2026-10-21 Policy Mgmt. – UI Walkthrough with Design Team", [
    "<q>Policy Mgmt. – UI Walkthrough with Design Team</q>. (summary) Design showed the policy screens; most is past Slice 1.",
    "Decision: new versions, notify-when-complete and create-policy are past Slice 1.",
    "Action items: design to build a Slice 1-only version plus a <q>future vision</q> section; Bhavin to try another policy example; <q>Last synced</q> button to be removed.",
    "Open, not settled: policy IDs as prefixed text vs a number.",
], src="Sources: <q>Right, because it's hard-coded, there's no way to create a new one.</q> (Elijah Manor); <q>No, this is not in the slice one.</q> (Bhavin Patel), [[T1021UI|transcript]]", kicker="Teams meetings", group="Teams meetings")
S(6, "2026-10-21 Weekly - PM &amp; KITT Dev Team", [
    "(summary) The team agreed to treat Slice 1 as one outcome-alignment policy for now.",
    "Action item: Bhavin to check with Erik Peterson about the other direction.",
    "Decision: show what exists now at the next morning’s PI demo; Bhavin records it and talks over it.",
], src="Sources: <q>just consider there is only one policy.</q> (Bhavin Patel); <q>You show this and then you show the real thing later and then you've shown progress.</q> (Josh Bush), [[T1021WK|transcript]]", kicker="Teams meetings")
S(6, "PI weekly demos: 2026-10-22 and 2026-10-29", [
    "2026-10-22 <q>Portfolio Intelligence (2030) Weekly Demo</q>. (summary) Bhavin showed the policy screens.",
    "2026-10-29 PI Weekly Demo (KITT not a presenter). (summary) Enrichment team to meet KITT about the fact reader and policy governance.",
], src="Sources: <q>just a big thanks to Kit Dev team and the UI team to make this happen that quickly.</q>, [[T1022|transcript 10-22]]; <q>we will have a meeting with Elijah and team for fact reader</q> (Sudheera Ravichettu), [[T1029|transcript 10-29]]", kicker="Teams meetings")
S(6, "2026-11-04 Factreader contract discussion", [
    "(summary) Josh and Shawn walked the enrichment team through the fact reader.",
    "Position: <q>I don't think that we need enrichment from you at the moment.</q> (Josh Bush); policies run on a <q>24-hour cadence</q>.",
    "API ownership: the plan is a REST module per capability that the gateway loads; Dhiraj Kumar said Matrix owns the REST API, MCP tool and identity translation for initiatives; Josh said it was unsettled. (summary)",
    "Action items: enrichment team to talk to Daniel <q>tomorrow</q>; another meeting once KITT knows what policy data needs enrichment.",
], src="Source: [[T1104|Teams transcript 2026-11-04]]", kicker="Teams meetings")
S(6, "2026-11-05 PI Weekly Demo and 2026-10-28 chat", [
    "2026-11-05 PI Weekly Demo (attendee list not checked). (summary) Matrix gateway demo of a generic create/read/update/delete API calling the fact reader and writer.",
    "2026-10-28 <q>Weekly - PM &amp; KITT Dev Team</q>: no transcript; meeting chat only. <q>We aren't missing just the data, we are missing the capability that provides it from the architecture.</q> (Darren Martin)",
    "Same chat: Bhavin held off on a weekly grooming meeting.",
], src="Sources: <q>So that's the reason why we wanted to go ahead with path 1 to start with.</q> (Priyanka Ghosh), [[T1105|transcript 11-05]]; [[CH1028|chat 10-28]] (<q>I will hold off on setting up the weekly grooming meeting for now, but let's keep the weekly team meeting on the schedule.</q>)", kicker="Teams meetings")
S(6, "KITT Chat: 2026-10-26 and 2026-11-09", [
    "2026-11-09 <q>KITT Chat</q>: no transcript; meeting chat only. <q>If we have bandwidth for someone to dig into policy stuff that would prob make Bhavin happy</q> (Elijah Manor)",
    "Same chat: <q>would it be helpful for me to make another meeting with Daniel this week?</q> (Elijah Manor)",
    "2026-10-26 <q>KITT Chat</q>: no transcript; chat only: Eric Totte shared the Confluence folder where other teams post low-level designs <q>once we settle on any contracts</q>. (summary)",
], src="Sources: [[CH1109A|chat 11-09]]; [[CH1109B|chat 11-09]]; [[CH1026|chat 10-26]]", kicker="Teams meetings")
S(6, "Calendar only", [
    "Governance Quick Sync on 10-14, 10-21, 10-28 all cancelled (<q>We have stuff to do. This was intended for when we didn't have stuff to do :)</q>).",
    "LearnKit weekly learning sessions (not project meetings).",
    "KITT Chat 11-02 and Weekly 10-14 and 11-04 with no transcript. (summary)",
], src="Source: Outlook calendar, summarized in <code>agent-workspace/.../reports/sections/3-teams.md</code>", kicker="Teams meetings")
# GitHub
S(6, "Capabilities pull requests", [
    "Planview.Capabilities #64 <q>Initial factstore and early policy work</q> (pv-slacroix): created 2026-11-05, merged 2026-11-06; approved by dmartin-planview, pv-rniemeyer, vrimkus. (summary)",
    "Planview.Capabilities #67 <q>Fix review findings on the fact store and policy engine (#64)</q> (dmartin-planview): created and closed 2026-11-06, not merged. (summary)",
], src="Sources: [[PR64|PR #64]]; [[PR67|PR #67]]", kicker="GitHub", group="GitHub")
S(6, "Framework and dovetail pull requests", [
    "Planview.Framework #104 <q>Add the storage engine for the fact store</q> (pv-slacroix): created 2026-11-04, merged 2026-11-06; the write path, the reader’s server side, per-tenant id blocks and the DynamoDB metadata store. Approved by stp-pv, pv-rniemeyer, dmartin-planview. (summary)",
    "dovetail #10444 <q>feat(PI): initial policy api and ui scaffolding with policy grid</q> (Ryan Baumgardner): created 2026-10-27, merged 2026-11-09. (summary)",
    "dovetail #10531 <q>feat(PI): adds initial policy toolbar and filter</q> (Ryan Baumgardner): created 2026-11-09, open. (summary)",
], src="Sources: [[PR104|PR #104]]; [[PR10444|PR #10444]]; [[PR10531|PR #10531]]", kicker="GitHub")
S(6, "Commits and other authors’ pull requests", [
    "Commits on the default branch in the window: Capabilities 43 (1 by pv-slacroix, 0 by other named team logins), Framework 83 (1 by pv-slacroix, 0 by other named team logins); 4 commits touch projects/PI in dovetail (2 dawik, 1 pv-rbaumgardner, 1 PushkarChandPlanView).",
    "Other authors’ dovetail PRs touching projects/PI (context, not named team members): #10443, #10499, #10513, #10533, #10535 (Outcome Tracking).",
], src="Sources: <code>gh api</code> results, summarized in <code>agent-workspace/.../reports/sections/4-github.md</code>; [[PR10443|dovetail PR #10443]] (same pattern for the other numbers)", kicker="GitHub")

# ---------- 7 documents ----------
S(7, "Who is on KITT, and the Fact Store design", [
    "[[ORG|Org Structure - Foundation Capabilities]]: who is on KITT and which teams own what (Confluence, PlanviewOne, updated 2026-11-10).",
    "[[ADR21|ADR-0021 Fact Store]]: the design of the Fact Store (Confluence, status PROPOSED, updated 2026-10-23).",
], src="Sources: the two linked pages")
S(7, "The Policy Engine and Slice 1", [
    "[[GOV|Governance in PI: Definition, Policy Engine, and MVP Scope]]: what the Policy Engine is and its first version (updated 2026-10-16).",
    "[[S1P|S1 - Policies]]: the Slice 1 policy and its 15 story pages (updated 2026-10-06).",
], src="Sources: the two linked pages")
S(7, "What another team needs, and a related proposal", [
    "[[NEB|Nebula Execution Plan]]: what another team needs from KITT (updated 2026-11-06).",
    "[[ADR30|ADR-0030 Capture enrichment at the commit]]: a related proposal (updated 2026-11-01).",
], src="Sources: the two linked pages")
S(7, "The read flow, and the merged code", [
    "[[LIVE|Live doc 2026-11-06]]: draft sequence diagrams of the read flow (Fact Reader, gateway, enrichment).",
    "[[PR104|Framework PR #104]] and [[PR64|Capabilities PR #64]]: merged fact store code (PR #64 is described as first work, far from complete).",
], src="Sources: the linked pages")
S(7, "Two meeting transcripts", [
    "[[T1104|Teams transcript: Factreader contract discussion, 2026-11-04]]: a spoken walkthrough of the fact reader by Josh and Shawn.",
    "[[T1021UI|Teams transcript: Policy Mgmt UI Walkthrough, 2026-10-21]]: what Slice 1 does and does not include.",
], src="Sources: the two linked transcripts")
S(7, "Not opened in this research", [
    "Listed in Squire’s notes, not opened: Eric Totte’s Confluence page <q>Fact Store - what is settled, and ten open questions</q>.",
    "Josh Bush’s <q>Slice_1_Questions</q>.",
    "slice-1-what-we-need.html.",
], src="Source: <code>SQ/research/week-2026-10-15/team-kitt.md</code>")

# ---------- 8 gaps and disagreements ----------
def two(a_title, a, b_title, b):
    return ('<div class="pair"><div><h3>%s</h3><p>%s</p></div><div><h3>%s</h3><p>%s</p></div></div>'
            % (a_title, a, b_title, b))
S(8, "Team list", kicker="Disagreement (both shown, none picked)", body=two(
    "Source A", "Jackson’s list: Josh Bush, Darren Martin, Ryan Niemeyer, Ryan Baumgardner, Shawn Lacroix, Eric Totte, Elijah Manor (reviewer); Stuart Will out. (task brief)",
    "Source B", "[[ORG|Org Structure]]: lead Elijah Manor; members Ryan Baumgardner, Stuart Will, Shawn LaCroix, Eric Totte, Andre Richardson, Ryan Niemeyer; PM Bhavin Patel. Josh Bush and Darren Martin not in that column."),
  src="Sources: task brief; [[ORG|Org Structure]]")
S(8, "Slice 1: how many policies", kicker="Disagreement (both shown, none picked)", body=two(
    "Source A", "[[S1P|S1 - Policies]]: one policy, the Outcome Alignment Policy. [[T1021WK|Teams 2026-10-21]]: <q>just consider there is only one policy.</q>",
    "Source B", "Bhavin 2026-10-21: <q>2 Hardcoded policies for the slice 1</q> ([[PM_2POL|Slack]]). 2026-10-28: four checks listed ([[PM_4CHK|Slack]]); Elijah disputed that 3 and 4 were ever in Slice 1; Bhavin: stretch."),
  src="Sources: [[S1P|S1 - Policies]]; [[T1021WK|Teams 2026-10-21]]; [[PM_2POL|Slack]]; [[PM_4CHK|Slack]]")
S(8, "Is the Fact Store built?", kicker="Disagreement (both shown, none picked)", body=two(
    "Source A", "<code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code>: ADR-0030 <q>describes a system that does not exist yet</q>; a shared HTML guide (10-28) describes a running one with Postgres and an outbox relay to Kafka. Build status unclear. Confluence pages read do not say it is built.",
    "Source B", "[[PR104|Framework PR #104]] merged 2026-11-06 (storage engine) and the [[T1104|2026-11-04 walkthrough]] describe the fact reader and write path; [[PR64|PR #64]] says it is far from complete."),
  src="Sources: <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code>; [[PR104|PR #104]]; [[T1104|transcript 2026-11-04]]; [[PR64|PR #64]]")
S(8, "Where the store keeps data", kicker="Disagreement (both shown, none picked)", body=two(
    "Source A", "[[ADR21|ADR-0021]]: PostgreSQL data stores; metadata store technology not chosen (DynamoDB a candidate).",
    "Source B", "[[KITT_SHAWN|Slack 2026-10-26]]: Shawn’s to-do list includes <q>DynamoDB for the store</q> (summary). [[PR104|PR #104]]: metadata store on DynamoDB."),
  src="Sources: [[ADR21|ADR-0021]]; [[KITT_SHAWN|Slack 2026-10-26]]; [[PR104|PR #104]]")
S(8, "Who owns Unit of Work", kicker="Disagreement (both shown, none picked)", body=two(
    "Source A", "[[ORG|Org Structure]]: <q>Unit Of Work Tracker</q> is a Lumen area (lead Oren Tamam).",
    "Source B", "Squire’s notes: it sits in the <q>TBD column</q>. Elijah 2026-10-21: <q>A team is coming over to take the Unit of Work</q>; you (2026-10-22): <q>I don't know which team is taking Unit of Work.</q>"),
  src="Sources: [[ORG|Org Structure]]; [[KITT_UOW|Slack]]; <code>SQ/ASKS-VERBATIM.md</code>")
S(8, "Slice 1 status, and Mutation Store vs Fact Store", kicker="Two disagreements (both shown, none picked)", body=two(
    "Slice 1 status", "[[S1P|S1 - Policies]]: IN PROGRESS; story pages <q>NOT STARTED</q> ([[S1C23|S1 C2-3]]). [[S1C|S1-C]]: summary says <q>C2 - Policy Evaluation - Bhavin Patel DONE</q>. Not reconciled.",
    "Mutation Store vs Fact Store", "[[KITT_FS|Slack]]: <q>also, we're calling it the fact store</q>. [[ORG|Org Structure]] still lists <q>Mutation Store</q>; the Confluence pages read do not state the rename."),
  src="Sources: [[S1P|S1 - Policies]]; [[S1C23|S1 C2-3]]; [[S1C|S1-C]]; [[KITT_FS|Slack]]; [[ORG|Org Structure]]")
GAPSRC = "Gaps (shown as gaps, not filled)"
S(8, "No mission statement, no KITT page", [
    "No written KITT mission statement found. Searched: Glean review (<code>SD/sq-private/notes/2026-11-04-glean-review-facts-page-dod.md</code>). Fix: ask Elijah Manor.",
    "No Confluence page titled <q>KITT</q> and no KITT team home page found in PSP0, PlanviewOne or PortfolioIntelligence. Fix: ask for the team space or read #team-kitt.",
], src="Source: Confluence section of the research notes", kicker=GAPSRC)
S(8, "Unit of Work and page ownership", [
    "Unit of Work: no Confluence page defines it. Fix: ask Elijah or read the Matrix overview deck.",
    "Whether ADR-0021 and Governance in PI were written by KITT is not stated (authors shown: Daniel Rubinstein and Bhavin Patel). Fix: ask Elijah which pages KITT owns.",
], src="Source: Confluence section of the research notes", kicker=GAPSRC)
S(8, "To-dos and GitHub", [
    "No to-dos assigned to you by your senior (Ryan B) were found. Fix: ask Ryan B.",
    "GitHub: no PRs found where Eric Totte, Josh Bush or Elijah Manor is author, reviewer or involved; the pv-slacroix login has no profile name, so its match to Shawn Lacroix is by login only (unconfirmed). Team repos ps-p0/pv-intel-infra definitions could not be read (HTTP 403 SSO). Fix: ask for other logins.",
], src="Sources: <code>SD/sq-private/research/source-map-2026-10-29.md</code>; <code>agent-workspace/.../reports/sections/4-github.md</code>", kicker=GAPSRC)
S(8, "Teams records are missing", [
    "No transcripts for Weekly PM &amp; KITT on 10-14, 10-28, 11-04, or KITT Chat 10-26, 11-02, 11-09; the 2026-10-20 Slice 1 meeting and the 2026-10-21 <q>Fact Store meet</q> were not found.",
    "Chat lines are not a record of what was decided aloud. Calendar search was incomplete after 2026-11-03.",
    "Fix: ask Elijah or Bhavin for the transcripts or check whether transcription was on.",
], src="Source: <code>agent-workspace/.../reports/sections/3-teams.md</code>", kicker=GAPSRC)
S(8, "Slack threads were not opened", [
    "Threads were not opened (InScope thread 6 replies; Insight Engine demo thread 7 replies; skeleton-app thread 8 replies); no DMs; Josh Bush and Darren Martin in other channels not checked.",
    "Fix: read with the thread tool.",
], src="Source: <code>agent-workspace/.../reports/sections/2-slack.md</code>", kicker=GAPSRC)
S(8, "Squire’s draft and unread files", [
    "Squire’s glossary draft (SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md) is unapproved; its org and roadmap facts are search excerpts. Fix: open the SharePoint sheet and the Org page.",
    "Not read in Squire: meetings data, channel-docs files, confluence/INDEX.md, GLOSSARY.md, USER-STORIES.md, parts of config.local.json. Fix: read them if meeting-level detail is needed.",
], src="Source: <code>agent-workspace/.../reports/sections/1-squire.md</code>", kicker=GAPSRC)
S(8, "Unread pages, and an unverified claim", [
    "Pages left unread: ADR-0019, ADR-0020, ADR-0002, ADR-0033, ADR-0034, Ledger SDK/LLD, Enrichment HLD/LLD, and others. Fix: read ADR-0019 and ADR-0020 for the rule-engine design.",
    "Glean returned an AI-generated <q>Team Activity Digest</q> that claims Slack renamed Mutation Store to Fact Store; unverified, not used as fact.",
], src="Source: <code>agent-workspace/.../reports/sections/5-docs.md</code>", kicker=GAPSRC)

# ---------- 9 (displayed 2) what Squire was supposed to tell you ----------
SQ_ = "Squire\u2019s notes"
S(9, "The goal and the first asks", [
    "Goal: one page so you never miss your job, <q>especially what his team (KITT, inside Portfolio Intelligence / \"2030\") is doing and planning.</q>",
    "From the first message: <q>constantly able to refresh and get update[d] information on what's happening with my job so that I'm not missing anything.</q>",
    "<q>An over time summary of what is happening and state of the work and what my team is working on/planning so I'm as up to date as possible.</q>",
], src="Sources: <code>SQ/REQUIREMENTS.md</code>; <code>SQ/PROMPT.md</code>, quoting message M01; <code>SQ/ASKS-VERBATIM.md</code>, M06.3")
S(9, "Meetings, and what else was wanted", [
    "Meetings: the <q>decisions and action items from meetings</q>, with transcript notes as the source.",
    "Also wanted: who is who, a glossary, <q>a wiki of everything team KITT and Platform Foundations own</q>, meeting history, links and docs, to-dos from manager or senior, <q>the team's GitHub repositories, and what each one is for</q>, <q>the overall flow of the system architecture</q>.",
], src="Sources: <code>SQ/PROMPT.md</code>; <code>SD/docs/adr/0026-he-wants-one-place-to-see-the.md</code>")
S(9, "Questions to ask, and page order", [
    "A <q>Questions you could ask</q> section: meeting-fit questions that add views backend-heavy engineers may miss, for example UX mocks using custom components not in PVDS. (summary)",
    "Page order: a short <q>Needs you</q> strip, then team topics with new-since-last-visit markers, then a <q>what changed</q> feed.",
], src="Sources: <code>SQ/ASKS-VERBATIM.md</code>; <code>SQ/REQUIREMENTS.md</code>")
S(9, "The home-page widgets", [
    "Later naming: six home-page widgets (Advisory, Primacy, Focals, Flux, KITT, Itinerary). KITT widget: <q>mine primary, team secondary. both visible.</q> Open: which items are yours and which the team\u2019s.",
    "After the 2026-11-03 refresh the KITT widget showed 7 lanes (counts 50, 0, 0, 0, 0, 12, 0), 2 shown plus <q>+5 more</q>.",
], src="Sources: <code>SD/workspace/scratch/widget-expectations.md</code>; <code>SD/docs/reference/SPEC.md</code>; widget counts: <code>SD/workspace/scratch/widget-expectations.md</code> (no quote in the notes)")
S(9, "Confirming the team, and Slack sources", [
    "Confirm the team <q>via the context discussed in the channels</q>, never by name alone.",
    "Squire\u2019s Slack sources for KITT: #team-kitt, #2030-policy-engine-arch, #2030-policy-engine-pm, #2030-policy-engine-ux (hub #pv-arichards-dash). (summary)",
], src="Sources: <code>SQ/PROMPT.md</code>; <code>SQ/REQUIREMENTS.md</code>")
S(9, "Team-change watch: five KITT repos", [
    "Supplied by you on 2026-11-04: ps-p0/Planview.Framework (back end), ps-p0/Planview.Capabilities (back end), ps-p0/policy-playground (front end), ps-p0/Planview.Runtime, pv-platforma/dovetail projects/PI (front end).",
    "The lane labels are marked guesses. (summary)",
], src="Sources: <code>SD/sq-private/kitt-repos.json</code>; <code>SD/sq-private/notes/sources-from-jackson.md</code>")
S(9, "Pending, and other KITT facts in Squire\u2019s notes", [
    "Pending: the LeanKit board https://planview.leankit.com/board/2537253766 feeds Primacy.",
    "Squire\u2019s notes also record, as KITT facts: Squire\u2019s notes cite Ryan Niemeyer\u2019s 2026-10-30 sentence in a draft that is pending your sign-off; a 10-29 description you approved is in <code>SD/sq-private/config.local.json</code> (text not quoted in the research).",
    "Separately, Squire\u2019s notes list roadmap items for KITT (Facts Mutation Store, Workflow Rule Engine, Business Rule Engine, Business Rules / Workflow Rules / Policy, Write Back - Policy), read from a cut-off search excerpt. (summary)",
], src="Sources: <code>SD/sq-private/leankit.json</code>; <code>SD/sq-private/notes/2026-11-04-glossary-and-scope-draft.md</code>")

# ---------- diagram ----------
DIAGRAM = """<figure class="fig">
<svg viewBox="0 0 460 460" role="img" aria-label="Left, write path: a write enters through the Fact Writer, then four steps in order: resolve the tenant, one ordered write pass on the primary, copy to at most two read replicas, emit an absolute-value fact event. Right, policy check: it reads data from the source system, can emit results to the Ledger, and is planned to call the Fact Reader. Read path: the Fact Reader reads from the replicas.">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="currentColor"/></marker></defs>
<g fill="none" stroke="currentColor" stroke-width="1.5">
<rect x="10" y="30" width="200" height="46" rx="3"/><rect x="10" y="116" width="200" height="52" rx="3"/><rect x="10" y="208" width="200" height="52" rx="3"/><rect x="10" y="300" width="200" height="52" rx="3"/><rect x="10" y="392" width="200" height="52" rx="3"/>
<rect x="270" y="30" width="180" height="46" rx="3"/><rect x="270" y="126" width="180" height="46" rx="3"/><rect x="270" y="226" width="180" height="46" rx="3"/><rect x="270" y="312" width="180" height="52" rx="3"/>
<path d="M110 76 V114" marker-end="url(#ah)"/><path d="M110 168 V206" marker-end="url(#ah)"/><path d="M110 260 V298" marker-end="url(#ah)"/><path d="M110 352 V390" marker-end="url(#ah)"/>
<path d="M268 340 H212" marker-end="url(#ah)"/>
<path d="M300 126 V78" marker-end="url(#ah)"/>
<path d="M300 172 V224" stroke-dasharray="5 4" marker-end="url(#ah)"/>
<path d="M270 149 H240 V322 H268" stroke-dasharray="5 4" marker-end="url(#ah)"/>
</g>
<g fill="currentColor" stroke="none" font-size="15" font-family="system-ui, sans-serif">
<text x="10" y="20" font-size="15" font-weight="700">WRITE PATH</text><text x="270" y="20" font-size="15" font-weight="700">POLICY CHECK</text><text x="270" y="304" font-size="15" font-weight="700">READ PATH</text>
<g text-anchor="middle"><text x="110" y="50">A write</text><text x="110" y="67" font-size="14.5">(via the Fact Writer)</text>
<text x="110" y="147">1 Resolve the tenant</text>
<text x="110" y="231">2 One ordered write pass</text><text x="110" y="249" font-size="14.5">(writes go to the primary)</text>
<text x="110" y="323">3 Copy to read replicas</text><text x="110" y="341" font-size="14.5">(at most two)</text>
<text x="110" y="415">4 Emit an absolute-value</text><text x="110" y="433">fact event</text>
<text x="360" y="57">Source system</text><text x="360" y="153">Policy check</text><text x="360" y="253">Ledger (Cerebro team)</text><text x="360" y="343">Fact Reader</text>
<text x="240" y="358">reads</text>
<text transform="translate(231 235) rotate(-90)">planned: calls</text></g>
<text x="118" y="100">enters</text><text x="118" y="192">passes to</text><text x="118" y="284">copies to</text><text x="118" y="376">then emits</text>
<text x="308" y="106">reads data</text><text x="308" y="203">can emit results</text>
</g></svg>
<figcaption>A write passes through four ordered steps, and reads come only from replicas. Dashed arrows are plans or options. Per the 2026-11-04 meeting (summary), a policy REST route calls the policy SDK, which calls the fact reader; Shawn Lacroix also said <q>That's still up in the air about how we get that data.</q></figcaption>
</figure>"""

TITLE = """<p class="lead">Built 2026-11-10 from Squire notes, Slack, Teams transcripts, GitHub and Confluence/Glean. Each point links to its source.</p>
<h2 class="agenda-h">Agenda</h2><ol class="agenda">%s</ol>"""

# ---------- render ----------
def build():
    # number slides within sections
    SLIDES.sort(key=lambda x: DISP[x["sec"]])  # stable: keeps order inside a section
    counters = {}
    for sl in SLIDES:
        counters[sl["sec"]] = counters.get(sl["sec"], 0) + 1
        sl["id"] = "s%d-%d" % (DISP[sl["sec"]], counters[sl["sec"]])
    first = {}
    for sl in SLIDES:
        first.setdefault(sl["sec"], sl["id"])
    names = dict(SECTIONS)
    agenda = "".join('<li><a href="#%s">%s</a></li>' % (first[n], html.escape(names[n]))
                     for n in ORDER if n != 0)
    total = len(SLIDES)
    out_slides = []
    for i, sl in enumerate(SLIDES, 1):
        secname = names[sl["sec"]]
        if sl["sec"] == 6:
            secname = "Last 30 days (2026-10-11 to 2026-11-10)"
        body = sl["body"]
        if body == "TITLE":
            inner = "<h1>%s</h1>%s" % (sl["title"], TITLE % agenda)
        else:
            kick = '<p class="kicker">%s</p>' % sl["kicker"] if sl["kicker"] else ""
            if body == "DIAGRAM":
                content = DIAGRAM
            elif body:
                content = body
            else:
                content = "<ul>%s</ul>" % "".join("<li>%s</li>" % b for b in sl["bullets"])
            inner = '%s<h2 class="title">%s</h2><div class="content">%s</div>' % (kick, sl["title"], content)
        grp = ' data-group="%s"' % sl["group"] if sl["group"] else ""
        out_slides.append(
            '<section class="slide" id="%s" data-title="%s"%s hidden>'
            '<div class="top"><span class="secname">%s</span><span class="num">slide %d of %d</span></div>'
            '<div class="main">%s</div>'
            '<footer class="src">%s</footer></section>'
            % (sl["id"], html.escape(re.sub("<[^>]+>", "", sl["title"]), quote=True), grp,
               html.escape(secname), i, total, fill(inner), fill(sl["src"])))
    # index panel
    idx = []
    for n in ORDER:
        nm = names[n]
        ids = [s for s in SLIDES if s["sec"] == n]
        li = '<li><a href="#%s">%d. %s</a>' % (ids[0]["id"], DISP[n], html.escape(nm)) if n else '<li><a href="#%s">%s</a>' % (ids[0]["id"], html.escape(nm))
        if n == 6:
            seen = []
            subs = []
            for s in ids:
                if s["group"] and s["group"] not in seen:
                    seen.append(s["group"])
                    subs.append('<a href="#%s">%s</a>' % (s["id"], s["group"]))
            li += '<span class="subs"> — ' + " / ".join(subs) + "</span>"
        idx.append(li + "</li>")
    page = PAGE.replace("@@SLIDES@@", "\n".join(out_slides)).replace("@@INDEX@@", "".join(idx))
    OUT.write_text(page, encoding="utf-8")
    secs = {}
    for sl in SLIDES:
        secs[sl["sec"]] = secs.get(sl["sec"], 0) + 1
    print("wrote", OUT, "slides:", total)
    for n in ORDER:
        print(" ", DISP[n], names[n], secs[n])

PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>KITT catch-up slides</title>
<style>
:root{--bg:#fff;--fg:#1c1f23;--mute:#4f5964;--line:#d3d8de;--card:#f3f5f8;--accent:#0b5cad}
@media(prefers-color-scheme:dark){:root{--bg:#14171a;--fg:#e8ebee;--mute:#a3adb7;--line:#343b42;--card:#1e2328;--accent:#7ab6ff}}
*{box-sizing:border-box}
html{font-size:clamp(15px,1.65vw,26px)}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:1rem/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;display:flex;flex-direction:column;height:100dvh}
#stage{flex:1;min-height:0;position:relative}
.slide{position:absolute;inset:0;display:flex;flex-direction:column;padding:.8rem 2rem .5rem;overflow:auto}
.slide[hidden]{display:none}
.top{display:flex;justify-content:space-between;gap:1rem;font-size:.8rem;color:var(--mute)}
.main{flex:1;min-height:0}
.kicker{margin:.9rem 0 0;font-size:.8rem;color:var(--accent);font-weight:600}
h1{font-size:2.4rem;line-height:1.15;margin:1.2rem 0 .5rem}
h2.title{font-size:1.75rem;line-height:1.2;margin:.3rem 0 .8rem}
.kicker+h2.title{margin-top:.15rem}
.main>h2.title:first-child{margin-top:1rem}
.lead{margin:0 0 1rem;color:var(--mute)}
h2.agenda-h{font-size:1.2rem;margin:.6rem 0 .3rem}
ol.agenda{margin:0;padding-left:1.4rem;columns:2;column-gap:2rem}
ol.agenda li{margin:.25rem 0}
ul{margin:0;padding-left:1.3rem}
li{margin:.55rem 0}
a{color:var(--accent)}
q{font-style:italic}
code{font-size:.85em;background:var(--card);padding:0 .2em;border-radius:3px;overflow-wrap:anywhere}
table{border-collapse:collapse;width:100%}
th,td{border:1px solid var(--line);padding:.4rem .6rem;text-align:left;vertical-align:top}
th{background:var(--card)}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:1.2rem}
.pair h3{margin:0 0 .3rem;font-size:1rem;color:var(--accent)}
.pair p{margin:0}
.fig{margin:0;display:flex;flex-direction:column;align-items:center}
.fig svg{width:100%;max-width:520px;max-height:46vh;height:auto;color:var(--fg)}
.fig figcaption{margin-top:.4rem;font-size:.9rem;color:var(--mute);max-width:44rem;text-align:center}
footer.src{font-size:.8rem;color:var(--mute);border-top:1px solid var(--line);padding-top:.35rem;margin-top:.5rem;overflow-wrap:anywhere}
#bar{display:flex;align-items:center;gap:.6rem;padding:.45rem 1rem;border-top:1px solid var(--line);background:var(--card)}
#bar button{font:inherit;font-size:.9rem;color:var(--fg);background:var(--bg);border:1px solid var(--line);border-radius:4px;padding:.3rem .9rem;cursor:pointer}
#bar button:disabled{opacity:.45;cursor:default}
#bar .hint{margin-left:auto;font-size:.75rem;color:var(--mute)}
button:focus-visible,a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#index{position:fixed;left:.6rem;bottom:3.3rem;max-width:min(36rem,calc(100vw - 1.2rem));max-height:70dvh;overflow:auto;background:var(--bg);color:var(--fg);border:1px solid var(--line);border-radius:6px;padding:.5rem 1rem}
#index[hidden]{display:none}
#index ul{list-style:none;padding:0}
#index li{margin:.3rem 0}
#index .subs{font-size:.85rem;color:var(--mute)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
@media(max-width:700px){
.slide{padding:.6rem 1rem .4rem}
h1{font-size:1.9rem}
h2.title{font-size:1.3rem;margin-bottom:.5rem}
li{margin:.4rem 0}
ol.agenda{columns:1}
.pair{grid-template-columns:1fr;gap:.6rem}
#bar .hint{display:none}
th,td{padding:.25rem .35rem}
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

if __name__ == "__main__":
    build()
