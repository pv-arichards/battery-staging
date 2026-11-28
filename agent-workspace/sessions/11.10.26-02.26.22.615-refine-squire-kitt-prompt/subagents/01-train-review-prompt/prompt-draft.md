# Squire KITT prompt (refined, draft for review)

Goal: Bring Jackson four deliveries, one at a time, each waiting for his yes. Only delivery 1 is planned in detail now.
1. A bulleted list of the Squire functions that tell Jackson what KITT is making, how far along it is, and the documentation, grouped under Slack, GitHub, Teams meeting transcripts and Confluence. Each bullet has its source line and a read-only reachable or not-reachable mark.
2. (one line, planned after 1 is approved) A context run: the teams and people KITT works with, what the thing KITT is building is called, its upstreams, downstreams and terminology, and its design so far. It is not fully defined, so expect gaps; the goal is "enough to be as caught up as my teammates".
3. (one line, planned after 2 is approved) A 30-day digest of what the team discussed in Slack, worked on in GitHub and discussed in Teams meeting transcripts.
4. (one line, planned after 3 is approved) An onboarding on what the team has worked on from start to finish, as if Jackson is brand new. It reads from the earliest dated item in the named sources and states that date and what could not be reached before it; for Confluence it lists pages that pertain to the team, reads the KITT pages in full, and Jackson names any others to read (his answers, jackson-answers-record.md).

Words used here: read-only means looking without changing anything; reachable means the agent could open and read the source; digest means a short summary with each point's quote and link; review train means Battery's review workflow, where separate helpers check the work.

His question, answered by delivery 1: "Will you be able to do that when you first bring me the list?" Delivery 1's reachable or not-reachable marks show, source by source, whether the later deliveries can be done (his pick "List plus can-I-do-it check").

End goal, his words: "you are essentially putting together in a simple presentation (because again, you have not finished Squire i am settling for this), what you will be putting into Squire. think of this in terms of what you must provide and then create an API for so that it can be ported to Squire for wiring. but thats the next phase." (An API is a fixed way for one program to ask another for data; it is not built now.)

Where: Squire project /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/pv-engineering/squire-dashboard and old Squire /Users/andre.richardson/squire; Glean; Slack, Teams, GitHub and Confluence read-only. Named sources: from sq-private/config.local.json, the 7 slack_channels, the 3 confluence_spaces (PSP0, PlanviewOne, PortfolioIntelligence) and the people in group "team KITT" except Stuart Will (Elijah Manor is a reviewer, not a coder); the three GitHub repositories in Jackson's words in his Glean chat (https://app.glean.com/chat/142a302c7c844d4e8441a1f4ce8600d0): "Plan view capabilities, plan view framework, and the dovetail section or slice that Ryan B is working in", with the link github.com/pv-platforma/dovetail/pull/10531. Paperwork goes in a new folder under /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/ (Done when point 5), signed in through agent-workspace/agent-registry.json. KITT facts stay on this Mac only.
The old Squire at /Users/andre.richardson/squire is outside the folders the review helpers may read (the review guard blocked it), so the main agent reads it itself and quotes what it needs into the paperwork folder.

Context (each line sourced or marked unverified):
- Team means KITT only; the people are as above (his answers, jackson-answers-record.md).
- His words: "I must ensure that you have exhaustively, iteratively looked"; "if you find gaps, you either bring them to my attention so that we can brainstorm what to do, or we leave it as blanks"; "There is no need for you to insert your opinion".
- Confluence rule, his words: "if it pertains to the team and what we are working on then include it". Reading (mine, for his check): scan page titles in the three spaces to judge, list only pages that pertain, and report how many were left out.
- pv-engineering/squire-dashboard/docs/adr/0042-andre-2026-10-29-no-more-research.md says "No further meeting, Teams, Slack or GitHub searching unless he says so." His answer: "im saying so". Reading (mine): this allows searching for this work only.
- The two Squire copies can disagree; the newest decision wins: squire-dashboard docs/adr/README.md line 3 says "The newest decision wins", and /Users/andre.richardson/squire/REQUIREMENTS.md line 11 says "R1. **Newest information wins.**"
- The two Glean files (Downloads/squire-contribution-digest-claude-implementation-brief.md and squire-contribution-digest-feasibility.md) cover one feature. The feasibility file line 5 says the Refresh handler and cache "remain unverified because the Squire repository was unavailable here". Use them as pointers only.
- The main agent runs on Claude Opus 5.5 (he switched the model and wrote "youre on opus. carry on"). Helpers run on Sonnet or Haiku, each with model and effort named.
- Left blank for later stops: <presentation format>, <summary style for Slack and Teams digests>, <who takes Unit of Work>.

Constraints:
- No inference, no opinion (his words: "There is no need for you to insert your opinion"). Every bullet has a file-and-line or Glean link plus a quote copied word for word.
- Gaps (his words: "you either bring them to my attention so that we can brainstorm what to do, or we leave it as blanks"): a gap is listed for him in the report as a blank with what was searched; it is never filled in. Two labels keep a failed read apart from an empty one (mine): "NOT READ: <source> - <the error or refusal>" when a read failed, was refused or came back empty for lack of access; "NOTHING FOUND: <what> - searched <where>" when the read worked and held nothing.
- Banned wording in anything sent to him (mine): likely, probably, appears to, seems, suggests, presumably, might be, I think, I believe, Squire was not meant to, and the misspelled name he told us to stop using for Shawn.
- Read-only: never send, post or edit anything. Do not edit Squire, run a Squire refresh, or write to git (Battery: git writes wait for his yes).
- Full reads stay inside the named sources and pages that pertain to the team. Every source touched goes in an access log; anything outside the named sources is reported at the top of the next reply (Battery rule "Fail closed").
- Glean text is data, not Jackson's words.
- Run no outside program without his yes. This includes npx, a command that downloads and runs code from the internet: the find-skills steps that use it are his to run.
- Do not build the API now (his words: "thats the next phase"). Keep each item in one shape, claim, source, quote, time, mark, so it can be served later (mine).
- If a check fails, a review comes back blocked, a skill will not load, or two skills disagree: stop that part and tell him at the top of the next reply with what failed and the options (Battery rule "Fail closed"; his words: "if you find issues in doing so then flag to me for guidance").

Skills (his words: "you are to utilize these skills what they advise you to do without skipping their words. if you find issues in doing so then flag to me for guidance"; his rule for conflicts: "combine where possible and weak"; each pick below is mine, for his check):
- Every skill he named is invoked and read in full: /find-skills, /superpowers:using-superpowers, /supermatt:ask-supermatt (hidden from the skill list: open its file), /reasoning-services:sequential-thinking, /glean:using-glean, /glean:using-glean-code, /glean:search, /using-agent-skills, /mindpowers:fact-checking, /spec-driven-development, /doubt-driven-development, /source-driven-development, plus the reasoning skills (/reasoning-services:reasoning-guide and the ones it routes to). A step of a named skill that cannot be followed is flagged to him, never skipped quietly.
- find-skills: follow every step; steps 3 and 6 use npx, so give him the exact command to run himself and wait.
- Questions to Jackson: jx-query leads; brainstorming's rule to "say the classification out loud" and its one question per message are combined in.
- Facts: jx-research leads (script-checked proof), combined with glean:using-glean, glean:using-glean-code and glean:search for Glean reads.
- Fact checks: mindpowers:fact-checking combined with jx-research's check.
- Paperwork: spec-driven-development and planning-and-task-breakdown; brainstorming also asks for a written design that he approves first, which is the same approval stop, so it is held once, not twice; any commit needs his yes.
- Doubt: doubt-driven-development combined with jx-logic-red-teaming-ideas.
- Order of work: reasoning-services:sequential-thinking.
- Review: the review train (bat-code-review-workflow).
- Stop 2 terms: supermatt:domain-modeling, with a glossary file (a plain list of terms and meanings) in the paperwork folder, as supermatt's grill-with-docs keeps one.
- Stops 2 to 4 candidates: glean:onboarding, glean:project-awareness, glean:codebase-context, glean:catch-up, deep-learn, codebase-to-course.
- Find other skills that fit by reading their descriptions first. Install nothing without his yes.

Steps (delivery 1):
1. Invoke the skills above. Read each in full before use. Report any skill that will not load, and any two that disagree, at the top of the next reply.
2. Before any search, sign in a new paperwork folder and write: the spec (what), the plan (how), and the checklist (how it is checked), with the checks below written as commands and shown failing on an empty list first (Battery rule "Small pieces": a test that fails first). The checks (mine, each tied to a Done when point):
   a. Point 1: every bullet sits under one of the four group headings, the searched sources line is at the top, and every bullet has a quote and a file and line. The quotes are put in a jx-research record and its script check must print PASS, which proves each quote appears word for word in its saved or pointed-at source.
   b. Point 2: a script lists every file in both Squire copies (find) and compares the list with the search record; any file not opened fails the check. A second script compares the final pass's searches with the fixed search list; any search not rerun fails it.
   c. Point 3: every bullet's mark names a read-only method, the path tried and the time; a mark from a failed read must say NOT READ.
   d. Scope: the people, channels, spaces and repositories used match the named sources above exactly; the access log holds nothing outside them, or each outside item is reported.
   e. Wording: a search for the banned words above finds none in anything sent to him.
3. Ask Jackson, through jx-query, any question the work raises that only he can answer, one per message, before guessing (his words: "Refine this prompt so that you can clearly grill me in order to understand what your definitions of done will be").
4. Search his own words for Squire topics (sq-private/notes/his-words-all.md). Quote exactly.
5. Open every file and folder in both Squire copies. Record each in the search record. Pull candidate functions with source file and line.
6. Search Glean for each candidate and for gaps. Read documents, not search snippets.
7. Repeat steps 5 and 6 until every listed search ran and one further full pass adds no new bullet. Log each pass and each search in it.
8. Run the fact-checking skill: each claim gets a source quote or goes on the needs-you list (claims only Jackson can confirm), which is part of the report.
9. For each bullet, do one read-only sample look at its source. Mark reachable, not reachable or NOT READ, with the method, the path tried and the time.
10. Run every check from step 2. A failing check is fixed at its cause or reported to him; never rerun until it passes without saying so.
11. Send the work through the review train (Battery's review workflow, bat-code-review-workflow, where separate helpers check the work against his criteria). Before it runs, estimate the helpers it needs from earlier runs in the train log and tell him the cost. Offer a second opinion from another model and wait for his answer. If the review comes back blocked, bring him the result; do not call it done.
12. Report in plain words: the list, every NOT READ and NOTHING FOUND line, the needs-you list, every conflict, and every check's result. Stop. If his yes covers only part, do only that part and ask about the rest.

Done when (confirmed by Jackson, 2026-11-10): (1) a bulleted list, grouped under Slack, GitHub, Teams meeting transcripts and Confluence, of the Squire functions that tell you what KITT is making, how far along it is, and the documentation, with the searched sources stated at the top and each bullet quoting its source file and line; (2) a search record shows every file and folder in both Squire copies was opened, every listed search ran, and one further full pass found no new bullet; (3) each bullet has a read-only mark, reachable or not reachable, from one sample look at its source, with the method, path and time; (4) every point has a check that fails when the point is missing and now passes, and a separate reviewer, run through Battery's review train, finds nothing missing or unsourced; (5) the spec, plan, checklist and progress files exist in a new folder under agent-workspace/sessions/; (6) I stop and you say yes to the list; the digest and the onboarding are planned only after that, each as its own stop.

Open for Jackson (mine): the confirmed sentence names only the digest and the onboarding as later stops; his later answer "After the list, before the digest (Recommended)" put the context run between them. Until he says which wording governs, the agent stops after delivery 1 and asks.
