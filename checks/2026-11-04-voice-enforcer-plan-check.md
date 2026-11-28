# Check receipt: voice-enforcer-plan.md

- Date: 2026-11-04
- File checked: /Users/andre.richardson/Documents/jackson-richards/drafts/voice-enforcer-plan.md (v1 draft)
- Checker model: Sonnet 5.5 (claude-sonnet-5-5), independent subagent
- Scope: factual claims against cited sources only. Design quality not judged.
- Atlas release read: v1.1.0 (expected_revision carried on every call after the first)
- Sources: `types/claude-code.d.ts` and `reference.md` (plugin-authoring, bundled 2.1.309), Agentic Atlas v1.1.0, HANDOFF.md
- **Verdict: FAIL** (zero UNSUPPORTED, zero COULD-NOT-CHECK, but several load-bearing claims are PARTLY supported; see the list at the bottom)

PASS rule used: zero UNSUPPORTED and zero COULD-NOT-CHECK on load-bearing claims. Under the fail-closed rule in CLAUDE.md I also treated PARTLY on a load-bearing claim as a blocker, so those items need rewording or a source before PASS.

## A. Mod API claims (d.ts = types/claude-code.d.ts, ref = reference.md)

| # | Plan line | Claim | Result | Source and quote |
|---|---|---|---|---|
| A1 | 35 | A `turn.step` hook can rewrite or drop the text pieces; this also changes what the transcript saves | SUPPORTED | d.ts 14518-14521: "a hook that rewrites them rewrites both, one that drops them all drops the block." Both = what the person watches and what the transcript records. |
| A2 | 36 | "a hook that calls it twice makes two" model requests | SUPPORTED | d.ts 12986-12987: "for `turn.step` a model request... a hook that calls it twice makes two." |
| A3 | 37 | `prompt.compose` is "the call the engine makes for every prompt it sends" | SUPPORTED (quote) | d.ts 3075: "`prompt.compose`, the call the engine makes for every prompt it sends." |
| A3b | 37 | So the mod can add a "last try failed" section before calling `next` again | COULD-NOT-CHECK | The docs do not say a second `next(e)` re-runs `prompt.compose`. The plan itself marks this "Unproven" and defers to spike 1. Honest, but it is the load-bearing step of the retry design. |
| A4 | 38 | `$.model.complete` always returns an answer or a stated reason (`isAnswered: false`) | PARTLY | ref line 199: "always resolves a result... `isAnswered`... or `isAnswered: false` with a `reason`". The same sentence adds: "only a request the engine refuses to send... rejects." So it can reject; the plan's "always" omits this. The plan's `.catch` covers it, but the sentence is overstated. |
| A4b | 38 | The reason "becomes a block" | n/a (design) | Design decision, not a doc claim. |
| A5 | 39 | A crashed guard fails open by default; a `.catch` handler fixes it | SUPPORTED | ref line 79: "what the guard judges goes on when it throws" without the handler. d.ts 4067: "a guard fails open unless its registration carries a `.catch`". |
| A5b | 39 | "Every hook gets `.catch(... -> block)`" works for a streaming `turn.step` hook | COULD-NOT-CHECK | The docs' `.catch` examples refuse with `{deny}`-style answers at non-streaming events. d.ts 9792 says `.catch` exists for registrations; d.ts 1208 gives a generator form of CatchHandler. The StreamHook doc (d.ts ~12951) adds "A chunk yielded stays: a hook that fails mid-stream is left, the rest from beneath it", meaning a failure after any text was yielded lets the rest of the reply through. Whether a catch can emit a block message in place of held text is not stated. Needs a spike. |
| A6 | 40 | Tool steps pass through; only the step with no tool calls is the final answer | PARTLY | d.ts 14444-14445: `toolUses` is "empty for a step that asks for none". That supports "no tool calls". It does not say such a step is the final answer. d.ts 14457 also shows API-run `serverToolUses` (advisor) that `toolUses` "never lists". A step with empty `toolUses` can still carry server tool use. Also `toolUses` arrives in the step result, after the text has streamed; the plan does not say how it knows to hold before the tool chunks arrive. |
| A7 | 33-35 | `isAnswered`, `TurnStepTextChunk`, `toolUses` on `TurnStepResult` exist as named | SUPPORTED | d.ts 6432 (`isAnswered: true`), 14523 (`TurnStepTextChunk`), 14445 (`toolUses: readonly TurnStepToolUse[]` in the step result). |
| A8 | 20, 76 | "show 'checking...'" via UI | SUPPORTED (weak) | ref line 199 names `$.ui.status`/`$.ui.toast`. Not checked beyond existence. |

## B. Agentic Atlas citations

| # | Plan line | Citation | Claim in plan | Result | Source and quote |
|---|---|---|---|---|---|
| B1 | 7 | the-contract-keystone # definition-the-analogy-declaration-versus-enforcement | Declaring a rule is not enforcing it | SUPPORTED | Section exists. "persuasion, not enforcement." and "aspirational until something checks it." |
| B2 | 8 | verification-asymmetry # model-and-claims | Program checks first, then model judge, then human | SUPPORTED | Determinism ladder: "Deterministic check -> cheap LLM verifier -> panel / voting -> unverifiable (human gate)". Plan drops the panel rung, which is fine. "Only where a check can tell good from bad" matches the coverage and "property of the (task, contract) pair" bullets. |
| B3 | 9 | verification-asymmetry # scope-and-boundaries-where-the-asymmetry-fails | Library names "proving an absence" as where checking fails | PARTLY | Section exists. Mode 3 is "Quantifier inversion. Absence claims". The words "proving an absence" in quotes are not the library's wording; the idea matches. Fix: drop the quotation marks or quote "Absence claims". |
| B4 | 11 | parallel-audit-investigation # implementation | Judge is a separate model with fresh memory; sees reply, box, rules, last message, never author's reasoning | PARTLY | Section exists. It shows a child given goal/world/license/return contract, with "an ordinary agent loop". It does not state fresh memory or exclusion of the author's reasoning, and it is about read-only investigation, not judging. Supports "hand a packed contract to a child". The fresh-memory claim rests on the HANDOFF line (B8), not this section. |
| B5 | 12 | no-duck-left-behind # implementation | Name what broke, one retry, then block; checker names broken rules, never fixes | PARTLY | Section exists. Supports naming errors ("missing duck_id: D-07") and retry with the errors, and "The receiver never authors a duck assignment". Does NOT support "one retry, then block"; no cap or block appears (the only cap is `MAX_ERRORS = 3`, an error-report size). |
| B6 | 13 | momentum # model-and-claims | Drift is real; earlier replies steer later ones | SUPPORTED | "a system-prompt persona measurably drifts within ~8 rounds (Li et al. 2024)"; "every continuation deposits fresh evidence of the pattern". |
| B6b | 13 | same | So the drift audit must run in a fresh memory, not self-review | PARTLY | Section supports the mechanism and "Only an input-changing boundary can subtract that trajectory". It does not discuss audit placement. The "so" is the plan's inference. The "every 4th reply" cadence (line 51) has no source; the section says drift appears within ~8 rounds. |
| B7 | 40 | the-contract-keystone # model-and-claims-one-move-three-names | Library warns about side effects of a discarded run | SUPPORTED | "a dispatch that wrote files, called an API... has already changed the world". |

## C. HANDOFF

| # | Plan line | Claim | Result | Source and quote |
|---|---|---|---|---|
| C1 | 11 | HANDOFF.md section 2 rule 6, Huang et al. 2023: checker is a separate agent that does not get the author's reasoning | SUPPORTED | HANDOFF.md line 47: "The checker gets only the claims and links, never my reasoning." and "Huang et al. 2023... ICLR 2024 (arXiv:2310.01798)". Note the rule says "2023" for the arXiv date and "ICLR 2024" for the venue; the plan uses 2023 only. Consistent with the source. |

## D. Factual statements with no source attached (or source does not match)

| # | Plan line | Statement | Status |
|---|---|---|---|
| D1 | 9 | "v0.5 leaked because it tried to prove an absence ('no praise') in free text with regex" | PARTLY. HANDOFF.md line 124 supports "polices free-form prose with regex... Each adversarial review found new back doors". It says nothing of "no praise" or of proving an absence; v0.5 policed fact and citation labelling. Plan attaches no HANDOFF citation. Fix: cite HANDOFF line 124 and drop the "(no praise)" example. |
| D2 | 7 | "Today's output style is text loaded at session start, and nothing verifies replies" | No source. Unchecked. |
| D3 | 60 | A small fast model (Haiku) is usable as judge via `$.model.complete`; cost/latency acceptable | No source. ref line 199 shows `$.model.complete({ model, prompt })` takes a model, so selection is plausible; Haiku availability not checked. Plan defers measure to spike 2. |
| D4 | 55 | "an adversarial analysis (attacker, skeptic, pessimist and auditor viewpoints) plus a premortem, run this session" and the per-finding attributions | COULD-NOT-CHECK. Refers to prior session output not present in the plan or in a cited file. Fix: link the analysis files or receipts. |
| D5 | 65 | The auditor's usage-policy and GDPR claims "came with no source" | COULD-NOT-CHECK, same reason as D4. |
| D6 | 51, 73 | The mod can keep its own reply counter, add a `/drift-check` command and a status line | No source. Reference mentions `$.ui.status` and slash commands in the skill description only. Not verified. |
| D7 | 47-49 | Rule paraphrases ("his words, shortened") match the Jackson Voice rules | COULD-NOT-CHECK. No Voice rules file is cited in the plan. Fix: cite the rules file. |
| D8 | 58 | Test set must come out BLOCKED; spot-read 1 in 10 | Design commitment, not a fact. |

## Non-SUPPORTED items (summary)

Load-bearing:
1. A3b: second `next(e)` rebuilds the prompt with a new section. COULD-NOT-CHECK. Plan flags it as Unproven; spike 1 decides.
2. A5b: a `.catch` that blocks works on a streaming `turn.step` hook. COULD-NOT-CHECK. Also d.ts says a mid-stream failure leaves the rest of the reply through, which cuts against fail-closed once any text is yielded.
3. A6: "no tool calls = final answer". PARTLY. Server-run tools are not in `toolUses`; stop reason and ordering not addressed.
4. A4: "always returns" omits that a refused request rejects. PARTLY.
5. B4: fresh-memory judge claim does not follow from the cited atlas section (rests only on HANDOFF rule 6). PARTLY.
6. B5: "one retry, then block" is not in the cited section. PARTLY.
7. D1: "v0.5 leaked because... absence ('no praise')" mismatches HANDOFF line 124. PARTLY.

Lower weight:
8. B3: quoted phrase "proving an absence" is not the library's wording.
9. B6b: "so drift audit runs fresh" is inference; "every 4th reply" unsourced.
10. D2, D3, D6: unsourced factual statements.
11. D4, D5, D7: refer to material not available to the checker (COULD-NOT-CHECK).

SUPPORTED without caveat: A1, A2, A3 (quote), A5, A7, B1, B2, B6 (first half), B7, C1.
