"""Build findings-map.md: every round-1 finding (all 9 receipts) and where draft 2 fixes it, or why it does not apply.
Why: Jackson, 2026-11-05 (B/AGENTS.md "Plans pass review in three drafts at most"): fix everything found in round 1 and prove it.
Each row names an anchor text; the script looks it up in spec.md or plan.md and writes the line number, and exits 1 if an anchor is
missing, so a "fixed" claim cannot point at nothing.
By hand:  python3 -I build_findings_map.py
"""
import os
import sys

OUT = "/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-06-skill-router/"
HERE = os.path.dirname(os.path.abspath(__file__))
S, P = "spec.md", "plan.md"
# (id, severity, finding in a few words, status FIXED or NA or OPEN, file, anchor text, note for NA or OPEN)
ROWS = [
    # ---- A-plan (receipt r1-A-plan)
    ("A-plan B1", "blocking", "plan said the prototype is not built", "FIXED", P, "The prototype passes its own 10 tests", ""),
    ("A-plan B2", "blocking", "plugin-prefixed name treated as established", "FIXED", P, "| U1 | Name forms", ""),
    ("A-plan B3", "blocking", "typed /skill fired 'only' the typed-command event", "FIXED", P, "A typed /skill: the prompt-time check sees the raw line", ""),
    ("A-plan B4", "blocking", "commands not run, output not saved (S3)", "FIXED", P, "(runs after task 0.1 creates it)", "every other command is in commands-run.txt; S3 enforces it"),
    ("A-plan m1", "minor", "'three skills named below'", "FIXED", P, "research-spike-and-poc/SKILL.md:32-35", "skills are now named by path where used"),
    ("A-plan m2", "minor", "fact 15 left out a hook and the scope", "FIXED", P, "five other checks", "scope named as 'one repo' only (no work name, S7)"),
    ("A-plan m3", "minor", "repeat call note needs identical text", "FIXED", P, "a repeat call of identical text", ""),
    ("A-plan m4", "minor", "hidden-skill cite pointed at the wrong line", "FIXED", P, "a hidden skill cannot be called by the agent", ""),
    ("A-plan m5", "minor", "600 s default cited to the wrong line", "NA", P, "the 2-second limit (mine)", "draft 2 does not state the 600 s default; U3 uses an explicit 2-second limit"),
    ("A-plan m6", "minor", "item 8 cite covers only half the claim", "FIXED", P, "never copied into B/tools (spike-charter.md:42)", "the two halves are cited apart"),
    ("A-plan m7", "minor", "planned paths not marked as created", "FIXED", S, "(none exists yet)", "plan: '(created by Piece 1)'"),
    ("A-plan m8", "minor", "failed-call recording gap missing from not-established", "FIXED", P, "Whether a failed call fires anything is not established", ""),
    ("A-plan m9", "minor", "helper stand-in only in a temp folder", "FIXED", P, "F/draft2-selfcheck/probe-helper.md", "copied into F"),
    ("A-plan m10", "minor", "check_named_skills described backwards", "FIXED", S, "It blocks when a skill is missing", ""),
    # ---- A-spec
    ("A-spec B1", "blocking", "by-hand command was not the one run", "FIXED", S, "--text \"/handoff /supermatt:handoff\"", "run and saved in commands-run.txt"),
    ("A-spec B2", "blocking", "test_check_merge form unrun and red", "FIXED", S, "Not used as a baseline: test_check_merge.py", ""),
    ("A-spec B3", "blocking", "docs said untracked; only part is", "FIXED", S, "B/docs/agents is tracked", ""),
    ("A-spec M1", "minor", "--max-turns 'works' not shown", "FIXED", P, "accepted by Claude Code but not yet shown to stop a run", ""),
    ("A-spec M2", "minor", "header-assert rule over-generalised", "FIXED", S, "as test_train_ledger.py does", ""),
    ("A-spec M3", "minor", "cites landed on headings", "FIXED", S, "(B/AGENTS.md:47)", "S4 now rejects a cite that lands on a heading or blank line"),
    ("A-spec M4", "minor", "helpers that preload not mentioned", "FIXED", S, "Preload", ""),
    ("A-spec M5", "minor", "8-in-a-row doc cite missing", "NA", S, "The reply-end check and its Sonnet checker (Q15)", "reply-end check is Later (R:307, R:311)"),
    # ---- B-plan
    ("B-plan 1", "blocking", "questions held back that need no Piece 0 facts", "FIXED", P, "**H4. Which skills does the \"write a plan\" job add", "H-list now holds only facts-dependent or later questions; map path answered by R:310"),
    ("B-plan 2", "blocking", "carried approvals, Q3, Q4, purpose, users missing", "FIXED", S, "Carried approvals (I:61-64) stay", "Q4 in 'Out of scope'; purpose and users in section 1"),
    ("B-plan 3", "blocking", "lift on call or on proof not flagged", "NA", S, "The first build enforces", "answered by his R:307-308: lock lifts on a confirmed call; proof is Later"),
    ("B-plan 4", "minor", "no-fit lines R:248/R:252 not cited", "NA", S, "cannot happen in the first build", "7 always-use skills apply every turn"),
    ("B-plan 5", "minor", "in-script allow list not marked mine", "FIXED", P, "an allow list (mine) of the Q6 tools", ""),
    ("B-plan 6", "minor", "preload credit not marked mine", "NA", P, "retired by R:297", "his 'Give them the tool' answer replaces preload credit"),
    ("B-plan 7", "minor", "unmarked author numbers", "FIXED", P, "Numbers in this section", "plus (mine) on timebox, 2 s, backup, Piece 5 yes"),
    ("B-plan 8", "minor", "send-back names the claim: no test", "NA", S, "The reply-end check and its Sonnet checker (Q15)", "reply-end check is Later"),
    ("B-plan 9", "minor", "Piece 0 scope vs MVP", "FIXED", P, "**Non-goals**", "reply-end, Sonnet-checker and with/without items removed from Piece 0"),
    # ---- B-spec
    ("B-spec B1", "blocking", "Q4 out of scope dropped", "FIXED", S, "Out of scope (Q4, R:251)", ""),
    ("B-spec B2", "blocking", "carried approvals not carried", "FIXED", S, "Carried approvals (I:61-64) stay", ""),
    ("B-spec B3", "blocking", "asks with no test row (Q1 tell, Q2, Q12, Q14)", "FIXED", S, "| Map first, then descriptions; pick told", "tell and Q14 are row 1"),
    ("B-spec B4", "blocking", "shortened quote of R:226", "FIXED", S, "There should be no manual invocation", "full sentences; S5 finds no ellipsis"),
    ("B-spec M1", "minor", "'yes to the plan' gate not in his words", "FIXED", S, "plan.md Q1 asks whether Piece 0 may start", ""),
    ("B-spec M2", "minor", "run flags not marked mine", "FIXED", S, "model and effort flags (mine)", ""),
    ("B-spec M3", "minor", "template design not marked mine", "FIXED", P, "starts from (template (mine))", ""),
    ("B-spec M4", "minor", "ladder steps not marked mine", "FIXED", S, "offline tests first is mine", ""),
    ("B-spec M5", "minor", "chosen test details not marked mine", "FIXED", P, "are mine.", ""),
    ("B-spec M6", "minor", "no-retry row cannot fail", "FIXED", S, "the 25-refusal test (mine)", ""),
    ("B-spec M7", "minor", "per-task row missing", "FIXED", S, "| Per-task re-call", ""),
    ("B-spec M8", "minor", "Q10 not cited in his words", "FIXED", S, "Typed /skill counts once the session log shows it", "proof of use is Later"),
    ("B-spec M9", "minor", "Q15 script half untested", "NA", S, "The reply-end check and its Sonnet checker (Q15)", "Later"),
    ("B-spec M10", "minor", "send-back detail untested", "NA", S, "the send-back limit raised", "Later"),
    ("B-spec M11", "minor", "Q13 success check untested", "FIXED", S, "| First slice works end to end", ""),
    ("B-spec M-S7", "minor", "is pv-arichards a work name", "OPEN", S, "- B = J/pv-arichards/battery-harness", "real repo path used by B/AGENTS.md itself; S7 skips it; flagged to Jackson in the return note"),
    # ---- C-plan
    ("C-B1", "blocking", "record can be forged, deleted, edited", "FIXED", S, "**Tamper \"Both\"**", "U9, U10, U12; pre-mortem row"),
    ("C-B2", "blocking", "name forms untested", "FIXED", P, "| U1 | Name forms", ""),
    ("C-B3", "blocking", "not-found/hidden/failed call can lock for ever", "FIXED", P, "A skill cannot be found, is hidden, or its call fails", ""),
    ("C-B4", "blocking", "helpers that are not Battery's", "OPEN", P, "**H3. Helpers that are not Battery's.**", "open question with counts; options carry fixes"),
    ("C-B5", "blocking", "the tell never reaches helpers", "FIXED", P, "| U7 | Helper start", ""),
    ("C-B6", "blocking", "only two scripts get a crash test", "FIXED", P, "recorder and reset cannot block", ""),
    ("C-B7", "blocking", "hand-back/question tools not offered in headless runs", "FIXED", P, "pass test is every tool the run offered", ""),
    ("C-M1", "minor", "how the tell hands the list to the lock", "FIXED", P, "notebook keyed by session and prompt id", ""),
    ("C-M2", "minor", "parallel: sibling retried", "FIXED", P, "| U5 | Two actions at once", ""),
    ("C-M3", "minor", "reply-end limit is finite", "NA", S, "the send-back limit raised", "Later"),
    ("C-M4", "minor", "shared send-back limit not simulated", "NA", P, "the first build adds no reply-end check", "Later; explained in section 5"),
    ("C-M5", "minor", "matcher fallback leaves tools ungated", "FIXED", P, "never a matcher listing only some tools", ""),
    ("C-M6", "minor", "gaps no check can close", "FIXED", P, "Things no check can see", ""),
    ("C-M7", "minor", "cost and time", "FIXED", P, "| U11 | Cost of the first slice", ""),
    ("C-M8", "minor", "U1a may never see a refusal", "FIXED", P, "run (a) with the prompt-time note off, (b) on", ""),
    ("C-M9", "minor", "typed /skill details", "FIXED", P, "| U8 | Typed /skill", ""),
    ("C-M10", "minor", "all checks together", "FIXED", P, "Everything together behaves differently", "Sonnet-checker part is Later"),
    ("C-M11", "minor", "smaller prototype items with no home", "FIXED", P, "Old records, odd characters", "P9, P10, P12, P13, P16, P17 rows"),
    ("C-M12", "minor", "stale docs after install", "FIXED", P, "Saved docs go stale", ""),
    # ---- prototype weaknesses (F/prototype.md)
    ("P1", "weakness", "race, parallel calls", "FIXED", P, "Two actions at once race on the notebook", "U5"),
    ("P2", "weakness", "concurrent appends", "FIXED", P, "one file per call", "U5, 50 writers"),
    ("P3", "weakness", "record tampering", "FIXED", P, "The agent forges, deletes or edits", "U9, U10, U12"),
    ("P4", "weakness", "failed load counted", "FIXED", P, "A failed or mismatched Skill call is counted", ""),
    ("P5", "weakness", "slash path never recorded", "FIXED", P, "A typed /skill is never recorded", "U8"),
    ("P6", "weakness", "name mismatch", "FIXED", P, "Name forms differ", "U1"),
    ("P7", "weakness", "helper required list ill-defined", "FIXED", P, "retired by R:297", "helper calls Skill itself"),
    ("P8", "weakness", "agent_type collisions", "FIXED", P, "retired by R:297", "router reads no helper file"),
    ("P9", "weakness", "start-up check cannot block", "FIXED", P, "The helper-start check cannot block", "U7"),
    ("P10", "weakness", "hand-rolled frontmatter parser", "FIXED", P, "reads only each file's `tools:` line with grep", ""),
    ("P11", "weakness", "credit from file, not from what loaded", "FIXED", P, "retired by R:297", ""),
    ("P12", "weakness", "session start sources, id reuse", "FIXED", P, "| U6 | Session start", ""),
    ("P13", "weakness", "stale records, charset", "FIXED", P, "Old records, odd characters", ""),
    ("P14", "weakness", "allow-list holes, loaded not followed", "FIXED", P, "Allow-list holes", "proof is Later"),
    ("P15", "weakness", "required is global, not per turn", "FIXED", P, "Required list is global, not per turn", "H1"),
    ("P16", "weakness", "hook cwd/HOME, killed process", "FIXED", P, "Check runs in another folder or home", "U3"),
    ("P17", "weakness", "test limits", "FIXED", P, "Tests too narrow", ""),
    # ---- D-plan
    ("D-B1", "blocking", "jargon, false 'explained' claim", "FIXED", S, "## Words", "S9 script enforces: jargon only if in a Words list"),
    ("D-B2", "blocking", "questions break the rules", "FIXED", P, "## 7. Questions for you", "multiple choice, sourced, no defaults (M:28, M:38); asked in chat one at a time"),
    ("D-B3", "blocking", "'prototype not built' false", "FIXED", P, "The prototype passes its own 10 tests", ""),
    ("D-B4", "blocking", "red team and by-script checks not run", "FIXED", P, "## 2. Facts", "fix is the script and red-team file in F/draft2-selfcheck/ (s1_s7_check.py, mutation_tests.py, red-team.md); this row points at the facts section only"),
    ("D-B5", "blocking", "commands not run first", "FIXED", S, "output is in F/draft2-selfcheck/commands-run.txt", ""),
    ("D-B6", "blocking", "'only files under P' false", "FIXED", P, "**Files outside P**", ""),
    ("D-B7", "blocking", "test helpers lack model/effort", "FIXED", P, "name a model (haiku) and an effort (low)", "practice runs: --model sonnet --effort low"),
    ("D-B8", "blocking", "NOT ESTABLISHED could pass", "FIXED", P, "NOT ESTABLISHED never counts as a pass", ""),
    ("D-m1", "minor", "roadmap rows without owners", "FIXED", P, "| Step | What | Owner | Waits on |", ""),
    ("D-m2", "minor", "inputs only in temp; script order", "FIXED", P, "Reads: P/test_spike_hooks.py, P/spike_common.py", ""),
    ("D-m3", "minor", "lock-out found after other runs", "FIXED", P, "Runs in own folders may go side by side after 0.8", ""),
    ("D-m4", "minor", "tests do not name the decision", "FIXED", P, "| Source |", ""),
    ("D-m5", "minor", "plan only to the next decision / split Piece 0", "NA", P, "## 4. Piece 0: the practice test, in full", "the brief requires Piece 0 whole; M1/M2 questions dropped (map path is his R:310)"),
    ("D-m6", "minor", "repeated text", "FIXED", P, "his words in spec.md section 7, R:307", "pointers instead of copies"),
    ("D-m7", "minor", "cites on rule headings", "FIXED", S, "(B/AGENTS.md:75)", "S4 enforces"),
    ("D-m8", "minor", "small task done by me; helper briefs", "FIXED", P, "Each helper's brief repeats", ""),
    # ---- DE-spec
    ("DE B1", "blocking", "by-hand command not run", "FIXED", S, "finds both", ""),
    ("DE B2", "blocking", "commands stated as run were not", "FIXED", S, "Run this session unless marked", ""),
    ("DE B3", "blocking", "Q2 and map-miss rows missing", "FIXED", S, "| Map first, then descriptions", ""),
    ("DE B4", "blocking", "plain words rule broken", "FIXED", S, "## Words", ""),
    ("DE M1", "minor", "docs untracked claim wrong", "FIXED", S, "B/docs/agents is tracked", ""),
    ("DE M2", "minor", "fixtures folder cite wrong", "FIXED", S, "Real today:", "folder names no longer claimed"),
    ("DE M3", "minor", "--max-turns 'works'", "FIXED", P, "not yet shown to stop a run", ""),
    ("DE M4", "minor", "check_named_skills called a hook script", "FIXED", S, "it is not wired as a check", ""),
    ("DE M5", "minor", "one script's behaviour turned into a rule", "FIXED", S, "exit-2 rule (mine)", ""),
    ("DE M6", "minor", "code style thin", "FIXED", S, "One real sample", ""),
    ("DE M7", "minor", "testing strategy lacks framework", "FIXED", S, "Python unittest", ""),
    ("DE M8", "minor", "structure omits wiring and the record", "FIXED", S, "Checks are wired in", ""),
    ("DE M9", "minor", "settings change scope", "FIXED", S, "outside P", ""),
    ("DE M10", "minor", "inside P vs copy-out", "FIXED", P, "**Files outside P**", ""),
    ("DE M11", "minor", "boundaries leave out Battery rules", "FIXED", S, "never water down his request", "no-fit conflict: NA, cannot occur"),
    ("DE M12", "minor", "cites on headings", "FIXED", S, "(B/AGENTS.md:75)", ""),
    ("DE M13", "minor", "no-retry row has no pass/fail", "FIXED", S, "the 25-refusal test (mine)", ""),
    ("DE M14", "minor", "raising the limit inside P", "NA", S, "The reply-end check and its Sonnet checker (Q15)", "Later"),
    ("DE M15", "minor", "names (hyphen, wildcard)", "FIXED", S, "skill_router_<verb>_<object>.py", "skill_map.json is his path R:310"),
    ("DE M16", "minor", "'Piece 6' cite; prototype missing from F list", "FIXED", S, "F = J/checks/2026-11-06-skill-router-facts", ""),
    # ---- F-plan
    ("F B1", "blocking", "charter lacks success criteria and overall rule", "FIXED", P, "**Overall rule**", ""),
    ("F B2", "blocking", "tasks touch far more than 5 files", "FIXED", P, "Files: P/cards/card-u3.json, P/cards/card-u4.json, P/evidence/u3, P/evidence/u4", "each task <= 5 named paths; evidence folders counted by name"),
    ("F B3", "blocking", "judge never tested; exit codes undefined", "FIXED", P, "Exit 0 only when every item asked is PASS", ""),
    ("F B4", "blocking", "acceptance without a command; broken copies unlisted", "FIXED", P, "broken copy caught", ""),
    ("F B5", "blocking", "receipt check cannot tell fail from pass", "FIXED", P, "'^Result: PASS'", ""),
    ("F B6", "blocking", "tasks 0.5 to 0.8 not in full", "FIXED", P, "**0.8 Run U3 and U4", "every run task now lists its cards, runs and pass tests"),
    ("F m1", "minor", "size labels", "FIXED", P, "Size: S, 15 min.", ""),
    ("F m2", "minor", "grep output not saved", "FIXED", P, "(runs after task 0.1 creates it)", "dry-run forms are in commands-run.txt"),
    ("F m3", "minor", "python3 -I hides the script folder", "FIXED", P, "adds its own folder to the path", ""),
    ("F m4", "minor", "side-by-side claims", "FIXED", P, "Runs in own folders may go side by side after 0.8", ""),
    ("F m5", "minor", "horizontal slicing, risk order", "FIXED", P, "Risky items first", ""),
    ("F m6", "minor", "checkpoints sparse", "FIXED", P, "Checkpoint 0-a", "roadmap Checkpoints A, B, C"),
    ("F m7", "minor", "M1/M2 asked before Piece 0", "FIXED", P, "## 7. Questions for you", "only Q1-Q3 asked now"),
    ("F m8", "minor", "Piece 5 'final skill list' unowned", "FIXED", P, "Checkpoint A; U1; H4", "H4 asks it"),
    ("F m9", "minor", "results.md content unchecked", "FIXED", P, "prints 12", ""),
    ("F m10", "minor", "task list target not stated", "FIXED", P, "Tasks live in this file", ""),
    ("F m11", "minor", "'and' in titles, time per task", "FIXED", P, "Size: M, 60 min.", "titles that say 'and' run two items from one card; times per task given"),
    # ---- G-proto
    ("G-1", "blocking", "empty required list allows all", "FIXED", P, "| U12 |", "test first (0.5), code (0.6)"),
    ("G-2", "blocking", "missing agent id treated as main", "FIXED", P, "| U12 |", ""),
    ("G-3", "blocking", "forged notebook line unlocks", "FIXED", P, "| U9 | Session-log confirmation", ""),
    ("G-4", "minor", "failed or mismatched load credited", "FIXED", P, "a failed or mismatched call is not credited", ""),
    ("G-5", "minor", "credit from the helper file", "FIXED", P, "retired by R:297", ""),
    ("G-6", "minor", "killed, missing file, import error allow", "FIXED", P, "missing script, wrong interpreter name, killed process", ""),
    ("G-7", "minor", "wiring error refuses always-allowed tools", "FIXED", P, "a wiring error must not refuse the always-allowed tools", ""),
    ("G-8", "minor", "name matching, corrupt line, parser", "FIXED", P, "one name table for bare, plugin and slash forms", ""),
    # ---- added in draft 2 after the red team, the advisor and new B/AGENTS.md rules (not round-1 findings)
    ("new rule", "added", "B/AGENTS.md:103 rubrix retired vs his Write|Edit gate and 3 reply-end checks", "OPEN", P, "**H7. How are his rubrix checks retired?**", "question H7 with options"),
    ("new rule", "added", "B/AGENTS.md:99 nothing needed lives only in a temporary folder", "FIXED", P, "**P is scratch**", ""),
    ("red team", "added", "old log rows from before a reset must not count", "FIXED", P, "a skill call logged before the reset no longer counts", ""),
    ("red team", "added", "stuck chat: way out", "OPEN", P, "the way out if it still sticks is OPEN: H8", ""),
    ("red team", "added", "look-alike skill and read-only file flag", "OPEN", P, "**H9. My other picks", "moved out of his decisions into question H9"),
    ("brief", "added", "ConfigChange does not undo the file on disk", "FIXED", S, "ConfigChange check only stops a settings edit", ""),
    ("brief", "added", "killed process for the prompt-time check", "FIXED", P, "missing script, killed process, 2 controls", ""),
]


def lines_of(name):
    return open(OUT + name, encoding="utf-8").read().split("\n")


def main():
    docs = {S: lines_of(S), P: lines_of(P)}
    bad, out = 0, []
    counts = {"FIXED": 0, "NA": 0, "OPEN": 0}
    out.append("# Round-1 findings and where draft 2 fixes each (built by build_findings_map.py)\n")
    out.append("Sources: the nine receipts J/checks/2026-11-06-skill-router-review-r1-*.md and F/prototype.md. FIXED = the anchor text is at the line shown. NA = not applicable, with the reason. OPEN = listed as an open question with a fix.\n")
    out.append("| Finding | Severity | What | Status | Where (file:line) | Note |")
    out.append("|---|---|---|---|---|---|")
    for fid, sev, what, status, f, anchor, note in ROWS:
        hit = next((i + 1 for i, ln in enumerate(docs[f]) if anchor in ln), None)
        if hit is None:
            print("ANCHOR MISSING:", fid, f, repr(anchor))
            bad += 1
            where = "MISSING"
        else:
            where = "%s:%d" % (f.replace(".md", ""), hit)
        counts[status] += 1
        out.append("| %s | %s | %s | %s | %s | %s |" % (fid, sev, what, status, where, note))
    out.append("")
    out.append("Totals: %d rows; FIXED %d, NA %d, OPEN %d." % (len(ROWS), counts["FIXED"], counts["NA"], counts["OPEN"]))
    open(HERE + "/findings-map.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("rows", len(ROWS), counts, "missing anchors", bad)
    return 1 if bad else 0


sys.exit(main())
