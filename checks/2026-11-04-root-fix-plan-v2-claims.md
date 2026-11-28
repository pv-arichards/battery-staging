# Claim boundary check: root-fix plan version 2 (diagnose only)

Draft: `/Users/andre.richardson/Documents/jackson-richards/drafts/root-fix-plan-2026-11-04.md`. Ledger: `/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-04-root-fix-plan-v2-claims.json` (validator passes).

Evidence set: files the draft cites, opened this session, including `hooks-build/research/source/hooks.md` and `hooks-guide.md` at the cited lines. No draft text was rewritten.

## Counts

- supported: 102
- uncertain: 19
- unsupported: 2
- non-factual: 0
- total: 123

## Unsupported and partly supported claims

- C03, plan line 13, uncertain, remedy qualify: No helper gets your memory notes or your voice style (Part A states it without 'non-fork'). Evidence: Memory: audit:13, research:110. Style: audit:15 says not loaded 'except in a fork'; mods:177 says styles apply to main and to a fork. 'No helper' is too wide.
- C12, plan line 18, uncertain, remedy qualify: 'The rest need an agent or you.' Evidence: drafts-fail:47 and :49 mark new-fact (4) and one-off (4) findings 'none' - they need nobody. Also 'Earlier finding not applied' is SCRIPT-only (0 first-time).
- C22, plan line 49, uncertain, remedy qualify: Every check that stops something also tells you, in three ways: screen message, terminal alert, desktop notification (marked source-checked). Evidence: Each channel has a documented gap: osascript notification can fail silently (guide:114); terminalSequence ignored in -p and SDK (hooks:1094); systemMessage dropped on Notification and ConfigChange (hooks:2545, hooks:2981). Plan itself says delivery to him is untested (plan line 53, B5b).
- C23, plan line 50, uncertain, remedy qualify: If a check cannot start, crashes or runs too long, it stops the action and tells you; it never lets the action through quietly. Evidence: Holds only where onFailure block applies (hooks:904). onFailure has no effect on Stop, SubagentStop (hooks:953); SubagentStart cannot block (hooks:2568); plan B7 line 315 admits the wrapper-cannot-start case. 'Never' is too wide.
- C29, plan line 81, uncertain, remedy verify: Row R01-R41 descriptions and mappings (what each receipt finding said) match the receipts. Evidence: Spot-checked R04 (D3, D21), R09, R13, R14, R17-R20, R24, R41 against doubt, claims, atlas, glean receipts: consistent. Not checked one by one for all 41 rows.
- C33, plan line 94, unsupported, remedy qualify: R14: Part A and B4 say non-fork helpers. Evidence: Part A line 13 says 'No helper gets your memory notes or your voice style' with no 'non-fork'. Only B4 row 3 (line 196) says non-fork.
- C41, plan line 131, unsupported, remedy qualify: Quote 'I don't ever want your guesses' is at no-guesses-ever memory :8; 'Neither speech nor asks holds this sentence'. Evidence: Memory :8 holds it. But speech:220 now holds 'I don't ever want your guesses' (appended section 'Jackson's words on guesses'). The negative claim is contradicted by the file as it stands (file is 220 lines; plan recorded 216).
- C62, plan line 172, uncertain, remedy verify: A stop hook can keep a helper or agent going eight consecutive continuations, then the turn ends. Evidence: hooks:2746 and hooks:2825 document the cap in the Stop sections (turn language). hooks:2808 says Stop and SubagentStop share continue control, but no cited line states the cap for SubagentStop helpers. Plan relies on it at lines 211 and 325.
- C71, plan line 186, uncertain, remedy qualify: Pr1 gap: the desktop app is not named in the docs' message-channel text. Evidence: hooks.md:13 names 'the Desktop app' as a place hooks fire. The channel sections (hooks:724, :1067-1068, :1094) do not say which message reaches Desktop. Wording 'not named' is too wide.
- C80, plan line 209, uncertain, remedy qualify: Effort is not checkable from a settings hook (hooks:1909-1912), so it stays a reminder unless Pr2 finds the field. Evidence: The docs table is silent on effort, which is absence of evidence, not proof; this session's Agent tool has an effort field; plan hedges with Pr2 here but B6 row 27 (line 303) says 'not visible'.
- C86, plan line 216, uncertain, remedy qualify: The three-part return shape is 'taken from his words' (sources as path+line, address, or command with exit code at speech:80). Evidence: speech:80, speech:73, speech:196 support sourcing, telling failures and uncertainty. 'command with its exit code' is the plan's own definition, not in speech:80.
- C98, plan line 269, uncertain, remedy source: Remaining mitigations: small pieces and fresh helper windows (research:108-109). Evidence: research:108-109 (C9, C10) say sessions and helpers start with fresh windows; they do not mention small pieces. Closest is research:126 (C27).
- C99, plan line 273, uncertain, remedy qualify: Row numbers refer to the table in asks (asks:13-43, asks:45). Evidence: Rows 1-29 sit at asks:13-41; asks:43 is the 'Added' header; row 30 is asks:45. Range overstated by two lines.
- C104, plan line 303, uncertain, remedy qualify: Effort is not visible to a settings hook (hooks:1909-1912), so pending Pr2. Evidence: Same gap as the effort claim at line 209: docs table is silent; live Agent tool has an effort field; visibility to a hook is untested.
- C108, plan line 325, uncertain, remedy verify: Report-check loops end after three denials on Handback and eight blocks on SubagentStop. Evidence: Three: hooks:1997 supported. Eight on SubagentStop: same gap as the eight-continuation claim.
- C110, plan line 429, uncertain, remedy qualify: Line counts from wc: speech (216) and the other listed files. Evidence: wc this session: speech-rules-from-record.md is 220 lines (plan says 216); every other listed count matches (v1 357, doubt 172, claims 37, claims json 692, atlas 14, glean 22, asks 45, handoff 179, project 23, audit 149, research 140, mods 212, drafts-fail 207, spec1 39, check3 62, script 674, hooks 4244, guide 1080). File changed after reading or count wrong.
- C111, plan line 429, uncertain, remedy verify: Reading-depth statement: which line ranges of hooks.md and hooks-guide.md were read, and that the listed files were read in full. Evidence: Not checkable from the evidence set; this is a statement about process.
- C112, plan line 5, uncertain, remedy verify: Nothing in settings, rules or memory has been changed by this file; version 1 is saved unchanged. Evidence: v1 exists (357 lines); that it is unchanged and that nothing else changed cannot be shown from the cited files.
- C113, plan line 441, uncertain, remedy source: Confidence: voice style says give a confidence level; the 4 Nov note says no confidence guess or recommendation; all three 'read this session'. Evidence: Content matches: jackson-voice.md:17, interview-format memory (override at :18), speech:196. But B0's read list omits jackson-voice.md and interview-format; 'read this session' conflicts with B0.
- C119, plan line 476, uncertain, remedy qualify: Main rules page and project page reach helpers except two kinds; memory notes and voice style reach none. Evidence: audit:9-15 supports the first half; 'voice style reaches none' ignores forks (audit:15, mods:177).
- C123, plan line 441, uncertain, remedy source: '(read this session)' marks in the Open section, for files AGENTS.md, global CLAUDE.md, jackson-voice.md, settings.json hooks. Evidence: B0's reading list names none of these; the content was available through audit:9-15, audit:29-37, audit:89-98. Content I checked matches; the 'read' claim does not match B0.

## Limits

- Statements about what the planned gates will do are design, not tested fact; only cited doc and file facts were checked.
- The B1 row-by-row mapping was spot-checked, not matched for all 41 rows.
- Source marks in the draft were treated as claims to check, not as proof.
