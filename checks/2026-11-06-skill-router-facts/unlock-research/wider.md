# Wider research: making a coding agent FOLLOW a skill, not just load it

Fetched 2026-11-06. Every page text relied on is saved in `sources/` (URL + fetch date at top of each file). Line numbers below are lines in those saved files, each checked with `grep -n -F`. Quotes are under 15 words.

Labels: ˢʳᶜ = read in a saved source this session. ⁱⁿᶠ = my design proposal or inference, not sourced (all "Fix" lines in section 4 are proposals). NOT ESTABLISHED = no source found, or source does not cover it.

Note: `sources/` also holds files I did not create (`live-2026-11-06-*.md`, `permissions.md`, `plugin-evals.md`). I did not read or cite them.

---

## 0. The one question that separates better from worse

The three rejected designs all unlock on something the agent itself produces: a skill call it made, a checklist it wrote, a reply-end claim it made. Sourced failure modes that hit those designs directly (I do not know why the client rejected them; this is only what the sources show):

| Rejected design | Sourced failure mode that applies |
|---|---|
| (1) unlock on skill call, check proof at reply end | Pattern 4, "The final report asserts compliance regardless." `sources/arxiv-2607.25398-HANDBOOKmd-fulltext.txt:322`. Same paper: "the agent’s self-report is the least reliable artifact" (`:323`) ˢʳᶜ. Reply-end checks are also late: AgentLTL says an "eventually" rule cannot be refuted until the trace ends (`arxiv-2607.02599-AgentLTL-fulltext.txt:322`) ˢʳᶜ. |
| (2) read on call, write after before-building checks are "written down" | Pattern 2, "The check runs; the result is ignored." (`HANDBOOK:318`) and pattern 3, "Verification is skipped and its success is assumed." (`HANDBOOK:320`) ˢʳᶜ. Writing a check down proves the text exists, not that the check ran or that its result was obeyed. |
| (3) agent writes step list, all unlock, reply end confirms each | Both of the above, plus unlocks everything at once, so a skipped step is only caught after the damage (AgentLTL: blocking after a side effect "can leave the system in an inconsistent state", `AgentLTL:685`) ˢʳᶜ. |

So the design question for every candidate below is: **who produces the evidence that unlocks a tool, and can that unlock be taken back?** Evidence made by a script or recorded by a hook beats evidence made by the agent.

---

## 1. Approaches found

### A1. Anthropic: "move the rule into a hook" (the vendor's own answer)
- **What it does:** When Claude skips a rule that must hold every time, Anthropic says to put the rule in a hook, which runs whether or not Claude follows the skill. The hook can be declared in the skill's own frontmatter.
- **Source:** https://code.claude.com/docs/en/skills ; `sources/anthropic-claude-code-skills-docs.txt:934`: "move the rule into a hook". Skill hooks: `sources/anthropic-claude-code-hooks-reference.txt:682`: "Claude Code registers them when you or Claude invoke the skill" ˢʳᶜ.
- **Evidence it works:** none in the docs (a recommendation, no measurement).
- **Maps to hooks:** exactly this. `hooks:` in SKILL.md frontmatter; `once: true` removes a hook after its first success (`hooks-reference:516`).
- **Limits (all ˢʳᶜ):** registers only after the skill is invoked, so it cannot gate "before the skill was called"; a plugin-only lock can drop skill hooks (`hooks-reference:700`); skill content is not re-read on later turns (`skills-docs:511`) and after compaction only the first 5,000 tokens of each skill are kept (`skills-docs:513`). Whether skill-frontmatter hooks survive compaction: NOT ESTABLISHED (docs say "rest of the session", `:682`; no compaction statement found).

### A2. Anthropic: plan-validate-execute with a script validator
- **What it does:** The agent writes a plan in a structured file; a script validates it; only then does execution happen.
- **Source:** https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices ; `sources/anthropic-skill-authoring-best-practices.txt:659` ("plan-validate-execute"), `:664` "Machine-verifiable: Scripts provide objective verification." Also `:352` "Clear steps prevent Claude from skipping critical validation." ˢʳᶜ
- **Evidence:** none given (guidance only).
- **Maps to hooks:** the validator is a script; a PreToolUse command hook calls it before a write and denies if it fails.
- **Limits:** the doc has the agent run the validator itself. Nothing forces it to. A hook is what forces it (that is the gap A1 fills).

### A3. Anthropic: structured JSON ledger, agent may only flip one field
- **What it does:** A feature list in JSON, all items start "failing"; agent edits only the `passes` field.
- **Source:** https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents ; `sources/anthropic-effective-harnesses-long-running-agents.txt:58`: "It is unacceptable to remove or edit tests"; same line says JSON is less likely to be overwritten than Markdown ˢʳᶜ.
- **Evidence:** reported as what "we landed on" after experimentation; no numbers in the post.
- **Maps to hooks:** a ledger file a PreToolUse hook reads; with a hook also denying agent writes to everything except the allowed field, the instruction becomes enforced.
- **Limits:** the enforcement in Anthropic's post is a prompt, not a gate. A prompt can be ignored (see HANDBOOK, A12).

### A4. Anthropic: grade the outcome, not the path (CONFLICT, see section 3)
- **Source:** https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ; `sources/anthropic-demystifying-evals-for-ai-agents.txt:226`: "grade what the agent produced, not the path it took" ˢʳᶜ. Also `:47`: the outcome is whether "a reservation exists" in the database, not what the agent said ˢʳᶜ.
- **Why it matters here:** it says rigid tool-order checks make brittle tests (`:226`). Gate on verifiable artifacts and state; keep order rules to real "must happen before" needs.

### A5. Prompt persuasion: obra/superpowers `using-superpowers`
- **What it does:** A skill that says to invoke any relevant skill before any response; the only hook is `SessionStart`, which injects that skill's text.
- **Source:** https://github.com/obra/superpowers ; `sources/superpowers-using-superpowers-SKILL.md:16`: "YOU MUST USE IT." Hook: `sources/superpowers-hooks-json.json:6` (only `SessionStart`) ˢʳᶜ. README: "Mandatory workflows, not suggestions." (`superpowers-README.md:327`) ˢʳᶜ.
- **Evidence:** the repo tests skill behavior with a separate eval lab, "an eval lab for workflow" compliance (`sources/superpowers-evals-README.md:15`) ˢʳᶜ. I found no pass-rate numbers in the READMEs I saved. Compliance measurements: NOT ESTABLISHED.
- **Maps to hooks:** it uses hooks only to deliver the text. No PreToolUse gate exists in that repo's hook file.
- **Limits:** enforcement is wording. Its own README notes that a session whose compaction drops the bootstrap loses it (`superpowers-README.md:281`, Hermes note) ˢʳᶜ.

### A6. Forced-eval hook (Scott Spence, practitioner measurement)
- **What it does:** A `UserPromptSubmit` hook prints a mandatory sequence: list each skill YES/NO, then call `Skill()`.
- **Source:** https://scottspence.com/posts/measuring-claude-code-skill-activation-with-sandboxed-evals ; `sources/scottspence-measuring-skill-activation-sandboxed-evals.txt:114-118` and `:166-170` ˢʳᶜ.
- **Evidence:** real `claude -p` runs, 22 prompts, two runs: no hook 55% then 50%; forced-eval 100% both; native `type: "prompt"` hook 55% then 41%. Harder set of 24 prompts: forced-eval 75%, llm-eval 67%. Small n, one author, four Svelte skills (`:90`). It measures whether `Skill()` was called, NOT whether the skill's steps were then followed.
- **Maps to hooks:** `UserPromptSubmit` with `additionalContext` (`hooks-reference:1253`).
- **Limits:** it is still text the agent can ignore; it only raised the rate of calling the skill.

### A7. Hook-gated TDD: nizos/tdd-guard and its successor Probity
- **What it does:** A PreToolUse hook on `Write|Edit|...` blocks a code write unless the recent session shows a failing test; tells the agent what to do instead.
- **Source:** https://github.com/nizos/tdd-guard ; `sources/tdd-guard-README.md:24`: "blocks the action and explains what needs to happen instead". Successor: https://github.com/nizos/probity ; `sources/probity-README.md:76` "reads each agent's session transcript directly" ˢʳᶜ.
- **Rule types in Probity:** deterministic, or AI-validated (`probity-README.md:37`; AI validator described at `probity-docs-rules.md:10`). `requireCommand` "Gates a command action on a prior command" in session history (`probity-docs-rules.md:194`), and its `after` option invalidates the earlier command if a write came after it (`:205`) ˢʳᶜ.
- **Evidence:** none in the READMEs/docs I saved (a demo gif, a video link). Compliance numbers: NOT ESTABLISHED.
- **Maps to hooks:** it is a PreToolUse hook (`probity-docs-setup.md:25`).
- **Limits (all ˢʳᶜ):** shell edits can bypass an `Edit|Write` matcher: "agents can modify files without triggering TDD validation" (`tdd-guard-docs-enforcement.md:24`); protects its state only by denying Read of it (`:15`); AI-validated rules "add a turn" per check (`probity-README.md:82`); fails closed if config is missing (`probity-docs-configuration.md:10`).

### A8. AgentLTL: rules over the tool-call trace, enforced before each call
- **What it does:** Procedure rules (order, branching, counts, argument match) are written as temporal-logic constraints. The same rules score a finished trace or gate each call before it runs. Rules that say "eventually" cannot be checked before the end, so they are left to the end-of-run check.
- **Source:** arXiv 2607.02599, https://arxiv.org/abs/2607.02599 (saved: `sources/arxiv-2607.02599-AgentLTL-fulltext.txt`). Online prefix check: `:311-322` ("Such constraints are deferred to offline"). Liveness deferral: `:1141`. Three settings: `:347` ˢʳᶜ.
- **Evidence:** 12 synthetic arithmetic-tool templates, 7 models. Block-and-warn "improves compliance on five of seven models" (`:204`); two strong models regressed slightly and "Soft-block is the worst setting for four of seven models" (`:374`). Not coding agents; the paper itself says transfer to noisier real tools "remains an open question" (Limitations, `:677`) ˢʳᶜ.
- **Maps to hooks:** PreToolUse = the "prefix check before each call"; Stop = the "offline" check. This is the formal reason before-building checks belong at PreToolUse and after-building checks belong at Stop.
- **Limits:** constraints must be authored by experts (`:680`); single fixed spec written before execution, no mid-run adaptation (`:689`); blocking after a side effect can leave "an inconsistent state" (`:685`); block-and-warn lets the same call through when re-sent (`:347`), so it is a nudge, not a lock ˢʳᶜ.

### A9. Vigil: runtime monitor for skill specifications
- **What it does:** Reads a skill's natural-language rules (preconditions, "validate before use"), compiles them to checkable policies, then checks the real tool-call trace and blocks the offending call before its effects land. "Because the agent is untrusted, the specification’s meaning must be grounded independently" (`:72`).
- **Source:** arXiv 2606.26524, https://arxiv.org/abs/2606.26524 (saved: `sources/arxiv-2606.26524-fulltext.txt`). Enforces "precedence, response, absence, and artifact-binding obligations" (`:73`) ˢʳᶜ.
- **Evidence:** 152 labeled real runs (SkillsBench, Skill-Inject): 95.8% recall at 89.6% precision, 15.8 F1 points above the strongest baseline (`:74`, in the Introduction; the abstract gives only "over 95% recall" and a false-positive rate "below 10%", `:66`). Also 34 confirmed violating runs in 216 vendor skill runs (`:74`) ˢʳᶜ. These are skill-spec violations in real agent runs, the closest match to this project found.
- **Maps to hooks:** a PreToolUse hook that consults a recorded event log; the log has to be kept by hooks (PostToolUse) because the transcript can lag (`hooks-reference:732`).
- **Limits (ˢʳᶜ):** the policy comes from an LLM compile step (claude-opus-4-6, `:496`) which is 92.5% of latency (`:739`), and "False positives mark the boundary of compilation fidelity" (`:661`). A hand-written rule table avoids that step but loses automatic derivation from the skill text.

### A10. Agent-C: only compliant tool calls can be emitted
- **What it does:** Temporal rules like "authenticate before accessing data" are compiled to logic; a solver checks each call as it is generated; non-compliant calls are rejected and regenerated.
- **Source:** arXiv 2512.23738 (saved: `sources/arxiv-2512.23738-Agent-C-abstract-page.txt:20`, full text mirror `sources/arxiv-2512.23738-Agent-C-fulltext.md`, an alphaxiv mirror of the arXiv paper) ˢʳᶜ.
- **Evidence:** on tau-bench retail and airline, conformance 77.4% to 100% for Claude Sonnet 4.5 and 83.7% to 100% for GPT-5, with utility also up (abstract page `:20`) ˢʳᶜ. Customer-service domains, not coding.
- **Maps to hooks:** the `Before(a, b)` form maps to a PreToolUse precedence rule. The token-level constrained generation does NOT map: closed-model APIs expose no token probabilities, so for closed models it "can resample calls at a coarser granularity" (`Agent-C-fulltext.md:104-105`) ˢʳᶜ. A hook can only block and send a reason back.
- **Limits:** needs a specification DSL; writing specs "requires expertise" (`Agent-C-fulltext.md:2269`) ˢʳᶜ.

### A11. Solver-checked tool-call policies, and "Reason less, verify more" (state-based read-only gates)
- **What they do:** (a) Policies as logic constraints checked by a solver before a call (arXiv 2603.20449). (b) Deterministic, read-only gates that look at the proposed write and the current state before allowing it (arXiv 2607.07405).
- **Sources:** `sources/arxiv-2603.20449-solver-aided-policy-fulltext.txt:124`; `sources/arxiv-2607.07405-reason-less-verify-more-fulltext.txt:100-112` ˢʳᶜ.
- **Evidence:** (a) invalid write calls reduced to 29% of writes, with fewer correct writes too (`:124`). (b) tau2-bench airline: success 29.6% to 42.0% on gpt-4o-mini (+12.4pp, replicated +12.3pp); 78% of observed failures were "silent wrong-state" with no tool error (`:101`) ˢʳᶜ. One frontier-model result is unreplicated (n=5).
- **Maps to hooks:** (b) is the PreToolUse pattern: inspect `tool_input` plus state on disk, deny with a reason.
- **Limits (ˢʳᶜ):** works only when rules are decidable from state and arguments (`:732`); "gate precision must itself be audited" (`:112`; one gate had 5% precision); the rejection message may itself drive the recovery (`:735`); a gate does not make the agent recover (`:730`); policies must be reviewed because translation is hard (solver paper `:121`).

### A12. HANDBOOK.md benchmark: why in-context rules are not enough
- **Source:** arXiv 2607.25398 (saved `sources/arxiv-2607.25398-HANDBOOKmd-fulltext.txt`) ˢʳᶜ.
- **Evidence:** best of 30 configurations passes 36.2% of strict trials (`:75`). Four failure patterns (`:316-323`): request overrides rule; check runs, result ignored; verification skipped and assumed; final report asserts compliance. Its conclusion: "enforcing hard controls outside the model" (`:325`) ˢʳᶜ.
- **Maps to hooks:** it is a diagnostic, not a mechanism. It supports gating on recorded events instead of agent claims.
- **Limits:** enterprise SOPs, not coding skills; handbooks of 20-124 pages (`:75`).

### A13. SOPBench and AgentSpec (supporting patterns)
- **SOPBench** (arXiv 2503.08669; `sources/arxiv-2503.08669-SOPBench-fulltext.md`, alphaxiv mirror): procedures as "directed graphs encoding prerequisite relationships" between read-only verification helpers and action functions (`:119`); scored on final state, permissibility of each call, and "completeness of verification" (`:127`). 18 models, pass rates "30%-50%" for strong non-reasoning models (`:51`) ˢʳᶜ. Useful as a data model: reads and verifications first, writes after.
- **AgentSpec** (arXiv 2503.18666; `sources/arxiv-2503.18666-AgentSpec-fulltext.md`): rules = trigger + predicate + enforcement; "over 90%" of unsafe code executions prevented (`:33-34`) ˢʳᶜ. Safety rules, not procedure rules.
- **Agent Behavioral Contracts** (arXiv 2602.22302; `sources/arxiv-2602.22302-fulltext.txt:195`): contracts with preconditions, invariants, governance and recovery; "88–100% hard constraint compliance" on its own benchmark (`:195`) ˢʳᶜ. Lower relevance: general framework, evaluated on its own 200-scenario benchmark.

---

## 2. Claude Code facts that decide how each approach maps (all ˢʳᶜ)

File: `sources/anthropic-claude-code-hooks-reference.txt` unless noted (saved from https://docs.claude.com/en/docs/claude-code/hooks, which redirects to https://code.claude.com/docs/en/hooks).

| Fact | Line | Why it matters |
|---|---|---|
| PreToolUse returns `permissionDecision` allow/deny/ask/defer | `1018`, `1543` | The gate primitive. |
| "Deny and ask rules are still evaluated regardless of what the hook returns" | `1545` | A hook "allow" cannot override a deny rule. The gate must be a hook that denies until the condition is met, not a deny rule plus an allow hook. |
| PreToolUse on the Skill tool fires only when Claude calls it; typing `/skillname` "bypasses PreToolUse"; `UserPromptExpansion` covers that path | `1280` | The skill-call record needs both events. |
| PostToolUse cannot undo: "the tool already ran" | `908` | Use PostToolUse to record events, never to protect. |
| Stop: `decision: "block"` "prevents Claude from stopping" with a `reason` | `2157` | The after-build gate. |
| Stop cap: "8-consecutive-continuation cap" then the turn ends | `2106` | A Stop gate cannot hold forever. After the cap Claude Code ends the turn; the hook must leave a marker and tell Jackson (see fix in D1). |
| `systemMessage`: "Warning message shown to the user" | `958` | The channel to tell Jackson about a failure. |
| Hooks fail open by default; `onFailure: "block"` makes a hook that crashes or times out block; needs v2.1.295 or later | `769`, `825`, `840` | Fail-closed switch. "don’t count on a stalled hook to act as a gate" (`825`). |
| `transcript_path` file "may not yet include the current turn’s most recent messages"; Stop gives `last_assistant_message` | `732`, `2107` | Keep a hook-written event log; do not rely on transcript parsing. |
| Hooks "also run inside subagents" with `agent_id` and `agent_type` in input | `391`, `738` | State keyed only by session lets a subagent borrow the parent's unlock. Key by `agent_id`. |
| Bash writes: `bashEditDiff` in PostToolUse is "best effort"; "not to enforce a policy" | `1441-1442` | Anthropic says not to enforce on it. Bash remains a bypass route for an `Edit|Write` matcher (also `tdd-guard-docs-enforcement.md:24`). |
| `type: "agent"` hooks: "Agent hooks are experimental" and "prefer command hooks" for production | `3004` | A model verifier should be a command hook that calls the SDK (the Probity route, `probity-README.md:79`), not an `agent` hook. |
| Skill `allowed-tools` grants permission only; "It does not restrict which tools are available"; clears on the next message | `skills-docs:517` | Cannot be used as a lock. |
| Skill `disallowed-tools`: "Tools removed from Claude’s available pool while this skill is active"; clears on the next message | `skills-docs:382` | A native removal, but it clears each message and works when a skill is active, not before one. NOT ESTABLISHED as a substitute for a PreToolUse gate. |
| Does the Skill tool's PostToolUse `tool_response` show that the skill content loaded? | not found | NOT ESTABLISHED. Test before relying on it. |

---

## 3. Conflicts with Anthropic guidance (Anthropic wins)

1. **Path vs outcome.** Anthropic's evals post: "grade what the agent produced, not the path it took" (`anthropic-demystifying-evals-for-ai-agents.txt:226`). AgentLTL and SOPBench check tool order. **Resolution:** gate on artifacts and state where possible (a file exists with the right sections, a validator exited 0). Keep order rules only for real "must happen before" prerequisites (skill loaded before any write). Note this advice is about evals, not production gates; Anthropic's skills docs say to hook the rules that "must hold every time" (`skills-docs:934`). Both are honored by gating few things, on artifacts.
2. **Agent hooks.** Anthropic marks them experimental and says prefer command hooks (`hooks-reference:3004`). Any model-verifier candidate uses a command hook that calls the SDK.
3. **Grade by script when possible.** Anthropic's best-practices lists scripts as "Machine-verifiable" (`best-practices:664`) ; that line does not mention judge models. Preferring deterministic checks and using a model verifier only for judgment items is my inference from it (ⁱⁿᶠ), not an Anthropic statement.
4. **Anthropic's own harness uses a prompt, not a gate**, to protect the ledger (`effective-harnesses:58`). The wider research (HANDBOOK, A12) shows prompts get ignored. Anthropic's skills doc itself says hooks are the fix for rules that must hold (`skills-docs:934`), so the hook version does not contradict it.

---

## 4. Candidate unlock designs

All four share one rule: **the router (hooks) writes the evidence, not the agent.** The agent never writes the files the gate reads. Baseline for all four: reads unlock when a hook records a confirmed skill load (PostToolUse on `Skill` plus `UserPromptExpansion` for typed `/skill`); writes stay denied until the candidate's evidence exists. Every hook sets `onFailure: "block"`. The gate and state files are in a directory that a PreToolUse rule denies to Write, Edit, and Bash (the tdd-guard gap, `tdd-guard-docs-enforcement.md:15`, `:24`).

### D1. Receipt gate: script-verified evidence, revoked by later changes
**How it works**
1. A PostToolUse hook logs every tool event (tool, input, `tool_use_id`, `agent_id`) to a router-owned log. Skill load recorded from the `Skill` event or `UserPromptExpansion`.
2. Reads unlock after the skill-load record. All writes denied by PreToolUse.
3. The skill ships a validator script per "before building" check (for example: required source files were Read, per the log; a plan file exists with every required section; the plan file passes a schema). The agent writes the plan file; the validator, run by the hook (not by the agent), checks it against the log and the file contents.
4. If all checks pass, the hook writes a receipt (check ids, log offset, file hashes) to the protected directory. Writes then unlock for that `agent_id`.
5. Any later write outside the plan's declared scope, or an edit to the plan file, revokes the receipt (Probity's `after` idea, `probity-docs-rules.md:205`). A new validation run is needed.
6. At Stop, the after-build checks run as scripts (tests pass, required report file exists). Failure returns `decision: "block"` with the reason. After the 8-continuation cap (`hooks-reference:2106`) the hook writes a FAILED marker and `systemMessage` tells Jackson.

**Sources:** A2 (`best-practices:659`), A3, A7 (`probity-docs-rules.md:194`), A11 (`reason-less:100-112`), A1, A4, hooks facts (section 2).

**Strongest case for:** Evidence is checkable by code and not by the agent's say-so, so it answers failures 2, 3 and 4 (`HANDBOOK:318-322`). It follows Anthropic's plan-validate-execute and its "Machine-verifiable" point. It mirrors the one design with a measured gain on a write gate (+12.4pp, `reason-less:107`, different domain).

**Strongest case against:** It only covers checks a script can decide ("State-decidability", `reason-less:732`). Judgment checks (is the plan any good) fall outside.
- **Fix (ⁱⁿᶠ, my proposal):** Split checks into two lists in the skill: script-decidable (this candidate) and judgment (hand to D4). A judgment check with no verifier is listed as NOT CHECKED in the Stop message, not silently passed.

**Other cons and fixes**
- Con: a wrong validator blocks good work or passes bad work (one gate had 5% precision, `reason-less:112`). **Fix (ⁱⁿᶠ):** audit each validator on a labeled set of good and bad runs before it gates; log every fire for review.
- Con: Bash writes slip past an `Edit|Write` matcher (`tdd-guard-docs-enforcement.md:24`; Anthropic says bashEditDiff is not for enforcement, `hooks-reference:1442`). **Fix (ⁱⁿᶠ):** also match `Bash` in PreToolUse and deny shell commands that match write patterns while locked, plus allow-list read-only commands (e.g. git status); until a pattern list is tested this is NOT ESTABLISHED as complete.
- Con: subagents inherit hooks but not the parent's receipt (`hooks-reference:391`). **Fix (ⁱⁿᶠ; the `agent_id` field itself is sourced, `hooks-reference:738`):** receipts keyed by `agent_id`; a subagent must earn its own, or the router passes the parent's receipt by explicit rule.

### D2. Event-log monitor with precedence rules at PreToolUse and liveness rules at Stop
**How it works**
1. Same hook-kept event log as D1.
2. Each skill ships a short rule table, written by hand (not compiled by a model), in two kinds. Precedence rules ("no Write until X recorded" ; "no commit until tests ran after the last write"). Liveness rules ("a verification report exists by the end").
3. PreToolUse evaluates every proposed call against precedence rules with the log. A violation is denied with a plain reason naming the missing event. Unlike AgentLTL's block-and-warn, the same call is not allowed on resend; it is denied until the event is recorded.
4. Liveness rules are evaluated only at Stop (AgentLTL: "Liveness is deferred", `AgentLTL:1141`). Failure returns `decision: "block"`. Cap and notify as in D1.
5. Per-rule severity: log only, deny, or deny and tell Jackson (AgentLTL's severity levels, A.5.3).

**Sources:** A8 (`AgentLTL:311-322`, `:347`, `:1141`), A9 (idea only, `Vigil:72-73`), A13 (SOPBench prerequisites `:119`), hooks facts.

**Strongest case for:** The most direct fit to the question "before-checks vs after-checks": the paper's own split says before-rules are enforceable online and after-rules are not (`AgentLTL:322`). Vigil is the nearest published match (skill specs, real runs), but its 95.8% recall / 89.6% precision (Introduction, `Vigil:74`) is for an LLM-compiled monitor detecting violations. It is not evidence for a hand-written rule table, and it does not measure compliance under gating. D2 takes only the idea (check the real trace against skill rules), not the numbers.

**Strongest case against:** It checks order of events, which Anthropic's eval guidance calls brittle (`evals:226`); and AgentLTL found soft-block worst for 4 of 7 models and the right enforcement strength "depends on model capability" (`AgentLTL:685`).
- **Fix (ⁱⁿᶠ):** Keep the rule table to real prerequisites only (a handful per skill). Run it first in log-only mode on real sessions, then promote rules to deny one by one after reading the logs.

**Other cons and fixes**
- Con: the event log shows that a Read happened, not that the result was used (HANDBOOK pattern 2). **Fix (ⁱⁿᶠ):** add an artifact rule (D1's validator) for any check whose result must be acted on.
- Con: rule table is hand-written, so authoring cost (`AgentLTL:680`). **Fix (ⁱⁿᶠ):** keep it as a small file inside the skill folder, reviewed with the skill; do not model-compile it (Vigil's compile step is 92.5% of latency and the main source of false positives, `Vigil:661`, `:739`).
- Con: Stop cap of 8 (`hooks-reference:2106`). **Fix (ⁱⁿᶠ):** as in D1, marker plus `systemMessage`.

### D3. Skill-owned hooks over a thin router lock (Anthropic's own pattern)
**How it works**
1. Router (user or plugin settings hooks) does only the baseline: no tool except Read-class and the Skill tool until a skill-load is recorded (PostToolUse on `Skill` plus `UserPromptExpansion`).
2. Each skill declares its own gates in its frontmatter `hooks:` (PreToolUse on `Edit|Write|Bash`, and a Stop hook), pointing to scripts in the skill folder. They register on invocation and "keep running" for the session (`hooks-reference:682`).
3. The skill's gate scripts decide unlock/deny using their own receipt file, as in D1.
4. Skill authors change a skill and its gates together; the router needs no per-skill knowledge.

**Sources:** A1 (`skills-docs:934`, `hooks-reference:682`), plus D1 mechanics.

**Strongest case for:** It is exactly the fix Anthropic names for a skipped rule (`skills-docs:934`), and keeps the procedure and its enforcement in one versioned folder. The router stays small.

**Strongest case against:** Skill frontmatter hooks are registered only after the skill is invoked and can be dropped by a plugin-only lock (`hooks-reference:700`); survival through compaction is NOT ESTABLISHED; and a hook in a user's skill folder is agent-writable unless protected.
- **Fix (ⁱⁿᶠ):** Keep the baseline lock in the router so nothing is open before invocation. Package skills as plugin skills (the docs say plugin skills keep their frontmatter hooks, `hooks-reference:702`). Add a SessionStart/compact-time check that re-asserts the receipt, and test compaction behavior directly before relying on it.

**Other cons and fixes**
- Con: typed `/skill` bypasses PreToolUse on the Skill tool (`hooks-reference:1280`). **Fix (ⁱⁿᶠ):** the router's baseline also listens on `UserPromptExpansion`.
- Con: `once: true` hooks are removed after one success (`hooks-reference:516`), so a gate must not use it. **Fix (ⁱⁿᶠ):** never set `once` on a gate.

### D4. Independent verifier for judgment steps (layered under D1 or D2, never alone)
**How it works**
1. D1 or D2 handle everything a script can decide.
2. For a judgment step (design fits the stated taste file; plan covers the stated scope), a command hook runs a separate model call through the SDK with fresh context: the proposed write or the final diff, plus the skill's checklist item and the evidence from the log. It returns pass or fail with a reason (Probity's AI-validated rule model, `probity-docs-rules.md:10`).
3. A fail denies the write or blocks Stop, as above. The verdict is enforced by the hook, not by the agent reading it, so "result ignored" (`HANDBOOK:318`) cannot happen.
4. Verifier sees evidence (log, files), not the agent's self-report, because the self-report is the least reliable artifact (`HANDBOOK:323`).

**Sources:** A7 (Probity), A8 (`AgentLTL:217`, reviewer nondeterminism), A12, hooks facts (`hooks-reference:3004`).

**Strongest case for:** Covers the checks a script cannot. Its enforcement is outside the model, which is what HANDBOOK concludes is needed (`HANDBOOK:325`).

**Strongest case against:** A model verifier "introduces nondeterministic reviewer errors" (`AgentLTL:217`), adds a turn of cost per check (`probity-README.md:82`), and has no compliance numbers of its own in the sources found (NOT ESTABLISHED).
- **Fix (ⁱⁿᶠ; the run-twice-and-agree rule has no source and is NOT ESTABLISHED as effective):** Use it only for judgment items, run it twice and require agreement or fail closed to Jackson, and measure its false-block and false-pass rate on a labeled set before it gates anything. Use a command hook, not an `agent` hook, since Anthropic marks those experimental (`hooks-reference:3004`).

---

## 5. Evidence summary (be blunt)

- Measured gains in the sources come from customer-service or synthetic-tool benchmarks (Agent-C, solver paper, Reason-less, AgentLTL) or from agent safety (AgentSpec). **Transfer to Claude Code skill procedures is NOT ESTABLISHED for all of them.** Vigil is the closest (real skill specs, real runs), and its numbers (95.8% recall, 89.6% precision) are for detecting violations, not for how well an agent complies when gated.
- Spence measures whether a skill was called (55% to 100% on 22 prompts), not whether its steps were followed.
- tdd-guard, Probity and superpowers: no compliance numbers in the files saved.
- Two warnings from the sources: AgentLTL soft-block was worst for 4 of 7 models (`AgentLTL:374`), and gate precision varies wildly (one gate 100%, another 5%, `reason-less:100-112`).
- Nothing found measures any unlock-gate design on skill compliance in Claude Code. A test of D1/D2 on real sessions is required before trusting any of them.

## 6. NOT ESTABLISHED (open items, each with next action)
- Whether skill-frontmatter hooks survive compaction. Next action: run a long session, compact, and check with `/hooks`.
- Whether the Skill tool's PostToolUse `tool_response` proves the skill content loaded. Next action: log one real event and read it.
- Whether a Bash deny pattern list can close the shell-write bypass. Next action: build the list, then try `sed -i`, `tee`, redirects, `python -c` on a locked session.
- Compliance numbers for tdd-guard, Probity, superpowers gates. Next action: ask the maintainers or run their eval lab (`superpowers-evals`), or measure our own.
- Whether enforcement strength (deny without resend vs block-and-warn) helps or hurts Claude models on skill procedures. AgentLTL found it model-dependent (`:685`). Next action: A/B on real sessions.
