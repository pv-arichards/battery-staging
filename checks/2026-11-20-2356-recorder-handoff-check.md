# Fresh-reader check: Recorder handoff and compact prompts

Checked at 2026-11-20 23:53 to 23:58 local (`date` printed Fri Nov 20 23:53:34 EST 2026 at the start). Files read in full:
- W/work/HANDOVER-2026-11-20-2345-recorder.md (81 lines)
- W/work/COMPACT-PROMPTS.md (8 lines)
W = /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3. Only this receipt was written.

## Results

| Check | Verdict | Evidence | Fix |
|---|---|---|---|
| 1. PATHS: all 20+ files and folders the two files name (LIVE-STATE, SECRETARY-RECORD, RECORDER-LOG, AGENT-ACTIVITY-LOG, usage-log-row.py, usage-log-compose.py, three watch scripts, .last-human.ts, .watch-*.ckpt, SECRETARY-REPLY-INBOX, ways-of-working-jury/{AGENDA,STATE,FOREMAN-PROTOCOLS}.md, CORRECTIONS-PENDING-JURY, CLAIMS-RECEIPT-record-S263-S278, HANDOVER-0255, recorder-his-words-all.md, harvest_his_words.py, transcript folder, checks folder) | holds | `ls`/`[ -e ]` loop: every one printed OK. Transcript ids 01c2bae0, 01e40448, 8c5b1c75, 1939bba0, ee076583, 65218bd9, 4d5b9961 each exist as .jsonl; Codex rollouts 2026-11-20T18-29-5x exist for 01a1f5b2 and 01a1f5b0. | none |
| 1b. PATH `side-jobs/USAGE-LOG-CE-FACTS-*.md` (Open questions section) | wrong (ambiguous) | `work/side-jobs` does not exist. Real file: W/work/ways-of-working-jury/side-jobs/USAGE-LOG-CE-FACTS-fa3c087f45e7.md (also work/ways-of-working-jury/tango/USAGE-LOG-CE-FACTS.md). A relative path under W fails. | Write the full path `work/ways-of-working-jury/side-jobs/USAGE-LOG-CE-FACTS-fa3c087f45e7.md`. |
| 1c. `.watch-*.ckpt` and "three watches" | holds, incomplete | Four ckpts exist (.watch-all, -foreman, -new, -old); a fourth script `work/recorder-watch-new-oscar.py` exists and is not named; `.watch-new.ckpt` last written 20:47 (idle). The handoff does not say it is retired. | One line: "recorder-watch-new-oscar.py is not in use". |
| 2. COMMANDS run: `date`; `wc -l outputs/SECRETARY-RECORD.md work/SECRETARY-REPLY-INBOX.md`; `cat work/.last-human.ts`; AST parse of the 3 watch scripts, usage-log-row.py, usage-log-compose.py, harvest_his_words.py | holds | wc: 1612 and 1618 lines. `.last-human.ts` = 1795236764.92384. All six `.py` print "parses". | none |
| 2b. COMMANDS not run | n/a | Not run: the three watch scripts (they loop), `harvest_his_words.py recorder-his-words-all.md` (writes), `ListAgents` and Monitor checks (session tools, not shell), usage-log-compose.py (not asked; I only parsed it). | none |
| 2c. How to RESTART the watches | wrong (missing) | Handoff and prompt say "restart the three watch scripts" but give no command line, no tool (Monitor?), no timeout (30 min is stated in "Session context" but is not in the scripts: recorder-watch-all.py loops forever with `sleep(300)` and exits only after 900 s without a Jackson message), no mention that the wake-up line comes from an agent. A fresh agent has to guess. | Add the exact start line for each of the three scripts, e.g. `python3 -I /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3/work/recorder-watch-all.py` run as a Monitor with 30-minute timeout, if that is what was used. I could not verify the exact command; the Recorder must supply it. |
| 2d. "All-transcripts scan" script | wrong | Handoff says "a scan script is in the log of 2026-11-20 22:0x and in this chat". RECORDER-LOG lines for 22:0x (e.g. line 472-474) contain no script; "in this chat" is gone for a successor. Only the pattern in prose exists. The working human-message filter is the `human()` function in work/recorder-watch-all.py (lines 11-22 area). | Point to `human()` in recorder-watch-all.py as the pattern, or save a scan script under work/ and name it. Also say how to compare hits with the record (grep the row/time in SECRETARY-RECORD.md). |
| 3. QUOTES (Jackson's words in handoff): S264 "have your assistant agent keep proper documentation and record of whats happening as it happens" | holds (exact) | SECRETARY-RECORD.md line 809, S264, same words including "whats". | none |
| 3b. QUOTE "Yes, prepare it" (S467) | holds (exact) | Record line 1570-1572: "Yes, prepare it." | none |
| 3c. Quote "No switch or new window until his word" (marked as foreman's relay, not Jackson) | holds, second-hand | Only found in outputs/LIVE-STATE.md line 226 (the Recorder's own text) and in the handoff. The foreman's original message is not in a file I could grep. Not Jackson's words, and the handoff says so. | Optionally name the foreman message it came from. |
| 3d. Paraphrases tied to Jackson that are NOT quotes: S150 "No git writes", S326/S346 "ask through the foreman or Oscar", S467 "all other work is parked" | holds in part | S150 (record line 37): "We will not discuss Git until we show the MVP is working..." (no git questions), not "no git writes"; the git-writes rule is the rulebook's own. S326 (line 996): "if 'it' or 'that' ... agent must clarify with me first before proceeding" holds; "through the foreman or Oscar" is the Recorder's gloss. S467 (lines 1570-1611): "Resolve after you all finish your preliminary handoff", "We will resume once we finish the preliminary handoff", "save it" - "parked" is a fair reading. | Label S150 as "git questions wait for MVP (S150); git writes need his yes (rulebook)". Mark the foreman/Oscar route as "(recorder)". |
| 3e. "no touching live user services" (Stops list) | unverified | No S-number, no source; grep of the record found only an incident note (line 475, ssh-agent) not a stop. | Cite the source or delete the line. |
| 4. NUMBERS: S150 | holds | Record line 37 (git, MVP). | see 3d |
| 4. S175 | holds | Line 512: "Experimenting is fine, but don't install anything without permission." | none |
| 4. S236, S237 | holds | Lines 730-731: questions section only when there is a new question; helper reports get no message unless something changes. | none |
| 4. S264 | holds | Line 809, order to the new Oscar, 17:45:43Z. | none |
| 4. S326, S346 | holds | Lines 996 and 1089: question-box answers on the hook ("it", "that" must be clarified; any typed yes; agents cannot answer for him). | none |
| 4. S412 | holds | Line 1298: "every 5 minutes ... stops if you don't receive a message from me within 15 minutes"; pick "Watches every 5 min; stop after 15; first agent you message wakes it". | none |
| 4. S415, S416 | holds | Lines 1301-1302: two skills minimum, in context; enforcement later. | none |
| 4. S430, S431 | holds | Lines 1394-1395: parts A, B yes; D yes; C and E "research C ... if it aint sourced, i wont consider it an option" (not approved); log path "Good for now until we do the file restructure." | none |
| 4. S465, S466 | holds | Lines 1568-1569, rows L6748 and L6770 match the handoff (about 53%, Tuesday 2 p.m., company Claude account, Oscar/Foreman/Tango). The Recorder is not named: correct. | none |
| 4. S467 | holds, but handoff text is stale | Record line 1570 exists (row L6953, 23:51 local). The handoff Summary still says the record is "now to S466" and "What was done" says "S263 to S466"; yet Next steps and the prompts say "from S467 on". Internal inconsistency; S467 is already recorded. | Change "S466" to "S467" in Summary and What was done; next unrecorded is S468. |
| 4b. "S293 foreman runs the jury since S293" (Who is who) | wrong (overstated) | S293 (line 883) says only "you are no longer in charge of managing the forum, since you cannot be trusted." RECORDER-LOG line 319: "successor not named". The record names no foreman appointment at S293. | Say "after S293 the new Oscar lost the forum; the foreman session 01e40448 runs it (see AGENDA.md)". Source the foreman appointment or mark it (recorder). |
| 4c. "old Tango 1939bba0 is sunset, S380" | unverified | S380 (line 1263) is "Yes, retry start" typed in old Tango's window "which is why the new Tango session started". It does not say "sunset". | Reword: "new Tango session started after S380; old Tango 1939bba0 no longer used (recorder)". |
| 4d. "since 2026-11-20 about 15:50 I also write AGENT-ACTIVITY-LOG.md" | wrong | AGENT-ACTIVITY-LOG.md line 3: "Started 2026-11-20 at 22:36 local"; Jackson's approval S430 is at 22:33 local. 15:50 is before the approval (the 15:50 in the log is on 2026-11-19, RECORDER-LOG line 35). | Change to "since 2026-11-20 22:36". |
| 4e. "Tango's check of ask 1 (23:05)... all 64 row-cited times hold" | holds, time loose | RECORDER-LOG line 498 (23:07): Tango checked asks 1-3, 64 row-cited times found; AGENT-ACTIVITY-LOG line 182: "as Tango found at 23:05". The handoff itself says "exact time not noted" (honest). | none, or cite RECORDER-LOG line 498. |
| 4f. Fresh-reader receipt S263-S278: "all 16 matched; my notes S275 fixed" | holds | work/CLAIMS-RECEIPT-record-S263-S278.md: 14 hold outright, 2 quotes exact with note fixes needed, wrong 0. Record line 864-866: S275 note now says "5 helpers each" (corrected). | none |
| 4g. "23:28 completeness scan: every human message found in the record" | unverified | RECORDER-LOG line 504 says only "all-session scan run" at 23:28; it does not state the result. | Cite where the result was recorded, or say "scan run, result not logged". |
| 5. GAPS: could a fresh agent resume from this alone? | partly | See the gaps below. The orientation, rules, files, and the next action are clear; restart and scan steps are not executable from the file. | Fix 2c, 2d, 4b, 4d, 4b-S293, 3e. |

## Gaps a fresh agent would hit

1. No restart command for the watches, no say of how the Monitor tool is used (2c).
2. Scan script not saved (2d).
3. Header says "written 23:44" but the file was last edited at 23:53 and cites S467 (23:51). Fix the header time (read `date`, per the handoff's own rule).
4. The foreman's RESUME LIST at the top of work/ways-of-working-jury/AGENDA.md (fingerprint e1ef6b20ffcc, which I confirmed with sha256) is the stopping point after S467. It appears only in the record NOTE (line 1612), not in the handoff. Add it under Next steps, because "resume after the preliminary handoff" is Jackson's order (S467).
5. The rulebook (the harness AGENTS.md section "Ready to hand off or compact") requires the temp copy path and the private-notes path to be told to Jackson; the handoff names neither (RECORDER-LOG says temp copies were made). Add both full paths. The header also admits the three handoff skills were not re-read and the ten checks are not done: honest, but "ready to compact" must not be said.
6. The prompt says "Rebuild his words ... `work/recorder-his-words-all.md`" with a relative path; fine only when the working folder is W. State the folder.
7. The record the handoff relies on has no S-number index; the first S-row "S1" is in a table, later rows are bullets; finding "S467" needs `grep "^- S467"`. Minor.

## What I tried to break

- Looked for every S-number with a plain `grep -E "S<n>([^0-9]|$)"` and read the whole row, not just the hit, for S326, S346, S430, S431, S467 (to see whether C and E were really not approved, and whether "parked" is Jackson's or the foreman's). Result: C and E are not approved; "parked" is a reading of S467.
- Tested timelines: compared "since 15:50" with the log's own first line and the S430 time. Found the mismatch (4d).
- Tried to find the scan script the handoff says exists (grep RECORDER-LOG, ls work/*scan*): only triage-scan scripts of other jobs exist, none the Recorder's (2d).
- Checked that the stale 0255 handoff and all named paths exist, and that relative paths resolve under W; found the side-jobs path fails (1b).
- Parsed every .py named; none failed to parse. I did NOT run the scripts, so "they work" is unverified; only syntax is checked.
- Compared the S465/S466 row numbers (L6748, L6770) and S467 (L6953) with the record text: they match.
- Checked that quotes are exact by reading the record lines directly; they are. I could not source the foreman's relay "No switch or new window until his word" beyond the Recorder's own page text (3c).
- Counted the record: the handoff gives no length; actual is 1612 lines (not a claim in the file).
- Did not verify live state (Monitors, ListAgents, inbox tail); those are session tools I do not have here.
