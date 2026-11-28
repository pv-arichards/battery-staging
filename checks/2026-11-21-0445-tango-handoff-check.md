# Tango handoff check, 2026-11-21 04:45 (read only)

Handover checked: /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3/memory/HANDOVER-2026-11-20-2342-tango.md
W = /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3
T = W/work/ways-of-working-jury/tango

Method: ls / test -e for paths; shasum -a 256 | cut -c1-12 for bracketed fingerprints; grep -F (and grep -Fi where noted) for quotes. Skills used: claims-verification Step 2 (list claims) and Step 3 (independent audit brief, applied here by shell checks, not by a separate agent); research-with-sources Steps 4 and 9 (check each source) and "The rules" table (quotes must match word for word).

## Paths (ls)
- ok  T (tango workspace dir)
- ok  W/work/ways-of-working-jury/side-jobs/USAGE-LOG-his-answers.md
- ok  W/work/AGENT-ACTIVITY-LOG.md
- ok  T/TANGO-PLAN.md
- ok  W/work/ways-of-working-jury/messages/M-QUALIFIED-his-words.md
- ok  W/work/ways-of-working-jury/reports/TANGO-a317d1205712.md
- ok  W/work/ways-of-working-jury/messages/M-HIS-ANSWERS-open-points.md
- ok  W/memory/HANDOVER-2026-11-20-1630-tango.md
- ok  W/work/ways-of-working-jury/JACKSON-ORDERS.md
- ok  W/work/SECRETARY-REPLY-INBOX.md
- ok  W/work/ways-of-working-jury/messages/ (dir)
- ok  W/work/ways-of-working-jury/d1/ (dir)
- ok  W/memory/his-words-all.md
- ok  W/work/ways-of-working-jury/messages/M-rule-reasoning-services.md
- ok  /Users/andre.richardson/Documents/jackson-richards/checks/ (dir)
- ok  /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness (repo)
- ok  session transcript 8c5b1c75-4f72-4b77-903d-083313aeee03.jsonl (under ~/.claude/projects/)
- ok  T/TANGO-PLAN.md, T/JOBS-PLAN-Tango.md (also listed below)
- MISS  W/work/ways-of-working-jury/d1/ballots: not named by the handover as a path; checked only because the handover mentions frozen copies in d1/

## Fingerprints (shasum -a 256, first 12 hex)
- ok    D1-ATTACK-Tango.md (45411b3df761)
- ok    D1-WORKFLOW-Tango.md (fbea3e84590a)
- ok    D1-TRIGGER-Tango.md (436b755fde5f)
- MISS  D2-TESTPLAN group (e1464b636b97): handover gives one value for three files. D2-TESTPLAN-Tango.md = 9fbaaec1612d; D2-TESTPLAN-Tango-2.md = b350dac43888; D2-TESTPLAN-Tango-3.md = ok (e1464b636b97)
- ok    CITATION-FORMAT-Tango.md (eb0a5b3713d6)
- ok    D1-BALLOT-Tango.md (96c94d136a0b)
- ok    D1-BALLOT2-Tango.md (e8f51b7d8436)
- ok    D1-BALLOT3-Tango.md (a70e161bedb7)
- ok    USAGE-LOG-LIST.md (fd5cdc84e196)
- ok    USAGE-LOG-CE-FACTS.md (fa3c087f45e7)
- ok    SIDEJOB2-CHECK-Tango.md (1788ed0f17f4)
- ok    JOBS-PLAN-Tango.md (b9e52dd56277)
- ok    reports/TANGO-a317d1205712.md (name matches its hash)
- ok    Commit 199f636 is the last commit of battery-harness (git log -1)
- note  Handover names no fingerprint for the handover file itself; its sha256 starts 23cbce8a169c (informational)

## Quotes
- ok    "Do not trust a helper if you cannot trust its evidence." (handover line 22, "his words"): found in memory/his-words-all.md and messages/M-REVIEW-0006-golf.md. The handover names no file for it.
- MISS  "that's approval enough" (line 33, his answer 11): exact phrase not found in W/work or W/memory. Similar words "approval enough" appear in other files, not in messages/M-HIS-ANSWERS-open-points.md. Answer 11 is not found in that file.
- ok    "You're only preparing for the Claude sessions to do so, so that we continue Oscar, Foreman, and Tango once we switch the account login." (line 4): found in work/ways-of-working-jury/FOREMAN-PROTOCOLS.md and memory/his-words-all.md. The handover names no file for it.
- ok    "qualified" (line 20): found in messages/M-QUALIFIED-his-words.md.
- ok    "AskUserQuestion", "/handoff", "/supermatt:handoff", "From Tango" are names or commands, not quotes; not checked as quotes.

## Resume test (One next action)
- Gap: "Read the newest foreman message in messages/". The newest file there is M-HIS-ANSWERS-open-points-2.md, which is his answers, not a foreman message. Fix: name the foreman's file or its recipient name in the handover.
- Gap: "reply to the foreman by SendMessage" gives no recipient name or agent id. Fix: add the foreman's agent name from FOREMAN-PROTOCOLS.md, or its SendMessage target.
- Gap: the handover says "W/work/ways-of-working-jury/messages/" holds every foreman order, but its newest file is not named. Fix: name the file by path.

## Gap summary
- 2 quotes/fingerprints MISS (D2 group fingerprint, answer 11 quote); 1 path not named by the handover (d1/ballots, checked only as a dir).
- Resume test: a fresh agent cannot reliably send the reply without the foreman's recipient name.
- Limits: this was a read-only shell check, not a full research-with-sources record. No separate audit agent was used. Git was read only (git log -1).
