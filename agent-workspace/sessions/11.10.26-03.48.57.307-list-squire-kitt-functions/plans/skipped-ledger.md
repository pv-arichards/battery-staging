# Ledger: everything skipped so far (session dbd0ca46), for Jackson's "unskip all that you skipped so far"

Status per item: OPEN (to do now), NEEDS-YES (waits on his yes by a rule), or PARKED-BY-HIM (he chose to set it aside; asked before redoing).

## A. Deck v2 (in progress)
| # | Skipped | Evidence | Status |
|---|---|---|---|
| A1 | Spec fixes from both reviews (plan receipt: 11 blocking; spec receipt: 2 blocking + 5 non-blocking) | checks/check-kitt-deck-v2-plan-2026-11-10.md; checks/check-kitt-deck-v2-spec-2026-11-10.md; spec edits not applied (grep "Pictures saved" = 0) | OPEN |
| A2 | Contrast floor 4.5:1 stated from memory, page not opened | plans/deck-v2-spec.md, Colours | OPEN |
| A3 | Code Style snippet and Tech Stack line missing from the spec | spec receipt | OPEN |
| A4 | Plan not revised to the spec | tasks/plan.md | OPEN (after spec approval) |
| A5 | Cross-model second opinion never offered (doubt-driven-development: "Interactive sessions: always offer. Never silently skip.") | no such question in this session | NEEDS-YES (offer it) |

## B. Gaps in the deck's sources (named by the helpers, never filled)
| # | Skipped | Evidence | Status |
|---|---|---|---|
| B1 | Slack threads not opened; permalinks built, not clicked; 3 bullets with only a channel link | reports/sections/2-slack.md Gaps | OPEN |
| B2 | Teams: 3 KITT meetings had no transcript (chat only); 10-20, 10-21 and 11-04 Fact Store meetings not found; calendar 11-03 to 11-10 partial; 11-05 attendees not checked | reports/sections/3-teams.md Gaps | OPEN |
| B3 | Confluence: no KITT home page or Fact Reader/Writer design page found; few CQL hits; SharePoint decks and personal-space dependency pages not opened | reports/sections/5-docs.md Gaps | OPEN |
| B4 | Squire notes: Confluence "ten open questions" page, Slice_1_Questions doc, slice-1-what-we-need.html, meeting data folders, last kitt_focus item not opened | reports/sections/1-squire.md Gaps | OPEN |
| B5 | GitHub: only PRs created in the window checked for projects/PI; no PRs found for Eric Totte, Josh Bush, Elijah Manor; pv-slacroix = Shawn Lacroix unconfirmed | reports/sections/4-github.md Gaps | OPEN |
| B6 | Old-Squire quotes never run through the jx-research check (piece 1: "count as unchecked until a jx-research check passes") | piece-1-goal-sources.md | OPEN |
| B7 | Sensitivity pass (fact-checking skill Step 4: named people, unannounced plans) never run on the page or deck | mindpowers:fact-checking SKILL.md | OPEN |

## C. The prompt review (Squire KITT prompt)
| # | Skipped | Evidence | Status |
|---|---|---|---|
| C1 | Pieces 2, 3, 4 hand fixes (62 open findings) | review-2..4.json | PARKED-BY-HIM ("Finish piece 1, then stop 1 (Recommended)"; then "Yes, simple (Recommended)") |
| C2 | Piece 3 checks k-s never written | tasks of piece-1-fix-plan.md, "Carried to piece 3" | PARKED-BY-HIM (same) |
| C3 | Stop-order question never asked (piece 4 line 4, his "Save this paragraph (Recommended)") | piece-4-done-when.md | OPEN (ask) |
| C4 | Done when point 4 (review train) unmet | his pick "Fresh Sonnet checks, as piece 1 (Recommended)" | PARKED-BY-HIM |
| C5 | Stop 1 full process (2,031-file read, checks a-s, his-words harvest) | his "Yes, simple (Recommended)" | PARKED-BY-HIM |
| C6 | Line-number pointers remain in piece 1 and the plan files, against the new AGENTS.md rule "Point to rules by name" ("No more line pointers") | piece-1-goal-sources.md, plans/*.md | OPEN |

## D. Skill steps skipped
| # | Skipped | Evidence | Status |
|---|---|---|---|
| D1 | find-skills steps 2-6 (leaderboard check, npx search) | find-skills SKILL.md; never run | NEEDS-YES (npx) |
| D2 | deep-learn lesson shape not applied to the deck (story first, plain version, take it apart, recall check) | deep-learn SKILL.md, loaded after the deck was built | OPEN (fold into deck v2 content rules) |
| D3 | Structured-reflection conclude call timed out; not retried | tool error this session | OPEN |
| D4 | Earlier small notes left: Atlassian quote period; R1-14 double mention; line 27 "cover one feature" header line | checks/ receipts | OPEN |
| D5 | Handoff (/jx-handoff) not written | AGENTS.md "Ready to hand off or compact" | OPEN (at session end) |
