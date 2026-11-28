# Receipt: review of spike-charter.md (2026-11-04)

Reviewer: fresh helper, read-only, had not seen the charter. Marks: ˢʳᶜ = opened or run this session; ⁱⁿᶠ = not checked.
Charter: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/spike-charter.md (33 lines)
Read in full: the charter; jackson-repeated-asks.md (29 rows); research-spike-and-poc SKILL.md; battery-harness AGENTS.md; plan-frozen-2026-11-04b.md (line 91 and the whole file). Also opened: walkthrough.md, prep/step-count-prototype.txt, check_private.py, the session file behind manifest line 15, and every file:line the charter cites.

## VERDICT: SIGN OFF: NO
Findings: 3 blocking, 7 should fix, 4 minor.

## Blocking

B1. The chosen session is not a real session. Charter lines 11 and 28 pick prep/transcript-manifest.tsv:15 as "one real past session". I opened it: df62519a-f930-4d55-bfdd-f66bcef231d9.jsonl, 32 records, 5 seconds long (06:02:36 to 06:02:41, 2026-10-30), 1 user message ("Do not use any tools. Reply with only the exact names of the skills available to you in this session whose names start with jx-..."), 1 assistant reply, 0 tool calls (script count, this session)ˢʳᶜ. The 449,817 bytes are attached skill listings, not work. There is nothing to place on stations, so the test proves nothing. Fix: open candidate sessions first and pick one with real work (many user messages and tool calls, not KITT). Put that choice to Jackson as a question with the session's size and first message shown.

B2. Success criterion 3 cannot fail. "Every step is placed on a station or listed as 'fits no station'" passes even if all steps are listed as fits no station. This is the charter's own quote "A check that cannot miss is not a check" (addon-review/summary.md:12ˢʳᶜ) applied to itself. Fix: add a pass bar, e.g. "at most N of M steps may be 'fits no station', and each such step is listed with a quote" (N is Jackson's call; ask him, suggest a default). Also state what a FAIL means for the decision (pivot or stop).

B3. "Step" is undefined and the charter ignores the finding already in the record. prep/step-count-prototype.txt and plan line 105 show 39 sessions where tool-call order gives no clean stations (shell>read>shell 166, shell>delegate>shell 138)ˢʳᶜ, with an unchecked lead that task-list items might name stations better. The charter never says what a "step" of a session is (message? tool call? task-list item?), and its evidence list (lines 14 to 18) omits that result. Without a definition, criterion 3 cannot be run the same way twice. Fix: add one line defining a step, citing step-orders-output.txt, and add that result to "Evidence in hand".

## Should fix

S1. Sign-off rule not met in the charter itself. AGENTS "Sign off before you present" needs sourced parts, tested, checked by a separate reviewer. The charter does not say it is unreviewed (walkthrough.md line 2 does say so). Fix: add a status line "Reviewed by: none yet" until this receipt is PASS.

S2. Four self-made decisions stand in place. Lines 27 to 29 and 24: v0 frame, session choice, Squire checker reuse, three-hour timebox, all marked (mine). AGENTS "You are never the client": a decision marked yours is a placeholder to cut out and put to Jackson as a question. Fix: replace the Assumptions block with a "Questions for you" section, each with short choices and a suggested default.

S3. No "Questions for you" section. AGENTS "Put every question in one place". "Assumptions (correct any now)" is not that. Fix: as S2; if none, write "No questions."

S4. Frame conflicts with what he approved. Assumption 1 uses Anthropic's feature-dev phases (a software-feature path) as the frame. He approved "task list from evidence (his sessions, skill usage, Anthropic pages), not memory" and "one shared start-to-finish path with task-specific add-ons" (plan-frozen-b.md:107)ˢʳᶜ. His real past work (harness, research, planning) is not feature building, so many steps will land on "fits no station" for the wrong reason. Fix: say so as a risk and ask him whether to also seed v0 from his sessions' task lists.

S5. Helpers have no model or effort. Lines 9 and 13 ("a different helper", "a fresh reviewer") name neither. AGENTS "Helpers run on Sonnet or Haiku" requires both before launch. walkthrough.md already names them (Sonnet medium/high). Fix: copy them into the charter.

S6. Only one of Jackson's named disciplines was applied (see check 4 below), and the skill used is third-party. research-spike-and-poc sits in plugin Agent Protocols, authored by "Arneesh Aima" (plugin.json), listed in the anthropic-plugin-directory marketplace (rpm/manifest.json)ˢʳᶜ. His standing rule: "If it doesn't come directly from Anthropic, you don't do it" (plan-frozen-b.md, T43 line)ˢʳᶜ; "Anthropic wins every tie". The charter does not state this. Fix: state the skill's origin and ask whether it is allowed, or follow Anthropic's own spike guidance.

S7. Citations that do not hold (check 5): see table. Three cites point at lines that do not contain the claim, yet carry ˢʳᶜ. Fix: cite ranges and put the right line.

## Minor

M1. Skill Verification list: charter is silent on whether spike code (the check script, v0 map) is deleted or quarantined afterward. Fix: add "kept in prep/spike/ and labelled throwaway; not production".
M2. Timebox "about three hours" is not a hard limit and no one watches the clock. Fix: "three hours wall-clock; coordinator reports at hour two" (his call).
M3. Plain words (AGENTS "Plain words only"): "charter", "spike", "non-goals", "exit check", "loop-back", "PASS", "mutation" (not used) appear unexplained. Fix: one-line gloss each, e.g. "spike = a short test run to learn if an idea works".
M4. Paths are relative ("prep/...", "sources/...", "jackson-richards/checks/") with no base folder. AGENTS "Use absolute paths in every command". Fix: absolute paths or one "folder = ..." line at the top.

## Check 1: the 29 repeated mistakes (yes or partly only listed in the final report; no = not committed)
| # | Mistake | Verdict | Evidence |
|---|---|---|---|
| 1 | training data, vibes | partly | Most claims cited, but line 3 (skill routing) has no source, "about three hours" is a bare estimate, and cites in S7 are wrong |
| 2 | ignores repeated rules | yes | Breaks AGENTS "never the client", "Questions for you", "helpers name model and effort" (S2, S3, S5) |
| 3 | bare minimum | partly | Criterion 3 cannot fail (B2) |
| 4 | brings unvetted work | yes | "One real past session" never opened (B1); wrong cites carry ˢʳᶜ (S7); no status line (S1) |
| 5 | does not ask when unclear | partly | Asks nothing; four choices stand as assumptions (S2) |
| 6 | repeats mistakes | partly | Carries walkthrough.md's line-15 pick forward unchecked; the same unopened-fact failure the defect tally lists (17 "no owner or producer", 11 "no source")ˢʳᶜ |
| 7 | figures it out on the fly | partly | "Step" left undefined (B3) |
| 8 | loses what I said | partly | Omits step-orders result and the approved "evidence, not memory" change (B3, S4) |
| 9 | wastes time and tokens | partly | Re-asks a question 39 sessions already partly answered; builds check, tests and reviewer for a 3-hour test |
| 10 | talks over my head | yes | Jargon unexplained (M3) |
| 11 | generic design | no | Not a design task |
| 12 | outside scope | partly | Adds frame, checker reuse and timebox on its own (S2) |
| 13 | does not use told skills | yes | Core rule line 91 names six disciplines; one used (check 4) |
| 14 | acts as the client | partly | (mine) marks are honest but the decisions are not cut out, as AGENTS requires (S2) |
| 15 | lies or overpromises | partly | ˢʳᶜ tags on cites that do not hold; "real past session" is not real (B1, S7). No intent claimed |
| 16 | grades own work | partly | Plans a different test writer and reviewer (good), but the charter itself had no separate check before this one |
| 17 | question format | yes | No "Questions for you", no choices or defaults (S3) |
| 18 | walls of text | no | One terse page |
| 19 | documents before working code | partly | Output is a map, a run and a receipt; no working enforcement; but bounded by the timebox |
| 20 | yes-man | partly | No pre-mortem or failure modes section (global contract requires one); only Proceed/pivot/stop |
| 21 | broken or missing work | partly | Unusable session, wrong cites (B1, S7) |
| 22 | contradicts what I said | partly | Frame vs approved "evidence" change (S4) |
| 23 | words instead of showing | partly | No sample station shown, though he says "I can't judge by words" (row 23) |
| 24 | broken or vague paths | yes | Relative paths (M4); cited lines :1 and :20 do not hold the claim (S7) |
| 25 | sidetracked | no | On task |
| 26 | naming, alias, privacy | no | "KITT" and "glean" are in check_private.py ALLOWED (line 28)ˢʳᶜ. Not run on the charter (needs sq-private config) ⁱⁿᶠ. Fix if wanted: run the checker on the file |
| 27 | wrong model or effort | partly | Not named (S5); nothing launched yet |
| 28 | intern level | partly | Picking a session without opening it, and citing a header line, are junior slips |
| 29 | does not answer the question | no | Answers what was asked |

Yes: 2, 4, 10, 13, 17, 24. Partly: 1, 3, 5, 6, 7, 8, 9, 12, 14, 15, 16, 19, 20, 21, 22, 23, 27, 28. No: 11, 18, 25, 26, 29.
Process note: I can see only the charter, not how it was made. Anything about "the way it was made" rests on what the file shows and what is missing from it ⁱⁿᶠ. Fix: the coordinator states which skills it ran.

## Check 2: research-spike-and-poc
Step 1 asks for question, success criteria, non-goals, timebox. Present: all four. Weak points: question has three parts and does not name the decision it drives; criteria include one that cannot fail (B2); "about" three hours (M2).
Verification list: (1) charter exists before deep work: met. (2) timebox respected: not yet testable; no watcher (M2). (3) evidence artifact a teammate can review: planned (map, run, receipt), met on paper. (4) clear recommendation: planned (line 32), but what makes Proceed vs Pivot vs Stop is not stated (B2). (5) throwaway code deleted or quarantined: not met (M1). Also "When NOT to use: requirements are still vague": the station idea is defined in pieces.md:11, so acceptable; no change.

## Check 3: Battery rules
- Sign off before you present: not met (S1, B1-B3).
- Ask before you build: partly; nothing built, but decisions to build are taken without asking (S2).
- You are never the client: not met (S2).
- Helpers run on Sonnet or Haiku: not met on paper (S5).
- Rethink anything wasteful: partly; it re-measures step order and leaves out the earlier result (B3). Positive: it bounds work with a timebox and cuts scope (non-goals).
- Also: Put every question in one place: not met (S3). Plain words: not met (M3).

## Check 4: Jackson's core rule (plan-frozen-b.md:91)
Named: plan, refined prompt, spec-driven, source-driven, doubt-driven, reasoning skills, Karpathy, research.
- Plan: partly (a charter exists; not vetted).
- Refined prompt: no trace in the charter ⁱⁿᶠ.
- Spec-driven: no (skill itself says vague requirements go to spec-driven first).
- Source-driven: partly (citations with ˢʳᶜ, but S7).
- Doubt-driven: no; no stated doubts, no pre-mortem.
- Reasoning skills: no.
- Karpathy: no (his "define verifiable success criteria" would have caught B2).
- Research: partly (evidence list), but earlier finding omitted.
Applied: partly 3; skipped: 5 of 8. The charter itself says only one skill was used.

## Check 5: every cited file:line (all relative to /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/)
| Cite | Holds? |
|---|---|
| addon-review/summary.md:12 "A check that cannot miss is not a check" | Yes (research-integrity line) |
| addon-review/summary.md:5 ten kept add-ons | Yes (heading "Keep (10)"; says none to run as is, consistent with "design references") |
| prep/installed-skills-2026-11-04.txt:1 | Header line only; skill rows are lines 2 to 928 (927 rows). Cite the file, not line 1 |
| prep/transcript-manifest.tsv:15 | Line exists, battery-harness folder, 449,817 bytes. Content is not a real session (B1) |
| sources/claudecodehq-sweep/deep/src/feature-dev-workflow.md:20 "seven phases" | No. Line 20 is "Phase 1: Discovery". The seven phases are at 20, 36, 57, 73, 85, 101, 113 |
| sources/claudecodehq-sweep/deep/check-report.md:130 byte-identical to Anthropic's official collection | Yes (cmp, fetched from anthropics/claude-plugins-official) |
| prep/plan-frozen-2026-11-04b.md:91 core rule | Yes |
| prep/skill-doctor.txt:1 "136 of 578 rows" | Line 1 is a header. By command: 578 rows with "×", 136 with uses above 0, 442 "never"ˢʳᶜ. The number is right; the line is wrong. Cite "counted by command" |
| "Squire's private-word checker ... allows kitt and glean" (no line) | Yes: tools/check_private.py:28. Caveat omitted: it takes no single file and reads words only from sq-private/config.local.json; reuse means calling its function (walkthrough.md step 2) |
| jackson-richards/checks/ | Exists |

## SIGN OFF: NO
Smallest set of changes to reach yes:
1. Replace the session with one that has real work (B1), shown to Jackson as a question.
2. Give criterion 3 a pass bar and say what FAIL means (B2).
3. Define "step" and cite the step-orders result (B3).
4. Fix the three wrong cites (S7); add "Reviewed by" status (S1).
5. Move the (mine) items into a "Questions for you" section (S2, S3).
6. Name model and effort for each helper (S5); state the skill's origin (S6).
Then a new fresh reviewer re-reads it whole. M1 to M4 and S4 can follow.
