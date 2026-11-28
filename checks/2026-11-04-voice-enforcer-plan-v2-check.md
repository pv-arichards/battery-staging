# Check receipt: voice-enforcer-plan.md (v2)

- Date: 2026-11-04
- File: /Users/andre.richardson/Documents/jackson-richards/drafts/voice-enforcer-plan.md (v2)
- Checker model: Sonnet 5.5 (claude-sonnet-5-5), independent subagent, plan not edited
- Sources opened this session: plugin-authoring claude-code.d.ts + reference.md (grepped, line ranges read); 7 Atlas sections via atlas_read (coherence v1.1.0); HANDOFF.md; ~/.claude/output-styles/jackson-voice.md; ~/.claude/settings.json (hooks); checks/2026-11-04-voice-enforcer-plan-check.md (v1 receipt)
- **Verdict: FAIL** (one load-bearing claim is PARTLY: item 1)

## Mod API claims

| # | Plan claim | Result | Source / quote |
|---|---|---|---|
| M1 | turn.step streams; hook can rewrite/drop pieces; changes what transcript saves | SUPPORTED | d.ts 14335-14339: "What leaves the outermost hook is what is shown and recorded." |
| M2 | Retry inside same step: calling next twice makes two requests | SUPPORTED | d.ts 12987: "a hook that calls it twice makes two" |
| M3 | prompt.compose quote | SUPPORTED | d.ts 3075: "the call the engine makes for every prompt it sends" |
| M3b | "second call really rebuilds prompt" labelled Unproven | SUPPORTED (label present) | plan line 37 |
| M4 | $.model.complete returns isAnswered:false with reason, or throws if engine refuses to send | SUPPORTED | ref 199: "only a request the engine refuses to send ... rejects" |
| M5 | Crashed guard fails open unless .catch | SUPPORTED | ref 79: "goes on when it throws, answers a wrong shape" (without handler) |
| M6 | Streaming quote "A chunk yielded stays ..." | SUPPORTED | d.ts 12948-12949: "a hook that fails mid-stream is left, the rest from beneath it" |
| M6b | .catch on streaming hook can stop the stream: labelled Unproven | SUPPORTED (label present) | plan line 39 |
| M7 | Empty tool list does not prove final answer; server tools listed apart | SUPPORTED | d.ts 14455-14457 serverToolUses; "`toolUses` never lists them" |
| M7b | Stop-reason values: labelled Unproven | SUPPORTED (label present) | plan line 40. For reference d.ts 14585 lists the values (end_turn, tool_use, ...) |

## Atlas claims (all read at coherence v1.1.0)

| # | Plan claim | Result | Source / quote |
|---|---|---|---|
| A1 | the-contract-keystone declaration vs enforcement | SUPPORTED | "persuasion, not enforcement" |
| A2 | verification-asymmetry model-and-claims: program checks, then model judge, then human | SUPPORTED | determinism ladder: deterministic -> cheap LLM verifier -> panel -> human gate |
| A3 | scope-and-boundaries lists absence claims as failure place | SUPPORTED | "Quantifier inversion. Absence claims" |
| A3b | "'no praise' is a claim that something is absent" | PARTLY, not load-bearing | Plan's own inference, not labelled "my inference". Fix: add the label. |
| A4 | parallel-audit-investigation: checker should be a separate agent returning short verdict | PARTLY, not load-bearing | Section is a worked dispatch example (return contract "fewer than 15 lines"); it does not prescribe "a checker should". Claim is independently backed by HANDOFF rule 6. Fix: say "an example of" or drop the link. |
| A5 | no-duck-left-behind: name what broke, checker never fixes | SUPPORTED | "The receiver never authors a duck assignment"; errors named, then same task re-invoked |
| A6 | momentum: earlier replies steer later ones | SUPPORTED | "a system-prompt persona measurably drifts within ~8 rounds"; inference labelled "My inference" (present) |
| A7 | keystone one-move: side effects from thrown-away run | SUPPORTED | "a dispatch that wrote files ... has already changed the world" |

## HANDOFF / voice-style claims

| # | Plan claim | Result | Source / quote |
|---|---|---|---|
| H1 | §5 point 1: v0.5 policed free prose with regex, each review found gaps | SUPPORTED | HANDOFF line 124: "polices free-form prose with regex and heuristics" |
| H2 | §2 rule 6: separate checker, Huang et al. 2023, no reasoning | SUPPORTED | line 47: "gets only the claims and links, never my reasoning" |
| H3 | §2 rule 11: "One revision, then stop" | SUPPORTED | line 56: "One revision, then stop." |
| H4 | Every-4th-reply audit and "drift check" are his rules | SUPPORTED | voice.md: "Every 4th response, run an explicit audit"; "When I type "drift check"" |
| H5 | Rules table matches voice.md (own view first, no praise, confidence, label claims, pushback cause) | SUPPORTED | all present in voice.md |
| H6 | `pushback.cause` is "one of the four allowed values" | PARTLY, not load-bearing | voice.md names three causes (new evidence, sound argument, only pressure). The fourth is the plan's own design, never stated. Fix: list the four values in the plan. |
| H7 | v1 receipt: FAIL, 7 claims "only partly backed" | PARTLY, not load-bearing | v1 receipt exists with FAIL and 7 items, but 2 of them were COULD-NOT-CHECK, not PARTLY. |

## Other

| # | Plan claim | Result | Source |
|---|---|---|---|
| 1 | "Today's output style is text loaded at session start, and nothing verifies replies." **LOAD-BEARING (the problem premise)** | PARTLY | settings.json line 191: outputStyle "Jackson Voice" (loading half supported). "Nothing verifies replies" is unsourced and the global Stop hooks include speak-style-gate.sh, speak-style-len-backstop.sh, stop-verify.sh. I did not open them, so I cannot say they do not check voice. Fix: open those three scripts and state what they check, or narrow the claim to "nothing checks the Jackson Voice rules" with that evidence. |
| 2 | Adversarial analysis and premortem findings (plan lines 58-68) | COULD-NOT-CHECK, not load-bearing | Tool runs from the authoring session. |
| 3 | Haiku as judge | SUPPORTED (label present) | "my pick, not yet his decision" |

## Non-SUPPORTED list
1. Other-1: "nothing verifies replies" (load-bearing, PARTLY, blocks PASS)
2. A3b: unlabelled inference
3. A4: example not prescription
4. H6: "four allowed values" vs three in voice.md
5. H7: v1 count wording
6. Other-2: adversarial/premortem (COULD-NOT-CHECK, accepted)
