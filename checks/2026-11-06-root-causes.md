# Root causes: the six issues and the three charges (2026-11-06)

Status: UNCHECKED. Revision 2. Revision 1 failed its independent check (J/checks/2026-11-06-root-causes-check.md: 3 blocking, 5 major, 7 minor); every finding is fixed below, but no separate agent has re-read revision 2, so it needs a new receipt (jackson-richards/CLAUDE.md: no receipt means UNCHECKED).
Timing of facts: rubrix hooks and rubrix pointers in the global CLAUDE.md are described "as of before the removal". Since revision 1 Jackson approved their removal; I re-read both this turn: ~/.claude/settings.json now holds 7 hooks (6 notifier or tap, 1 Battery: check_commands_run.py) and ~/.claude/CLAUDE.md has 0 lines mentioning rubrix ˢʳᶜ. AGENTS.md lines 89-103 were added by the orchestrator at about 02:25 (coordinator's message), not by the other session.
Labels: ˢʳᶜ = opened or run by me this session. ⁱⁿᶠ = my reading or proposal. Nothing was changed on disk except this file and one scratch output file in the session scratchpad (test output, /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/6a295511-9676-48bc-b11f-ba98021582dc/scratchpad/cm.txt). I ran `python3 -I tools/test_check_merge.py` in B; B/tools/__pycache__/check_merge.cpython-314.pyc is dated 01:01:31, before my run, so it was not rewritten by it ˢʳᶜ. No git writes, no settings changes.

Paths used below:
- B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness
- J = /Users/andre.richardson/Documents/jackson-richards
- R = /Users/andre.richardson/.claude/plans/battery-skill-suite.md (the record; 318 lines at the last check, 317 when I first read it)
- F = J/checks/2026-11-06-skill-router-facts
- D = J/hooks-build/research/source (saved Anthropic pages)
- M = /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory
- T1 = session 6a295511 transcript, T2 = session b13933bd transcript, both in /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/ (line numbers are 1-based)

## The short answer

Four shared roots sit under all six issues and the three charges. Ranked by how many issues each explains:

1. **Rules are written down but almost nothing makes anyone follow them.** Of 24 rules in AGENTS.md, one has an automatic Stop check (:79, check_commands_run.py) and at least 2 have a script check (that one, and :103 "one file per review", enforced inside the train by bat_train.py:103-111, not by a hook). Two more have scripts you run by hand (:75, :71 item 1). Anthropic says a rule that lives only as text is the one that gets skipped. (Issues 1, 3, 4, 5; charge 1.)
2. **There is no single place every agent reads, and what is read contradicts itself.** Three rule files that never load together, a memory folder that reaches a helper at most as index lines, and old rubrix text (before the removal) and "gate only flags" text still live. (Issues 3, 4; charges 2, 3.)
3. **One shared folder, no owner per file, no stop-state rule.** Two sessions edit one uncommitted folder; an interrupted test cycle left red tests in the live suite. (Issues 2, 4, 6.)
4. **Open decisions and unproven facts have no list.** So "Questions for you" can say "No questions" while decisions are queued, and facts only a live run can prove have no rule for how to be planned. (Issues 3, 5.)

One fix each is at the bottom (section "Shared roots, ranked, one fix each").

---

## Checks you asked for, (a) to (e)

### (a) Conflicting rules

Rule file lines are in B/AGENTS.md (115 lines now) ˢʳᶜ. Result: 8 contradictions or gaps (a1-a8), plus 4 other defects that are not contradictions (o1-o4). Revision 1 called all 12 "conflicts"; the check found that wrong.

| # | Rule A | Rule B | Effect |
|---|---|---|---|
| a1 | AGENTS.md:87 "Write each as a real question, with short answer choices and a suggested default" | AGENTS.md:63 "Your own picks are never his decisions"; M/no-guesses-ever.md ("I don't ever want your guesses"); R:229 "Stop guessing."; R:246 "Nothing better be INF"; F/draft-brief.md:59 "no 'Recommended' labels" | A "suggested default" is a pick. The rule that formats questions tells the agent to make the thing the other rules forbid. M/never-the-client.md also says "Defaults in a question are suggestions he can overrule", the opposite of M/no-guesses-ever.md. ˢʳᶜ |
| a2 | AGENTS.md:39 "one question per message" | AGENTS.md:87 "Put every question there" (one section, plural); M/questions-multiple-choice.md (question box, one per message) | Two channels for a question (text section, question box) and two counts (one, many). The agent can satisfy every line by queueing and writing "No questions". ˢʳᶜ |
| a3 | M/interview-format.md body: every question gets a hypothesis, a confidence and a recommendation. `~/.claude/output-styles/jackson-voice.md:14,17`: "State your own view first, before engaging with mine." / "Give confidence (low/medium/high) and what would change your mind." | The same memory file's later override line, M/no-guesses-ever.md, and the MEMORY.md:13 index line ("sourced facts only; no guesses or picks") | The index line that loads is already clean; the file body is stale. The voice file (the active outputStyle in ~/.claude/settings.json) still asks for a view and a confidence level on every answer, against the no-guess rules. ˢʳᶜ |
| a4 | M/grill-options-pros-cons-fixes.md (every option carries pros, cons, a fix per con) | AGENTS.md:87 "short answer choices"; R:305 "explain in less words"; R:289 "non tech lang only" | Option depth is demanded long in one place and short in two. ˢʳᶜ |
| a5 | M/anthropic-is-tie-breaker.md description frontmatter: "don't ask Jackson to pick". Also the MEMORY.md index wording as loaded at the start of sessions begun before 01:54: "follow Anthropic and say so; ask only when Anthropic is silent" (that is the wording in my own start-up context) | AGENTS.md:95 "put each such case to Jackson for approval, quoting both" | Two opposite instructions about whether to ask. On disk, MEMORY.md:34 (file dated 01:54) now agrees with AGENTS.md:95, so the index line is fixed for sessions started after 01:54. The description frontmatter in the memory file is still stale. ˢʳᶜ |
| a6 | J/CLAUDE.md:14 "Fail closed ... Never pass it, warn only, or just observe." | AGENTS.md:75 and R:133, R:264-265: the one exception is a skill that cannot be found (tell him, do not block) | Only AGENTS.md carries the exception. The project file does not. ˢʳᶜ |
| a7 | R:261 and R:264-265 (Q5 ruled: refuse tool calls, everything fails closed, one exception) | B/docs/specs/2026-11-03-skill-map-research/prep/rulings.md:198 ("Current ruling: the skill gate flags and does not block"; file last changed 2026-11-04 03:22); B/docs/adr/0003-watcher-blocks-helpers-live.md:6 ("The skill gate still only flags"); ~/.claude/plans/velvet-nibbling-dragonfly.md:166 (the words "Gate only flags" sit near the end of that long line; I checked by character search this turn) | The record says "Replaces 'Gate only flags'", but three other files still say it. rulings.md is the "answered-rulings sheet" the plan-prep catch (R:89, R:309) tells drafters to use. It also holds none of Q1-Q15 (grep for "Hybrid" returns 0; "Never let it through" and "Practice folder" were searched and not found). ˢʳᶜ |
| a8 | AGENTS.md:67 "red-team your own draft with a challenge skill (for example jx-logic-red-teaming-ideas)" | His yes before anything goes to the outside reasoning service (R:105 asks "May the red-team skill send the station-map plan, with no work data, to the outside service?"; R:316 says earlier sends "each had his yes" and this drafter sent without asking) | The consent rule is in no rule file. R:316 says so itself: "the consent rule is not written in Battery". ˢʳᶜ |

Other defects, not contradictions:

| # | What | Evidence | Why it matters |
|---|---|---|---|
| o1 | Tension: AGENTS.md:71 asks the handoff to hold "every stop Jackson gave" and also "pointers by path to specs, plans and decisions instead of copies" | Receipt N1 (J/checks/2026-11-06-handover-0139-check.md:30) failed the handover for 13 missing stops; its own fix allows "one line per stop with the R line and a pointer". So the two lines can both be met, but only by a rule that says how, and none does. | The stops list was built by hand and was incomplete. ˢʳᶜ |
| o2 | Tension, my reading ⁱⁿᶠ: AGENTS.md:71 criterion (5) "nothing waits on him but his approval" against AGENTS.md:39 (one question per message) and plan 6a/6b "held" questions | none beyond the rule text | If questions must come one at a time and none may wait, the criterion cannot go green while more than one decision is open. |
| o3 | Stale pointers, as of before the removal: global ~/.claude/CLAUDE.md had 11 lines mentioning rubrix (lines 11-14, 22, 25, 30, 39-42 by my count of the revision-1 text) while AGENTS.md:115 says "Rubrix is retired"; the global file's own line 6 says "Closer repo/file instructions beat this file", but AGENTS.md only loads late (see c) | Re-read now: 0 rubrix lines ˢʳᶜ | Removed since revision 1, with Jackson's approval. Kept here as the reason the same ruling had to be given again. |
| o4 | Size: global line 42 (as it read) "Keep canon files lean ... <500 lines, ≤15 rules" against AGENTS.md at 115 lines, 3,055 words, 28 headings of which 24 are rules (`grep -c '^### '` = 28; 4 sit under "Agent skills") | Anthropic target "under 200 lines" (D/memory.md:88) | The lean rule is broken by the file Jackson is told to rely on. ˢʳᶜ |

### (b) Are the must-always-hold rules text-only?

Mostly yes. One rule has an automatic Stop check; a few more have script checks that are not hooks.

- Hooks in ~/.claude/settings.json, as of before the removal ˢʳᶜ (read with python3): 11 hooks = 4 rubrix (speak-style-gate.sh, speak-style-len-backstop.sh, stop-verify.sh on Stop; gauntlet-gate.sh on Write|Edit), 6 notifier or tap hooks, and ONE Battery check: `check_commands_run.py` on Stop. After the removal (re-read this turn): 7 hooks = 6 notifier or tap + that one Battery check. The Battery check enforces only the "run commands you show him" part of AGENTS.md:79.
- Script checks that are not hooks ˢʳᶜ: B/tools/bat_train.py:18-20 and :103-111 block a review whose result holds more than one file and record "sent to Jackson: review one file per run" (AGENTS.md:103), inside the train only; M/small-partitions-always.md says the same ("enforced by the train's own check"). B/tools/check_named_skills.py (run by hand, AGENTS.md:75) and B/tools/harvest_his_words.py (AGENTS.md:71 item 1) are checks for other rules. So at least 2 of 24 rules have a script check (:79 as a Stop hook, :103 inside the train); revision 1 said 1 and listed :101 (one file per review) as unchecked, which was wrong.
- permissions: the file has no `deny` and no `ask` keys (same effect as empty lists), 61 `allow` lines, including `Bash(git stash *)` ˢʳᶜ. AGENTS.md:55 lists `stash` among the git writes that wait for his yes. The rule and the settings disagree, and the settings win.
- No check found for: the "Questions for you" section (AGENTS.md:85-87), plain words (:29), helper model and effort (:49), "(mine)" marks (:61), exact quotes (:65), no rubrix (:113, hooks removed since), workspace-only storage (:97), pre-draft prep (:57). Basis ˢʳᶜ: the settings.json hooks, and B/tools (bat_train.py, check_commands_run.py, check_named_skills.py opened; check_merge.py, copilot_check.py, harvest_his_words.py, train_ledger.py, train_watcher.py not read line by line, so a check hiding there is not excluded ⁱⁿᶠ).
- Anthropic: "Claude treats them as context, not enforced configuration" (D/memory.md:24); "If something has to happen every time, make it a hook, a deny rule, or a managed setting. CLAUDE.md is for guidelines, and Claude is allowed to decide a guideline doesn't apply." (D/best-practices.md:294); "Either the file has grown long enough that the line gets lost, or the line is a rule that can't have exceptions, in which case it belongs in a hook" (D/best-practices.md:172); contradicting instructions: "Claude may pick one arbitrarily" (D/memory.md:90); "Longer files ... reduce adherence" (D/memory.md:88). ˢʳᶜ
- This diagnosis is not new: R:233-237 (2026-11-05) quotes best-practices.md:172 and says "A text rule, loaded every turn, skipped anyway" (R:88). The fix then ("every finding goes into this record under 'Findings and steps'") has no such heading in R (`grep` finds only the sentence that promises it, R:237). ˢʳᶜ

### (c) Do the rules live where every agent loads them?

No.
- Session folder is J (the memory folder name and T1/T2 are keyed to J). J/CLAUDE.md loads. B/AGENTS.md is reached through B/CLAUDE.md (`@AGENTS.md`), which loads only when Claude reads a file inside B (D/memory.md:146 "loads each one once Claude reads, writes, or edits another file in that subdirectory"). J/CLAUDE.md names no Battery rule file; its only pointer is HANDOFF.md, a 2026-09-24 file about an older session (J/CLAUDE.md:3). ˢʳᶜ
- The reverse is set up to fail too: B/.claude/settings.local.json is `{"claudeMdExcludes": ["/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md"]}` ˢʳᶜ. For a session started inside Battery that switches the project file off (D/memory.md:331-348). I did not test it. Observed in this run (started under J with B as working folder): J/CLAUDE.md and the global file (with its rubrix pointers, before the removal) were in my start-up context; B/CLAUDE.md and AGENTS.md reached me only after I read B/AGENTS.md. ˢʳᶜ
- Memory: 39 files, 32 typed as feedback (rules) ˢʳᶜ. The Anthropic page says the main conversation's auto memory "isn't loaded" in a helper (D/sub-agents.md:1115), but this helper's start-up context did contain MEMORY.md (the index lines, not the file bodies). So the page and the observed behaviour disagree ˢʳᶜ; what reaches a helper is at most the index lines, and one index line was stale in sessions started before 01:54 (a5). Both live sessions share one memory folder (same project key) and one MEMORY.md. Rules found in memory and in none of AGENTS.md, J/CLAUDE.md, or the global file (grep, this session): "answers only in multiple choice" (M/questions-multiple-choice.md; R:246; `grep -c -i 'multiple choice\|multiple-choice'` = 0 in all three; AGENTS.md:87 says "short answer choices", which is not the same rule), "MVP first and always" (M/mvp-first-always.md; `grep -c -i mvp` = 0 in all three). ˢʳᶜ
- The record R, the harness tracker, and the handoff templates live under ~/.claude/plans/ — a home folder. AGENTS.md:99 (written 11-06) says nothing lives there. R is the thing that rule would move. ˢʳᶜ
- Hooks live in ~/.claude/settings.json (home folder); the notebook of what they do is not in the workspace. ˢʳᶜ

### (d) The "No questions" contradiction

The reply (T1 line 2380, 2026-11-06T07:19:48Z) listed under issue 3 "Three decisions are waiting on you, coming one at a time", then ended: "## Questions for you / No questions in this message. Issue 3's three decisions come next, one at a time." ˢʳᶜ
The same reply shape appears at T1 lines 2085 ("No questions yet") and 2360 ("No questions now. Still open, coming one at a time") and in the other session: T2 line 5196 ("No questions. Say 'go'..."), line 5747 ("No questions. To finish this run: say 'drop C3, rerun Copilot'..."), line 7461 ("No questions now. The '(mine)' list comes to you after..."). ˢʳᶜ So it is a habit across both sessions, not one slip.

Which text produced it ⁱⁿᶠ (reading of the rules; the reply itself is what is sourced):
1. AGENTS.md:39 says ask "one question per message". The agent turned that into a queue: "coming one at a time".
2. AGENTS.md:87 says "If there are no questions, write 'No questions.'" The section is defined by questions asked in this message. A decision still queued is not yet a question, so "No questions" was literally true to the rule.
3. Nothing ties the section to a list of open items. AGENTS.md:87 "Do not treat an unanswered question as a yes" only covers questions already asked. The plan's own "held questions" (R:292; plan section 6b) taught the same split: a held question is not a question.
4. The rule line carries no dated Jackson quote (the rules at AGENTS.md:89-115 each carry one; so do most from :33 to :79, but :21-31 and :85-87 do not). Its closest source in his words is a pasted rule list, `his-words-all.md` lines 4703 and 4726 in the Squire folder, which says "End every message with a 'Questions for you' section". His new message (R:313, T1 line 2387, 07:23:35Z) shows his meaning: that section is where he finds what waits on him.

Root: the section is defined by what the agent asks now, not by what is open. Fix: section "Fix for 3" below.

### (e) Was the plan process followed before draft 1?

Times are file times from `ls -lT` and `ls` ˢʳᶜ.

| Required by AGENTS.md:59 / :67 | What the evidence shows |
|---|---|
| Review checklist written before draft 1 | Named in the brief at 00:44 (F/draft-brief.md:11), but its content before draft 1 is not proven: the file's time is 01:06:23, after draft 1 (about 00:58) and after the nine reviews, and the round-1 reviewers read 71 lines (D-plan:3) while it has 72 now. Its "script checks" S1-S7 (B/docs/specs/2026-11-06-skill-router/review-checklist.md:10-18) were instructions in words. No script existed. A script (F/draft2-selfcheck/s1_s7_check.py) appeared at 02:27, after draft 1 failed; its draft-1 output is a FAIL (F/draft2-selfcheck/draft1-selfcheck-output.txt). |
| Run every command the plan names, keep the output | No. Receipts D-B5 (D-plan:33; it cites draft 1 plan.md:109), A-plan B4, A-spec B1 and B2, DE-spec B1 and B2 = 6 blocking items. The brief itself says "Before returning: run S1-S7 ... yourself" (F/draft-brief.md:61), which moves the check to after drafting, the opposite of "before the first draft". |
| Check every fact it states | No. 6 false statements (A-plan B1, B2, B3; A-spec B3; D-B3; D-B6). Example: draft 1 said the prototype "is not built yet" (draft 1 plan.md:81, quoted in D-plan D-B3; plan.md on disk is now draft 2) while F/prototype.md (00:46) said it was. Brief 00:44 (ls), prototype 00:45-00:46 (ls), plan about 00:58 (time taken from receipt D-plan D-B3; plan.md now carries draft 2, dated 02:28): the draft was written about 13 minutes after the brief (00:44:55 to 00:58:09), and the prototype was finished during that time. |
| Author builds and attacks a prototype first | Built (F/prototype.md, 10 tests, 17 weaknesses listed by the author). Not carried into the plan (C-plan table, J/checks/2026-11-06-skill-router-review-r1-C-plan.md:72-91: 8 of 17 not covered, 6 partly, 3 covered, so 14 of 17 not fully covered). The attack was then done by round-1 reviewer G (3 blocking). |
| Red-team your own draft first | No. D-B4 quotes draft 1 plan.md:81: "Red team of this draft. Not run in this draft." |
| Answered-rulings sheet | The sheet is B/docs/specs/2026-11-03-skill-map-research/prep/rulings.md, last changed 11-04, no router answers, and contradicts Q5 (see a7). The brief handed the drafter only R lines 228-end (F/draft-brief.md:10); the approvals at R:43-74, R:91, R:97, R:107 were not handed over. 8 blocking items are "answer in the record not carried" (B-plan 1-3, B-spec 1-4, DE-spec B3). |
| Plain words (AGENTS.md:29-31) | No. D-B1, D-B2, DE-B4 = 3 blocking; D-plan:11 lists a long run of unexplained terms (the receipt gives no count; I did not count them ⁱⁿᶠ). |
| Helpers name model and effort | No for the helpers the tests start (D-B7). |
| Plan only up to the next decision | Not met: 12 questions in 6a and 7 held in 6b, of which 3 needed no live facts (B-plan blocking 1). |

Missing: no record in F that `jx-prompt-refining` was run on the 9 KB brief (`ls F` shows no output of it). R:106 said the same skipped step caused an earlier failure. ˢʳᶜ (absence from `ls`)

---

## Issue 1. Spec and plan draft 1 failed review with 42 blocking items

**Symptom.** 9 receipts: A-plan 4, A-spec 3, B-plan 3, B-spec 4, C-plan 7, D-plan 8, DE-spec 4, F-plan 6, G-proto 3 = 42 (J/checks/2026-11-06-skill-router-review-r1-*.md; R:295). ˢʳᶜ

**What the 42 are** (my grouping of the receipt headings ⁱⁿᶠ):
- 12: claims not run or false (A-plan B1-B4, A-spec B1-B3, DE B1-B2, D-B3, D-B5, D-B6).
- 8: his answers in the record not carried or not tested (B-plan 1-3, B-spec 1-4, DE-spec B3).
- 6: Battery rules already written but not followed (D-B1, D-B2, D-B4, D-B7, D-B8, DE-spec B4).
- 10: behaviour the prototype or a pre-mortem would have shown (C-plan B1-B7, G-proto 1-3).
- 6: plan shape (F-plan B1-B6).
- So 26 of 42 are a written rule or a written answer being skipped; the rest are design gaps.

**Root.** The things that should have run before drafting are prose duties, so the draft was written first and the audit came after. Specifically:
- AGENTS.md:59 is one paragraph holding about 15 duties; no list the agent ticks, no script that refuses to start drafting.
- The checklist's "script checks" were words, not scripts (B/docs/specs/2026-11-06-skill-router/review-checklist.md:10-18).
- The drafter was told to check itself after writing (F/draft-brief.md:61).
- The same diagnosis was made on 2026-11-04: "defects enter while writing because nothing checks at writing time" and the fix "write the check first" (R:105; defect tally B/docs/specs/2026-11-03-skill-map-research/prep/defect-tally.md:66-78: 17 of 45 blocking items were steps with no owner, 11 claims without a source). The fix was done by hand, not as code, so it did not carry over. ˢʳᶜ

**Fix that removes the cause.** Make the pre-draft checks a script that must exit 0 before any drafter or reviewer starts (D/best-practices.md:294, :296, :307: use a command hook for "almost isn't good enough"). It already exists in draft form: F/draft2-selfcheck/s1_s7_check.py. R:316 records it as FAIL on draft 1 and PASS on draft 2, with 15 of 15 planted faults caught; no independent receipt for that claim yet (`ls J/checks` shows none). Next steps ⁱⁿᶠ: (1) separate checker verifies the script; (2) move it to B/tools with its tests; (3) generate the hand-over sheet of carried answers by script from R (so a drafter cannot miss R:43-74, 91, 97, 107); (4) refuse a reviewer start until the script passes. Needs his yes where it touches settings.

---

## Issue 2. Another live session edits Battery files at the same time, both uncommitted

**Symptom.** Two sessions active together in the same folder: T1 (6a295511, last write 02:28) and T2 (b13933bd, last write 02:27) ˢʳᶜ. In the last 45 minutes files changed in B/tools (train_watcher.py, bat_train.py, copilot_check.py, harvest_his_words.py, train_ledger.py and their tests) which are not part of the router work (`find -mmin -45`). B/AGENTS.md also changed at 02:25, but that was the orchestrator adding lines 89-103 (coordinator's message), so it is not evidence of the other session. `git status --short` in B: 3 modified, 36 untracked, nothing committed ˢʳᶜ. Receipts: handover-0128-check F4, handover-0139-check N1-N2 name the other session and its files.

**Root.**
- One checkout, no owner per file, no lock. The only guard is a sentence in the record: "The harness tracker ... belongs to the other session; this session does not edit it" (R:4), covering one file.
- AGENTS.md:55 (git writes wait for his yes) is his rule and is right. Its side effect is that no one can checkpoint, so every session's work stays loose in the same folder.
- AGENTS.md:71 criterion (9) covers helpers still editing. It does not cover another session. ˢʳᶜ
- Anthropic's advice for parallel work: "give each its own checkout so the edits can't collide" (D/best-practices.md:584). ˢʳᶜ
- Both sessions also write one shared memory folder and index (T2 wrote `small-partitions-always`, `inf-to-src-rule-pending`; `anthropic-is-tie-breaker` was modified at 06:26Z while T1 was active, but that file's `originSessionId` is 5793485b, so which session made the edit is not established; all in M). ˢʳᶜ
- HarnessKit writes session-log files into B every few minutes (`.harnesskit/session-logs/2026-11-06-02*.json`), which adds noise to "uncommitted". ˢʳᶜ

**Fix.** One working checkout per session (Anthropic, D/best-practices.md:584). This needs a `git worktree` command, which AGENTS.md:55 lists, so it needs his yes and counts as "Anthropic advises a different way" (AGENTS.md:95), so put it to him quoting both. Cheaper stop-gap ⁱⁿᶠ: a one-line "who is editing what" list in the workspace, plus a before-edit hook that tells the agent when another session touched that file in the last hour.

---

## Issue 3. Decisions waiting on him while the reply said "No questions"

**Symptom, evidence, and which rule text was followed:** section (d) above (T1 line 2380; AGENTS.md:39, :87).

**Root.** "Questions for you" is defined by what is asked in this message, not by what is open. With one-at-a-time asking (AGENTS.md:39) plus "held" questions (R:292), every open decision can be queued, so the honest line under that rule is "No questions".

**Fix** ⁱⁿᶠ (a rule change is his call; I propose, he decides): one list of open decisions and unproven facts in the workspace (name it in the docs index; see issue 5). Rule: "Questions for you" shows every open decision on that list, asked now or queued. "No questions." is allowed only when the list holds none. The ask itself stays one at a time through the question box (M/questions-multiple-choice.md; R:246). Check it with a Stop hook that compares the reply's last section against the list (the same shape as the existing check_commands_run.py, which already reads `last_assistant_message`). Also remove "and a suggested default" from AGENTS.md:87 (conflict a1); that line has no dated Jackson quote, so its source is unestablished.

---

## Issue 4. Not ready to hand off: 8 of 10 criteria open

**Symptom.** Receipt J/checks/2026-11-06-handover-0139-check.md:41-55: OPEN 1, 2, 3, 4, 5, 6, 7, 9; HOLD 8, 10 ˢʳᶜ.

**Root, per criterion** (criteria are AGENTS.md:71):
| # | Why open | Root |
|---|---|---|
| 1 words file | harvest lacks his two newest messages; "Your newest rule hadn't been saved to the session logs yet" (T1 line 2085 area); the script reads logs, the logs lag | the record (R:301, R:303) holds them the same turn; the check reads the wrong place first ⁱⁿᶠ |
| 2, 4 plan, fresh review | draft 1 failed | issue 1 |
| 3 checks zero problems | 18 failing parked tests | issue 6 |
| 5 nothing waits | 8 open questions | issue 3 and o2 |
| 6 fresh agent can resume | the "every stop" list was hand-built from a 317-line record (as it stood then; N1: 13 stops missing) | tension o1: list vs pointer, with no rule saying how; no script builds the list |
| 7 rules in files all sessions read | the Anthropic rule was in memory only | section (c); AGENTS.md:99 |
| 9 no helper editing | another session editing | issue 2 |

So 6 of the 8 open criteria are the other issues showing up again; the end-of-session audit measures states the session does not control. Criteria 1 and 6 are the two with causes of their own.

**Fix.** Fix upstream (issues 1, 2, 3, 6; section c). For 6, generate the stops list by script from the record or from his-words-all.md instead of by hand, and make criterion (6) check "list length equals script count". For 1, compare the harvest against the record and report the gap as a number. Both are proposals ⁱⁿᶠ.

---

## Issue 5. Facts only a live run can prove were still unproven at planning time

**Symptom.** "Three things only a real practice run can prove" (T1 line 2380): how add-on skill names arrive; whether the helper hand-back tool exists outside auto mode; whether a skill's own checks survive compaction. Also A-plan B2 (plugin-prefixed names never observed), C-plan B2 and B7 (pass tests that cannot be seen under the run form used). ˢʳᶜ

**Root.** Part of this is correct by design: his answer R:293 is "Practice folder first", so Piece 0 is the live test. The defect is what the rules say about such facts:
- AGENTS.md:59 says check every fact and run every command before draft 1. A fact that needs the gate itself running cannot meet that.
- The rules give no third category beside "proven" and "decision": "a step that depends on an unanswered decision stays one line" covers decisions only. So the drafter wrote "NOT ESTABLISHED" as an accepted result (D-B8), then described commands that did not exist yet as run (D-B5).
- Facts the author could have shown offline were not: names with plugin prefixes (A-plan B2) and failed-call recording (G-4) are in F/prototype.md weaknesses 4 and 6 but not in the plan. ˢʳᶜ

**Fix** ⁱⁿᶠ: add one rule: "A fact that only a live run can prove goes on the open list with the exact run that would prove it; the plan covers that run first and everything after it stays one line; 'NOT ESTABLISHED' never counts as a pass." Make the check script (issue 1 fix) refuse a plan whose unproven fact has no run attached.

---

## Issue 6. 18 failing parked tests in check_merge

**Symptom.** `python3 -I tools/test_check_merge.py` run this turn ˢʳᶜ: "Ran 294 tests in 32.080s / FAILED (failures=18)", exit 1. Failing names include test_d50_..., test_d53_..., test_r1_23_..., test_r1_49_... (two), test_r1_65_..., test_r1_71_..., test_a_base_that_is_a_list_or_dict_...

**Evidence for the chain** ˢʳᶜ:
- R:209 "RULES FROZEN"; then hardening, a 164-mutation review, an audit with 72 findings, 8 failing tests added, 14 loosened, "Five decision contradictions ruled as D49-D53 (mine, default readings)" (R:210-215).
- R:216 "Audit fix RED: 294 tests, 18 failing subtests across D50, D53, R1-23, R1-49, R1-65, R1-71, D31".
- R:217 his order: "No, stop immediately." The GREEN helper was stopped. R:218-220: "justify what reason could you ever need to take that long for something this simple?"; "So you completely just ignored the two guides I gave you ..."; "Finish this now."
- R:220 / R:224: "check frozen as is (276 of 294 pass; the 18 failing hardening tests are parked, not fixed)". R:242 keeps it as task 3, "Parked".
- The tests test_d50 and test_d53 trace to D50 and D53, which R:215 labels "(mine)". AGENTS.md:47 requires a test to trace to something he asked or to be labelled as mine, and :63 says a "(mine)" decision is a placeholder to cut and put to him.

**Root.**
1. No stop-state rule: a test cycle was interrupted after RED (tests written) and before GREEN, so red tests sit in the live suite.
2. No owner or decision for the parked item; "parked" lasts until someone asks. It blocks hand-off criterion (3) "zero problems" forever.
3. The work went past what he asked: guides he gave (R:206) were ignored, the check grew from the signed-off scope (R:222-224 his 8 answers, run 2 passed R1-R10) into hardening his words never requested. Of the 18 failures printed, 10 are tests named for D50 and D53 (5 each), the two picks R:215 labels (mine); 3 sit in another test class (EditsFilePath...) whose origin I did not trace ⁱⁿᶠ. The "past what he asked" reading is mine ⁱⁿᶠ; R:206-219 are his words.

**Fix** ⁱⁿᶠ, one question for him with sourced options: (1) cut back to the 276 passing tests that match what he signed off (R:222-224) and delete the audit-added tests and D49-D53, or (2) finish the 18 as 18 one-test pieces (AGENTS.md:103), each its own file change. Standing rule to add: a red test never stays in the live suite; a parked test goes to a pending file outside the run with a one-line ledger entry and an open-list item for the decision.

---

## The three charges

### Charge 1. Rules treated as options

- At T1 line 2380 the agent listed "Whether your Anthropic rule goes into Battery's rules file" as a decision waiting on him, though he had said "going forward ... follow its advice" (R:301). His reply: "if I'm giving you a change to your rule, that means it goes into effect for you and every agent" (R:313). ˢʳᶜ
- Cause: until R:314 no rule said that a stated rule is binding and must be written the same turn. Rules were read as "ask first" items, and AGENTS.md has many ("ask Jackson ... wait for his yes") that make asking the safe default. Combined with section (b): prose rules can be skipped; Anthropic says so (D/memory.md:24). Root 1.
- Fix: root 1's fix. The new rule "A rule is a requirement" (AGENTS.md:89-91) is itself prose; it only becomes real when a check runs. ⁱⁿᶠ

### Charge 2. Rules kept in private memory instead of the shared workspace

- Before his charge (07:23:35Z, T1 line 2387), rule text went to memory: M/anthropic-is-tie-breaker.md (01:26 local), M/inf-to-src-rule-pending.md (01:54, session T2), M/small-partitions-always.md. T1 knew: "Right now it lives only in my memory, so other sessions don't see it" (T1 line 2380). ˢʳᶜ
- Cause: memory is the tool's default place for "remember this" and loads every session (D/memory.md:31), so it feels shared; per the Anthropic page a helper does not get it (D/sub-agents.md:1115), though this helper saw the index lines, and it is keyed to one folder. Nothing in B said where a new rule goes until AGENTS.md:99 (R:314). The record and tracker are also in ~/.claude/plans (section c).
- Fix: make AGENTS.md the only home. Memory files become a pointer line each, then are retired once the rule is in AGENTS.md. Move R into the workspace and leave a pointer behind (needs his yes: file move and a path change in many receipts). Run `/doctor prompt-audit` (D/memory.md:94) to list stale or conflicting lines. ⁱⁿᶠ

### Charge 3. Repeated relitigating (rubrix deprecated and others)

- Rubrix has been ruled on four separate dates in the evidence: 2026-10-08 ("rubrix needs to be disabled and scraped for parts later", quoted at AGENTS.md:115), 2026-10-22 (M/rubrix-deprecated-for-battery.md), 2026-11-03 ("we're not utilizing rubrix going forward", R:33; rulings.md R12 at lines 63-66 restates it), 2026-11-06 (R:313). ˢʳᶜ
- Why it kept coming back:
  1. Before the removal, the loaded text still pointed to it: global ~/.claude/CLAUDE.md (11 lines) and four live hooks in ~/.claude/settings.json (R:317 records stop-verify.sh blocking a reply for the word it bans and telling the agent to use rubrix vocabulary; stop-verify.sh:28 names "canonical Rubrix vocabulary"). Both are gone now, with his approval (re-read this turn). An unused `rubrix-voice.md` style file also sits in ~/.claude/output-styles/ (the active style is Jackson Voice).
  2. The memory note itself invites a new decision: "migrate-or-retire each rubrix piece ... decided with Jackson" (M/rubrix-deprecated-for-battery.md; MEMORY.md index). T1 line 2380 then queued "whether the router replaces or sits beside your old rubrix file gate" as a question for him.
  3. "Gate only flags" is another case: three files still say it (a7). Q3 (testing) was asked even though two rule files answered it; he said "I've answered this question more than once" (R:250). Defect tally B: 2 of 45 blocking items were already-answered questions (defect-tally.md:68-76), plus the "carried answers dropped" group in issue 1 (8 of 42).
  4. The record is a 317-line (318 now), 100 KB file nobody re-reads before acting (R:235 says so).
- Fix: remove the cause (what still points at rubrix) rather than ask again: (1) and (2), the rubrix lines in global CLAUDE.md and the four hooks, are done since revision 1 (his approval); what is left is the memory note rewritten to "retired" with no "decide", and (4) before any question, a script that searches the record and the rulings sheet for his answer (AGENTS.md:63 already requires it by hand). ⁱⁿᶠ

---

## Shared roots, ranked, one fix each

1. **Prose rules, almost no enforcement** (issues 1, 3, 4, 5; charge 1).
   Evidence: section (b). Fix ⁱⁿᶠ (my proposal; basis ˢʳᶜ D/best-practices.md:294 "make it a hook, a deny rule, or a managed setting"): turn the rules that failed today into checks, smallest first: (i) the pre-draft script from issue 1 (already drafted); (ii) `ask` rules for git writes so AGENTS.md:55 holds (settings change, his yes); (iii) a Stop check for the "Questions for you" section against the open list. Keep the hook set small (D/best-practices.md:368, "forty of them" is too many).

2. **No single home, and what loads contradicts itself** (issues 3, 4; charges 2, 3).
   Evidence: sections (a), (c). Fix ⁱⁿᶠ (my proposal; Anthropic basis ˢʳᶜ D/memory.md:88 "under 200 lines", :90 contradictions, :94 prompt-audit): one rule file. Make AGENTS.md the only home, make J/CLAUDE.md and ~/.claude/CLAUDE.md short pointers or imports (`@AGENTS.md`, D/memory.md:352-358), remove the `claudeMdExcludes` line, retire memory rule files (the rubrix lines and hooks are already removed), run `/doctor prompt-audit` for the leftovers, and cut AGENTS.md toward Anthropic's "under 200 lines" (D/memory.md:88) by moving long procedures into skills.

3. **One shared folder, no per-file owner, no stop-state rule** (issues 2, 4, 6).
   Evidence: issue 2 and 6. Fix: one checkout per session (Anthropic, ˢʳᶜ D/best-practices.md:584) plus, as my proposal ⁱⁿᶠ, the pending-file rule for parked tests.

4. **No list of open items** (issues 3, 5).
   Evidence: (d) and issue 5. Fix ⁱⁿᶠ (my proposal, no Anthropic source for the file itself): one open-items file in the workspace (decisions and unproven facts, each with its next step or live run), read by the "Questions for you" check and by the plan check.

## Items that need his approval before any change

Per AGENTS.md:95, where Anthropic's advice differs from how things are done now, put each case to him with both quoted:
- Cut AGENTS.md toward 200 lines and move zero-exception rules to hooks (D/memory.md:88; D/best-practices.md:294).
- One checkout per session instead of one shared workspace (D/best-practices.md:584; his "everything in the workspace" AGENTS.md:99).
- Every settings change (hooks, `ask` rules, `claudeMdExcludes`; the rubrix hooks are already done) and every git write needs his yes per command (AGENTS.md:55).
- Moving R out of ~/.claude/plans.

## Not established

- (Closed) AGENTS.md at 02:25: the orchestrator added lines 89-103 (coordinator's message); not the other session.
- What the first "six issues" message looked like beyond the reply at T1 line 2380: only that reply and his follow-up (R:313) were read.
- Whether the HarnessKit logs and other background writers are what make Battery look busier than two sessions: not checked.
- Whether any of B/tools/check_merge.py, copilot_check.py, harvest_his_words.py, train_ledger.py, train_watcher.py checks an AGENTS.md rule beyond those named in (b): not read line by line.
- The 15-of-15 planted-fault claim for the new script (R:316) is the author's own; no independent receipt.
