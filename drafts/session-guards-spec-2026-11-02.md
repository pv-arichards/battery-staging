UNCHECKED: no second agent has checked this spec yet, and nothing in it is built.

# Session guards: what fails in long sessions, and the machine checks that would stop it

## The virus and the cure (added 2026-11-02 after Jackson: "offer me a cure for the virus that you are")

[Inference] One cause sits under F1 to F6 below: the same model writes the work, judges it, and says it is done, and his rules reach me as advice I read, not as tests I must pass. Nothing outside me forces a check before I deliver. His own deep-learn skill cites the research for why this fails: a model alone "struggle[s] to self-correct... without external feedback" (Huang et al., 2023, arXiv:2310.01798; quoted in .claude/skills/deep-learn/SKILL.md; I have not opened the paper this session, so this is [Unverified] beyond the skill's own text).

Cure, in one piece (each part is tested on real hook input and checked by a second agent before the next):
1. **No receipt, no done, enforced by the harness.** Switch on the fail-closed deep-learn-guard in Claude Code and run its live acceptance test, which was never done (only one logged event, 2026-09-24). Needs a change to Jackson's hook settings, so it needs his yes.
2. **His rules become tests.** Turn each rule in his memory notes and CLAUDE.md files into a registry row: the exact check that catches a break, or "human gate" where no machine check is possible. A rule with no check is a rule I will break again.
3. **Writer is never the checker.** Anything saved or handed over goes to a separate checker agent automatically, not when he remembers to say "check".
4. **Spec before work.** A "done means" file must exist before a multi-step loop starts (layer 4 below).
5. **Measure.** Every blocked break is logged. A falling count is the proof; the baseline is what he repeats in his own messages (harvest_his_words.py).

Limits, stated plainly: a chat reply cannot be unsent, so a Stop-hook block makes me rewrite and he sees the cost; some rules cannot be machine-checked; nothing here promises zero errors. It reduces what reaches him unflagged.

Written 2026-11-02 after Jackson said the failure is mine and it needs mechanisms, not more instructions. Everything under "Evidence" was opened this session. Anything not opened is marked [Unverified].

## Evidence: what I did wrong this session

| # | Failure | Evidence (file opened this session) |
|---|---|---|
| F1 | Claimed more than his words or marks said ("you said you want to stay deep in the code" was a Like mark) | checks/2026-11-02-0623-enough-answers-claims.md, claim 3 |
| F2 | Handed over work I had not run for real: first a markdown document when he wanted multiple choice; then a ranking section that lost his picks | drafts/engineer-direction-record.md R150, R156-158 |
| F3 | Long, tabled replies against "Talk simply" and Jackson Voice | memory index "Talk simply"; the output style text; no measurement taken [Unverified: word counts] |
| F4 | No written "done means" before starting the audit loop, so "exhaustive" had no end (6 rounds) | checks/2026-11-02-ledger-round1 to round6 receipts |
| F5 | His messages recorded by hand and late (R214 was missing until a round 4 auditor flagged it; two later messages were logged late at R218) | checks/2026-11-02-ledger-round4-semantic.md F01 |
| F6 | Method decisions (stop rule, scope) lived only in chat until round 3 and 5 | ledger header, edited rounds 4 and 5 |

## What already exists (opened this session)

| Mechanism | State | Evidence |
|---|---|---|
| check_commands_run.py (blocks a reply that hands him an unrun command) | LIVE as a Stop hook | ~/.claude/settings.json line 98 |
| check_named_skills.py (routes skills he names) | LIVE as a UserPromptSubmit hook; it fired in this session | settings.json; the hook text in this session |
| harvest_his_words.py (copies out every message he typed, no AI) | BUILT 2026-11-02, NOT wired as a hook | tools/harvest_his_words.py header; no match in settings.json |
| deep-learn-guard v0.5 (claim labels, receipts, fail closed) | BUILT for Cowork (upload as a plugin); not in Claude Code settings; its log has one line, from 2026-09-24; the acceptance run was never done | hooks-build/README.md, ACCEPTANCE.md, checks/hook-events.jsonl |
| rubrix speak-style-gate.sh and speak-style-len-backstop.sh | LIVE but LOG-ONLY (demoted 6/22 and 9/10); built for the Rubrix Voice style, not Jackson Voice; length cap 200 words, measured only | the two script headers |
| PreToolUse gauntlet-gate on Write/Edit | LIVE [Unverified: what it checks; not opened] | settings.json |

Why the guard was never installed in Claude Code: [Unverified]. Ask Jackson.

## Mechanisms to build, in order, one partition at a time

Each one is built, then checked by a second agent with a receipt, then approved by Jackson, before the next starts. Each is fail closed unless Jackson says otherwise for that one.

| Layer | Stops | Mechanism | Done means (tested on real hook input, not only unit tests) |
|---|---|---|---|
| 1 | F5 | A UserPromptSubmit hook that appends each prompt of his, word for word, with a timestamp, to a private raw-words file before I do anything. No AI. | After 3 test prompts the file holds all 3 verbatim, in order; a failing write blocks the prompt with a clear message; a prompt made only of a skill command is still logged. |
| 2 | F1 | A Stop hook that blocks a reply containing "you said / you told me / you wrote / you stated" unless the same reply quotes words that appear in the layer 1 file; marks he only clicked are never "said". | Test replies: a real quote passes; the "stay deep in the code" sentence is blocked; a paraphrase with no quote is blocked. |
| 3 | F2 | A Stop hook: if the reply links an artifact published this session, require a browser or preview call after the publish in the transcript; otherwise block. | Fixture transcripts with and without the call. |
| 4 | F4, F6 | A PreToolUse gate on the Agent tool: before a second batch of audit agents, a spec file with a "Done means" section must exist and be newer than the session start. | A run with no spec is blocked; with a spec it passes. |
| 5 | F3 | Needs Jackson's decision: block over-length replies (costs a rewrite) or keep logging only. The gate file says blocking was rejected for double token spend. | His choice, written here. |

## Not decided (his call)

- Whether layer 1 blocks his prompt when logging fails (fail closed) or lets it through with a warning.
- Whether to wire deep-learn-guard into Claude Code at all, or replace it with the smaller layer 2 check.
- Whether the rubrix style gates should be replaced by Battery equivalents.
