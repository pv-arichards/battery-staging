# Fresh check of Tango handoff 0301 (2026-11-20)
Checker: fresh Sonnet 5.5 subagent, read-only except this receipt. Target: memory/HANDOVER-2026-11-20-0301-tango.md (sha256 first 12 a3e7511de903, confirmed). W = /Users/andre.richardson/Documents/Codex/2026-11-16/find-skills-users-andre-richardson-desktop-3

## Part A
| # | Check | Ran | Saw | Result |
|---|---|---|---|---|
| 0 | Fingerprint of target; temp copy byte-identical; compact prompts exist | shasum, cmp, wc | a3e7511de903; cmp "identical"; 126-line handoff, 11-line prompts | PASS |
| 1 | Every path exists | ls -d / shasum on each named path, brace set {1,2,3,5,7} = 5 files | All exist: 4 tango research files, FIND-SKILLS file, DRAFTER-PRECHECK, RULES-FAILURE-TRACE, 5 articles, AGENT-RECORDS-AUDIT, TRIAGE-MISQUOTE, CORRECTIONS-PENDING-JURY, inbox, record, research/2026-11-20-size-briefs/, SIGNOFF-Golf-*.md (4, 40, 41, 42, 43), both transcripts, 0250 handoff, prior check receipt | PASS |
| 2 | Every 12-char fingerprint | shasum -a 256 \| cut -c1-12 | Match: jury4b fd5bae1b9566, enable 397f09586c0c, protected 
a706716e1630, size-briefs dd7010ce38e4, FIND-SKILLS 74f21e598134, DRAFTER-PRECHECK d6c2f59e06a4, Art1 e2188947758a, Art2 9e7611f535ba, Art3 0e3aca6cd562, Art5 db062c56db38, Art7 1952cad7aa9c, 0250 handoff 1aee6b7c072c. MISMATCH: RULES-FAILURE-TRACE.md handoff says 6d5fcab727bb, file now fe3d7128ad01 (file mtime Nov 20 03:00:03, i.e. edited around handoff time; no copy of the 6d5f version exists to tell which was true when written) | FAIL (1 of 13) |
| 3 | Read-only commands run as written | Ran `shasum -a 256 work/articles/ARTICLE-*-v4.md \| cut -c1-12` (from W), `git rev-parse` in W, and the checker usage line | shasum glob ran (7 files; includes Articles 4 and 6 not named); git: "fatal: not a git repository" as handoff says; check_quotes_against_sources.py prints the usage the handoff implies (exit codes as described). Other commands in the handoff are templates (<target> <sources...>) | PASS |
| 4 | Jackson quotes exact vs original rows (Oscar transcript 04109799) | python3 -I, line N of file | Row 20980: type user, origin human, exact. Row 9222: user, human, not compact summary; "We will not discuss Git until we show the MVP is working" exact (inside a typed page reply). Row 9912: user, human; "Experimenting is fine, but don't install anything without permission." and "if it has to do with the operating system of battery, then it goes to a jury." exact. Row 9570: user, human; "Don't ever just merge code without getting it reviewed or telling someone that you're doing that explicitly." exact. Row 21353: attachment, queued_command, prompt exact (S253 example). Row 8853: the quote "never move on anything thats < 100% sure. and you get there by just asking me." is exact, BUT row 8853 is type api-request-blob (a copy); the real user tool_result row with the same answer is row 8841. The handoff row cite is off (see Minor 1) | PASS with Minor |
| 5 | Record quotes (S204, S236, S237, S244) | grep in outputs/SECRETARY-RECORD.md | S204: "Oscar drafts, others research (Recommended)" and "research, take positions, vote and review" present. S244: "yes, send 2 and 7 to golf" exact. S236/S237 are paraphrased in the handoff (not quoted), content matches record lines (questions section only when new question; no message unless it changes something he must decide, approve or know now). S47 "Only when you say so" present; Article 5 v4 does contain "does not show whether he typed it or picked it" | PASS |
| 6 | Other factual claims | grep/ls on files | Verified: Golf-41 PASS at db062c56db38, Golf-42 PASS at 0e3aca6cd562, Golf-39/40 FAIL; PRECHECK-Tango-5c..5f and 3c..3g all in inbox; 1,068 machine prompts in TRIAGE-MISQUOTE; drift file: 4 Important + 3 Minor, section 3 lists 8 skills; audit "68 rows: 1 wrong, 6 overstated, 1 unverified"; RULES-FAILURE-TRACE section 8 has 6 amendments (3 = size gate, 4 = brief block) and question 3 is the size number N; stop-now 21 exists; INVOKED-Tango is in inbox, HANDOFF-Tango-CHECK is not (consistent with Next step 0); size-briefs research dir and pre-audit/cycle2/cycle3 copies exist; Sonnet 5.5 correction is in inbox. Not checkable here: ugrep failure claim, helpers-finished claim, cycle-3 fixes quality (handoff itself says unchecked), S233 (handoff says unchecked) | PASS |

## Part B: the ten "ready to compact" criteria (Battery AGENTS.md, "Ready to hand off or compact"), scored for Tango's own work
| # | Criterion | Score | Evidence |
|---|---|---|---|
| 1 | File of every message Jackson wrote rebuilt with harvest_his_words.py | NOT MET | Handoff never says it ran; it says harvest quotes are unsafe (TRIAGE-MISQUOTE, 1,068 machine prompts). Tango checked quotes against raw rows instead. Fix: run the tool or get a ruling that raw-row checks replace it |
| 2 | Everything he said about the work is in spec/plan or marked later/dropped | CANNOT CHECK | Stops are listed in the handoff with rows; whether each is in the spec/record is a project-wide check I did not do |
| 3 | Every project check reports zero problems | NOT MET | No run of the project's check scripts is recorded; the handoff notes the quote checker gives misses to trace by hand |
| 4 | Newest changes read by a fresh reviewer, nothing blocking | NOT MET (for research), this check covers the handoff | Handoff admits cycle-3 fixes to the size-briefs research are not independently rechecked. This receipt is the fresh read of the handoff: no Critical |
| 5 | Nothing waits on him but approval; conflicts flagged | MET (Tango's own) | Open Questions: none for Jackson except N (his to set). Next step 0 is Tango's own unfinished housekeeping, not waiting on him |
| 6 | Fresh agent could resume from handoff alone; paths/commands work; quotes exact | MET with Important finding | All paths exist, commands run, quotes exact; one stale fingerprint (RULES-FAILURE-TRACE) |
| 7 | His rules, taste, lessons in files every session reads | NOT MET | Lessons (quote-check pitfalls, queued_command records, label rules) live in the handoff and receipts, not in AGENTS.md/CLAUDE.md; no evidence of promotion |
| 8 | Nothing needed lives only in a temp folder | MET | Temp copy is identical to memory/ copy; every cited file is under W or jackson-richards |
| 9 | No helper still editing files | CANNOT CHECK | Handoff says none running; I did not inspect processes, and I am myself a helper writing this receipt |
| 10 | Active plan records every answer and finished step | CANNOT CHECK | Tango keeps no plan; finished steps are receipts in the inbox. HANDOFF-Tango-CHECK not yet appended. Project-wide plan not examined |

## Findings
Critical: none.
Important:
1. Stale or wrong fingerprint: handoff lists RULES-FAILURE-TRACE.md as 6d5fcab727bb; file is now fe3d7128ad01 (edited 03:00). Fix: re-run shasum, update the handoff (and temp copy), or say the file is Oscar's and still changing.
2. Criteria 1, 3, 4(research), 7 not met, so the handoff should not say "ready to compact" yet; it does not claim it, but Next steps should list these as open.
Minor:
1. Row cite for the "never move on..." answer (8853) points at an api-request-blob copy; the user tool_result row is 8841. Quote is exact either way.
2. Handoff is 126 lines (council template asks about 80 to 120).
3. S236/S237 are paraphrased with a source cite, not quoted; fine, but S237 text could be quoted exactly from the record.
4. Next step 0 is partly done (INVOKED-Tango is in the inbox); only HANDOFF-Tango-CHECK remains.
