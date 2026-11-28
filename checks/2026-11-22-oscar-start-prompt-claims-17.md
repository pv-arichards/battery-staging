# Receipt: Oscar start prompt, 17-point check
Time (date -u, first command): Sun Nov 22 12:04:39 UTC 2026. Last command: Sun Nov 22 12:05:18 UTC 2026.
Checker: fresh Sonnet agent (default effort). Skills called first: claims-verification, then verify-before-done. Plan written before any read: /Users/andre.richardson/Documents/jackson-richards/checks/PLAN-2026-11-22-oscar-start-prompt-check-17.md
Files read whole: the prompt (68 lines) and the must-hold list (32 lines).

## VERDICT: FAIL (one false statement remains; every other check passed)

## Marks (command: shasum -a 256)
- START-PROMPT-oscar-successor.md = 678e1820e4e8939119... -> first 12 = 678e1820e4e8 (matches the stated mark).
- SUCCESSOR-PROMPT-MUST-HOLD.md = add6398c8479529c8e... -> first 12 = add6398c8479 (matches the mark the prompt names).
- The five files the prompt marks, now: HANDOVER-2026-11-21-oscar5-r3.md e89f936a8eac; COMPACT-PROMPTS-oscar5-r3.md b20ed0ab9e07; HANDOVER-2026-11-22-oscar-addendum.md 93269da66949; OSCAR-PROTOCOLS.md bdba67fbe527; OSCAR-TODOS.md 535bacae30d2. All five equal the prompt's expected marks.
- Copied record: shasum of memory/oscar-session-records/04109799-c424-4d3b-9016-86a7b736f63a.jsonl = shasum of the source in ~/.claude/projects/... = adfed097fde69be6570ba2a58deae2bfbe40cd5559cfa44c7a45a2593c67b536 (README says adfed097fde6; matches). Size 55124351 both. README timestamps: first 2026-11-18T22:41:17.939Z, last 2026-11-20T18:33:55.495Z (grep of the copy), match the README. Second session 01c2bae0 live file exists; custom-title.json reads "New Oscar: Battery conference product manager" (matches README).

## Paths
Extracted every /Users/... path from the prompt and the list, ran a test -e on each: all open (45 paths). One "MISSING" line was the template text ".../<session id>.jsonl" in list point 15, which is a pattern, not a file. The prompt's live path for 01c2bae0 opens.

## Headings (grep -cF, exact words)
- Log (FOREMAN-PROTOCOLS.md): all 27 headings named in the prompt or list found once each, exact. "P9. Do not put to him what he already directed" found (line 62, begins "P9.").
- AGENDA.md: "NOT ACCOMPLISHED WHEN THIS FOREMAN WAS SUNSET", "OPEN ITEMS", "TODO LIST, QUEUED", "Standing rules he gave the foreman this session", "Open questions to Jackson (not yet answered)", "Tango, unfinished at sunset (2026-11-22)", "NOW", "RESUME LIST": all exist. Items 1 to 50 exist (45 to 50 seen).
- Older handoff: "Pitfalls & Gotchas: what he has already told us, written as what to do" and "Settled by him" exist. Foreman addendum: "The Foreman's own session records", "Agents and how to reach them", "Codex when its limit lifts", "Tested 2026-11-22T11:51Z" exist. Oscar addendum sections 2, 4, 5 exist. OSCAR-TODOS.md "Waiting on him" exists. Recorder handover has "Open questions" (named in text; a heading-level match was not separately isolated: see note 3).
- Rulebook AGENTS.md: all 10 headings exist (Ready to hand off or compact; Plain words only; Fewest words; Put every question in one place; Ask before you build; Sign off before you present; Helpers use host-native models; Git writes wait for Jackson's yes; Test what Jackson asked for; Plans pass review in three rounds at most). Paragraph "The agent that starts another agent" exists.

## Quotes (grep -cF, each count 1 or more = whole and exact)
In the log: "plus protocols for the roles that do have them WIP or otherwise"; the Tango no-protocols line; "prompt refining and reasoning guide protocols WIP?"; the whole "I thought you were keeping track..." challenge; the three-sentence "The reasoning skills need to be done..." order; "I can't tell what was done versus what's open..."; "triple check, you add that..."; "I don't understand your question. Speak plainly."; "Don't put it to me if I just told you what to do with it."; "Do not regress or water down my words or my directives. No exception."; "How was that not caught during the verification claim? Or did you skip steps of that?"; "And those things should be clear across all four agents..."; the whole order for successors' prompts; "B: Change it"; the two "tell the agent to not repeat" / "No, agents need to know" lines; "Agents cannot be expected to qualify themselves".
In SECRETARY-RECORD.md: S171 whole (line 515, and S171 quote count 2); S144 "if youre on a jury, youre a head. staff is after then senior"; S481 whole ("Oscar is the product manager. Tango is in charge of the actual rights and coding . Alpha is the engineering manager, and Golf is the QA/QE department."); the Foreman's S483 question whole, and his reply on its own line: "writes". S147/S149 rows exist as described.
Grilling skill (/Users/andre.richardson/.claude/skills/grilling/SKILL.md): "Each message carries exactly ONE question, or ONE status item, and nothing else" present. Rulebook: "a note telling the next agent to recheck that state before acting", "one concrete next action", "one question per message", live-mock-subject sentence all present.
Log, where the Recorder and Foreman sit: "Recorder sits under Oscar." and "E: Under Oscar" present; the log says option E is "the Foreman is Oscar's staff agent". The Recorder as staff: Oscar addendum quotes "The recorder is a staff agent" from log heading "His five replies on the forum's structure..." (heading exists).

## Copy and other facts
- OSCAR-PROTOCOLS.md: last entry is "## 96." (count 96 holds).
- COMPACT-PROMPTS-oscar5-r3.md step 0 (live message), step 5 (harvest; "stop and tell the foreman" on failure), step 7 (pointer to M-READY-TO-TRANSFER.md): match what the prompt says about them. M-READY-TO-TRANSFER.md item 4 says to post "READY-TO-TRANSFER-<name> ..." (matches the prompt's hold).
- Oscar addendum section 2 last bullet holds the two items he saved for after the transfer; section 5 holds the one next action (matches the prompt).

## 17-point grades (list = SUCCESSOR-PROMPT-MUST-HOLD.md)
1 met. 2 met (five paths each with "read it"). 3 met (the pointer leads to OSCAR-PROTOCOLS.md; its completeness is disclosed as not shown). 4 met. 5 met. 6 met. 7 met. 8 met, but see fault 1. 9 met. 10 met. 11 met. 12 met. 13 met. 14 met (marked the Foreman's reading, unconfirmed). 15 met. 16 met (marked awaiting his yes). 17 partly: the Oscar prompt names all four prompts and says the Recorder's was not found and the Tango prompt unchecked; that is honest but leaves the list's own demand ("all four prompts hold the same list") unproven. Not a fault of the prompt; a gap in the work.

## Faults, most severe first
1. FALSE STATEMENT NOW. The prompt (paragraph "WHAT IS OPEN AND WHAT WAITS ON HIM") and the list (point 8) say AGENDA item 48 "says 'twelve things'" and "sent to Tango, Oscar and the Recorder", "which is stale". Command output: AGENDA.md line 60 now reads "as of 2026-11-22T12:02Z: seventeen things" and still reads "Each version was sent to Tango, Oscar and the Recorder." So "twelve things" is no longer there. Fix: change the sentence in both files to say item 48 was updated at 12:02Z to "seventeen things"; only its "sent to Tango, Oscar and the Recorder" line is still stale (the Recorder's prompt was not found). Then re-mark (the prompt's mark will change; update the header's mark).
2. Minor, unlabeled own instruction. The prompt tells the successor to copy the live record with cp -p after the session ends and add a README row. Jackson's words (list point 15) say only to put a copy in the workspace and name where. Fix: add "(staff's step, not his)" beside it.
3. Minor, unproven heading level. "Open questions" in the Recorder handover was found as text; I did not isolate it as a heading line. Fix: run grep -nE '^#+ .*Open questions' on that file and quote its heading in the prompt.
4. Minor, hold on sends. The prompt orders holding steps 0, 5 and 7 sends until Jackson's word. That agrees with the rulebook's "Sign off before you present", but it is the author's reading, not marked so. Fix: add "(staff's reading of the rulebook)".

Nothing in the prompt orders an agent to act that Jackson did not order, apart from faults 2 and 4. Every item that is the Foreman's reading or awaiting his yes (points 14, 16, 17, and the whole list) is marked so. A fresh agent could follow it start to finish: read list of five files, hold sends, find new Foreman window in the app, recheck marks, report, end with Questions for you.

## What I tried to break
Counted headings with exact-match grep (including quote marks and ampersands); ran every path through test -e; compared marks with shasum now, not from the earlier receipt; compared the copied record by hash and by size; compared README timestamps to the file; matched quotes to whole sentences, not fragments; looked for changes since the earlier check (AGENDA item 48 had changed: fault 1); looked for orders Jackson did not give.
