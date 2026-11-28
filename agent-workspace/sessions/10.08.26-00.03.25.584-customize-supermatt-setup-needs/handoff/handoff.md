---
type: session-handoff
session_key: 10.08.26-00.03.25.584-customize-supermatt-setup-needs
session_id: 136fd5a5-589c-4c69-9122-c5a11a2ba4f5
audience: post-compact resume (same agent) and successor at session end
rule: direct pass. The outgoing agent writes this file; the receiving agent reads it as written and derives no summary of its predecessor. If this file and a compaction summary disagree, this file wins.
trigger: pre-compaction. Andre triggers /compact himself; he says context is at 71%. I cannot read my own context usage.
written_at: 2026-10-08T02:17:43-04:00
updated_at: 2026-10-08T11:44:46-04:00
supersedes: every earlier version of this file
recommended_model: the strongest available. The remaining work is judgment and conversation with Andre.
location_note: Andre told this session to keep the handoff in the session folder; the user-level handoff skill says OS temp directory. Andre's instruction wins.
source: built from the skills only (context-compactor; the three handoff skills), per Andre: "i told u this was a reset. i told u to use the skills, not other folders on this system."
---

# Handoff: customize-supermatt-setup-needs

## FINAL HANDOFF (2026-10-08T11:44:46-04:00): this agent is sunset. Read this block first; it supersedes every update block below.

### What is done
- **Supermatt setup + 10x SDLC: built and committed, NOT pushed.** Repo `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/solemn-vault` (git; remote `origin` = `pv-arichards/solemn`, private), branch `chore/setup-supermatt-10x`, commits `cfa66ee` (setup) and `199f636` (fixes from the independent check). `main` on GitHub holds only `7b8f161` (README). Read the commits, not a summary: `git -C /Users/andre.richardson/Documents/jackson-richards/pv-arichards/solemn-vault show --stat cfa66ee 199f636`.
- What lives where in the vault: `AGENTS.md` (Agent skills block, the one copy), `CLAUDE.md` (`@AGENTS.md`), `docs/agents/issue-tracker.md` (GitHub Issues + "Ticket stages" section), `docs/agents/triage-labels.md`, `docs/agents/domain.md`, `.claude/skills/` (13 edited 10x-Team copies + edited Supermatt `implement`, `ship-pr`, plus both LICENSE files), `.gitignore`, `.claude/settings.local.json` (git-ignored; `claudeMdExcludes` keeps `/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md` out of vault sessions). The phase chain is `.claude/skills/10x-team/SKILL.md`.
- Every decision behind it, in Andre's words: `../memory/andre-answers-ledger.md` (later rulings override earlier ones; see the 05:2x and ~06:2x sections). Final picks given in chat ~06:2x: tickets in GitHub Issues; 10x agents' records under `docs/` ("the only team is a 10x, which are agents"); "So do it. I don't care. I'm going to audit it later and fix it".
- GitHub fixed: gh is logged in as `pv-arichards` (active) and `drerichards` (kept, inactive); `gh auth setup-git` ran. This changes pushes for every repo on the Mac; `gh auth switch` before pushing a drerichards repo.
- Independent check: receipt `../subagents/29-check-vault-setup-files/verification-receipts/2026-10-08-0633-vault-setup-files.md`; what was fixed: `2026-10-08-0650-fixes-applied.md` beside it.

### What is left (each is a task file in ../tasks/, order in ../tasks/task-order.md)
1. `push-vault-setup-branch`: push the branch and open a PR into `main`, ONLY on Andre's "push". Never merge.
2. `reaudit-vault-setup-fixes`: `199f636` was checked only by the author's greps. Run an independent re-audit (brief in the task file) and fix findings.
3. `settle-andre-vault-decisions`: five items only Andre can settle (plugin originals, AGENTS.md extra section, domain-modeling ADR form, global ~/.claude/CLAUDE.md, concurrent features).
4. Parked in the ledger, untouched: label names (TBD), where KITT tickets live, "code rules", the four PROFILE.md intake questions.
5. Older open tasks of this session, not touched since the compaction: `answer-andres-pending-questions` (awaiting-andre), `build-agent-workspace-template` (in-progress), `build-pv-agent-init` (blocked), `build-andre-needs-register` (to-do), `close-research-round-two` (awaiting-andre); six Backorders (queued).
6. Old-name references to the renamed `claims-verification` skill remain in `/Users/andre.richardson/Documents/jackson-richards/HANDOFF.md`, `deep-learn-SKILL.md` (root copy), old receipts in `checks/`, the claude.ai account copy, and `hooks-build/.../guard.py` (see `../tasks/rename-check-claims-skill.md`).
- Out of date, do not use: `../plans/sdlc-stage-doc-chain.md` (marked SUPERSEDED).

### How to work with Andre (beyond Standing reminders below)
- Decisions: put the comparison in chat (pros, cons, fix per option, plus a pick and why), short; he answers in chat. He dismissed the question pop-up repeatedly; do not use it for decisions. One question at a time.
- He commits himself (his `commit-message-generator` skill: give him the `git commit -m` line; do not run it). Pushing and PRs only on his explicit word.
- Show the bird's-eye view (structure, blast radius) before asking detail questions; he reads visuals (an inline widget worked) better than text trees.
- Under `pv-arichards/` only `solemn-vault/` may be opened.

### Suggested skills for the next agent
- Tell Andre to run `/supermatt:ship-pr`-style flow only via the vault copy: in the vault, `/ship-pr` and `/implement` are the edited copies (user-invoked; tell him to run them).
- Call `claims-verification` (or spawn an independent agent with its brief) for task `reaudit-vault-setup-fixes`.
- Call `10x-Team:10x-team` only to read the original; work from the vault copy `.claude/skills/10x-team/SKILL.md`.
- Tell Andre to run `/handoff` again when the next session ends.

## Update after resume (2026-10-08T04:30:42-04:00, same agent), written for the last compaction
Supermatt is NOT written: nothing is in `/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md` or `/Users/andre.richardson/Documents/jackson-richards/docs/agents/`. Decisions are in `memory/andre-answers-ledger.md`. The one customization is the ticket stages: the 10x-Team SDLC with all its docs, a stage skipped only when Andre says so. Where the docs live is NOT decided: he dismissed that question; the `.10x/` layout is only my reading of "include the docs with 10x*"; ask him. Andre rejected the last reply because the stages were not sequenced: he asked whether I know how to chain the stages and docs. That is task `sequence-sdlc-stages-docs`, and it is the next action. Andre triggers /compact himself; this file is the only record after it. The live transcript is `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/4c2b8aec-5e39-4945-81f9-140ccdcf7dfb.jsonl`; the earlier one, `/Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5.jsonl`, holds everything up to 04:08 and the subagent transcripts.

## Update after the 04:46 resume (2026-10-08T05:14:00-04:00, same agent)
Andre after /compact: "Resume from your last place. Resync yourself into your skills. I'm not talking to no interns. ... Senior or above only. If you don't know what that means, do your research." I loaded all 13 10x-Team skills and read the Supermatt skills (to-spec, to-tickets, triage, implement, qa, code-review, grilling, domain-modeling, wayfinder, setup). Result: plan `../plans/sdlc-stage-doc-chain.md` (checked by subagent 28; receipt in `../subagents/28-check-sdlc-chain-claims/verification-receipts/`). The 04:26 stage table is superseded: it put the stage in the `Status:` line (Supermatt uses it for triage state) and left out `decisions/qa/`, `decisions/security/` and every `_index.md`. Settled by his answers: the feature goes through the phases; docs live in `.10x/` at the folder root. NOT settled: git (his answer was a pasted error, not an option), canonical ADR and spec location, whether to pre-make `.10x/`, features in flight, merge timing. Open list is in the ledger. Still nothing written into the four Supermatt files. Do not open or search the repository named in his pasted git error; it is not mine.

## Update 10.08.26 05:2x: TARGET REPO CHANGED
Andre: "It's in the solemn vault. You're in the wrong repository. I put the Git in the solemn vault." Confirmed by question tool. Target: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/solemn-vault` (git, one commit, README.md only, no code). The working directory is now that folder. Only that folder under pv-arichards may be opened. Git and Discovery questions are closed by those facts. Open list in the ledger; ask ONE question at a time.

## Update 10.08.26 06:3x: SETUP BUILT, STAGED (historical; now committed, see FINAL HANDOFF)
Andre's picks (chat, ~06:2x): tickets in GitHub Issues ("a"); 10x records under docs/ ("a"; "the only team is a 10x, which are agents"); then "So do it. I don't care. I'm going to audit it later and fix it". Jackson-richards rules blocked via my pick (no answer given).
Built in `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/solemn-vault` on branch `chore/setup-supermatt-10x`, staged, NOT committed: `AGENTS.md` (Agent skills block), `CLAUDE.md` (`@AGENTS.md`), `docs/agents/{issue-tracker,triage-labels,domain}.md` (GitHub tracker + ticket-stage section), `.claude/skills/` (13 edited 10x copies: paths to docs/, ADR only for hard-to-reverse choices in short+alternatives form, combined spec, per-feature docs/progress + docs/handoff, feature branch, skip only by Andre; edited `implement` + `ship-pr`: target feature/<slug>, close on merge there), `.gitignore`, `.claude/settings.local.json` (ignored; claudeMdExcludes jackson-richards/CLAUDE.md).
Andre's commit skill says he commits manually: he runs the commit; then push + PR on his go. Independent check: subagent 29 (receipt in ../subagents/29-check-vault-setup-files/verification-receipts/).
Known gap: the unedited Supermatt skills (to-tickets, triage, wayfinder) still have `.scratch/` text for the local tracker; with the GitHub tracker they take the GitHub path, so they should not hit it (verify in receipt 29).
His own follow-ups: turn off the 10x-Team and Supermatt plugin originals in /plugin if he wants only the vault copies; gh is now active as pv-arichards for every repo (gh auth switch for drerichards repos).

## Resume here
1. Read this file, then `../tasks/task-order.md`, then `../memory/andre-answers-ledger.md`, then the newest files in `../user-prompts/`. Read nothing else first.
2. Re-verify state (see Re-verify).
3. Next action: task `sequence-sdlc-stages-docs`. Design how the stages and docs chain, verify it against the skills and sources, ask Andre with the multiple-choice question tool, and write nothing until he approves.
4. The `subagents[]` rename and the seven answers are done; do not redo them.
5. Nothing is running, nothing is mid-edit, and no agent is open.

## Standing reminders. Andre has repeated these; never make him repeat them
1. Ask questions for uncertainty; do not assume or feign understanding. "dont feign understanding - ask questions for your uncertainty". "stop refusing to ask me questions". "ask questions until u have none".
2. One question at a time, and no agents or work while a question is open.
3. Context he gives is not an instruction. "stop thinking me giving u ctx is license to go do something about it". "stop trying to take over that agents work". "pv-richards has nothing to do with you."
4. Use the skills, not other folders on the system. "i told u this was a reset."
5. Do not mess up his file structure. Move or rename nothing without his say. Every move needs a link check.
6. Terse, peer level, no ceremony. No "What you want, in my words" block. "you sound like an intern": consult skills and docs before asking.
7. Every claim carries footnotes: links to skills, the codebase and external sources. Verify; never guess.
8. Always give an adversarial opinion on pitfalls and gaps, with mitigations.
9. My options are not to be biased toward my convenience; Andre's design wins. Name the option that costs me most.
10. Hooks are not my concern. "idc if there are no hooks". Do not raise missing hooks as a caveat.
11. Handoffs are direct passes. The receiver derives no summary of its predecessor.
12. A task is "anything that requires you to complete something by the close of your session or to be passed to your successor to finish for you." Names are four hyphenated words. Backorders queue behind current tasks; only Andre's authorization reorders.
13. Subagents: his design, recorded in `../plans/subagent-tree-session-layout.md`. The list is `subagents[]`.
14. Andre triggers /compact; I write the compact instructions. The check skill is `claims-verification`.
15. "STOP MAKING ME REPEAT STUFF YOU HAVE BEEN REMINDED MORE THAN ONCE ABOUT."
16. Scope is what he gave me. "All you were told to do was set up Supermatt. You stop adding stuff that I didn't give you. That's not your scope. If it was your scope, I would have said it was. Stop adding so that you can finish what you already have."
17. The Supermatt files contain only the setup templates and his decisions, nothing from other files: the harness is not built, and "You are a construction worker. You're not living in the building."
18. Ask with the multiple-choice question tool (AskUserQuestion), short text, his own words under Other. Not open prose lists, not my recommendations: "That is not a grill. That is not a questionnaire." "This is not multiple choice. Rejected." "i couldnt read your grill questions"
19. Use many skills and real research before asking: "Where's your research? Where is the use of skills? I have a lot of skills." Look up the SDLC sources and the 10x skills.
20. Every path in a reply is absolute. Replies are short, about 10 lines, what he needs to know.
21. Claude's own MEMORY.md is not used: "I also stated that you're not using the MEMORY.md." "It's ROM and RAM only." `memory/rom.md` is permanent memory and `memory/ram.md` is temporary.
22. Do not read, open or mention the other agent's folder: "pv-richards has nothing to do with you. focus on your work and stop thinking me giving u ctx is license to go do something about it". On disk the folder is spelled `pv-arichards`; do not open it.
23. Record his prompts verbatim in `user-prompts/` when they tie to a task: "where you record my prompts verbatim when they tie directly to a task of some kind". Plans go in `plans/`: "plans from Plan mode are written in an agents folder - plans/. not in your internal files".
24. "you are setting the standard for your successors so be mindful that this isnt just all about you." Names: "each semantic word in a title earns its place, not states the obvious. distinctness for searchability".
25. Options must be senior plus and name the skills used: "I'm waiting for your senior plus level option to question one." "which skills did u ref for the first one? just 2 again?"
27. Decisions: give the comparison in chat (pros, cons, mitigation per option, plus a recommendation with its reason) and let him answer in chat. Do NOT follow it with the question pop-up: he dismissed it three times in a row. "you keep sending me the same thing that I keep rejecting." ([prompt](../user-prompts/10.08.26-06.12.17.191-sequence-sdlc-stages-docs.md))
26. The test the sequencing work must pass: "which means that when it goes into effect, it'll be wrong." He thinks I want to get to done without thinking about how it works together.

## Answer first (done)
All seven were answered at 03:04 and explained again at 03:23. His words are in the ledger. Do not answer them again.

## Status and how each item was verified
| Item | State | Verified how |
|---|---|---|
| Template: manifest, handoff, memory (ram.md, rom.md), user-prompts, plans, tasks, reports, research-notes, verification-receipts | DONE, unapproved | Script this turn: manifest pointers exist; 16 task names are four hyphenated words and listed in task-order.md; 5 prompt files equal the transcript |
| Independent check of the template | DONE, fixes applied | Four receipts under `subagents/23-…` to `26-…` |
| Research report | DONE with caveats | Round 1: six independent checkers plus my greps; round 2 incomplete (task close-research-round-two) |
| Needs register | NOT DONE | Task build-andre-needs-register |
| supermatt setup | NOT WRITTEN, decisions logged | Local tracker, default labels, one glossary, 10x-Team SDLC stages; waits on the sequencing design |
| pv-agent-init | NOT BUILT | Not on PATH; no file of that name; spec open |
| Subagent layout | Implemented | 26 entries in `subagents[]`, each with a nested folder |
| Subagents running | Check with ListAgents on resume | — |

## Decisions and why
1. Session folder name `MM.DD.YY-HH.MM.SS.mmm-<four-hyphen-words>`, local time; a clash needs the same millisecond and the same slug and the atomic mkdir catches the rest.
2. The registry is append-only; anything that changes lives in the session manifest, which only its owner edits.
3. Folder names are kebab-case nouns that say what they hold. Memory is `ram.md` (temporary) and `rom.md` (permanent).
4. This session's receipts live in `verification-receipts/`. His older ones stay in `checks/`.
5. Andre's design for subagents replaced my hybrid recommendation, which he flagged as biased toward my convenience.
6. Andre dropped constellation and mind map from the workspace; the vault is not mine.

## Open questions for Andre
None open. Waiting for the sequencing design (task `sequence-sdlc-stages-docs`) and then his approval to write. Parked items are in `memory/andre-answers-ledger.md`.

## Verified this turn, and unverified
Verified by reads and scripts: no subagent running (ListAgents); manifest pointers; task names; prompt files verbatim; what `/compact [instructions]` does and what survives compaction (Claude Code docs: commands, costs, context-window, memory).
Unverified: my context usage; the default transcript retention period; the `LK` meaning.

## Corrections, kept in place
- I read a folder name Andre mentioned as licence to explore it and build around it. He ruled it is not mine. I removed the task and the notes I made from it.
- I recommended the option cheapest for me and wrote the options myself; he rejected them.
- Earlier, already corrected: "no example found" was wrong; "to-spec and to-tickets hard-code ready-for-agent" was wrong.

## What survives /compact, per the docs
After /compact the harness keeps a structured summary; up to five recently read or edited files (a file over 5,000 tokens returns as a path only); the body of each invoked skill, up to 5,000 tokens each and 25,000 in total; and project-root CLAUDE.md, re-read from disk. The skill listing does not reload. Conversation-only instructions are lost unless they are in the summary, this file, or CLAUDE.md.

## Re-verify
- `python3 -m json.tool agent-workspace/agent-registry.json > /dev/null && echo ok`
- ListAgents: confirm no subagent is running.
- `ls .claude/skills` (has the rename happened?)
- Transcript: `find ~/.claude/projects -name "136fd5a5-589c-4c69-9122-c5a11a2ba4f5.jsonl" -maxdepth 2`

## Files
Registry `agent-workspace/agent-registry.json`; this session `agent-workspace/sessions/10.08.26-00.03.25.584-customize-supermatt-setup-needs/`; answers ledger `memory/andre-answers-ledger.md`.

## Suggested skills
Ask Andre to run: `/grill-me` (one question at a time), `/handoff`, `/claims-verification`, `/supermatt:setup-supermatt-skills` (blocked). Model-invoked: `deep-research` only if asked.

## Skills review (self-assessed, unchecked)
- context-compactor and handoff skills: followed for this compaction: state summary, write-through, reconcile with disk, tasks as the follow-ups tracker, transcript sweep, no archive.
- grilling and grill-me: ❌ earlier I launched work before asking; this turn I launched nothing.
- project-manager, status-update, planning: consulted for task fields only.
