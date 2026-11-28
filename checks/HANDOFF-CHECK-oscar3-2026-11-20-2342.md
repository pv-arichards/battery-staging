# Handoff check: Oscar3 (2026-11-20 23:42)

An in-project reading by a separate AI session. It is not an outside review.

Checker: Sonnet (named by Oscar), read-only. Checked 2026-11-21 04:44Z.
Files checked: W/memory/HANDOVER-2026-11-20-2342-oscar3.md (sha256 first 12 = 434172b5deb5, matches) and W/memory/COMPACT-PROMPTS.md.
W = /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3 ; J = W/work/ways-of-working-jury ; B = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness

## 1. Paths and hashes
- Paths named in both files: 16 of 16 checked exist (W, J, B, SECRETARY-RECORD, OSCAR2-STATE, his-words-all, oscar2 handoff, COMPACT-PROMPTS-before-2342, J/messages, AGENDA, STATE, DECISION-SPLIT, M-HIS-ANSWERS-open-points, -2, M-QUALIFIED, M-D1-attack, both B/tools scripts). The HOOK-1 frozen file and the three citation-format receipts (0405, 0411, 0421) exist.
- sha256 first 12: 15 given, 15 match now (M-QUALIFIED 2a17f8a2e592; open-points-2 1863a3a6f584; SPECIALIST-EVAL addendum 34b9c5f80b9d; D2 plan x4 6d609347fa8b, b287b06e039a, 417a04d94619, a04fc4ac5adb; CITATION-FORMAT e79da26b810f, -2 e4cd4ab0fa88; PLAN b06eaf1037fd; ballots 8d51f5dda799, 95961eb41d67, 0cd47c240951; HOOK-1 file name 6918d1cacf50 matches its own hash).
- Git state (read-only): branch chore/setup-supermatt-10x, last commits 199f636, cfa66ee, 7b8f161, 72 status lines. All match the handoff.

## 2. Quotes (grep -F; counts: SECRETARY-RECORD / J/messages files / his-words-all)
- "then you are no longer in charge of managing the forum, since you cannot be trusted." 1 / 3 / 1
- "We are focused on the prompt refining enforcement protocols." 1 / 1 / 1
- "would typically be speaking to in battery" 1 / 1 (M-HIS-ANSWERS-open-points.md, item 1) / 1
- Qualified, part 1 ("to not be apathetic ... enough") 1 / 2 (incl. M-QUALIFIED) / 1
- Qualified, part 2 ("I will make sure ... before it acted.") 1 / 2 (incl. M-QUALIFIED) / 1
- "Most unclear parts. Accuracy in this case is more important." 1 / 1 / 1
- "If I approve what the agent refines of my prompt ... routes from there." 1 / 1 (open-points-2) / 1
- "No agent should have more context than it needs in order to properly do its part" 1 / 1 / 1
- "What failure report are you talking about? ... that's on pause." 1 / 0 / 1 (in the record only)
- "that won't happen until we get closer to the end of the context limit." 1 / 0 / 1 (in the record only)
- "Subject agents in live mock cases must never be told they are being tested." Record 0, J/messages 1 (M-D2-testplan.md), B/AGENTS.md 1. It is a Battery rule quote, not a typed message of his. The handoff puts it inside his stops without saying where it comes from.
All other quotes: found. None missing.

## 3. COMPACT-PROMPTS.md commands and paths
- Both prompts' paths exist. The harvest command's shape fits the tool (out_file positional; B/tools/harvest_his_words.py exists). Not run.

## 4. Could a fresh agent resume from the handoff alone? Problems found
1. COMPACT-PROMPTS.md "After" prompt says "rebuild his words with the harvest command above". That prompt is pasted alone into a fresh window, so "above" has no command. Fix: put the full command in the After prompt (python3 -I B/tools/harvest_his_words.py W/memory/his-words-all.md, in full paths).
2. Handoff lines 34 and 44 say item 13 is "unanswered". J/messages/M-HIS-ANSWERS-open-points-2.md item 13 holds his words ("If they are instructions that helps the agent ...") and the foreman's note that they do not end with yes. Line 15 says "an unfinished 'If' sentence". Fix: line 34/44 should say "answered only by an unfinished If sentence; the foreman reads it as allowed, his words do not say yes; the foreman asked him to finish".
3. Handoff line 65 and Next Step 1 name harvest_his_words.py and check_named_skills.py (line 67) with no path or command. Fix: add "B/tools/harvest_his_words.py" and its command line once in Next Steps.
4. Next Step 2 says SendMessage the foreman but gives no address other than the session id in line 6. Not checked whether SendMessage accepts that id. Fix: state the address form that worked this session (marked unverified here).
5. Lines 18-19 cite only the "Key Decisions" quotes and not where "Efficiency" and "Context" come from; both are in M-HIS-ANSWERS-open-points.md (found), so add that path.
6. Lines 3, 9, 47, 58, 62 use "memory/..." without W/; the definition on line 3 covers it only for W, J, B. Minor. Fix: write W/memory/.
7. Not verified (no source opened): the helper script with the words "git commit" (line 26), "he did not know of it" (line 22), item 4 and item 9 answers sent to the foreman (line 15; items 4 and 9 exist in open-points.md but the foreman message was not checked), and 4 of 4 for the seven step labels (STATE.md line 190 shows the ballots but I did not match all seven names).

Verdict: a fresh agent can resume from the handoff and the Before prompt, but not from the After prompt alone until problem 1 is fixed; problem 2 is a wrong word.
