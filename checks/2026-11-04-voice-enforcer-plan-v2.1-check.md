# Check receipt: voice-enforcer-plan.md (v2.1)

- Date: 2026-11-04
- File: /Users/andre.richardson/Documents/jackson-richards/drafts/voice-enforcer-plan.md (v2.1; plan not edited)
- Checker model: Sonnet 5.5 (claude-sonnet-5-5), independent subagent
- Sources opened this session: plugin-authoring `types/claude-code.d.ts` + `reference.md` (grepped, line ranges read); 7 Atlas sections via atlas_read (coherence v1.1.0, expected_revision carried); HANDOFF.md; ~/.claude/output-styles/jackson-voice.md; ~/.claude/settings.json (all hooks); the three Rubrix scripts; check_commands_run.py and check_named_skills.py (head); gauntlet-gate.sh (head); claude-notifier-on-stop.js (grep); both prior receipts
- **Verdict: PASS** (no load-bearing claim is PARTLY, UNSUPPORTED or COULD-NOT-CHECK; 5 minor flags below, none load-bearing)

Labelled "Unproven" / "my pick" / "my inference" / "my addition" claims count as correctly labelled where the label is present. Adversarial analysis and premortem: COULD-NOT-CHECK, not load-bearing (tool runs from the authoring session).

## 1. Existing hooks (reasoning step 1, plan line 7)

| # | Claim | Result | Source / quote |
|---|---|---|---|
| H1 | Three Rubrix end-of-reply hooks run from settings.json Stop | SUPPORTED | settings.json hooks.Stop[0]: speak-style-gate.sh, speak-style-len-backstop.sh, stop-verify.sh |
| H2 | One logs a missing "Bottom line:" | SUPPORTED | gate.sh: "LOGS a missing \"Bottom line:\" lead" |
| H3 | One logs length | SUPPORTED | len-backstop.sh: "LOGS its word count. Does NOT block." |
| H4 | One blocks an unpaired "Follow-up:" | SUPPORTED | gate.sh: "BLOCKS only an unpaired \"Follow-up:\"" |
| H5 | One blocks banned names | SUPPORTED | stop-verify.sh: "banned dead-name leaks (broker / brocard)" |
| H6 | All fail open | SUPPORTED | each: "Fail-OPEN on any parse error" / "Fail-open on parse". Means errors let the reply through; they still block on a match |
| H7 | "can't un-write text" and doubles cost, in speak-style-gate.sh | SUPPORTED | gate.sh: "a block can't un-write text ... = double token spend" |
| H8 | None checks a Jackson Voice rule | SUPPORTED | Checked content: lead label, Follow-up/Fix pairing, length, dead names. None is in jackson-voice.md |
| H9 | No OTHER hook (any event) checks reply content against voice rules | SUPPORTED, scope noted | Other Stop: claude-notifier-on-stop.js (uses last_assistant_message only as display text), check_commands_run.py (shell blocks run?). Others: PreToolUse gauntlet-gate (WLU edit plan), UserPromptSubmit check_named_skills.py, notifiers, SessionStart tap. grep for voice/praise/confidence/drift found nothing. Scope: ~/.claude/settings.json only; hooks inside enabled plugins and project settings.local.json (permissions only, no hooks) not enumerated |
| H10 | Output style is instruction text | SUPPORTED | settings.json line 191 `"outputStyle": "Jackson Voice"`; jackson-voice.md is prose rules |

## 2. Mod API claims (d.ts = types/claude-code.d.ts, ref = reference.md)

| # | Claim | Result | Source / quote |
|---|---|---|---|
| M1 | turn.step hook can rewrite/drop text pieces; changes the transcript too | SUPPORTED | d.ts ~14518: "a hook that rewrites them rewrites both" |
| M2 | Retry in same step: "a hook that calls it twice makes two" | SUPPORTED | d.ts 12987 |
| M3 | prompt.compose is "the call the engine makes for every prompt it sends" | SUPPORTED | d.ts 3075 |
| M3b | Second call rebuilds prompt | SUPPORTED (Unproven label present) | plan line 37 |
| M4 | $.model.complete: isAnswered:false with reason, or rejects if engine refuses to send | SUPPORTED | ref 199: "only a request the engine refuses to send ... rejects" |
| M5 | Crashed guard fails open without .catch | SUPPORTED | ref 79: "goes on when it throws" |
| M6 | "A chunk yielded stays: a hook that fails mid-stream is left, the rest from beneath it." | SUPPORTED | d.ts 12948-12949 (verbatim, wrapped across two lines) |
| M6b | .catch on streaming hook can stop the stream | SUPPORTED (Unproven label present) | plan line 39 |
| M7 | Empty tool list does not prove final answer; server tools listed apart (`serverToolUses`), advisor an example | SUPPORTED | d.ts 14447-14452: "`toolUses` never lists them"; 14484 names `advisor` |
| M7b | Stop-reason values | SUPPORTED (Unproven label present) | d.ts 14585 lists the union, so Spike 1 can confirm |

## 3. Atlas (v1.1.0)

| # | Link | Result | Quote |
|---|---|---|---|
| A1 | the-contract-keystone # definition-the-analogy-declaration-versus-enforcement | SUPPORTED | "persuasion, not enforcement" |
| A2 | verification-asymmetry # model-and-claims (program checks, then judge, then human) | SUPPORTED | "Deterministic check ... cheap LLM verifier ... human gate" (panel rung omitted, fine) |
| A3 | verification-asymmetry # scope-and-boundaries-... lists absence claims | SUPPORTED | "Quantifier inversion. Absence claims" |
| A3b | "'no praise' is an absence claim" | SUPPORTED (label "my inference" present) | plan line 9 |
| A4 | parallel-audit-investigation # implementation: worked example of a separate checker agent returning a short verdict | PARTLY, minor | Shows a child with read-only license returning a "1-2 sentence verdict". The child investigates an audit result; it is not checking another agent's output. Separate agent + short verdict hold; "checker" is loose |
| A5 | no-duck-left-behind # implementation: name what broke, send back, checker never fixes | SUPPORTED | "The receiver never authors a duck assignment"; errors named, task re-invoked |
| A6 | momentum # model-and-claims: earlier replies steer later ones | SUPPORTED | "a system-prompt persona measurably drifts within ~8 rounds" |
| A6b | "so audit needs fresh memory" | SUPPORTED (label "My inference" present) | plan line 13 |
| A7 | keystone # model-and-claims-one-move-three-names: side-effect warning | SUPPORTED | "has already changed the world" |

## 4. HANDOFF and voice rules

| # | Claim | Result | Source / quote |
|---|---|---|---|
| F1 | §5 point 1: v0.5 policed free prose with regex; every review found a gap | SUPPORTED | HANDOFF 124: "polices free-form prose with regex and heuristics" |
| F2 | §2 rule 6: separate checker, no author reasoning, Huang et al. 2023 | SUPPORTED | HANDOFF 47: "gets only the claims and links, never my reasoning" |
| F3 | §2 rule 11: "One revision, then stop" | SUPPORTED | HANDOFF 56. "Then block" is the plan's reading of "stop"; HANDOFF 112 says "one revision, then `continue:false`" |
| F4 | Every-4th-reply cadence and "drift check" are his rules | SUPPORTED | voice.md: "Every 4th response, run an explicit audit"; "When I type \"drift check\"" |
| F5 | Rules table matches voice.md: own view first, no praise before analysis, confidence + what would change mind, label empirical/value, pushback cause (his three: evidence, argument, pressure), audit last 3 | SUPPORTED | voice.md: "new evidence, a sound argument, or only pressure"; "last 3 responses". "none" labelled "my addition" |
| F6 | Pushback question runs on every reply | SUPPORTED | voice.md: "This applies on every turn, not periodically" |

## 5. Prior receipts (plan line 81)

| # | Claim | Result | Source |
|---|---|---|---|
| R1 | v1 receipt: FAIL, 5 partly backed, 2 could not be checked | SUPPORTED | v1 receipt summary, load-bearing list: A3b, A5b = COULD-NOT-CHECK; A6, A4, B4, B5, D1 = PARTLY. (v1 header line 9 says "zero COULD-NOT-CHECK", which contradicts its own list; the plan follows the list) |
| R2 | v2 receipt: FAIL on the "nothing verifies replies" claim, plus 4 minor items | PARTLY, minor | v2 receipt lists the load-bearing claim plus 4 PARTLY (A3b, A4, H6, H7) and 1 COULD-NOT-CHECK (adversarial/premortem, accepted). "4" omits the fifth |
| R3 | All are fixed in v2.1 | SUPPORTED | Re-read: "nothing verifies" narrowed with script evidence (H8); "(my inference)" added; pushback values now three plus "none"; v1 counts match R1; "proving an absence" quote replaced by "absence claims" |

## 6. Flags (none load-bearing)

1. Plan line 1 title still reads "plan v2 (draft; v1 checked and failed, v2 unchecked)", while line 81 says v2.1 is UNCHECKED. Stale label. Fix: retitle v2.1.
2. Line 41: "Tool-asking steps aren't judged as final answers, so a rejected final draft has no tool calls to undo" is an unlabelled inference. It also sits beside line 40's own point that server-run tools (advisor) are not in the tool list. Fix: label "(my inference)" and say "no client tool calls"; Spike 1 stop-reason logging covers it.
3. A4 above: "checker" loose for the parallel-audit-investigation example.
4. R2 above: "4 minor items" omits the accepted COULD-NOT-CHECK fifth.
5. H9 scope: plugin-supplied hooks were not enumerated. Fix: if wanted, grep enabled plugins' hooks.json for Stop/message hooks.

COULD-NOT-CHECK (accepted, not load-bearing): adversarial analysis and premortem attributions (plan lines 58-68), including the auditor's usage-policy/GDPR claims.
